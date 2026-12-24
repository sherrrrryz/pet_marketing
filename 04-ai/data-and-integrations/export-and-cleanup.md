---
title: Exporting and cleaning your grooming data for AI use (steps by platform, Dec 2026)
domain: ai
type: data-and-integrations
angle: export-and-cleanup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, data-you-need-to-capture.md, grooming-software-apis-and-integrations.md, prompts-and-templates.md, backups-and-security.md, playbook.md, ../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md, ../no-code-workflows/rebooking-reminder.md, ../foundations/privacy-basics.md, ../../01-marketing/marketing-automation-crm/data-hygiene-and-fields.md, ../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md, ../../06-skills/analytics-and-reporting/anthropic--xlsx.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Export and cleanup

An export is a file (CSV, Excel or XML) holding your clients, pets and appointments. It works on every platform that offers one, usually costs nothing, and gives an AI assistant what it needs to answer "who is overdue, who is slipping, what is underpriced". This file covers getting the file, cleaning it, and keeping a monthly habit. Moving the data to a different platform is a separate job covered in [switching and data export](../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: get the three files

You want three tables. Some platforms give them separately, some as one backup.

| Table | Must include | Date range |
|---|---|---|
| Clients | Client ID, name, mobile, email, address/ZIP, consents, created date, lead source | All, including inactive |
| Pets | Pet ID, client ID, name, breed, weight, birthday, notes, rebook interval | All |
| Appointments | Date, client ID, pet ID, service, add-ons, groomer, status, amount paid | Last 24 months plus all future |

### Where the export button is

Verified items carry a source. Everything else is marked; menus move, so search your platform's help center for "export" if a path below is wrong.

| Platform | Self-serve export | Path or method | Source / status |
|---|---|---|---|
| DaySmart Pet / 123Pet | Yes, full backup as one XML file | More > Settings > Support > Download Backup | [DaySmart Pet help](https://help.daysmartpet.com/en/articles/9302080-data-retrieval-request-form) |
| Gingr | Yes, per report | Tick "Export to Excel?" before Generate Report | [Gingr support](https://support.gingrapp.com/hc/en-us/articles/29291109104397) (listing read, not full article) |
| Time To Pet | Yes, CSV | Client list > Export Client Data / Export Pet Data | [Time To Pet help](https://help.timetopet.com/article/350-exporting-data) |
| Fresha | Yes, Excel or CSV | Clients > Options > export; needs the "Can download clients" permission | [Fresha help](https://www.fresha.com/help-center/knowledge-base/clients/58-export-your-client-list) |
| Acuity Scheduling | Yes, CSV | Appointments: Reports > Import/export, choose dates and whether to include cancellations. Clients: Clients > Import/export > Export client list. Staff need export permission | [Acuity help](https://help.acuityscheduling.com/hc/en-us/articles/16676916553485-Exporting-Acuity-Scheduling-appointments-and-clients) |
| Square Appointments | Yes, CSV (customers) | Dashboard > Marketing & loyalty > Customer directory > Import / Export > Export customers; menu names vary by region. Saved cards are a separate, support-verified process | [Square help](https://squareup.com/help/us/en/article/7871-export-card-on-file-to-third-party-payment-processors) (search summary) |
| Vagaro | Yes, customer list (PDF or Excel, owner only, per a search result of [Vagaro support](https://support.vagaro.com/hc/en-us/articles/360006371094-Export-Your-Customer-List)) | Desktop: Reports > Customers > Customer List > Run Report > Export. Migration guides say only the account owner can do it, and that booking history has to be requested from support | Third-party guides, e.g. [Referrizer](https://support.referrizer.com/en/category/exporting-contacts-from-other-systems/article/how-to-export-contacts-from-vagaro); unverified with Vagaro. Data Lake is a paid reporting add-on ([Vagaro](https://www.vagaro.com/pro/updates/data-lake)) |
| Booksy | Conflicting reports | Third-party migration guides describe Clients > More Options > Export on desktop; others say to request the list through support chat | [Bookedin guide](https://support.bookedin.com/hc/en-us/articles/4808208961300); unverified with Booksy |
| GlossGenius | Conflicting reports | Some guides describe a Clients > Export button with name, email and phone only; another says export goes through support | [GlossGenius data transfer page](https://glossgenius.com/data-transfer) exists; steps unverified |
| MoeGo | Yes, CSV of clients with pet information | Desktop: Client & Pets > Options > Export Clients; staff need the "Export clients" permission. Appointments: list reports download as CSV or Excel (search summary) | [MoeGo help](https://help.moego.pet/en/articles/13171141-client-pet-list-overview) |
| Groomify | Yes, CSV and JSON | Account settings; 30-day retention after cancellation | [terms](https://www.groomify.ai/terms) |
| Talopet | Yes, ZIP of JSON files | See vendor | [connection matrix](../ai-x-pet-grooming/grooming-software-ai-features/api-zapier-and-reserve-with-google-matrix.md) |
| Pawfinity | Yes, CSV; scope unclear | Account > Manage Account > Data Export; confirm it covers clients and pets | [vendor privacy policy](https://www.pawfinity.com/privacy-policy/); [switching file](../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md) |
| Groomer.io | Yes, Excel or CSV of "commonly requested" data; 30 days after termination | Built-in export; confirm it covers clients and pets | [terms](https://get.groomer.io/terms) |
| PetLinx, Groomsoft, Easy Busy Pets, Teddy | Not verified | Ask support | unverified |

If there is no button, email support: "Please send a full export of my clients, pets and appointment history (24 months plus future) in CSV or Excel. I am the account owner." Keep the reply. A vendor that will not provide your client list is a business risk; see [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).

## Step 2: clean it — the seven jobs

Do these in order. An AI assistant with file upload does most of the work; the prompt is in [prompts-and-templates.md](prompts-and-templates.md) and a longer migration-grade version in the switching file. You make the decisions the assistant flags.

| # | Job | Rule | Why it matters |
|---|---|---|---|
| 1 | One row per pet | Client details repeat on each pet row, joined by client ID | "Overdue" is per pet. Luna on 4 weeks and Max on 12 belong to the same household |
| 2 | Normalise phones | Strip punctuation to 10 digits; flag anything shorter, longer, or repeated across households | Texts fail silently on bad numbers |
| 3 | Fix emails | Lower case; flag obvious typos (`gmial.com`, `.con`, missing @) | Bounces hurt deliverability for the whole list |
| 4 | Merge duplicates | Same mobile = same client. Same last name + address = probable. Never auto-delete; flag and decide. If any copy shows an opt-out, the merged record is opted out | Duplicates double-text people and split visit history, hiding lapsed clients |
| 5 | Standardise breeds | Map free text to one list: "golden doodle", "Goldendoodle F1B", "doodle" → Goldendoodle | Lets you count and price by breed |
| 6 | Mark status | Active (visit in 12 months), lapsed (12-24), dormant (24+), deceased pet, do-not-book | Stops win-back texts to someone whose dog died. This is the cleanup that protects your reputation |
| 7 | Compute the working columns | Days since last visit; days overdue = days since last visit minus interval x 7; visits in last 12 months; spend in last 12 months; has future appointment | These five columns answer most questions |

For missing rebook intervals, let the assistant estimate from history: the median gap between the pet's last four visits, rounded to the nearest week. Flag estimated values so you can check the odd ones.

### The standard layout

Ask for the cleaned file in this shape every time. Consistent columns mean last month's prompts work this month.

```
client_id | first_name | last_name | mobile | mobile_valid | email | zip |
sms_reminder_ok | sms_marketing_ok | sms_marketing_date | lead_source |
first_visit_date | pet_id | pet_name | breed | weight_lb | coat_type |
rebook_weeks | rebook_weeks_estimated | last_visit_date | next_appt_date |
days_since_last | days_overdue | visits_12m | spend_12m | usual_service |
usual_groomer | status | flags
```

## Step 3: push the fixes back

Cleaning the file does not clean the software. Two rules:

1. **The grooming software stays the source of truth.** Correct phone numbers, merges and breed names in the software itself, not only in the spreadsheet, or next month's export is dirty again.
2. **Fix in batches by value.** Sort flagged records by spend in the last 12 months and fix the top 50 by hand (about an hour). Most platforms do not offer bulk re-import over existing records; ask before you try, because a bad import can create duplicates.

## Privacy while you do this

Two-line summary; the full rules are in [privacy basics](../foundations/privacy-basics.md) and [privacy and client data](../risks-and-compliance/privacy-and-client-data.md).

- Use a paid or business assistant account with training on your data switched off, and upload only the columns the question needs. The one-off cleanup needs phone and email columns to find duplicates. The monthly overdue list needs only client ID, first name, pet name, dates and spend; neither needs home addresses, gate codes or health notes.
- Delete the uploaded file from the assistant's workspace when done, and keep the master copy in your own storage ([backups-and-security.md](backups-and-security.md)).

## The monthly routine (45 minutes)

| Minute | Task |
|---|---|
| 0-10 | Export the three tables. Name the files `YYYY-MM-DD_clients.csv` etc. Save to your backup folder |
| 10-20 | Upload to the assistant with the cleanup prompt. Read the summary: totals, duplicates, problems |
| 20-30 | Ask the five standing questions (overdue list, slipping regulars, new-client return rate, top 20 by spend with no future appointment, data gaps) |
| 30-40 | Fix the top flagged records in the software |
| 40-45 | Send or schedule the win-back batch through your software or texting tool, to marketing-opted-in clients only, 10am to 7pm Monday to Saturday, no legal holidays. Right before sending, and before any second message, take out new opt-outs, bookings, open complaints and pets that have died |

Weekly instead of monthly makes sense above about 600 grooms a month or when you run the sheet-based [rebooking reminder workflow](../no-code-workflows/rebooking-reminder.md).

## Worked example

Assumptions: 3-groomer salon, 700 active clients, 1,050 pets on file, $80 ticket.

First cleanup finds: 41 duplicate client records, 63 clients with no valid mobile, 118 pets with free-text breeds, 37 pets with no visit in 24 months still marked active, 9 pets known to be deceased still on the reminder list.

After cleanup the overdue list (more than 14 days past interval, no future appointment, marketing opt-in on file) has 96 pets. A two-message win-back sequence books 15-20% of a list like this (unsourced estimate; compare [win-back campaigns](../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md)).

- 96 x 17% = 16 bookings x $80 = **$1,280** in first-visit sales; at $34 kept per groom, **$544**.
- If half return to a regular cycle at 7 visits a year: 8 x 7 x $80 = **$4,480** of annual sales restarted, about **$1,900** kept.
- This needs 16 open slots, and some of the 16 would have rebooked on their own.
- Time: about 3 hours the first month, 45 minutes after.

The 9 deceased-pet records matter as much as the 96. One "Bella is due for her groom!" text to a grieving owner costs a client and sometimes a public review.

## When the export is not enough

- You need something to happen within minutes of an event (a new lead, a checkout). That needs a trigger: see [connecting-tools.md](connecting-tools.md).
- You have more than three locations and exports per location are eating a morning a week.
- Staff need the answer inside the booking screen, not in a spreadsheet.

Below those thresholds, an export and an assistant do the job.

## How a groomer makes money with this

- **Export today.** Before any cleanup, that file is your insurance.
- **Run the seven jobs once, properly.** Expect 2-3 hours. Every later month is 45 minutes.
- **Send the win-back batch to opted-in clients the same day you build the list.** A list that sits for two weeks is stale: some of those clients have rebooked or gone elsewhere.
- **Mark deceased pets and do-not-book clients before any campaign.** It is the cheapest reputation protection you have.
- **Fix the top 50 records by spend inside the software.** That is where a wrong phone number costs the most.
