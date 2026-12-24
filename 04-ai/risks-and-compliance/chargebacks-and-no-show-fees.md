---
title: Chargebacks and no-show fees - card-network rules, reason codes and consent evidence for AI-run policies
domain: ai
type: risks-and-compliance
angle: chargebacks-and-no-show-fees
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, compliance-checklist.md, hallucination-and-brand-risk.md, cost-of-getting-it-wrong.md, privacy-and-client-data.md, ai-vendor-contract-checklist.md, regulation-change-log.md, ../ai-x-pet-grooming/no-show-prediction-and-prevention/deposit-and-policy-automation.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/call-flow-and-script-design.md, ../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md, ../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md, ../../02-pet-grooming/no-shows-deposits/policy-design.md, ../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Chargebacks and no-show fees when AI writes the policy and charges the card

General information, not legal advice. Checked Dec 24, 2026. Visa's own merchant pages were rate-limited or returned errors during research, so several Visa points below come from search excerpts and processor documentation; the stored-card rules come from Visa's public rulebook, October 2026 edition, as read for the 02-pet-grooming file linked below. Card-network rules are contracts between the networks and your processor; your processor's terms are what bind you.

Whether a no-show fee is legal, how large it can be, Canada and Quebec, and a six-item evidence pack are already in [../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md](../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md). Policy wording and platform setup are in [../ai-x-pet-grooming/no-show-prediction-and-prevention/deposit-and-policy-automation.md](../ai-x-pet-grooming/no-show-prediction-and-prevention/deposit-and-policy-automation.md). This file covers what those leave open: the network rules in more detail, the reason codes you will see, and how an AI-drafted policy and an automated charge should record consent so the charge survives a dispute.

## What the card networks actually require

**1. The cancellation policy must be disclosed and agreed to at the time of the transaction.** Visa's dispute guidance for merchants says that to answer a "cancelled services" dispute you supply proof that the limited cancellation policy was properly disclosed and agreed to at the time of sale, and that the cardholder did not cancel within it. Its paper-era example: if the terms are on the back of a receipt, the customer signs the front and initials next to the terms ([Visa Dispute Management Guide for Merchants](https://usa.visa.com/dam/VCOM/global/support-legal/documents/merchants-dispute-management-guidelines.pdf), read as a search excerpt). Visa's dispute FAQ states the reverse just as plainly: where the merchant did not properly disclose the policy, the issuer has a dispute right (Visa dispute FAQ, April 2020, search excerpt). The online equivalent of initialing is a tick box next to the policy text itself. A link to a terms page with no acknowledgement is weak.

**2. A stored card needs its own agreement.** Under Visa's stored-credential framework (in place since 2017), before the first charge you must tell the cardholder how the saved card will be used and get express consent, on terms shown apart from your general terms. They must cover how the card will be used, what triggers a charge, the amount or how it is worked out, your cancellation and refund policy, your contact details, the card's last four digits, and how changes will be notified. Keep the agreement and produce it on request. If you did not follow the agreed terms, refund in full. Never ask for the CVV on a written form ([Visa rules](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf), sections 5.8.11.1 and 5.4.3.1).

**3. A groomer's fee is an ordinary charge to a stored card.** The client is not present and did not click "pay", so it is a merchant-initiated charge. It is not a Visa "No-Show Transaction": that type is limited to lodging, vehicle and equipment rental and similar trades (Visa rules, section 5.8.8.2). If your processor's screen offers a "no show" charge type, ask before using it. Your grooming software and processor handle the technical flags. Your part is that a customer-initiated step with consent came first.

**4. The formal "no-show" programs are for hotels.** Mastercard's no-show dispute rules presume the merchant is in its Guaranteed Reservations program, which lodging merchants join automatically ([Chargebacks911](https://chargebacks911.com/chargeback-reason-codes/mastercard/4853-no-show-hotel-charge/)). A groomer's fee is judged as an ordinary cancelled-services case: was the policy disclosed, did the client agree, did they cancel in time.

