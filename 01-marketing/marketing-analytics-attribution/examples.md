---
title: Worked Examples — Attribution in Four Grooming Businesses
domain: marketing
type: marketing-analytics-attribution
angle: examples
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [kpi-dashboard.md, attribution-models-and-limits.md, how-did-you-hear.md, call-and-booking-attribution.md, revenue-impact.md, by-business-type.md, ../customer-lifetime-value-unit-economics/worked-models.md, ../paid-search/budget-and-bidding.md, ../referrals-word-of-mouth/examples.md, ../direct-mail-offline/eddm-and-postcards.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Examples

No published, verifiable case study of a grooming business's attribution system was found during research, so the four scenarios below are **hypothetical**, built to show the method with realistic arithmetic. Ticket and visit figures are unsourced estimates. Two published data points from other industries follow at the end.

## Example 1 (hypothetical): Salon discovers what the Yelp ads were buying

**Setup.** Two-groomer salon, about 30 new clients a month, average first ticket $80. Spending $350 a month on Yelp ads for a year because the Yelp dashboard reports 40 to 50 "leads" a month (calls, clicks, direction requests).

**What they did.**
1. Added a required source field with the 10-option list.
2. Put a $3 tracking number on the Yelp profile only.
3. Tagged every tracked call new or existing for 90 days.

**90-day result.**

| View | Count |
|---|---|
| Yelp dashboard "leads" | 131 |
| Calls to the Yelp tracking number | 46 |
| of which new callers | 14 |
| New clients who showed, tracked to the number | 6 |
| New clients answering "Yelp" | 5 |

Working number: 5 to 6 new clients for $1,050, or $175 to $210 each, against a shop-wide blended cost of about $40.

**Decision.** Paused Yelp ads for four weeks while keeping the free Yelp page. Total new clients in the pause month: 31, in line with the prior average. Cancelled. $4,200 a year freed.

**Lesson.** Platform "leads" included regulars looking up the phone number. The tracking number plus new/existing tagging showed the real count; the 90-day count at $175 or more per client justified the cut. The pause month did not prove it: with about 30 new clients a month, losing 2 would be invisible. It only ruled out a large loss.

## Example 2 (hypothetical): Mobile groomer measures the van

**Setup.** One van, owner-operator, about 12 new clients a month, $110 average groom. $3,800 spent on a wrap 14 months ago. Considering $500 a month in Google Ads to fill Tuesdays.

**What they did.**
1. Added "Saw the van" to the source list, with ZIP on every lead.
2. Put a tracking number and `yourvan.com/van` vanity URL on the wrap (decals over the old number).
3. Logged for one quarter.

**Quarter result (36 new clients).**

| Source | New clients | Share | In home zone |
|---|---|---|---|
| Neighbor / friend | 15 | 42% | 14 |
| Saw the van | 9 | 25% | 9 |
| Google (searching for a groomer) | 7 | 19% | 3 |
| Nextdoor | 3 | 8% | 3 |
| Other / unknown | 2 | 6% | 1 |

Nine van-sourced clients a quarter is 36 a year. Using a hypothetical $600 first-year revenue per retained mobile client and 60% retention, that is about $13,000 from a $3,800 asset, counted over each client's own first 12 months. About half would arrive within the calendar year ([why](revenue-impact.md)). And every van client was inside the home zone, because the van is seen where it works.

**Decision.** Skipped the broad Google Ads test. Spent $180 on door hangers for the ten houses around each Tuesday stop, with the van tracking number, and added a referral card to each visit. Google search clients were mostly outside the zone, so the free listing's service area was tightened.

**Lesson.** For mobile, source by zone matters more than source alone.

## Example 3 (hypothetical): Home-based groomer with a notebook

**Setup.** Solo groomer, full book, 4 to 6 new clients a month replacing natural attrition. No ads. Pays $29 a month for a directory listing and spends about three hours a week on Instagram.

**What they did.** One spreadsheet: date, client, source, referrer name, fit score (1 to 3). Twelve months.

**Year result (58 new clients).**

| Source | New clients | Average fit score |
|---|---|---|
| Named referrer | 34 | 2.7 |
| Vet clinic (one clinic) | 9 | 2.4 |
| Google listing | 8 | 1.9 |
| Instagram | 4 | 2.0 |
| Paid directory | 1 | 1.0 |
| Unknown | 2 | |

Seven households produced 21 of the 34 referrals.

**Decision.** Cancelled the directory ($348 a year). Cut Instagram to one post a week. Sent the seven households a handwritten note and a free add-on; sent the vet clinic a thank-you card with no gift, because nothing of value should go to a vet or clinic staff for referrals. Used the waiting list to raise prices ([price-increase-playbook.md](../offers-pricing-psychology/price-increase-playbook.md)).

**Lesson.** At tiny volume, the referrer's name is the most valuable field, and a year of patient logging beats any monthly report.

## Example 4 (hypothetical): Three-location group finds a front-desk problem, not a marketing problem

**Setup.** Three salons, shared brand ads of $4,500 a month, allocated equally. Location C "underperforms" and its manager wants more ad budget.

**What they did.** Added store codes to UTMs, tracking-number pools and the lead log; built the location league table.

**Month result.**

| | A | B | C |
|---|---|---|---|
| New-client leads | 88 | 81 | 85 |
| New clients (showed) | 51 | 47 | 27 |
| Lead-to-client rate | 58% | 58% | 32% |
| Cost per new client (allocated) | $29 | $32 | $56 |
| Missed-call rate | 11% | 13% | 34% |
| Source capture rate | 94% | 91% | 63% |

**Decision.** No extra ad budget. Location C got a call-answering fix and front-desk coaching ([missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md), [front-desk-training](../sales-phone-scripts/front-desk-training.md)). If C reached the others' 58% rate on the same 85 leads, that would be 49 new clients, 22 more a month at no added media cost.

**Lesson.** Leads were equal; conversion was not. Without per-location lead counts, the group would have bought more leads for a desk that was not answering.

## Published data points (other industries)

- **Refine Labs (B2B agency).** Comparing software attribution with a mandatory "how did you hear about us" field on 620 conversions, the firm found software credited 78% to web search while 85% of self-reported mentions cited social, podcast, word of mouth or community sources ([Refine Labs](https://www.refinelabs.com/blog/attribution-mirage)). Relevance: supports asking the question; the percentages do not transfer to a salon.
- **PYMNTS Intelligence (526 US SMBs).** Businesses formally tracking customer sources were more likely to report 2025 revenue growth (51%) than those using informal observation (34%) or nothing (22%); the report notes this is not proof of cause ([PYMNTS](https://www.pymnts.com/smbs/2026/small-businesses-that-track-customer-sources-report-stronger-growth/)).

## How a groomer makes money with this

- Copy Example 1 for any paid listing or directory: a tracking number (about $3 extra on a $40 to $50 monthly plan), 90 days of new/existing tagging, then compare the cost per new client with your allowable figure before renewing.
- If you run a van, add the van source option and ZIP field this week and aim marketing at the streets you already serve.
- If you are small and full, log referrer names for a year and reward the handful of households that actually send clients.
- If you have more than one site, compare lead-to-client rates before granting any location more ad budget.
