---
title: "Migration and client data"
domain: pet-marketing
type: grooming-marketing-software-stack
angle: migration-and-data
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, ../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md, ../../02-pet-grooming/software-booking-systems/migration-playbook.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Migration and data

The full switching procedure is in [migration playbook](../../02-pet-grooming/software-booking-systems/migration-playbook.md). This file protects marketing value.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What can be lost

MoeGo's published import guidance is a useful example of the limits ([MoeGo help](https://help.moego.pet/en/articles/12703366-importing-your-data-into-moego-what-you-need-to-know), checked 2026-12-24):

| Data | What it says |
|---|---|
| Clients, pets, services, staff, blocked time | Imported |
| Appointments | All future ones, plus the last three years |
| Invoices and payments | Last three years, each dependent on the other |
| Memberships | Active ones only |
| Vaccinations | Current records only; expired ones are archived |
| Documents and attachments | Listed as "import all" |
| Message history | Not listed as importable, and a re-import deletes existing messages |
| Stored cards | Not mentioned; ask |

Two marketing consequences. A client who lapsed more than three years ago arrives with no visit history, so pull that win-back list before you switch. And text threads, where owners said "please don't text me" in their own words, stay behind; turn them into opt-out flags first.

Other vendors differ, and a second MoeGo guide for shops leaving Gingr was reported to warn that services import at $0 and future bookings arrive unconfirmed ([guide](https://help.moego.pet/en/articles/13240603-data-migration-guide-gingr), search summary; the page refused access on 2026-12-24). Check both points in any test import.

## Marketing fields to verify

- [ ] Phone, email, address
- [ ] Consent for marketing texts and emails, with date and source
- [ ] Opt-outs (the most important)
- [ ] Each pet's interval and last visit
- [ ] Temperament, matting and medical notes
- [ ] Vaccination dates
- [ ] Future bookings and recurring series
- [ ] Packages, memberships, prepaid balances, gift cards
- [ ] Referral source
- [ ] Before and after photos and signed forms (keep your own copy even if the vendor imports them)

Stored cards generally move only between payment processors, if at all; ask both vendors early.

## Schedule

Switch in your slowest month. Export, import, spot-check 30 records, run both for a week with only one system sending messages. Turn off old automations the day new ones start, or clients get two reminders.

## Tell clients

Send this only after every booking has been checked (day 10 below), and only to clients with a visit booked:

> "[Business]: we've moved to a new booking system. Your next visit on [date] is unchanged. If your pet is ill or hurt, or has bitten anyone, tell us before then. Future bookings: [link]."

## Two-week cutover plan

| Day | Do |
|---|---|
| 1 to 2 | Export everything; save one untouched copy offline |
| 3 | Clean duplicates, dead numbers and missing pet names in the export |
| 4 to 5 | Test import; run the spot check below |
| 6 | Turn all sending off in the new system until day 11. Set intervals, templates, quiet hours, review destination |
| 7 to 10 | Real import; confirm every booking for the next 30 days by hand |
| 11 | Copy across every STOP, opt-out and new booking received since the day 1 export. Then old automations off, new ones on, same hour |
| 12 to 14 | Read every failed message and reply |

## What a bad migration costs

A salon with 40 standing clients loses the recurring series on five of them. If two of the five drift away, that is two regulars at 6 visits × $38.25 = $230 a year each, or $459 of contribution a year ([LTV](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) inputs; loss rate assumed). Checking 40 series takes about an hour.

## Own your data

Export quarterly even if you never switch. Read terms on data ownership and export fees. Protect client data ([privacy](../marketing-compliance-and-legal/_overview.md)).

## Spot-check script

Pick 30 records on purpose: ten weekly or biweekly regulars, five multi-dog homes, five with behavior or medical notes, five with prepaid balances, five who opted out. For each compare next booking, interval, consent and notes side by side. Any opt-out that arrives as subscribed means stop and fix before sending anything.

## After the switch

For 60 days watch rebook rate, failed messages and client complaints about reminders. Keep read access or a full export of the old system, since message history and older records may not move.

## How a groomer makes money with this

- One lost recurring series can cost more than a year's price difference; check every future booking.
- Do a test export from your current vendor today.
