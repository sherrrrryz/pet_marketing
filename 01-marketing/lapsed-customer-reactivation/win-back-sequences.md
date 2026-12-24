---
title: Win-Back Sequences — Always-On Flows by Segment (SMS, Email, Phone, Mail)
domain: marketing
type: lapsed-customer-reactivation
angle: win-back-sequences
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [lapsed-segmentation.md, scripts-and-templates.md, win-back-offers.md, database-reactivation-campaign.md, ../email-sms-marketing/core-automated-flows.md, ../email-sms-marketing/sms-strategy.md, ../email-sms-marketing/deliverability-and-10dlc.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/can-spam.md, ../direct-mail-offline/eddm-and-postcards.md, ../sales-phone-scripts/text-and-dm-sales.md, ../../03-pet-marketing/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Win-Back Sequences

An always-on sequence fires for each client as they cross a threshold, forever, without anyone remembering to do it. This file specifies the timing, channel and exit logic; the words are in [`scripts-and-templates.md`](scripts-and-templates.md); how to build flows inside an email/SMS tool is in [`../email-sms-marketing/core-automated-flows.md`](../email-sms-marketing/core-automated-flows.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Design rules

1. **Timing is expressed in lateness ratio**, so one sequence serves 4-week and 12-week dogs (see [`lapsed-segmentation.md`](lapsed-segmentation.md)). The day counts below assume a 6-week interval.
2. **Every message has one job:** get a reply or a booking. One pet name, one question or two specific slots, one link.
3. **Exit immediately** when the client books, replies, opts out, or is tagged deceased / moved / do-not-rebook. A booked client who gets "we miss you" the next day concludes nobody is paying attention.
4. **A human answers replies within an hour during business hours, and asks about any change in health, any bite and current vaccines before confirming a slot.** A worrying answer goes to a named person. Win-back texts create conversations; an unanswered reply is worse than no message. See [`../sales-phone-scripts/text-and-dm-sales.md`](../sales-phone-scripts/text-and-dm-sales.md).
5. **Offers appear late and only in at-risk and lost.**
6. **Send in sane hours.** Federal telemarketing rules use an 8 a.m.-9 p.m. local-time window for calls, and some state laws are stricter; the state-by-state detail is in [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md). **House rule for texts and calls: 10 a.m.-7 p.m. client time, Monday to Saturday, no legal holidays.** Midweek is a reasonable first test (unsourced).
7. **Text only people with written consent to marketing texts,** even when you type the message by hand. No consent: use email, mail or a [permitted call](phone-win-back-call-guide.md).
8. **Hold older dogs and ill pets out of the automation.** If the dog was 12 or older at the last visit, a person decides whether to write, and the note names no pet.

## Channel roles

| Channel | Best for | Cost per contact | Notes |
|---|---|---|---|
| SMS | First touch for everyone with a consented mobile | Roughly 1-2 cents via an API at list prices ([Twilio](https://www.twilio.com/en-us/sms/pricing/us) base rate about $0.008 per segment plus carrier fees of roughly $0.003-$0.005, [Bandwidth fee table](https://www.bandwidth.com/support/en/articles/12823178)); often bundled in grooming software | Highest response. One vendor's Q3 2026 medians: SMS click rate 30% of delivered vs 2% for email ([Bloomreach](https://www.bloomreach.com/en/marketing-benchmarks)) |
| Email | Longer messages, photos, people without SMS consent | Near zero | Win-back emails are read far less than normal sends; see [`benchmarks.md`](benchmarks.md) |
| Phone | Top-value clients, service-reason lapses | 3-5 minutes of staff time | The only channel that reliably surfaces the real reason |
| Postcard | Lost clients, bad or missing mobile, older clientele | About $0.90 all-in for a 4x6 First-Class card through a print-and-mail API ([PostGrid](https://www.postgrid.com/pricing-print-mail/)); a postcard stamp alone is $0.65 since July 2026 ([USPS](https://about.usps.com/newsroom/national-releases/2026/0409-usps-recommends-new-prices-for-july.htm)) | No text-style consent rule. Leave the pet's name off if you have not heard from the family in a year |
| Handwritten note | Top 10-20 established clients | Stamp + card + 3 minutes | Disproportionate effect; cannot be automated credibly |

## Sequence A — Overdue (ratio 1.25-2.0). Goal: remind. No offer.

| Step | When (6-week dog) | Channel | Content |
|---|---|---|---|
| A1 | Ratio 1.25 (about day 52) | SMS | "[Pet] is due" + two specific openings + "Any change in health, or any bite, since last time?" + reply to book |
| A2 | +7 days | Email (or SMS if no email) | Coat-care reason to come now (matting, nails, season) + the health and bite question + booking link |
| A3 | Ratio 1.75 (about day 73) | Personal SMS from the groomer's name | Short, human, a question: "Want me to hold a spot? Any change in health, or any bite, since last time?" |
| Exit | Ratio 2.0 | — | Falls into Sequence B |

Most returns happen here, but so do most of the returns that needed no message. Judge this sequence with a [holdout](metrics.md).

## Sequence B — At-risk (ratio 2.0-4.0). Goal: find out why, then add value.

| Step | When (6-week dog) | Channel | Content |
|---|---|---|---|
| B1 | Ratio 2.0 (about day 84) | SMS | The question: "Did we do something wrong, or has life been busy?" No link, no offer |
| B2 | +5 days, no reply | Phone call (top-value) or email (others) | Call ([guide](phone-win-back-call-guide.md)): ask how everyone is, listen, ask the health and bite question, then offer a slot if the answer is clear. Email: what's new (hours, groomer, services) |
| B3 | Ratio 2.5 (about day 105) | SMS | Value-add offer with a 14-day expiry + the health and bite question (see [`win-back-offers.md`](win-back-offers.md)) |
| B4 | Ratio 3.0 (about day 126) | Postcard | Photo of a freshly groomed dog, the same offer, QR code and phone number |
| Exit | Ratio 4.0 | — | Falls into Sequence C |

If the client answers B1 with a reason, **stop the automation** and handle it personally using the reason matrix in [`frameworks.md`](frameworks.md).

## Sequence C — Lost (ratio > 4.0 or 12+ months). Goal: one considered attempt, then let go.

| Step | When | Channel | Content |
|---|---|---|---|
| C1 | Ratio 4.0 (about day 168) | SMS or email | "It's been a while" + what has changed + strongest offer you are willing to make, 21-day expiry + the health and bite question |
| C2 | +14 days | Postcard | Same offer, expiry date printed |
| C3 | +14 days | SMS or email | Goodbye: "We'll stop messaging; you're always welcome back" with booking link |
| After | 12 months later | Email or postcard | One annual "still here" note; nothing else |

## Sequence D — One-and-done (1 visit, ratio 1.25+). Goal: the second visit.

First-time clients who do not rebook are a distinct group. No reliable grooming figure shows how many never return, so count yours.

| Step | When | Channel | Content |
|---|---|---|---|
| D1 | Day 3-5 after first visit | SMS | "How is [Pet]'s haircut holding up? Anything we should change next time?" Treat as marketing: consent and opt-out line |
| D2 | Ratio 1.0 | SMS | Standard due reminder (retention system). A "time to book" text also needs marketing consent |
| D3 | Ratio 1.25 | SMS | "We kept notes on [Pet]'s cut so the second visit is quicker and easier on them" + two slots + the health and bite question |
| D4 | Ratio 1.75 | Email | Second-visit value-add; then fall into Sequence B |

## Special triggers (event-based, not time-based)

- **Groomer departure:** within a week, message that groomer's clients introducing the successor by name. Do not wait for them to lapse.
- **Price increase:** tag everyone whose first missed cycle follows the increase; they get the price-reason message, not a blanket discount ([`../offers-pricing-psychology/price-increase-playbook.md`](../offers-pricing-psychology/price-increase-playbook.md)).
- **Seasonal:** overdue double-coated dogs at the spring shed and all lapsed clients three to four weeks before the December holidays ([`../seasonal-promotional-calendar/holiday-and-event-calendar.md`](../seasonal-promotional-calendar/holiday-and-event-calendar.md)).
- **Returned capacity:** a new hire or new Saturday hours is a legitimate reason to contact access-reason lapses.

## Compliance checkpoints (US; not legal advice)

- **Texts.** A promotional text sent with automated technology generally requires prior express written consent; consent to appointment reminders is not the same thing. Washington requires consent for any commercial text, even one typed by hand. Under FCC rules people can revoke consent, revocations must be honored within 10 business days, and a 2026 FCC order lets senders designate opt-out methods if each text discloses them, with reply keywords such as STOP, QUIT, END, CANCEL and UNSUBSCRIBE recognized ([DLA Piper summary](https://www.dlapiper.com/en/insights/publications/2026/10/fcc-tcpa-rule)). Put "Reply STOP to opt out" in every marketing text. A STOP to a marketing text ends all marketing texts and calls from you ([Federal Register](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls)). State laws add more: Pennsylvania exempts relationships only within the past 12 months, so clients lapsed longer than that need written consent on file or a send inside its limits, 9 a.m. to 7 p.m. with no Sundays or legal holidays ([Pennsylvania Act 47](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&yr=2026&sessInd=0&act=47)); Texas extended its telephone-solicitation law to texts with a private right of action from September 1, 2025 ([Morrison Foerster](https://www.mofo.com/resources/insights/250813-a-mofo-privacy-minute-q-a-amendments)). Details and state list: [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md).
- **Calls.** The FTC's Telemarketing Sales Rule lets a business call a customer on the Do Not Call Registry for up to 18 months after their last purchase, unless they have asked that business not to call ([FTC Q&A](https://ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0)). Pennsylvania's window is 12 months ([Act 47](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?txtType=PDF&yr=2026&sessInd=0&act=47)). A STOP to a marketing text ends calls too. Clients last seen more than 18 months ago need a Registry check or a different channel. Keep an internal do-not-call list.
- **Email.** CAN-SPAM applies to win-back emails: honest subject line, postal address, working unsubscribe honored within 10 business days, penalties up to $53,088 per email ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- **Canada.** CASL covers texts and email. Implied consent from a purchase ends after two years; see [`../legal-compliance/canada-casl.md`](../legal-compliance/canada-casl.md).
- **Carrier registration.** Business texting from a local number requires 10DLC registration; see [`../email-sms-marketing/deliverability-and-10dlc.md`](../email-sms-marketing/deliverability-and-10dlc.md).

## How a groomer makes money with this

- Build Sequence A first. It is three messages, needs no offer, and reaches clients while the habit is fresh. Text only clients with written marketing consent, and leave out dogs on the hold list.
- Put B1 ("did we do something wrong?") to at-risk clients who agreed to texts and whose dog is not on the hold list. The replies tell you what to fix.
- Have the groomer, not "the salon", sign A3 and make the B2 calls. Clients are attached to the person who knows their dog.
- Hard-code the exit conditions before launch and test them with your own phone number. A flawless sequence that texts a client who booked yesterday reads as careless.
- Add Sequence D if you track nothing else: converting even a few more first-timers into second visits compounds for years. Its texts also need written marketing consent and a STOP line.
