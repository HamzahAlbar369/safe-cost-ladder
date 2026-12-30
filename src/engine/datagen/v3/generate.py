"""Draw case-file tickets (L6-L9) and check them. FICTIONAL; no model is called anywhere in this module."""

from __future__ import annotations

import random
from collections import Counter
from collections.abc import Iterable
from datetime import date
from typing import Any

from engine.contracts import CaseFile, CaseMeta, CaseTicket, Outcome
from engine.datagen import gen as G
from engine.datagen.normalize import normalise
from engine.datagen.templates import render as R
from engine.datagen.v3 import second_solver
from engine.datagen.v3.engine import GROUPS, hard_steps, same_answer, solve
from engine.datagen.v3.render import render
from engine.datagen.v3.rules import load_v3
from engine.datagen.v3.sampler import STEP_RANGE, combination, sample, split_of

LEVELS = ("L6", "L7", "L8", "L9")
ARABIC_SHARE = 0.3
# (own damage?, decision, weight) per level.
MIX: dict[str, tuple[tuple[bool, str, int], ...]] = {
    "L6": (
        (True, "approve", 6),
        (True, "deny", 4),
        (True, "need_info", 4),
        (True, "partial", 2),
        (False, "partial", 4),
    ),
    "L7": (
        (True, "approve", 7),
        (True, "deny", 6),
        (True, "need_info", 4),
        (True, "partial", 1),
        (False, "partial", 2),
    ),
    "L8": (
        (True, "approve", 7),
        (True, "partial", 4),
        (True, "deny", 3),
        (True, "need_info", 2),
        (False, "partial", 4),
    ),
    "L9": (
        (True, "approve", 8),
        (True, "partial", 4),
        (True, "deny", 3),
        (True, "need_info", 2),
        (False, "partial", 3),
    ),
}


def slots(level: str, n: int, rng: random.Random) -> list[tuple[bool, str, str]]:
    """(own damage?, decision, language) for n tickets, following MIX as closely as n allows."""
    mix = MIX[level]
    total = sum(w for *_, w in mix)
    exact = [n * w / total for *_, w in mix]
    counts = [int(x) for x in exact]
    for i in sorted(range(len(mix)), key=lambda i: counts[i] - exact[i])[: n - sum(counts)]:
        counts[i] += 1
    out = [(own, dec) for (own, dec, _), k in zip(mix, counts, strict=True) for _ in range(k)]
    rng.shuffle(out)
    n_ar = round(n * ARABIC_SHARE)
    return [(own, dec, "ar" if i < n_ar else "en") for i, (own, dec) in enumerate(out)]


