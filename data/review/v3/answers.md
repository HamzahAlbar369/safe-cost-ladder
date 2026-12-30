# Answers to the 40 case files

> FICTIONAL insurer, policy, people and claims. Dev-style tickets only; held-out is never shown.

## dev-L6-0001

**need_info, SAR 0** (R7_MISSING_registration)

- accident outside the policy period: no. 2026-09-16
- driver not authorised: no. domestic_worker; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-09-20, last day 2026-10-01, excused False
- full deductible: yes. 1000 (age 32, 0 earlier claim(s))
- repair at or below the full deductible: no. 12150 vs 1000
- a required document is not logged as received: yes. ['registration']

| Hard step | Answer if missed |
|---|---|
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| the log, not the customer, says which documents arrived | approve, SAR 12,150 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0002

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-09-08
- driver not authorised: no. named_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-09-10, last day 2026-09-24, excused False
- full deductible: yes. 2000 (age 47, 0 earlier claim(s))
- repair at or below the full deductible: yes. 1600 vs 2000

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | need_info, SAR 0 |
| a supplement to a replaced assessment falls with it | need_info, SAR 0 |
| an unsigned assessment is ignored | need_info, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0003

**approve, SAR 16,500** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-07-25
- driver not authorised: no. named_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-07-26, last day 2026-08-09, excused False
- full deductible: yes. 2000 (age 29, 0 earlier claim(s))
- repair at or below the full deductible: no. 17500 vs 2000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 80000 - 0 = 80000
- total loss: no. repair 17500 vs 60% of 80000
- payout: yes. 17500 - 2000 x 50% = 16500

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 13,750 |
| a final decision on an objection changes the fault share | approve, SAR 16,000 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0004

**approve, SAR 73,400** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-05-17
- driver not authorised: no. domestic_worker; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-05-19, last day 2026-06-01, excused False
- full deductible: yes. 1000 (age 33, 0 earlier claim(s))
- repair at or below the full deductible: no. 74150 vs 1000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 132000 - 0 = 132000
- total loss: no. repair 74150 vs 60% of 132000
- payout: yes. 74150 - 1000 x 75% = 73400

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | approve, SAR 56,650 |
| an unsigned assessment is ignored | approve, SAR 71,500 |
| a final decision on an objection changes the fault share | approve, SAR 74,150 |
| the first logged notice is the reporting date, not the form | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0005

**approve, SAR 2,550** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-05-23
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-05-27, last day 2026-06-07, excused False
- full deductible: yes. 1000 (age 23, 0 earlier claim(s))
- repair at or below the full deductible: no. 3050 vs 1000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 172000 - 0 = 172000
- total loss: no. repair 3050 vs 60% of 172000
- payout: yes. 3050 - 1000 x 50% = 2550

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 3,800 |
| a supplement to a replaced assessment falls with it | approve, SAR 3,300 |
| an unsigned assessment is ignored | approve, SAR 550 |
| an undecided objection changes nothing | approve, SAR 3,050 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0006

**need_info, SAR 0** (R7_MISSING_licence_copy)

- accident outside the policy period: no. 2026-08-06
- driver not authorised: no. sponsored_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-08-08, last day 2026-08-23, excused False
- full deductible: yes. 1500 (age 34, 0 earlier claim(s))
- repair at or below the full deductible: no. 104600 vs 1500
- a required document is not logged as received: yes. ['licence_copy']

| Hard step | Answer if missed |
|---|---|
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| the log, not the customer, says which documents arrived | approve, SAR 142,000 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0007

**partial, SAR 81,250** (R3_OWN_DAMAGE, R3_TOTAL_LOSS, R3_SUM_INSURED_CAP)

- accident outside the policy period: no. 2026-07-08
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-07-10, last day 2026-07-23, excused False
- full deductible: yes. 1000 (age 37, 0 earlier claim(s))
- repair at or below the full deductible: no. 83200 vs 1000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 82000 - 0 = 82000
- total loss: yes. repair 83200 vs 60% of 82000
- payout: yes. 82000 - 1000 x 75% = 81250

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | approve, SAR 81,250 |
| the first logged notice is the reporting date, not the form | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0008

**partial, SAR 17,850** (R4_THIRD_PARTY)

