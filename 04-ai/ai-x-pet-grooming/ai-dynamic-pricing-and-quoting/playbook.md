---
title: 30-day playbook — from data export to announced prices and a working quote system
domain: ai
type: ai-dynamic-pricing-and-quoting
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, pricing-analysis-prompts.md, price-increase-modeling.md, instant-quote-tools.md, peak-and-off-peak-pricing.md, by-business-type.md, ../../adoption-roadmap/_overview.md, ../../data-and-integrations/_overview.md, ../../../02-pet-grooming/pricing/price-increase-playbook.md, ../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md, ../../../03-pet-marketing/price-increases-and-communication/objection-scripts.md, ../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-day playbook

A sequence a busy owner can run in about 10 hours spread over a month. It assumes you already have a price list of some kind and a grooming or booking system that can export appointments. Time estimates are mine (unsourced estimates). Each step links to the file with the detail; this page is the order of operations and the decision points.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before day 1: decide whether this is worth doing now

Do it now if two or more are true:

- Your last increase was more than 12 months ago.
- You are booked more than two weeks out.
- Your menu prices by size only, with no coat distinction.
- Different staff quote different prices for the same dog.
- You answer "how much?" messages more than an hour after they arrive.

Skip or postpone if you opened under six months ago and are still filling the book (price is not your constraint; see [../../../01-marketing/offers-pricing-psychology/by-stage.md](../../../01-marketing/offers-pricing-psychology/by-stage.md)), or if you have fewer than about 300 completed appointments to analyse.

## Week 1: get the data and the truth about time

| Day | Task | Time | Output |
|---|---|---|---|
| 1 | Export 12 months of completed appointments and the pet list. Strip names, phones, emails, addresses | 45 min | Clean CSV |
| 1 | Start a two-week timing tally if your software only stores scheduled durations: groomer writes start and finish of hands-on time for every dog | 5 min a day | Real minutes by breed |
| 2 | Run prompts 1-4 in [pricing-analysis-prompts.md](pricing-analysis-prompts.md) | 60-90 min | Revenue per groomer-hour by segment; underpriced-dog list; surcharge leakage; demand by day |
| 3 | Spot-check: recompute three table rows by hand | 15 min | Trust or discard |
| 4-5 | Collect 3-6 competitor price lists; run prompt 6 | 45 min | Comparison table |

**Decision point A.** Look at the spread between your best and worst segment in revenue per groomer-hour.

- Under 15%: your structure is sound. Plan a flat increase and go to week 2.
- 15-40%: targeted increase by segment.
- Over 40%: your menu is missing a dimension (usually coat type). Rebuild the matrix with prompt 7 before modeling.

Stop-gap you can apply on day 3 without any announcement: start charging the surcharges already on your published menu, but tell the client the amount and get a yes by text before the work, never at pickup. Tell staff the by-groomer numbers from prompt 3 and make the matting or extra-time line a required check at checkout.

## Week 2: design prices and model them

| Day | Task | Time | Output |
|---|---|---|---|
| 8 | Set your target revenue per groomer-hour: the method is in [../../../02-pet-grooming/pricing/price-per-hour-method.md](../../../02-pet-grooming/pricing/price-per-hour-method.md) | 30 min | One number |
| 8 | Draft the new matrix (prompt 7), then edit by hand | 45 min | Draft matrix |
| 9 | Run the scenario prompt in [price-increase-modeling.md](price-increase-modeling.md): flat vs targeted vs targeted-with-cap | 45 min | Break-even loss, sensitivity table, per-pet distribution |
| 10 | Review the top-25 largest annual increases by hand; cap or phase the risky ones | 30 min | Exception list |
| 11 | Decide on at most one time-based rate using [peak-and-off-peak-pricing.md](peak-and-off-peak-pricing.md), or decide to skip it this year | 30 min | Yes/no and the rate |
| 12 | If you pay commission, compute what the increase does to each groomer's pay and tell them first | 20 min | Staff on side |

**Decision point B.** Choose the option whose break-even loss you are comfortable with. Rule of thumb (unsourced estimate): if you are booked more than three weeks out, take the larger option; if under one week, take the smaller and fix demand first.

**Decision point C.** Effective date. Pick a date at least 30 days after the announcement and not in the two weeks before a major holiday.

## Week 3: build the quote system and the materials

