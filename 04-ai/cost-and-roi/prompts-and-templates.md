---
title: Prompts and templates for AI cost and ROI decisions in a grooming business
domain: ai
type: cost-and-roi
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, roi-formulas.md, measurement-plan.md, hidden-costs.md, playbook.md, ../prompt-library/finance-and-pricing-prompts.md, ../prompt-library/setup-prompts.md, ../ai-x-pet-grooming/ai-business-planning-and-finance/_overview.md, ../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../../06-skills/strategy-and-planning/coreyhaines31--pricing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates for AI cost and ROI decisions

Copy-paste material for the money decisions in this folder: seven prompts for any general chat assistant (ChatGPT, Claude, Gemini), three spreadsheet templates and three short scripts for vendors. The master prompt collection is [prompt-library](../prompt-library/fundamentals.md); the prompts here are only the ones about what AI costs and whether it pays.

Two rules for all of them:

- Fill every bracket with your own numbers. A language model will happily do arithmetic on invented inputs.
- Ask it to show the arithmetic, then check one line with a calculator. Models still make calculation slips; a spreadsheet does not.

Do not paste client names, phone numbers or card details. Totals and counts are all these prompts need. Privacy detail: [privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md).

## Prompt 0: the numbers block (paste at the top of every prompt below)

```
MY BUSINESS NUMBERS
Type: [3-groomer salon / mobile van / home-based solo / N locations]
Average ticket before tips: $[80]
Dogs groomed per week: [90]
Maximum dogs per week at current staffing: [105]
Groomer pay on an extra dog (commission + payroll burden): $[40.32] (enter 0 if I groom it myself)
Supplies per dog: $[3.20]   Card fee per dog: $[2.23]
New clients per month: [24]   Share who return for a second visit: [60]%
Visits per year for a regular: [7]   Yearly retention of regulars: [75]%
Inbound calls per week: [100]   Missed: [28]
No-show and late-cancel rate: [5.6]%
Paid front-desk hours per week: [25] at $[16]/hour
My own admin hours per week: [9]
```

The bracketed values are the model salon from [roi-formulas.md](roi-formulas.md).

## Prompt 1: work out my unit values

```
Using MY BUSINESS NUMBERS above, calculate and show the arithmetic for:
1. Contribution per extra dog = ticket − groomer pay on that dog − supplies − card fee.
2. First-year value of a new client = contribution × (1 + second-visit rate × (visits per year − 1)).
3. Lifetime value of a new client = contribution + second-visit rate × (contribution × visits per year ÷ (1 − retention)).
4. Open slots per week = maximum dogs − dogs groomed.
5. Missed-call rate.
Present the five results in a table. Do not round until the final figure. If any input looks implausible for a grooming business, tell me which and why.
```

Expected for the model salon: $34.25, about $158, about $610, 15, 28%. (The folder uses $34, $156 and $603, which come from slightly different rounding in the source models.)

## Prompt 2: should I buy this tool?

```
Act as a sceptical small-business finance adviser. I own a pet grooming business; numbers above.
I am considering: [tool name and what it does].
Price: $[129]/month, billed [monthly/annually], includes [500 unique callers], overage [$0.26 per extra caller].
I expect to spend [8] hours setting it up and [2] hours a month checking it. Value my time at $20/hour.

Do the following, showing arithmetic:
1. True monthly cost = subscription + likely overage + monitoring hours × $20 + setup hours × $20 ÷ 12.
2. Break-even: extra dogs per month and new clients per month needed to cover true cost.
3. Capacity check: compare break-even dogs with my open slots.
4. Three scenarios (conservative, typical, optimistic) for incremental bookings. State every assumption. Apply a 50% incrementality factor to any booking the tool "handles" unless I give you test data.
5. The cheapest non-AI way to solve the same problem, and how much of the benefit it would capture.
6. A verdict: buy, pilot for 30 days, or skip. Give the one number I should measure during a pilot and the threshold for keeping it.
Do not use any statistic you cannot attribute. If you need a figure I have not given, ask me for it.
```

## Prompt 3: audit my AI and software spend

```
Below is a list of every software and AI subscription my grooming business pays for: name, monthly cost, what I use it for, contract end date.
[paste list]

1. Group them by the job they do (booking, reminders, review requests, phone, texting, content, automation, bookkeeping, other).
2. Flag every job covered by more than one tool.
3. For each tool, calculate break-even dogs per month using my contribution per dog of $[34].
4. Rank the tools from most to least likely to be earning their cost, and list the question I must answer to be sure for each.
5. Recommend what to cancel, what to downgrade and what to keep, with the monthly saving.
6. Total my spend as a percentage of monthly revenue of $[30,000] and compare with a ceiling of 1%.
```

## Prompt 4: read my weekly scorecard

```
Here are 12 weeks of my scorecard as CSV. Columns: week, calls, answer_rate, new_clients, ai_sourced_new_clients, open_slots, no_show_pct, rebook_pct, addon_per_dog, admin_hours, ai_spend, notes.
[paste CSV]
The tool "[name]" went live in week [5]. True monthly cost $[202].

1. Compare weeks 1-4 (baseline) with weeks 5-12 for each metric. Show averages and the change.
2. Tell me which changes are larger than normal week-to-week bounce in the baseline and which are not. Be honest about small numbers.
3. Check the notes column for anything else that could explain a change.
4. Estimate monthly net gain: MIN(incremental new clients, open slots) × $[156] − true cost. Give a low and high figure.
5. State plainly: keep, fix-and-retest, or cancel, under my rule "net gain must be at least 2× true cost by day 60".
```

