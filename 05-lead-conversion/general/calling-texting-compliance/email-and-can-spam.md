---
title: Emailing Leads Under CAN-SPAM
domain: lead-conversion
layer: general
type: calling-texting-compliance
angle: email-and-can-spam
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, consent-language-templates.md, canada-casl.md, state-laws.md, lead-data-privacy-and-retention.md, ../../../01-marketing/legal-compliance/can-spam.md]
builds_on: []
sourcing: web-researched
last_updated: 2026-12-24
---

# Emailing Leads Under CAN-SPAM

Not legal advice. This file covers email to people who inquired and have not booked. The general law and penalties are covered in the [01-marketing CAN-SPAM file](../../../01-marketing/legal-compliance/can-spam.md).

## Why email matters for leads

In the US you do not need permission before sending a commercial email. You need honest headers and a working way out. That makes email the low-risk channel for an old lead who never agreed to marketing texts. Canada is different: see [canada-casl.md](canada-casl.md).

## Which of your lead emails are "commercial"

CAN-SPAM treats a message by its primary purpose. Transactional or relationship messages are not "commercial" ([15 U.S.C. § 7702](https://www.law.cornell.edu/uscode/text/15/7702)). If a message mixes both, it stays transactional only if the subject line would not read as an ad and the transactional content comes at the beginning ([16 CFR 316.3](https://www.law.cornell.edu/cfr/text/16/316.3)).

| Email | Likely treatment |
|---|---|
| Answer to a quote request | Not commercial in practice if it only answers the question; if it pushes offers, treat as commercial |
| Booking confirmation, reminder, intake form | Transactional |
| Confirmation with a small add-on note below the details | Transactional if the order and subject line pass the test above |
| "You asked about a groom last week, want Thursday?" | Treat as commercial: add the footer |
| Newsletter, openings blast, discount | Commercial |

The middle rows are judgment calls (unsourced estimate of risk). The footer costs nothing, so add it whenever in doubt.

## The duties for commercial email

From [15 U.S.C. § 7704](https://www.law.cornell.edu/uscode/text/15/7704):

1. No false or misleading "From", routing or header information.
2. No subject line likely to mislead about the content.
3. A clear way to opt out by return email or an internet link, working for at least 30 days after the send.
4. Stop within **10 business days** of an opt-out.
5. Do not sell or pass on the address after an opt-out.
6. Identify the message as an ad (not needed if the person gave prior affirmative consent), show the opt-out notice, and give a valid physical postal address.

You may not charge a fee or demand more than an email address to opt out ([16 CFR 316.5](https://www.law.cornell.edu/cfr/text/16/316.5)). Penalties are per email; the FTC figure is up to $53,088 ([FTC guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business); [2025 adjustment](https://www.govinfo.gov/content/pkg/FR-2025-01-17/html/2025-01361.htm)).

Washington adds its own rule: no commercial email to a resident with a false or misleading subject line, or with disguised origin information ([RCW 19.190.020](https://app.leg.wa.gov/RCW/default.aspx?cite=19.190.020)).

## Footer to paste

> You're getting this because you asked [Business Name] about grooming on [date].
> [Business Name], [street address or registered mailbox], [City, ST ZIP]
> Don't want these? [Unsubscribe link] or reply "unsubscribe".

Home-based groomers who do not want to publish a home address can use a registered commercial mailbox or a PO box registered with the postal service (the FTC guide linked above allows both).

## A three-email sequence for a lead who did not book

For leads who left an email address and no mobile. For anyone else, an email takes the place of one text nudge in the [grooming track](../follow-up-cadences/cadence-playbook.md); do not run both. Put the footer above on all three. In Canada, send only with [consent](canada-casl.md). Send between 10 a.m. and 7 p.m., Monday to Saturday.

| Day | Subject (honest) | Body |
|---|---|---|
| 1 | Your quote for [Dog] | "Hi [First], here is what we discussed: [service], about $[low]–$[high]. To book, reply with [Dog]'s age, any health problems or bites, and whether vaccines are current. If your pet is hurt or unwell, please call your vet instead. If that's all clear, I'll send you two times." |
| 5 | Still looking for a groomer for [Dog]? | "A quick note on what the first visit includes: [3 bullets]. Want a time? Reply with [Dog]'s age, any health problems or bites, and whether vaccines are current." |
| 35–45 | [Dog] is probably due | "We have [n] openings before [date]. If your plans changed, unsubscribe below and I will stop." |

Only promise openings you have. Name a time only once the owner has answered your questions on bites, health, age and vaccines; until then, ask those instead.

## Sending so it arrives

Gmail requires every sender to authenticate mail (SPF or DKIM), use TLS and keep spam rates under 0.3%; more duties apply above 5,000 messages a day ([Google sender guidelines](https://support.google.com/a/answer/81126?hl=en)). Practical steps:

- Send from your own domain through an email tool, not a personal mailbox with 200 names in BCC.
- Turn on the tool's authentication setup and unsubscribe link.
- Do not buy lists.
- Keep one suppression list across your booking software and email tool.

## Weekly check (10 minutes)

| Check | Pass |
|---|---|
| Unsubscribes processed | All within 10 business days (same day is easier) |
| Unsubscribed addresses in the next send | Zero |
| Footer and address present | Every commercial email |
| Subject lines match content | Yes |

## How a groomer makes money with this

- Example (all inputs unsourced estimates): 120 unbooked leads a year with email addresses, 6% book from the three-email sequence. That is about 7 bookings and, at $322 each ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)), about $2,320 in first-year revenue for one afternoon of setup.
- Ask for email on the quote form. In the US it is the channel you can still use when a lead did not tick the text-offers box.
- A clean suppression list protects your domain, which protects your reminder emails and therefore your show rate.
