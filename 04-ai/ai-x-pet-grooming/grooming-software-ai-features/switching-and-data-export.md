---
title: Switching grooming software and getting your data out — export guide by vendor (Dec 2026)
domain: ai
type: grooming-software-ai-features
angle: switching-and-data-export
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, vendor-by-vendor-feature-matrix.md, selection-guide-by-business-type.md, mistakes-and-demo-questions.md, moego-deep-dive.md, gingr-daysmart-pawfinity.md, ../../data-and-integrations/, ../../build-vs-buy/, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../01-marketing/email-sms-marketing/list-building-and-consent.md, ../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md, ../../../02-pet-grooming/software-booking-systems/migration-playbook.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Switching and data export

Two reasons this matters in an AI folder:

1. **You cannot use outside AI on data you cannot get out.** If your platform has no built-in analyst, a clean export is how you ask an AI assistant "who is overdue?" or "which services lose money?".
2. **Your client and pet list is the business.** It is worth far more than any one year's software fee, and vendors differ a lot in how easily they let you take it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What you can get out, vendor by vendor

Verified from vendor help pages on 24 Dec 2026 where linked. "Not verified" means I found no public vendor article; ask support in writing.

| Vendor | Self-serve export | How | Source |
|---|---|---|---|
| **DaySmart Pet / 123Pet** | Yes, full backup | More > Settings > Support > Download Backup. Produces one XML file with every table. For cancelled accounts there is a Data Retrieval & Export Request Form (account owner only, one-time courtesy, usually up to 2 business days) | [DaySmart Pet help](https://help.daysmartpet.com/en/articles/9302080-data-retrieval-request-form) |
| **Time To Pet** | Yes, CSV | Client list > Export Client Data or Export Pet Data; choose fields; includes inactive clients if ticked. Names export as one "Full Name" column. Solo plan and up also has Dropbox backup | [Time To Pet help](https://help.timetopet.com/article/350-exporting-data) |
| **Fresha** | Yes, Excel or CSV | Clients > Clients list > Options > export. Controlled by the "Can download clients" permission | [Fresha help](https://www.fresha.com/help-center/knowledge-base/clients/58-export-your-client-list) |
| **Gingr** | Yes, report by report | Reports have an "Export to Excel?" checkbox before Generate Report, per Gingr's support articles (search listing, not the full article). Business Analytics reports export to CSV and PDF | [Gingr support](https://support.gingrapp.com/hc/en-us/articles/29291109104397), [Business Analytics](https://www.gingrapp.com/business-analytics) |
| **Square** | Yes, CSV | Dashboard > Customers > Directory > Import/Export > Export Customers (steps as described by third-party help guides; Square's own article was not readable for me). Squaremates and Square's AI connectors can also query the data in place | [Square press release on connectors](https://squareup.com/us/en/press/introducing-squaremates) |
| **Vagaro** | Yes, customer list | PDF or Excel, business owner only, per a search result of Vagaro's [export article](https://support.vagaro.com/hc/en-us/articles/360006371094-Export-Your-Customer-List) (the page refused to open). A paid Data Lake add-on ($40/month) exists for BI tools | [Vagaro pricing](https://www.vagaro.com/pro/pricing) |
| **MoeGo** | Yes, CSV | Desktop: Client & Pets > Options > Export Clients (whole client database with pet information, or selected clients only). Staff need the "Export clients" permission. Appointments: list reports download as CSV or Excel (search summary). Field list and access after cancelling are not stated | [MoeGo help](https://help.moego.pet/en/articles/13171141-client-pet-list-overview), [permission](https://help.moego.pet/en/articles/13052706-clients-pets-permission) |
| **Groomer.io** | Yes, Excel or CSV | Built-in export of "commonly requested" subscriber data; free download for 30 days after termination, then deleted. The terms do not name clients and pets, so test it | [terms](https://get.groomer.io/terms) |
| **Groomify** | Yes, CSV and JSON | From account settings; 30-day retention after cancellation | [terms](https://www.groomify.ai/terms) |
| **Talopet** | Yes, ZIP of JSON files | See vendor | [matrix](api-zapier-and-reserve-with-google-matrix.md) |
| **Pawfinity** | Yes, CSV; scope unclear | Account > Manage Account > Data Export, described as "your personal information"; confirm it covers clients and pets | [privacy policy](https://www.pawfinity.com/privacy-policy/) |
| **Booksy** | Not verified | A third-party guide says exports go through Booksy support chat | — |
| **GlossGenius, Acuity, PetLinx, Kennel Connection, Easy Busy Pets, Paw Partner, Groomsoft, Revelation Pets, Teddy** | Not verified | Ask before you buy | — |

A practical shortcut: the vendor you are moving *to* usually knows how to get data out of the one you are leaving. MoeGo's help center, for example, carries migration guides for DaySmart, PetExec and GrooMore, and notes that some source systems take one to three days to deliver files.

## What each vendor will bring in for you

| Vendor | Import help | Published limits |
|---|---|---|
| MoeGo | Complimentary on all plans | Clients, pets, services, add-ons, staff, memberships, tags, appointments (future plus last three years). Vaccinations: record details only, current and valid. SMS history not imported. Attachments and photos not included. Invoices and payments: one article says no, another says last three years; confirm. File types: one article says CSV or Excel, the other .xlsx (preferred) or .txt, not JSON. De-duplicates on primary phone number ([what can be imported](https://help.moego.pet/en/articles/13393793-what-data-can-be-imported-into-moego), [import guide](https://help.moego.pet/en/articles/12703366-importing-your-data-into-moego-what-you-need-to-know)) |
| Gingr | Multiple import options with onboarding team | Varies by source system ([pricing FAQ](https://www.gingrapp.com/pricing)) |
| Pawfinity | Free; most well-formatted CSV files | ([pricing FAQ](https://www.pawfinity.com/pricing)) |
| Kennel Connection | Done-for-you migration of clients, pets, history and balances | ([site](https://kennelconnection.com/)) |
| Time To Pet | Free migration from other pet software | ([pricing FAQ](https://www.timetopet.com/pricing)) |
| Paw Partner | Free; you fill their templates; depends on data quality | ([site](https://www.pawpartner.com/)) |
| Groomsoft | Free customer and pet import | ([pricing](https://www.groomsoft.com/pricing)) |
| Revelation Pets | Free upload, even during the trial; depends on file quality | ([pricing](https://www.revelationpets.com/pricing)) |
| Easy Busy Pets | Client and pet import from CSV or Excel included | ([pricing](https://easybusypets.com/pricing-pet-care-software)) |
| Vagaro | Free data transfer from any software | ([pricing](https://www.vagaro.com/pro/pricing)) |

## What almost never transfers

Plan for these to be lost or to need manual work, whatever the salesperson says:

- **Saved credit cards.** Card numbers are held by the payment processor, not the software. Moving them needs a processor-to-processor transfer, or clients re-enter cards. Fresha's help center carries a specific FAQ on this. Expect to re-collect cards on file.
- **Text message history and opt-in records.** MoeGo states message history is not imported. You must still be able to show consent for marketing texts; export your opt-in list with dates, and your opt-out (STOP) list, before you leave and keep both. Anyone on the opt-out list must be blocked in the new system before it sends anything. See [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Not legal advice.
- **Photos and signed documents.** Often excluded or exported without links to the pet. Download before-and-after photos and signed waivers separately.
- **Vaccination files.** Dates may move; the uploaded certificates usually do not.
- **Packages, memberships and prepaid balances.** Usually limited. Print a balance report on cutover day.
- **Recurring / standing appointments.** Often arrive as individual appointments and lose their repeat rule. Rebuild them ([standing appointments](../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md)).
- **Your business phone or text number.** If the number belongs to the software vendor, ask about porting it out before you cancel. MoeGo documents a port-*in* service; ask any vendor about port-*out*.
- **Reviews collected inside a marketplace** (Booksy, Fresha, Vagaro listings) stay with that marketplace. Google reviews are unaffected.

## The 30-day switch plan

**Days 1-5: get your data out before you tell anyone**

1. Export clients, pets, appointments (past and future), services and prices, packages and balances, text opt-ins with dates, and the full opt-out (STOP) and unsubscribe lists. Save dated copies in two places.
2. Download photos, waivers and vaccine files.
3. Clean the export with an AI assistant using the prompt below.
4. Read your current contract for notice period and annual-term penalties.

**Days 6-15: build the new system in parallel**

5. Hand the cleaned file to the new vendor's onboarding team. Ask for a test import first, with all automatic texts and emails switched off. Load the opt-out list before you switch any message on; blank consent counts as no.
6. Spot-check 25 clients: phone, pet names, breed, notes, last visit, next appointment.
7. Rebuild services, size bands, add-ons, deposit rules, reminder templates.
8. If the new system has an AI receptionist or chatbot, load your policies and test 10 scripted calls or chats, including a hurt pet (it must say vet now and offer no time), a dog that has bitten, a matted-dog quote and an out-of-area address.

**Days 16-25: move the clients**

9. Email every active client the new booking link and ask them to add a card on file; text it too where the client agreed to texts. If you add an incentive ($5 off the next add-on), the message is marketing: text it only to clients with marketing-text consent, with your business name and "Reply STOP to opt out", 10 am-7 pm Monday to Saturday, no legal holidays. Skip anyone who has opted out.
10. Put the new link on your Google Business Profile, website, Instagram and Facebook.
11. Re-enter standing appointments.

**Days 26-30: cut over**

12. Pick a Monday. Run the final export from the old system the night before and import the delta, including new opt-outs. Turn off automatic messages in the old system so clients do not get two sets.
13. Keep the old system read-only for at least 60 days if the plan allows; otherwise keep the exports.
14. Cancel only after a full week of clean operations and a reconciled balance report.

## Copy-paste prompts

**Before you upload anything:** a full export or backup holds every client's contact details. Use only an assistant you have approved for client data, on a business plan with training off. First delete any columns with card details, gate codes or home-access notes, and search the free-text notes for them too. If you cannot open the file to check (a DaySmart XML backup, for example), ask your new vendor's import team to convert it instead. See the [three-tier data rule](../../risks-and-compliance/privacy-and-client-data.md).

**Clean an export before import**

```
I'm attaching a client and pet export from my grooming software as a [CSV / XLSX / XML] file.
I have removed card details, gate codes and home-access notes, including from the notes column.

1. List every column and what you think it contains.
2. Produce one clean table with these columns: client_id, first_name, last_name,
   mobile_phone (10 digits, US), email, address, city, state, zip, pet_name, species,
   breed, weight_lb, birthday, last_visit_date, next_appointment_date, notes,
   sms_marketing_opt_in (yes/no/unknown), sms_opted_out (yes/no/unknown).
3. One row per pet. Repeat the client details on each pet row with the same client_id.
4. Flag (do not delete) likely duplicates: same phone, or same last name + address.
   If any copy is opted out, mark every copy opted out.
5. Flag rows with missing phone numbers, invalid emails, or pets marked deceased.
6. Give me a summary: total clients, total pets, duplicates flagged, rows with problems.
Return the cleaned table as a downloadable .xlsx.
```

**Turn a DaySmart Pet XML backup into spreadsheets** (DaySmart's own help article suggests using an AI assistant for this conversion; do it only if you have opened the file and taken out card details, gate codes and home-access notes)

```
This XML file is a full backup of my pet grooming software account. Convert each table
into its own CSV. Then tell me which tables hold clients, pets, appointments, services
and sales, with row counts, and how they link to each other.
```

**Ask the old data a money question before you leave**

```
Using the appointments table, list every client whose last completed appointment was
more than [70] days ago and who has no future appointment. Leave out pets marked
deceased, clients with an open complaint and anyone not opted in to marketing texts. Include client ID, pet name,
breed, last service and last visit date, no phone numbers. Sort by total lifetime spend, highest
first. Then draft a 2-sentence rebooking text in a warm, plain tone that starts with
[SALON NAME], uses the pet's name, offers [OFFER], asks "Any health
change or bite since last time?", says to call the vet instead if the pet is unwell, and ends "Reply STOP to opt out".
```

Match client IDs back to phone numbers in your own sheet, check each name, and text only clients who agreed to marketing texts and are not on the opt-out list when you send, 10 am-7 pm Monday to Saturday, no legal holidays; email or call the rest, except anyone who asked you to stop. Some states' privacy laws apply to client personal information; check locally.

The full cutover plan is in the [migration playbook](../../../02-pet-grooming/software-booking-systems/migration-playbook.md).

## How a groomer makes money with this

1. **Export today, even if you are staying.** A monthly export is free insurance and the raw material for every "ask AI about my business" prompt in this graph.
2. **Run the lapsed-client prompt on the export.** For a salon with 600 active clients, a typical overdue list is 60-120 names (unsourced estimate). Winning back 15 at $75 is $1,125 of revenue, about $480 kept after groomer pay, from one evening's work.
3. **Negotiate before you sign:** ask the new vendor for a written statement that you can export clients, pets, appointment history and notes yourself at any time and for 30 days after cancelling. Vendors who say yes quickly are the ones to trust with AI features too.
4. **Protect card-on-file coverage during a switch.** A drop from 80% to 30% of clients with a card saved weakens your no-show policy for months; run the re-add campaign in week three, not after cutover.
5. **Do not switch in your busiest month.** In most US markets that means avoiding late May through August and the December holidays (unsourced estimate; use your own calendar).
