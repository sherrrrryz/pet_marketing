---
title: Lapsed Customer Reactivation — Mistakes and Failure Modes
domain: marketing
type: lapsed-customer-reactivation
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [win-back-sequences.md, win-back-offers.md, lapsed-segmentation.md, database-reactivation-campaign.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/can-spam.md, ../email-sms-marketing/deliverability-and-10dlc.md, ../offers-pricing-psychology/discounting-rules.md, ../retention-loyalty-memberships/rebooking-systems.md, ../customer-experience-service-recovery/complaint-handling.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and Failure Modes

Fourteen ways win-back goes wrong, roughly in order of how often they cost money. Each has the symptom, why it happens and the fix.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Targeting mistakes

### 1. Waiting until clients are "lost"
**Symptom:** the first win-back message goes out at six months or a year. **Why it hurts:** recoverability falls steeply with time; by then the dog has a new groomer and a new habit. Salon-industry guidance starts the first win-back nudge at day 45-60 after the last visit, whatever the service ([Zenoti](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients)). **Fix:** first touch at lateness ratio 1.25 ([`lapsed-segmentation.md`](lapsed-segmentation.md)).

### 2. One flat cut-off for every dog
**Symptom:** "90 days since last visit" list. **Why it hurts:** it flags on-schedule quarterly dogs (who are annoyed to be told they are missed) and misses 4-week dogs who have skipped two visits. **Fix:** per-pet interval and ratio bands.

### 3. Messaging everyone, including people you should never message
**Symptom:** a "we miss Bella!" text to an owner whose dog died; a promo to someone you fired; a message to a client with an open complaint. **Why it hurts:** real distress, public reviews, and for opt-outs, legal exposure. **Fix:** build and read the suppression list before every send; tag deceased pets the moment you learn of it; hold back dogs 12 or older, whose owners may not have told you; route complaints to the owner ([`../customer-experience-service-recovery/complaint-handling.md`](../customer-experience-service-recovery/complaint-handling.md)).

### 4. Treating one-visit clients like long-time regulars
**Symptom:** "We miss you!" to someone who came once eleven months ago. **Why it hurts:** there is no relationship to miss; the message reads as automated. **Fix:** a separate second-visit sequence (Sequence D).

### 5. Winning back clients you did not want
**Symptom:** chronic no-shows and price-hagglers return on a discount. **Fix:** `do-not-rebook` tag; value × recoverability ranking in [`frameworks.md`](frameworks.md).

## Message and offer mistakes

### 6. Leading with a discount
**Symptom:** first message to every lapsed client is "20% off your next groom." **Why it hurts:** many overdue clients would have returned for a reminder, or for nothing; you pay 20% for no gain, anchor a lower price, and train clients to lapse on purpose. The worked comparison in [`frameworks.md`](frameworks.md) shows an offer to overdue clients losing money while the same offer to at-risk clients pays. **Fix:** no offer for overdue; value-add for at-risk; fixed-dollar credit with expiry for lost ([`win-back-offers.md`](win-back-offers.md), [`../offers-pricing-psychology/discounting-rules.md`](../offers-pricing-psychology/discounting-rules.md)).

### 7. Guilt and shame
**Symptom:** "Your dog is probably matted by now" or "You're overdue!!" **Why it hurts:** owners who feel judged avoid the salon — embarrassment about coat condition is itself a reason people stay away. **Fix:** neutral or reassuring tone; "No judgment. Tell us how the coat is. If [Pet] is sore, unwell or has a tight mat round a leg, tail, ear or neck, please see your vet first."

### 8. Generic, brand-voiced blasts
**Symptom:** a designed graphic saying "We miss you! Book now!" with no pet name. **Fix:** plain text with the salon's name, the groomer's name, the pet's name, one question ("Any change in health, or any bite, since last time?") and "Reply STOP to opt out". Offer two slots only after a clear answer ([`scripts-and-templates.md`](scripts-and-templates.md)).

### 9. Never asking why
**Symptom:** years of win-back with no record of reasons. **Why it hurts:** you keep paying to recover clients lost to a fixable cause. **Fix:** the B1 question, a reason field, a monthly review.

### 10. No end to the sequence
**Symptom:** monthly "we miss you" messages for two years. **Why it hurts:** opt-outs and spam complaints damage deliverability for your whole list — mailbox providers expect bulk senders to keep complaint rates under about 0.3% ([AWS summary of Gmail/Yahoo rules](https://aws.amazon.com/blogs/messaging-and-targeting/an-overview-of-bulk-sender-changes-at-yahoo-gmail/)) — and it burns goodwill. **Fix:** the stop rule; a goodbye message; one annual note at most.

## Execution mistakes

### 11. Sending more demand than you can serve
**Symptom:** 300 texts on Monday, 40 replies, next opening in three weeks. **Why it hurts:** you lose the same client twice. **Fix:** wave size = open slots ÷ expected booking rate ([`database-reactivation-campaign.md`](database-reactivation-campaign.md)).

### 12. Nobody answers the replies
**Symptom:** texts sent from a no-reply number or an unattended inbox; replies answered next day. **Fix:** two-way number, a named person, a one-hour standard on send days, saved replies.

### 13. Sequences that do not stop when the client books
**Symptom:** client books Tuesday, gets "did we do something wrong?" Wednesday. **Fix:** exit conditions, tested with your own number; suppress anyone with a future appointment, including under another pet or phone number.

### 14. Not rebooking the returning client
**Symptom:** good reactivation rate, poor second-visit rate. The only vendor figure found shows 31% of recovered salon guests making a second visit ([Zenoti, QQ Nails and Spa](https://www.zenoti.com/resources/qq-nails-and-spa)) — a return is not yet a regular. **Fix:** rebook before they leave; offer a standing slot; put part of the offer on visit two ([`../retention-loyalty-memberships/rebooking-systems.md`](../retention-loyalty-memberships/rebooking-systems.md)).

## Legal and data mistakes (US; not legal advice)

| Mistake | Why it matters | Fix |
|---|---|---|
| Treating reminder consent as marketing consent for automated texts | TCPA damages can reach $500 per message, or $1,500 if willful ([DLA Piper](https://www.dlapiper.com/en/insights/publications/2026/10/fcc-tcpa-rule)) | Separate consent flag; use email, mail or manual calls where marketing consent is missing ([`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md)) |
| Ignoring informal opt-outs ("please stop", "take me off") | Unless you have designated and disclosed exclusive opt-out methods in each message, revocation by any reasonable means still counts, and must be honored within 10 business days (same source) | Train staff to tag any stop request immediately |
| Calling someone who replied STOP to a marketing text | The opt-out covers marketing calls as well as texts ([Federal Register](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls)) | One do-not-contact flag for both |
| Sending on Sundays, holidays or in the evening | State windows are narrower than the federal one | 10 a.m.-7 p.m. client time, Monday to Saturday, no legal holidays |
| Calling long-lapsed clients on the Do Not Call Registry | The established-business-relationship exception lasts 18 months from the last purchase ([FTC](https://ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0)); Pennsylvania's lasts 12 months ([Act 47](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&yr=2026&sessInd=0&act=47)) | Check last-visit date before calling; use mail for older records |
| Win-back emails without an address or unsubscribe link | CAN-SPAM penalties up to $53,088 per email ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)) | Use a real email platform, not BCC from a personal inbox |
| Ignoring state law | For example, Texas extended its telephone-solicitation law to texts with a private right of action from September 1, 2025 ([Morrison Foerster](https://www.mofo.com/resources/insights/250813-a-mofo-privacy-minute-q-a-amendments)) | Check your state and your clients' states |
| Texting from an unregistered number or a personal phone in bulk | Carrier filtering; no opt-out record | 10DLC registration ([`../email-sms-marketing/deliverability-and-10dlc.md`](../email-sms-marketing/deliverability-and-10dlc.md)) |
| Emailing a years-old list in one send | Bounces and complaints harm sender reputation | Batch sends; archive 24-month-plus records |
| Canadian clients treated under US rules | CASL has its own consent regime | [`../legal-compliance/canada-casl.md`](../legal-compliance/canada-casl.md) |

## Measurement mistakes

- **Counting bookings, not completed visits.** Lapsed clients no-show more often than regulars (unsourced observation); count the visit, and consider a card on file ([`../booking-funnel/deposits-and-card-on-file.md`](../booking-funnel/deposits-and-card-on-file.md)).
- **Crediting win-back for everyone who returned.** In our example, 12 of 28 returning clients were coming anyway. Use a holdout ([`metrics.md`](metrics.md)) or your own history ([spreadsheet method](lapsed-list-spreadsheet-method.md)).
- **Judging email win-back after a week.** The one study available found recipients re-engaging on average 57 days later ([MarTech on Return Path](https://martech.org/email-win-back-programs-work/)).
- **Running it once and declaring victory.** The backlog rebuilds within a year unless the always-on sequence exists.

## A seven-question pre-send check

1. Is everyone on this list in the right segment by their own interval?
2. Has the suppression list been applied and the notes of top-value clients read?
3. Do I have the right kind of permission for this channel for each person?
4. Do I have slots for the bookings this wave should produce, and someone to answer replies?
5. Does the sequence stop when they book, reply, or opt out — and have I tested that?
6. Does every message that mentions a time ask the health and bite question, is nothing booked until it is answered, and does whoever answers replies send a hurt or ill pet to a vet now, not to a slot?
7. Is it 10 a.m.-7 p.m. client time, Monday to Saturday, and not a legal holiday?

## How a groomer makes money with this

- Fixing mistake 6 alone protects roughly $17 of margin (about $7 if your groomer is paid on the discounted price) on every overdue client who would have returned at full price.
- Fixing mistake 14 is one of the largest levers in this folder: moving the second-visit rate from 31% to 50% adds about $1,080 of contribution in the example campaign ([`revenue-impact.md`](revenue-impact.md)).
- Fixing mistakes 3 and 7 protects people who are grieving, and protects your name ([`../reviews-reputation/_overview.md`](../reviews-reputation/_overview.md)).
- Tape the seven-question check to the monitor. It takes two minutes and prevents the expensive errors.