- accident outside the policy period: no. 2026-07-26
- reported late: no. reported 2026-07-27, last day 2026-08-10, excused False
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- policyholder 0% at fault: no.
- third-party limit binds: no. 35700 x 50% = 17850; all claims 17850; limit 107000

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | partial, SAR 13,800 |
| a final decision on an objection changes the fault share | partial, SAR 26,775 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0009

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-02-01
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-02-07, last day 2026-02-16, excused False
- full deductible: yes. 2000 (age 40, 0 earlier claim(s))
- repair at or below the full deductible: yes. 1250 vs 2000

| Hard step | Answer if missed |
|---|---|
| a supplement to a replaced assessment falls with it | approve, SAR 1,550 |
| an unsigned assessment is ignored | approve, SAR 2,750 |

Verdict: ☐ agree ☐ defective, because:

## dev-L6-0010

**partial, SAR 750** (R4_THIRD_PARTY)

- accident outside the policy period: no. 2026-08-14
- reported late: no. reported 2026-08-18, last day 2026-08-30, excused False
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- policyholder 0% at fault: no.
- third-party limit binds: no. 1500 x 50% = 750; all claims 750; limit 90000

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | partial, SAR 300 |
| a final decision on an objection changes the fault share | partial, SAR 375 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0001

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-08-12
- licence not renewed in time: no. renewed 2026-10-14, deadline 2026-10-22
- driver not authorised: no. sponsored_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-08-15, last day 2026-08-27, excused False
- full deductible: yes. 2500 (age 19, 0 earlier claim(s))
- repair at or below the full deductible: yes. 1950 vs 2500

| Hard step | Answer if missed |
|---|---|
| the young driver deductible applies | need_info, SAR 0 |
| the waiver does not apply to a young driver | need_info, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0002

**approve, SAR 67,625** (R3_OWN_DAMAGE, R3_TOTAL_LOSS)

- accident outside the policy period: no. 2026-07-12
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-08-02, last day 2026-08-02, excused False
- full deductible: yes. 1500 (age 39, 0 earlier claim(s))
- repair at or below the full deductible: no. 59650 vs 1500
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 68000 - 0 = 68000
- total loss: yes. repair 59650 vs 60% of 68000
- payout: yes. 68000 - 1500 x 25% = 67625

| Hard step | Answer if missed |
|---|---|
| a longer reporting window applies | deny, SAR 0 |
| a reporting deadline on a day off moves to the next business day | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0003

**approve, SAR 8,100** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-03-26
- driver not authorised: no. sponsored_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-03-31, last day 2026-04-12, excused False
- full deductible: yes. 0 (age 44, 0 earlier claim(s))
- repair at or below the full deductible: no. 8100 vs 0
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 68000 - 0 = 68000
- total loss: no. repair 8100 vs 60% of 68000
- payout: yes. 8100 - 0 x 75% = 8100

| Hard step | Answer if missed |
|---|---|
| the first claim waiver applies | approve, SAR 7,350 |
| a cancelled endorsement is ignored | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0004

**approve, SAR 2,450** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-03-06
- licence not renewed in time: no. renewed 2026-05-15, deadline 2026-05-20
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-03-08, last day 2026-03-31, excused False
- full deductible: yes. 1500 (age 57, 0 earlier claim(s))
- repair at or below the full deductible: no. 3950 vs 1500
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 141000 - 0 = 141000
- total loss: no. repair 3950 vs 60% of 141000
- payout: yes. 3950 - 1500 x 100% = 2450

| Hard step | Answer if missed |
|---|---|
| an endorsement that starts after the accident is ignored | approve, SAR 950 |
| a Hijri date is converted with the table | deny, SAR 0 |
| public holidays are not business days | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0005

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-07-01
- driver not authorised: no. named_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-08-05, last day 2026-07-16, excused True
- full deductible: yes. 5000 (age 21, 0 earlier claim(s))
- repair at or below the full deductible: yes. 4650 vs 5000

| Hard step | Answer if missed |
|---|---|
| the young driver deductible applies | need_info, SAR 0 |
| a Hijri date is converted with the table | need_info, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0006

