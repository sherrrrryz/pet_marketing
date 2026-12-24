---
title: Your First Small Paid Social Test
domain: marketing
type: paid-social
angle: first-small-test
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [playbook.md, budget-and-testing.md, lead-forms-vs-booking.md, metrics.md, revenue-impact.md, ../customer-lifetime-value-unit-economics/standard-assumptions.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../experimentation-testing/small-sample-testing.md, ../experimentation-testing/test-log-template.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Your First Small Paid Social Test

A first test answers one question: **can cold Facebook and Instagram ads bring you new clients at a cost you can afford?** For a salon, risk no more than $450 over 30 days. Decide the stop rule before you start.

This page sets the budget, dates and decision. Build steps are in [playbook.md](playbook.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Set your cap

**Cap = 5 × your allowable cost per new client.** If ads work exactly at your limit, that buys about five clients, the smallest count worth judging.

| | Allowable cost per kept client | Test cap | Schedule | About per day | Most you can pay per lead if 25% become kept visits |
|---|---|---|---|---|---|
| Salon | $90 | **$450** | 30 days | $15 | $22.50 |
| Mobile, target zone, after owner's wage | $146 | **$730** | 30 days | $24 | $36.50 |
| Home-based, after owner's wage | $59 | **$295** | 21 days | $14 | $14.75 |
| Chain location | $86 | **$430** | 30 days | $14 | $21.50 |

The first column comes from the [allowable cost models](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md). These are assumptions; use your own if you have them. The 25% is also an assumption.

**Expect it to be tight.** No Facebook cost per lead has been published for pet businesses. The closest category, Personal Services, averages $38.09, and all industries $27.39 ([LocaliQ, September 2026](https://localiq.com/blog/facebook-advertising-benchmarks/)). Both are above the salon's $22.50. To pass at $38.09, a salon must turn 42% of leads into kept visits.

## Before you spend

Do not start until every line is a yes.

- [ ] At least 10 open slots in the next two weeks. A full shop cannot learn anything from this test.
- [ ] Your lapsed clients have already had a win-back message. It is cheaper ([win-back sequences](../lapsed-customer-reactivation/win-back-sequences.md)).
- [ ] One named person can answer a lead within five minutes in open hours.
- [ ] The form has the [two consent boxes](lead-forms-vs-booking.md#consent-for-follow-up-texts).
- [ ] You have a sheet with: lead date, reply time, booked, kept, ticket, rebooked.
- [ ] You can afford to lose the whole cap.

## The setup

| Setting | Choice | Why |
|---|---|---|
| Platform | Meta only | Its minimum is about [$1 to $5 a day](budget-and-testing.md#platform-minimums). TikTok needs at least $600 for 30 days, above a salon's whole cap |
| Campaign | One, objective Leads, instant form | You can count it without a website pixel |
| Budget | **Lifetime budget** set to your cap, with an end date | Meta says it will not charge more than the lifetime amount ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md)). A daily budget can run 25% over on a given day |
| Audience | One ad set, your best ZIPs or radius, current clients excluded | |
| Ads | Four different ideas | The test judges the channel, not one picture |
| Offer | None, or a free add-on | A $15 discount uses a sixth of a salon's $90 |

Write the cap, dates and rules below in your [test log](../experimentation-testing/test-log-template.md) before launch.

## Stop early if

The rule of three: once you have spent three times what a result should cost and have none, stop. If the campaign were truly on target, that would happen only about 5% of the time (simple probability, assuming results arrive independently).

| Check | Salon | Mobile | Home-based | Chain location |
|---|---|---|---|---|
| Spent this much with **no leads** | $68 | $110 | $44 | $65 |
| Spent this much with **no bookings** | $238 | $385 | $156 | $227 |

The first row is 3 × maximum cost per lead. The second is 3 × allowable cost × 88%, because some bookings do not show up (88% is an assumption). Allow two or three days for recent leads to answer before using the second row.

Also stop at once if:

- the book fills;
- nobody can answer leads for more than a day. Pause, fix it, then resume;
- leads come from outside your area after you have checked the location setting.

Otherwise leave the ads alone. Do not stop on day 4 because of one bad lead, or raise the budget on day 6 because of two good ones.

## Read the result

Wait two weeks after the last ad so booked clients can come in. Then count **kept first visits**, not leads.

```
Cost per kept client = (ad spend + offers given) ÷ new clients who came in and paid
```

| Kept clients from the full cap | Salon cost each, no offer | Decision |
|---|---|---|
| 0 or 1 | $450 or more | **Stop cold ads.** Put the money into search, referrals or win-back |
| 2 to 4 | $113 to $225 | **Not proven.** Find the weakest step, fix one thing, and run one more capped test. If the second also misses, stop |
| 5 or more | $90 or less | **Continue** at the same budget while slots are open. Raise it by about 20% at a time |

### How sure can you be?

Not very. Five is a small number. This is how often each result would appear for a salon, by the true cost of a client (Poisson calculation):

| True cost per kept client | 0 or 1 kept | 2 to 4 kept | 5 or more kept |
|---|---|---|---|
| $45 (excellent) | under 1% | 3% | 97% |
| $90 (at the limit) | 4% | 40% | 56% |
| $180 (twice the limit) | 29% | 60% | 11% |

So the test reliably spots a great campaign and rarely throws one away. It can pass a poor one about one time in nine. Keep counting after a pass, and judge again at 10 kept clients.

## If it lands in the middle

| What you see | Fix before the second test |
|---|---|
| Few leads, each too expensive | New ad ideas or a clearer offer ([creative.md](creative.md)) |
| Plenty of leads, few answer | Reply time, then the first text ([scripts](scripts-and-templates.md)) |
| Leads answer but do not book | Price or open times. Quote a range, ask about bites, health, age and vaccines, then offer two slots |
| Bookings do not show up | Reminders, or a [card on file](../booking-funnel/deposits-and-card-on-file.md) |

## What the money looks like (hypothetical salon)

All figures use the [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md). "Contribution" is after groomer pay, supplies and card fees, but before rent.

| | Stopped early | Unclear | Pass |
|---|---|---|---|
| Ad spend | $238 | $450 | $450 |
| Kept clients | 0 | 3 | 5 |
| First-year revenue at $365.50 | $0 | $1,097 | $1,828 |
| First-year contribution at $146 | $0 | $438 | $730 |
| **After ad spend** | **−$238** | **−$12** | **+$280** |

A pass earns little by itself. Its value is knowing you can fill an empty column later. The first-year figure also takes 12 months to arrive, and assumes 55% of new clients become regulars.

## Nextdoor instead?

A mobile or home-based groomer with a busy local Nextdoor may start there. Buy one billing period at $5 a day, about $150 charged up front, and set a reminder to cancel before it renews ([billing detail](nextdoor-and-tiktok-ads.md#billing-detail-to-know-before-clicking)). You may not get that money back by stopping early, so the only stop rule is not to renew. At $59 a client, a home-based groomer needs three kept clients from $150.

## How a groomer makes money with this

- Multiply your allowable cost per client by five. That is the most you will risk.
- Set it as a lifetime budget with an end date, so a forgotten campaign cannot keep spending.
- Put the two stop-early amounts on a note by the screen and check them twice a week.
- Count kept clients two weeks after the ads end. Follow the table even if the likes looked good.
- Rebook every new client at checkout. At $90 to win a client and $33.89 kept per visit, a regular pays you back on the third visit.