def generate_level(split: str, level: str, n: int, seed: int) -> list[CaseTicket]:
    """`n` tickets of one level. Deterministic, and independent of the other levels and splits."""
    rng_plan = random.Random(f"{seed}:case:{split}:{level}")
    used: Counter[str] = Counter()
    plan = slots(level, n, rng_plan)
    per_cell = Counter((own, dec) for own, dec, _ in plan)
    index = G.DupIndex()
    out = []
    for i, (own, decision, lang) in enumerate(plan):
        rng = random.Random(f"{seed}:case:{split}:{level}:{i}")
        cap = max(2, per_cell[own, decision] // 2)
        f, steps = sample(rng, level, split, decision, own, used, cap)
        text, spans, dials = render(f, level, split, lang, rng)
        if not index.ok(split, "adjudicate", text):
            raise RuntimeError("duplicate case file")
        index.add(split, "adjudicate", text)
        adj = solve(f)
        out.append(
            CaseTicket(
                id=f"{split}-{level}-{i + 1:04d}",
                split=split,  # type: ignore[arg-type]
                task_type="adjudicate",
                level=level,  # type: ignore[arg-type]
                language=lang,  # type: ignore[arg-type]
                dialect="none" if lang == "en" else "saudi" if split == "shifted" else "msa",
                template_family=f"case_{split}_{lang}",
                rules_version="v3",
                text=text,
                gold=adj.gold,
                meta=CaseMeta(
                    rule_ids=tuple(dict.fromkeys(s.rule for s in adj.trace if s.fired)),
                    trace=adj.trace,
                    design=combination(f, steps, decision),
                    file=f,
                    steps=tuple(steps),
                    if_missed=steps,
                    spans=spans,
                    dials=dials,
                ),
            )
        )
    return out


# --- QA --------------------------------------------------------------------------------------------------


def stated_facts(f: CaseFile) -> dict[str, Any]:
    """Every fact the ticket has to state, as path -> value. Facts that are absent (no renewal, no
    emergency, ...) are left out: the rules treat silence as "did not happen"."""
    out: dict[str, Any] = {}

    def walk(path: str, value: Any) -> None:
        if isinstance(value, dict):
            for k, v in value.items():
                walk(f"{path}.{k}" if path else k, v)
        elif isinstance(value, tuple | list):
            for i, v in enumerate(value):
                walk(f"{path}.{i}", v)
        elif value is not None or path.endswith(".plate"):
            out[path] = value

    walk("", f.model_dump())
    own = f.claim_type == "own_damage"
    skip = {"hijri", "renewal_hijri"} | ({"tp_limit_sar"} if own else set())
    for flag in ("emergency", "said_insured_drove"):
        if not getattr(f, flag):
            skip.add(flag)
    if f.late_reason is None:
        skip.add("late_proof")
    return {k: v for k, v in out.items() if k.rsplit(".", 1)[-1] not in skip}


_NAMES = ("insured", "driver", "claimant", "named_drivers", "other_claimants")


def _surface(path: str, value: Any, f: CaseFile, text: str) -> bool:
    """Is the value itself readable in its span? Labels (kinds, statuses, yes/no) are worded, not literal."""
    norm = normalise(text)
    head, _, rest = path.partition(".")
    if head in _NAMES and (not rest or rest.isdigit() or rest.endswith("name")):
        return any(names[value] in text for names in (R.NAMES_EN, R.NAMES_AR))
    if isinstance(value, date):
        i = int(rest.split(".")[0]) if rest and rest[0].isdigit() else 0
        hijri = (head == "endorsements" and rest.endswith("effective") and f.endorsements[i].hijri) or (
            head == "licence_renewal" and f.renewal_hijri
        )
        if hijri:
            y, m, d = load_v3().to_hijri(value)
            return f"{d}/{m}/{y}" in text
        return value.isoformat() in norm
    if isinstance(value, bool) or value is None:
        return bool(text.strip())
    if isinstance(value, int):
        return str(value) in norm
    literal = ("plate", "number", "ref", "replaces", "supplements", "model")
    return normalise(value) in norm if path.endswith(literal) else bool(text.strip())


def check(tickets: Iterable[CaseTicket]) -> dict[str, list[str]]:
    """Ticket ids per problem; every list must be empty (the step C gate)."""
    out: dict[str, list[str]] = {
        "solvers_disagree": [],
        "hard_step_without_effect": [],
        "steps_outside_level_range": [],
        "fact_not_in_text": [],
        "combination_in_wrong_split": [],
        "implausible_objection": [],
        "duplicate_text": [],
        "unfilled_placeholder": [],
    }
    seen: set[str] = set()
    for t in tickets:
        f, m = t.meta.file, t.meta
        gold = Outcome(decision=t.gold.decision, payout_sar=t.gold.payout_sar)  # type: ignore[union-attr]
        if second_solver.answer(f.model_dump(mode="json")) != (gold.decision, gold.payout_sar):
            out["solvers_disagree"].append(t.id)
        fresh = hard_steps(f)
        if fresh != m.if_missed or any(same_answer(gold, w) for w in m.if_missed.values()):
            out["hard_step_without_effect"].append(t.id)
        lo, hi = STEP_RANGE[t.level]
        if not lo <= len(m.steps) <= hi:
            out["steps_outside_level_range"].append(t.id)
        at: dict[str, list[str]] = {}
        for s in m.spans:
            at.setdefault(s.fact, []).append(t.text[s.start : s.end])
        for path, value in stated_facts(f).items():
            if not at.get(path) or not all(_surface(path, value, f, x) for x in at[path]):
                out["fact_not_in_text"].append(f"{t.id}:{path}")
        if split_of(m.design) not in (None, t.split):
            out["combination_in_wrong_split"].append(t.id)
        shares = [f.report_fault_share] + [d.share for d in f.fault_decisions if d.final]
        if any(not d.final and d.share >= max(s or 0 for s in shares) for d in f.fault_decisions):
            out["implausible_objection"].append(t.id)
        if t.text in seen:
            out["duplicate_text"].append(t.id)
        seen.add(t.text)
        if "{" in t.text or "None" in t.text:
            out["unfilled_placeholder"].append(t.id)
    return out


def summary(tickets: list[CaseTicket]) -> dict[str, Any]:
    """Counts only, so it can be printed for the held-out split too."""

    def mean(xs: list[int]) -> float:
        return round(sum(xs) / len(xs), 1)

    out: dict[str, Any] = {}
    for level in LEVELS:
        ts = [t for t in tickets if t.level == level]
        if not ts:
            continue
        out[level] = {
            "tickets": len(ts),
            "decisions": dict(sorted(Counter(t.gold.decision for t in ts).items())),  # type: ignore[union-attr]
            "arabic": sum(t.language == "ar" for t in ts),
            "combinations": len({t.meta.design for t in ts}),
            "mean_hard_steps": mean([len(t.meta.steps) for t in ts]),
            "mean_documents": mean([int(t.meta.dials["documents"]) for t in ts]),
            "mean_characters": mean([int(t.meta.dials["characters"]) for t in ts]),
            "groups": {g: sum(any(s in k for s in t.meta.steps) for t in ts) for g, k in GROUPS.items()},
        }
    return out