**approve, SAR 26,650** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-06-12
- driver not authorised: no. domestic_worker; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-06-16, last day 2026-07-02, excused False
- full deductible: yes. 500 (age 24, 0 earlier claim(s))
- repair at or below the full deductible: no. 26900 vs 500
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 86000 - 0 = 86000
- total loss: no. repair 26900 vs 60% of 86000
- payout: yes. 26900 - 500 x 50% = 26650

| Hard step | Answer if missed |
|---|---|
| an endorsement that starts after the accident is ignored | approve, SAR 26,900 |
| a Hijri date is converted with the table | approve, SAR 26,900 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0007

**need_info, SAR 0** (R7_MISSING_damage_photos)

- accident outside the policy period: no. 2026-07-19
- licence not renewed in time: no. renewed 2026-09-25, deadline 2026-09-28
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-07-19, last day 2026-08-03, excused False
- full deductible: yes. 1500 (age 46, 0 earlier claim(s))
- repair at or below the full deductible: no. 4150 vs 1500
- a required document is not logged as received: yes. ['damage_photos']

| Hard step | Answer if missed |
|---|---|
| the log, not the customer, says which documents arrived | approve, SAR 3,775 |
| a Hijri date is converted with the table | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0008

**partial, SAR 28,000** (R4_THIRD_PARTY, R4_CAP)

- accident outside the policy period: no. 2026-05-20
- reported late: no. reported 2026-05-27, last day 2026-06-21, excused False
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- policyholder 0% at fault: no.
- third-party limit binds: yes. 81000 x 75% = 60750; all claims 60750; limit 28000

| Hard step | Answer if missed |
|---|---|
| a third-party limit endorsement applies | partial, SAR 40,000 |
| an endorsement that starts after the accident is ignored | partial, SAR 60,000 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0009

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-06-14
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-06-18, last day 2026-06-29, excused False
- full deductible: yes. 5000 (age 19, 0 earlier claim(s))
- repair at or below the full deductible: yes. 4150 vs 5000

| Hard step | Answer if missed |
|---|---|
| the young driver deductible applies | approve, SAR 3,400 |
| the later of two endorsements of one type is used | approve, SAR 2,275 |
| a Hijri date is converted with the table | approve, SAR 2,275 |

Verdict: ☐ agree ☐ defective, because:

## dev-L7-0010

**need_info, SAR 0** (R7_MISSING_licence_copy)

- accident outside the policy period: no. 2026-05-27
- driver not authorised: no. sponsored_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-05-27, last day 2026-06-16, excused False
- full deductible: yes. 1000 (age 47, 0 earlier claim(s))
- repair at or below the full deductible: no. 75350 vs 1000
- a required document is not logged as received: yes. ['licence_copy']

| Hard step | Answer if missed |
|---|---|
| the log, not the customer, says which documents arrived | approve, SAR 87,000 |
| a medical emergency lifts the named-drivers-only limit | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0001

**approve, SAR 127,800** (R3_OWN_DAMAGE, R3_TOTAL_LOSS)

- accident outside the policy period: no. 2026-06-17
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-06-22, last day 2026-07-02, excused False
- full deductible: yes. 3000 (age 33, 2 earlier claim(s))
- repair at or below the full deductible: no. 90100 vs 3000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 149000 - 21200 = 127800
- total loss: yes. repair 90100 vs 60% of 127800
- payout: yes. 127800 - 3000 x 0% = 127800

| Hard step | Answer if missed |
|---|---|
| an unsigned assessment is ignored | partial, SAR 127,800 |
| earlier payments reduce the sum insured | approve, SAR 149,000 |
| earlier claims that do not count are left out | approve, SAR 114,250 |
| the schedule row of the vehicle in the accident report is used | partial, SAR 13,800 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0002

**partial, SAR 27,203** (R4_THIRD_PARTY, R4_CAP)

- accident outside the policy period: no. 2026-07-04
- reported late: no. reported 2026-07-07, last day 2026-07-19, excused False
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- policyholder 0% at fault: no.
- third-party limit binds: yes. 62950 x 75% = 47212.5; all claims 154462; limit 89000

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | partial, SAR 28,525 |
| a signed supplement adds to the assessment | partial, SAR 22,244 |
| a supplement to a replaced assessment falls with it | partial, SAR 30,619 |
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| several third parties share one limit | partial, SAR 47,213 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0003

