---
title: Small-Sample Testing — Why A/B Tests Fail at One Shop and What to Do Instead
domain: marketing
type: experimentation-testing
angle: small-sample-testing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [fundamentals.md, benchmarks.md, playbook.md, offer-testing.md, test-log-template.md, mistakes.md, ../website-conversion-optimization/fundamentals.md, ../paid-search/landing-pages.md, ../paid-social/budget-and-testing.md, ../email-sms-marketing/metrics.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../seasonal-promotional-calendar/demand-seasonality.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Small-Sample Testing

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The sample-size problem, with the math

For a yes/no outcome (booked or not, rebooked or not), the approximate number of observations needed **in each group** is:

**n = 16 x p x (1 - p) / δ²**

where p is the baseline rate and δ is the lift you want to detect, in points, using a rule of thumb from [Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html). It matches 95% confidence, two-sided, and 80% power.

In plain words: if the change does nothing, you will be fooled about 1 time in 20. If it truly works as hoped, you will spot it 4 times in 5. All volumes in the examples below are hypothetical.

**Worked example 1: website booking rate.** Baseline 5% of visitors book. You hope a new headline lifts it to 6%.

- n = 16 x 0.05 x 0.95 / 0.01² = 0.76 / 0.0001 = **7,600 visitors per version**, 15,200 in total.
- A single-location site with 600 visitors a month (unsourced estimate) needs **25 months**.
- Even a doubling to 10% needs 304 per version by this shortcut. The shortcut runs low for large jumps from a small base; the full formula says **435 per version, about 6 weeks**. Headlines do not double booking rates.

**Worked example 2: rebooking at checkout.** Baseline 60% leave with a next appointment. New script targets 70%.

- n = 16 x 0.6 x 0.4 / 0.1² = 3.84 / 0.01 = **384 checkouts per script**.
- A two-groomer salon with 320 checkouts a month (unsourced estimate) finishes in about **10 weeks**. A target of 75% needs 171 per script, about **5 weeks**.

**Worked example 3: second-visit rate of new clients.** Baseline 50%, target 60%, 25 new clients a month.

- n = 16 x 0.5 x 0.5 / 0.1² = 400 per group, 800 in total: **32 months** of new clients, plus the 8-week wait to see who returns.

The pattern: the test is feasible only when the touchpoint is busy and the expected effect is large. Vendors' own guidance points the same way. Mailchimp recommends at least 5,000 subscribers per variation for an email A/B test ([Mailchimp](https://mailchimp.com/solutions/email-marketing-platform/email-ab-testing/)); a grooming list of 900 is nowhere near it. Exact figures for more baselines are in [benchmarks.md](benchmarks.md).

### What this rules out

| Not testable at one shop | Why |
|---|---|
| Website headline, button text, photo swaps | 5% baseline, small effects, low traffic |
| Email subject lines on a list under about 5,000 | Small effects; opens are inflated by Apple Mail Privacy Protection, so Mailchimp advises using clicks instead ([Mailchimp's Apple privacy FAQ](https://mailchimp.com/en-gb/help/apple-privacy-faq/)), and clicks are rarer still |
| Two similar ads at $10 a day | A handful of leads a week ([paid-social testing](../paid-social/budget-and-testing.md)) |
| Anything judged on new-client retention with fewer than about 100 new clients per arm | Low volume, slow outcome |

### What stays testable

Anything that happens at **every visit** (checkout ask, add-on offer, reminder wording, review request) and any change **big enough to move a rate by a quarter or more** (a different offer, a deposit rule, adding prices to the site, answering missed calls by text).

## Five designs that work with small numbers

Every shop number in this section is hypothetical.

### 1. Before/after with controls

Change the thing, then compare a like period after with a like period before. On its own this is the weakest design, because the season changed too. Make it credible with three controls:

- **Same weeks last year.** If new clients rose 30% versus the prior 8 weeks but also rose 25% in the same 8 weeks last year, the change did little.
- **An untouched series.** If only the booking page changed, phone bookings are the control. If only new clients got the offer, existing-client volume is the control. Lift = change in the treated series minus change in the untouched one.
- **A long enough window.** At least 4 weeks each side, 8 for anything tied to the grooming cycle; exclude the two weeks before major holidays ([demand seasonality](../seasonal-promotional-calendar/demand-seasonality.md)).

Use for one-way changes you cannot alternate: a new website, a price list, a new sign.

### 2. Alternating weeks (ABAB)

Run A one week, B the next, and repeat for at least four pairs (8 weeks). Compare within each pair, so a busy fortnight does not favor one side.

Reading it: count the pairs B won. If B did nothing, winning every pair is a coin-flip streak: 4 of 4 happens 6% of the time by luck, 5 of 5 about 3%, 6 of 6 under 2% (simple probability). Those are one-sided: they ask only whether B is better. Double them if you would act on a sweep by either script. Also pool the totals and apply the two-counts check from [fundamentals.md](fundamentals.md).

Use for anything staff say or hand out: checkout scripts, add-on prompts, the phone quote wording, a counter display. Alternate by day instead of week only if every weekday gets both versions equally (Saturdays differ from Tuesdays). Do not alternate things clients will compare notes on, such as prices.

### 3. Holdout groups

Send the message to most clients and withhold it from a random slice; compare outcomes for everyone in each group, whether or not they opened or clicked.

- Use for optional marketing messages: rebook prompts, win-back sequences, review requests, birthday offers.
- A holdout measures the **incremental** effect, which is the number a platform's "attributed revenue" overstates ([email and SMS metrics](../email-sms-marketing/metrics.md)).
- Cost: the holdout misses a message that might work. At 20% for 8 to 12 weeks this is small, and it is the price of knowing.

**Never hold these back.** A holdout may only withhold something optional. Everyone gets:

- appointment confirmations and reminders, pickup-ready texts, and closure or schedule-change notices
- health and safety messages, such as a skin problem found during the groom or a vaccine record about to lapse
- notice of a price, policy or membership change, and any renewal notice
- rewards, credits, refunds or gift cards already earned or paid for
- a reply to any question, and any offer a client asks about

To learn about reminders, test two wordings or two send times. Both groups still get a reminder.

**How to split fairly.**

1. Remove anyone who has opted out or never gave consent. They are in neither group.
2. Make one row per household. Merge people who share an address, a pet or a phone. Two pets and two parents are still one row.
3. Add a column with `=RAND()`, copy it, and paste as values so it stops changing. Sort by it. The first 20% are the holdout.
4. Tag them with the test name and an end date, such as `HOLD-WINBACK-MAR`.
5. Compare the groups before you send: average visits in the last 6 months, and share overdue. If they look clearly different, draw again. Do this before the test, never after.
6. When the test ends, remove the tag and send the message to the holdout too if it worked.

**Is the last digit of a phone number good enough?** Usually close. Last digits are spread fairly evenly and have no obvious link to grooming habits (author's reasoning; no study was found that confirms it). It has four weaknesses:

| Weakness | Fix |
|---|---|
| Two parents with different numbers can land in different groups. One gets the text and tells the other, which blurs the result | Use one primary number per household, and give the whole household its group |
| Numbers bought together on a family plan can run in sequence, and business lines often end in 0 | Merge households first; leave out business accounts such as rescues |
| Reusing the same digits holds back the same families every time | Pick two new digits for each test, and stop after 12 weeks |
| Two tests that share a digit overlap | Write the digits in the [test log](test-log-template.md) |

Choose the digits before looking at results. The share will not be exactly 20%: on 400 households, expect 16% to 24%.

**How many clients you need.** An 80/20 split is gentler on sales but needs about 56% more clients in total than a 50/50 split. With 400 lapsed clients (320 versus 80), a jump from 5% to 15% would be caught about 7 times in 10. For the usual 8 in 10, you need about 475 clients. To catch 5% to 10%, you need about 1,450 (author's calculation, two-sided, 95% confidence). Smaller files should pool several sends, or use the look-back method in [win-back metrics](../lapsed-customer-reactivation/metrics.md).

### 4. Sequential offers (A, then B, then A again)

Run offer A for 4 weeks, B for 4 weeks, then return to A. The return leg is what separates this from a plain before/after: if results rise under B and fall back under A, the season is an unlikely explanation.

Use for public offers that cannot be split by person: the first-visit offer on your Google Business Profile, a postcard, a window sign. Details in [offer-testing.md](offer-testing.md).

### 5. Big-swing tests

When volume is tiny, make the difference huge. Test "no offer" against "free add-on," a 3-field booking form against a 12-field one, a text-back within 5 minutes against a callback tomorrow. Bundle several improvements into one variant if needed; you lose the ability to say which part worked, and gain the ability to detect anything at all. Once a bundle wins, strip parts out one at a time only if one of them is costly.

## Choosing a design

| Situation | Design |
|---|---|
| Staff behavior at every visit | Alternating weeks |
| Automated message to a list | Holdout |
| Public offer or ad everyone sees | Sequential A-B-A |
| One-way change (site rebuild, signage, price list) | Before/after with controls |
| Under about 20 outcomes a month | Big swing, or do not test: adopt best practice and move on |
| Several locations or routes | Treat one location or route, keep a similar one as control, then swap |

## Reading a small test honestly

- Decide the end date and decision rule before starting, and do not stop early because B is ahead. Checking repeatedly and stopping at the first "significant" reading produced a false-positive rate of 26.1% instead of 5% in Evan Miller's worked example ([Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)).
- Report the range, not only the point. "70% versus 60% on 150 checkouts each" has a margin of roughly ±8 points on each figure.
- If the result is unclear, choose the cheaper or simpler arm ([frameworks.md](frameworks.md)).
- Re-test surprising wins once before building a plan on them.

## How a groomer makes money with this

- Take the three busiest touchpoints (checkout, reminder text, inquiry call) and put every testing hour there. Skip website split tests entirely until traffic passes roughly 10,000 visits a month ([website CRO metrics](../website-conversion-optimization/metrics.md)).
- Start an alternating-weeks test of the rebooking ask on Monday: 8 weeks, tally on paper, decision rule "adopt if B wins 4 of 4 pairs or beats A by 8+ points pooled." At 80 checkouts a week, that rule adopts a useless script about 1 time in 20. It catches a true 8-point gain about 6 times in 10, and a 10-point gain about 8 in 10 (author's simulation). So "no winner" does not prove the script failed. A real 8-point gain on 320 monthly checkouts is about 26 more pre-booked visits (hypothetical). Many would have come anyway, so track kept appointments for two cycles.
- Add a 20% household holdout to the next optional marketing message you switch on, and read it after 12 weeks. Reminders go to everyone.
- For the website and ads, use big swings and before/after with last year's weeks as the control, one change per month.
