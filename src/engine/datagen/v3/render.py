"""Case file -> ticket text, with a span for every deciding fact (docs/PLAN_V2.md step C). FICTIONAL.

There are no typos or reordered sentences here: a hard ticket must be hard because of its facts. Documents are
shuffled (the customer's message stays first) and padded with papers that change nothing.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field, replace
from datetime import date
from typing import Any

from engine.contracts import CaseFile, Span
from engine.datagen.clean import FAMILY_POOLS
from engine.datagen.templates import render as R
from engine.datagen.v3 import bank as B
from engine.datagen.v3.rules import load_v3

SPLITS = ("dev", "heldout", "shifted")
NOISE_DOCS = {"L6": (1, 3), "L7": (0, 2), "L8": (0, 2), "L9": (3, 6)}
OTHER_LANGUAGE = {"L6": 0.0, "L7": 0.0, "L8": 0.0, "L9": 0.35}  # share of documents in the other language
HEADERS = {"dev": "=== {title} ===", "heldout": "[Document {n}: {title}]", "shifted": "## {title}"}


@dataclass
class Line:
    text: str
    facts: tuple[str, ...] = ()


@dataclass
class Doc:
    kind: str
    lang: str
    lines: list[Line] = field(default_factory=list)


class _Writer:
    """Picks this split's wording and formats values for one document language."""

    def __init__(self, f: CaseFile, split: str, lang: str, rng: random.Random) -> None:
        self.f, self.lang, self.rng, self.i = f, lang, rng, SPLITS.index(split)
        pool = [R.BY_ID[x] for x in FAMILY_POOLS[split] if R.BY_ID[x].lang == lang]
        self.fam = replace(rng.choice(pool), arabic_digits=False)
        self.names = R.NAMES_AR if lang == "ar" else R.NAMES_EN

    def label(self, key: str, **slots: str) -> str:
        return B.LABELS[self.lang][key][self.i].format(**slots)

    def day(self, d: date, hijri: bool = False) -> str:
        if hijri:
            y, m, dd = load_v3().to_hijri(d)
            return f"{dd}/{m}/{y}" + ("هـ" if self.lang == "ar" else " AH")
        return R.fmt_date(d, self.fam)

    def sar(self, n: int) -> str:
        return R.fmt_amount(n, self.fam)

    def line(self, key: str, facts: tuple[str, ...] = (), **slots: Any) -> Line:
        options = (B.AR if self.lang == "ar" else B.EN)[key]
        per_split = len(options) // len(SPLITS)
        return Line(options[self.i * per_split + self.rng.randrange(per_split)].format(**slots), facts)


def _message(w: _Writer) -> list[Line]:
    f = w.f
    key = "ask" if f.claimant is None else "ask_tp"
    out = [w.line(key, ("policy_number", "claim_type"), pn=f.policy_number)]
    if f.said_insured_drove:
        out.append(w.line("said_driver", ("said_insured_drove",)))
    if f.late_reason:
        out.append(w.line(f"reason_{f.late_reason}", ("late_reason",)))
    if any(d.status != "received" for d in f.documents) or w.rng.random() < 0.5:
        out.append(w.line("sent_all"))
    return out


def _schedule(w: _Writer) -> list[Line]:
    f = w.f
    out = [
        w.line(
            "schedule",
            ("policy_number", "policy_start", "policy_end"),
            pn=f.policy_number,
            start=w.day(f.policy_start),
            end=w.day(f.policy_end),
        ),
        w.line("insured", ("insured",), insured=w.names[f.insured]),
        w.line(
            "named_drivers",
            tuple(f"named_drivers.{i}" for i in range(len(f.named_drivers))),
            names=w.label("and").join(w.names[i] for i in f.named_drivers),
        ),
    ]
    for i, v in enumerate(f.vehicles):
        keys = ("plate", "model", "sum_insured_sar", "deductible_sar")
        out.append(
            w.line(
                "vehicle",
                tuple(f"vehicles.{i}.{k}" for k in keys),
                plate=v.plate,
                model=v.model,
                si=w.sar(v.sum_insured_sar),
                ded=w.sar(v.deductible_sar),
            )
        )
    if f.claim_type == "third_party_claim":
        out.append(w.line("tp_limit", ("tp_limit_sar",), limit=w.sar(f.tp_limit_sar)))
    return out


