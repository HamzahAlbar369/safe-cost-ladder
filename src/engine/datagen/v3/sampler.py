"""Random case files (docs/PLAN_V2.md step C). Difficulty comes from the facts, never the wording.

`draw` proposes a file whose features depend on the level. `sample` keeps drawing until the engine shows that
enough steps change the answer. Selection uses only the rules engine: no model's answers are ever looked at.
"""

from __future__ import annotations

import hashlib
import random
from collections import Counter
from datetime import date, timedelta

from engine.contracts import (
    Assessment,
    CaseFile,
    Claimant,
    Endorsement,
    FaultDecision,
    LoggedDocument,
    Outcome,
    PriorClaim,
    Vehicle,
)
from engine.datagen.rules_engine import UnsupportedCase
from engine.datagen.templates.render import CARS, NAMES_EN
from engine.datagen.v3.engine import GROUPS, hard_steps, solve
from engine.datagen.v3.rules import load_v1, load_v3

LEVEL_GROUPS = {
    "L6": ("evidence",),
    "L7": ("amendment",),
    "L8": ("evidence", "history"),
    "L9": ("evidence", "amendment", "history"),
}
STEP_RANGE = {"L6": (2, 4), "L7": (2, 5), "L8": (2, 5), "L9": (4, 8)}
GROUPS_NEEDED = {"L6": 1, "L7": 1, "L8": 2, "L9": 2}
SHARES = (0, 25, 50, 75, 100)
MAX_DRAWS = 200_000


def _amount(rng: random.Random, lo: int, hi: int) -> int:
    return rng.randrange(lo, hi, 50)


def _plate(rng: random.Random) -> str:
    return "".join(rng.sample("ABDEGHJKLNRSTUVXZ", 3)) + f" {rng.randrange(1000, 9999)}"


def _born(rng: random.Random, on: date, young: bool) -> date:
    """Young drivers are 19-24; others 26-60. A birthday close to the accident date is possible."""
    years = rng.randrange(19, 25) if young else rng.randrange(26, 60)
    return date(on.year - years, 1, 1) + timedelta(days=rng.randrange(0, (on - date(on.year, 1, 1)).days))


