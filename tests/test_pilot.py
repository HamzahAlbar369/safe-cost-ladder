"""Step D pilot: v3 prompt, ticket file, runner and report, end to end on a fake API (no network)."""

from __future__ import annotations

import json

import pytest

from engine.contracts import CaseTicket
from engine.datagen.v3 import publish
from engine.eval import matrix as M
from engine.eval import pilot as P
from engine.eval.estimate import estimate_requests
from engine.tasks.prompts import policy_document
from engine.tasks.prompts_v3 import MAX_TOKENS_V3, system_prompt_v3
from engine.tasks.request import build_request
from tests.conftest import FakeAnthropic


@pytest.fixture(scope="module")
def tickets() -> list[CaseTicket]:
    return P.load_or_create(1)


def answer(t: CaseTicket, decision: str, payout: int) -> str:
    inputs = {
        "claim_type": t.meta.file.claim_type,
        "cover": "COMP",
        "accident_date": None,
        "other_party": "insured",
        "fault_share": None,
        "damage_amount_sar": None,
        "sum_insured_sar": None,
        "total_loss": False,
    }
    return json.dumps({"inputs": inputs, "reasons": [], "decision": decision, "payout_sar": payout})


def test_round_1_file_is_the_reviewed_tickets_plus_new_ones(tickets):
    assert tickets == P.make_tickets(1)
    assert len(tickets) == 80 and len({t.id for t in tickets}) == 80
    assert {t.id for t in publish.review_tickets()} <= {t.id for t in tickets}
    assert all(t.split == "dev" for t in tickets)


def test_first_stage_covers_every_level_in_both_languages(tickets):
    stage = P.first_per_level(tickets, 2)
    assert {(t.level, t.language) for t in stage} == {(lv, x) for lv in P.TARGET for x in ("en", "ar")}
    assert {t.id for t in P.first_per_level(tickets, 20)} == {t.id for t in tickets}


def test_v3_request_shows_the_policy_and_the_ticket_but_never_the_answer(tickets):
    t = tickets[0]
    req = build_request(t, "claude-opus-5-5", "high", version="v3")
    assert policy_document("v3") in req.system and policy_document("v1") not in req.system
    assert req.max_tokens == MAX_TOKENS_V3 and req.system == system_prompt_v3()
    assert req.user == f"Task: adjudicate\n\n<ticket>\n{t.text}\n</ticket>"


def test_only_adjudicate_has_a_v3_prompt(tickets):
    faq = tickets[0].model_copy(update={"task_type": "faq"})
    with pytest.raises(ValueError, match="no v3 prompt"):
        build_request(faq, "claude-opus-5-5", "high", version="v3")


def test_estimate_factor_scales_output_only_up_to_the_cap(tickets):
    items = [("adjudicate", build_request(tickets[0], "claude-opus-5-5", "high", version="v3"))]
    one, five = (estimate_requests(items, concurrency=1, out_factor=f) for f in (1, 5))
    huge = estimate_requests(items, concurrency=1, out_factor=1e6)
    assert one.cost_with_caching < five.cost_with_caching < huge.cost_with_caching <= huge.worst_case


def test_pilot_run_grades_and_traces_answers(tmp_path, tmp_store, tmp_ledger, tickets):
    """opus answers correctly, sonnet misses one known step, haiku returns text that is not JSON."""
    stage = P.first_per_level(tickets, 1)
    by_text = {t.text: t for t in stage}

    class Fake(FakeAnthropic):
        def _stream(self, **params):
            user = params["messages"][0]["content"]
            t = by_text[user.split("<ticket>\n")[1].split("\n</ticket>")[0]]
            step = next(iter(t.meta.if_missed.values()))
            self.text = {
                "claude-opus-5-5": answer(t, t.gold.decision, t.gold.payout_sar),
                "claude-sonnet-5-5": answer(t, step.decision, step.payout_sar),
                "claude-haiku-5-5": "not json",
            }[params["model"]]
            return super()._stream(**params)

    summary = M.run_matrix(
        "dev",
        stage,
        mode="live",
        run_id="p",
        cap_usd=50.0,
        per_model_concurrency=1,
        git_sha="testsha",
        progress=lambda _m: None,
        store=tmp_store,
        ledger=tmp_ledger,
        sdk_client=SerialFake(Fake()),
        out_dir=tmp_path / "p",
        config_ids=P.CONFIGS,
    )
    assert summary.n_cells == 12 and summary.n_errors == 0
    rows, problems = P.collect("p", stage, tmp_store, tmp_path / "p")
    assert problems == [] and len(rows) == 12
    for r in rows:
        t = next(t for t in stage if t.id == r["ticket_id"])
        model = r["config_id"].split("-")[0]
        assert r["correct"] == (model == "opus") and r["valid"] == (model != "haiku")
        assert (next(iter(t.meta.if_missed)) in r["missed"]) == (model == "sonnet")
    result = P.summarise(rows)
    assert result["by_config"]["haiku-high"]["L9"]["invalid"] == 1
    assert result["opus_high_vs_target"]["L9"] == "above"
    assert P.all_failed(rows) == []


class SerialFake:
    """FakeAnthropic keeps the answer on the instance, so build each response under a lock."""

    def __init__(self, fake):
        import threading
        from types import SimpleNamespace

        lock = threading.Lock()

        def stream(**params):
            with lock:
                return fake._stream(**params)

        self.messages = SimpleNamespace(stream=stream)


def test_ticket_failed_by_every_config_is_listed_with_its_text(tickets):
    t = tickets[-1]
    row = {"ticket_id": t.id, "level": t.level, "correct": False, "valid": True, "missed": []}
    row |= {"decision": "deny", "payout_sar": 0, "inputs": {}}
    rows = [row | {"config_id": c} for c in P.CONFIGS]
    assert P.all_failed(rows) == [t.id]
    assert P.all_failed(rows[:2]) == []  # not recorded for every config yet
    assert t.text in P.failures_markdown("p", tickets, rows)


def test_wilson_interval_is_wide_at_20():
    assert P.wilson(10, 20) == (0.299, 0.701)
    assert P.wilson(20, 20)[1] == 1.0 and P.wilson(0, 20)[0] == 0.0


def test_paid_run_refused_without_yes_and_cap(monkeypatch):
    from typer.testing import CliRunner

    from engine.cli import app

    monkeypatch.setattr(M, "run_matrix", lambda *a, **k: pytest.fail("must not run"))
    for args in ([], ["--yes"], ["--cap-anthropic", "5"]):
        out = CliRunner().invoke(app, ["pilot", "--round", "1", "--per-level", "1", *args])
        assert out.exit_code == 0 and ("Nothing sent" in out.output or "0 live calls" in out.output)
