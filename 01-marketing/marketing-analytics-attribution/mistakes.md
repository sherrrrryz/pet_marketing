---
title: Tracking and Attribution Mistakes and How to Fix Them
domain: marketing
type: marketing-analytics-attribution
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [metrics.md, attribution-models-and-limits.md, how-did-you-hear.md, utm-conventions.md, call-and-booking-attribution.md, kpi-dashboard.md, ../paid-search/mistakes.md, ../booking-funnel/mistakes.md, ../customer-lifetime-value-unit-economics/mistakes.md, ../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and Failure Modes

Ordered roughly by how much money each one costs a small grooming business (unsourced ranking).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. No source on the client record
**Looks like:** "Most of our clients come from Google, I think."
**Cost:** Every budget decision is a guess; referrers go unthanked.
**Fix:** Required field plus a scripted ask ([how-did-you-hear.md](how-did-you-hear.md)). This is the whole foundation.

## 2. Counting clicks, likes and impressions as results
**Looks like:** Renewing an ad because it got 4,000 impressions and 60 clicks.
**Cost:** Paying for attention that never books. Even Google's "Calls" figure on the Business Profile is button taps, not conversations ([Google Business Profile Help](https://support.google.com/business/answer/9918094?hl=en)).
**Fix:** One conversion definition: a new client who showed up. Everything else is a diagnostic.

## 3. Mixing regulars with new clients
**Looks like:** A call-tracking report showing 140 calls from the website number, treated as 140 leads.
**Cost:** Channels look three or four times better than they are, since regulars call and click too (unsourced multiple).
**Fix:** Tag every call and booking new or existing; attribute new clients only.

## 4. Believing each platform's own count
**Looks like:** Google Ads claims 19 conversions, Meta 11, Yelp 9; the shop had 26 new clients in total.
**Cost:** Overspending on whichever dashboard is most flattering.
**Fix:** Monthly reconciliation against your own list ([attribution-models-and-limits.md](attribution-models-and-limits.md)).

## 5. Crediting Google for brand searches
**Looks like:** "Google" is 60% of answers, so referrals seem minor.
**Cost:** Under-investing in word of mouth, partners and signage; paying for ads on your own name.
**Fix:** The follow-up "searching for a groomer, or for us by name?" and separate brand from category in reports.

## 6. Deciding on tiny numbers
**Looks like:** Killing Facebook after a month with one booking; doubling it after a month with five.
**Cost:** Whiplash, and abandoning channels that work on a longer cycle. A 4-of-20 result has a plausible range of roughly 8% to 42% (own calculation; see the models file).
**Fix:** Rolling three-month view and a minimum-data rule before cut-or-grow decisions.

## 7. Untagged or inconsistent links
**Looks like:** GA4 shows `Facebook`, `facebook`, `fb` and `m.facebook.com` as four sources; half of traffic is "Direct".
**Cost:** Website data cannot answer anything.
**Fix:** One Links tab, lowercase, fixed medium list ([utm-conventions.md](utm-conventions.md)). Re-check GBP links after any profile edit.

## 8. Losing the trail at the booking page
**Looks like:** GA4 shows visits and zero bookings, or bookings all attributed to your own website as a "referral".
**Cost:** No booking-level source data; ad platforms optimize toward clicks.
**Fix:** Cross-domain setup with the same tag on both domains ([Google Analytics Help](https://support.google.com/analytics/answer/10071811?hl=en)) or a vendor integration; otherwise rely on the intake field ([tracking-stack-setup.md](tracking-stack-setup.md)).

## 9. Tracking numbers handled carelessly
**Looks like:** A printed number cancelled while postcards are still on fridges; a different number on every directory; numbers owned by a former agency.
**Cost:** Lost calls, listing inconsistency, and being held hostage for your own phone lines.
**Fix:** Own the numbers; keep printed ones alive; restrict tracking numbers to paid and print placements ([call-and-booking-attribution.md](call-and-booking-attribution.md)).

## 10. Accounts owned by someone else
**Looks like:** The web designer's personal Gmail owns GA4; the agency owns the ad account and will not share it.
**Cost:** History and learning vanish when the relationship ends.
**Fix:** Business-owned logins for everything; others are added as users. See [agency-contracts-and-red-flags.md](../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md).

## 11. Collecting data and never deciding
**Looks like:** A handsome dashboard nobody opens; twelve reviews, no changes.
**Cost:** All of the effort, none of the return.
**Fix:** One written decision per monthly review. If a quarter passes with none, shrink the system to the free basics.

## 12. Over-building
**Looks like:** Tag Manager, heatmaps, a $200 attribution tool and a BI dashboard at a shop with 20 new clients a month.
**Cost:** Tool fees and hours with no additional insight; data-driven models have too little to learn from at this volume.
**Fix:** The measurement ladder in [frameworks.md](frameworks.md); spend about 5% to 10% of the marketing budget on measurement (unsourced).

## 13. Ignoring quality by source
**Looks like:** Scaling the channel with the cheapest new clients, who turn out to be one-visit discount seekers.
**Cost:** Full calendar, thin margin, high churn.
**Fix:** Rebook rate by source monthly, second-visit rate quarterly ([cohort-analysis.md](../customer-lifetime-value-unit-economics/cohort-analysis.md)).

## 14. Forgetting the tools have short memories
**Looks like:** Wanting to compare this December with last and finding the data gone.
**Cost:** No seasonal baseline. On a standard GA4 property, the data behind Explorations is kept for either 2 or 14 months depending on a setting ([Google Analytics Help](https://support.google.com/analytics/answer/7667196?hl=en)); many properties sit on the shorter option (model knowledge; check yours).
**Fix:** Change retention; copy monthly figures into your own sheet.

## 15. Buying leads when the book is full
**Looks like:** Steady ad spend with a four-week wait for new clients.
**Cost:** Paying to create a waitlist and disappointed callers.
**Fix:** Watch "days until next open slot"; when it passes about three weeks, cut acquisition spend and work on price ([by-stage.md](by-stage.md)).

## 16. Recording calls without disclosure, or putting personal data in links
**Looks like:** Call recording switched on by default; a UTM containing a client's name.
**Cost:** Legal exposure in all-party-consent states; privacy complaints.
**Fix:** Disclosure greeting or recording off; no personal data in URLs. See [call-and-booking-attribution.md](call-and-booking-attribution.md) and [legal-compliance](../legal-compliance/privacy-laws-by-state.md). Check your state; not legal advice.

## Ten-minute self-audit

Answer yes or no:

1. Does every new client record from last month have a source?
2. Can I state last month's new clients and spend per channel without logging into an ad platform?
3. Are new and existing clients separated in my call and booking counts?
4. Do my GBP website and appointment links carry UTMs right now?
5. Does a test booking show up as a key event in GA4?
6. Do I own the GA4, GBP, ad and call-tracking accounts and numbers?
7. Did I write down a marketing decision last month?
8. Do I know how many days out my next open slot is?

Any "no" in 1 to 3 comes first.

## How a groomer makes money with this

- Run the self-audit today and fix the first "no"; items 1 to 3 alone prevent most wasted spend.
- Reconcile platform claims with your client list before the next renewal conversation and negotiate or cancel from real counts.
- Add the brand-versus-category follow-up so referral and signage investment gets its due.
- Take back ownership of any account or phone number held by a vendor before you need to leave them.
