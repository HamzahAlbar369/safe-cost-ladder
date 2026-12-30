"""Rules v3: the v1 rules plus the case-file sections of data/rules/rules_v3.yaml. FICTIONAL."""

from __future__ import annotations

from datetime import date, timedelta
from functools import cache
from typing import Any

import yaml
from pydantic import Field

from engine.datagen.render_policy import render
from engine.datagen.rules import RULES_DIR, RuleSet, Strict, load_version

RULES_V3 = RULES_DIR / "rules_v3.yaml"
POLICY_V3 = RULES_DIR / "policy_v3.en.md"


class Params(Strict):
    young_driver_age: int
    repeat_claims: int
    repeat_multiplier: int


class Holiday(Strict):
    en: str
    first: date = Field(alias="from")
    last: date = Field(alias="to")


class Section(Strict):
    title: str
    clauses: tuple[str, ...]


class RulesV3(Strict):
    version: str
    base: str
    source: str
    params: Params
    holidays: tuple[Holiday, ...]
    hijri_months: dict[str, date]
    sections: tuple[Section, ...]

    @property
    def v1(self) -> RuleSet:
        return load_v1()

    def holiday_dates(self) -> frozenset[date]:
        return frozenset(
            h.first + timedelta(days=i) for h in self.holidays for i in range((h.last - h.first).days + 1)
        )

    def to_hijri(self, d: date) -> tuple[int, int, int]:
        """(year, month, day) in the policy's own table."""
        start_of = [(first, key) for key, first in self.hijri_months.items() if first <= d]
        if not start_of or d > max(self.hijri_months.values()):
            raise ValueError(f"{d} is outside the Hijri table")
        first, key = max(start_of)
        year, month = key.split("-")
        return int(year), int(month), (d - first).days + 1


@cache
def load_v1() -> RuleSet:
    return load_version("v1")


@cache
def load_v3() -> RulesV3:
    return RulesV3.model_validate(yaml.safe_load(RULES_V3.read_text(encoding="utf-8")))


def _day(d: date) -> str:
    return f"{d.day} {d:%B} {d.year}"


def render_policy_v3() -> str:
    """The v1 English policy text with sections 14-18 added before the closing disclaimer."""
    r = load_v3()
    values: dict[str, Any] = {
        **r.params.model_dump(),
        "etl_pct": r.v1.values().etl_pct,
        "holidays": "; ".join(
            f"{h.en} {_day(h.first)}" + (f" to {_day(h.last)}" if h.last != h.first else "")
            for h in r.holidays
        ),
        "hijri": "; ".join(
            f"1/{int(k[5:])}/{k[:4]} AH = {_day(first)}" for k, first in r.hijri_months.items()
        ),
    }
    lines: list[str] = []
    for s in r.sections:
        lines += [f"## {s.title}", ""]
        lines += [f"- {c.format_map(values)} [{r.source}]" for c in s.clauses] + [""]
    body, closing = render(r.v1, "en").rsplit("\n---\n", 1)
    return body.replace("(v1)", "(v3)", 1) + "\n" + "\n".join(lines) + "\n---\n" + closing
