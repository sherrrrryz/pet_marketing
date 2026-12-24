---
title: Compliance Tools and Vendors — What Software Does and Does Not Do for You
domain: marketing
type: legal-compliance
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [playbook.md, metrics.md, tcpa-sms-and-calls.md, can-spam.md, privacy-laws-by-state.md, copyright-and-image-rights.md, ../email-sms-marketing/tools-and-vendors.md, ../email-sms-marketing/deliverability-and-10dlc.md, ../marketing-automation-crm/booking-software-as-crm.md, ../reviews-reputation/tools-and-vendors.md, ../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md, website-privacy-cookies-and-session-replay.md, ../../04-ai/risks-and-compliance/ai-vendor-contract-checklist.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Compliance Tools and Vendors — What Software Does and Does Not Do for You

> **Not legal advice.** Vendor features and prices change; the few prices below are sourced and dated, everything else is described by category. No vendor makes you compliant. Verified 2026-12-24.

## The rule about vendors

Under CAN-SPAM, both the business whose product is promoted and the company that sends the message can be responsible ([FTC guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)); the same principle runs through TCPA and endorsement law. Software automates mechanics (STOP keywords, footers, timestamps). **Consent, content, audience and timing remain your decisions and your liability.** Read each vendor's terms: nearly all put responsibility for consent on the customer (general observation).

## What to require from each tool

### Texting platform (standalone or inside booking software)

| Must have | Why |
|---|---|
| Per-contact consent status with date, source and method, exportable | Proof of written consent |
| Separate handling of transactional and marketing messages | Different consent levels |
| Automatic STOP/UNSUBSCRIBE/CANCEL/END/QUIT handling and HELP reply | FCC opt-out rule and carrier requirements ([tcpa-sms-and-calls.md](tcpa-sms-and-calls.md)) |
| A way to opt someone out manually | Opt-outs by phone, email or in person |
| Quiet hours by **recipient** time zone | State calling-hour limits |
| Frequency caps | Florida and Oklahoma three-in-24-hours limits |
| Keyword opt-in with compliant auto-reply | Clean written consent |
| Completed carrier registration (10DLC brand and campaign, or toll-free verification) | Carriers block unregistered traffic ([../email-sms-marketing/deliverability-and-10dlc.md](../email-sms-marketing/deliverability-and-10dlc.md)) |
| Message log retention of 4+ years | The general federal limitation period, which applies to TCPA suits, is four years ([28 U.S.C. 1658](https://www.law.cornell.edu/uscode/text/28/1658)) |

Questions to ask a grooming booking-software vendor before turning on its "marketing texts" feature: Where is marketing consent stored separately from reminder consent? Does a client who books online see an unchecked marketing box? Can I export consent records if I leave? Does an opt-out block marketing but keep reminders? Platform comparison is in [../email-sms-marketing/tools-and-vendors.md](../email-sms-marketing/tools-and-vendors.md) and [../marketing-automation-crm/booking-software-as-crm.md](../marketing-automation-crm/booking-software-as-crm.md).

### Email platform

Automatic unsubscribe link and suppression list, required postal-address footer, permission-based list policy, authentication setup (SPF, DKIM, DMARC), and for Canadian contacts a consent-type field and expiry date. Mainstream tools (Mailchimp, Klaviyo, Constant Contact, Brevo and the email modules in grooming software) handle the footer and unsubscribe mechanics by default (general observation; confirm in your tool).

### Review request tool

- Sends the **same** request to every customer.
- Any "feedback first," "smart routing" or star-rating filter is switched **off** ([ftc-reviews-and-endorsements.md](ftc-reviews-and-endorsements.md)).
- No built-in incentive for reviews.
- Review requests by text go only to contacts with text consent.

### Booking, payments and memberships

- Online booking shows all-in prices and captures consent boxes with timestamps.
- Membership or subscription billing supports: terms shown at sign-up, separate recurring-charge consent, automatic confirmation, **self-serve cancel**, pause, scheduled renewal reminders and price-change notices.
- Gift card module allows "no expiry" and distinguishes promotional value.
- Card data stays with the payment processor; staff have individual logins.

### Website and privacy

- Privacy policy generators: Termly, iubenda, TermsFeed and similar. Third-party trackers list Termly with a free tier covering one policy and paid plans in the range of $10-$20 per site per month ([Capterra](https://www.capterra.com/p/165919/Termly/pricing/), [G2](https://www.g2.com/products/termly/pricing); figures are secondhand and differ between sources, so check Termly's own page). A generated policy is a draft: you must make it match what you actually do.
- Consent banner tools matter mainly for multi-location operators that reach state privacy thresholds ([privacy-laws-by-state.md](privacy-laws-by-state.md)).
- Accessibility overlays are not a compliance solution; see [../website-conversion-optimization/accessibility-ada.md](../website-conversion-optimization/accessibility-ada.md).

### Calling

- **National Do Not Call Registry** (for cold calls to non-customers): telemarketers must subscribe and scrub. The first five area codes are free; beyond that the fee for fiscal year 2027 (from October 1, 2026) is $85 per area code, capped at $23,425 for all area codes ([FTC announcement](https://www.ftc.gov/news-events/news/press-releases/2026/08/ftc-announces-2027-telemarketer-fees-access-national-do-not-call-registry); figures as reported by [ACA International](https://www.acainternational.org/news/ftc-releases-annual-national-do-not-call-registry-access-fees/)). A local groomer calling within one metro area fits inside the free tier.
- AI voice agents and voicemail-drop tools: treat as prerecorded/artificial voice requiring consent; see [AI calls and texts](../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md).

### Content

- Stock images: a paid or free library with a clear commercial license (keep the license record).
- Audio: TikTok's Commercial Music Library is free for business accounts ([TikTok](https://ads.tiktok.com/resources/help/article/how-to-use-the-commercial-music-library)); royalty-free music subscriptions cover other platforms.
- In-salon music: a business music service or performing-rights licenses.
- Giveaway apps (for random draws and entry forms): useful for record-keeping, but they do not write lawful rules for your state.

### Records

A shared drive folder is enough: form versions, monthly consent export, opt-out log, signed staff policies, releases, licenses, membership terms, audit notes ([metrics.md](metrics.md)).

## People, not software

| Who | When to use | Typical cost |
|---|---|---|
| Local business or advertising attorney | One-time review of consent forms, membership terms, gift card terms and giveaway rules; any demand letter | Hourly; a forms review is often 1-3 hours (unsourced estimate) |
| Insurance agent | Confirm coverage for advertising injury, TCPA, cyber/data breach, media liability | Part of annual renewal |
| Accountant | Gift card liability and unclaimed property, prize tax forms, sales tax on fees | Existing relationship |
| State attorney general consumer-protection site, state small-business development center | Free plain-language guidance on state rules | Free |
| Marketing agency or freelancer | Only with a contract that requires legal compliance, prohibits purchased lists and fake reviews, and makes them show consent sources ([../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md](../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md)) | Varies |

## Red flags in vendor pitches

- "We'll text your whole database to reactivate it" with no question about consent.
- "TCPA-compliant platform" used as a guarantee.
- Review tools advertising that they "intercept unhappy customers before they post."
- "Guaranteed 5-star reviews," "buy followers," "we post reviews for you."
- Lead lists or "pet owner data" for sale.
- AI calling tools that say consent is not needed because "it's just a voicemail."
- A marketing agency that wants to send from its own account with no access for you to consent and opt-out records.

## Primary sources worth bookmarking

- FCC rule text: [47 CFR 64.1200](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-B/part-64/subpart-L/section-64.1200)
- FTC CAN-SPAM guide: [ftc.gov](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- FTC review rule Q&A: [ftc.gov](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)
- FTC Endorsement Guides FAQ: [ftc.gov](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- Gift card rule: [12 CFR 1005.20](https://www.ecfr.gov/current/title-12/chapter-X/part-1005/subpart-A/section-1005.20)
- California hidden fees: [oag.ca.gov/hiddenfees](https://www.oag.ca.gov/hiddenfees)
- Copyright Claims Board: [ccb.gov](https://ccb.gov/about/)
- Canada: [CRTC CASL FAQ](https://crtc.gc.ca/eng/com500/faq500.htm)

## How a groomer makes money with this

- **Choose the texting and booking tools on consent features first.** A platform that stores marketing consent separately and handles opt-outs automatically is what lets you run rebooking and gap-filling texts every week without manual checking.
- **Turn off review filtering and incentives** in your review tool today; you keep the volume benefits of automation and drop the risk.
- **Enable self-serve cancel and pause** in membership billing: fewer chargebacks, and the pause option retains members who would otherwise leave.
- **Spend on one attorney review instead of compliance software.** For a single salon, the forms in [scripts-and-templates.md](scripts-and-templates.md) plus an hour or two of local review covers more risk than any monthly subscription.
- **Write compliance into every agency and freelancer agreement**, so a contractor's shortcut never becomes your liability.
