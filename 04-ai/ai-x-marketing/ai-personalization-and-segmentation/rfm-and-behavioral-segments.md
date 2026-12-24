---
title: RFM and behavioral segments for a grooming client list
domain: ai
type: ai-personalization-and-segmentation
angle: rfm-and-behavioral-segments
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, llm-segmentation-from-a-csv.md, offer-matching.md, small-list-limits.md, ../predictive-analytics-and-churn/_overview.md, ../../../01-marketing/email-sms-marketing/segmentation.md, ../../../01-marketing/lapsed-customer-reactivation/lapsed-segmentation.md, ../../../02-pet-grooming/recurring-revenue-programs/maintenance-schedule-by-coat.md, ../../../03-pet-marketing/rebooking-and-retention/churn-diagnosis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# RFM and behavioral segments for a grooming client list

RFM scores each client on three things: how recently they bought (Recency), how often (Frequency) and how much they spend (Monetary). Each is usually scored 1 to 5, with 5 best, and the cutoffs are yours to set ([Shopify](https://www.shopify.com/blog/rfm-analysis), [Pipedrive](https://www.pipedrive.com/en/blog/what-is-rfm)). It is the cheapest segmentation method that works, and it needs only three columns that every grooming system already holds.

Standard RFM was built for retail, where any purchase date is good news. Grooming is different in two ways, and both change how you score:

1. **Visits run on a cycle.** A doodle on a 6-week schedule who last came 50 days ago is about a week late: worth a nudge, not a win-back. A short-coated lab on a 12-week schedule who last came 50 days ago is early. Score recency against each pet's own cycle, not against the calendar.
2. **A future booking beats any score.** A client with an appointment on the books is not at risk, whatever the last-visit date says. Always carry a `has_future_appt` flag and exclude those clients from every rebook or win-back send.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The columns to export

| Column | What it is | Where it comes from |
|---|---|---|
| `client_id` | Your system's ID, no name needed | Client export |
| `last_visit` | Date of last completed groom | Appointment history |
| `visits_12m` | Completed grooms in the last 12 months | Appointment history |
| `spend_12m` | Paid total in the last 12 months, tips excluded | Sales report |
| `usual_interval_days` | Middle value of the gaps between the last 4 visits (gaps of 40, 45 and 60 days give 45); if fewer than 3 visits, use the coat default below | `=MEDIAN()` on the gaps, or let the assistant do it ([llm-segmentation-from-a-csv.md](llm-segmentation-from-a-csv.md)) |
| `has_future_appt` | Yes / no | Calendar |

Coat defaults when a client has too little history (unsourced estimate; refine with [maintenance-schedule-by-coat.md](../../../02-pet-grooming/recurring-revenue-programs/maintenance-schedule-by-coat.md)): doodles, poodles, bichons and other continuously growing coats 42 days; double coats 70 days; short coats 84 days.

This compares each client with their own habit, so a doodle that always comes every 10 weeks scores as on schedule. Find those separately: where `usual_interval_days` is more than 1.3 times the coat default, raise the shorter cycle in person at checkout.

## Scoring with fixed bands, not quintiles

Textbook RFM ranks the list and cuts it into fifths. On a 300-client list that puts 60 people in each band whether or not they behave differently, and the cut points move every month. Use fixed bands instead. They are stable, they mean something, and staff can remember them.

**Recency uses a cycle ratio:** `days since last visit / usual_interval_days`.

| Score | Recency (cycle ratio) | Frequency (visits in 12 months) | Monetary (average ticket vs shop median) |
|---|---|---|---|
| 5 | 1.0 or less (on schedule) | 10 or more | 1.3x or more |
| 4 | 1.01 to 1.3 | 7 to 9 | 1.1x to 1.29x |
| 3 | 1.31 to 2.0 | 4 to 6 | 0.9x to 1.09x |
| 2 | 2.01 to 4.0 | 2 to 3 | 0.7x to 0.89x |
| 1 | over 4.0, or over 365 days | 1 | under 0.7x |

Monetary uses average ticket, because 12-month spend mostly repeats the frequency score. Average ticket adds new information: dog size, coat work and add-ons.

Google Sheets formulas, assuming row 2 holds `last_visit` in C, `visits_12m` in D, `spend_12m` in E, `usual_interval_days` in F, and the shop median ticket in `$K$1`:

```
Cycle ratio (H):  =(TODAY()-C2)/F2
R score (I):      =IF(TODAY()-C2>365,1,IFS(H2<=1,5, H2<=1.3,4, H2<=2,3, H2<=4,2, TRUE,1))
F score (J):      =IFS(D2>=10,5, D2>=7,4, D2>=4,3, D2>=2,2, TRUE,1)
Avg ticket (L):   =IF(D2=0, 0, E2/D2)
M score (M):      =IFS(L2/$K$1>=1.3,5, L2/$K$1>=1.1,4, L2/$K$1>=0.9,3, L2/$K$1>=0.7,2, TRUE,1)
```

## Seven segments that are worth acting on

Do not use all 125 R-F-M combinations. Collapse them. The shares below are a guess at a typical shop (unsourced estimate); your own split is the number that matters. Every text or email in the last column goes only to clients opted in to marketing on that channel who have not opted out; call the others.

| Segment | Rule | Typical share | What to do |
|---|---|---|---|
| Regulars | R 4-5 and F 4-5, or F 3 if the usual interval is 70 days or more (a 12-week lab can only make 4 or 5 visits) | 25-35% | No discounts. Standing appointments, early holiday access, referral ask |
| High-ticket regulars | Regulars with M 4-5 | 8-12% | Hand-written thank-you, first pick of December slots, membership offer |
| Stretchers | R 3, F 3-5 | 10-15% | They come, but late. Rebook nudge tied to coat condition, not price |
| New, not yet returned | 1 lifetime visit, ratio under 2.0 | 8-12% | Second-visit sequence. The highest-leverage segment in most shops |
| Occasional | Everyone else with R 3-5 and more than 1 lifetime visit | 15-20% | Seasonal prompts (de-shed, holiday), do not chase monthly |
| Lapsing | R 2 (ratio 2 to 4) | 10-15% | Win-back in two steps: reason-to-return first, incentive second |
| Lost | R 1 | 10-20% | One last low-cost message, then stop marketing to those who do not answer |

Clients with `has_future_appt = yes` drop out of Stretchers, New, Occasional, Lapsing and Lost automatically.

## Behavioral segments that RFM misses

RFM tells you who is valuable and who is drifting. It does not tell you what to say. Add these flags as separate columns; each is a yes/no that a spreadsheet or an LLM can compute from appointment and sales history.

| Flag | Rule of thumb | Why it pays |
|---|---|---|
| `addon_buyer` | Bought any add-on in 2 of last 4 visits | Offer the next add-on up, never a base-price discount |
| `never_addon` | 4+ visits, zero add-ons | Test one low-priced trial add-on at check-in |
| `discount_only` | 3 of last 4 visits used a promo code | Stop sending promos between visits; they are training you |
| `no_show_risk` | 2+ no-shows or late cancels in 12 months | Deposit required; exclude from last-minute fill offers |
| `flexible_day` | Has booked on 3+ different weekdays | First call for slow-day and cancellation-fill texts |
| `multi_pet` | 2+ active pets | Same-day bundle; one household message, not one per pet |
| `matting_history` | Groomer notes mention matting or a shave-down twice | Shorter-cycle program pitch, framed on comfort |
| `senior_pet` | Age 7+ (5 to 6+ for large and giant breeds) | Gentle-handling message; longer slot; see the pet-specific type below |
| `zone` (mobile) | ZIP or neighborhood | Route-density offers |

Pet-level message content for these flags (breed, age, birthday) is covered in [personalized-pet-owner-messaging](../../ai-x-pet-marketing/personalized-pet-owner-messaging/_overview.md). This file stops at deciding who is in which group.

## Worked example: a 3-groomer salon

Assumptions (unsourced estimates): $35,000 a month, $75 average ticket, about 467 grooms a month, 650 active clients in the last 12 months.

After scoring, the owner finds:

| Segment | Clients | Finding |
|---|---|---|
| Regulars | 205 | 205 clients produce roughly 60% of revenue |
| New, not yet returned | 70 | 70 first-timers in the last 90 days have no second booking |
| Stretchers | 85 | Average ratio 1.6: usually a 6-week dog, now at 9 to 10 weeks |
| Lapsing | 80 | |
| Lost | 110 | Still receiving every promo text |
| Occasional | 100 | |

Three decisions fall out of the table without any further AI:

- **Stop texting the 110 Lost clients.** At roughly $0.02 to $0.04 per SMS segment (unsourced estimate; check your plan), four promos a month to 110 dead numbers is a small cost, but people who left long ago are the likeliest to opt out or report the text as spam.
- **Move 85 Stretchers one week closer to schedule.** A 6-week dog arriving at 9.5 weeks makes 5.5 visits a year. At 8.5 weeks it makes 6.1. That is 0.6 extra visits x $75 x 85 clients = about $3,800 a year of revenue if every one of them shifted; at a realistic one in four, about $950, of which the salon keeps about $410.
- **Put the 70 New clients in a second-visit sequence.** If 10 more of them come back and stay at 6 visits a year, that is 10 x 6 x $75 = $4,500 of annual revenue from one cohort, about $1,900 of it kept.

## Refresh rhythm

Segments decay. Re-score on the first Monday of each month; it takes about 20 minutes once the sheet exists, or one prompt if you use the method in [llm-segmentation-from-a-csv.md](llm-segmentation-from-a-csv.md). Tag each client in your grooming software with the segment name so that filters and mass messages can use it. Whether your software supports custom tags and filtered sends is covered in [tools-and-vendors.md](tools-and-vendors.md).

## How a groomer makes money with this

1. Export the columns today and score the list with the formulas above. One hour, no new software.
2. Add the `has_future_appt` flag and exclude those clients from every rebook and win-back send. It stops the most embarrassing message you can send.
3. Count the "New, not yet returned" segment first. It is usually the largest pool of money on the list, and a second-visit sequence costs nothing in discounts.
4. Suppress the Lost segment from routine promos and send its opted-in clients one last message. Take anyone who does not answer off the marketing list, but keep the record and any opt-out on it.
5. Never send a discount to Regulars. Give them access and recognition instead; the reasoning and the math are in [offer-matching.md](offer-matching.md).
6. Re-score monthly and track how many clients moved from Stretchers to Regulars. That movement is the result, not the open rate. See [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).
