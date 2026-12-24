---
title: Deliverability and consent for AI-driven email and SMS — setup checklist for groomers (as of Dec 2026)
domain: ai
type: ai-crm-and-marketing-automation
angle: deliverability-and-consent
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, sms-ai-features.md, email-ai-features.md, playbook.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/compliance-checklist.md, ../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md, ../../../01-marketing/email-sms-marketing/list-building-and-consent.md, ../../../01-marketing/legal-compliance/can-spam.md, ../../../05-lead-conversion/general/calling-texting-compliance/ten-dlc-and-carrier-rules.md, ../../../03-pet-marketing/reminders-email-sms-winback/compliance-pointer.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Deliverability and consent

General information, not legal advice. Rules changed several times in 2025-2026; the legal detail and case law live in [tcpa-and-ai-calls-texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md) and [01-marketing/legal-compliance](../../../01-marketing/legal-compliance/_overview.md). This file is the operational checklist: what to set up so that messages arrive, and which consent facts your CRM must hold so AI tools do not send to the wrong people.

AI changes two things. It makes sending easy, so mistakes scale faster. And it generates copy that can trip filters or drop required wording. Neither changes the rules.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The law in two lines each

- **Email (CAN-SPAM):** opt-out regime. You may email clients without prior opt-in, but each commercial email needs honest headers and subject, your physical postal address, a working unsubscribe, and opt-outs honored within 10 business days (model knowledge; see [can-spam](../../../01-marketing/legal-compliance/can-spam.md)). The FTC states each violating email can cost up to $53,088 ([FTC compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- **Text (TCPA plus state laws plus carrier rules):** opt-in regime for marketing. Appointment texts ride on the client giving you the number; marketing texts need written opt-in. Statutory damages are $500-$1,500 per message. Details and the Nov 2026 opt-out rule changes: [tcpa-and-ai-calls-texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).
- **Canada:** CASL is opt-in for email too; see [canada-casl](../../../01-marketing/legal-compliance/canada-casl.md).

## Part 1: email deliverability

### The mailbox-provider rules

Google and Yahoo began enforcing sender requirements in 2024 and Microsoft announced similar rules effective May 5, 2025 ([PowerDMARC summary](https://powerdmarc.com/bulk-email-sender-requirements/); [Red Sift guide](https://redsift.com/guides/bulk-email-sender-requirements)). The strict tier applies to senders of about 5,000+ messages a day to personal Gmail accounts, which no single grooming shop reaches. But the basics apply to everyone, and the bulk rules are the best practice standard:

| Requirement | What it means | Applies to a 700-contact groomer? |
|---|---|---|
| SPF and DKIM | DNS records proving your tool may send for your domain | Yes, do both |
| DMARC | A DNS policy record telling receivers what to do with failures | Required for bulk senders; do it anyway |
| Spam complaint rate under 0.3% | Share of recipients who click "report spam" | Yes. Sources advise staying under 0.1% ([Red Sift](https://redsift.com/guides/bulk-email-sender-requirements)) |
| One-click unsubscribe, honored within 2 days | A header-level unsubscribe the mailbox shows | Your email tool adds it; do not remove or hide it |

On a 700-person send, 0.3% is two complaints. Three people hitting "spam" on one email puts you over. That is why list hygiene matters more for small senders than large ones.

### Setup checklist (one afternoon)

- [ ] Own a domain and a matching address (`hello@sudsandtails.com`). Do not send bulk mail from `@gmail.com` or `@yahoo.com`; those domains publish strict DMARC policies, so mail sent through a third-party tool with a free-mail "from" address fails authentication (model knowledge).
- [ ] In your email tool, open "domain authentication" and copy the 2-3 DNS records it gives you (DKIM CNAMEs, sometimes SPF).
- [ ] Add them at your domain registrar. One SPF record only; merge includes if one already exists.
- [ ] Add a DMARC record: `v=DMARC1; p=none; rua=mailto:you@yourdomain.com`. Tighten to `quarantine` after a month of clean reports.
- [ ] Wait for the tool to show "authenticated", then send a test to a Gmail address and check "show original" for SPF, DKIM and DMARC = PASS.
- [ ] Put your postal address in the footer. A PO box or registered mail-receiving address is acceptable under the FTC's guidance (model knowledge) and is the right choice for home-based groomers.

If DNS is unfamiliar, paste the tool's instructions and a screenshot of your registrar's DNS records (crop out account and billing details) into a chat assistant and ask for click-by-click steps. This is a good AI use: it is patient and the result is verifiable by the PASS check.

### Hygiene rules that protect the domain

- Import only people who are clients or who asked to hear from you. Never a purchased or scraped list. Load the unsubscribe and STOP lists from your old tools before the first send, and if duplicate records disagree, keep the opt-out.
- Before the first send to an old list, remove addresses with obvious typos and anyone with no visit in 3+ years (unsourced estimate of a sensible cut-off).
- First send to a cold list: start with the most recent 200 clients, then widen over three sends.
- Remove hard bounces immediately (tools do this) and stop mailing people with no click in 12 months.
- Ignore open rate when deciding who is engaged; Apple's privacy feature inflates it ([Brevo](https://www.brevo.com/blog/email-marketing-benchmarks/)). Use clicks, replies and visits.

### AI copy and spam filters

Filters weigh sender reputation and engagement far more than individual words (model knowledge). AI copy fails in subtler ways: over-long emails, link-heavy layouts, and subject lines that promise what the body does not deliver, which is a CAN-SPAM problem, not just a filter problem. Check that an AI-written subject line matches the content.

## Part 2: SMS registration (10DLC)

US carriers require businesses texting from a normal 10-digit number to register a brand and a campaign (a description of what you send) through their texting vendor. Unregistered traffic is blocked or surcharged.

| Item | Typical cost (as of Dec 2026) | Source |
|---|---|---|
| Sole-proprietor brand registration | About $4-$4.50 one time | [Telnyx](https://telnyx.com/pricing/ten-dlc); [Twilio help](https://help.twilio.com/articles/1260803965530-What-pricing-and-fees-are-associated-with-the-A2P-10DLC-service-) |
| Campaign vetting | About $15 one time | [Telnyx](https://telnyx.com/pricing/ten-dlc) |
| Sole-proprietor campaign fee | About $2 a month | [Telnyx](https://telnyx.com/pricing/ten-dlc) |
| Bundled sole-proprietor registration at GoHighLevel | $22.50 one time | [GoHighLevel](https://help.gohighlevel.com/support/solutions/articles/155000005200-a2p-10dlc-messaging-fees-registration-monthly-and-carr) |
| Carrier surcharge per outbound SMS, registered traffic (AT&T, T-Mobile, Verizon) | $0.0035-$0.0045 | [Bandwidth](https://www.bandwidth.com/support/en/articles/12823178) |

Sole-proprietor registrations are limited to one campaign and one number at low throughput ([Dialpad help](https://help.dialpad.com/docs/sole-proprietary-campaign-registration)), which is enough for a solo groomer. A business with an EIN registers as a standard or low-volume brand with higher fees. Most grooming software and suites handle registration inside their setup wizard; you supply business details, sample messages and a description of how clients opt in. More in [ten-dlc-and-carrier-rules](../../../05-lead-conversion/general/calling-texting-compliance/ten-dlc-and-carrier-rules.md).

Registration tips that prevent rejection (model knowledge):

- Sample messages must include your business name and opt-out wording.
- Your website needs a privacy policy stating that mobile numbers and SMS consent are not shared with third parties for marketing.
- The opt-in description must match reality ("clients tick a box on the online booking form").

## Part 3: the consent record your CRM must hold

An AI flow builder will happily text everyone with a phone number. The only protection is a consent field that every flow filters on.

| Field | Example | Used by |
|---|---|---|
| `email_marketing` | yes / unsubscribed | Every campaign and marketing flow |
| `sms_transactional` | yes / stopped | Reminders, confirmations |
| `sms_marketing` | yes / no / stopped | Rebook promos, win-back offers, campaigns |
| `sms_consent_date` | 2026-11-03 | Proof |
| `sms_consent_source` | booking form v3 / paper intake / keyword JOIN | Proof |
| `consent_text_version` | link or copy of the wording shown | Proof |
| `state` | TX | Quiet hours and state rules |

Whether a plain "your dog is due, want to book?" text is transactional or marketing is a judgment call; the conservative reading treats any message encouraging a purchase as marketing. Collect marketing opt-in from everyone and the question disappears.

### Opt-in wording to use on the booking form (unchecked box)

> [ ] Offers and news (optional). I agree to receive marketing text messages from Suds & Tails, such as rebooking prompts and promotions, at the mobile number I provided. These messages may be sent using automated technology. Consent is not a condition of purchase. Up to 4 messages per month. Message and data rates may apply. Reply STOP to opt out, HELP for help. See our Privacy Policy: [LINK].

Adapt the name and frequency. Keep the appointment-text consent as a separate box; wording for both is in the [compliance checklist](../../risks-and-compliance/compliance-checklist.md). Ask your texting vendor to confirm the wording meets their carrier requirements.

### Getting marketing opt-in from existing clients

- Add the checkbox to the online booking and intake forms today.
- At checkout: "Want a text when {pet} is due and when we have last-minute openings? Tick the box here." Hand over the tablet or form, or have the client text JOIN to your number. The client gives the yes, not your staff: a box ticked by staff after a spoken yes is not written consent. Store the date and the wording shown.
- One email to the list with a "text JOIN to [number]" keyword.
- Expect 40-60% of active clients to opt in within three months when asked at checkout (unsourced estimate).

## Part 4: opt-outs across systems

The failure to design out: a client replies STOP in the texting tool, and the grooming software or a second tool keeps texting. After the FCC's Nov 2026 rule changes a STOP to a marketing text ends all marketing texts and calls from you, and opt-outs must be honored within 10 business days ([Nelson Mullins](https://www.nelsonmullins.com/insights/alerts/fcc-download/all/fcc-adopts-overhaul-of-tcpa-consent-revocation-rules-revoke-all-narrowed-exclusive-opt-out-methods-permitted-and-fraud-alert-exemption-expanded), summarized in [tcpa-and-ai-calls-texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

- [ ] One system is the master for SMS consent. Every other tool syncs from it daily or is not allowed to text.
- [ ] Staff can record a spoken "stop texting me" in under 30 seconds.
- [ ] AI reply agents treat "stop", "unsubscribe", "quit", "cancel", "end", "revoke", "opt out" and plain-language versions ("please don't text me") as opt-outs and say so.
- [ ] Monthly: export opt-outs from every tool and compare.

## How a groomer makes money with this

- **Authentication protects the channel that costs nothing to send.** A salon whose monthly email brings 5 bookings at $78 has $390 a month of revenue (about $170 kept) riding on it; landing in spam zeroes it.
- **Registered texting is cheaper and arrives.** About $20-$25 once and $2 a month for a sole proprietor, against blocked rebook nudges worth hundreds a month.
- **Marketing opt-in is an asset you build at checkout.** Moving opt-in from 30% to 60% of 650 active clients doubles the reach of every rebook nudge and last-minute-opening text. At 2 extra filled slots a week from "opening tomorrow at 2pm" texts, that is about $670 a month of revenue at $78, about $290 after groomer pay and other per-dog costs (unsourced estimate).
- **Avoiding one claim pays for everything.** A 400-person marketing text without consent carries a theoretical $200,000 exposure at $500 each. See [cost-of-getting-it-wrong](../../risks-and-compliance/cost-of-getting-it-wrong.md).
