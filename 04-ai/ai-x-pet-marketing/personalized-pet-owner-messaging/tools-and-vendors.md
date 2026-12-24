---
title: Tools and vendors for personalized pet-owner messaging (as of Dec 2026)
domain: ai
type: personalized-pet-owner-messaging
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, playbook.md, pet-profile-data-model.md, seasonal-and-weather-triggers.md, ../../tools-landscape/_overview.md, ../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md, ../../ai-x-marketing/ai-crm-and-marketing-automation/_overview.md, ../../build-vs-buy/_overview.md, ../../data-and-integrations/_overview.md, ../../../01-marketing/email-sms-marketing/tools-and-vendors.md, ../../../03-pet-marketing/reminders-email-sms-winback/tools-and-vendors.md, ../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and vendors (as of Dec 2026)

This file answers one narrow question: what do you need to send pet-personalized messages, and what does it cost? Feature truth for grooming platforms lives in [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md); all other vendor and price truth lives in [tools-landscape](../../tools-landscape/_overview.md). Prices below came from search-result summaries of vendor and aggregator pages in December 2026. Aggregators disagreed with each other in several cases, so treat every price as "check the vendor site before buying".

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The stack has four layers

| Layer | Job | What most shops already have |
|---|---|---|
| 1. System of record | Holds pets, visits, consent | Grooming software |
| 2. Sender | Sends texts and emails with merge fields | Grooming software's messaging, or an email/SMS tool |
| 3. Writer | Drafts and checks templates | A general AI assistant |
| 4. Glue | Moves data and fires triggers the software cannot | A spreadsheet; optionally Zapier, Make or n8n |

Most independents need layers 1 to 3 only. Layer 4 is for weather triggers and for shops whose software lacks custom fields or segments.

## Layer 1 and 2: grooming software

What to check in your own platform, in order of importance:

| Capability | Why it matters | How to test in 5 minutes |
|---|---|---|
| Pet-level merge fields in messages (pet name, breed) | Without these there is no personalization | Create a test template and preview it |
| Filter or segment clients by breed, tag or custom field | Coat-group sends | Try to list all pets tagged "double-heavy" |
| Custom fields or tags on the pet record | Stores coat_group, interval, tone | Add a tag to one pet |
| Birthday automation | Birthday trigger | Look in automated messages |
| Separate opt-in status for marketing vs reminders | Compliance | Look at one client's communication settings |
| Bulk text and bulk email to a filtered list | Seasonal sends | Send to a segment of one (yourself) |
| CSV export of pets and appointments | Cleanup, spreadsheets, glue | Export |
| API or Zapier connection | Automated triggers | Search the help center |

What research confirmed, and what it did not:

| Platform | Confirmed from search results | Not confirmed |
|---|---|---|
| **MoeGo** | "Pet Birthday Reminder" is listed among its auto-message types; the Ultimate plan includes unlimited auto-messages while two-way messages count against an SMS quota ([MoeGo help](https://help.moego.pet/en/articles/11116722-mia-auto-message-vs-2-way-message)). Mobile plans are $49, $99 and $159 a month per van, salon plans $79, $149 and $239 per location ([MoeGo pricing](https://www.moego.pet/pricing); [pricing file](../../ai-x-pet-grooming/grooming-software-ai-features/pricing-and-ai-add-on-costs.md)) | The birthday message is on Ultimate ([MoeGo deep dive](../../ai-x-pet-grooming/grooming-software-ai-features/moego-deep-dive.md)). Not confirmed: whether it can send in advance or carry an offer; segmenting by custom field (unverified, check vendor site) |
| **Gingr** | Pet birthday tracking is on its feature list ([Capterra](https://www.capterra.com/p/136469/Gingr/), site refused our check). The Spa plan is $109 a month, $100 billed annually ([pricing](https://www.gingrapp.com/pricing); [pricing file](../../ai-x-pet-grooming/grooming-software-ai-features/pricing-and-ai-add-on-costs.md)) | Whether a birthday triggers an automated message |
| **DaySmart Pet** (formerly 123Pet) | G2 lists a Basic plan at $29 a month with 5,000 emails included and marketing automation for email and text ([G2](https://www.g2.com/compare/daysmart-pet-vs-gingr)); pet birthday tracking is a listed feature ([SourceForge](https://www.sourceforge.net/software/product/123Pet-Software)) | Birthday automation; segment depth |
| **Pawfinity** | Pet birthday tracking and automated appointment reminders by text or email are listed ([Capterra](https://capterra.com/p/142461/Pawfinity/), site refused our check). $65 to $115 a month ([pricing file](../../ai-x-pet-grooming/grooming-software-ai-features/pricing-and-ai-add-on-costs.md)) | Birthday-triggered messages |
| Others (Groomer.io, PetLinx, Groomsoft and more) | Features and prices are in [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md) | Birthday triggers and pet-field filters: ask the vendor |

"Birthday tracking" in a feature list often means only that the date is stored and shown on a report. Ask the vendor two direct questions before relying on it: "Can a message send automatically N days before a pet's birthday?" and "Can I filter clients by a custom pet field and text that list?"

## Layer 2 alternative: a separate email/SMS tool

Use one only if the grooming software cannot segment or its email is too limited. The cost is a second system and a list to keep in sync, which is how deceased pets end up getting birthday emails. Copy opt-outs, wrong numbers and pet status across the same day and again just before every send. If you do add one:

| Tool | Entry price from search results | Fit |
|---|---|---|
| **Mailchimp** | Essentials about $13 a month and Standard about $20 a month for 500 contacts, per third-party pricing roundups; the free plan was cut to 250 contacts in January 2026 ([Moosend](https://moosend.com/blog/mailchimp-pricing/); [EmailVendorSelection](https://www.emailvendorselection.com/mailchimp-pricing/)) | Email newsletters and date-based automations. Whether birthday automation sits in Essentials or Standard was not confirmed |
| **Klaviyo** | At 500 active profiles, Email is $20 a month and Marketing $25; free up to 250 profiles. Email includes $5 of mobile messages a month; more texting costs extra ([Klaviyo pricing](https://www.klaviyo.com/pricing)) | Strong segmentation and flows; built for e-commerce, so more than a single shop needs |
| **Twilio** (raw SMS) | $0.0083 per text segment sent or received on a US long code, plus carrier fees and 10DLC registration fees ([Twilio](https://www.twilio.com/en-us/sms/pricing/us)) | Only if someone technical is building a custom flow |
| All-in-one SMB CRMs (GoHighLevel, Podium, Birdeye, Keap) | Not priced here | See [ai-crm-and-marketing-automation](../../ai-x-marketing/ai-crm-and-marketing-automation/_overview.md) |

Any business texting from a standard 10-digit number must register its brand and campaign with the carriers (10DLC). A grooming platform usually handles this for you; a separate tool makes it your job. See [deliverability-and-10dlc.md](../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md).

## Layer 3: the writer

| Tool | Price | Use |
|---|---|---|
| ChatGPT Plus, Claude Pro, Google AI Pro | About $20 a month each as of November 2026 ([Notebookcheck](https://www.notebookcheck.net/What-AI-subscriptions-cost-in-2026-and-which-one-is-worth-it.1341432.0.html)); free tiers exist with lower limits | Voice card, template variants, QA, CSV cleanup. One subscription is enough. Any of the three does this job well |
| AI writing built into the grooming or email platform | Bundled, varies | Convenient for one-off replies; usually cannot hold your voice card or approved-facts list (unverified, varies by vendor) |

For the template work in this folder, a general assistant with your voice card pasted in beats built-in "AI rewrite" buttons, because you control the facts and the tone. Before uploading any client data, check the assistant's data settings and remove contact details: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## Layer 4: glue

| Tool | Price from search results | Use here |
|---|---|---|
| Google Sheets | Free | The six-column pet sheet, monthly birthday filter, holiday date math |
| **Zapier** | Professional from $19.99 a month billed annually with 750 tasks ([Zapier](https://zapier.com/pricing)) | Weather trigger via its built-in weather app ([Zapier](https://zapier.com/apps/weather/integrations)); sheet-to-text flows, which must check consent, STOP and that the pet is alive on every run |
| **Make** | Core $11 a month for 10,000 credits, probably the annual rate (about $16 month to month, my calculation) ([Make](https://www.make.com/pricing)) | Same jobs, cheaper, steeper learning curve |
| **OpenWeather** | 1,000 free One Call API calls a day ([OpenWeather](https://openweathermap.org/price)) | Forecast data for Make or n8n |
| n8n | Not priced here | Self-hosted option for the technical |

The limiting factor is rarely the glue tool. It is whether the grooming platform lets data out (export, API) and back in (tags, custom fields). Recipes: [no-code-workflows](../../no-code-workflows/setup-and-tools.md). Integration detail: [data-and-integrations](../../data-and-integrations/_overview.md).

## Three stacks by budget

| Stack | Who | Parts | Added monthly cost |
|---|---|---|---|
| **A. Free** | Home-based solo, about 180 pets | Existing grooming software or phone; Google Sheet; free tier of an AI assistant | $0 |
| **B. Standard** | Salon or mobile, 200 to 1,500 pets | Grooming software with tags and bulk messaging; one $20 AI subscription | About $20, plus any per-text charges your platform applies |
| **C. Automated** | Salon wanting weather triggers; multi-location | B plus Zapier or Make and a sheet as the trigger layer | About $31 to $50 |

Texting volume is small. A 900-pet salon running everything in this folder sends roughly 250 to 350 marketing texts a month (unsourced estimate). At raw carrier-level rates near one cent a segment that is a few dollars; platforms that meter texts charge more, so check your plan's included quota.

## Buy, build or skip

- **Skip** standalone "AI personalization engines" and customer-data platforms. They are built for lists of tens of thousands.
- **Skip** paying for a second sender if your grooming software can filter by tag and merge the pet name.
- **Consider switching grooming software** only if it cannot do pet merge fields and tag-based lists at all. That is a bigger decision than this project: [build-vs-buy](../../build-vs-buy/_overview.md).
- **Do not build** a custom app. A spreadsheet plus the platform's bulk send covers the gap.

## Vendor questions to copy and send

```
1. Can automated messages include the pet's name and breed as merge fields?
2. Can I add custom fields or tags to a pet (for example "coat group") and filter clients by them?
3. Can a message be sent automatically N days before a pet's birthday? Can it include an offer?
4. Do you store marketing-text consent separately from appointment-reminder consent, with a date?
5. If a client replies STOP to a marketing text, do reminders continue? Can I see opt-out status per client?
6. Can I mark a pet as deceased so it is excluded from all automations?
7. Is there an export of pets and appointment history? An API or Zapier/Make connection?
8. How many texts are included in my plan and what does each extra one cost?
9. Do you handle 10DLC registration for my number?
10. Does any AI feature use my client data to train models, and can I turn that off?
```

## How a groomer makes money with this

- Spend 15 minutes running the capability test table against your current software before buying anything.
- Send the ten vendor questions to your platform's support today; the answers decide whether you need a spreadsheet workaround.
- Start with stack A or B. Add automation only after two manual seasonal sends, to clients who agreed to marketing texts and have not opted out, have paid for themselves. Take out pets that have died, and ask about any change in health or any bite before you confirm a time.
- Keep one system of record. If you must add a second sender, sync opt-outs and pet status both ways the same day and before every send.
- Budget about $20 to $45 a month. Against the revenue in [revenue-impact.md](revenue-impact.md) the tools are not the cost that matters; staff attention is.
