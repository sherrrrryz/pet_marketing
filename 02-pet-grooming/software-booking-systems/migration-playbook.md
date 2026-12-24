---
title: Migration playbook — switching grooming software without losing a Saturday
domain: pet-grooming
type: software-booking-systems
angle: migration-playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./vendor-comparison.md, ./payments-and-processing-fees.md, ./scripts-and-templates.md, ./mistakes-and-failure-modes.md, ../no-shows-deposits/deposits-and-card-on-file.md, ../no-shows-deposits/policy-design.md, ../recurring-revenue-programs/billing-and-breakage.md, ../recurring-revenue-programs/standing-appointments.md, ../client-policies-forms/policy-rollout-playbook.md, ../seasonality/demand-calendar.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Migration playbook

Switching software is a six-week project with one dangerous day. The danger is not the technology: it is a Saturday where the new calendar is missing eleven standing appointments, nobody's card is on file and the reminder texts went out twice. This playbook is sequenced to make that day boring.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What actually moves, and what does not

Vendor import guides are specific about limits. MoeGo's guides for switchers from Gingr and DaySmart Pet say the import typically takes about 8 calendar days after you send your data file to an onboarding specialist; clients, pets, services, appointments and staff are listed as transferable; signed forms, vaccine records and photos move only if the old system can export them; and payment data transfers only if it is available for export ([MoeGo: migrating from Gingr](https://help.moego.pet/en/articles/13240603-data-migration-guide-gingr), [MoeGo: migrating from DaySmart](https://help.moego.pet/en/articles/13222029-data-migration-guide-daysmart), search excerpts, pages not opened).

| Data | Usually moves | Usual problem | What to do |
|---|---|---|---|
| Client name, phone, email, address | Yes | Duplicates, landlines in the mobile field | Clean before export |
| Pets: name, breed, weight, birth date | Yes | Breed spelled twelve ways | Standardise top breeds |
| **Groom notes, blade lengths, behaviour flags** | Often as one text blob | Lands in a field staff never open | Check where it displays at check-in |
| Vaccine expiry dates | If exportable | Dates arrive as text | Spot-check 20 |
| Photos and signed forms | Often not | No bulk export | Re-collect signatures; keep old account read-only |
| Future appointments | Usually | Recurring series arrive as single appointments | Rebuild standing appointments by hand |
| Appointment and sales history | Sometimes | Summary only | Export full reports to PDF/CSV for your records |
| Package balances, memberships, gift cards, store credit | Rarely automatic | Liabilities you owe clients | Reconcile line by line (see `../recurring-revenue-programs/billing-and-breakage.md`) |
| **Cards on file** | **Usually not** | Card tokens belong to the processor, not the booking app | See below |
| Text-message consent and opt-outs | Rarely | Compliance risk | Export the opt-out list and suppress it in the new system |
| Online reviews, booking link, business phone number | No | Old links on Google, Instagram, the van | Update every link; port the number |

### Cards on file

Card numbers are stored by the payment processor as tokens. When old and new platforms use the same underlying processor, or both processors agree to a token migration, cards can sometimes move; otherwise every client must re-enter a card (general industry practice, unsourced; no vendor page confirmed either case in this research). Ask both vendors in writing before signing. If cards will not move, plan a re-collection campaign (below): without it you have no no-show protection for the first cycle.

## Timeline

Pick a go-live in a slow fortnight, never the six weeks before Christmas or the spring shed season (see `../seasonality/demand-calendar.md`). Go live on your quietest weekday.

### Weeks -6 to -4: decide and prepare

- [ ] Sign month-to-month, not annual.
- [ ] Get in writing: import scope, import fee, timeline, card migration answer, processing rates (`./payments-and-processing-fees.md`).
- [ ] Confirm the old vendor's export options, notice period and how long read-only access lasts after cancelling. Check what you still owe on the old contract; it is not in the cost table below.
- [ ] Name one owner of the project. Not a committee.
- [ ] Clean the old data: merge duplicates, archive clients with no visit in 24 months, fix phone formats, standardise breeds.

### Weeks -3 to -2: build

- [ ] Services with durations by breed and size (`../capacity-scheduling/time-standards-by-breed.md`), prices, add-ons, taxes.
- [ ] Staff, columns, working hours, commission rates (`../staffing-compensation/commission-rates-and-math.md`).
- [ ] Policies and agreements; cancellation rules; deposit rules for new clients (`../no-shows-deposits/policy-design.md`).
- [ ] Message templates: confirmation, reminders, ready-for-pickup, rebook nudge (only to clients with a written marketing opt-in, with a STOP line). Check the reminder timing matches your policy window.
- [ ] Order and test the card reader. Run a real $1 charge and refund it.
- [ ] **Before any import, turn off every automatic message and charge in the new system.** Otherwise real clients can get texts or bills from a test.
- [ ] Test import with a sample of 50 clients. Open ten of them and look for the groom notes.

### Week -1: train and rehearse

- [ ] Two 45-minute staff sessions: book, check in, add a note and photo, check out with a tip, rebook, charge a no-show.
- [ ] Each groomer books and checks out three fake dogs on their own phone.
- [ ] Final export from the old system after close on the last day. **Freeze the old calendar:** from this moment, new bookings go on a paper sheet until go-live.
- [ ] Load the text and email opt-out list and the consent records into the new system **before it sends anything**. Keep marketing, review and rebook texts off until that is checked.
- [ ] Turn OFF reminders in the old system for dates after go-live, or clients get two texts from two numbers.
- [ ] **Memberships: list each client's next billing date, then stop billing in the old system before you start it in the new one.** Both running means clients are charged twice. Ask for fresh card permission where the card is re-entered.
- [ ] Print the next two weeks of the old calendar. This is your parachute.

### Go-live day

- [ ] Reconcile counts: clients, pets and future appointments in old vs new. They should match within a handful.
- [ ] Walk the next 14 days appointment by appointment against the printout: right dog, groomer, time, duration, service. Check that bite, health, allergy and medicine alerts came across and pop up; type in any that did not before that dog arrives.
- [ ] Turn on the new system's reminders, and check that one reaches your own phone.
- [ ] Rebuild standing appointments as recurring series (`../recurring-revenue-programs/standing-appointments.md`).
- [ ] Enter the paper-sheet bookings.
- [ ] Send the client announcement (template in `./scripts-and-templates.md`).

### Weeks +1 to +4: stabilise

- [ ] Daily 10-minute huddle for the first week: what broke.
- [ ] Re-collect cards and signatures at check-in: every client, every visit, until done.
- [ ] Reconcile the first payout to the bank; check sales tax and tips reports against the till.
- [ ] Run the first payroll or commission report in parallel with your old spreadsheet.
- [ ] Keep the old system read-only for at least 60 days, then export a final archive, open it on another computer to check it works, and only then cancel. First save the signed forms, photos, vaccine papers and incident notes that did not move. Ask your insurer how long to keep them.

## Re-collecting cards and signatures

With a 6-week average cycle, check-in collection alone reaches most active clients in about two months. Speed it up:

**If a card or a missed-visit fee is new for a client,** give 30 to 60 days' notice and get their written agreement first. The fee starts at the second miss, 50% at most, and a person checks each one. Quebec: no such fee.

1. **Announcement text with a link** to the client portal to add a card and sign the policy.
2. **Check-in rule, from the deadline date only:** no card and signature, no further bookings. Still groom the dog that is booked today, if the health, bite and consent answers are on file; staff script in `./scripts-and-templates.md`.
3. **Deadline:** "From [date], a card on file is needed to hold appointments."

Target: 80% of active clients with a card and signed policy within 30 days, 95% within 60 (unsourced targets). Track the count weekly.

## What it costs to switch

| Item | Estimate | Basis |
|---|---|---|
| Overlap month, two subscriptions | $50 to $200 | Published prices in `./vendor-comparison.md` |
| Import or onboarding fee | $0 to $200 | Pawfinity lists no setup fee ([Pawfinity](https://www.pawfinity.com/pricing/), page seen); Groomsoft lists free data import ([Groomsoft](https://www.groomsoft.com/pricing/), page seen); PetExec is reported at $200 ([Software Advice](https://www.softwareadvice.com/kennel/petexec-profile), search excerpt); Gingr says setup "may vary" ([Gingr](https://www.gingrapp.com/pricing), page seen) |
| Owner time: 20 to 30 hours | $1,000 to $1,500 at $50 per hour | Unsourced estimate |
| Staff training: 4 groomers × 2 hours | $160 to $240 | Unsourced estimate at $20 to $30 per hour |
| Card reader | $0 to $300 | Unsourced estimate |
| One lost or botched appointment per groomer in week 1 | $80 to $320 | Unsourced estimate |
| **Total** | **About $1,300 to $2,800** | Leaves out any months still owed on the old contract |

A switch is justified when the new system returns that within six months: see `./roi.md`. A $20 a month subscription saving never does.

## Multi-location and fleets

Migrate one location or van first, run it for a full two-week cycle, then the rest. Standardise the service menu and durations across sites before the import, not after; otherwise reports will not roll up.

## Canada notes

Confirm before signing: Canadian SMS numbers, Interac on the new terminal, CAD payouts, GST/HST/PST settings per province, and French-language client messages if you serve Quebec. Anti-spam consent rules for commercial texts and emails are stricter in Canada (CASL); carry over consent records and opt-outs (unsourced; confirm with counsel and see `../licensing-regulation/canada-provinces.md`).

## How a groomer makes money with this

- The money in a migration is protected, not made: the goal is zero lost appointments and no gap in card-on-file coverage.
- Use the move to fix what was wrong before: breed-based durations, a real cancellation policy, add-ons as menu items. These changes, not the software, produce the return.
- Archive dead clients before import, then send a win-back only to lapsed clients with a written marketing opt-in and no opt-out on file. Put a STOP line in every text, and an unsubscribe link and postal address in every email (in Canada, email needs consent too) (`../../03-pet-marketing/reminders-email-sms-winback/`).
- Reconcile package and gift-card balances carefully: every balance you lose is either a refund dispute or a client who does not come back.
- Never go live in your peak month. One chaotic Saturday at four groomers and $80 a dog can cost more than a year of the subscription difference.
