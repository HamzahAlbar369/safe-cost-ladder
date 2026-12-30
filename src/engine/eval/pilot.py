"""Pilot of the case files L6-L9 (docs/PLAN_V2.md step D, D6.4): tickets, results per level, failures to read.

The pilot tunes the generator, never a policy. Tickets are dev-style and are not reused in a recorded split.
"""

from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from engine.contracts import CaseTicket, LLMResponse, ModelCall
from engine.datagen.v3 import generate as V
from engine.datagen.v3 import publish
from engine.eval.matrix import format_rules, runs_dir
from engine.llm.client import CassetteStore
from engine.llm.pricing import ROOT
from engine.tasks.graders import PAYOUT_TOLERANCE_SAR, as_int, grade
from engine.verify import parse_output
from engine.verify.v0 import check_format

CONFIGS = ("haiku-high", "sonnet-high", "opus-high")  # each model at its best allowed effort
PILOT_SEED = 20270101
PER_LEVEL = 20
PILOT_DIR = ROOT / "data" / "pilot" / "v3"
REPORT_DIR = ROOT / "reports" / "v2" / "pilot"
TARGET = {
    "L6": (0.85, 0.95),
    "L7": (0.75, 0.90),
    "L8": (0.65, 0.85),
    "L9": (0.40, 0.65),
}  # opus-high, PLAN_V2


def run_id(round_: int) -> str:
    return f"pilot-v3-round{round_}"


def make_tickets(round_: int) -> list[CaseTicket]:
    """Round 1 is the 40 tickets Hamzah reviewed plus 40 new ones; later rounds are all new."""
    old = publish.review_tickets() if round_ == 1 else []
    n = PER_LEVEL - len(old) // len(V.LEVELS)
    new = [t for level in V.LEVELS for t in V.generate_level("dev", level, n, PILOT_SEED + round_)]
    new = [t.model_copy(update={"id": f"pilot{round_}-{t.id[4:]}"}) for t in new]
    tickets = sorted([*old, *new], key=lambda t: t.level)
    problems = {k: v for k, v in V.check(tickets).items() if v}
    if problems:
        raise RuntimeError(f"pilot tickets fail the step C checks: {problems}")
    return tickets


def load_or_create(round_: int, folder: Path = PILOT_DIR) -> list[CaseTicket]:
    """The round's ticket file is written once and then only read, so results stay tied to their tickets."""
    path = folder / f"round{round_}.jsonl"
    if not path.exists():
        folder.mkdir(parents=True, exist_ok=True)
        data = "".join(t.model_dump_json() + "\n" for t in make_tickets(round_))
        path.write_text(data, encoding="utf-8", newline="\n")
    return [CaseTicket.model_validate_json(x) for x in path.read_text("utf-8").splitlines()]


def first_per_level(tickets: list[CaseTicket], n: int) -> list[CaseTicket]:
    """The first n tickets of each level, keeping the Arabic share (at least one when n > 1)."""
    out = []
    for level in V.LEVELS:
        ts = [t for t in tickets if t.level == level]
        ar = [t for t in ts if t.language == "ar"]
        k = min(len(ar), math.ceil(n * V.ARABIC_SHARE)) if n > 1 else 0
        out += [*ar[:k], *[t for t in ts if t.language == "en"][: n - k]]
    return out


def missed_steps(t: CaseTicket, decision: Any, payout: int | None) -> list[str]:
    """Hard steps whose omission alone gives exactly this wrong answer."""
    if payout is None:
        return []
    return [
        k
        for k, w in t.meta.if_missed.items()
        if w.decision == decision and abs(w.payout_sar - payout) <= PAYOUT_TOLERANCE_SAR
    ]


def result_row(t: CaseTicket, call: ModelCall, response: LLMResponse) -> dict[str, Any]:
    valid = check_format("adjudicate", response.text, format_rules("v3"), stop_reason=response.stop_reason)
    parsed = parse_output(response.text)
    out = parsed if isinstance(parsed, dict) else {}
    correct = valid.passed and grade("adjudicate", t.gold.model_dump(mode="json"), out).correct
    payout = as_int(out.get("payout_sar"))
    return {
        "ticket_id": t.id,
        "level": t.level,
        "language": t.language,
        "config_id": call.config_id,
        "correct": correct,
        "valid": valid.passed,
        "truncated": response.stop_reason == "max_tokens",
        "decision": out.get("decision"),
        "payout_sar": payout,
        "inputs": out.get("inputs"),
        "missed": [] if correct or not valid.passed else missed_steps(t, out.get("decision"), payout),
        "output_tokens": call.output_tokens,
        "latency_ms": call.latency_ms,
        "cost_usd": call.cost_usd,
    }


def collect(
    run: str, tickets: list[CaseTicket], store: CassetteStore | None = None, folder: Path | None = None
) -> tuple[list[dict[str, Any]], list[str]]:
    store = store or CassetteStore()
    by_id = {t.id: t for t in tickets}
    rows: dict[tuple[str, str], dict[str, Any]] = {}
    failed: set[tuple[str, str]] = set()
    lines = ((folder or runs_dir(run)) / "calls.jsonl").read_text("utf-8").splitlines()
    for call in (ModelCall.model_validate_json(x) for x in lines):
        if call.role != "answer":
            continue
        key = (call.ticket_id, call.config_id)
        cassette = store.get("anthropic", call.request_hash)
        if call.error or cassette is None:
            failed.add(key)
            continue
        response = LLMResponse.model_validate(cassette.response)
        rows[key] = result_row(by_id[call.ticket_id], call, response)
    return list(rows.values()), sorted(f"{t} {c}: no recorded response" for t, c in failed - set(rows))


