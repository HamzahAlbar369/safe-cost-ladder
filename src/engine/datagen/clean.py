"""Clean L1-L5 tickets for the v3 data (docs/PLAN_V2.md step A, DECISIONS D6.1). FICTIONAL, no paid calls.

The v1 generator stays byte-identical (its data, cassettes and results are frozen). This module drives the
same code with the known defects fixed: caller, driver and claimant never share a name; every violation and
licence line names its subject; typos and code-switching never touch a sentence that carries a claim fact; and
documents never contradict the facts.
Splits also stop sharing wording: each has its own families and phrase index.
`scan` is the permanent QA for all of it.
"""

from __future__ import annotations

import random
import re
from dataclasses import replace

from engine.contracts import Case, Ticket
from engine.datagen import gen as G
from engine.datagen.normalize import normalise
from engine.datagen.rules import load_version
from engine.datagen.templates import bank_ar, bank_en
from engine.datagen.templates import render as R
from engine.datagen.templates.bank_clean import CLEAN

FAMILY_POOLS = {
    "dev": ("en_email", "en_form", "en_sms", "ar_msa_letter", "ar_msa_form", "ar_sa_chat"),
    "heldout": ("en_chat", "en_agent", "en_story", "ar_msa_agent", "ar_msa_story", "ar_sa_voice"),
    "shifted": ("en_voice", "en_broker", "ar_sa_heavy", "ar_mixed_agent"),
}
PHRASE_INDEX = {"dev": 0, "heldout": 1, "shifted": 2}
MIN_FAULT_WHEN_CAUSED = 50  # a violation that caused the accident cannot sit beside a 0% or 25% fault share


def case_defect(case: Case) -> str | None:
    """Why a sampled case would read as self-contradictory, or None."""
    if (
        case.violations
        and case.violation_caused_accident
        and case.fault_share is not None
        and case.fault_share < MIN_FAULT_WHEN_CAUSED
    ):
        return "violation caused the accident but fault share is low"
    if case.licence_status == "none" and "licence_copy" in case.documents:
        return "no licence was ever issued but a licence copy is attached"
    return None


def fix_content(content: G.Content, rng: random.Random) -> bool:
    """Apply the case-level fixes in place. False = the case cannot be repaired; draw another."""
    names = list(range(len(R.NAMES_EN)))
    trio = rng.sample(names, 3)
    content.people |= dict(zip(("name_i", "other_i", "driver_i"), trio, strict=True))
    draft = content.payload.get("draft")
    if draft is None:
        return True
    if draft.case.licence_status == "none":
        kept = tuple(d for d in draft.case.documents if d != "licence_copy")
        draft.case = draft.case.model_copy(update={"documents": kept})
    return case_defect(draft.case) is None


def family(slot: G.Slot, rng: random.Random) -> R.Family:
    pool = [R.BY_ID[i] for i in FAMILY_POOLS[slot.split] if R.BY_ID[i].lang == slot.language]
    fam = rng.choices(pool, weights=[f.weight for f in pool])[0]
    return replace(fam, only=PHRASE_INDEX[slot.split])


