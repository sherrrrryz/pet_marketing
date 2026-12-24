---
title: Chargeback Defense
domain: marketing
type: payments-checkout-tipping
angle: chargeback-defense
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [checkout-flow-design.md, scripts-and-templates.md, ../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md, ../reviews-reputation/responding-to-negative-reviews.md, ../customer-experience-service-recovery/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Chargeback defense

A chargeback is the client asking their bank to reverse a charge. No-show and cancellation-fee disputes, dispute fees and evidence for them are covered in [chargebacks and legal limits](../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md). This file covers disputes over the service itself and over stored cards.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Common grooming triggers (from trade logic, unsourced)

| Client says | Usually means | Prevention |
|---|---|---|
| "I didn't authorize this" | Unrecognized business name, or a partner paid | Descriptor matches your sign; text receipts |
| "Not what I agreed to" | De-matting or size surcharge, shave-down | Written approval before the work |
| "Poor service or injury" | Unhappy with cut, nick, irritation | Check the dog together at pickup; incident report |
| "Charged twice" | Double tap, deposit not credited | Deposit shows as a line on the invoice |

## What the bank is actually asking

Read the reason on the notice first; it decides what evidence counts. This table uses Visa's own [rulebook, October 2026](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf), section 11. Mastercard's differs in detail and was not read.

| Visa reason | In a grooming shop | Points from the rulebook | What to send |
|---|---|---|---|
| 13.3 Not as described, or poor quality | "Bad haircut," "not what I asked for" | Quality complaints are allowed. For a service already done, the client must first ask **you** for a credit. A price discrepancy alone is not valid under this reason | Agreement, style notes, photos, your offer to fix it, and proof they never contacted you if so |
| 12.5 Incorrect amount | "I was quoted $85, charged $110" | Limited to the difference, not the whole groom | The approval text for the extra $25 and the itemized receipt |
| 12.6 Duplicate, or paid another way | Double tap, deposit not credited, paid cash too | The same sale run twice counts. The "paid another way" version requires trying to resolve it with you first | Two receipts showing two services, or refund at once |
| 10.3 Fraud, card present | "I never went there" | The client denies taking part | Chip or tap record, pickup record |
| 10.4 Fraud, card not present | Stored card or payment link | Photos or emails linking the cardholder to the service can count as compelling evidence | Card-on-file consent, texts from their number, pickup photo |

## Deadlines

- **Client's side:** generally 120 days from processing, or for quality complaints from the date the service was received, with an outer limit of 540 days (Visa rulebook). Keep photos and consent forms at least 18 months.
- **Your side:** the processor's notice sets it. [Square](https://squareup.com/help/us/en/article/7891-your-square-document-request-guide) gives seven days (by search excerpt). Others are often 7 to 21 days; see the comparison in [chargebacks and legal limits](../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md).
- Check the portal weekly and turn on dispute emails to two people. Seven days disappears over one vacation.

## Evidence for a service dispute

1. Signed or clicked [service agreement](../../02-pet-grooming/client-policies-forms/service-agreement-template.md), with [matting and shave-down consent](../../02-pet-grooming/client-policies-forms/matted-pet-release.md).
2. The quote and any approval message, timestamped.
3. Before and after photos.
4. Check-in notes on coat and skin condition.
5. Pickup record: who collected, at what time, any comment made then.
6. Later messages, especially thanks or a rebooking.
7. Your offer to fix it.

A tap or chip payment with the client present is strong evidence against "unauthorized"; keyed and stored-card payments are weaker (model knowledge). Evidence must be readable and clearly tied to the sale. Square does not accept audio or video, so send stills and transcripts.

**File it as you work.** One folder per dispute, named by date and dog, and files numbered in the order above. The reviewer may spend very little time on it (assumption): one page of story, then exhibits.

## Collect it at the time: the 60-second habit

| Moment | Capture | Say or send |
|---|---|---|
| Check-in | Two photos, coat note | "I'm taking a quick before photo and noting the mats here and here. You're happy with a half-inch all over? Please sign here. If we find sores, swelling, a bad smell, maggots or a mat right round a leg, tail, ear or neck, we'll stop and ask you to see your vet first." |
| Mid-groom change (vet first, no clipping, if a mat circles a leg, tail, ear or neck, or there are sores, swelling, a bad smell or maggots) | Text approval | "Coco's legs are matted to the skin. Shaving them short is the kind option; de-matting isn't safe today. It adds $25, total $110. Skin under mats can be sore, and clipping can cause small nicks. Reply YES to go ahead, or NO and we'll stop and call you." |
| Pickup | After photo, name, time | "Have a look at her ears and face. Anything you'd like adjusted while you're here?" |
| Next day | Text | "How's Coco settling in? If she seems sore or unwell, please call your vet today and phone me. If the trim looks off, tell me this week and I'll fix it free." |

The pickup question matters most: a "looks great" noted at 3:40 pm answers most later quality complaints.

## First contact: try to end it before the bank decides

Send this the day the notice arrives, once:

> "Hi [name], we've had a notice from your bank about the $[x] charge on [date] for [dog]'s groom. It may be that our name wasn't clear on the statement: we show as [descriptor]. If [dog] is hurt, sore or unwell, please call your vet first. If something was wrong with the groom, I'd like to hear what happened. Could you call me at [number] by [day]?"

If they say it was a mistake:

> "Thank you. Please ask your bank to withdraw the dispute and send me a copy of their confirmation. I still have to answer by [date], so I'll include your message."

Do not pressure them, mention reviews, or threaten to refuse service. Submit your response on time even if they promise to withdraw.

## Response letter: quality complaint (hypothetical, filled in)

```
Re: Dispute of $110.00, September 14, 2026, reason: not as described

Summary: The cardholder brought her dog Coco for a full groom. She
approved the price and the short leg trim in writing before the work,
collected the dog in person, and raised no concern. She did not ask us
for a credit or a correction before contacting her bank.

Timeline
Sep 14  9:05  Checked in. Matting on all legs noted; photos (Ex. 1, 2)
Sep 14  9:40  Text: short legs, +$25, total $110 (Ex. 3)
Sep 14  9:46  Cardholder replied "Yes that's fine" (Ex. 3)
Sep 14 13:30  Collected by cardholder; paid by tap (Ex. 4, 5)
Sep 15 10:00  Follow-up text offering a free fix; no reply (Ex. 6)

The service matches what was agreed. We ask that the dispute be
decided in our favor.

Exhibits: 1 Before photo  2 Signed agreement with matting consent
3 Text approval  4 After photo  5 Itemized receipt  6 Follow-up text
```

Only state what your records show. If she *did* complain, say so and show what you offered.

## Response letter: "I didn't authorize this" on a stored card

```
Re: Dispute of $85.00, [date], reason: fraud, card not present

The cardholder is a client since [month/year]. She stored this card on
[date] and accepted our card-on-file terms (Ex. 1). The booking was
confirmed from her phone number (Ex. 2). The dog was collected at
[time] by [name] (Ex. 3). Earlier charges to the same card on [dates]
were not disputed (Ex. 4). We ask that the dispute be reversed.
```

## Response letter: wrong amount or charged twice

```
Re: Dispute of $25.00 difference, [date], reason: incorrect amount

The original estimate was $85. During the groom we found matting and
asked approval for $25 more. The cardholder replied YES at [time],
before the work (Ex. 1). The receipt lists both items (Ex. 2).
```

For a true double charge, do not write a letter. Accept the dispute, apologize, and fix the terminal habit that caused it.

## Before it becomes a dispute

- Offer a free touch-up within a stated window (for example 7 days, unsourced) for cut complaints.
- Answer within one business day.
- For health concerns, ask for a vet visit and notify your insurer before discussing payment.
- If a refund is right, issue it on the original card. Do not refund in cash while a dispute is open; you could pay twice.
- Once a dispute is open, answer through the processor. Do not argue by text or in public reviews.

## Should you contest?

Contest when you have consent and photos and the amount justifies 30 minutes. Accept when your record is thin or you were at fault.

**The math on an $85 groom.** Value your half hour at $15 (assumption). Dispute fees are from the comparison linked under Deadlines.

| Processor | Extra cost to contest | You need to win at least |
|---|---|---|
| Square (no dispute fee) | $15 of time | 18% of the time ($15 / $85) |
| Stripe ($15 to contest, returned if you win) | $15 of time + $15 if you lose | 30% of the time |

Stripe's separate $15 fee for receiving a dispute is gone either way. Square's help pages say the original processing fee is not returned if the client wins. With signed consent and photos, contest; with only your word, concede.

**What a lost dispute really costs.** On a $110 groom through Stripe: $110 back to the client, $30 in fees and about $3 of original processing: $143, while the groomer has already been paid. At $34 left per groom (assumption), that takes about four more dogs to earn back. One approval text is cheaper.
Track disputes as a share of card sales: a rising rate can get the account reviewed or closed.

## Legal limits

Do not use agreements that penalize honest reviews; the US Consumer Review Fairness Act voids such clauses (model knowledge; see [legal compliance](../legal-compliance/_overview.md)). Refusing future service after an abusive dispute is usually fine; do it consistently and without discrimination.

## How a groomer makes money with this

- Require written approval for any price change.
- Take two before photos at every check-in, and extra ones of mats or skin problems.
- Build a one-folder evidence template per dispute.
- Check for new disputes every week and reply before the deadline, which can be 7 days. Once a month, fix the step that allowed each one.
