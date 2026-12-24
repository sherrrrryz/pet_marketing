---
title: Tracking Referrals
domain: marketing
type: referrals-word-of-mouth
angle: tracking-referrals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [metrics.md, tools-and-vendors.md, referral-program-design.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../marketing-automation-crm/booking-software-as-crm.md, ../booking-funnel/new-client-intake.md, ../direct-mail-offline/offline-tracking.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tracking Referrals

If you cannot say who referred whom, you cannot thank, reward, or measure. Tracking is the part owners skip and the reason most informal programs quietly die. The good news: at grooming volumes it is a field, a tag, and a 10-minute weekly routine.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What to capture for every new client

| Field | Example | Why |
|---|---|---|
| Source category | Referral - client | Channel reporting; same list as your other sources, see [`../marketing-analytics-attribution/how-did-you-hear.md`](../marketing-analytics-attribution/how-did-you-hear.md) |
| Referrer name | Megan Ortiz (Birdie) | Who to thank and credit |
| What they said | "Great with nervous dogs" | Your real word-of-mouth triggers |
| Carrier | Card / code / link / just told us | Which mechanism works |
| First completed visit date | 2027-02-11 | Qualifying event |
| Reward status | Friend discount applied; referrer credit issued 2/11; redeemed 3/29 | Payout control |

Separate **client referral** from **partner referral** (vet, pet store, trainer) and from **online review / neighborhood group**. They look similar at intake ("someone recommended you") and are managed in different places; partner sources belong to [`../partnerships-community-marketing/`](../partnerships-community-marketing/cross-promotion-mechanics.md).

## The intake question

Ask it the same way on every channel: phone, web form, online booking, walk-in.

> "Who can we thank for sending you to us?"

This wording presumes a person, which prompts a name rather than "Google". If they say Google or Facebook, follow with: "Did anyone mention us to you before you looked us up?" Many referred clients search your name to find the phone number and would otherwise be logged as search. This is the main reason referral is undercounted in most small-business data (unsourced, widely observed).

Make the field required in online booking if your software allows; a dropdown plus free-text "Referred by (name)".

## Four tracking methods

| Method | Setup | Accuracy | Best for |
|---|---|---|---|
| Ask + record name | Custom field or note in booking software | Good if asked every time | Everyone, as the base layer |
| Printed card with "Referred by ____" | Print run | Good; card physically returns | Offline, older clients, mobile |
| Client code (e.g. `BIRDIE20`) entered at booking | A discount code per client, or one shared code plus name | High | Online booking shops |
| Personal link from referral software | Platform, see [`tools-and-vendors.md`](tools-and-vendors.md) | Highest; automatic | 10+ referrals a month, multi-location |

Layer them. Software links miss the friend who phones; the intake question catches them.

## A spreadsheet that is enough

One tab, one row per referral:

`Date | New client | Pet | Referrer | Referrer's groomer | Carrier | First visit completed? (date) | Friend discount $ | Referrer credit issued (date) | Credit redeemed (date) | Thank-you sent (date) | New client 2nd visit? | Notes`

Second tab: pivot by referrer (count, total credit) and by month (referred new clients, total new clients, share).

## Weekly routine (10 minutes, same day each week)

1. Filter new clients from the past 7 days; confirm each has a source. Chase blanks by text: "Quick question from [Shop]: who told you about us? We like to say thanks."
2. For each referral whose first visit is now completed, issue the referrer credit in the booking system (account credit, package, or a note on the next appointment).
3. Send the thank-you (script in [`scripts-and-templates.md`](scripts-and-templates.md)).
4. Update the sheet.
5. Glance at credits issued more than 6 months ago and unredeemed; a reminder is a reason to rebook.

The standard to hold: **credit and thanks within 48 hours of the friend's first visit.** A late or forgotten reward is worse than no program.

## Attribution rules to decide once

- **Two people claim the same friend:** first name given at intake wins; if both are loyal clients, credit both. It costs one extra credit and buys goodwill.
- **Referred through a partner and a client:** log both, reward the client, tally the partner. Never send a reward to a vet, clinic or clinic employee ([rules](../legal-compliance/vet-referral-fees-and-co-venture-rules.md)).
- **Friend forgot to mention it until visit two:** honor it.
- **Same household / new pet:** not a referral; it is an additional pet.
- **Former client returning:** not a referral; it is a reactivation (see [`../lapsed-customer-reactivation/_overview.md`](../lapsed-customer-reactivation/_overview.md)).
- **Client refers their own new address or a roommate at the same address:** owner's discretion; default no.

## Preventing abuse without paranoia

At a local grooming shop real fraud is rare, because a dog has to physically show up. The practical controls:

- Reward only on a completed, paid first groom.
- Match new clients against existing phone, email and address.
- One credit per visit so nobody stacks five onto one bill.
- Coupon-site rule: codes posted on public deal sites are void. Check by searching your shop name plus "coupon" occasionally.
- Keep the owner, not the referrer's own groomer, as the one who issues credits if staff are paid per referral.

## What good tracking lets you do

- Thank people by name, which is what generates the second referral.
- Find your top 10 referrers and treat them differently (see the CLV x CRV grid in [`frameworks.md`](frameworks.md)).
- Compare referred clients with other sources on second-visit rate, visit frequency and ticket (see [`../customer-lifetime-value-unit-economics/cohort-analysis.md`](../customer-lifetime-value-unit-economics/cohort-analysis.md)).
- Draw referral chains: who referred the client who referred three more. Referred customers refer 31%-57% more than others ([AMA](https://www.ama.org/2026/03/02/referral-contagion-capturing-the-full-roi-of-referral-programs/)); your sheet will show whether that holds for you.

## Multi-location notes

- Same source list and field names at every site; one shared sheet or the platform's report.
- Record the referrer's home location and the friend's location: cross-location referrals are common when friends live across town, and both managers want credit.
- Credits must be redeemable at any location or clients will find out the hard way.

## How a groomer makes money with this

- Add the source and referrer fields today and backfill the last 90 days of new clients by text; you will likely find referral is already your largest source and you have thanked nobody.
- Hypothetical: backfilling reveals 22 referred clients from 15 referrers last quarter. Fifteen thank-you notes with a $10 add-on voucher cost about $60. If they prompt 3 truly extra clients, that is 3 x $146 = $438 of first-year contribution, less $120 in normal rewards and the $60, or about $258.
- Run the weekly routine without fail; the 48-hour thank-you is the cheapest repeat-referral tactic you have.
- Use the "what they said" column to rewrite your website headline in clients' own words (see [`../copywriting-persuasion/voice-of-customer-copy.md`](../copywriting-persuasion/voice-of-customer-copy.md)).
