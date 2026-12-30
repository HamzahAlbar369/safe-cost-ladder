"""Prompt for case files under rules v3 (D6.4). FICTIONAL insurer.

Separate from `prompts.py`, whose bytes are frozen with the v1 recordings. It names no trap: every rule a
ticket turns on is in the policy document and nowhere else, so a failure is not caused by an unstated rule.
It may change between pilot rounds and freezes when the v2 dev split is recorded (PLAN_V2 step E).
"""

from __future__ import annotations

from functools import cache

from engine.datagen.v3.rules import load_v1
from engine.tasks.prompts import ROLE, policy_document

# Wider than v1's 6144: a truncated answer would look like difficulty. Truncations are reported separately.
MAX_TOKENS_V3 = 16_000

ADJUDICATE_V3 = """\
## Task: adjudicate
The ticket is a case file made of several documents. Decide the claim with the policy document: settle the \
facts and terms, then apply the rules, in the order of section 18.
- inputs: the values you used to reach the decision.
  - claim_type: own_damage (the policyholder's own vehicle) or third_party_claim (another party claims \
against the policyholder).
  - cover: TPL or COMP.
  - accident_date: YYYY-MM-DD, or null if not stated.
  - other_party: insured, uninsured, unknown (hit-and-run) or none (no other vehicle involved).
  - fault_share: the policyholder's fault share in percent, or null if not stated.
  - damage_amount_sar: the repair cost of the vehicle being claimed for, or null if it cannot be settled.
  - sum_insured_sar: the sum insured, or null if not stated.
  - total_loss: true only if the claim is a total loss.
- reasons: every reason code below that applies.
- decision: approve, partial, deny or need_info, as defined in section 1.
- payout_sar: the amount payable in whole SAR (rounded half up); 0 for deny and need_info.

Reason codes:
{reason_codes}"""


@cache
def system_prompt_v3() -> str:
    """The static, cached system block for case files."""
    codes = "\n".join(f"- {k}: {v}" for k, v in load_v1().reason_codes.items())
    parts = [ROLE, ADJUDICATE_V3.format(reason_codes=codes), "# Policy document\n\n" + policy_document("v3")]
    return "\n\n".join(parts) + "\n"
