---
title: Revenue impact model for reminders, rebook nudges, win-back and broadcasts
domain: pet-marketing
type: reminders-email-sms-winback
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, reminder-sequences.md, rebook-nudge-templates.md, win-back-campaigns.md, newsletter-and-broadcasts.md, benchmarks.md, tools-and-vendors.md, ../rebooking-and-retention/_overview.md, ../marketing-metrics-and-benchmarks/_overview.md, ../marketing-budget-and-channel-mix/_overview.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact model

A worked dollar model for the four money levers in this type. All inputs are stated so you can swap in your own. Business profiles are illustrative assumptions (unsourced estimates) anchored loosely to the example businesses in [MoeGo's 2026 no-show guide](https://www.moego.pet/blog/reduce-no-shows-pet-grooming) (a 3-groomer salon at about 15 appointments a day and a $93 ticket; mobile at about a $159 ticket). Response rates come from the sources in [benchmarks.md](benchmarks.md), most of which are vendor estimates.

## The four levers and their formulas

| Lever | Formula (annual) |
|---|---|
| 1. Fewer no-shows (reminder + confirm sequence) | scheduled appts/month x percentage points of no-show removed x ticket x 12 |
| 2. Rebook nudges (interval protection) | active clients x share leaving unbooked x share who respond x extra visits per responder x ticket |
| 3. Win-back | lapsed list x (return rate - share who would have returned anyway) x visits per returned client in next 12 months x ticket |
| 4. Gap-fill broadcasts | slots filled per month x ticket x 12 |

## Case assumptions (same for every business type)

| Input | Conservative | Base | Strong | Basis |
|---|---|---|---|---|
| Nudge responders (share of unbooked clients who add one visit a year) | 10% | 20% | 35% | Franpos reports 20 to 35% booking within 3 days of a post-visit text ([source](https://franpos.com/pet-grooming-marketing-campaigns)); conservative case halves the low end |
| Extra visits per responder per year | 1 | 1 | 1 | Roughly what moving from an 8-week to a 7-week rhythm yields (52/7 minus 52/8 = 0.9) |
| Win-back return rate | 5% | 10% | 18% | Franpos 5 to 12%; Zenoti case 18% ([source](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients)) |
| Would have returned anyway | 5% | 5% | 5% | Unsourced estimate, close to the 12 in 255 used in the [general win-back model](../../01-marketing/lapsed-customer-reactivation/revenue-impact.md). Replace it with your own past returns |
| Extra return rate used below | 0% | 5% | 13% | Return rate minus the row above |
| Visits per returned client, next 12 months | 1.5 | 2.5 | 4 | Zenoti case: only 31% returned a second time, so the conservative case is low |

No-show improvement and gap-fill counts differ by business and are shown in each table. Healthcare trials support roughly a 25% relative cut in no-shows from reminders alone ([BMJ Open 2016](https://pubmed.ncbi.nlm.nih.gov/27798006/)); vendor claims of getting under 5% assume policies as well ([MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)).

## Business A: independent salon, 3 groomers

Inputs: 320 scheduled appointments a month; $90 average ticket; 10% baseline no-show rate; 500 active clients; 50% leave without a next appointment (250 clients); 300 lapsed clients on file.

Baseline revenue: 320 x 90% shown x $90 = $25,920 a month = **$311,040 a year**.

| Lever | Conservative | Base | Strong |
|---|---|---|---|
| 1. No-shows: 10% to 8% / 6% / 4% | 320 x 2% = 6.4 slots/mo x $90 x 12 = **$6,912** | 320 x 4% = 12.8 x $90 x 12 = **$13,824** | 320 x 6% = 19.2 x $90 x 12 = **$20,736** |
| 2. Nudges: 250 unbooked clients | 250 x 10% = 25 visits x $90 = **$2,250** | 250 x 20% = 50 x $90 = **$4,500** | 250 x 35% = 87.5 x $90 = **$7,875** |
| 3. Win-back: 300 lapsed | 300 x 0% = **$0** | 300 x 5% = 15 extra clients x 2.5 x $90 = **$3,375** | 300 x 13% = 39 x 4 x $90 = **$14,040** |
| 4. Gap-fill: 1 / 2 / 4 slots a month | 12 x $90 = **$1,080** | 24 x $90 = **$2,160** | 48 x $90 = **$4,320** |
| **Total added revenue** | **$10,242** | **$23,859** | **$46,971** |
| As % of baseline | 3.3% | 7.7% | 15.1% |
| Incremental software/text cost ($50 / $100 / $150 a month) | $600 | $1,200 | $1,800 |
| **Net of messaging cost** | **$9,642** | **$22,659** | **$45,171** |

Capacity check: the strong case adds about 522 visits a year (230 recovered no-show slots plus 292 new visits). The recovered slots are already staffed. The other 292 need about 1.2 open appointments per working day. If your book is full, the gain shows up instead as a longer waitlist and room to raise prices (`../price-increases-and-communication/_overview.md`).

Profit view: revenue is not profit. At the shared [45% margin](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md), which assumes 45% commission (see `../../02-pet-grooming/_taxonomy.md` for staffing economics), the base case is $23,859 x 45% ≈ $10,737 contribution, minus $1,200 cost ≈ **$9,500 a year**. At 50% commission the margin is nearer 40% after payroll tax, and the result is about $8,300. Recovered no-show slots are better than that when groomers are hourly or salaried, because the labor was already paid.

## Business B: mobile groomer, one van

Inputs: 6 appointments a day x 21 days = 126 scheduled a month; $150 average ticket; 8% baseline no-show or at-the-door cancel rate; 180 active clients; 40% without a next appointment (72 clients); 100 lapsed clients.

Baseline revenue: 126 x 92% x $150 = $17,388 a month = **$208,656 a year**.

| Lever | Conservative | Base | Strong |
|---|---|---|---|
| 1. No-shows: 8% to 7% / 5% / 3% | 126 x 1% = 1.26/mo x $150 x 12 = **$2,268** | 126 x 3% = 3.78 x $150 x 12 = **$6,804** | 126 x 5% = 6.3 x $150 x 12 = **$11,340** |
| 2. Nudges: 72 unbooked clients | 7.2 visits x $150 = **$1,080** | 14.4 x $150 = **$2,160** | 25.2 x $150 = **$3,780** |
| 3. Win-back: 100 lapsed | **$0** | 5 extra x 2.5 x $150 = **$1,875** | 13 x 4 x $150 = **$7,800** |
| 4. Gap-fill: 0.5 / 1 / 2 slots a month | 6 x $150 = **$900** | 12 x $150 = **$1,800** | 24 x $150 = **$3,600** |
| **Total added revenue** | **$4,248** | **$12,639** | **$26,520** |
| As % of baseline | 2.0% | 6.1% | 12.7% |
| Incremental cost ($0 / $60 / $60 a month; $60 is the gap between MoeGo's $99 and $159 per-van plans, [pricing page](https://www.moego.pet/pricing)) | $0 | $720 | $720 |
| **Net of messaging cost** | **$4,248** | **$11,919** | **$25,800** |

Capacity check: a van at 6 stops a day has only the no-show slots free, about 10 a month. The strong case needs about 15 a month, so it is **capacity-capped at roughly 10 x 12 x $150 = $18,000** unless you add a seventh stop or a day. For a full van the real payoff of messaging is route quality: win-back and nudge texts aimed at specific neighborhoods fill the right stops (`../mobile-route-density-marketing/_overview.md`). An owner-operator keeps most of each added ticket after fuel and supplies.

## Business C: home-based solo groomer (compact)

Inputs: 100 scheduled a month; $75 ticket; 8% no-shows; 140 active clients, 40% unbooked (56); 60 lapsed. Baseline: 100 x 92% x $75 x 12 = **$82,800**.

| Lever | Conservative | Base | Strong |
|---|---|---|---|
| 1. No-shows: 8% to 6% / 4% / 3% | 2 x $75 x 12 = $1,800 | 4 x $75 x 12 = $3,600 | 5 x $75 x 12 = $4,500 |
| 2. Nudges | 5.6 x $75 = $420 | 11.2 x $75 = $840 | 19.6 x $75 = $1,470 |
| 3. Win-back | $0 | 3 extra x 2.5 x $75 = $563 | 7.8 x 4 x $75 = $2,340 |
| 4. Gap-fill 0.5 / 1 / 2 a month | $450 | $900 | $1,800 |
| **Total** | **$2,670** | **$5,903** | **$10,110** |
| As % of baseline | 3.2% | 7.1% | 12.2% |

Software at this size can be $0 to $50 a month ([tools-and-vendors.md](tools-and-vendors.md)), and nearly all added revenue is the owner's income. A solo groomer near capacity should treat the result as the justification for a waitlist and a price increase.

## Multi-location

Apply Business A per location. Two things change the math:

- Central templates and one consent database mean the set-up cost is paid once. Five locations at the base case is 5 x $23,859 = $119,295.
- Variation between locations is the opportunity. If one site runs 5% no-shows and another 11%, moving the worst site to the best site's settings is worth 320 x 6% x $90 x 12 = $20,736 at that site alone. Rank locations monthly on the scorecard in [benchmarks.md](benchmarks.md).

## Sensitivity: what each point is worth

| Change | Salon (A) | Mobile (B) | Home-based (C) |
|---|---|---|---|
| 1 percentage point of no-show removed | $3,456/yr | $2,268/yr | $900/yr |
| 10 more unbooked clients adding one visit a year | $900 | $1,500 | $750 |
| 1 more extra lapsed client recovered for 2.5 visits | $225 | $375 | $188 |
| 1 more gap slot filled per month | $1,080/yr | $1,800/yr | $900/yr |

Break-even: $100 a month of messaging cost takes about 2.5 extra appointments at $90 in a commission salon ($40.50 kept from each), or about 0.8 at $150 for a van owner who keeps 85%.

## What the model leaves out

- **Lifetime value of recovered clients beyond 12 months**, add-ons, retail and referrals from them (upside).
- **Cannibalization in lever 2:** some nudged clients would have booked anyway. The conservative case is the hedge. Lever 3 already takes these clients out, which halves its base case; at the conservative 5% return, win-back adds nothing.
- **Opt-out cost** from over-messaging (downside; see [mistakes.md](mistakes.md)).
- **Deposits and fees**, which do much of the no-show work and belong to `../policies-and-client-communication/_overview.md`.
- **Checkout rebooking**, the larger retention lever, modelled in `../rebooking-and-retention/_overview.md`. Do not add the two models together without removing the overlap in lever 2.

## Build your own in five minutes

1. Scheduled appointments last month: ____  x no-show rate ____% = no-shows ____.
2. Assume you remove a third of them: ____ x ticket $____ x 12 = $____.
3. Active clients with nothing booked: ____ x 20% x ticket = $____.
4. Clients more than 25% past interval: ____ x 5% extra (10% return less 5% who would have anyway) x 2.5 x ticket = $____.
5. Gap slots you could fill per month: ____ x ticket x 12 = $____.
6. Sum, multiply by the share you keep after groomer pay and supplies (about 45% in a commission salon), then subtract 12 x the monthly cost of any plan upgrade.

## How a groomer makes money with this

- Start with lever 1. It is the largest line in the conservative and base cases for every business type, it uses capacity you already pay for, and it is a settings change ([reminder-sequences.md](reminder-sequences.md)).
- Then lever 3 once, as a clean-up of the existing lapsed list, and monthly after that ([win-back-campaigns.md](win-back-campaigns.md)).
- Keep lever 2 running automatically ([rebook-nudge-templates.md](rebook-nudge-templates.md)).
- Expect the base case, roughly 6 to 8% more revenue, to take two grooming cycles (60 to 90 days) to appear, which matches the timing [Franpos](https://franpos.com/pet-grooming-marketing-campaigns) reports.
- If the book is full, bank the result as pricing power rather than volume.