def wilson(k: int, n: int) -> tuple[float, float]:
    """95% interval for a proportion; honest at 20 tickets, where it is wide."""
    z = 1.96
    centre = (k / n + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(k / n * (1 - k / n) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return round(max(0.0, centre - half), 3), round(min(1.0, centre + half), 3)


def summarise(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Per config and level. A broken or truncated answer counts as wrong and is also counted on its own."""
    table: dict[str, dict[str, Any]] = {}
    ordered: dict[str, bool] = {}
    for config in CONFIGS:
        table[config] = {}
        for level in V.LEVELS:
            rs = [r for r in rows if r["config_id"] == config and r["level"] == level]
            if not rs:
                continue
            k = sum(r["correct"] for r in rs)
            steps = Counter(s for r in rs for s in r["missed"])
            table[config][level] = {
                "n": len(rs),
                "correct": k,
                "accuracy": round(k / len(rs), 3),
                "interval_95": wilson(k, len(rs)),
                "invalid": sum(not r["valid"] for r in rs),
                "truncated": sum(r["truncated"] for r in rs),
                "missed_steps": dict(steps.most_common()),
                "wrong_unexplained": sum(not r["correct"] and r["valid"] and not r["missed"] for r in rs),
                "mean_output_tokens": round(sum(r["output_tokens"] for r in rs) / len(rs)),
                "mean_latency_s": round(sum(r["latency_ms"] for r in rs) / len(rs) / 1000, 1),
                "cost_usd": round(sum(r["cost_usd"] for r in rs), 4),
            }
        accuracy = [table[config][lv]["accuracy"] for lv in V.LEVELS if lv in table[config]]
        ordered[config] = len(accuracy) == 4 and accuracy == sorted(accuracy, reverse=True)
    opus = table["opus-high"]
    return {
        "by_config": table,
        "levels_get_harder_in_order": ordered,
        "opus_high_vs_target": {
            lv: "below" if opus[lv]["accuracy"] < lo else "above" if opus[lv]["accuracy"] > hi else "within"
            for lv, (lo, hi) in TARGET.items()
            if lv in opus
        },
    }


def all_failed(rows: list[dict[str, Any]]) -> list[str]:
    """Tickets every config got wrong: each one must be read, because the ticket itself may be defective."""
    by: dict[str, list[bool]] = defaultdict(list)
    for r in rows:
        by[r["ticket_id"]].append(r["correct"])
    return sorted(t for t, ok in by.items() if len(ok) == len(CONFIGS) and not any(ok))


def failures_markdown(run: str, tickets: list[CaseTicket], rows: list[dict[str, Any]]) -> str:
    ids = all_failed(rows)
    by_id = {t.id: t for t in tickets}
    out = [f"# Tickets every config got wrong ({run})", "", publish.FICTION, ""]
    out += ["Read each one: is the ticket at fault, or the models?", ""]
    for i in ids:
        t = by_id[i]
        g = t.gold
        out += [f"## {i}", "", f"**Expected:** {g.decision}, SAR {g.payout_sar:,}", ""]  # type: ignore[union-attr]
        out += [f"- {s.check}: {'yes' if s.fired else 'no'}. {s.detail}".rstrip() for s in t.meta.trace]
        out += ["", "| Config | Answer | Matches missing this step | Inputs |", "|---|---|---|---|"]
        for r in (r for r in rows if r["ticket_id"] == i):
            inputs = json.dumps(r["inputs"], ensure_ascii=False)
            answer = f"{r['decision']}, {r['payout_sar']}" if r["valid"] else "invalid or truncated"
            out.append(f"| {r['config_id']} | {answer} | {', '.join(r['missed']) or '-'} | `{inputs}` |")
        out += ["", "```text", t.text, "```", ""]
    return "\n".join(out)


def write_report(run: str, tickets: list[CaseTicket]) -> dict[str, Any]:
    rows, problems = collect(run, tickets)
    result = {
        "run_id": run,
        "tickets": len({r["ticket_id"] for r in rows}),
        "problems": problems,
        **summarise(rows),
        "all_configs_failed": all_failed(rows),
        "cost_usd": round(sum(r["cost_usd"] for r in rows), 4),
        "rows": rows,
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    text = json.dumps(result, indent=1, ensure_ascii=False) + "\n"
    (REPORT_DIR / f"{run}.json").write_text(text, encoding="utf-8", newline="\n")
    (REPORT_DIR / f"{run}-failures.md").write_text(
        failures_markdown(run, tickets, rows), encoding="utf-8", newline="\n"
    )
    return result


def format_report(r: dict[str, Any]) -> str:
    lines = [f"{r['run_id']}: {r['tickets']} tickets, answers cost ${r['cost_usd']:.4f}"]
    for config, levels in r["by_config"].items():
        for lv, x in levels.items():
            lo, hi = x["interval_95"]
            lines.append(
                f"  {config:<12} {lv} {x['correct']:>2}/{x['n']:<2} ({lo:.0%}-{hi:.0%}) "
                f"invalid {x['invalid']} | {x['mean_output_tokens']} output tokens | {x['mean_latency_s']} s"
            )
    lines.append(f"  levels get harder in order: {r['levels_get_harder_in_order']}")
    lines.append(f"  opus-high against the plan's target band: {r['opus_high_vs_target']}")
    lines.append(f"  wrong for every config (read these): {len(r['all_configs_failed'])}")
    return "\n".join(lines + [f"  PROBLEM {p}" for p in r["problems"]])
