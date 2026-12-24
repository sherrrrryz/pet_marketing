---
title: Lapsed Customer Reactivation — Tools and Vendors
domain: marketing
type: lapsed-customer-reactivation
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [win-back-sequences.md, lapsed-segmentation.md, ../marketing-automation-crm/booking-software-as-crm.md, ../marketing-automation-crm/integrations-and-zapier.md, ../email-sms-marketing/deliverability-and-10dlc.md, ../email-sms-marketing/core-automated-flows.md, ../direct-mail-offline/eddm-and-postcards.md, ../../02-pet-grooming/, ../../03-pet-marketing/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and Vendors

Win-back needs four capabilities: **find** the lapsed clients, **message** them, **answer** replies, and **count** who came back. Most shops already own the first two inside their booking software. Buy nothing until you have run one campaign with what you have.

Prices below were seen in late 2026 and change often; check the linked page. Vendor-by-vendor grooming software comparisons belong to [`../../02-pet-grooming/`](../../02-pet-grooming/) (software-booking-systems) and [`../../03-pet-marketing/`](../../03-pet-marketing/) (grooming-marketing-software-stack); this file covers only what matters for reactivation.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Feature checklist for win-back

Score your current system. Each "no" has a manual workaround in the right-hand column.

| Capability | Why it matters | Workaround if missing |
|---|---|---|
| Per-pet expected frequency field | Segment by interval, not flat days | Spreadsheet column |
| Lapsed / overdue client report filtered by "no future appointment" | The list itself | Export and filter by last visit date |
| Bulk or filtered two-way texting from a registered business number | First-touch channel | Text by hand from a business line in batches |
| Automated message triggered by days since last visit, with exit on booking | Always-on Sequence A | Weekly saved filter + template |
| Marketing-consent flag separate from reminder consent | Legal hygiene | Custom field or tag |
| Automatic STOP handling and opt-out list | Legal hygiene | Do not text in bulk without it |
| Client tags / groups | Reason codes, `Reactivated`, `do-not-rebook`, deceased. Test that "deceased" really stops every message ([what vendors say](../../05-lead-conversion/pet-industry-specifics/pet-loss-and-sensitive-replies/list-hygiene.md)) | Notes field with a fixed keyword |
| Single-use offer codes or client-level credits | Offer guardrails | Note on the client record |
| Export to CSV | Everything else | Ask the vendor; you own your data |

## Grooming and appointment software

| Tool | What it does for win-back | Price signal | Source |
|---|---|---|---|
| MoeGo | Clients who pass their set grooming frequency without booking are flagged on a Lapsed Clients list; rebook reminders can be re-sent from that list (the lapsed follow-up is manual, not automatic, per its help page) | Basic $49/month, Growth $99, Ultimate $159 (per location or van); enterprise custom | [MoeGo help](https://wiki.moego.pet/rebook-reminder), [MoeGo pricing](https://www.moego.pet/pricing) |
| Groomsoft | Two-way texting and bulk messaging that reviewers use for "time for an appointment" notices | See vendor | [Capterra listing](https://www.capterra.com/p/129785/Groomsoft/) |
| DaySmart Pet | Documented automation centers on appointment reminders (1-7 days before); no lapsed report was found in this research | See vendor | [Capterra listing](https://www.capterra.com/p/93413/123Pet-Software/) |
| MyTime (general appointment platform) | A Lapsed Client Report: clients with no appointment for a chosen period and none upcoming | See vendor | [MyTime help](https://help.mytime.com/support/solutions/articles/31000174633) |
| Zenoti (salon/spa enterprise) | Automated lost-guest campaigns; the source of most published salon win-back case numbers | Enterprise pricing | [Zenoti](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients) |

Gingr, PetLinx, Pawfinity and Square Appointments were not verified for lapsed-client features in this research; absence here is not evidence they lack them. Ask any vendor three questions: *Can I filter clients by days since last visit with no future booking? Can I trigger a message on that condition and stop it when they book? Can I separate marketing consent from reminder consent?*

## Spreadsheet (free, always works)

Google Sheets or Excel with the formulas in [`lapsed-list-spreadsheet-method.md`](lapsed-list-spreadsheet-method.md). It is the fallback for segmentation, the tracker for the campaign and the only tool needed below about 300 clients.

## Texting

- **Built into booking software:** simplest; messages thread with the client record and opt-outs sync. Check per-message charges or monthly caps on your plan.
- **Standalone business texting or SMS API:** list price on a major API is about $0.008 per 160-character segment plus per-carrier fees of roughly $0.003-$0.005, and US local-number (10DLC) senders pay registration fees on top ([Twilio](https://www.twilio.com/en-us/sms/pricing/us), [Bandwidth carrier fee table](https://www.bandwidth.com/support/en/articles/12823178)). Small-business texting apps resell this with an inbox and a monthly fee.
- **Personal phone:** acceptable for a handful of individually typed messages to clients who gave written consent; log any opt-out yourself; not for bulk sends — there is no opt-out handling, no record, and carriers filter unregistered bulk traffic. Registration and deliverability are covered in [`../email-sms-marketing/deliverability-and-10dlc.md`](../email-sms-marketing/deliverability-and-10dlc.md).

## Email

Any mainstream email platform can run a three-email win-back flow with a "has booked" exit if booking data syncs or you upload lists monthly. What to check:

- A segment or trigger based on a date field ("last visit") — or the ability to import tagged lists.
- Automatic unsubscribe handling and your postal address in the footer ([FTC CAN-SPAM guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- A sunset setting to stop mailing people who never open; Klaviyo's own guidance is one win-back series, then suppress the non-responders ([Klaviyo](https://www.klaviyo.com/uk/composer/how-to-improve-email-open-rates)).

Platform selection and pricing are in [`../email-sms-marketing/_overview.md`](../email-sms-marketing/_overview.md).

## Postcards and notes

| Option | Cost | Best for | Source |
|---|---|---|---|
| Hand-addressed card + stamp | $0.65 postcard stamp or $0.82 letter stamp (from July 12, 2026) + card | Under 50 pieces; top clients | [USPS](https://about.usps.com/newsroom/national-releases/2026/0409-usps-recommends-new-prices-for-july.htm) |
| Print-and-mail API / web tool | 4x6 First-Class postcard $0.902 all-in on a no-monthly-fee plan | 50-2,000 personalized pieces from a CSV | [PostGrid](https://www.postgrid.com/pricing-print-mail/) |
| Handwritten-style automated cards | $0.59 per 4x6 First-Class at the $499/month tier; pay-as-you-go tiers cost more per card | Multi-location, monthly automated drops | [Thanks.io](https://thanks.io/enterprise-pricing/) |

Win-back mail goes to named addresses, so it is not EDDM (which blankets routes); see [`../direct-mail-offline/eddm-and-postcards.md`](../direct-mail-offline/eddm-and-postcards.md) for mail mechanics.

## Phone

A business line with call logging is enough. Dial manually. Keep an internal do-not-call list, and follow the time limits in the [phone guide](phone-win-back-call-guide.md): 18 months federally ([FTC](https://ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0)).

## Glue and AI

- **Automation connectors** (Zapier, Make and similar) can push "last visit > N days" lists from a booking system that has an API or scheduled export into an SMS or email tool. See [`../marketing-automation-crm/integrations-and-zapier.md`](../marketing-automation-crm/integrations-and-zapier.md).
- **AI assistants** can segment an exported CSV, draft personalized first lines per dog, and classify replies by reason. Remove unnecessary personal data first and have a human approve every outbound message. See the rebooking/win-back and churn-prediction types under [`../../04-ai/`](../../04-ai/).

## Recommended stacks

| Business | Stack | Added monthly cost |
|---|---|---|
| Home-based solo, under 200 clients | Booking app export + spreadsheet + individually typed texts + stamps | About $0 plus stamps |
| Mobile, 1-2 vans | Grooming software lapsed list + its two-way texting + handwritten notes for top 10 | Usually included in the plan |
| Single salon | Grooming software lapsed list and automated overdue message + email platform flow + print-and-mail postcards monthly | Postcards: ~20-40 a month ≈ $17-$35 |
| Multi-location | Central CRM or enterprise platform with triggered flows, per-location dashboards, automated postcard drops, holdout groups | Varies; negotiate |

## How a groomer makes money with this

- Open your current software today and look for three things: a frequency field, a lapsed or "no future appointment" report, and filtered texting. If all three exist, plus a marketing-consent flag and automatic STOP handling, you can launch without spending anything. Text only clients with written marketing consent.
- If the lapsed report exists but nothing is automatic, put the weekly review in the calendar; a manual list worked every Monday beats an automation you never configure.
- Spend on postcards before spending on new software: at under a dollar each, a monthly drop to 30 at-risk clients is a small, measurable test.
- When you next evaluate booking software, make "trigger a message N days after last visit with exit on booking" a must-have. It is the feature that turns win-back from a project into a system.
