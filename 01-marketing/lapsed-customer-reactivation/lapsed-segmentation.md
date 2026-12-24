---
title: Lapsed Segmentation — Overdue vs At-Risk vs Lost by Expected Rebooking Interval
domain: marketing
type: lapsed-customer-reactivation
angle: lapsed-segmentation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [frameworks.md, win-back-sequences.md, database-reactivation-campaign.md, ../email-sms-marketing/segmentation.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../retention-loyalty-memberships/rebooking-systems.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../../02-pet-grooming/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Lapsed Segmentation

The job: turn "everyone we have not seen in a while" into four lists that each get a different treatment. General list-segmentation mechanics are in [`../email-sms-marketing/segmentation.md`](../email-sms-marketing/segmentation.md); this file is only about the lapse dimension. Why clients drift away, and the terms used here, are in [`fundamentals.md`](fundamentals.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: give every pet an expected interval

In priority order:

1. **Own history (3+ visits):** the median gap between the last 3-5 visits. Use the median, not the mean, so one long holiday gap does not distort it.
2. **Stated plan (1-2 visits):** the interval the groomer recommended at checkout and the client agreed to.
3. **Coat-type default (no information):** use the table below.

| Coat / service pattern | Default interval | Basis |
|---|---|---|
| Curly or wavy, kept long (Poodle, Doodle, Bichon) | 4-6 weeks | Groomer guidance; a franchise blog suggests 3-4 weeks ([Dogtopia](https://www.dogtopia.com/virginia-ashburn-loudoun-station/?p=341)) |
| Silky drop coat (Shih Tzu, Yorkie, Maltese) | 4-8 weeks → use 6 | [Rover](https://www.rover.com/blog/how-often-should-i-groom-my-dog) |
| Wire coat (terriers, Schnauzer) | 6-8 weeks | Dogtopia, as above |
| Double coat, de-shed (Golden, Husky, Aussie) | 8-12 weeks | Unsourced estimate |
| Short / smooth coat, bath and nails | 8-12 weeks | Unsourced estimate; Dogtopia suggests 6-8 |
| Nails-only walk-in | 4-6 weeks, but treat separately | Unsourced estimate |

These are commercial and consumer sources, not a veterinary standard; the AKC declines to give one number ([AKC](https://www.akc.org/expert-advice/grooming/how-to-groom-a-dog/)). Your own client history beats any table.

## Step 2: compute the lateness ratio

`ratio = (today − last completed visit) ÷ expected interval`

Use the **household's most recent visit by any pet** when a family has several dogs, and ignore no-shows and cancelled appointments when finding the last visit.

## Step 3: assign the segment

| Segment | Ratio | 4-week dog | 6-week dog | 8-week dog | 12-week dog |
|---|---|---|---|---|---|
| Active | < 1.0 or future appointment booked | < 4 wk | < 6 wk | < 8 wk | < 12 wk |
| Due | 1.0-1.25 | 4-5 wk | 6-7.5 wk | 8-10 wk | 12-15 wk |
| **Overdue** | 1.25-2.0 | 5-8 wk | 7.5-12 wk | 10-16 wk | 15-24 wk |
| **At-risk** | 2.0-4.0 | 8-16 wk | 12-24 wk | 16-32 wk | 24-48 wk |
| **Lost** | > 4.0, or > 12 months regardless | 16 wk+ | 24 wk+ | 32 wk+ | 48 wk+ |
| Archive | > 24 months | | | | |

These bands are this knowledge base's working convention (unsourced); adjust after you see your own return rates. For triangulation, salon-industry sources use flat thresholds in the same neighborhood for 6-8 week hair services: a soft nudge at day 45-60, an offer from day 61-90, a stronger offer after day 90 and a last attempt or removal after day 180 ([Zenoti](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients)); another vendor treats a salon client as lapsed at 12 weeks ([BookedBy](https://bookedby.com/post/winning-back-lost-clients-tips-for-salon-and-spa-businesses)). MoeGo, a grooming platform, applies the same logic natively: a client who passes their set grooming frequency without booking is placed on a Lapsed Clients list ([MoeGo help](https://wiki.moego.pet/rebook-reminder)).

**No interval data and no time to build it?** Use flat cut-offs as a stopgap: overdue = 8-12 weeks, at-risk = 12-26 weeks, lost = 26+ weeks since last visit. It will mislabel the fast and slow cycles but is better than not starting.

## Step 4: add four overlays

The lapse segment says *how late*. These overlays decide *how much effort* and *what message*.

| Overlay | Values | Why it matters |
|---|---|---|
| **Tenure** | One-and-done (1 visit) / developing (2-4) / established (5+) | One-and-done clients never formed a habit; they need a "second visit" message, not a "we miss you". Established clients deserve a personal contact |
| **Value** | Visits in the 12 months before lapse × average ticket; mark the top 20% | Sets priority order; see [`frameworks.md`](frameworks.md) |
| **Reason (if known)** | Drift, access, price, service, groomer left, life event, unknown | Chooses the message and offer |
| **Contactability** | Mobile + written marketing consent / callable (visit within 12 months) / email only / mail only / none | Chooses the channel |

## Step 5: build the suppression list first

Remove before any send:

- Opted out of texts or emails (must be honored; a STOP to a marketing text also ends win-back calls; see [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md) and [`../legal-compliance/can-spam.md`](../legal-compliance/can-spam.md))
- Pet marked deceased or rehomed (read the notes too; this is the most painful mistake in win-back)
- **Hold for a personal look:** dogs 12 or older at the last visit (10 for giant breeds), illness in the notes, or one pet that stopped while its housemate still comes. The family may have had a loss they have not told you about ([list hygiene](../../05-lead-conversion/pet-industry-specifics/pet-loss-and-sensitive-replies/list-hygiene.md))
- Clients you dismissed (aggression you will not handle, abuse of staff, chronic no-shows) — tag `do-not-rebook`
- Known moved out of area
- Anyone with an open complaint or dispute — route to the owner, not to a campaign
- Anyone with a future appointment under another pet or another phone number

## Do it in a spreadsheet

Step-by-step formulas, including the ones that hold back older dogs and choose a permitted channel, are in [`lapsed-list-spreadsheet-method.md`](lapsed-list-spreadsheet-method.md). An AI assistant can do the same from a raw export ([win-back workflow](../../04-ai/no-code-workflows/winback-lapsed-clients.md)); remove contact details before uploading client records to any outside tool.

## Set your own thresholds

The 1.25, 2.0 and 4.0 lines are our working choices. To check them, list last year's dogs that passed each line and count how many came back unprompted within 30 days:

- **Many return on their own after 1.25?** Start later, at 1.4 or 1.5. You are messaging people who were coming anyway.
- **Almost nobody returns after 1.6?** Move the at-risk line down from 2.0 so that the personal contact starts sooner.
- **Fewer than 100 late cases in your data?** Keep our lines for now.

## What a typical split looks like (hypothetical)

A salon with 800 clients seen in the last 24 months:

| Segment | Clients | Share | Reachable after suppression |
|---|---|---|---|
| Active or due | 500 | 62.5% | — |
| Overdue | 100 | 12.5% | 90 |
| At-risk | 110 | 13.8% | 95 |
| Lost | 90 | 11.3% | 70 |

The split is invented for the example, not a benchmark. It is carried through [`revenue-impact.md`](revenue-impact.md).

## Keeping it current

- **Automated:** if your software supports a per-pet frequency and a lapsed list, set frequencies once and let it flag clients daily.
- **Manual:** re-run the spreadsheet on the first Monday of each month; it takes 15 minutes once the formulas exist.
- **Watch the flow, not just the stock:** how many clients crossed from due into overdue this month? A rising inflow is an early churn alarm — hand it to [`../retention-loyalty-memberships/churn-diagnosis.md`](../retention-loyalty-memberships/churn-diagnosis.md).

## How a groomer makes money with this

- Segmenting by interval finds the money a flat rule hides: the 4-week dogs at week 9 are your highest-frequency clients and they are already a full visit behind. Contact them first.
- Splitting overdue from at-risk from lost lets you send the no-discount reminder to the first group and save offers for the last two, which protects margin on the people most likely to return anyway.
- The suppression pass prevents the two events that turn a win-back into a one-star review: a "we miss Bella!" text to a grieving owner, and a promo to someone who already said stop.
- The one-and-done overlay is its own revenue line: if, say, a third of first-timers do not return (an assumption; check your own bookings), a dedicated second-visit nudge at ratio 1.25 is the cheapest fix available.
