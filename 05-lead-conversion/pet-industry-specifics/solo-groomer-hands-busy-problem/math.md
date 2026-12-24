---
title: Hands-busy math — leads lost while grooming and what each fix is worth
domain: lead-conversion
layer: pet-industry-specifics
type: solo-groomer-hands-busy-problem
angle: math
applies_to: [mobile, home-based, salon]
revenue_lever: acquisition
related: [tools.md, fundamentals.md, daily-routine.md, ../groomer-dollar-math/_overview.md, ../grooming-funnel-benchmarks/_overview.md]
builds_on: [../../general/missed-calls-and-after-hours/revenue-impact.md, ../../general/speed-to-lead/revenue-impact.md, ../../general/missed-calls-and-after-hours/missed-call-data.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Hands-busy math

Layer 1 gives the general method for pricing a missed call ([missed-calls-and-after-hours/revenue-impact.md](../../general/missed-calls-and-after-hours/revenue-impact.md)) and slow response ([speed-to-lead/revenue-impact.md](../../general/speed-to-lead/revenue-impact.md)). The grooming-wide lead-value models are in [groomer-dollar-math](../groomer-dollar-math/_overview.md). This file does one narrow calculation: how many first grooms a one-person business loses because its only person is grooming, and what each level of fix is worth against its cost.

Almost every input below is an assumption. Sourced inputs are linked; the rest are marked. Replace them with your own four-week count.

## Inputs

| Input | Value | Basis |
|---|---|---|
| Dogs per week | 30 (6 a day, 5 days) | unsourced estimate |
| Average ticket | $85 salon / $125 mobile | brief's typical range, unsourced estimate |
| Rebook cycle | 6 weeks → 8.67 visits a year | unsourced estimate |
| Share of first-timers who become regulars | 55% | canonical salon model, unsourced estimate |
| New-lead phone calls per week | 5 | unsourced estimate; count yours |
| Share of open hours with hands on a dog | 80% | 6.5 of 8 hours, unsourced estimate |
| Missed callers who leave voicemail | 15% | [Quo, 18M+ missed calls, Jul–Sep 2026](https://www.quo.com/blog/why-callers-dont-leave-voicemail/); all small businesses on one phone platform, not grooming |
| Missed callers who try again or text unprompted | 25% of the rest | unsourced estimate |
| Share of reached leads who book **and** show | 50% | unsourced estimate; the canonical models run from 47.5% (mobile) to 58.5% (home-based) |
| Working weeks | 50 | |

**Value of one kept new client, year one** (from [groomer dollar math](../groomer-dollar-math/value-of-a-lead.md))

- At an $85 ticket: $85 × (1 + 0.55 × 6) = **$366**. It assumes 7 visits a year, because real clients slip past six weeks.
- Mobile at $125: **$738**. Home-based at $70: $343 (each uses its own model's regular rate and visits).

These include the first visit, so never add it again. They ignore tips, referrals and years two onward.

## Baseline: default voicemail, call back when possible

| Step | Calculation | Per week |
|---|---|---|
| New-lead calls | | 5.00 |
| Answered live | 5 × 20% | 1.00 |
| Missed | 5 × 80% | 4.00 |
| Leave voicemail, get called back | 4 × 15% | 0.60 |
| Do not leave voicemail | 4 − 0.60 | 3.40 |
| Try again or text on their own | 3.40 × 25% | 0.85 |
| **Never reached** | 3.40 − 0.85 | **2.55** |
| Reached in total | 1.00 + 0.60 + 0.85 | 2.45 |
| Booked and kept | 2.45 × 50% | 1.23 |
| **Lost first grooms** | 2.55 × 50% | **1.28** |

Per year: 1.275 × 50 = about **64 lost first grooms**.

- First-visit revenue lost: 63.75 × $85 = **$5,419**.
- Year-one revenue lost, first visits included: 63.75 × $366 = **$23,300**.
- Mobile ($125 ticket, $738 value): $7,969 in first visits; about $47,000 in year-one revenue.

For scale, the same groomer's total revenue is 30 × $85 × 50 = $127,500. Half of all new-lead calls end with nobody ever speaking to the owner (2.55 of 5).

A caution on the direction of the estimate: in a CallRail survey of 1,000 US consumers, 21% said they immediately call another business after an unanswered call and 78% said they had at some point abandoned a business over one ([CallRail, Sept 2025](https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever)). If more owners than assumed here come back on their own (grooming is local, and some callers want *you* specifically because of a referral), the loss is smaller. Referral leads wait longer than Google-search leads (unsourced).

## What each fix recovers

| | Baseline | Level 1: missed-call text + callback blocks | Level 3: AI receptionist answering missed calls |
|---|---|---|---|
| Assumption | — | 45% of non-voicemail missed callers reply to the text (unsourced) | 70% of missed callers stay on and give details (unsourced) |
| Reached from the 4 missed calls | 0.60 + 0.85 = 1.45 | 0.60 + (3.40 × 45% = 1.53) = 2.13 | 4 × 70% = 2.80 |
| Extra leads reached per week vs baseline | — | 0.68 | 1.35 |
| Extra first grooms per week (× 50%) | — | 0.34 | 0.675 |
| Extra first grooms per year | — | 17 | 33.75 |
| Extra first-visit revenue | — | $1,445 | $2,869 |
| Extra year-one revenue (× $366) | — | $6,222 | $12,353 |
| Annual tool cost | $0 | $180–$420 | $588 (a $49 plan) to $1,788 (a $149 plan) |

Tool prices are from [tools.md](tools.md).

**The step that matters is the first one.** With open slots, going from nothing to a missed-call text and fixed callback blocks recovers about 17 first grooms a year for about $15–$35 a month.

**The AI step is marginal on first-visit revenue and positive on client value.** Over Level 1, the AI receptionist adds 2.80 − 2.13 = 0.67 reached leads a week, 0.335 bookings, about 16.75 first grooms a year: $1,424 in first visits and $6,131 in year-one revenue, against $588–$1,788 a year. On a $149 plan it does not pay back from first visits alone ($1,424 < $1,788); it pays back only if those dogs come back. On a $49 plan it pays back either way, but only if your unanswered calls, regulars included, stay under the plan's 250 minutes. At 40 calls a week and 2 minutes each, 80% unanswered is about 277. Move regulars to online booking first, or price the next plan. With 2 new-lead calls a week instead of 5, the extra is about 6.7 first grooms a year ($570), which does not cover even the cheapest plan on first visits.

## The capacity cap

The figures above assume every recovered lead can be given a slot. A solo groomer often cannot.

- 30 slots a week on a 6-week cycle is a book of about 180 regular dogs (30 × 6).
- If 20% of regulars are lost each year to moves, deaths and switching (unsourced estimate, as in the canonical home-based model), that is 36 dogs to replace.
- If 55% of first-timers stay, replacing 36 regulars takes 65 new first-time clients a year, about 1.3 a week.
- The baseline already brings in 1.23 a week from phone leads alone, before texts and referrals.

So a groomer with a full book and normal attrition needs few of the lost 64. For that groomer the value of recovering them is different:

| Situation | What recovered leads are worth |
|---|---|
| Open slots (say 4 a week) | Fills them: 4 × 50 × $85 = **$17,000 a year** ceiling. Recovering leads is worth close to full value until the gaps are gone. |
| Full book, no waitlist | Insurance against a bad month; modest value. |
| Full book, growing waitlist | Pricing power. A 10% increase on $127,500 is at most **$12,750 a year**, if nobody leaves or the waitlist refills every gap. Losing about 9% of visits with no refill cancels it. Also the option to replace the lowest-value regulars. |
| Adding a second van, a bather or a second groomer | Full value; new capacity needs about 180 more regular dogs, which is about 327 first-time clients if 55% stay. Every lead counts. |

## Sensitivity: lost first grooms per year at baseline

Formula: new-lead calls per week × 80% missed × 85% no voicemail × 75% never return × 50% would have booked × 50 weeks = calls × 12.75.

| New-lead calls per week | Lost first grooms a year | First-visit revenue ($85) | Year-one revenue ($366, first visit included) |
|---|---|---|---|
| 2 | 25.5 | $2,168 | $9,333 |
| 5 | 63.75 | $5,419 | $23,333 |
| 10 | 127.5 | $10,838 | $46,665 |

Change one assumption at a time to see what matters:

- If 50% of non-voicemail callers return on their own instead of 25%, the 5-call loss falls from 64 to 42.5 a year (5 × 0.8 × 0.85 × 0.5 × 0.5 × 50).
- If the booking rate once reached is 35% instead of 50%, it falls to 44.6.
- If you are hands-busy 65% of the time instead of 80% (fewer, longer gaps), it falls to 51.8.

## Break-even for each tool

How many extra kept first grooms a month a tool must produce to pay for itself.

| Tool | Monthly cost | Break-even on first-visit revenue ($85) | Break-even on year-one revenue ($366) |
|---|---|---|---|
| Business line with voicemail and auto-text | $20 | 0.24 | 0.05 |
| AI receptionist, entry plan | $49 | 0.58 | 0.13 |
| AI receptionist, mid plan | $149 | 1.75 | 0.41 |
| Live answering, 100 minutes ([Ruby](https://www.ruby.com/plans-and-pricing/)) | $405 | 4.76 | 1.11 |
| Remote assistant, 12 hours a week ([rate and source](hiring-first-help.md)) | $1,266 | 14.9 | 3.5 |

These compare cost with revenue. Direct costs of a groom (about 20% for a solo owner) push each break-even up by a quarter.

A solo groomer with 5 new-lead calls a week has, at most, about 5.3 lost first grooms a month to recover (63.75 ÷ 12). A live answering service would need to recover nearly all of them to pay back on first visits; an entry AI plan needs to recover about one in nine.

## The cost of answering mid-groom instead

Some groomers solve the problem by picking up with a dog on the table. Price that honestly:

- 8 calls a day at 3 minutes each is 24 minutes of interrupted grooming, plus the time to settle the dog again. Call it 35 minutes a day (unsourced estimate): roughly half a groom, or about $40 a day and $10,000 a year in capacity at $85 per 75-minute groom.
- One fall from a table or one cut from divided attention can mean a vet bill, a refund, a lost client and a review. No reliable figure exists for the frequency; the size of the downside is the point.

Batching the same calls into 65 minutes of blocks ([daily-routine.md](daily-routine.md)) costs similar time, without the interruptions or the risk.

## Do your own count (four weeks)

1. Each evening, write down calls from numbers not in your contacts: answered, voicemail left, no voicemail.
2. Mark which ones you ever spoke or texted with, and which booked.
3. After four weeks: never-reached new callers ÷ 4 = your weekly figure. Multiply by your own book-and-show rate and by $366 (or your own client value).
4. Compare with your open slots per week. The smaller of the two is what the problem is costing you now.

## How a groomer makes money with this

- Do Level 1 whatever your numbers, for about $15–$35 a month. With open slots it is worth about 17 extra first grooms a year ($1,400 in first visits, $6,200 in year-one revenue, before about 20% direct costs); with a full book it mainly builds the waitlist.
- Buy an AI receptionist only if your count shows 3 or more never-reached new callers a week and you have slots to put them in, and start on the cheapest plan. Set it up with the [safety and recording rules](tools.md) first.
- If your book is full, stop measuring lost leads in grooms and start measuring them as waitlist length; when new clients have waited more than three weeks for two months running, not counting the holiday and spring rushes, raise prices, with 30 to 60 days' notice to regulars.
- Never solve this by answering with a dog on the table; the capacity cost alone is around $10,000 a year.
- Re-run the count after any change (a new Google listing, an ad, a van wrap). New-lead call volume is the input that moves every figure on this page.