def plan(split: str, n: int, rng: random.Random) -> list[G.Slot]:
    """The v1 task mix at any size; in shifted, 1 in 10 is adversarial and 1 in 5 uses rules v2."""
    slots: list[G.Slot] = []
    for task, level, share in G.CELLS:
        k = round(n * share)
        k_ar = round(k * G.AR_SHARE)
        cell = [G.Slot(split, task, level, "ar" if i < k_ar else "en") for i in range(k)]
        rng.shuffle(cell)
        if split == "shifted":
            kinds = G.ADVERSARIAL.get((task, level), [])
            n_adv = min(len(kinds), max(1, k // 10))
            for s, kind in zip(cell, rng.sample(kinds, n_adv), strict=False):
                s.adversarial = kind
            if (task, level) in G.POLICY_CHANGE:
                for s in cell[n_adv : n_adv + k // 5]:
                    s.rules_version = "v2"
        slots += cell
    return slots


def generate(split: str, n: int, seed: int, index: G.DupIndex | None = None) -> list[Ticket]:
    """`n` clean tickets for one split. Ids are left empty for the caller to assign."""
    rules = {v: load_version(v) for v in ("v1", "v2")}
    index = index or G.DupIndex()
    out: list[Ticket] = []
    for i, slot in enumerate(plan(split, n, random.Random(f"{seed}:easy:{split}"))):
        rng = random.Random(f"{seed}:easy:{split}:{i}")
        rs = rules[slot.rules_version]
        for _ in range(200):
            content = G.make_content(slot, rng, rs)
            if not fix_content(content, rng):
                continue
            if "variant" in content.payload:
                content.payload["variant"] = min(PHRASE_INDEX[split], 1)
            fam = family(slot, rng)
            text, gold, meta = G.render_ticket(slot, content, fam, rng, rs, clean=True)
            norm = normalise(text)
            if all(normalise(f) in norm for f in meta.facts) and index.ok(split, slot.task, text):
                break
        else:
            raise RuntimeError(f"could not generate a clean {split}/{slot.task}/{slot.level} ticket")
        index.add(split, slot.task, text)
        out.append(
            Ticket(
                id="",
                split=split,
                task_type=slot.task,
                level=slot.level,
                language=slot.language,
                dialect=fam.dialect,
                template_family=fam.id,
                rules_version=slot.rules_version,
                text=text,
                gold=gold,
                meta=meta,
            )
        )
    return out


# --- QA scans ------------------------------------------------------------------------------------------


def _pattern(template: str) -> re.Pattern[str]:
    parts = re.split(r"\{\w+\}", template.rstrip(".?!؟"))
    return re.compile(r"\S.{0,30}?".join(re.escape(normalise(p)) for p in parts))


def _ambiguous_patterns() -> dict[str, list[re.Pattern[str]]]:
    """Every v1 phrase that bank_clean.py replaced and did not keep."""
    old = {"en": bank_en.S, "msa": bank_ar.MSA, "saudi": bank_ar.SAUDI}
    return {
        reg: [_pattern(p) for key, new in keys.items() for p in old[reg][key] if p not in new]
        for reg, keys in CLEAN.items()
    }


AMBIGUOUS = _ambiguous_patterns()


def _names_in(text: str, language: str) -> set[str]:
    names = R.NAMES_AR if language == "ar" else R.NAMES_EN
    return {n for n in names if re.search(rf"(?<!\w){re.escape(n)}(?!\w)", text)}


def _caller_is_named(t: Ticket) -> bool:
    """The caller's own name shows in an agent/broker header, or as a signature line of its own."""
    lines = t.text.splitlines()
    in_header = R.BY_ID[t.template_family].frame in ("agent", "broker", "mixed_agent")
    return (in_header and bool(_names_in(lines[0], t.language))) or lines[-1] in _names_in(
        lines[-1], t.language
    )


def scan(tickets: list[Ticket]) -> dict[str, list[str]]:
    """Ticket positions (or ids) per defect; every list must be empty."""
    out: dict[str, list[str]] = {
        "shared_name": [],
        "unclear_subject": [],
        "damaged_fact_sentence": [],
        "contradictory_case": [],
    }
    for i, t in enumerate(tickets):
        ref, case, norm = t.id or str(i), t.meta.case, normalise(t.text)
        if any(normalise(f) not in norm for f in t.meta.facts):
            out["damaged_fact_sentence"].append(ref)
        if case is None or t.meta.adversarial_kind == "garbled_or_empty":
            continue
        if case_defect(case):
            out["contradictory_case"].append(ref)
        if t.task_type == "adjudicate":
            people = sum((case.driver != "insured", case.claim_type == "third_party_claim"))
            people += _caller_is_named(t)
            if len(_names_in(t.text, t.language)) < people:
                out["shared_name"].append(ref)
        fam = R.BY_ID[t.template_family]
        if any(p.search(norm) for p in AMBIGUOUS[fam.register]):
            out["unclear_subject"].append(ref)
    return out
