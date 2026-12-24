---
title: Backups and security for a grooming business's client data and AI connections
domain: ai
type: data-and-integrations
angle: backups-and-security
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, export-and-cleanup.md, connecting-tools.md, mistakes-and-failure-modes.md, by-business-type.md, ../risks-and-compliance/privacy-and-client-data.md, ../foundations/privacy-basics.md, ../adoption-roadmap/ai-policy-template.md, ../no-code-workflows/troubleshooting-and-maintenance.md, ../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md, ../../01-marketing/legal-compliance/privacy-laws-by-state.md, ../../02-pet-grooming/insurance-liability/coverage-types.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Backups and security

Your client and pet list is the most valuable thing the business owns after the lease and the van. A 3-groomer salon doing $35,000 a month takes in roughly $420,000 a year from about 700 households; lose the ability to contact them and much of that has to be won again. This file is the minimum a small groomer should do. It is practical guidance, not legal or security-audit advice.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Why a small shop is a target

Small businesses are not too small to attack. Coverage of Verizon's 2026 Data Breach Investigations Report says ransomware appeared in about 48% of breaches and that small organisations made up roughly 96% of ransomware victims whose size was known ([TechTarget](https://www.techtarget.com/news/Verizon-2026-DBIR-6-key-takeaways-for-CISOs/836215/), [Cyber Readiness Institute](https://cyberreadinessinstitute.org/news-and-events/verizon-dbir-2026-small-businesses-face-escalating-cyber-threats/)). The same coverage reports that 73% of ransomware victims had a prior infostealer infection or credential compromise. These are secondary summaries; I did not read the report itself.

For a groomer the realistic threats are ordinary:

| Threat | How it happens | What you lose |
|---|---|---|
| Account takeover | A reused password from another site, or a fake "your account is suspended" email | Control of the booking system, the texting number, or the Google Business Profile |
| Lost or stolen device | Phone left at a client's house; laptop taken from the van | Whatever was logged in and unlocked |
| A departing employee | Shared login never changed; export taken on the way out | Your client list, now at a competitor |
| Vendor trouble | The software company has an outage, is acquired, or closes | Access, for days or permanently |
| Your own mistake | A bulk edit or bad import overwrites records | Phone numbers, notes, history |
| An integration with too much access | A third-party tool or AI connector with write permission | Changed or deleted appointments |

Cloud grooming software protects you from a dead hard drive. On its own it does little about the rows in that table.

## The backup routine: 3 copies, 2 places, 1 offline

| Copy | Where | How often |
|---|---|---|
| 1. Live data | Your grooming software | Always |
| 2. Export files | A cloud drive folder owned by the owner's account (Google Drive, OneDrive, iCloud, Dropbox), with two-factor login | Monthly; weekly above about 600 grooms a month |
| 3. Offline copy | An encrypted USB drive or external disk kept at home, not in the shop or van | Quarterly |

What goes in each backup:

- [ ] Clients, pets, appointments (24 months plus future): steps in [export-and-cleanup.md](export-and-cleanup.md)
- [ ] Text and email consent list with dates
- [ ] Service menu and price list
- [ ] Package, membership and gift-card balances
- [ ] Signed waivers, vaccination certificates, before-and-after photos (download in batches; these are the items a vendor export usually leaves out, per the [switching guide](../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md))
- [ ] Message templates and automation settings (screenshots are fine)
- [ ] The one-page connection list below

Name files with the date first (`2026-12-24_clients.csv`) and keep 12 monthly sets. Some platforms offer their own backup or sync option, for example Time To Pet's Dropbox backup noted in the sibling switching guide; use it, and still keep your own copy.

**Test the restore twice a year.** Open the file. Confirm it has the current month's new clients, that phone numbers are intact, and that you could find one named client's next appointment from it. A backup nobody has opened is a guess.

## Logins: the 30-minute hardening

Do this once, in this order of value.