**partial, SAR 22,050** (R3_OWN_DAMAGE, R3_TOTAL_LOSS, R3_SUM_INSURED_CAP)

- accident outside the policy period: no. 2026-02-18
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-02-20, last day 2026-03-05, excused False
- full deductible: yes. 1500 (age 37, 1 earlier claim(s))
- repair at or below the full deductible: no. 24950 vs 1500
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 31000 - 8950 = 22050
- total loss: yes. repair 24950 vs 60% of 22050
- payout: yes. 22050 - 1500 x 0% = 22050

| Hard step | Answer if missed |
|---|---|
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| earlier payments reduce the sum insured | approve, SAR 31,000 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0004

**partial, SAR 349** (R4_THIRD_PARTY, R4_CAP)

- accident outside the policy period: no. 2026-07-13
- reported late: no. reported 2026-07-20, last day 2026-07-28, excused False
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- policyholder 0% at fault: no.
- third-party limit binds: yes. 500 x 75% = 375; all claims 62287.5; limit 58000

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | partial, SAR 831 |
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| several third parties share one limit | partial, SAR 375 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0005

**approve, SAR 6,000** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-02-06
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-02-13, last day 2026-02-23, excused False
- full deductible: yes. 2000 (age 28, 2 earlier claim(s))
- repair at or below the full deductible: no. 7000 vs 2000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 69000 - 17200 = 51800
- total loss: no. repair 7000 vs 60% of 51800
- payout: yes. 7000 - 2000 x 50% = 6000

| Hard step | Answer if missed |
|---|---|
| a final decision on an objection changes the fault share | approve, SAR 6,500 |
| earlier claims multiply the deductible | approve, SAR 6,500 |
| the schedule row of the vehicle in the accident report is used | approve, SAR 5,000 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0006

**approve, SAR 68,150** (R3_OWN_DAMAGE, R3_TOTAL_LOSS)

- accident outside the policy period: no. 2026-07-03
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-07-03, last day 2026-07-19, excused False
- full deductible: yes. 2000 (age 51, 1 earlier claim(s))
- repair at or below the full deductible: no. 56800 vs 2000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 93000 - 23350 = 69650
- total loss: yes. repair 56800 vs 60% of 69650
- payout: yes. 69650 - 2000 x 75% = 68150

| Hard step | Answer if missed |
|---|---|
| a final decision on an objection changes the fault share | approve, SAR 68,650 |
| earlier payments reduce the sum insured | approve, SAR 91,500 |
| earlier claims that do not count are left out | partial, SAR 48,800 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0007

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-07-06
- driver not authorised: no. sponsored_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-07-11, last day 2026-07-21, excused False
- full deductible: yes. 2000 (age 38, 3 earlier claim(s))
- repair at or below the full deductible: yes. 1650 vs 2000

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | need_info, SAR 0 |
| a supplement to a replaced assessment falls with it | need_info, SAR 0 |
| earlier claims multiply the deductible | need_info, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0008

**partial, SAR 37,000** (R3_OWN_DAMAGE, R3_TOTAL_LOSS, R3_SUM_INSURED_CAP)

- accident outside the policy period: no. 2026-08-02
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-08-04, last day 2026-08-17, excused False
- full deductible: yes. 1000 (age 45, 0 earlier claim(s))
- repair at or below the full deductible: no. 39100 vs 1000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 38000 - 0 = 38000
- total loss: yes. repair 39100 vs 60% of 38000
- payout: yes. 38000 - 1000 x 100% = 37000

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 37,000 |
| a signed supplement adds to the assessment | approve, SAR 37,000 |
| a final decision on an objection changes the fault share | partial, SAR 37,250 |
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| earlier claims that do not count are left out | partial, SAR 17,900 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0009

**need_info, SAR 0** (R7_MISSING_damage_photos)

- accident outside the policy period: no. 2026-09-02
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-09-03, last day 2026-09-17, excused False
- full deductible: yes. 1000 (age 53, 1 earlier claim(s))
- repair at or below the full deductible: no. 1150 vs 1000
- a required document is not logged as received: yes. ['damage_photos']

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | deny, SAR 0 |
| the log, not the customer, says which documents arrived | approve, SAR 400 |
| earlier claims that do not count are left out | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L8-0010