## Prompt 5: turn a vendor's claim into my numbers

```
A vendor says: "[paste the claim, e.g. 'Our customers recover $4,000 a month in missed revenue']".
Translate this for my business using the numbers above.
1. What would have to be true (calls, miss rate, conversion) for this to hold for me?
2. Restate the figure as contribution, not revenue, using my contribution per dog.
3. Apply 50% incrementality and my open-slot limit.
4. Give me the five questions to ask the vendor to test the claim.
```

## Prompt 6: compare phone options on one basis

```
Last month my business phone had [400] inbound calls, [1,050] total minutes, about [280] unique callers, and [112] missed calls.
Compare the monthly cost of:
A) a caller-based AI plan: $[129] for [500] unique callers, $[0.26] per extra caller
B) a minute-based AI plan: $[295] for [450] minutes, $[0.65] per extra minute
C) a human answering service: $[720] for [200] minutes, $[3.50] per extra minute
D) a part-time employee: [25] hours/week at $[16]/hour plus 12% burden
for two cases: answering only the missed calls, and answering all calls.
Show a table and tell me the cheapest option in each case and at what call volume the ranking changes.
```

Take the plan prices from the vendors' own pages; the examples are from [cost-inventory.md](cost-inventory.md).

## Prompt 7: plan a 30-day pilot

```
I am going to pilot [tool] for 30 days. Write me a one-page pilot plan with: the single primary metric, one guardrail metric, the baseline figures I need (from the numbers above), a weekly 15-minute check routine, the day-14 / day-30 / day-60 decision rules, and a cancellation reminder with the date. Keep it to what one busy groomer can actually do.
```

## Template A: AI spend register (one row per tool)

| Tool | Job it does | Sticker $/mo | Billing unit and cap | Overage rate | Contract ends | Monitoring h/mo | True $/mo | Break-even dogs | Primary metric | Last month's result | Keep? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Chat assistant | Writing, analysis | 20 | Seat | — | Monthly | 0 | 22 | 0.6 | Admin hours | 11 h saved | Yes |
| AI receptionist | Missed calls | 129 | 500 callers | $0.26 | Monthly | 2 | 202 | 5.9 | AI-sourced new clients | 3 | Review day 60 |

Formulas: `True $/mo = sticker + expected overage + monitoring × 20 + setup hours × 20 ÷ 12 + error allowance`; `Break-even dogs = True $/mo ÷ contribution per dog`.

## Template B: pilot one-pager

```
Tool: ____________   Start date: ______   Cancel-by date if failing: ______
Problem it should fix: ______________________________________
Primary metric: ____________  Baseline (4-week average): ____  Target: ____
Guardrail: ____________  Limit: ____
True monthly cost: $____   Break-even: ____ new clients / ____ dogs a month
Open slots per week at start: ____
Weekly check (day and time): ____________
Day 14: live with real clients?  Y / N
Day 30: metric moved, guardrail fine?  Y / N   Action: ________
Day 60: net gain ≥ 2 × true cost?  Y / N   Decision: keep / cancel
```

## Template C: monthly ROI line (spreadsheet)

| Cell | Label | Formula |
|---|---|---|
| B1 | AI-sourced new clients (matched by phone number) | input |
| B2 | Incrementality factor | input (start at 0.5) |
| B3 | Open slots in the month | input |
| B4 | First-year value of a new client | input |
| B5 | Paid hours actually removed | input |
| B6 | Hourly cost of those hours | input |
| B7 | True monthly cost | from Template A |
| B8 | Net gain | `=MIN(B1*B2,B3)*B4+B5*B6-B7` |
| B9 | Multiple of cost | `=B8/B7` |
| B10 | Owner hours saved (reported, not converted to dollars) | input |

## Scripts for vendors

**Before a demo (email):**

> Before we book a demo, could you confirm in writing: (1) the billing unit and overage rate, (2) what happens at the cap, (3) whether I can pay monthly for the first 90 days, (4) whether it reads and writes appointments in [my grooming software], and (5) whether I can export contacts, transcripts and consent records. I run a [3-groomer] shop and will decide on a 30-day measured pilot.

**Asking for a monthly pilot:**

> I am happy to pay your monthly rate for 90 days. If the tool's net gain is at least twice its true cost by day 60, I will consider the annual plan after day 90. If your terms only allow annual, I will pass for now.

**Cancelling:**

> Please cancel our subscription effective [date] and confirm in writing that no further charges will be made. Please also send an export of our contacts, conversation logs and opt-out records before the account closes.

## How a groomer makes money with this

1. Fill in Prompt 0 once and save it in a note; it makes every other prompt take two minutes.
2. Run Prompt 3 on your current subscriptions today. Cancelling one $20-a-month duplicate covers the chat assistant.
3. Use Prompt 2 before any purchase above $50 a month and Prompt 5 whenever a vendor quotes "revenue recovered".
4. Keep Template A as a living register and review it on the first Monday of each quarter.
5. Send the pre-demo email before every demo. It filters out contract traps and saves you the demo hour.
