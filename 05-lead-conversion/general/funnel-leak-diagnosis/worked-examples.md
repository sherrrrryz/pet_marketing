---
title: Leak diagnosis — three worked examples with dollar math
domain: lead-conversion
layer: general
type: funnel-leak-diagnosis
angle: worked-examples
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [diagnostic-framework.md, prioritizing-fixes.md, leak-symptoms-and-fixes.md, ../missed-calls-and-after-hours/missed-call-text-back.md, ../waitlists-and-full-book/capacity-signals-to-raise-price.md, ../../pet-industry-specifics/groomer-dollar-math/_overview.md, ../../pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md, ../../pet-industry-specifics/lead-times-and-next-opening-problem/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Leak diagnosis — three worked examples with dollar math

All three businesses are invented to show the arithmetic of [diagnostic-framework.md](diagnostic-framework.md). Tickets and visits per year are the domain's [standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md) (unsourced estimates); rebook rates are each example's own count. Replace them with yours. Targets are the starting targets from the framework file.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Example 1 — staffed salon, 80 leads a month

Two groomers, one bather who also answers the phone. Ticket $85. A regular comes 7 times in the first year, so 6 more visits, or $510, after the first.

**Step 1–3: the count** (bad fits and existing clients already removed)

| Stage | Calls | Text / DM / form | Total | Rate | Target | Gap in people |
|---|---|---|---|---|---|---|
| Leads | 50 | 30 | 80 | — | — | — |
| Reached | 35 (31 live + 4 callbacks) | 18 | 53 | 66% | 85% | 15 |
| Offered a slot | | | 38 | 72% | 90% | 9.7 |
| Booked | | | 27 | 71% | 80% | 3.4 |
| Showed | | | 23 | 85% | 92% | 1.8 |
| Rebooked | | | 12 | 52% | 70% | 4.1 |

Lead to kept appointment: 23 ÷ 80 = 29%.

**Step 4: dollars**

Value per shown new client = $85 + 52% × $510 = $85 + $265 = **$350**.

| Stage fixed alone | Extra shows a month | Arithmetic | Worth per month |
|---|---|---|---|
| Reach 66% → 85% | 6.5 | 15 × 0.72 × 0.71 × 0.85 | 6.5 × $350 = **$2,280** |
| Offer 72% → 90% | 5.9 | 9.7 × 0.71 × 0.85 | 5.9 × $350 = **$2,060** |
| Close 71% → 80% | 2.9 | 3.4 × 0.85 | 2.9 × $350 = **$1,010** |
| Show 85% → 92% | 1.8 | 1.8 | 1.8 × $350 = **$630** |
| Rebook 52% → 70% | (4.1 more retained clients) | 4.1 × $510 | **$2,090** |

"Worth" is first-year client value created by one month's leads, not cash that month.

**Step 5: checks.** Reached and offered denominators are 80 and 53, fine. Re-reading ten rows showed three leads marked "offered" where staff had only said "we have openings next week"; corrected count used above. No unusual lead source.

**Step 6: cause.**

- Reach: 19 of 50 calls were missed. 13 of the 19 fell between 8 and 10 a.m., when all three staff are checking dogs in. Only 6 missed callers were called back, at a median of 5 hours later, and 4 were reached. Of 30 messages and forms, 9 got a reply within an hour; 6 got none.
- Offer: of 15 reached-but-not-offered leads, 11 were price questions answered with a number and "let us know".
- Rebook: staff asked for the next appointment at pickup for 9 of 23 first-timers (owner stood at checkout two days and counted).

**Step 7: decision.** Three gaps are each worth about $2,000 to $2,300. [prioritizing-fixes.md](prioritizing-fixes.md) ranks them using this example; the order chosen is the offer sentence first, the pickup rebook ask second, missed-call text-back plus a named phone owner from 8 to 10 a.m. third.

**What the first two fixes plausibly produce.** If the offer rate reaches 85% and rebook reaches 65% (partial success on both): offered = 53 × 0.85 = 45; booked = 45 × 0.71 = 32; showed = 32 × 0.85 = 27; rebooked = 27 × 0.65 = 17.6. That is 4 more kept first appointments (4 × $85 = $340 in first visits) and 5.6 more retained clients a month (5.6 × $510 = $2,860 over the rest of their first year) from the same 80 leads, for the cost of two sentences and a weekly check. These are sales, before groomer pay.

## Example 2 — mobile groomer, 45 leads a month, book nearly full

Solo, one van, ticket $125; a regular comes 8 times in the first year, so 7 more visits, or $875, after the first. She answers texts between stops and has room for about three new recurring clients a month.

| Stage | Count | Rate | Target | Gap in people |
|---|---|---|---|---|
| Leads | 45 | — | — | — |
| Reached | 40 | 89% | 85% | none |
| Offered a slot | 22 | 55% | 85% | 12 |
| Booked | 17 | 77% | 80% | 0.6 |
| Showed | 16 | 94% | 92% | none |
| Rebooked | 13 | 81% | 70% | none |

Value per shown new client = $125 + 81% × $875 = **$834**.

Offer gap alone: 12 × 0.77 × 0.94 = 8.7 extra shows × $834 = **$7,250 a month** on paper.

**The check that changes the answer.** Reason codes for the 18 reached-but-not-offered leads: 11 L4, no suitable time ("I'm booked about four weeks out"), 4 wrong route day, 3 L9, unknown. She cannot serve 8.7 more new clients a month; she has room for three. So the diagnosis splits in two:

1. **A real leak worth 3 × $834 = $2,500 a month.** She is losing the three she could take because "I'm booked four weeks out" is said as a refusal. Better: ask about bites, health, age and vaccines, then say "My next opening in your area is Tuesday the 14th at 10; want me to hold it?" plus an offer of the cancellation list. Method in [waitlists-and-full-book](../waitlists-and-full-book/waitlist-playbook.md) and the Layer 2 [lead-times-and-next-opening-problem](../../pet-industry-specifics/lead-times-and-next-opening-problem/_overview.md).
2. **A pricing signal, not a leak.** The other five or six lost leads a month are demand she cannot serve at the current price. Forty-five leads for three openings is the pattern described in [capacity-signals-to-raise-price.md](../waitlists-and-full-book/capacity-signals-to-raise-price.md). A $10 increase across roughly 110 grooms a month (unsourced estimate of her volume) is $1,100 a month with no extra work, if no clients leave.

Lesson: always compare the gap in people with the capacity to serve them before sizing it in dollars.

## Example 3 — home-based solo groomer, 28 leads a month

Works alone, hands in the tub most of the day. Ticket $70; a regular comes 7 times in the first year, so 6 more visits, or $420, after the first. Twenty-eight leads is too few for one month, so two months are pooled.

| Stage (two months) | Calls | Text / DM | Total | Rate | Target | Gap in people |
|---|---|---|---|---|---|---|
| Leads | 30 | 26 | 56 | — | — | — |
| Reached | 14 (9 live + 5 callbacks) | 17 | 31 | 55% | 80% | 13.8 |
| Offered a slot | | | 27 | 87% | 90% | 0.9 |
| Booked | | | 22 | 81% | 80% | none |
| Showed | | | 20 | 91% | 92% | 0.2 |
| Rebooked | | | 15 | 75% | 70% | none |

The reach target is set at 80%, not 85%, because nobody else can pick up.

Value per shown new client = $70 + 75% × $420 = **$385**.

Reach gap: 13.8 × 0.87 × 0.81 × 0.91 = 8.9 extra shows over two months = 4.4 a month × $385 = **$1,690 a month**. Every other gap is under $150.

**Cause.** 21 of 30 calls went to a full or generic voicemail. Eight were returned the same day, usually after 6 p.m., and five connected. Texts and DMs were answered at a median of 3 hours 10 minutes; nine never became a conversation.

**Fix.** Automatic text on every missed call, a voicemail greeting that promises specific callback times (both also say "If your pet is hurt or unwell, call your vet or [emergency clinic] now"), and three ten-minute callback blocks (between dogs at about 10:30, 1:00 and 3:30). Methods in [missed-call-text-back.md](../missed-calls-and-after-hours/missed-call-text-back.md) and the Layer 2 [solo-groomer-hands-busy-problem](../../pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md). A text-back tool typically costs a few tens of dollars a month (unsourced estimate; check current vendor pricing in [tools-and-vendors.md](../text-and-sms-conversion/tools-and-vendors.md)).

**Payback.** If the fix closes half the gap, that is 2.2 more kept first appointments a month: $154 in first visits in month one and about $850 in first-year value per month of leads (2.2 × $385), against roughly $30–$50 of software.

## What the three have in common

- The biggest gap was found by counting, and was not what the owner guessed (the salon owner thought the problem was price; the mobile groomer thought she had no problem; the solo groomer blamed lead quality).
- The cause took under an hour of listening, reading or standing at the counter to find.
- The first fix was a sentence or a cheap automation, not more advertising.

## How a groomer makes money with this

- Copy the table that matches your business type, put your counts in, and redo the arithmetic. Twenty minutes.
- If your largest gap is larger than your open capacity, treat the excess as a reason to hold new-client slots, not as lost revenue. Raise prices when new clients have waited more than three weeks for two months running, not counting the holiday and spring rushes.
- If you have fewer than 40 leads a month, pool two or three months before believing any rate.