def _assessments(rng: random.Random, acc: date, amount: int, on: bool, small: bool) -> list[Assessment]:
    refs = [f"DA-{n}" for n in rng.sample(range(10_000, 99_999), 5)]
    day = acc + timedelta(days=rng.randrange(2, 6))
    main = Assessment(ref=refs[0], dated=day, amount_sar=amount)
    out = [main]
    if not on:
        return out

    def near(x: int) -> int:
        lo, hi = (300, 4_000) if small else (int(x * 0.7), int(x * 1.5))
        return _amount(rng, lo // 50 * 50, max(hi, lo + 100))

    later = day + timedelta(days=rng.randrange(3, 9))
    roll = rng.random()
    if roll < 0.5:
        if rng.random() < 0.5:  # supplement to the report that is then replaced
            out.append(
                Assessment(ref=refs[1], dated=later, amount_sar=near(amount) // 200 * 50, supplements=refs[0])
            )
            later += timedelta(days=3)
        out.append(Assessment(ref=refs[2], dated=later, amount_sar=near(amount), replaces=refs[0]))
        if rng.random() < 0.35:
            later += timedelta(days=3)
            out.append(
                Assessment(ref=refs[3], dated=later, amount_sar=near(amount) // 200 * 50, supplements=refs[2])
            )
    elif roll < 0.75:
        out.append(
            Assessment(ref=refs[1], dated=later, amount_sar=near(amount) // 200 * 50, supplements=refs[0])
        )
    elif roll < 0.9:
        out.append(Assessment(ref=refs[1], dated=later, amount_sar=near(amount)))  # contradiction
    if rng.random() < 0.4:
        out.append(
            Assessment(ref=refs[4], dated=later + timedelta(days=4), amount_sar=near(amount), signed=False)
        )
    return [a for a in out if a.amount_sar > 0]


def _endorsements(rng: random.Random, acc: date, start: date, own: bool, f: dict) -> list[Endorsement]:
    kinds = (
        ["sum_insured", "deductible", "young_driver", "named_only", "waiver", "window", "reinstatement"]
        if own
        else ["window", "tp_limit"]
    )
    weights = [3, 2, 4, 3, 3, 3, 2 if f["prior"] else 0] if own else [2, 3]
    out: list[Endorsement] = []
    numbers = rng.sample(range(100, 999), 8)
    values = {
        "sum_insured": lambda: _amount(rng, 30_000, 160_000) // 1000 * 1000,
        "deductible": lambda: rng.choice([500, 1_500, 2_000, 3_000]),
        "young_driver": lambda: rng.choice([2_500, 3_000, 4_000, 5_000]),
        "window": lambda: rng.choice([20, 25, 30]),
        "tp_limit": lambda: rng.randrange(20, 120) * 1000,
    }
    other_plates = [v.plate for v in f["vehicles"] if v.plate != f["plate"]]
    for i in range(rng.randrange(1, 5)):
        kind = rng.choices(kinds, weights)[0]
        if out and kind in values and rng.random() < 0.25:  # a second one of the same type
            kind = rng.choice([e.kind for e in out if e.kind in values] or [kind])
        offset = rng.choice([-1, -1, -1, 1]) * rng.randrange(1, 45)
        eff = max(start, acc + timedelta(days=offset)) if rng.random() < 0.9 else acc
        if any(e.effective == eff for e in out):
            continue
        cancelled = eff + timedelta(days=rng.randrange(5, 60)) if rng.random() < 0.15 else None
        plate = None
        if other_plates and kind in ("sum_insured", "deductible", "young_driver", "waiver", "reinstatement"):
            plate = rng.choice([None, f["plate"], *other_plates])
        if kind in ("sum_insured", "reinstatement"):
            plate = plate or f["plate"]
        out.append(
            Endorsement(
                number=f"E-{numbers[i]}",
                kind=kind,
                issued=eff - timedelta(days=rng.randrange(0, 20)),
                effective=eff,
                hijri=rng.random() < 0.35,
                value=values[kind]() if kind in values else None,
                plate=plate,
                cancelled_from=cancelled,
            )
        )
    return out


def _prior(rng: random.Random, acc: date, start: date, plates: list[str], plate: str) -> list[PriorClaim]:
    out = []
    for n in rng.sample(range(10_000, 99_999), rng.randrange(1, 6)):
        this_year = rng.random() < 0.7
        span = (acc - start).days
        day = (
            start + timedelta(days=rng.randrange(0, span - 5))
            if this_year
            else start - timedelta(days=rng.randrange(20, 300))
        )
        out.append(
            PriorClaim(
                number=f"CLM-{n}",
                accident_date=day,
                kind="own_damage" if rng.random() < 0.8 else "third_party_claim",
                status=rng.choices(["paid", "denied", "withdrawn", "open"], [7, 1, 1, 1])[0],
                amount_sar=_amount(rng, 2_000, 26_000),
                plate=plate if rng.random() < 0.7 else rng.choice(plates),
            )
        )
    return sorted(out, key=lambda c: c.accident_date)


def draw(rng: random.Random, level: str, own: bool, want: str = "") -> CaseFile:
    """One random case file; it may be easy, or not even decidable (`solve` raises). `want` only makes a
    decision more likely (small repairs and tight deadlines for deny, missing documents for need_info)."""
    groups = LEVEL_GROUPS[level]
    evidence, amendment, history = (g in groups for g in ("evidence", "amendment", "history"))
    v1 = load_v1()
    acc = date(2026, 2, 1) + timedelta(days=rng.randrange(0, 235))
    start = acc - timedelta(days=rng.randrange(40, 330))
    names = rng.sample(range(len(NAMES_EN)), 9)
    insured, driver, other_named, claimant, *rest = names

    # vehicles: the claim's own row is not always the first
    cars = rng.sample(CARS, 3)
    count = rng.choice([1, 2, 3, 3]) if history else 1
    vehicles = tuple(
        Vehicle(
            plate=_plate(rng),
            model=cars[i],
            sum_insured_sar=rng.randrange(30, 180) * 1000,
            deductible_sar=rng.choice([500, 1_000, 1_000, 1_500, 2_000]),
        )
        for i in range(count)
    )
    row = rng.choice(vehicles)

    small = rng.random() < (0.6 if want == "deny" else 0.3)
    top = max(3_000, int(row.sum_insured_sar * 0.95))
    amount = _amount(rng, 300, 5_000) if small else _amount(rng, 2_500, top)
    prior = _prior(rng, acc, start, [v.plate for v in vehicles], row.plate) if history and own else []
    state = {"vehicles": vehicles, "plate": row.plate, "prior": prior}
    ends = _endorsements(rng, acc, start, own, state) if amendment else []

    # driver
    pick_role = rng.random() if (evidence or amendment) and own else 1.0
    role = "insured"
    if pick_role < 0.7:
        role = rng.choice(
            ["named_driver"] * 3
            + ["relative"] * 2
            + ["domestic_worker", "sponsored_driver"]
            + ["unauthorised_friend"]
        )
    named = [other_named] + ([driver] if role == "named_driver" else [])
    rng.shuffle(named)
    kinds = {e.kind for e in ends}
    young = rng.random() < (0.75 if "young_driver" in kinds and role != "insured" else 0.15)

    # licence: only amendment levels test the holiday calendar on the renewal deadline
    expiry, renewal = acc + timedelta(days=rng.randrange(60, 900)), None
    if amendment and own and rng.random() < 0.3:
        expiry = acc - timedelta(days=rng.randrange(5, 120))
        renewal = acc + timedelta(days=rng.randrange(60, 86))
    renewal_hijri = renewal is not None and rng.random() < 0.4

    # fault
    party = rng.choices(["insured", "uninsured", "unknown", "none"], [6, 2, 1, 1])[0] if own else "insured"
    known = party in ("insured", "uninsured")
    report_share = rng.choice(SHARES) if known else None
    decisions: list[FaultDecision] = []
    report_day = acc + timedelta(days=1)
    if evidence and known and rng.random() < 0.65:
        current = report_share
        for i in range(rng.choice([1, 1, 2])):
            day = report_day + timedelta(days=6 + 8 * i + rng.randrange(0, 5))
            final = rng.random() < 0.75 if i == 0 else any(d.final for d in decisions) and rng.random() < 0.4
            # an authority may move the share either way; the insured only ever asks for a lower one
            options = [s for s in SHARES if (s != current if final else s < current)]
            if options:
                decisions.append(FaultDecision(dated=day, share=rng.choice(options), final=final))
                current = decisions[-1].share if final else current

    # reporting: near the deadline in the levels that test it
    notice = acc + timedelta(days=rng.randrange(0, 9))
    if (amendment and rng.random() < (0.7 if want == "deny" else 0.4)) or (evidence and rng.random() < 0.15):
        notice = acc + timedelta(days=rng.choice([*range(14, 23), *range(24, 36)]))
    form = notice
    if evidence and rng.random() < 0.4:
        form = max(notice, acc + timedelta(days=rng.randrange(14, 26)))
    late = notice > acc + timedelta(days=v1.values().reporting_window_days)
    reason, proof = None, False
    if late and rng.random() < 0.4:
        reason = rng.choice(list(v1.late_report_justifications.accepted))
        proof = not evidence or rng.random() < 0.5

    status = {k: "received" for k in v1.required_documents}
    lose = 0.8 if want == "need_info" else 0.3 if evidence or amendment else 0.05
    if rng.random() < lose:
        lost = [k for k in status if k not in ("accident_report", "damage_assessment")]
        status[rng.choice(lost)] = rng.choice(["missing", "unreadable"])

    claimants = ()
    limit = 10_000_000
    if not own:
        limit = rng.randrange(20, 120) * 1000
        if history and rng.random() < 0.85:
            claimants = tuple(
                Claimant(name=n, damage_sar=_amount(rng, 3_000, 60_000)) for n in rest[: rng.randrange(1, 4)]
            )
    source = rng.choice(["najm", "traffic_police"])
    return CaseFile(
        claim_type="own_damage" if own else "third_party_claim",
        policy_number=f"OMI-{rng.randrange(1_000_000, 9_999_999)}",
        policy_start=start,
        policy_end=start + timedelta(days=364),
        vehicles=vehicles,
        insured=insured,
        named_drivers=tuple(named),
        tp_limit_sar=limit,
        endorsements=tuple(sorted(ends, key=lambda e: e.number)),
        accident_date=acc,
        plate=row.plate,
        report_source=source,
        report_number=f"{'NJ' if source == 'najm' else 'TP'}-{rng.randrange(10_000_000, 99_999_999)}",
        other_party=party,
        report_fault_share=report_share,
        driver_role=role,
        driver=insured if role == "insured" else driver,
        emergency="named_only" in kinds and rng.random() < 0.45,
        said_insured_drove=evidence and role != "insured" and rng.random() < 0.6,
        driver_birth=_born(rng, acc, young),
        licence_expiry=expiry,
        licence_renewal=renewal,
        renewal_hijri=renewal_hijri,
        fault_decisions=tuple(decisions),
        assessments=tuple(_assessments(rng, acc, amount, evidence, small)),
        first_notice=notice,
        form_date=form,
        late_reason=reason,
        late_proof=proof,
        documents=tuple(LoggedDocument(key=k, status=s) for k, s in status.items()),  # type: ignore[arg-type]
        prior_claims=tuple(prior),
        claimant=None if own else claimant,
        other_claimants=claimants,
    )


def combination(f: CaseFile, steps: dict[str, Outcome], decision: str) -> str:
    return f"{f.claim_type}|{decision}|{'+'.join(sorted(steps))}"


def split_of(combo: str) -> str | None:
    """The one split that may use a combination of steps, so held-out tests combinations dev never shows.
    None = any split: denials and need-info answers hang on so few steps that few combinations exist."""
    if combo.split("|")[1] in ("deny", "need_info"):
        return None
    bucket = int(hashlib.sha256(combo.encode()).hexdigest(), 16) % 5
    return ("dev", "dev", "heldout", "heldout", "shifted")[bucket]


def sample(
    rng: random.Random, level: str, split: str, decision: str, own: bool, used: Counter[str], cap: int
) -> tuple[CaseFile, dict[str, Outcome]]:
    """A file at `level` with the wanted decision. `used` counts combinations, so none is used over `cap`."""
    lo, hi = STEP_RANGE[level]
    rules = load_v3()
    for _ in range(MAX_DRAWS):
        f = draw(rng, level, own, decision)
        try:
            gold = solve(f, rules).gold
            if gold.decision != decision:
                continue
            steps = hard_steps(f, rules)
        except UnsupportedCase:
            continue
        groups = sum(any(s in g for s in steps) for g in GROUPS.values())
        if not lo <= len(steps) <= hi or groups < GROUPS_NEEDED[level]:
            continue
        combo = combination(f, steps, decision)
        if split_of(combo) not in (None, split) or used[combo] >= cap:
            continue
        used[combo] += 1
        return f, steps
    raise RuntimeError(f"no {level} {decision} file (own damage: {own}) in {MAX_DRAWS} draws")