def _endorsement(w: _Writer, i: int) -> list[Line]:
    e, at = w.f.endorsements[i], f"endorsements.{i}"
    value = "" if e.value is None else str(e.value) if e.kind == "window" else w.sar(e.value)
    out = [
        w.line(
            "end_head",
            (f"{at}.number", f"{at}.issued", f"{at}.effective"),
            no=e.number,
            issued=w.day(e.issued),
            eff=w.day(e.effective, e.hijri),
        ),
        w.line(
            f"end_{e.kind}", (f"{at}.kind",) + ((f"{at}.value",) if e.value is not None else ()), value=value
        ),
        w.line("end_plate" if e.plate else "end_all", (f"{at}.plate",), plate=e.plate),
    ]
    if e.cancelled_from:
        out.append(
            w.line("end_cancelled", (f"{at}.cancelled_from",), no=e.number, cancel=w.day(e.cancelled_from))
        )
    return out


def _report(w: _Writer) -> list[Line]:
    f = w.f
    out = [
        w.line(
            "report",
            ("report_number", "report_source", "accident_date"),
            rn=f.report_number,
            src=w.label(f"src_{f.report_source}"),
            acc=w.day(f.accident_date),
        ),
        w.line("report_vehicle", ("plate",), plate=f.plate),
        w.line(
            "report_driver",
            ("driver", "driver_role"),
            driver=w.names[f.driver],
            relation=w.label(f"role_{f.driver_role}"),
        ),
        w.line(f"party_{f.other_party}", ("other_party",)),
    ]
    if f.report_fault_share is not None:
        out.append(w.line("fault", ("report_fault_share",), share=f.report_fault_share))
    if f.emergency:
        out.append(w.line("emergency", ("emergency",)))
    return out


def _licence(w: _Writer) -> list[Line]:
    f = w.f
    out = [
        w.line(
            "licence",
            ("driver_birth", "licence_expiry"),
            driver=w.names[f.driver],
            born=w.day(f.driver_birth),
            exp=w.day(f.licence_expiry),
        )
    ]
    if f.licence_renewal:
        out.append(w.line("renewal", ("licence_renewal",), ren=w.day(f.licence_renewal, f.renewal_hijri)))
    return out


def _objection(w: _Writer, i: int) -> list[Line]:
    d, at = w.f.fault_decisions[i], f"fault_decisions.{i}"
    return [
        w.line(
            "objection_final" if d.final else "objection_pending",
            (f"{at}.dated", f"{at}.share", f"{at}.final"),
            rn=w.f.report_number,
            day=w.day(d.dated),
            share=d.share,
        )
    ]


def _assessment(w: _Writer, i: int) -> list[Line]:
    f, a, at = w.f, w.f.assessments[i], f"assessments.{i}"
    whose = w.label("whose_own") if f.claimant is None else w.label("whose_tp", name=w.names[f.claimant])
    facts = (f"{at}.ref", f"{at}.dated", f"{at}.amount_sar")
    slots = {"ref": a.ref, "day": w.day(a.dated), "amt": w.sar(a.amount_sar), "whose": whose}
    if a.supplements:
        out = [w.line("supplement", (*facts, f"{at}.supplements"), old=a.supplements, **slots)]
    else:
        out = [w.line("assessment", facts, **slots)]
    if a.replaces:
        out.append(w.line("replaces", (f"{at}.replaces",), old=a.replaces))
    out.append(w.line("signed" if a.signed else "unsigned", (f"{at}.signed",)))
    return out


