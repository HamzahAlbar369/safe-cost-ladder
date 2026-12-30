"""Rules v3 engine: gold for a case file, and the answer of a reader who misses one step. FICTIONAL.

`solve(file)` applies the policy. `solve(file, miss={step})` applies everything except one step, which gives
the exact wrong answer that mistake produces. A step is "hard" for a ticket only when missing it changes the
answer, so difficulty is measured, not declared,
and a model's wrong answer can be traced to the step it missed.
"""

from __future__ import annotations

from datetime import date, timedelta
from fractions import Fraction

from engine.contracts import (
    AdjudicateGold,
    Adjudication,
    Assessment,
    CaseFile,
    Endorsement,
    Outcome,
    PriorClaim,
    TraceStep,
)
from engine.datagen.rules_engine import UnsupportedCase, round_half_up
from engine.datagen.v3.rules import RulesV3, load_v3

EVIDENCE = {
    "replacement": "a signed assessment replaces the earlier one",
    "supplement": "a signed supplement adds to the assessment",
    "replaced_supplement": "a supplement to a replaced assessment falls with it",
    "unsigned_draft": "an unsigned assessment is ignored",
    "conflicting_reports": "two signed assessments contradict each other",
    "fault_decision": "a final decision on an objection changes the fault share",
    "pending_objection": "an undecided objection changes nothing",
    "report_driver": "the driver is the one in the accident report, not in the customer's message",
    "first_notice": "the first logged notice is the reporting date, not the form",
    "document_log": "the log, not the customer, says which documents arrived",
    "late_proof": "a late reason needs proof in the log",
}
AMENDMENT = {
    "sum_insured_change": "a sum insured endorsement applies",
    "deductible_change": "a deductible endorsement applies",
    "young_driver": "the young driver deductible applies",
    "named_only": "only named drivers are authorised",
    "emergency": "a medical emergency lifts the named-drivers-only limit",
    "waiver": "the first claim waiver applies",
    "waiver_exception": "the waiver does not apply to a young driver",
    "window": "a longer reporting window applies",
    "tp_limit_change": "a third-party limit endorsement applies",
    "not_yet_effective": "an endorsement that starts after the accident is ignored",
    "cancelled": "a cancelled endorsement is ignored",
    "superseded": "the later of two endorsements of one type is used",
    "other_vehicle_endorsement": "an endorsement for another vehicle is ignored",
    "hijri": "a Hijri date is converted with the table",
    "holidays": "public holidays are not business days",
    "deadline_roll": "a reporting deadline on a day off moves to the next business day",
}
HISTORY = {
    "earlier_payments": "earlier payments reduce the sum insured",
    "other_payments": "earlier claims that do not count are left out",
    "repeat_deductible": "earlier claims multiply the deductible",
    "reinstatement": "a reinstatement restores the sum insured",
    "vehicle": "the schedule row of the vehicle in the accident report is used",
    "shared_limit": "several third parties share one limit",
}
GROUPS = {"evidence": EVIDENCE, "amendment": AMENDMENT, "history": HISTORY}
STEPS = EVIDENCE | AMENDMENT | HISTORY
KIND_STEP = {
    "sum_insured": "sum_insured_change",
    "deductible": "deductible_change",
    "young_driver": "young_driver",
    "named_only": "named_only",
    "waiver": "waiver",
    "window": "window",
    "reinstatement": "reinstatement",
    "tp_limit": "tp_limit_change",
}
_NONE: frozenset[str] = frozenset()


