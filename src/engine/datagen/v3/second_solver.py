"""A second, separately structured solver for rules v3, used only to check engine.py (docs/PLAN_V2.md step B).

It was written from the policy text (sections 5-18), not from engine.py, and shares no code with it: it reads
plain JSON and the raw YAML, builds a set of dates instead of walking to a deadline, applies endorsements by
replaying them in date order, and does money in hundredths. FICTIONAL.
"""

from __future__ import annotations

from datetime import date, timedelta
from functools import cache
from typing import Any

import yaml

from engine.datagen.rules import RULES_V1
from engine.datagen.v3.rules import RULES_V3

FRIDAY, SATURDAY = 4, 5


@cache
def _numbers() -> dict[str, Any]:
    old = yaml.safe_load(RULES_V1.read_text(encoding="utf-8"))
    new = yaml.safe_load(RULES_V3.read_text(encoding="utf-8"))
    closed: set[date] = set()
    for h in new["holidays"]:
        d = h["from"]
        while d <= h["to"]:
            closed.add(d)
            d += timedelta(days=1)
    day, last = date(2025, 1, 1), date(2027, 12, 31)
    working = []
    while day <= last:
        if day.weekday() not in (FRIDAY, SATURDAY) and day not in closed:
            working.append(day)
        day += timedelta(days=1)
    p = {k: v["value"] for k, v in old["params"].items()}
    return {
        "working": working,
        "grace": p["od_licence_grace_business_days"],
        "window": p["reporting_window_days"],
        "etl": p["etl_pct"],
        "authorised": set(old["authorised_drivers"]),
        "accepted": set(old["late_report_justifications"]["accepted"]),
        "required": set(old["required_documents"]),
        **new["params"],
    }


def _d(s: str) -> date:
    return date.fromisoformat(s)


def _riyals(hundredths: int, divisor: int = 100) -> int:
    """Round half up."""
    return (2 * hundredths + divisor) // (2 * divisor)


def _terms(f: dict[str, Any]) -> dict[str, Any]:
    """Policy terms on the accident date: the schedule row, then each endorsement in force, oldest first."""
    accident = _d(f["accident_date"])
    row = {v["plate"]: v for v in f["vehicles"]}[f["plate"]]
    terms: dict[str, Any] = {
        "sum_insured": row["sum_insured_sar"],
        "deductible": row["deductible_sar"],
        "tp_limit": f["tp_limit_sar"],
        "window": _numbers()["window"],
    }
    for e in sorted(f["endorsements"], key=lambda e: e["effective"]):
        in_force = _d(e["effective"]) <= accident and not (
            e["cancelled_from"] and _d(e["cancelled_from"]) <= accident
        )
        if in_force and (e["plate"] or f["plate"]) == f["plate"]:
            terms[e["kind"]] = e["effective"] if e["value"] is None else e["value"]
    return terms


def _damage(f: dict[str, Any]) -> list[int]:
    """Totals of the signed assessments still standing: none, one, or several that contradict."""
    totals = {a["ref"]: a["amount_sar"] for a in f["assessments"] if a["signed"] and a["supplements"] is None}
    for a in f["assessments"]:
        if a["signed"] and a["supplements"] in totals:
            totals[a["supplements"]] += a["amount_sar"]
    for a in f["assessments"]:
        if a["signed"] and a["replaces"]:
            totals.pop(a["replaces"], None)
    return list(totals.values())


def answer(f: dict[str, Any]) -> tuple[str, int]:
    """(decision, payout) for a case file given as plain JSON data."""
    n = _numbers()
    accident = _d(f["accident_date"])
    own = f["claim_type"] == "own_damage"
    if accident < _d(f["policy_start"]) or accident > _d(f["policy_end"]):
        return "deny", 0
    terms = _terms(f)

    if own:
        if _d(f["licence_expiry"]) < accident:
            allowed_until = [d for d in n["working"] if d > accident][n["grace"] - 1]
            if f["licence_renewal"] is None or _d(f["licence_renewal"]) > allowed_until:
                return "deny", 0
        restricted = "named_only" in terms and not f["emergency"]
        if f["driver_role"] not in ({"insured", "named_driver"} if restricted else n["authorised"]):
            return "deny", 0

    last_day = accident + timedelta(days=terms["window"])
    on_time_until = next(d for d in n["working"] if d >= last_day)
    if _d(f["first_notice"]) > on_time_until and not (f["late_proof"] and f["late_reason"] in n["accepted"]):
        return "deny", 0

    arrived = {d["key"] for d in f["documents"] if d["status"] == "received"}
    totals = _damage(f)
    counted = [
        c
        for c in f["prior_claims"]
        if (c["kind"], c["status"], c["plate"]) == ("own_damage", "paid", f["plate"])
        and f["policy_start"] <= c["accident_date"] < f["accident_date"]
    ]
    deductible = terms["deductible"]
    if own:
        birthday = f["driver_birth"][5:]
        years = accident.year - int(f["driver_birth"][:4]) - (f["accident_date"][5:] < birthday)
        is_young = "young_driver" in terms and years < n["young_driver_age"]
        deductible = terms["young_driver"] if is_young else deductible
        if len(counted) >= n["repeat_claims"]:
            deductible *= n["repeat_multiplier"]
        if "waiver" in terms and not counted and not is_young:
            deductible = 0
        if "damage_assessment" in arrived and len(totals) == 1 and totals[0] <= deductible:
            return "deny", 0

    if n["required"] - arrived or len(totals) != 1:
        return "need_info", 0
    damage = totals[0]
    finals = sorted((d["dated"], d["share"]) for d in f["fault_decisions"] if d["final"])
    share = finals[-1][1] if finals else f["report_fault_share"]

    if own:
        since = terms.get("reinstatement", "")
        left = terms["sum_insured"] - sum(c["amount_sar"] for c in counted if c["accident_date"] >= since)
        if f["other_party"] == "unknown":
            share = 0
        elif f["other_party"] == "none":
            share = 100
        if damage * 100 > left * n["etl"]:
            return ("partial" if left < damage else "approve"), left - _riyals(deductible * share)
        return "approve", damage - _riyals(deductible * share)

    if share == 0:
        return "deny", 0
    everyone = damage + sum(c["damage_sar"] for c in f["other_claimants"])
    if everyone * share > terms["tp_limit"] * 100:
        return "partial", _riyals(terms["tp_limit"] * damage, everyone)
    return ("approve" if share == 100 else "partial"), _riyals(damage * share)
