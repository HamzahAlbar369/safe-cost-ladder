# Plan v2: a dataset hard enough to need a ladder

Status: **steps A to C are done** (Hamzah passed the 40 review tickets; D6.1-D6.3). **Step D is
built and waits for spend approval** (D6.4). Steps E to G and section 7 are not decided. Measured figures come from `reports/v2/headroom.txt`
(runs `matrix-dev-full-1`, `matrix-shifted-full-1`, `matrix-dev-pilot-1`; regenerate with `reports/v2/headroom.py`)
or `reports/metrics.json`. Costs, sizes and target accuracies for v2 are **estimates or targets**, marked as such.

## 1. What is wrong today

| Finding | Evidence | Consequence |
|---|---|---|
| Almost no ticket separates the models | On dev, all 9 configs are right on 377 of 400 tickets | 23 tickets decide every comparison; more rows of the same kind would not help |
| No fair ticket has beaten `opus-high` | It fails 1 dev and 4 shifted tickets; all 5 read as text defects (`docs/SOLVABILITY.md`, D4.2) | We have no legitimately Opus-hard item, and some "difficulty" is noise |
| Dev and held-out share wording | Same 6 template families per language, two phrasings per fact (`templates/bank_en.py`) | Held-out tests new numbers, not new language or new situations |
| Tickets are short and pre-digested | Facts are often labelled fields, one rule usually decides, 35 adjudication designs on dev | It tests lookup more than judgement |
| Per-task samples are small | `opus-high` adjudicate 179/180 has a 95% CI of 0.969 to 0.999 | One ticket can pass or fail a floor |
| Cost of a wrong answer is never used | `cost_of_error_usd` is loaded from config but no decision reads it | See below |

**The last row matters most for the product.** With the project's own error costs ($50 per wrong adjudication), `opus-low`
is the cheapest single config on dev ($0.159 per ticket against $0.768 for `haiku-low`) because errors dwarf model
spend. The $50 is illustrative and the error counts are tiny, but CPST alone can favour a cheap, wrong answer.

Two things are fine and should be kept: the record/replay harness, and run-to-run stability (3 of 360 repeated cells
changed correctness).

## 2. The rule for "hard"

Making Opus fail is easy with vague tickets, and worthless. Every hard ticket must be **hard but decidable**:

1. **One answer.** Gold comes from the rules engine, and a second, separately written solver must agree.
2. **Everything needed is in the ticket or policy.** Each deciding fact is linked to the text span that states it.
3. **Every hard step matters.** Undo one step (use the old assessment, miss the endorsement) and the payout must
   change. This also tells us *which* step a model missed, from its wrong number.