1. **Unique password and two-factor login on the five accounts that matter:** the email account that receives password resets, the grooming software, the payment processor, the Google Business Profile account, the phone/text provider. Use an authenticator app rather than text codes where offered.
2. **A password manager** for the business, with the owner as administrator. About $3-8 per user a month (unsourced estimate; check current vendor prices).
3. **One login per person.** No shared "frontdesk" account. This is how you see who exported the list and how you remove one person without changing everyone's password.
4. **Permissions by role.** Most platforms let you restrict who can export or download clients; Fresha, for example, has a specific "Can download clients" permission ([Fresha help](https://www.fresha.com/help-center/knowledge-base/clients/58-export-your-client-list)). Give export rights to the owner and one manager only.
5. **Lock screens and remote wipe** on every phone and tablet that opens the booking app. Auto-lock at 2 minutes or less.
6. **Know your recovery path.** Write down, on paper at home, the vendor support numbers and which email address owns each account.

### Role and access table (copy and adapt)

| Role | Calendar | Client contact details | Export | Refunds / price changes | Integrations and AI connectors |
|---|---|---|---|---|---|
| Owner | Full | Full | Yes | Yes | Yes |
| Manager | Full | Full | Yes, logged | Yes | No |
| Groomer | Own column | Name, pet, notes; phone if they contact clients | No | No | No |
| Bather / front desk | View and book | Full | No | No | No |
| Bookkeeper | None | None | Financial reports only | No | Accounting sync only |
| Contractor building an automation | None | Test records only | No | No | Scoped, time-limited |

### Offboarding checklist (same day someone leaves)

- [ ] Disable their grooming software login
- [ ] Remove them from the shared drive, password manager, social accounts, Google Business Profile
- [ ] Change any password they knew that was not individual (Wi-Fi, door code, shared inbox)
- [ ] Check the export or activity log for the previous 30 days if your platform has one
- [ ] Reassign their standing appointments and client notes

Client-list ownership and non-solicitation terms belong in employment and booth-rental agreements; enforceability varies by state, so have a local attorney review. See [hiring, training and retention](../../02-pet-grooming/hiring-training-retention/).

## AI tools and connectors

Summary in two lines; the full treatment is in [privacy basics](../foundations/privacy-basics.md) and [privacy and client data](../risks-and-compliance/privacy-and-client-data.md).

- Upload only the columns a question needs, on an account with training on your data switched off, and delete the upload afterwards.
- Treat every connected tool as a new employee with a key: least access, a named owner, a way to revoke.

### The connection list (one page; keep it with the backups)

| Connection | What it does | Accounts it touches | Access level | Owner | How to turn it off | Last checked |
|---|---|---|---|---|---|---|
| e.g. Zapier: lead form → text | Texts booking link to new web leads | Form tool, text provider, Google Sheets | Write to sheet, send text | Owner | Zapier > Zaps > toggle off | 2026-12-01 |
| e.g. Accounting sync | Daily sales to books | Grooming software, QuickBooks | Write to QuickBooks | Bookkeeper | Software settings > Integrations | 2026-12-01 |
| e.g. Assistant connector to Square | Answers questions from bookings | Square | Read-only | Owner | Assistant settings > Connectors > disconnect | 2026-12-01 |

Review it quarterly. Disconnect anything nobody can explain. Unofficial connectors that log in as you (see [the vendor file](grooming-software-apis-and-integrations.md)) should not be on this list at all for client data.

## If something goes wrong: first-hour plan

| Situation | First hour |
|---|---|
| Phone or laptop lost | Remote-lock or wipe. Change the email password first, then grooming software, then the rest. Sign out all sessions where the platform offers it |
| Locked out or hacked account | Use the vendor's recovery process from a clean device. Call the payment processor. Check for changed payout bank details |
| Booking software down on a working day | Open the latest export on your phone. Work the day from it; take payments by the processor's standalone app, or write down the amount and send a payment link later (never write down card numbers). Text clients from the business line if reminders did not go out |
| Ransomware or wiped computer | Disconnect it from the network. Do not pay before speaking to your insurer and, ideally, an IT professional. Restore from the offline copy to a clean device |
| Client data exposed (list emailed to the wrong person, stolen export) | Write down what, when, how many people. Most US states have breach-notification laws with their own triggers and deadlines; check your state attorney general's guidance and call your insurer before notifying. [Privacy laws by state](../../01-marketing/legal-compliance/privacy-laws-by-state.md) |

Cyber liability cover is often an inexpensive add-on to a business owner's policy; ask your broker what it covers and whether it requires two-factor login. See [coverage types](../../02-pet-grooming/insurance-liability/coverage-types.md).

## What a lost day costs (worked example)

- **3-groomer salon:** $35,000 / 22 working days = about $1,590 a day. A day without the schedule and phone numbers is not a full loss, but if half the appointments are missed or mis-timed, that is roughly $800 plus the goodwill.
- **Solo mobile van:** 6 dogs x $110 = $660 a day, and without addresses and gate notes the route cannot run at all.
- **Losing the list outright:** for the salon, even recovering 70% of 700 households from memory, texts and card records leaves 210 gone. At 7 visits x $80 that is about **$117,600 of annual revenue** to rebuild.

Against that, the routine above costs about 30 minutes once and 15 minutes a month, plus a password manager subscription.

## How a groomer makes money with this

Security does not add revenue; it stops you losing the base everything else in this graph builds on. In order:

- **Today:** turn on two-factor login for the email account that receives your password resets, and for the grooming software.
- **This week:** run the export and save it to a drive only you control. Put a monthly reminder in your own calendar.
- **This month:** one login per staff member, export rights to owner and one manager, offboarding checklist printed.
- **Each quarter:** offline copy, restore test, connection-list review.
- **At insurance renewal:** ask about cyber cover and what it requires of you.