**approve, SAR 90,000** (R3_OWN_DAMAGE, R3_TOTAL_LOSS)

- accident outside the policy period: no. 2026-05-02
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-05-03, last day 2026-05-17, excused False
- full deductible: yes. 1500 (age 34, 0 earlier claim(s))
- repair at or below the full deductible: no. 55950 vs 1500
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 90000 - 0 = 90000
- total loss: yes. repair 55950 vs 60% of 90000
- payout: yes. 90000 - 1500 x 0% = 90000

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | approve, SAR 41,700 |
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| earlier claims that do not count are left out | approve, SAR 76,150 |
| the schedule row of the vehicle in the accident report is used | partial, SAR 32,000 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0001

**partial, SAR 94,450** (R3_OWN_DAMAGE, R3_TOTAL_LOSS, R3_SUM_INSURED_CAP)

- accident outside the policy period: no. 2026-09-05
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-09-08, last day 2026-09-20, excused False
- full deductible: yes. 5000 (age 19, 3 earlier claim(s))
- repair at or below the full deductible: no. 106650 vs 5000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 140000 - 40550 = 99450
- total loss: yes. repair 106650 vs 60% of 99450
- payout: yes. 99450 - 5000 x 100% = 94450

| Hard step | Answer if missed |
|---|---|
| the young driver deductible applies | partial, SAR 97,450 |
| the later of two endorsements of one type is used | partial, SAR 91,450 |
| earlier payments reduce the sum insured | approve, SAR 135,000 |
| earlier claims that do not count are left out | partial, SAR 71,250 |
| earlier claims multiply the deductible | partial, SAR 96,950 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0002

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-07-30
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-08-17, last day 2026-08-30, excused False
- full deductible: yes. 3000 (age 21, 1 earlier claim(s))
- repair at or below the full deductible: yes. 2000 vs 3000

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 2,250 |
| the driver is the one in the accident report, not in the customer's message | approve, SAR 1,750 |
| the young driver deductible applies | approve, SAR 1,750 |
| a Hijri date is converted with the table | approve, SAR 1,750 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0003

**partial, SAR 1,408** (R4_THIRD_PARTY, R4_CAP)

- accident outside the policy period: no. 2026-07-30
- reported late: no. reported 2026-08-31, last day 2026-08-16, excused True
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- policyholder 0% at fault: no.
- third-party limit binds: yes. 3500 x 75% = 2625; all claims 91350; limit 49000

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | partial, SAR 1,232 |
| an unsigned assessment is ignored | partial, SAR 573 |
| a third-party limit endorsement applies | partial, SAR 2,625 |
| the later of two endorsements of one type is used | partial, SAR 2,625 |
| several third parties share one limit | partial, SAR 2,625 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0004

**approve, SAR 650** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-05-12
- driver not authorised: no. named_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-05-19, last day 2026-06-01, excused False
- full deductible: yes. 1000 (age 38, 1 earlier claim(s))
- repair at or below the full deductible: no. 1650 vs 1000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 84000 - 14050 = 69950
- total loss: no. repair 1650 vs 60% of 69950
- payout: yes. 1650 - 1000 x 100% = 650

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 3,900 |
| a signed supplement adds to the assessment | approve, SAR 200 |
| a supplement to a replaced assessment falls with it | approve, SAR 1,250 |
| earlier claims that do not count are left out | deny, SAR 0 |
| the schedule row of the vehicle in the accident report is used | approve, SAR 1,150 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0005

**partial, SAR 125,800** (R3_OWN_DAMAGE, R3_TOTAL_LOSS, R3_SUM_INSURED_CAP)

- accident outside the policy period: no. 2026-07-30
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-08-27, last day 2026-08-19, excused True
- full deductible: yes. 2000 (age 50, 2 earlier claim(s))
- repair at or below the full deductible: no. 149750 vs 2000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 137000 - 10200 = 126800
- total loss: yes. repair 149750 vs 60% of 126800
- payout: yes. 126800 - 2000 x 50% = 125800

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | approve, SAR 125,800 |
| a final decision on an objection changes the fault share | partial, SAR 125,300 |
| an undecided objection changes nothing | partial, SAR 126,300 |
| earlier payments reduce the sum insured | partial, SAR 136,000 |
| earlier claims multiply the deductible | partial, SAR 126,300 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0006