4. **No difficulty from defects.** Typos never touch a deciding fact; who did what is never ambiguous.
5. **Never pick tickets because Opus failed them.** That collects mislabelled items and flatters the result
   ([study of adversarially built benchmarks](https://arxiv.org/abs/2111.08181)). We tune the *generator* on pilot
   tickets, then draw fresh ones for the real splits.

## 3. New difficulty levels

L1-L5 stay as the easy traffic. Four levels are added:

| Level | What makes it hard | Example | Target `opus-high` accuracy |
|---|---|---|---|
| **L6 Case file** | 5-8 documents (claim form, Najm report, assessments, schedule, chat thread) that disagree; the policy says which source wins | The first fault share is replaced after an objection | 85-95% |
| **L7 Amended policy** | Endorsements with start dates that change base clauses, exceptions to exceptions, Hijri dates, a holiday calendar | A young-driver deductible that applies only after 1 May | 75-90% |
| **L8 History** | Earlier claims change this one: reduced sum insured, annual limits, several vehicles or claimants sharing a cap | A claim paid in April lowers the total-loss threshold in June | 65-85% |
| **L9 Combined** | L6 + L7 + L8, 4-8 dependent steps, long and distracting files, EN/AR mixed | Below | 40-65% |

These bands are targets, not predictions. Only a paid pilot shows whether they hold. The direction has support:
[RuleArena](https://arxiv.org/abs/2412.08972) found models of its time mixed up similar rules, were distracted by irrelevant
facts and slipped on arithmetic.

**Worked L9 example.** Sum insured SAR 90,000; a claim of 22,000 was already paid this year. The first assessment
says 39,900, and a signed replacement says 43,500. Najm first gave 50% fault, then 25% on objection. The driver is a
named 23-year-old, and an endorsement sets a 2,500 deductible for named drivers under 25.

*Correct:* remaining cover is 68,000. The repair, 43,500, exceeds 60% of that (40,800), so it is a total loss. The payout is
68,000 - 25% x 2,500 = **67,375**.

| Missed step | Wrong answer |
|---|---|
| Earlier claim | 42,875 |
| Replacement assessment | 39,275 |
| Fault objection | 66,750 |
| Young-driver endorsement | 67,750 |

Each difficulty source is a separate dial (documents, rule steps, distractors, length, language mix), so we can plot
accuracy against each and see what actually breaks each model.

**Other tasks:** `faq` gains multi-clause questions; `extract` gains several records with corrections; `intent` gains
messages with two requests and a priority rule. A new `review` task (find the error in a colleague's decision) is
optional.

## 4. More, and more varied, data

- **Situations:** from 35 adjudication designs to about 120, built by combining rule modules.
- **Language:** at least 8 phrasings per fact, plus an LLM rewrite step for prose. A rewrite is rejected if any
  deciding fact is lost or changed. Use a non-Anthropic model so the test models do not write their own exam (D1.6).
- **Real separation:** dev, held-out and shifted get different template families **and** different rule combinations.
- **Fresh held-out:** the current one has been used once and reported. V2 needs a new sealed split; v1 stays as is.
- **Generate many, record some:** a bank of about 5,000 tickets costs little without API calls. Recording is the expense.

Proposed recorded sizes, with 40% L1-L5, 35% L6-L8 and 25% L9:

| Size | Dev / held-out / shifted | What it can show | 9 configs, live | ~5 configs, live | ~5 configs, batch price |
|---|---|---|---:|---:|---:|
| **Lean (recommended)** | 600 / 600 / 300 | Differences of about 10 points on the hard levels (needs about 233 tickets) | $285 | $158 | $79 |
| Full | 1000 / 1000 / 500 | Differences of about 5 points overall (needs 625-939) | $475 | $264 | $132 |

These use assumed token counts, so the pilot must replace them. Batch calls give no usable latency, so that option
also needs a small live sample. About **$70** of the $100 budget is left in the ledger.

Results are reported twice: **by level** (what each model can do) and **weighted to a realistic traffic mix** (what a
desk would save). Otherwise adding hard tickets would just move the headline.

## 5. Beyond a cost ladder

In value order, once the data can measure them:

1. **Minimise total cost, not model cost:** model spend + chance of error x cost of error. CPST stays as a second metric.
2. **A human-review rung.** If Opus can fail, the ladder needs somewhere to go: hand over when expected loss exceeds
   the review price. Report accuracy against share handed over.
3. **Extract, then compute** (cut in D3.7). The model reads the facts and code applies the rules. It may beat every
   ladder where arithmetic is the problem, so it is a required baseline, and a reason to put difficulty in *reading*.
4. **Retry the router.** It failed when 94% of dev tickets were easy for everyone. Harder data gives it something to
   learn. Set the keep/drop rule before running.
5. **Better checks.** Today's checks miss two Haikus agreeing on one wrong answer. Test cross-model agreement and
   checks aimed at the step most often missed.

## 6. Order of work

| Step | Output | Gate | Paid (estimate) |
|---|---|---|---:|
| A. Fix v1 defects | Driver names, pronouns, typos on deciding facts, contradictory documents; the spend-ledger race (`Ledger.entries()` reads without the write lock, so a parallel run can crash) | New QA scans report 0; ledger concurrency test passes | $0 |
| B. Rules v3 | Endorsements, source priority, history, holidays; second solver | Both solvers agree on 10,000 random cases | $0 |
| C. Generator L6-L9 | Case files, fact-to-text links, step-removal test | Every hard step changes the answer; you review 40 tickets | $0 |
| D. Pilot | About 20 tickets per new level x 3 configs, up to 3 rounds | Levels get harder in order; every all-model failure is read, under 2% defective | ~$7 a round |
| E. Freeze and record dev | Dev recording, new floors and budgets | Signed off before any tuning | see section 4 |
| F. Policies | Items in section 5 | Chosen on dev only | small |
| G. Final | One sealed held-out run, new report | Same `freeze-*` protocol | see section 4 |

**If Opus still scores above target after three pilot rounds,** we report that and add longer files and more
dependent steps. We do not loosen the "one answer" rule.

**A useful pilot check:** give failing configs the correct facts directly. If they then succeed, the difficulty is
reading; if not, it is reasoning. That decides whether extract-then-compute is the better product.

## 7. Decisions needed

1. **Budget.** Raise the Anthropic cap from $100 to about $250 to cover the lean size live, plus the pilot. Without a raise:
   pilot plus a smaller dev set only.
2. **Models.** Opus 5.6 and Sonnet 5.6 are out at the same list prices as the 5.5 versions tested here. Recommended:
   move to 5.6, since everything is re-recorded anyway. This changes locked decision 1.
3. **Objective.** Make total cost including errors the headline. This needs realistic error and review prices from you.
4. **Domain.** Stay with motor insurance. The rules, checker and bilingual text carry over, and depth is what is missing.

`CLAUDE.md` still describes the October hackathon deadline and phases; it needs updating once these are settled.
