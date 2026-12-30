"""Steps B and C: rules v3, the two solvers, and case-file tickets (docs/PLAN_V2.md, D6.2, D6.3)."""

from __future__ import annotations

import random
from datetime import date, timedelta

import pytest

from engine.contracts import (
    Assessment,
    Case,
    CaseFile,
    CaseTicket,
    Endorsement,
    FaultDecision,
    LoggedDocument,
    Outcome,
    PriorClaim,
    Vehicle,
)
from engine.datagen.rules_engine import UnsupportedCase, adjudicate
from engine.datagen.v3 import generate as V
from engine.datagen.v3 import publish, second_solver
from engine.datagen.v3.engine import STEPS, hard_steps, solve
from engine.datagen.v3.rules import POLICY_V3, load_v1, load_v3, render_policy_v3
from engine.datagen.v3.sampler import draw


def plan_example(**changes) -> CaseFile:
    """The worked L9 example of docs/PLAN_V2.md."""
    acc = date(2026, 6, 10)
    file = CaseFile(
        claim_type="own_damage",
        policy_number="OMI-1234567",
        policy_start=date(2026, 1, 1),
        policy_end=date(2026, 12, 31),
        vehicles=(Vehicle(plate="ABC 1234", model="Kia K5", sum_insured_sar=90_000, deductible_sar=1_000),),
        insured=0,
        named_drivers=(1,),
        tp_limit_sar=10_000_000,
        endorsements=(
            Endorsement(
                number="E-1",
                kind="young_driver",
                issued=date(2026, 3, 1),
                effective=date(2026, 3, 1),
                value=2_500,
            ),
        ),
        accident_date=acc,
        plate="ABC 1234",
        report_source="najm",
        report_number="NJ-12345678",
        other_party="insured",
        report_fault_share=50,
        driver_role="named_driver",
        driver=1,
        driver_birth=date(2003, 1, 5),
        licence_expiry=date(2028, 1, 1),
        fault_decisions=(FaultDecision(dated=date(2026, 6, 20), share=25, final=True),),
        assessments=(
            Assessment(ref="DA-1", dated=date(2026, 6, 13), amount_sar=39_900),
            Assessment(ref="DA-2", dated=date(2026, 6, 18), amount_sar=43_500, replaces="DA-1"),
        ),
        first_notice=date(2026, 6, 11),
        form_date=date(2026, 6, 11),
        documents=tuple(LoggedDocument(key=k, status="received") for k in load_v1().required_documents),
        prior_claims=(
            PriorClaim(
                number="CLM-1",
                accident_date=date(2026, 2, 2),
                kind="own_damage",
                status="paid",
                amount_sar=22_000,
                plate="ABC 1234",
            ),
        ),
    )
    return file.model_copy(update=changes)


def both(f: CaseFile) -> tuple[str, int]:
    gold = solve(f).gold
    assert second_solver.answer(f.model_dump(mode="json")) == (gold.decision, gold.payout_sar)
    return gold.decision, gold.payout_sar


def test_worked_example_and_the_wrong_answers_it_predicts():
    f = plan_example()
    assert both(f) == ("approve", 67_375)
    wrong = {k: v.payout_sar for k, v in hard_steps(f).items()}
    assert wrong == {
        "earlier_payments": 42_875,
        "replacement": 39_275,
        "fault_decision": 66_750,
        "young_driver": 67_750,
    }


def test_young_driver_turns_25_on_the_accident_date():
    assert both(plan_example(driver_birth=date(2001, 6, 10)))[1] == 67_750  # 25: schedule deductible
    assert both(plan_example(driver_birth=date(2001, 6, 11)))[1] == 67_375  # still 24


def test_endorsement_applies_from_its_effective_date_included():
    e = plan_example().endorsements[0]
    same_day = e.model_copy(update={"effective": date(2026, 6, 10)})
    next_day = e.model_copy(update={"effective": date(2026, 6, 11)})
    assert both(plan_example(endorsements=(same_day,)))[1] == 67_375
    assert both(plan_example(endorsements=(next_day,)))[1] == 67_750
    ended = e.model_copy(update={"cancelled_from": date(2026, 6, 10)})
    assert both(plan_example(endorsements=(ended,)))[1] == 67_750


def test_reporting_deadline_moves_past_the_weekend():
    acc = date(2026, 6, 11)  # day 15 is Friday 26 June, so Sunday 28 June is still on time
    base = {"accident_date": acc, "form_date": date(2026, 6, 29)}
    assert both(plan_example(first_notice=date(2026, 6, 28), **base))[0] == "approve"
    assert both(plan_example(first_notice=date(2026, 6, 29), **base)) == ("deny", 0)


def test_two_unrelated_signed_assessments_need_info():
    a = Assessment(ref="DA-9", dated=date(2026, 6, 19), amount_sar=41_000)
    assert both(plan_example(assessments=(*plan_example().assessments, a))) == ("need_info", 0)