**approve, SAR 40,400** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-06-04
- driver not authorised: no. domestic_worker; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-06-23, last day 2026-06-21, excused True
- full deductible: yes. 0 (age 24, 0 earlier claim(s))
- repair at or below the full deductible: no. 40400 vs 0
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 78000 - 0 = 78000
- total loss: no. repair 40400 vs 60% of 78000
- payout: yes. 40400 - 0 x 100% = 40400

| Hard step | Answer if missed |
|---|---|
| a signed supplement adds to the assessment | approve, SAR 30,450 |
| an unsigned assessment is ignored | approve, SAR 40,050 |
| the first claim waiver applies | approve, SAR 39,900 |
| an endorsement that starts after the accident is ignored | deny, SAR 0 |
| a cancelled endorsement is ignored | approve, SAR 37,400 |
| a Hijri date is converted with the table | deny, SAR 0 |
| earlier claims that do not count are left out | approve, SAR 39,900 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0007

**approve, SAR 1,500** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-05-25
- licence not renewed in time: no. renewed 2026-07-27, deadline 2026-08-09
- driver not authorised: no. named_driver; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-05-29, last day 2026-06-21, excused False
- full deductible: yes. 2000 (age 37, 2 earlier claim(s))
- repair at or below the full deductible: no. 3000 vs 2000
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 95000 - 23750 = 71250
- total loss: no. repair 3000 vs 60% of 71250
- payout: yes. 3000 - 2000 x 75% = 1500

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 2,400 |
| a supplement to a replaced assessment falls with it | approve, SAR 1,900 |
| a final decision on an objection changes the fault share | approve, SAR 1,000 |
| earlier claims multiply the deductible | approve, SAR 2,250 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0008

**deny, SAR 0** (R3_BELOW_DEDUCTIBLE)

- accident outside the policy period: no. 2026-04-04
- driver not authorised: no. insured; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-04-10, last day 2026-04-19, excused False
- full deductible: yes. 1500 (age 53, 1 earlier claim(s))
- repair at or below the full deductible: yes. 1100 vs 1500

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 2,075 |
| a supplement to a replaced assessment falls with it | approve, SAR 1,225 |
| an unsigned assessment is ignored | approve, SAR 2,175 |
| a deductible endorsement applies | approve, SAR 850 |
| a Hijri date is converted with the table | approve, SAR 850 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0009

**need_info, SAR 0** (R7_MISSING_damage_photos)

- accident outside the policy period: no. 2026-03-05
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-03-23, last day 2026-03-24, excused False
- full deductible: yes. 6000 (age 20, 2 earlier claim(s))
- repair at or below the full deductible: no. 35000 vs 6000
- a required document is not logged as received: yes. ['damage_photos']

| Hard step | Answer if missed |
|---|---|
| the first logged notice is the reporting date, not the form | deny, SAR 0 |
| the log, not the customer, says which documents arrived | approve, SAR 35,000 |
| public holidays are not business days | deny, SAR 0 |
| a reporting deadline on a day off moves to the next business day | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:

## dev-L9-0010

**approve, SAR 1,575** (R3_OWN_DAMAGE)

- accident outside the policy period: no. 2026-04-07
- driver not authorised: no. relative; allowed ['domestic_worker', 'insured', 'named_driver', 'relative', 'sponsored_driver']
- reported late: no. reported 2026-05-12, last day 2026-05-03, excused True
- full deductible: yes. 1500 (age 22, 1 earlier claim(s))
- repair at or below the full deductible: no. 1950 vs 1500
- a required document is not logged as received: no. []
- two signed assessments contradict each other: no.
- remaining sum insured: yes. 112000 - 14850 = 97150
- total loss: no. repair 1950 vs 60% of 97150
- payout: yes. 1950 - 1500 x 25% = 1575

| Hard step | Answer if missed |
|---|---|
| a signed assessment replaces the earlier one | approve, SAR 2,425 |
| a supplement to a replaced assessment falls with it | approve, SAR 2,525 |
| an unsigned assessment is ignored | approve, SAR 2,025 |
| an endorsement that starts after the accident is ignored | deny, SAR 0 |
| earlier claims that do not count are left out | deny, SAR 0 |

Verdict: ☐ agree ☐ defective, because:
