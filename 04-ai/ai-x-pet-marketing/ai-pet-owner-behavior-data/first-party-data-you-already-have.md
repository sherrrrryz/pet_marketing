---
title: First-party data you already have - twelve sources and what each one tells you
domain: ai
type: ai-pet-owner-behavior-data
angle: first-party-data-you-already-have
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, playbook.md, prompts-and-templates.md, public-data-sources.md, ../../data-and-integrations/_overview.md, ../../ai-x-marketing/ai-personalization-and-segmentation/_overview.md, ../../ai-x-marketing/predictive-analytics-and-churn/_overview.md, ../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md, ../../risks-and-compliance/_overview.md, ../../../02-pet-grooming/software-booking-systems/vendor-comparison.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/tracking-sources.md, ../../../01-marketing/marketing-analytics-attribution/how-did-you-hear.md, ../../../02-pet-grooming/customer-types-expectations/spend-and-frequency-data.md]
sourcing: mixed
last_updated: 2026-12-24
---

# First-party data you already have

"First-party data" means data your own business collected directly from its own clients. It beats every national survey for decisions about your shop, it is free, and competitors cannot buy it. Most grooming businesses hold twelve usable data sets and look at one or two.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The twelve sources

| # | Source | Where it lives | Question it answers | Effort to get |
|---|---|---|---|---|
| 1 | Client and pet list | Booking software export | How many active clients? Which breeds, sizes, ages? Which ZIP codes? | 5 min |
| 2 | Appointment history | Booking software export | Who is overdue? What is the real rebooking interval? Which days and slots sit empty? | 5 min |
| 3 | Sales / ticket lines | Booking software or POS | Average ticket, add-on attach rate, revenue per groomer per day | 5 min |
| 4 | "How did you hear" tag | Custom field (if you set one up) | Which source brings clients, and which brings clients who stay | Needs setup |
| 5 | No-show and cancellation log | Booking software | Who, which day, which lead time; deposit effect | 5 min |
| 6 | Phone log | Phone carrier, VoIP or AI receptionist dashboard | Missed calls by hour and day; calls per booking | 10 min |
| 7 | Google Business Profile Performance | Profile manager on Google | Search terms that showed you, calls, direction requests, website clicks, bookings | 5 min |
| 8 | Review text | Google, Yelp, Facebook | What clients praise and complain about, in their words | 15 min copy-paste |
| 9 | Text and DM threads | Business texting tool, Instagram, Facebook | The questions asked before booking; where enquiries die | 20 min |
| 10 | Website analytics | GA4 or site builder stats | Which pages are read, where visitors come from (including AI referrals), booking-page drop-off | 10 min |
| 11 | Email / SMS campaign results | Marketing tool | Which messages get replies and bookings | 5 min |
| 12 | Groom notes and photos | Client records | Coat condition trends, behaviour flags, style preferences | Slow; sample only |

On source 7: Google's help page lists searches (the terms used to find you, refreshed monthly), calls (taps on the call button, which can differ from calls received), direction requests, website clicks and bookings (only if bookings run through a connected provider), with about six months of history shown ([Google Business Profile Help](https://support.google.com/business/answer/9918094)). Six months is short: copy the numbers into a sheet each month or they are gone.

Export features vary by grooming software. Most major products export clients and appointments to CSV; whether sales lines, tags and notes export differs (unverified per vendor as of Dec 2026; check [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md) and [vendor comparison](../../../02-pet-grooming/software-booking-systems/vendor-comparison.md), or ask the vendor's support for "full CSV export of clients, pets, appointments and invoices").

## What "good" looks like: the minimum data sheet

One spreadsheet, one row per client, built from sources 1-5. Fifteen columns are enough.

| Column | Example | Source |
|---|---|---|
| client_id | 1047 | Software ID (not name) |
| zip | 75024 | Client record |
| how_heard | google_maps | Tag |
| first_visit_date | 2025-03-14 | Appointments |
| last_visit_date | 2026-10-02 | Appointments |
| next_booked_date | (blank) | Appointments |
| visits_last_12mo | 6 | Appointments |
| avg_days_between_visits | 52 | Calculated |
| spend_last_12mo | 510 | Sales |
| avg_ticket | 85 | Calculated |
| add_on_count_12mo | 3 | Sales |
| no_shows_12mo | 0 | Appointments |
| pet_breed | Goldendoodle | Pet record |
| pet_age_years | 3 | Pet record |
| preferred_contact | text | Client record |

An AI tool will build the calculated columns from raw exports; the prompt is in [prompts-and-templates.md](prompts-and-templates.md).

## Eight questions this sheet answers, with typical findings

Typical findings are unsourced estimates from trade experience; your sheet gives the real ones.

| Question | How to compute | Typical finding | Action |
|---|---|---|---|
| How many clients are overdue? | last_visit more than 1.5x their own average interval ago, nothing booked | 15-25% of the "active" list | Text those who agreed to marketing texts; call or email the rest, except anyone who opted out. See [ai-rebooking-and-winback](../ai-rebooking-and-winback/_overview.md) |
| Which source brings keepers? | Share of each how_heard group with 4+ visits in 12 months | Referral and vet sources retain best; deal-site and price-ad sources worst | Move effort to the retaining source |
| Where do clients live? | Count and revenue by ZIP | Two or three ZIPs produce over half the revenue | Target mailers, Nextdoor and route days there |
| Who are the top 20%? | Sort by spend_last_12mo | Top 20% of clients produce about half of revenue | Protect them: priority slots, standing appointments |
| What is my real interval? | Median avg_days_between_visits | 7-9 weeks when owners believe "every 6 weeks" | Pre-book at checkout; each week shaved adds visits |
| Which breeds dominate? | Count by breed group | Doodles and small drop-coats are often 40%+ of tickets | Write content and reviews around them |
| Who no-shows? | no_shows by client, by weekday, by lead time | A small group causes most no-shows | Deposits for repeaters only. See [no-shows-deposits](../../../02-pet-grooming/no-shows-deposits/) |
| Who never buys an add-on? | add_on_count = 0 with 4+ visits | Half the regulars | One specific offer by coat type. See [ai-upsell-and-add-on-recommendations](../ai-upsell-and-add-on-recommendations/_overview.md) |

### Worked example: the interval finding

3-groomer salon, 600 active clients, $75 average ticket. The export shows a median of 56 days between visits; the owner thought 42. Moving the median to 49 days through pre-booking at checkout changes visits per client per year from 6.5 to 7.4.

600 clients x 0.9 extra visits x $75 = $40,500 a year, about $3,400 a month on a $35k-a-month shop, if capacity exists. It will not all materialise (some owners will not shift, and capacity may be the constraint), so plan on a third of it: roughly $13,000 a year in sales, of which a commission salon keeps about $5,800. The finding cost one export and ten minutes.

## Using AI on this data: what works and what does not

| Task | Works well | Does not work |
|---|---|---|
| Cleaning (merging "Golden doodle", "goldendoodle", "GD") | Yes | |
| Building the fifteen-column sheet from raw exports | Yes, with a tool that runs code on an uploaded file (ChatGPT, Claude and Gemini all offer file analysis on paid plans as of Dec 2026; plan details unverified, check vendor sites) | Pasting 2,000 rows into a chat box and asking for sums: models miscount long pasted tables |
| Counting, cross-tabs, medians | Yes when the tool executes code; ask it to show the code or formula | Trusting arithmetic done "in its head" |
| Summarising 150 reviews into themes with counts | Yes | Expecting it to know which complaint costs you money |
| Finding themes in pre-booking questions from texts | Yes | |
| Predicting which individual client will leave | Weak at this scale. See [when data is too small](../../ai-x-marketing/predictive-analytics-and-churn/_overview.md) | Any "AI churn score" on 300 clients |
| Explaining why a number moved | Generates hypotheses only | Treating its explanation as a finding |

Rule: have the tool state the row count it read and reconcile one total (for example total revenue) against the figure in your software before believing anything else. If the totals differ, stop.

## Privacy rules before any data goes into an AI tool

Two-line summary; the detail is in [risks-and-compliance](../../risks-and-compliance/_overview.md). State privacy laws differ (California's CCPA has revenue and volume thresholds that most single shops fall under, but check your state), and your booking-software terms and your own privacy notice may limit what you can share with third parties.

Practical minimum:

1. **Remove names, phone numbers, emails, street addresses and card details** before upload. Keep client_id and ZIP. This costs nothing analytically.
2. **Use a paid or business plan with training on your data switched off**, and check the setting yourself (setting names and defaults vary by vendor and change; unverified as of Dec 2026).
3. **Never upload** vaccination certificates with owner details, signed waivers, or free-text notes that mention a client's health, finances or family.
4. Keep the raw export in one folder on one device, delete old copies, and do not email it.
5. Staff data (pay, performance) stays out entirely.

## Data you are probably not collecting and should

| Field | Why | How |
|---|---|---|
| How heard (with an AI option) | Source quality | Required dropdown on intake |
| Reason for leaving | Fixes churn causes | One-question text to lapsed clients who agreed to marketing texts |
| Missed calls | Quantifies lost bookings | Call log weekly; see [ai-receptionist-and-phone](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md) |
| Enquiries that did not book | Conversion rate | Tally sheet at the desk or CRM stage. See [lead tracking](../../../05-lead-conversion/general/lead-tracking-crm-pipeline/) |
| Quote given vs. price charged | Pricing accuracy | Note field at booking |
| Marketing consent date and method | Legal cover for texts | Checkbox with timestamp. See [TCPA file](../../risks-and-compliance/tcpa-and-ai-calls-texts.md) |

## How a groomer makes money with this

1. **Today (15 minutes):** export clients and appointments; count clients with no visit in 10+ weeks and nothing booked. Offer them an open slot: by text only if they agreed to marketing texts (10am-7pm, Monday to Saturday, with your business name and "Reply STOP to opt out"), otherwise by email or a call you make yourself. Ask "Any change in health, or any bite, since last time?" and confirm once they answer. Just before sending, take out anyone who opted out, has an open complaint, or whose pet has died. On a 600-client salon, 20% overdue is 120 clients; a 15% response at $75 is 18 bookings, $1,350 in sales, about $580 kept.
2. **This week:** add the how-heard dropdown and the consent checkbox to intake.
3. **This month:** build the fifteen-column sheet with an AI tool using the prompt in [prompts-and-templates.md](prompts-and-templates.md); answer the eight questions.
4. **Monthly:** copy Google Business Profile numbers and the missed-call count into the sheet before they roll off.
5. **Quarterly:** run [playbook.md](playbook.md).