| Day | Task | Time | Output |
|---|---|---|---|
| 15 | Write the range-quote condition table and the quote message template ([instant-quote-tools.md](instant-quote-tools.md)) | 40 min | One-page quote sheet |
| 15 | Build the internal quote assistant; test on 20 past dogs | 40 min | Consistent quotes |
| 16 | Enter the new matrix into your booking software as future-dated prices or duplicate services to switch on the effective date. Check how your platform handles already-booked appointments | 60-90 min | Software ready |
| 17 | Rewrite the public menu (prompt 8). Every mandatory fee inside the listed price | 30 min | Website copy |
| 18 | Draft the announcement from [../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md](../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md); personal notes for the exception list | 45 min | Email, text, counter sign |
| 19 | Staff briefing: the reasons, the three scripts in [fairness-and-customer-backlash.md](fairness-and-customer-backlash.md), and the rule that nobody discounts at the desk | 30 min | Staff can explain it |
| 19 | Optional: build the calculator form and link it from the site and social bios | 60 min | After-hours quotes |

Staff briefing prompt:

```
Write a one-page briefing for my grooming staff about our price change on
[date]. Include: what changes (paste matrix summary), why (paste my real
reasons), what it does to their pay (paste), the exact words to use for
three client questions (paste scripts), and two rules: quote from the sheet
only, and no discounts without the owner. Plain language, under 350 words.
```

## Week 4: announce, switch, watch

| Day | Task | Time |
|---|---|---|
| 22 | Call or message the exception-list clients personally | 45 min |
| 23 | Send the announcement by email; post the sign; update the website on the effective date, not before, unless your site shows "prices from [date]" | 20 min |
| 23-30 | Answer replies the same day. Use the complaint-reply prompt for drafts, then edit | 10 min a day |
| 30 | Confirm software prices are scheduled; confirm chat and phone agents have the new matrix and date | 20 min |

Texting the announcement is a marketing-adjacent message in some readings; keep it to the price and the date, and send it only to clients who agreed to texts. If it also carries an offer or an invitation to book, it is marketing: written marketing consent, your business name, "Reply STOP to opt out", 10 am to 7 pm Monday to Saturday ([../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

## After day 30

| When | Check | Action if off |
|---|---|---|
| Effective date + 14 days | Complaints per 100 visits; staff discounts given | Re-brief staff; do not roll back |
| + 30 days | Average ticket vs model; quote-to-booking rate | If ticket is below model, prices are not being applied: audit by groomer |
| + 90 days | Run the 90-day prompt in [price-increase-modeling.md](price-increase-modeling.md) | If lapse among the largest-increase clients is no worse than others, plan the second step |
| Quarterly | Prompts 1, 3, 4 | Adjust one cell or one rate at most |
| Month 10 | Start again at week 1 | Annual cycle |

## Total cost and expected return

| Item | Cost |
|---|---|
| Owner time | About 10 hours in the month |
| LLM subscription | About $20 a month (unverified — check vendor site) |
| Form tool | $0-$34 a month (see [instant-quote-tools.md](instant-quote-tools.md)) |

Expected return depends on how out of line your prices are. For the example salon the targeted increase alone is worth about $3,060 a month gross and $1,530 a month to the owner ([price-increase-modeling.md](price-increase-modeling.md)); per-lever estimates for each business type are in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).

## One-page checklist

- [ ] 12-month export, identifying columns removed
- [ ] Two-week real-time tally started
- [ ] Revenue per groomer-hour by segment, spot-checked
- [ ] Surcharge leakage by groomer shared with staff
- [ ] Competitor table from prices I collected
- [ ] Target hourly figure set
- [ ] New matrix drafted and hand-edited
- [ ] Break-even loss known; scenario chosen
- [ ] Top-25 increases reviewed; exceptions capped
- [ ] Groomers told how it affects their pay
- [ ] Quote sheet and message template written
- [ ] Quote assistant tested on 20 past dogs
- [ ] Software prices scheduled; booked appointments handled
- [ ] Public menu rewritten; mandatory fees inside prices
- [ ] Announcement sent 30+ days ahead; exception clients contacted personally
- [ ] Chat and phone agents updated
- [ ] 14, 30 and 90-day checks in the calendar

## How a groomer makes money with this

- Week 1 pays for the whole exercise: charging existing surcharges consistently needs no new prices, only a word to the client and their yes before the work.
- Week 2 is where the main gain is decided. Do not skip the per-pet distribution and the top-25 review.
- Week 3 keeps the gain: a new price that staff cannot explain turns into desk discounts.
- Week 4 is communication. Thirty days' notice and a personal word to your most frequent clients cost nothing.
- Repeat the cycle yearly and the quarterly check in between; the second year takes about half the time.
