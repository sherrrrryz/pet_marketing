---
title: Designing memberships and packages with AI
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: membership-and-package-design
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, recommendation-rules-by-breed-and-coat.md, scripts.md, metrics-and-revenue-impact.md, mistakes-and-failure-modes.md, ../ai-loyalty-referral-and-community/_overview.md, ../ai-rebooking-and-winback/_overview.md, ../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/_overview.md, ../../../02-pet-grooming/recurring-revenue-programs/membership-models.md, ../../../02-pet-grooming/recurring-revenue-programs/pricing-the-frequency-discount.md, ../../../02-pet-grooming/add-ons-upsells/package-and-tier-design.md, ../../../01-marketing/retention-loyalty-memberships/membership-design.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Designing memberships and packages with AI

The biggest upsell in grooming is frequency, not a $10 extra. Moving a doodle from every nine weeks to every four or five is worth several hundred dollars a year from one client. Memberships, maintenance plans and prepaid packages are how you sell frequency. AI does three jobs here: finding which clients are candidates, modeling the price so the plan does not lose money, and writing the offer. It does not decide your policy, and it should not be trusted with the arithmetic unless you check it in a spreadsheet.

The program mechanics (model types, billing, breakage) are in [02-pet-grooming/recurring-revenue-programs](../../../02-pet-grooming/recurring-revenue-programs/membership-models.md). This file covers the AI-assisted design work.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What the market looks like