def test_agreement_on_random_files_quick():
    assert publish.agreement(seed=1, n=600)["disagreements"] == 0


@pytest.mark.slow
@pytest.mark.parametrize("seed", range(4))
def test_agreement_on_10_000_random_files(seed):
    assert publish.agreement(seed=100 + seed, n=2_500)["disagreements"] == 0


def test_dropping_any_rule_would_be_noticed():
    """Agreement only means something if a missing rule shows up: every step must change some answer."""
    rng, seen = random.Random(5), set()
    for i in range(6_000):
        level = V.LEVELS[i % 4]
        try:
            seen |= set(hard_steps(draw(rng, level, rng.random() < 0.7)))
        except UnsupportedCase:
            continue
        if seen == set(STEPS):
            return
    raise AssertionError(f"never decisive: {sorted(set(STEPS) - seen)}")


def test_plain_files_get_the_same_answer_as_the_v1_engine():
    """With no case-file feature in play, v3 must reduce to v1 (its two date changes switched off)."""
    rng, compared = random.Random(9), 0
    v1 = load_v1()
    while compared < 400:
        own = rng.random() < 0.6
        f = draw(rng, "L6", own)
        row = f.vehicles[0].model_copy(update={"deductible_sar": 1_000})
        proof = f.late_reason is not None
        f = f.model_copy(
            update={
                "vehicles": (row,),
                "fault_decisions": (),
                "assessments": f.assessments[:1],
                "late_proof": proof,
                "form_date": f.first_notice,
                "tp_limit_sar": 10_000_000,
            }
        )
        case = Case(
            claim_type=f.claim_type,
            cover="COMP",
            policy_number=f.policy_number,
            policy_end_date=f.policy_end,
            accident_date=f.accident_date,
            report_date=f.first_notice,
            late_justification=f.late_reason,
            report_source=f.report_source,
            report_number=f.report_number,
            other_party=f.other_party,
            fault_share=f.report_fault_share,
            damage_amount_sar=f.assessments[0].amount_sar,
            sum_insured_sar=row.sum_insured_sar,
            documents=tuple(d.key for d in f.documents if d.status == "received"),
            driver=f.driver_role,
        )
        old = adjudicate(case, v1).gold
        new = solve(f, miss=frozenset({"holidays", "deadline_roll"})).gold
        assert (new.decision, new.payout_sar) == (old.decision, old.payout_sar)
        compared += 1


def test_hijri_table_is_contiguous():
    firsts = list(load_v3().hijri_months.values())
    assert all((b - a).days in (29, 30) for a, b in zip(firsts, firsts[1:], strict=False))
    assert load_v3().to_hijri(date(2026, 2, 18)) == (1447, 9, 1)
    assert load_v3().to_hijri(date(2026, 2, 18) - timedelta(days=1)) == (1447, 8, 29)


def test_policy_file_matches_the_rules():
    text = POLICY_V3.read_text(encoding="utf-8")
    assert text == render_policy_v3()
    assert "{" not in text


@pytest.fixture(scope="module")
def tickets() -> list[CaseTicket]:
    return [t for s in ("dev", "shifted") for lv in V.LEVELS for t in V.generate_level(s, lv, 8, 3)]


def test_generated_case_files_pass_every_check(tickets):
    assert {k: v for k, v in V.check(tickets).items() if v} == {}


def test_every_hard_step_changes_the_graded_answer(tickets):
    for t in tickets:
        gold = Outcome(decision=t.gold.decision, payout_sar=t.gold.payout_sar)
        assert len(t.meta.if_missed) >= 2
        for step, wrong in t.meta.if_missed.items():
            changed = wrong.decision != gold.decision or abs(wrong.payout_sar - gold.payout_sar) > 1
            assert changed, (t.id, step)


def test_check_notices_a_missing_fact_and_a_wrong_gold(tickets):
    t = tickets[0]
    amount = next(s for s in t.meta.spans if s.fact == "assessments.0.amount_sar")
    text = t.text[: amount.start] + "x" * (amount.end - amount.start) + t.text[amount.end :]
    assert V.check([t.model_copy(update={"text": text})])["fact_not_in_text"]
    gold = t.gold.model_copy(update={"payout_sar": t.gold.payout_sar + 5})
    assert V.check([t.model_copy(update={"gold": gold})])["solvers_disagree"]


def test_review_files_match_the_generator():
    lines = (publish.REVIEW_DIR / "tickets.jsonl").read_text(encoding="utf-8").splitlines()
    committed = [CaseTicket.model_validate_json(line) for line in lines]
    assert committed == publish.review_tickets()
    assert len(committed) == 40 and all(t.split == "dev" for t in committed)
    blind = (publish.REVIEW_DIR / "tickets.md").read_text(encoding="utf-8")
    assert all(t.text in blind for t in committed)
    assert "Hard step" not in blind
