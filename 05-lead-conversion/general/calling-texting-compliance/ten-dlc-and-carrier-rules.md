---
title: 10DLC Registration and Carrier Rules for Business Texting
domain: lead-conversion
layer: general
type: calling-texting-compliance
angle: ten-dlc-and-carrier-rules
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, tcpa-and-consent.md, consent-language-templates.md, mistakes.md, ../text-and-sms-conversion/tools-and-vendors.md, ../missed-calls-and-after-hours/missed-call-text-back.md, ../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# 10DLC Registration and Carrier Rules for Business Texting

Not legal advice. 10DLC is not a law; it is a private registration system that US mobile carriers enforce. For a groomer it matters more day to day than any statute, because it decides whether your texts are delivered. Deliverability strategy for marketing sends is covered in [01-marketing/email-sms-marketing](../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md); this file covers what a lead-response setup needs.

## What 10DLC is

- **10DLC** = 10-digit long code: an ordinary local phone number used by software to send business texts (application-to-person, or A2P).
- **The Campaign Registry (TCR)** is the central database where each business (a "brand") and each messaging use ("campaign") is recorded. TCR describes itself as backbone support for the 10DLC ecosystem and states that brands cannot register with it directly; a Campaign Service Provider does it for you ([TCR](https://www.campaignregistry.com/)). In practice the CSP is your texting or booking software vendor.
- **Who needs it:** any business texting from software through a local number. That includes texting built into booking software, missed-call text-back tools, CRMs and AI receptionists that send texts. Texting by hand from a personal mobile phone on a consumer plan is outside the system, but consumer plans prohibit commercial bulk use and carriers do flag it (model knowledge).
- **Alternatives:** toll-free numbers (separate verification process) and short codes (expensive, for large senders). Most small salons use 10DLC.

## What happens if you skip it

Carriers block texts from unregistered 10DLC numbers. Providers give different start dates for full blocking (for example [JustCall](https://help.justcall.io/en/articles/8984396-u-s-carrier-penalties-for-non-compliant-messaging) says 2023-09-01, Telnyx a later date), so treat unregistered as undeliverable. T-Mobile can also pass through fines for seriously prohibited content, with a top tier reported at $2,000 per violation ([Vonage](https://api.support.vonage.com/hc/en-us/articles/4406837782548-10-DLC-Non-Compliance-Fines), [SkySwitch](https://docs.skyswitch.com/en/articles/859-10dlc-registration-fees-and-non-compliance-fines)). The practical symptom is silent: your software shows "sent", the lead never sees it, and you conclude that texting "doesn't work".

## Registration steps

1. **Gather exact business identity.** Legal name, EIN and address exactly as on your IRS letter (CP 575 or 147C). A mismatch between "Happy Paws Grooming LLC" and "Happy Paws" is the most common rejection (unsourced, from vendor guidance generally).
2. **Choose brand type.** With an EIN: standard or low-volume standard. Without an EIN (true sole proprietor using an SSN): sole proprietor brand, limited to one campaign and one number.
3. **Describe the campaign.** Use case (for a salon: customer care, account notifications, or mixed / low-volume mixed), a plain description, and two to five sample messages that look like what you will send.
4. **Show the opt-in.** Reviewers look at how people agree to get texts: a URL or screenshot of the form with the consent wording, or the script used at the desk. This is where the [consent templates](consent-language-templates.md) are needed.
5. **Publish a privacy policy and SMS terms.** Carriers follow the CTIA Messaging Principles and Best Practices, which expect consent with clear disclosure of the program, message frequency and how to opt out; a privacy policy stating mobile information is not shared or sold to third parties for marketing; and terms covering message types, frequency, possible carrier charges, and how to get help or opt out ([Holland & Knight on CTIA, May 2026](https://hklaw.com/en/insights/publications/2026/05/beyond-tcpa-compliance-why-ctia-messaging-principles)).
6. **Wait.** Approval can take from a day to several weeks; a rejection and resubmission adds weeks ([Holland & Knight](https://hklaw.com/en/insights/publications/2026/05/beyond-tcpa-compliance-why-ctia-messaging-principles)). Start before you need it.

## Fees

Fees are set by TCR and the carriers and passed through, sometimes with a markup, by your vendor. TCR does not publish a price list on its public site ([TCR](https://www.campaignregistry.com/)). The clearest pass-through table I could open is HighLevel's, last modified 2026-11-10 ([HighLevel](https://help.gohighlevel.com/support/solutions/articles/155000005200-a2p-10dlc-messaging-fees-registration-monthly-and-carr)):

| Item | Amount | Notes |
|---|---|---|
| Sole proprietor, one-time (brand + campaign vetting bundled) | $22.50 | 1 number, 3,000 message segments/day |
| Low-volume standard, one-time | $22.50 | multiple numbers, 6,000 segments/day |
| High-volume standard, one-time | $64.00 | includes secondary vetting |
| Extra campaign vetting | $15.00 each | resubmitting a rejected campaign is not charged again |
| Monthly campaign fee, sole proprietor | $2.00 | |
| Monthly campaign fee, low-volume mixed | $1.50 | up to 2,000 segments/day to T-Mobile |
| Monthly campaign fee, standard use case | $10.00 | |

Twilio's help center reportedly lists a $4.50 brand registration and a $15 campaign vetting fee ([Twilio vetting FAQ](https://help.twilio.com/articles/11587910480155-A2P-10DLC-Campaign-Vetting-FAQ); the page would not load, so unverified), though another Twilio page still shows $4 for the brand. Carriers also add a per-message surcharge of a fraction of a cent to a cent or so (unsourced estimate; check your vendor's rate card).

**Budget for a single-location salon:** about $22.50 once and $18–$120 a year, on top of the software subscription. Many booking platforms absorb or bundle this; ask.

## Message content rules carriers enforce

- First message of any automated thread: business name, purpose, "Reply STOP to opt out", and ideally "Msg & data rates may apply".
- HELP must return your business name and a contact method; STOP must work, along with the other standard words (see [tcpa-and-consent.md](tcpa-and-consent.md)).
- No link shorteners from public services (vendors tell senders to avoid bit.ly, tinyurl and similar: [Telnyx](https://support.telnyx.com/en/articles/14286763-forbidden-messaging-use-cases-in-the-us-and-canada-10dlc-toll-free-and-short-code)). Use your own domain.
- No content in restricted categories; for a pet business the usual tripwire is CBD calming products, which is prohibited content ([Telnyx](https://support.telnyx.com/en/articles/14286763-forbidden-messaging-use-cases-in-the-us-and-canada-10dlc-toll-free-and-short-code)). Twilio goes further and bars CBD businesses from SMS whatever the message says ([Twilio](https://www.twilio.com/docs/api/errors/30860)), so ask your vendor before registering if you sell CBD treats.
- Sample messages you registered should match what you send. A campaign registered as "appointment reminders" that starts sending "20% off" blasts gets flagged.

## Sample campaign description a salon can adapt

> **Use case:** Low-volume mixed (customer care, account notifications, marketing).
> **Description:** Messages to clients and prospective clients of [Business Legal Name], a pet grooming salon in [City, ST]. We send replies to service inquiries, appointment confirmations and reminders, pet pickup notices, and, to those who opted in, occasional offers.
> **Opt-in:** Clients consent on our web inquiry and booking forms at [URL] via an unchecked checkbox with the disclosure shown in the attached screenshot, on a paper intake form signed at first visit, or by texting START to [number].
> **Sample 1:** "Happy Paws Grooming: Hi Dana, thanks for asking about a groom for Milo. A full groom for a mini doodle starts at $95. How old is he, any health problems or bites, and are his vaccines up to date? If that's all clear, I'll send you two times. If he's hurt or unwell, call your vet now. Reply STOP to opt out."
> **Sample 2:** "Happy Paws Grooming: Reminder, Milo's groom is tomorrow at 10:00am at 12 Main St. Any health change or bite since we last spoke? If not, reply C to confirm, or call 555-0100 to change. If he's unwell, call your vet. Reply STOP to opt out."
> **Sample 3:** "Happy Paws Grooming: Milo is ready for pickup! Reply STOP to opt out, HELP for help."

## Questions to ask a texting or booking vendor

1. Do you register my brand and campaign with TCR, and under whose name: mine or a shared one? (It should be yours.)
2. What are the one-time and monthly fees, and the per-message carrier surcharges?
3. How long does approval take, and can I send anything in the meantime?
4. Does the system catch all seven standard opt-out words and log them with a timestamp I can export?
5. Can I restrict sending hours by recipient time zone?
6. If I leave, can I port the number and keep the registration?

## How a groomer makes money with this

- Register before launching any text-based lead tactic. If text-back and two-way texting recover 4 extra bookings a month, that is 48 a year and about $15,500 in first-year revenue at $322 each ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)), protected by a $22.50 fee.
- Register a mixed use case that includes inquiry replies, reminders and opt-in offers, so one campaign covers the whole lead-to-kept-appointment path.
- Test delivery monthly: send your automated messages to a phone on each major carrier (AT&T, T-Mobile, Verizon). A silent block costs bookings every day it goes unnoticed.
- Keep reminder and marketing content separate, and keep CBD and similar restricted products out of texts, so a content flag never takes down the number your leads reply to.
