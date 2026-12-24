---
title: Test log template and monthly routine
domain: lead-conversion
layer: general
type: ab-testing-booking-funnel
angle: test-log-template
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [small-sample-methods.md, test-backlog.md, mistakes.md, ../lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../funnel-leak-diagnosis/diagnostic-framework.md, ../funnel-metrics-and-benchmarks/scorecard-template.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Test log template and monthly routine

A test log is one page per test, written mostly before the test starts. It does three jobs: it forces the decision rule to be set in advance, it stops you re-testing things you already tried, and after a year it is the record of what actually works in your business. A spreadsheet tab, a shared document or a paper binder all work.

## The template

Copy this block for each test. Sections 1–3 are filled in **before** the first lead. Section 4 during. Sections 5–6 at the end.

```
TEST LOG ENTRY

ID: T-___            Name: _______________________________
Owner: ____________  Date written: ___________

1. WHY
Leak this addresses (stage and $ gap from diagnosis): ____________________
Hypothesis: If we [change], then [primary metric] will rise from about
___% to at least ___%, because ___________________________________.

2. WHAT
Version A (current): _____________________________________________
Version B (change):  _____________________________________________
Exact wording / setting / screenshot location: ____________________
Who must do what differently: _____________________________________
Stage of funnel: reach / offer / close / show / rebook
Leads passing this point per month: ____

3. HOW WE WILL DECIDE  (do not change after start)
Design: alternating weeks / per-lead alternation / before-after / software split
Primary metric (numerator ÷ denominator): ________ ÷ ________
Data source: _____________________________________________________
Guardrail metric (must not get worse): ____________________________
Planned sample per version: ____   Hard maximum per version: ____
One planned early look at: ____ per version
    (stop early only if chance of better ≥98% or ≤10%)
Adopt threshold (chance B is better): 80% / 90% / 95%
    Reason for that threshold: free & reversible / monthly cost / hard to undo
Start date: ________   Expected end date: ________
Things we will NOT change during the test: _______________________

4. RUNNING NOTES
Week | Version | Leads in denominator | Successes | Anything unusual
_____|_________|______________________|___________|__________________
_____|_________|______________________|___________|__________________
_____|_________|______________________|___________|__________________
_____|_________|______________________|___________|__________________
Was the version actually delivered as planned? (spot-check 3 contacts per week; tell callers if you record): ____

5. RESULT
                  A            B
Denominator      ____         ____
Successes        ____         ____
Rate             ____%        ____%
Chance B is better: ____%
Guardrail:   A ____   B ____   worse? Y / N
Confounders noted: _______________________________________________
What we heard or read in 5 contacts per version: ___________________

6. DECISION
[ ] Adopt B   [ ] Keep A   [ ] Extend once to ____ per version   [ ] Inconclusive: keep the cheaper
Decided on: ________  by: ________
Planning lift (use half the observed lift): ____ points
Estimated value per month: ____ extra kept appointments × $____ = $______
Follow-up check date (rate still holding 90 days later?): ________
What we learned, in one sentence: __________________________________
```

## Spreadsheet version

One row per test for the index tab. Column headers to paste:

```
ID | Name | Stage | Hypothesis | Version A | Version B | Design | Primary metric | Guardrail | Planned n per version | Threshold | Start | End | A denom | A success | B denom | B success | A rate | B rate | Chance B better | Guardrail OK | Decision | Planning lift (pts) | Est. $/month | 90-day check | Lesson
```

Formulas (row 2; adjust the letters to your columns: N = A denominator, O = A successes, P = B denominator, Q = B successes):

```
A rate            =O2/N2
B rate            =Q2/P2
Chance B better   =NORM.S.DIST((Q2/P2-O2/N2)/SQRT((O2/N2)*(1-O2/N2)/N2+(Q2/P2)*(1-Q2/P2)/P2),TRUE)
```

The formula returns an error when a rate is exactly 0% or 100% in both versions, and should not be read below about 20 per version; see [small-sample-methods.md](small-sample-methods.md).

## Filled example

```
ID: T-003            Name: Two-slot offer on new-lead calls
Owner: Dana (owner)  Date written: 2 March

1. WHY
Leak: offer stage, 72% vs 90% target, about $2,060/month of first-year value.
Hypothesis: If staff offer two specific slots right after the price, then
booked ÷ reached will rise from about 40% to at least 55%, because 11 of 15
unoffered leads last month were price questions answered and left hanging.

2. WHAT
A: after price, "Let us know if you'd like to book."
B: after price and the safety questions, "I have Thursday at 9 or Friday at 1. Which is better for [pet]?"
Card with B wording taped to both phones on B weeks only.
Stage: offer.  Leads passing: about 53 reached per month.

3. HOW WE WILL DECIDE
Design: alternating weeks, A first.
Primary: new leads booked ÷ new leads reached (tracker).
Guardrail: first-timer show rate.
Planned: 40 per version. Max 60. Early look at 20.
Threshold: 80% (free and reversible).
Start 9 March. Expected end late April.
Not changing: prices, ad spend, phone hours, follow-up texts, and the bite,
health, age and vaccine questions, asked before any time is offered.

4. RUNNING NOTES
Wk 1 | A | 13 | 5  | normal
Wk 2 | B | 14 | 8  | normal
Wk 3 | A | 14 | 6  | rain all week, fewer walk-ins
Wk 4 | B | 12 | 7  | Jess out two days; Sam covered and used the card
Wk 5 | A | 13 | 5  | normal
Wk 6 | B | 14 | 9  | normal
Delivered as planned? Listened to 3 calls each week. Week 2: one B call
missed the offer. Otherwise yes.
Early look (after week 4): A 11 of 27, B 15 of 26. Chance about 89%. Continued.

5. RESULT
                  A            B
Reached           40           40
Booked            16           24
Rate              40%          60%
Chance B is better: 96%
Guardrail: show rate A 14 of 16, B 21 of 24. Not worse.
Confounders: rain in an A week; staff cover in a B week. Neither large.
Heard: on B calls, owners picked a slot without discussing it; two asked
for a different day and were booked.

6. DECISION
[x] Adopt B.   Decided 20 April by Dana.
Planning lift: 10 points (half of 20).
Value: 53 reached × 0.10 × 0.85 show = 4.5 kept appointments × $85 = $380/month
in first visits (about $1,580 in first-year revenue at $350 each; keep about 42%).
90-day check: 20 July.
Lesson: asking with two specific times works; staff need the card for about
three weeks before it is habit.
```

The example's early look fell at 27 and 26 instead of exactly 20 because weeks do not end on round numbers; that is fine as long as it is the one planned look.

## Monthly routine (30 minutes, first Monday)

1. **Close** any test that reached its planned sample: fill sections 5 and 6. Do not leave tests running "to see".
2. **Check delivery** on running tests: was B actually done? A test of a script nobody used is a test of nothing.
3. **90-day checks:** for each adopted change, compare the current three-month rate with the test's B rate. If it has fallen back to A's level, either the win was noise or the behavior lapsed; listen to five contacts to find out which.
4. **Start** the next test from the [backlog](test-backlog.md): write sections 1–3, tell staff, mark A and B weeks on the wall calendar.
5. **Update the scorecard** with any adopted change so the funnel numbers carry a note explaining the shift ([scorecard-template.md](../funnel-metrics-and-benchmarks/scorecard-template.md)).

## What a year of entries tells you

After 6–8 entries, sort by decision.

- **Adopted and held at 90 days:** your playbook. Put these into the [training kit](../front-desk-training-and-accountability/training-program.md).
- **Adopted and faded:** behavior changes that need a system (a card, a saved reply, a checklist) to stick.
- **Inconclusive:** things that do not matter much at your volume. Stop debating them.
- **Kept A:** ideas not to try again unless something changes.

Expect only some tests to produce a keeper (the author's working assumption is roughly one in three; unsourced). That is normal and is the reason to log the losers as carefully as the winners.

## How a groomer makes money with this

- Create the log today with one entry, even if the "test" is a change you already made last month. Write down what you changed and what the numbers were before and after.
- Fill in section 3 before starting anything new. Ten minutes of writing the rule in advance is what makes the result believable later.
- Use half the observed lift when estimating dollars. It keeps your forecasts honest and stops one lucky test from justifying a new hire.
