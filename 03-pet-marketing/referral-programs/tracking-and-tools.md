---
title: Tracking Referrals — Sheets, Software and Routines
domain: pet-marketing
type: referral-programs
angle: tracking-and-tools
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [benchmarks.md, scripts-and-cards.md, mistakes.md, ../grooming-marketing-software-stack/_overview.md, ../marketing-metrics-and-benchmarks/_overview.md, ../website-and-online-booking-conversion/_overview.md, ../../04-ai/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tracking Referrals: Sheets, Software and Routines

Tracking is where small referral programs die. [Referral Rock describes a groomer who ran a program by hand, found the credits too hard to keep up with, and dropped it](https://referralrock.com/blog/pet-care-referral-program/). The fix is not necessarily software. It is one list, one owner and one weekly routine.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What must be recorded

| Field | Why |
|---|---|
| Date friend first contacted you | Measures time from referral to booking |
| New client name / pet | Identity |
| Referred by (existing client name) | The core link |
| How identified (card, name at booking, link, code, told us later) | Shows which tool works |
| First groom date and amount paid | Triggers the reward; feeds the revenue model |
| Friend's discount applied (Y/N, amount) | Cost |
| Referrer credit issued (date, amount) | Liability you owe |
| Referrer credit redeemed (date) | Closes the loop; shows breakage |
| Referrer thanked (Y/N) | The step most often skipped |
| Friend rebooked (Y/N, date) | Quality of the referral |

## Level 1: paper and a spreadsheet (0 to about 300 active clients)

1. Add "Who can we thank for sending you?" to the intake form and phone script ([scripts-and-cards.md](scripts-and-cards.md)).
2. Keep one Google Sheet or Excel file with the columns above. One row per referred new client.
3. Record credits owed in the referrer's client notes as well, in a fixed format such as `REF CREDIT $20, earned 2026-12-10, exp 2027-12-10`, so whoever checks them out sees it.
4. Pre-write the referrer's name on cards before handing them out.

Cost: nothing. Time: about 15 minutes a week. This is enough for most solo and small salons.

## Level 2: use the fields your grooming software already has

Most booking systems can store a client source even if they have no referral "program". Verified capabilities (vendor documentation, checked December 2026):

| Tool | What it does for referrals | What it does not do (or we could not confirm) | Source |
|---|---|---|---|
| MoeGo | Custom list of referral sources; set on the client profile, on the intake form or as an online-booking question; filter the client list by source; send mass texts or emails to that segment; target discounts by source; use source as a workflow trigger (beta). Discount feature can hold the reward. | The help article describes no dedicated referral report and no automatic referrer credit. MoeGo's marketing pages mention "referral" tools alongside membership and loyalty, but we found no documentation of an automated refer-a-friend feature. | [MoeGo help: Client referral source](https://help.moego.pet/en/articles/12641809-client-referral-source), [MoeGo blog, Dec 2024](https://www.moego.pet/blog/turn-reviews-into-client-referrals) |
| Fresha | Markets a custom referral link per client, rewards to both referrer and new client, automatic tracking and automatic reward notifications. | Pricing for the feature is not on the page; behavior not tested by us. | [Fresha for pet grooming](https://www.fresha.com/for-business/pet-grooming/loyalty-tools-every-pet-grooming-business-should-be-using) |
| MyTime | Client referral program with configurable rewards for both sides (its example is $10 and $10), minimum-spend rules, automated notifications, email or social sharing, credits redeemed in the booking widget or at the point of sale, and a top-referrers report. | Price is not on the page; behavior not tested by us. | [MyTime client referral program](https://get.mytime.com/features/client-referral-program/) |
| Gingr | Blog recommends referral links or codes and "software or spreadsheets" for tracking. | Neither article describes a native Gingr refer-a-friend feature; ask the vendor. | [Gingr blog](https://www.gingrapp.com/blog/the-value-of-client-referral-programs-for-pet-care-businesses) |
| DaySmart Pet, Pawfinity, Square Appointments, others | Not verified. | Our searches found no documentation of client referral tracking for these; that is "not found", not "not offered". DaySmart's published referral program is for [businesses referring other businesses to the software](https://www.daysmart.com/pet/customer-referral-program/), not for your clients. | — |

Minimum setup in any system:

- A **source field** with a value such as "Client referral".
- A **referred-by note or custom field** holding the referrer's name. If the system has no such field, put `REF BY: [Name]` at the start of the client notes so it is searchable.
- A **discount or credit item** named "Referral credit $20" so every use appears on sales reports. Do not use a generic "discount" line; you will not be able to total it later.
- A **monthly filter or export**: new clients with source = Client referral.

Software selection in general is covered in [../grooming-marketing-software-stack/_overview.md](../grooming-marketing-software-stack/_overview.md).

## Level 3: dedicated referral software (multi-location or 1,000+ clients)

Standalone tools (Referral Rock is the vendor whose pet-care guide is cited throughout this folder; there are others) give every client a personal link, track clicks and bookings and issue rewards automatically. [Referral Rock's own recommendation](https://referralrock.com/blog/pet-care-referral-program/) is a personal link for each client from the first visit with no signup or password, a single central list of credits, and notifications to the sharer at three stages (friend booked, kept the appointment, visit completed). Set yours to one notice after the visit, with no friend's name, pet or details. Remember this is a vendor describing its own product category. Pricing was not verified; expect a monthly subscription and check whether it integrates with your booking system, because a link that cannot see completed appointments still needs manual confirmation.

Worth it when: several locations need one rule set, rewards must be reconciled across stores, or the front desk cannot reliably ask every new client. Not worth it for a solo groomer with 150 clients.

## Codes, links and QR without paying for anything

| Method | Setup | Tracking quality |
|---|---|---|
| Name at booking | Intake question | Good if staff always ask |
| Pre-named card | Write referrer's name on each card | Good; card is physical proof |
| Personal code | Client's surname + pet (e.g. `SMITH-BELLA`) entered in the booking form's promo or notes field | Good; works online |
| QR to booking page | Free QR generator pointing at the booking page with the "Who can we thank?" question | Fair; depends on the friend typing the name |
| Per-client link | Needs Fresha-style or dedicated software | Best; automatic |

## The 15-minute weekly routine

Pick a fixed slot (for example Monday before the first dog).

1. Pull last week's new clients. For any with a blank source, text or ask at the next visit: "Who can we thank?"
2. For each referred client whose first groom is completed and paid: issue the referrer's credit (not to a vet or clinic staff), note it on the account, log it in the sheet.
3. Send the reward-earned text ([scripts-and-cards.md](scripts-and-cards.md)).
4. Check last week's referred clients for a rebooked next appointment. If none, send a rebook nudge to those who opted in to marketing texts, or phone ([../rebooking-and-retention/_overview.md](../rebooking-and-retention/_overview.md)).
5. Count cards handed out and asks made (tally marks at the desk work). No asks means no referrals next month.

Monthly, add 10 minutes: total the numbers in [benchmarks.md](benchmarks.md) and list the top five referrers.

## Controls against leakage and abuse

- Credit is issued only by the owner or manager, only after payment.
- One reward per new household; match on address and phone, not just name.
- Credits appear as a named line item so they can be audited against the sheet.
- Outstanding credits are a liability. Total them quarterly; if the balance exceeds about one week of revenue (unsourced rule of thumb), add or enforce an expiry date going forward.
- Remove clients who have moved away or whose pet has died from referral reminder messages, as [Referral Rock also advises](https://referralrock.com/blog/pet-care-referral-program/). A "send us a friend!" text to a grieving owner is a reputational cost.

## How a groomer makes money with this

- Build the sheet today and back-fill the last 90 days of new clients by asking them who sent them. You will usually find referrals you never thanked; thank them now with a credit and you have relaunched the program with goodwill.
- Create the named "Referral credit" discount in your POS so that cost is visible. Programs get cancelled when owners fear they are "giving away too much"; a real number, about 12% of those clients' first-year revenue in the salon base case ([revenue-impact.md](revenue-impact.md)), ends the fear.
- Use the source report to compare channels: referred clients' rebook rate and average ticket against Google, Yelp and ad clients. Move money toward whichever source produces clients who stay ([../marketing-budget-and-channel-mix/_overview.md](../marketing-budget-and-channel-mix/_overview.md)).
- Do not buy referral software until the spreadsheet shows at least 5 to 10 referred clients a month (unsourced threshold). Below that, the weekly routine is cheaper than any subscription.