- Scenthound runs entirely on membership: a flat monthly fee for one routine-care visit a month, across 160+ locations ([Scenthound](https://www.scenthound.com/overview)). A sponsored local profile lists tiers at $39, $49 and $65 a month (the top tier with unlimited visits) ([Community Impact, sponsored content](https://communityimpact.com/sponsored/scenthound-provides-affordable-routine-hygiene-and-wellness-care-for-happy-healthy-dogs-in-round-rock/)); prices vary by location and date, so treat them as a reference range. These are basic hygiene visits (bath, ears, nails, teeth), not full haircuts.
- Software support is uneven. Gingr launched memberships that pet parents can buy in its portal and app in 2025 ([Gingr product recap](https://www.gingrapp.com/blog/year-in-review-a-2025-gingr-product-recap-for-pet-care-businesses)). MoeGo's membership feature is documented as Ultimate+ only and in invitation-only beta, with staff (not clients) handling pause and cancel ([MoeGo help center](https://help.moego.pet/en/articles/13526611-membership-overview); confirm current status with the vendor). Pawfinity markets subscription management (vendor claim; unverified).
- Demand is price-sensitive right now. APPA's 2026 dog report says spending on salon and mobile grooming declined in 2025 and 51% of dog owners groom at home ([APPA](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)). A plan framed as "a slightly lower per-visit price, and fewer mats to pay for" fits that mood better than one framed as luxury.

## Step 1: let AI find the candidates

Export 12 to 18 months of appointments (pet, breed, date, service, price). Remove phone numbers, emails and addresses. Prompt:

```
Attached: 18 months of grooming appointments. For each pet calculate: number of visits, average days between visits, average ticket, last visit date, coat group (infer from breed; mark mixes as uncertain).
Then sort pets into these groups and give me counts and a list for each:
A. Curly or drop coats averaging more than 7 weeks between visits (frequency candidates)
B. Any coat already averaging 5 weeks or less (already loyal: offer a fixed slot or priority booking, NO discount)
C. Double coats with 2-4 visits a year clustered in spring and fall (seasonal de-shed package candidates)
D. Pets with 1-2 visits and none in 120 days (not candidates; hand to winback)
Show your calculation for 5 sample pets so I can verify.
```

Verify the five samples against your software. Language models make arithmetic slips on long tables; if the chat tool has a code or data-analysis mode, tell it to use that, and check totals against your own report.

Group A is where the money is. Group B is where the danger is: a membership discount handed to people who already come every four weeks is a pure price cut.

## Step 2: choose the structure

| Structure | Best for | How it sells frequency | Risk |
|---|---|---|---|
| Maintenance plan: alternating full groom and bath-and-tidy on a fixed cycle, billed per visit at a plan price | Group A (doodles, Poodles, Shih Tzus) | Fills the gap between haircuts with a cheaper, faster visit | Low. No stored money, no auto-billing |
| Monthly membership: flat fee auto-billed, one visit included, member price on add-ons | Bath-heavy shops, short coats, self-wash | Client has already paid, so they come | Auto-renewal law applies; failed cards; members who never come and then dispute |
| Prepaid package: pay for 5 baths up front, with a small perk such as a free nail grind | Group C | Cash up front, commits the next visits | Liability on your books: do not spend it before the baths are done; refund rules. "6th bath free" is a 17% discount, too much for a commission salon |
| Seasonal de-shed pass: 2 or 3 de-shed visits in a coat-blow window | Group C | Adds a visit that did not exist | Capacity spike in April and October |
| Add-on club: flat $10-$15 a month for nail grind and teeth brushing at every visit | Any | Raises attach to 100% for members | Small dollars; only worth it if your software automates it |

For most independent groomers the maintenance plan is the right first move: it needs no special software and no auto-billing.

## Step 3: model the price before you announce it

Give the model your numbers and ask for the break-even, then rebuild the math in a spreadsheet.

```
I run a dog grooming salon. Full groom for a standard doodle: $95, 2 hours of groomer time. Bath and tidy: $60, 50 minutes. Groomer commission 50%. Supplies $4 per visit.
I want a maintenance plan: full groom every 8 weeks, bath and tidy at week 4, 5% off both for clients who pre-book the whole cycle.
1. Annual revenue and gross profit per client today at an average 9-week interval.
2. The same under the plan.
3. How many of my 60 candidate clients must join to add $5,000 a year of gross profit.
4. What happens if 10 clients who already come every 4 weeks also claim the discount.
Show every formula.
```

### Worked example (checked by hand)

Assumptions: 3-groomer salon, about $35,000 a month. 60 Group A dogs, full groom $95, current average interval 8 weeks (6.5 visits a year).

| | Today | On the plan |
|---|---|---|
| Full grooms a year | 6.5 x $95 = $617.50 | 6.5 x $95 = $617.50 |
| Bath-and-tidy visits a year | 0 | 6.5 x $60 = $390 |
| Plan discount (5%) | | -$50.40 |
| **Revenue per dog per year** | **$617.50** | **$957** |
| Extra revenue per dog | | **+$339.60** |

If 20 of the 60 join: 20 x $339.60 = **$6,790 a year in sales, about $2,780 kept** after 45% commission with payroll cost, supplies and card fees (about $139 a dog). Capacity needed: 20 x 6.5 = 130 bath-and-tidy visits a year, about 11 a month at 50 minutes each, roughly 9 hours a month. If your groomers are fully booked, a bather does these, or the plan only makes sense after a price increase frees capacity.

The leak to watch: if 10 clients who already come every four weeks at full price ($95 and $60 alternating, $1,007.50 a year) claim the 5%, you give away 10 x $50.40 = $504 a year in sales, about $235 of it yours and the rest your groomers' pay, for no extra visits. So give clients already on schedule a fixed slot or priority booking instead of the discount.

A second, softer benefit that is plausible but that I could not source: dogs on a four-week cycle arrive with fewer mats, so full grooms run closer to the booked time.

## Step 4: let AI write the tiers, then cut them

Ask for three tiers with names, inclusions and prices, then delete one. Two options plus "pay as you go" is enough for a shop with one front desk. A useful check prompt:

```
Here is my draft membership menu. Act as a skeptical pet owner who watches their budget. What is confusing? Which tier would you pick and why? What would make you say no? Then act as my accountant: where could this lose money?
```

Add a plain-language terms block (what is included, billing date, how to pause, how to cancel, what happens to unused visits; anything prepaid must not expire). Have the model draft it, then compare it against your state's rules.

## Legal notes (two lines, then links)

Auto-billed memberships are "negative option" plans. The FTC's click-to-cancel rule was vacated by the Eighth Circuit in July 2025 and the FTC restarted rulemaking in March 2026, but ROSCA and roughly 30 state auto-renewal laws still apply and enforcement is active ([Jones Day](https://www.jonesday.com/en/insights/2026/05/ftc-revives-clicktocancel-rule-new-risks-for-subscription-businesses); [Covington](https://www.cov.com/en/news-and-insights/insights/2026/03/ftc-launches-new-rulemaking-on-the-negative-option-rule)). In practice: clear terms before the card is charged, express consent, an easy cancel path, and, in some states, renewal reminders (California and New York are examples from model knowledge, unverified; check your state). Prepaid packages may fall under state gift-card or unclaimed-property rules. See [risks-and-compliance](../../risks-and-compliance/compliance-checklist.md).

## Step 5: target the offer

Do not announce the plan to the whole list. Offer it:

- at checkout to Group A clients, with the dog's own numbers ("Milo's been coming about every nine weeks and we've had to work through mats the last two visits");
- by email (postal address and unsubscribe link in it; in Canada, consent first), or by text if they opted in to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name and STOP line), to Group A clients not due in the next two weeks;
- never to Group D (send those to [ai-rebooking-and-winback](../ai-rebooking-and-winback/_overview.md)).

Scripts are in [scripts.md](scripts.md).

## Where AI is not worth it

- Under about 150 active clients you can pick the candidates from memory faster than you can clean an export.
- "AI-optimized" membership pricing sold as a feature: I found no grooming product that does this with evidence. A spreadsheet and the prompt above are enough.
- Predicting which individual will churn from a plan: the numbers are too small. Watch failed payments and skipped visits instead.

## How a groomer makes money with this

- Run the candidate prompt on your export tonight and count Group A. Multiply by what you keep per dog, about $140 a year in a commission salon or $290 if you groom yourself and have open slots, and by a realistic join rate (a quarter to a third is a reasonable planning range, unsourced estimate). That is the size of the prize.
- Launch a maintenance plan before a billed membership. Pre-booked cycle, small discount, no stored value.
- Rebuild the model's price math in a spreadsheet before you print anything.
- Keep the discount at 5% or less if you pay commission, or 10% at most if you groom yourself and have empty slots, and only for pre-booking the full cycle. Clients who already come often get a fixed slot or priority, not a discount.
- Review after 90 days: joiners, visits kept, capacity used, and whether full grooms on plan dogs take less time.