**5. Monitoring programs are not a groomer's problem; the processor is.** Visa's acquirer monitoring program flags a merchant as excessive at a 1.5% ratio from April 1, 2026 (down from 2.2%) but only above 1,500 fraud-and-dispute events a month ([Visa VAMP fact sheet, 2025](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf), search excerpt). Mastercard's merchant program is reported to start at 100 chargebacks and 1.5% (third-party sources disagree; not verified). No grooming salon reaches those counts. A payment processor can still hold funds or close a small account over a handful of disputes under its own terms, which is the realistic risk.

## Reason codes you may see on a disputed fee

From [Stripe's reason-code reference](https://docs.stripe.com/disputes/reason-codes-defense-requirements) (read Dec 2026) unless marked. Your processor shows the code on the dispute notice.

| Network | Code | Name | How it shows up for a groomer | Evidence that answers it |
|---|---|---|---|---|
| Visa | 13.7 | Cancelled Merchandise/Services | "I cancelled and they charged me anyway" | Policy text plus proof the client agreed at booking; record showing no cancellation was received, or when it arrived; your messages |
| Visa | 13.2 | Cancelled Recurring | Membership or prepaid plan billed after the client says they cancelled | Signed plan terms with cancellation deadline; cancellation log with date and time |
| Visa | 10.4 | Other Fraud, Card-Absent | "I never authorized this", sometimes said by a real client who forgot the policy | Proof the same card paid for undisputed past grooms; booking device and IP data; the consent record; client messages |
| Visa | 12.5 | Incorrect Amount | Fee differs from what the client expected | Itemized receipt and the policy formula |
| Mastercard | 4853 | Cardholder Dispute | Mastercard's general code for services and cancellation disputes ([Chargebacks911](https://chargebacks911.com/chargeback-reason-codes/mastercard/4853-no-show-hotel-charge/); Stripe files it under "not as described") | Same as Visa 13.7 |
| Mastercard | 4837 | No Cardholder Authorization | Same as Visa 10.4 | Same as Visa 10.4 |
| Mastercard | 4841 | Cancelled Recurring | Same as Visa 13.2 | Same as Visa 13.2 |
| Mastercard | 4860 | Credit Not Processed | You promised a refund or credit and it did not arrive | Refund record, or the policy showing none was due |
| Amex | C05 / C18 | Goods or Services Cancelled / No Show | Cancelled services; C18 is written for lodging | Policy shown at booking, booking confirmation, proof no cancellation came in time |

Visa's "Compelling Evidence 3.0" route, which lets a merchant defeat a fraud claim by showing earlier undisputed transactions from the same customer, applies only to code 10.4 (third-party summaries; qualifying details not verified). Most grooming software submits evidence through the processor's form, so you will not select these routes yourself.

## The consent record: what to capture, field by field

Disputes are decided by a bank employee reading a short packet. Timestamps and exact wording win them. Whether a person, a web form or an AI agent takes the booking, store this for every client with a card on file:

| Field | Example | Why |
|---|---|---|
| `policy_version` | "Cancellation policy v3, effective 2026-09-01" | Proves which wording the client saw |
| `policy_text_shown` | Full text, stored with the record | The bank will not follow a link |
| `fee_formula` | "50% of booked service price for a late cancel or no-show; $0 for a first miss, a pet that is ill or has died, or if we refill the slot" | A stated amount or formula, not "a fee may apply" |
| `consent_action` | "Ticked unticked box labeled 'I agree to the cancellation policy above and authorize [Salon] to charge my saved card for these fees'" | Affirmative act next to the terms |
| `consent_timestamp` | 2026-11-03 14:22:07 local | Before the booking was confirmed |
| `consent_channel` | Online booking / paper form / phone plus text link | Tells you which proof to pull |
| `ip_or_device` | Captured by the booking tool | Helps on 10.4 and 4837 |
| `card_last4` and `card_stored_date` | 4242, 2026-11-03 | Ties the consent to the card charged |
| `booking_confirmation_sent` | Email and text, with timestamps | Shows date, time, price |
| `reminders_sent` and replies | 3 days and 1 day before; "C" reply | Shows the client knew |
| `pre_charge_notice` | Text sent 11:05 day of, fee charged next morning | A surprise charge is the main trigger for disputes |

If your software cannot store the policy text and version with the booking, keep a dated PDF of each policy version and note the version in the client's file.

## When an AI drafts the policy

AI will write a clean policy in seconds. It will also write things that lose disputes or break state law. Check for:

- **Vague triggers.** "Late cancellations may incur a fee" is unenforceable in a dispute. Require a number and a clock time.
- **Invented legal claims.** Delete any sentence saying the fee is "permitted under [state] law" or "non-disputable". A model has no basis for either.
- **Fees at or above the full service price**, or stacked fees (no-show plus rebooking plus "admin"). See the ceiling discussion in the 02-pet-grooming file.
- **Missing exceptions.** State when you waive: your own cancellation, a pet that is ill or has died, other emergencies, and each client's first miss.
- **No authorization sentence.** The policy must say the saved card will be charged, for what, and when.

```
Draft a cancellation and no-show policy for [BUSINESS NAME], a [salon / mobile / home-based] grooming business in [STATE/PROVINCE]. If that is Quebec, write no policy: tell me fixed and percentage no-show fees are barred there. Otherwise use exactly these terms and add nothing I have not given you:
- Free cancellation or reschedule up to [24/48] hours before the appointment start time.
- Late cancellation (inside that window): [50]% of the booked service price.
- No-show (no contact by [15] minutes after start time): [50]% of the booked service price.
- If we fill the slot, the fee is waived.
- We waive the fee for the client's first miss (late cancellation or no-show), a pet that is ill or has died, other emergencies and our own cancellations.
- Fees are charged to the card saved at booking, no sooner than [the next business day], after we message the client.
Requirements: under 150 words, plain language, each fee as a number. End with one authorization sentence the client will tick: "I agree to this policy and authorize [BUSINESS NAME] to charge my saved card ending in [LAST4] for these fees." Do not mention any law, do not say the fee is non-refundable or cannot be disputed, and do not add other fees. After the policy, list anything in it that I should confirm with my state or province's consumer-protection rules.
```

**Quebec:** do not use this prompt or the phone script below. Fixed and percentage no-show fees are barred there, and so is keeping a deposit ([legal limits](../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md)).

## When an AI takes the booking

- **Web or chat booking bot:** the bot may explain the policy, but consent must be the client's own tick or typed "I agree" beside the full text, logged with a timestamp. A bot paraphrase is not the policy. If the bot misstates the fee, expect to be held to the lower number (see the chatbot cases in [hallucination-and-brand-risk.md](hallucination-and-brand-risk.md)).
- **AI phone agent:** have it read a fixed two-sentence script, then text a link where the client ticks the box and enters the card. Do not let the agent take card numbers by voice: the number lands in a recording and a transcript at a third-party vendor, which is a card-security problem (see [privacy-and-client-data.md](privacy-and-client-data.md)). A recorded verbal "yes" is useful backup, but Square for one does not accept audio as dispute evidence (per the 02-pet-grooming file), so the written tick is what counts.

```
PHONE AGENT SCRIPT (read exactly, do not paraphrase):
"Before I confirm: has there been any bite, or any change in health? [If the pet is hurt or ill: say "Please call your vet now, don't wait for us", give no time, alert a person. If a bite, or the caller is not sure: stop, pass to a person. If the pet is new to us: also ask age, health problems, vaccines and mats, give no time, and pass to a person.] We ask for [24] hours' notice to cancel or reschedule. If your pet is ill, call your vet and tell us; there's never a fee for that. The first miss is free. After that, inside that window or if you miss the appointment, the fee is [50] percent of the service, charged to the card on file. I'm texting you a link now to review that policy and save your card. Your appointment is held for [30] minutes until that's done."
```

## When an automation charges the card

1. Trigger: appointment marked no-show or late-cancelled by a person, not inferred by the AI from silence.
2. Check the record: consent fields present, policy version matches, no waiver rule applies, slot was not refilled, not a Quebec client, and no ill-pet, deceased-pet, hospitalized or open-complaint flag. Any flag, blank or mismatch stops the charge and goes to the owner.
3. Send the pre-charge message (script in [enforcement-scripts.md](../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md)). Wait at least until the next business day.
4. Read any reply to that message and repeat the step 2 check. Then a person approves the charge, every time. The software prepares it; it never charges on its own.
5. Charge with a descriptor that names the salon, and send a receipt reading "Missed appointment fee, [date]".
6. Log the charge ID against the consent record.
7. How to set the flags in step 2: see [deceased-pet-and-suppression-list.md](deceased-pet-and-suppression-list.md).

## Building the evidence packet with AI

Stripe's guidance: upload only the relevant section of the policy with the breached term highlighted, put events in time order, and keep to PDF, JPEG or PNG within 4.5 MB combined ([Stripe dispute best practices](https://docs.stripe.com/disputes/best-practices), search excerpt). Response windows run from about 5 to 21 days depending on processor and network; Square gives 7 (per the 02-pet-grooming file).

```
Write a dispute response for a card chargeback. Use only the facts below. Do not add facts, do not characterize the customer, and do not cite law. Output: (1) a summary of no more than 120 words; (2) a dated timeline, one line per event; (3) a numbered exhibit list matching the files I will attach.
Reason code on the notice: [CODE AND NAME]
Service booked: [SERVICE, PRICE], for [DATE TIME]
Policy version and the exact clause relied on: [PASTE CLAUSE]
Consent: [ACTION], at [TIMESTAMP], via [CHANNEL], card ending [LAST4]
Confirmation and reminders sent: [DATES, CHANNELS, ANY REPLIES]
What happened: [NO-SHOW / CANCELLED AT TIME]
Our contact attempts: [TIMES]
Pre-charge notice: [TIME, TEXT]
Charge: [AMOUNT, DATE]
Prior undisputed payments on this card: [DATES, AMOUNTS]
```

Strip the client's phone, email and address from anything pasted into a general AI assistant; the timeline does not need them.

## Worked numbers

A salon charges 40 no-show or late-cancel fees a year at an average $45: $1,800 collected. Suppose 3 are disputed. On Stripe each dispute costs $15 on receipt plus $15 to contest, the latter returned on a win (figures from the 02-pet-grooming file).

| Scenario | Fees kept | Dispute costs | Net |
|---|---|---|---|
| No consent record: concede all 3 | 37 x $45 = $1,665 | 3 x $15 = $45 | $1,620 |
| Consent record: contest 3, win 2 | 39 x $45 = $1,755 | 3 x $15 + 1 x $15 = $60 | $1,695 |

The cash difference is small. The reasons to keep the record are that disputes stop being a judgment call, the processor sees a merchant who wins, and the larger value of a fee policy (fewer no-shows in the first place) depends on being willing to enforce it. Win rates here are assumptions, not benchmarks.

## Not verified in this pass

Visa's current 13.7 time limits; Mastercard's chargeback guide wording on 4853 and its monitoring thresholds; Compelling Evidence 3.0 qualifying criteria; whether Mastercard's reported 2027 replacement monitoring program changes anything for small merchants.

## How a groomer makes money with this

- Add the tick box and authorization sentence to online booking this week, and store the policy version with each booking. This is what makes a card on file usable.
- Let AI draft the policy from your numbers, then delete any legal claims it adds and confirm the fee size locally.
- Route AI phone bookings through a text link for consent and card entry. It protects the fee and keeps card numbers out of call recordings.
- Message before charging, wait a day, and name the charge clearly. Most disputes are prevented at this step.
- Contest disputes where every consent field is present; concede the rest and fix the gap that caused it.
