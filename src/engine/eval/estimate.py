"""Pre-run cost and wall-clock estimates (CLAUDE.md: every paid command prints one first).

Labels follow SPEC §7.5: "Cost with caching (actual)" and "Cost without caching (headline)".
Input tokens: the expected figure uses 2.6 UTF-8 bytes/token on the static prefix (measured in probe
probe-20261030T185356Z: ~7.2K cached tokens for the 19 KB system block plus schema) and 2 bytes/token on the
(partly Arabic) ticket; the worst case uses 2 bytes/token everywhere. Output tokens
(thinking included) are taken from the measured pilot means (matrix-dev-pilot-1); the worst case
is every call hitting max_tokens.
"""

from __future__ import annotations

import math
from collections import defaultdict

from pydantic import BaseModel

from engine.contracts import LLMRequest, TaskType
from engine.llm.client import estimate_tokens, worst_case_cost
from engine.llm.pricing import PER_MTOK, PriceBook, pricebook

PREFIX_BYTES_PER_TOKEN = 2.6
# Mean output tokens (thinking included) per model / task / effort, MEASURED in run matrix-dev-pilot-1 (40 dev
# tickets). Replaces the earlier per-task assumption; used for estimates only, never for reported costs.
MEASURED_OUT: dict[str, dict[str, dict[str, int]]] = {
    "haiku": {
        "adjudicate": {"high": 1316, "low": 862, "medium": 1001},
        "extract": {"high": 171, "low": 77, "medium": 137},
        "faq": {"high": 48, "low": 15, "medium": 24},
        "intent": {"high": 32, "low": 15, "medium": 22},
    },
    "sonnet": {
        "adjudicate": {"high": 454, "low": 223, "medium": 330},
        "extract": {"high": 59, "low": 59, "medium": 59},
        "faq": {"high": 15, "low": 10, "medium": 14},
        "intent": {"high": 23, "low": 15, "medium": 15},
    },
    "opus": {
        "adjudicate": {"high": 372, "low": 205, "medium": 345},
        "extract": {"high": 79, "low": 59, "medium": 59},
        "faq": {"high": 10, "low": 10, "medium": 10},
        "intent": {"high": 15, "low": 15, "medium": 15},
    },
}
EFFORT_OUT_FACTOR = {"low": 1.0, "medium": 1.3, "high": 1.6}  # latency scaling only
EXPECTED_LATENCY_S = {"faq": 2.0, "intent": 2.0, "extract": 3.0, "adjudicate": 6.0}  # per call, assumption


class Estimate(BaseModel):
    calls: int
    cost_with_caching: float  # "Cost with caching (actual)"
    cost_without_caching: float  # "Cost without caching (headline)"
    worst_case: float
    wall_clock_s: float
    per_model: dict[str, float]  # expected cost with caching, by model
    assumptions: dict[str, str]


def expected_output_tokens(model: str, task: TaskType, effort: str) -> int:
    return MEASURED_OUT[model.split("-")[1]][task][effort]


def estimate_requests(
    items: list[tuple[TaskType, LLMRequest]],
    *,
    concurrency: int,
    prices: PriceBook | None = None,
    out_factor: float = 1.0,
) -> Estimate:
    """`out_factor` scales the measured v1 output tokens and latency for work with no measurement yet."""
    prices = prices or pricebook()
    # the schema and the policy document are in the cached prefix: one cache per (model, task, system block)
    warmed: set[tuple[str, str, int]] = set()
    with_cache = no_cache = worst = 0.0
    per_model: dict[str, float] = defaultdict(float)
    seconds = 0.0
    for task, req in items:
        p = prices.price(req.model)
        prefix = math.ceil(len(req.system.encode("utf-8")) / PREFIX_BYTES_PER_TOKEN)
        user = estimate_tokens(req.user)
        out = min(expected_output_tokens(req.model, task, req.effort) * out_factor, req.max_tokens) * p.output
        key = (req.model, task, hash(req.system))
        write = key not in warmed
        warmed.add(key)
        c = (prefix * (p.cache_write_5m if write else p.cache_read) + user * p.input + out) / PER_MTOK
        with_cache += c
        no_cache += ((prefix + user) * p.input + out) / PER_MTOK
        per_model[req.model] += c
        worst += worst_case_cost(p, req)
        seconds += EXPECTED_LATENCY_S[task] * EFFORT_OUT_FACTOR[req.effort] ** 0.5 * out_factor
    return Estimate(
        calls=len(items),
        cost_with_caching=with_cache,
        cost_without_caching=no_cache,
        worst_case=worst,
        wall_clock_s=seconds / max(concurrency, 1),
        per_model=dict(per_model),
        assumptions={
            "input_tokens": "static prefix 2.6 bytes/token (measured), ticket 2 bytes/token (worst case: 2)",
            "output_tokens": "measured means per model/task/effort from matrix-dev-pilot-1 (incl. thinking)"
            + (f" x {out_factor:g} (ASSUMED, not measured)" if out_factor != 1 else ""),
            "cache": "one write per (model, task, policy version): the cached prefix (D2.3); TTL ignored",
            "latency": f"assumed {EXPECTED_LATENCY_S} s/call, divided by concurrency {concurrency}",
            "worst": "no cache reads, every call hits max_tokens",
        },
    )


def format_estimate(label: str, e: Estimate, remaining_usd: float) -> str:
    lines = [
        f"{label}: {e.calls} calls",
        f"  Cost with caching (actual):        ${e.cost_with_caching:>9.4f}",
        f"  Cost without caching (headline):   ${e.cost_without_caching:>9.4f}",
        f"  Worst case (all max_tokens):       ${e.worst_case:>9.4f}",
        f"  Wall clock (concurrency-adjusted): ~{e.wall_clock_s / 60:.1f} min",
        f"  Ledger remaining (anthropic):      ${remaining_usd:>9.4f}",
    ]
    lines += [f"  by model, with caching: {m} ${v:.4f}" for m, v in e.per_model.items()]
    lines += [f"  assumption {k}: {v}" for k, v in e.assumptions.items()]
    return "\n".join(lines)
