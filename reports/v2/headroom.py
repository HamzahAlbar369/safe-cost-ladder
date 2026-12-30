"""Headroom diagnosis behind docs/PLAN_V2.md: how much can the current data tell the configs apart?

Replay only: reads committed runs and cassettes for dev and shifted, spends nothing, never opens held-out.
Regenerate: uv run python reports/v2/headroom.py > reports/v2/headroom.txt
"""

from __future__ import annotations

import math
from collections import Counter

from engine.contracts import Ticket
from engine.eval.cells import build_cells
from engine.eval.floors import COST_OF_ERROR_USD
from engine.llm.pricing import ROOT, pricebook

CONFIGS = [f"{m}-{e}" for m in ("haiku", "sonnet", "opus") for e in ("low", "medium", "high")]
RUNS = {"dev": "matrix-dev-full-1", "shifted": "matrix-shifted-full-1"}
PILOT = "matrix-dev-pilot-1"
POLICY_TOKENS = 12_000  # ASSUMED v2 policy prefix (cached)
# ASSUMED (ticket tokens, output tokens per call for haiku / sonnet / opus); the v2 pilot replaces these.
SHAPES = {"L1-L5": (300, 900, 330, 300), "L6-L8": (3000, 3000, 1500, 1500), "L9": (8000, 6000, 4000, 4000)}
# tickets per shape for dev / held-out / shifted
SIZES = {
    "lean 600/600/300": {"L1-L5": 600, "L6-L8": 525, "L9": 375},
    "full 1000/1000/500": {"L1-L5": 1000, "L6-L8": 875, "L9": 625},
}


def load(split: str) -> list[Ticket]:
    path = ROOT / "data" / "generated" / f"{split}.jsonl"
    return [Ticket.model_validate_json(x) for x in path.read_text("utf-8").splitlines()]


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return mid - half, mid + half


def paired_n(discordant: float, diff: float) -> int:
    """Tickets needed to detect `diff` in accuracy (paired, 80% power, alpha 0.05)."""
    root = 1.96 * math.sqrt(discordant) + 0.84 * math.sqrt(discordant - diff**2)
    return math.ceil(root**2 / diff**2)


def cost_per_ticket(shape: str, efforts: int = 3) -> dict[str, float]:
    """Cost with caching per ticket and model; the ticket is cached once and re-read by the other efforts."""
    ticket, *outs = SHAPES[shape]
    out = {}
    models = ("claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5")
    for model, tokens in zip(models, outs, strict=True):
        p = pricebook().price(model)
        inp = (
            ticket * (p.cache_write_5m + (efforts - 1) * p.cache_read)
            + efforts * POLICY_TOKENS * p.cache_read
        )
        out[model.split("-")[1]] = (inp + efforts * tokens * p.output) / 1e6
    return out


def split_section(split: str) -> None:
    tickets = load(split)
    cells, problems = build_cells([RUNS[split]], tickets)
    assert not problems
    right = {(c.ticket_id, c.config_id): c.correct for c in cells}
    cost = {(c.ticket_id, c.config_id): c.cost_usd_nocache for c in cells}
    n = len(tickets)
    all_right = sum(all(right[t.id, c] for c in CONFIGS) for t in tickets)
    print(f"== {split} ({RUNS[split]}, n={n})")
    print(f"tickets every config answers correctly: {all_right}/{n} ({all_right / n:.1%})")
    print("tickets opus-high fails: " + ", ".join(t.id for t in tickets if not right[t.id, "opus-high"]))
    adj = [t for t in tickets if t.task_type == "adjudicate"]
    print(f"adjudicate: {len(adj)} tickets, {len({t.meta.design for t in adj})} distinct designs")
    print("model spend and cost of errors (config/policy.yaml values), USD per ticket:")
    for c in CONFIGS:
        wrong = [t for t in tickets if not right[t.id, c]]
        spend = sum(cost[t.id, c] for t in tickets) / n
        loss = sum(COST_OF_ERROR_USD[t.task_type] for t in wrong) / n
        line = (
            f"  {c:14} errors {len(wrong):3}  model {spend:.4f}  errors {loss:.3f}  total {spend + loss:.3f}"
        )
        print(line)
    if split == "dev":
        k = sum(right[t.id, "opus-high"] for t in adj)
        lo, hi = wilson(k, len(adj))
        print(f"opus-high adjudicate {k}/{len(adj)}: 95% CI [{lo:.3f}, {hi:.3f}]")
        again, _ = build_cells([PILOT], tickets)
        flips = Counter(c.config_id for c in again if c.correct != right[c.ticket_id, c.config_id])
        print(f"retest ({PILOT}): {sum(flips.values())}/{len(again)} cells flip correctness {dict(flips)}")
    print()


def main() -> None:
    print(__doc__.splitlines()[0], "\n")
    for split in RUNS:
        split_section(split)
    print("== sample sizes (80% power, paired, alpha 0.05)")
    for d, diff in ((0.3, 0.10), (0.2, 0.05), (0.3, 0.05)):
        print(f"detect {diff:.0%} when configs disagree on {d:.0%} of tickets: n = {paired_n(d, diff)}")
    for n in (70, 150, 300, 600, 1000):
        print(f"CI half-width at 70% accuracy, n={n}: +/-{1.96 * math.sqrt(0.21 / n):.1%}")
    print("\n== recording cost, ESTIMATE from assumed token counts (SHAPES), not a measurement")
    per = {s: cost_per_ticket(s) for s in SHAPES}
    for s, c in per.items():
        print(
            f"{s:6} 9 configs ${sum(c.values()):.3f}/ticket  "
            + " ".join(f"{m} {v:.3f}" for m, v in c.items())
        )
    for name, sizes in SIZES.items():
        full = sum(k * sum(per[s].values()) for s, k in sizes.items())
        print(
            f"{name}: 9 configs live ${full:.0f}; ~5 surviving configs ${full * 5 / 9:.0f}; "
            f"those at the 50% batch price ${full * 5 / 18:.0f}"
        )


if __name__ == "__main__":
    main()
