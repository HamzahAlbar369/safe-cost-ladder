"""Step A: the v1 wording and case defects are gone from newly generated L1-L5 tickets (D6.1)."""

from __future__ import annotations

import pytest

from engine.contracts import Ticket
from engine.datagen import clean
from engine.datagen import gen as G
from engine.datagen.publish import split_path
from engine.datagen.rules import load_version
from engine.datagen.rules_engine import adjudicate
from engine.datagen.templates import bank_ar, bank_en
from engine.datagen.templates.bank_clean import CLEAN


@pytest.fixture(scope="module")
def fresh() -> dict[str, list[Ticket]]:
    index = G.DupIndex()
    sizes = {"dev": 120, "heldout": 120, "shifted": 80}
    return {s: clean.generate(s, n, 7, index) for s, n in sizes.items()}


def test_fresh_tickets_have_none_of_the_v1_defects(fresh):
    for split, tickets in fresh.items():
        assert {k: v for k, v in clean.scan(tickets).items() if v} == {}, split


def test_the_scan_still_finds_the_known_v1_defects():
    lines = split_path("dev").read_text(encoding="utf-8").splitlines()
    found = clean.scan([Ticket.model_validate_json(line) for line in lines])
    assert found["shared_name"] and found["unclear_subject"] and found["contradictory_case"]


def test_typo_in_a_deciding_sentence_is_caught(fresh):
    t = next(t for t in fresh["dev"] if t.task_type == "adjudicate" and t.meta.facts)
    fact = max(t.meta.facts, key=len)
    broken = t.model_copy(update={"text": t.text.replace(fact, fact[:-3])})
    assert clean.scan([broken])["damaged_fact_sentence"]


def test_gold_matches_the_rules_engine(fresh):
    rules = {v: load_version(v) for v in ("v1", "v2")}
    for t in (t for ts in fresh.values() for t in ts if t.task_type == "adjudicate"):
        assert adjudicate(t.meta.case, rules[t.rules_version]).gold == t.gold


def test_splits_share_no_template_family(fresh):
    pools = [{t.template_family for t in ts} for ts in fresh.values()]
    assert not (pools[0] & pools[1] or pools[0] & pools[2] or pools[1] & pools[2])


def test_clean_phrases_keep_the_v1_keys_and_placeholders():
    import re

    old = {"en": bank_en.S, "msa": bank_ar.MSA, "saudi": bank_ar.SAUDI}
    for register, keys in CLEAN.items():
        for key, phrases in keys.items():
            assert len(phrases) == 3
            for new, before in zip(phrases, old[register][key], strict=True):
                want = set(re.findall(r"\{\w+\}", before))
                assert set(re.findall(r"\{\w+\}", new)) == want, (register, key)
