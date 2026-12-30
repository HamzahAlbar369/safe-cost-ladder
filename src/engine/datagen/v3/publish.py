"""Files for step C's gate: the policy text, 40 dev tickets for Hamzah to review, and a check at scale."""

from __future__ import annotations

import json
import os
import random
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from typing import Any

from engine.contracts import CaseFile, CaseTicket
from engine.datagen import clean
from engine.datagen.rules_engine import UnsupportedCase
from engine.datagen.v3 import generate as V
from engine.datagen.v3 import second_solver
from engine.datagen.v3.engine import STEPS, solve
from engine.datagen.v3.rules import POLICY_V3, render_policy_v3
from engine.datagen.v3.sampler import draw
from engine.llm.pricing import ROOT

REVIEW_SEED = 20261230  # for review and tuning only: the recorded splits will use a new seed
CHECK_SEED = 20261231
REVIEW_DIR = ROOT / "data" / "review" / "v3"
REPORT = ROOT / "reports" / "v2" / "casefiles.json"
PER_LEVEL = {"dev": 150, "heldout": 150, "shifted": 75}
EASY = {"dev": 240, "heldout": 240, "shifted": 120}
FICTION = "> FICTIONAL insurer, policy, people and claims. Dev-style tickets only; held-out is never shown."


def review_tickets() -> list[CaseTicket]:
    return [t for level in V.LEVELS for t in V.generate_level("dev", level, 10, REVIEW_SEED)]


def write_review(tickets: list[CaseTicket]) -> None:
    REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    blind = [
        "# 40 case files to review (no answers)",
        "",
        FICTION,
        "",
        "Decide each one with `data/rules/policy_v3.en.md`, then compare with `answers.md`.",
        "Mark a ticket as defective if two answers are defensible or a sentence is unclear.",
        "",
    ]
    answers = ["# Answers to the 40 case files", "", FICTION, ""]
    for t in tickets:
        blind += [f"## {t.id}", "", "```text", t.text, "```", "", "My answer:", ""]
        g = t.gold
        answers += [
            f"## {t.id}",
            "",
            f"**{g.decision}, SAR {g.payout_sar:,}** ({', '.join(g.reasons)})",  # type: ignore[union-attr]
            "",
        ]
        answers += [f"- {s.check}: {'yes' if s.fired else 'no'}. {s.detail}".rstrip() for s in t.meta.trace]
        answers += ["", "| Hard step | Answer if missed |", "|---|---|"]
        answers += [
            f"| {STEPS[k]} | {w.decision}, SAR {w.payout_sar:,} |" for k, w in t.meta.if_missed.items()
        ]
        answers += ["", "Verdict: ☐ agree ☐ defective, because:", ""]
    for name, lines in (("tickets.md", blind), ("answers.md", answers)):
        (REVIEW_DIR / name).write_text("\n".join(lines), encoding="utf-8", newline="\n")
    data = "".join(t.model_dump_json() + "\n" for t in tickets)
    (REVIEW_DIR / "tickets.jsonl").write_text(data, encoding="utf-8", newline="\n")


def _bank_job(args: tuple[str, str, int]) -> tuple[str, str, dict[str, int], dict[str, Any]]:
    split, level, n = args
    if level == "easy":
        easy = clean.generate(split, n, CHECK_SEED)
        return split, level, {k: len(v) for k, v in clean.scan(easy).items()}, {"tickets": len(easy)}
    tickets = V.generate_level(split, level, n, CHECK_SEED)
    problems = {k: len(v) for k, v in V.check(tickets).items()}
    return split, level, problems, V.summary(tickets)[level]


def agreement(seed: int, n: int) -> dict[str, int]:
    """Compare the two solvers on `n` decidable random files of every level, not only on accepted tickets."""
    rng = random.Random(f"{seed}:agreement")
    out: Counter[str] = Counter({"cases": 0, "disagreements": 0})
    while out["cases"] < n:
        level = rng.choice(V.LEVELS)
        own = rng.random() < 0.75
        f: CaseFile = draw(rng, level, own, rng.choice(("", "deny", "need_info")))
        try:
            gold = solve(f).gold
        except UnsupportedCase:
            continue
        out["cases"] += 1
        out[f"decision_{gold.decision}"] += 1
        out["disagreements"] += second_solver.answer(f.model_dump(mode="json")) != (
            gold.decision,
            gold.payout_sar,
        )
    return dict(sorted(out.items()))


def _agree_job(seed: int) -> dict[str, int]:
    return agreement(seed, 2_500)


def scale_check() -> dict[str, Any]:
    """1,500 case files and 600 clean L1-L5 tickets in memory, plus 10,000 random files for the two solvers.
    Counts only, so nothing from a held-out draw is shown."""
    jobs = [(s, lv, n) for lv in reversed(V.LEVELS) for s, n in PER_LEVEL.items()]
    jobs += [(s, "easy", n) for s, n in EASY.items()]
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        agree: Counter[str] = Counter()
        parts = [pool.submit(_agree_job, CHECK_SEED + i) for i in range(4)]
        banks = list(pool.map(_bank_job, jobs))
        for p in parts:
            agree.update(p.result())
    problems: dict[str, Counter[str]] = {"case_files": Counter(), "clean_l1_l5": Counter()}
    for _, level, found, _ in banks:
        problems["clean_l1_l5" if level == "easy" else "case_files"].update(found)
    ok = not agree["disagreements"] and not any(sum(c.values()) for c in problems.values())
    return {
        "pass": ok,
        "seed": CHECK_SEED,
        "solver_agreement": dict(sorted(agree.items())),
        "problems": {k: dict(sorted(c.items())) for k, c in problems.items()},
        "tickets": {f"{s}/{lv}": info for s, lv, _, info in sorted(banks, key=lambda b: (b[0], b[1]))},
    }


def write_policy() -> None:
    POLICY_V3.write_text(render_policy_v3(), encoding="utf-8", newline="\n")


def write_report(report: dict[str, Any]) -> None:
    REPORT.write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