class _Solver:
    def __init__(self, f: CaseFile, rules: RulesV3, miss: frozenset[str], hijri_slip: int) -> None:
        self.f, self.r, self.miss, self.slip = f, rules, miss, hijri_slip
        self.v = rules.v1.values()
        self.trace: list[TraceStep] = []
        self.holidays = _NONE if "holidays" in miss else rules.holiday_dates()

    def note(self, rule: str, check: str, fired: bool, detail: str = "") -> bool:
        self.trace.append(TraceStep(rule=rule, check=check, fired=fired, detail=detail))
        return fired

    # --- dates ---------------------------------------------------------------------------------------
    def shown(self, d: date, hijri: bool) -> date:
        """A reader who slips on the Hijri table lands about one month off."""
        return d + timedelta(days=self.slip) if hijri and "hijri" in self.miss else d

    def is_business_day(self, d: date) -> bool:
        return f"{d:%a}".lower() in self.v.business_days and d not in self.holidays

    def business_deadline(self, start: date, n: int) -> date:
        d = start
        while n:
            d += timedelta(days=1)
            n -= self.is_business_day(d)
        return d

    # --- section 14 ----------------------------------------------------------------------------------
    def repair(self) -> tuple[int | None, bool]:
        """(repair cost, contradiction). None = no signed assessment in the file."""
        docs = self.f.assessments
        if "unsigned_draft" in self.miss and any(not a.signed for a in docs):
            last = max((a for a in docs if not a.signed), key=lambda a: a.dated)
            return last.amount_sar, False
        signed = [a for a in docs if a.signed]
        if "replacement" in self.miss:
            signed = [a for a in signed if a.replaces is None]
        replaced = {a.replaces for a in signed if a.replaces}
        main = [a for a in signed if a.supplements is None and a.ref not in replaced]
        if not main:
            return None, False
        if len(main) > 1 and "conflicting_reports" not in self.miss:
            return None, True
        chosen: Assessment = max(main, key=lambda a: a.dated)
        keep = {chosen.ref} | (replaced if "replaced_supplement" in self.miss else set())
        extra = 0
        if "supplement" not in self.miss:
            extra = sum(a.amount_sar for a in signed if a.supplements in keep)
        return chosen.amount_sar + extra, False

    def fault(self) -> int | None:
        f = self.f
        final = [d for d in f.fault_decisions if d.final]
        pending = [d for d in f.fault_decisions if not d.final]
        if pending and "pending_objection" in self.miss:
            return max(pending, key=lambda d: d.dated).share
        if final and "fault_decision" not in self.miss:
            return max(final, key=lambda d: d.dated).share
        return f.report_fault_share

    # --- section 15 ----------------------------------------------------------------------------------
    def endorsement(self, kind: str) -> Endorsement | None:
        if KIND_STEP[kind] in self.miss:
            return None
        live = []
        for e in self.f.endorsements:
            if e.kind != kind:
                continue
            if e.plate not in (None, self.f.plate) and "other_vehicle_endorsement" not in self.miss:
                continue
            early = self.f.accident_date < self.shown(e.effective, e.hijri)
            if early and "not_yet_effective" not in self.miss:
                continue
            ended = e.cancelled_from is not None and self.f.accident_date >= e.cancelled_from
            if ended and "cancelled" not in self.miss:
                continue
            live.append(e)
        if not live:
            return None
        pick = min if "superseded" in self.miss else max
        return pick(live, key=lambda e: self.shown(e.effective, e.hijri))

    # --- section 16 ----------------------------------------------------------------------------------
    def counted_claims(self) -> list[PriorClaim]:
        f = self.f
        if "other_payments" in self.miss:
            return list(f.prior_claims)
        return [
            c
            for c in f.prior_claims
            if c.kind == "own_damage"
            and c.status == "paid"
            and c.plate == f.plate
            and f.policy_start <= c.accident_date <= f.policy_end
            and c.accident_date < f.accident_date
        ]

    # --- decision ------------------------------------------------------------------------------------
    def end(self, decision: str, payout: int, *reasons: str, **inputs) -> Adjudication:
        gold = AdjudicateGold(decision=decision, payout_sar=payout, reasons=reasons, inputs=inputs)  # type: ignore[arg-type]
        return Adjudication(gold=gold, trace=tuple(self.trace))

    def run(self) -> Adjudication:
        f = self.f
        own = f.claim_type == "own_damage"
        outside = not f.policy_start <= f.accident_date <= f.policy_end
        if self.note("S3", "accident outside the policy period", outside, f"{f.accident_date}"):
            return self.end("deny", 0, "R1_POLICY_NOT_IN_FORCE")
        customer_version = f.said_insured_drove and "report_driver" in self.miss
        if own:
            hits = [] if customer_version else self.driver_exclusions()
            if hits:
                return self.end("deny", 0, *hits)
        if self.reported_late():
            return self.end("deny", 0, "R6_LATE_REPORT")
        repair, contradiction = self.repair()
        status = {d.key: d.status for d in f.documents}
        missing = [k for k in self.r.v1.required_documents if status.get(k) != "received"]
        assessed = repair is not None and "damage_assessment" not in missing
        deductible = self.full_deductible(customer_version) if own else 0
        if own and assessed and not contradiction:
            below = repair <= deductible
            if self.note("S16", "repair at or below the full deductible", below, f"{repair} vs {deductible}"):
                return self.end("deny", 0, "R3_BELOW_DEDUCTIBLE")
        if "document_log" in self.miss:
            missing = []
        if repair is None and not contradiction and "damage_assessment" not in missing:
            missing.append("damage_assessment")
        if self.note("S14", "a required document is not logged as received", bool(missing), f"{missing}"):
            return self.end("need_info", 0, *[f"R7_MISSING_{k}" for k in missing])
        if self.note("S14", "two signed assessments contradict each other", contradiction):
            return self.end("need_info", 0, "R7_CONFLICT")
        assert repair is not None
        return self.pay_own(repair, deductible) if own else self.pay_third_party(repair)

    def driver_exclusions(self) -> list[str]:
        f, hits = self.f, []
        if f.licence_expiry < f.accident_date:
            deadline = self.business_deadline(f.accident_date, self.v.od_licence_grace_business_days)
            renewed = f.licence_renewal and self.shown(f.licence_renewal, f.renewal_hijri)
            bad = renewed is None or renewed > deadline
            if self.note("S8", "licence not renewed in time", bad, f"renewed {renewed}, deadline {deadline}"):
                hits.append("R5_OD_invalid_licence")
        allowed = set(self.r.v1.authorised_drivers)
        lifted = f.emergency and "emergency" not in self.miss
        if self.endorsement("named_only") and not lifted:
            allowed = {"insured", "named_driver"}
        bad = f.driver_role not in allowed
        if self.note("S8/S15", "driver not authorised", bad, f"{f.driver_role}; allowed {sorted(allowed)}"):
            hits.append("R5_OD_unauthorised_driver")
        return hits

    def reported_late(self) -> bool:
        f = self.f
        e = self.endorsement("window")
        window = e.value if e and e.value else self.v.reporting_window_days
        deadline = f.accident_date + timedelta(days=window)
        while "deadline_roll" not in self.miss and not self.is_business_day(deadline):
            deadline += timedelta(days=1)
        reported = f.form_date if "first_notice" in self.miss else f.first_notice
        accepted = f.late_reason in self.r.v1.late_report_justifications.accepted
        excused = accepted and (f.late_proof or "late_proof" in self.miss)
        detail = f"reported {reported}, last day {deadline}, excused {excused}"
        return self.note("S10/S17", "reported late", reported > deadline and not excused, detail)

    def full_deductible(self, customer_version: bool) -> int:
        f, p = self.f, self.r.params
        row = f.vehicles[0] if "vehicle" in self.miss else next(x for x in f.vehicles if x.plate == f.plate)
        amount = row.deductible_sar
        if e := self.endorsement("deductible"):
            amount = e.value or 0
        born, on = f.driver_birth, f.accident_date
        age = on.year - born.year - ((on.month, on.day) < (born.month, born.day))
        young = self.endorsement("young_driver")
        young_applies = young is not None and age < p.young_driver_age and not customer_version
        if young and young_applies:
            amount = young.value or 0
        n = len(self.counted_claims())
        if n >= p.repeat_claims and "repeat_deductible" not in self.miss:
            amount *= p.repeat_multiplier
        blocked = young_applies and "waiver_exception" not in self.miss
        if self.endorsement("waiver") and n == 0 and not blocked:
            amount = 0
        self.note("S15/S16", "full deductible", True, f"{amount} (age {age}, {n} earlier claim(s))")
        return amount

    def sum_insured(self) -> int:
        f = self.f
        row = f.vehicles[0] if "vehicle" in self.miss else next(x for x in f.vehicles if x.plate == f.plate)
        total = row.sum_insured_sar
        if e := self.endorsement("sum_insured"):
            total = e.value or 0
        restored = self.endorsement("reinstatement")
        paid = 0
        if "earlier_payments" not in self.miss:
            for c in self.counted_claims():
                if restored and c.accident_date < self.shown(restored.effective, restored.hijri):
                    continue
                paid += c.amount_sar
        self.note("S16", "remaining sum insured", True, f"{total} - {paid} = {total - paid}")
        return total - paid

    def pay_own(self, repair: int, deductible: int) -> Adjudication:
        f, si = self.f, self.sum_insured()
        if si <= 0:
            raise UnsupportedCase("nothing left of the sum insured")
        total_loss = repair * 100 > self.v.etl_pct * si
        base = si if total_loss else repair
        share = {"unknown": 0, "none": 100}.get(f.other_party, self.fault())
        if share is None:
            raise UnsupportedCase("identified other party needs a fault share")
        applied = round_half_up(Fraction(deductible * share, 100))
        payout = base - applied
        self.note("S7", "total loss", total_loss, f"repair {repair} vs {self.v.etl_pct}% of {si}")
        self.note("S7", "payout", True, f"{base} - {deductible} x {share}% = {payout}")
        if payout <= 0:
            raise UnsupportedCase("payout not positive after the deductible test")
        reasons = (
            ["R3_OWN_DAMAGE"] + ["R3_TOTAL_LOSS"] * total_loss + ["R3_SUM_INSURED_CAP"] * (base < repair)
        )
        return self.end(
            "approve" if base >= repair else "partial",
            payout,
            *reasons,
            repair_sar=repair,
            sum_insured_sar=si,
            fault_share=share,
            full_deductible_sar=deductible,
        )

    def pay_third_party(self, damage: int) -> Adjudication:
        f, fault = self.f, self.fault()
        if fault is None:
            raise UnsupportedCase("third-party claim needs a fault share")
        if self.note("S5", "policyholder 0% at fault", fault == 0):
            return self.end("deny", 0, "R4_NO_FAULT")
        e = self.endorsement("tp_limit")
        limit = (e.value or 0) if e else f.tp_limit_sar
        others = 0 if "shared_limit" in self.miss else sum(c.damage_sar for c in f.other_claimants)
        own_part = Fraction(damage * fault, 100)
        total = Fraction((damage + others) * fault, 100)
        capped = total > limit
        payout = round_half_up(own_part * limit / total if capped else own_part)
        detail = f"{damage} x {fault}% = {float(own_part):g}; all claims {float(total):g}; limit {limit}"
        self.note("S5/S16", "third-party limit binds", capped, detail)
        reasons = ["R4_THIRD_PARTY"] + ["R4_CAP"] * capped
        return self.end(
            "approve" if fault == 100 and not capped else "partial",
            payout,
            *reasons,
            repair_sar=damage,
            fault_share=fault,
            limit_sar=limit,
        )


