---
title: Paid Search Mistakes and Failure Modes
domain: marketing
type: paid-search
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [google-ads-account-structure.md, keywords-and-negatives.md, conversion-tracking.md, landing-pages.md, budget-and-bidding.md, performance-max-and-smart-campaigns.md, local-services-ads.md, ../booking-funnel/missed-calls-and-speed-to-lead.md, ../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Paid Search Mistakes

Fourteen failure modes, roughly in order of how much money they waste in a small local account. Each has a symptom you can see, the cause, and the fix. Waste estimates are unsourced unless linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Setup mistakes

### 1. Letting the signup flow build the campaign
**Symptom:** a campaign labeled Smart or Performance Max, "keyword themes" instead of keywords, few visible search terms.
**Cause:** Google's simplified onboarding. Google's own help page now describes Smart campaigns as upgraded to Performance Max ([Google](https://support.google.com/google-ads/answer/7457632?hl=en)).
**Fix:** build a standard Search campaign in the full interface ([google-ads-account-structure.md](google-ads-account-structure.md)); run both two weeks; keep the cheaper per booked appointment.

### 2. "Presence or interest" location targeting
**Symptom:** clicks in the location report from other cities or states.
**Cause:** the default targets people in or interested in your area ([Google](https://support.google.com/google-ads/answer/1722038?hl=en)).
**Fix:** switch to Presence. Check the "user location" report, not the "matched location" report.

### 3. Display Network and search partners left on
**Symptom:** thousands of impressions, click-through under 1%, clicks from apps and unknown sites.
**Fix:** untick both in campaign settings.

### 4. Radius too wide
**Symptom:** callers ask "where are you?" and do not book. Mobile groomers decline leads.
**Fix:** target ZIPs holding 80% of current clients. Under pay-per-lead you pay for the lead regardless ([Google](https://support.google.com/localservices/answer/7195435?hl=en)).

## Keyword mistakes

### 5. Broad match with no negatives
**Symptom:** search terms such as "dog grooming school", "how to groom a poodle", "grooming jobs near me", "dog clippers".
**Fix:** phrase and exact only; paste the negative list in [keywords-and-negatives.md](keywords-and-negatives.md).

### 6. Never reading the search terms report
**Symptom:** cost per lead drifts up month after month.
**Cause:** matching loosens over time, and a share of queries is hidden anyway (about 40% on average in one analyst's sample, [Search Engine Land](https://searchengineland.com/google-hiding-search-data-advertisers-profiting-446372)), so the visible part is all you can police.
**Fix:** 15 minutes weekly.

### 7. Brand and non-brand mixed
**Symptom:** a wonderful-looking 30% conversion rate and $8 cost per lead, yet few new faces.
**Cause:** existing clients searching your name click the ad to find your number.
**Fix:** separate brand campaign; add your name as a negative in non-brand; judge on non-brand.

### 8. Accepting every recommendation
**Symptom:** the "optimization score" rises along with spend; new broad keywords and raised budgets you did not add.
**Cause:** auto-applied recommendations. Since September 2026 Google has also been moving campaigns that use campaign-level broad match or automatically created assets to AI Max ([Google](https://blog.google/products/ads-commerce/dsa-upgrade-to-ai-max-2026/)).
**Fix:** turn off auto-apply. Optimization score measures adoption of Google's suggestions, not your profit (model knowledge).

## Measurement mistakes

### 9. No conversion tracking, or tracking the wrong thing
**Symptom:** either zero conversions, or hundreds because page views and direction clicks count.
**Cause:** setup skipped or defaults accepted.
**Fix:** bookings and qualified calls as the only primary conversions ([conversion-tracking.md](conversion-tracking.md)). Automated bidding aimed at junk conversions buys junk efficiently.

### 10. Trusting platform numbers without reconciling
**Symptom:** the dashboard shows 40 conversions; the booking system shows 12 new clients.
**Fix:** monthly reconciliation plus "how did you hear" at intake ([how did you hear](../marketing-analytics-attribution/how-did-you-hear.md)).

### 11. Smart Bidding on too little data
**Symptom:** wild swings, $12 clicks, or the campaign stops spending after you set a target.
**Cause:** target CPA with five conversions a month. Google permits it, but suggests at least 30 conversions before judging results ([Google](https://support.google.com/google-ads/answer/6268632?hl=en)).
**Fix:** maximize clicks with a CPC cap until volume exists.

## Funnel mistakes

### 12. Sending clicks to the homepage
**Symptom:** click-to-lead rate under 8% against a pet-category average around 16% ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)).
**Fix:** matching service page with price, rating, tap-to-call and Book button on the first screen ([landing-pages.md](landing-pages.md)).

### 13. Nobody answers the phone
**Symptom:** call conversions recorded, few bookings; missed calls cluster mid-morning and mid-afternoon when groomers are busiest.
**Cause:** the groomer is the receptionist. Under pay-per-lead, a missed call where the caller waits more than 20 seconds is still a charged lead ([Google](https://support.google.com/localservices/answer/7195435?hl=en)).
**Fix:** ad schedule limited to answered hours; missed-call text-back; online booking; a part-time desk ([missed calls and speed to lead](../booking-funnel/missed-calls-and-speed-to-lead.md)).

### 14. Advertising a full book
**Symptom:** staff tell ad callers "our next opening is in five weeks".
**Fix:** the capacity gate in [frameworks.md](frameworks.md). Pause and raise prices. More stop signs: [when-not-to-run-ads.md](when-not-to-run-ads.md).

## Strategy and vendor mistakes

- **Quitting after two weeks.** Seventy clicks cannot tell you anything about a channel. Give a clean setup 30 days and about 150 clicks before judging.
- **Never quitting.** Twelve months of spend with no cost-per-new-client figure.
- **Leading with a discount.** "$20 off" in every headline attracts one-visit bargain seekers and lowers the rebooking rate that the whole return depends on ([revenue-impact.md](revenue-impact.md), [discounting rules](../offers-pricing-psychology/discounting-rules.md)).
- **Chasing position one.** The top spot costs the most per click; cost per new client is the goal.
- **Bidding on competitors' names by accident** through broad match, or deliberately without a budget cap.
- **Using a competitor's name in ad text.** Google allows it as a keyword but restricts direct competitors from using a trademark in the ad after the owner complains ([Google policy](https://support.google.com/adspolicy/answer/6118?hl=en)). See [competitor-and-brand-bidding.md](competitor-and-brand-bidding.md).
- **Clicking your own ads** to check them. Use the Ad Preview tool.
- **Not owning the account.** An agency-owned account leaves with the agency ([agency contracts and red flags](../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md)).
- **Management fee larger than the media budget.** $500 a month to manage $400 of ads.
- **Ignoring the Local Services migration emails.** Accounts are moved automatically with 14-day and 7-day notices, and historical performance reports do not carry over; download them first ([Google](https://support.google.com/google-ads/answer/17213585)).
- **Expecting to dispute bad leads.** Manual disputes are gone in the new pay-per-lead product; credits are automatic only ([Google](https://support.google.com/google-ads/answer/17325352)).
- **Leaving old call-only ads running.** They stop serving in February 2027 ([details](ad-copy-and-assets.md)).
- **Unsupported claims.** "Best groomer in town", fake urgency, prices not honored at the counter. See [pricing and fee disclosure](../legal-compliance/pricing-and-fee-disclosure.md).

## Ten-minute account audit

Open the account and answer yes or no.

1. Is the campaign type Search (not Smart)?
2. Are Display and search partners off?
3. Is location set to Presence?
4. Does the user-location report show only your ZIPs?
5. Are all keywords phrase or exact?
6. Is there a negative list of 50+ terms?
7. Was the search terms report reviewed in the last 14 days?
8. Are brand keywords in their own campaign?
9. Are the only primary conversions bookings and qualified calls?
10. Do platform conversions reconcile within about 20% of booking-system new clients?
11. Does the ad land on a matching service page with price and tap-to-call?
12. Does the ad schedule match answering hours?
13. Are auto-applied recommendations off?
14. Do you have admin access in your own name?

Each "no" is a leak. Fix from the top.

## How a groomer makes money with this

- Run the ten-minute audit today. In a neglected account, fixing items 2, 3, 5 and 6 alone commonly recovers a fifth to a third of spend (unsourced estimate): $120-$200 a month on a $600 budget, redirected to real leads.
- Fix the phone before the ads. A shop converting 35% of leads instead of 65% pays almost twice as much per new client ([revenue-impact.md](revenue-impact.md)).
- Demote junk conversions and look at the real cost per lead, even if it hurts.
- Pause when full. The cheapest ad dollar is the one not spent on a lead you cannot serve.
- Put a 30-day review in the calendar so the account is neither abandoned early nor left running blind.