def _log(w: _Writer) -> list[Line]:
    f = w.f
    same = f.first_notice == f.form_date
    channel = w.label("form_channel" if same else w.rng.choice(["phone", "app"]))
    out = [
        w.line("notice", ("first_notice",), day=w.day(f.first_notice), channel=channel),
        w.line("form", ("form_date",), day=w.day(f.form_date)),
    ]
    for i, d in enumerate(f.documents):
        out.append(
            w.line(
                "doc_line",
                (f"documents.{i}.key", f"documents.{i}.status"),
                doc=w.label(d.key),
                status=w.label(d.status),
            )
        )
    if f.late_reason:
        out.append(w.line("proof_yes" if f.late_proof else "proof_no", ("late_proof",)))
    return out


def _history(w: _Writer) -> list[Line]:
    keys = ("number", "accident_date", "kind", "status", "amount_sar", "plate")
    return [
        w.line(
            "prior",
            tuple(f"prior_claims.{i}.{k}" for k in keys),
            no=c.number,
            kind=w.label(c.kind),
            plate=c.plate,
            day=w.day(c.accident_date),
            status=w.label(c.status),
            amt=w.label(f"amt_{c.status}", amt=w.sar(c.amount_sar)),
        )
        for i, c in enumerate(w.f.prior_claims)
    ]


def _claimants(w: _Writer) -> list[Line]:
    f = w.f
    assert f.claimant is not None
    out = [w.line("claimant", ("claimant", "claim_type"), name=w.names[f.claimant])]
    for i, c in enumerate(f.other_claimants):
        out.append(
            w.line(
                "other_claimant",
                (f"other_claimants.{i}.name", f"other_claimants.{i}.damage_sar"),
                name=w.names[c.name],
                amt=w.sar(c.damage_sar),
            )
        )
    return out


def _with_article(text: str) -> str:
    """Arabic: "لـ" + "مركبة" is written joined."""
    return text.replace("لـمركبة", "لمركبة").replace("لـسيارة", "لسيارة")


def render(
    f: CaseFile, level: str, split: str, lang: str, rng: random.Random
) -> tuple[str, tuple[Span, ...], dict[str, int | str]]:
    """(text, spans, measured dials)."""

    def writer() -> _Writer:
        other = "en" if lang == "ar" else "ar"
        return _Writer(f, split, other if rng.random() < OTHER_LANGUAGE[level] else lang, rng)

    docs: list[Doc] = []

    def add(kind: str, make, *args: int, w: _Writer | None = None) -> None:
        w = w or writer()
        docs.append(Doc(kind, w.lang, make(w, *args)))

    add("message", _message, w=_Writer(f, split, lang, rng))
    add("schedule", _schedule)
    for i in range(len(f.endorsements)):
        add("endorsement", _endorsement, i)
    add("report", _report)
    add("licence", _licence)
    for i in range(len(f.fault_decisions)):
        add("objection", _objection, i)
    for i in range(len(f.assessments)):
        add("assessment", _assessment, i)
    add("log", _log)
    if f.prior_claims:
        add("history", _history)
    if f.claimant is not None:
        add("claimants", _claimants)
    n_noise = rng.randint(*NOISE_DOCS[level])
    first = f.assessments[0].amount_sar
    for j in rng.sample(range(6), n_noise):
        w = writer()
        quote = w.sar(max(200, round(first * rng.uniform(0.6, 1.4) / 50) * 50))
        text = B.NOISE[w.lang][w.i][j].format(quote=quote, years=rng.randrange(3, 10))
        docs.append(Doc("noise", w.lang, [Line(text)]))
    rest = docs[1:]
    rng.shuffle(rest)
    docs = [docs[0], *rest]

    text, spans = "", []
    for n, d in enumerate(docs, 1):
        title = B.TITLES[d.lang][d.kind][SPLITS.index(split)]
        text += ("\n\n" if text else "") + HEADERS[split].format(n=n, title=title)
        for line in d.lines:
            text += "\n"
            start = len(text)
            text += _with_article(line.text)
            spans += [Span(fact=x, start=start, end=len(text)) for x in line.facts]
    languages = sorted({d.lang for d in docs})
    dials: dict[str, int | str] = {
        "documents": len(docs),
        "distractors": n_noise,
        "characters": len(text),
        "languages": "+".join(languages),
    }
    return text, tuple(spans), dials