def solve(
    f: CaseFile, rules: RulesV3 | None = None, miss: frozenset[str] = _NONE, hijri_slip: int = 30
) -> Adjudication:
    unknown = miss - STEPS.keys()
    if unknown:
        raise ValueError(f"unknown step(s): {sorted(unknown)}")
    return _Solver(f, rules or load_v3(), miss, hijri_slip).run()


def _outcome(a: Adjudication) -> Outcome:
    return Outcome(decision=a.gold.decision, payout_sar=a.gold.payout_sar)


def same_answer(a: Outcome, b: Outcome, tolerance: int = 1) -> bool:
    """The grader's own test: same decision, payout within 1 SAR."""
    return a.decision == b.decision and abs(a.payout_sar - b.payout_sar) <= tolerance


def hard_steps(f: CaseFile, rules: RulesV3 | None = None) -> dict[str, Outcome]:
    """Every step that changes the answer when a reader misses it, with the wrong answer it gives."""
    gold = _outcome(solve(f, rules))
    out: dict[str, Outcome] = {}
    for step in STEPS:
        for slip in (30, -30) if step == "hijri" else (30,):
            try:
                wrong = _outcome(solve(f, rules, frozenset({step}), slip))
            except UnsupportedCase:
                continue  # no usable wrong answer, so the step is not claimed as hard
            if not same_answer(gold, wrong):
                out[step] = wrong
                break
    return out
