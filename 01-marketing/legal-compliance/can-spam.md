---
title: CAN-SPAM and State Email Rules
domain: marketing
type: legal-compliance
angle: can-spam
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [tcpa-sms-and-calls.md, canada-casl.md, scripts-and-templates.md, ../email-sms-marketing/email-newsletter.md, ../email-sms-marketing/list-building-and-consent.md, ../email-sms-marketing/deliverability-and-10dlc.md, ../lapsed-customer-reactivation/win-back-sequences.md]
sourcing: mixed
last_updated: 2026-12-24
---

# CAN-SPAM and State Email Rules

> **Not legal advice.** Checked 2026-12-24 against the FTC's compliance guide and the Washington sources linked below. Check your state.

## How email differs from text

US federal email law is opt-out, not opt-in. You may email a customer marketing messages without prior consent, as long as every message follows the CAN-SPAM rules and you stop when asked. That makes email the legally safest channel for reaching older client records that never gave text consent. (Canada is the opposite: see [canada-casl.md](canada-casl.md).)

## The federal requirements

From the [FTC's CAN-SPAM compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business):

1. **No false or misleading header information.** "From," "Reply-To" and the sending domain must identify your business.
2. **No deceptive subject lines.** The subject must reflect the content.
3. **Identify the message as an ad** in a clear way. There is flexibility in how; a promotional email that looks like a promotion from your salon generally does this, but do not disguise an offer as a personal note.
4. **Include a valid physical postal address.** A street address, a P.O. box registered with USPS, or a private mailbox at a registered commercial mail receiving agency all qualify. Home-based groomers: use a P.O. box or mailbox service so your home address is not in every email.
5. **Tell recipients how to opt out**, clearly, in every message.
6. **Honor opt-outs promptly**: within 10 business days, with the opt-out mechanism working for at least 30 days after the send. You cannot charge a fee, ask for anything beyond an email address, or make the person do more than send a reply or visit a single page.
7. **Monitor what others do for you.** If an agency, freelancer or software sends on your behalf, you are both responsible.

Each separate non-compliant email can draw a penalty of up to $53,088 (same FTC guide). Enforcement is by the FTC and state attorneys general; consumers cannot sue under CAN-SPAM itself.

## Transactional vs commercial email

A message whose primary purpose is to complete or confirm a transaction or relationship the person already agreed to (booking confirmation, receipt, vaccine-record request, membership billing notice) is "transactional or relationship" content. It is exempt from most of the list above but still may not have false routing information. If you add an offer, the **primary purpose** test applies: the subject line and what appears first decide it. Keep the transactional content first and the subject line about the transaction, or just treat the email as commercial and include the footer.

| Email | Category | Needs unsubscribe + address? |
|---|---|---|
| Appointment confirmation | Transactional | No (fine to include) |
| Receipt with "book your next visit" button at the bottom | Transactional if the receipt leads and the subject says receipt | No, but safer to include |
| Monthly newsletter with a holiday booking push | Commercial | Yes |
| "We miss Bella" win-back with an offer | Commercial | Yes |
| Review request | Arguably relationship; treat as commercial | Yes |

Simplest policy: use one email template with the footer on everything, so nobody has to classify.

## State law that adds risk: Washington

Washington's Commercial Electronic Mail Act (RCW 19.190) prohibits false or misleading information in the **subject line** of a commercial email sent to a Washington resident, and lets recipients sue. After a 2025 Washington Supreme Court decision (Brown v. Old Navy) read that broadly, more than 100 suits were filed in the following 12 months, mostly over urgency claims such as a "last day" sale that was later extended ([Morgan Lewis](https://www.morganlewis.com/pubs/2026/06/washington-legislature-narrows-state-anti-spam-law-after-retail-litigation-surge)). The legislature responded: for suits filed on or after June 11, 2026, statutory damages are $100 per message or actual damages, down from $500, and a knowledge element was added for email claims ([Cooley](https://www.cooley.com/news/insight/2026/2026-06-09-washingtons-cema-amendments-take-effect-june-11-what-consumer-facing-companies-should-know)). Legislators have indicated they may revisit the law again.

The lesson applies everywhere, because a deceptive subject line also violates CAN-SPAM and the FTC Act: **subject lines must be literally true.** "Last chance" must be the last chance. "50% off" must be available to the person reading it. "Re:" must be a reply.

California also has an anti-spam statute (Business and Professions Code 17529.5) that reaches false or misleading headers and subject lines. Recipients can sue for actual damages plus $1,000 per email, up to $1 million per incident, reduced to at most $100 per email if you had practices reasonably designed to prevent violations ([17529.5](https://california.public.law/codes/ca_bus_and_prof_code_section_17529.5)).

## Things CAN-SPAM does not require but your email provider does

- Permission-based lists. Mailchimp, Klaviyo, Constant Contact and similar tools prohibit purchased or scraped lists in their terms of use (unsourced generalization; read your provider's acceptable-use policy).
- Sender authentication and one-click unsubscribe headers for bulk mail, required by Gmail and Yahoo since 2024. See [../email-sms-marketing/deliverability-and-10dlc.md](../email-sms-marketing/deliverability-and-10dlc.md).

## Pre-send checklist (60 seconds)

- [ ] From name is the salon name clients know
- [ ] Subject line is true and matches the body
- [ ] Any deadline in the subject is real and will not be extended
- [ ] Unsubscribe link works (click it on a test send)
- [ ] Postal address is in the footer
- [ ] List excludes everyone who unsubscribed, including people who asked by phone or in person
- [ ] No Canadian addresses without CASL-level consent

## Email addresses and text consent are separate

Unsubscribing from email does not opt someone out of texts, and a text STOP does not unsubscribe them from email, unless they say so. But if a client says "stop contacting me," stop both.

## How a groomer makes money with this

- **Email the clients you cannot text.** US clients with no written text consent can still legally receive win-back and rebooking emails, unless they opted out. Canadian contacts need consent. On a 1,500-record database where only 500 have text consent, email reaches the other 1,000. If a win-back email brings back even 2% of 400 lapsed clients at $85 a groom (unsourced estimates), that is 8 visits, about $680, from one free send, before counting repeat visits.
- **Use email to collect text consent.** Send a compliant email with a link to a form where the client opts in to texts. This is the clean way to grow the text list.
- **Protect deliverability.** Honoring unsubscribes the same day and using true subject lines keeps complaint rates down, which keeps your reminders and offers out of spam.
- **Set the footer once** in your email tool (business name, mailing address, unsubscribe link) and every campaign after that is covered. Footer text is in [scripts-and-templates.md](scripts-and-templates.md).
