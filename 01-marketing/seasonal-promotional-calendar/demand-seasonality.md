---
title: Demand Seasonality for an Appointment-Based Local Service
domain: marketing
type: seasonal-promotional-calendar
angle: demand-seasonality
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [fundamentals.md, weather-and-regional-calendars.md, frameworks.md, benchmarks.md, metrics.md, tools-and-vendors.md, slow-season-tactics.md, peak-season-yield.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../market-research-segmentation/local-market-sizing.md, ../../02-pet-grooming/capacity-scheduling/, ../../03-pet-marketing/]
sourcing: mixed
last_updated: 2026-12-24
---

# Demand Seasonality

## What the evidence does and does not say

Two passes looked for published monthly appointment data for US or Canadian groomers and found none. What exists is trade-press experience, vendor blog posts and the neighboring data below. Treat the table below as a hypothesis to test against your own bookings.

| Period | Claim | Source and quality |
|---|---|---|
| Mid-Nov to Dec 24 | Busiest stretch of the year; one vendor says volume rises 30-50% | Veteran salon owner in [Groomer to Groomer](https://www.groomertogroomer.com/?p=10259) (experience); the 30-50% figure is from a [Revelation Pets blog](https://www.revelationpets.com/blog/how-to-maximize-pet-grooming-appointments-before-the-holidays) with no data source given — treat as unverified |
| January-February | Slowest stretch; phones quiet | [Groomer to Groomer, 2017](https://www.groomertogroomer.com/setting-winning-winter-grooming-season/) (experience); [Franpos blog](https://franpos.com/grooming-slow-season) puts the thinnest four weeks between about Jan 10 and Feb 20 (vendor rule of thumb, no data) |
| Spring | Overdue, matted dogs and Christmas puppies arrive as it warms; shedding season for double coats | [Groomer to Groomer](https://www.groomertogroomer.com/it-happens-every-spring/) (experience, no numbers); [AKC on shedding](https://www.akc.org/expert-advice/health/dog-shedding-what-to-expect-and-how-to-manage-it/) |
| Summer | **Contested.** DaySmart describes a "summer slowdown" as clients travel; Franpos rates June-July strong with a shallow August dip; multi-service vendors call summer busy (boarding and daycare included) | [DaySmart](https://www.daysmart.com/pet/blog/summer-business-ideas/), [Franpos](https://franpos.com/grooming-slow-season) — vendor opinion |
| Late summer | Square reports appointment businesses in beauty also see a late-summer lull | [Square, June 2024](https://squareup.com/us/en/townsquare/beauty-industry-blogs) (beauty, not grooming) |

**Neighboring data, none of which counts grooming appointments:**

- **Tips.** MoeGo's analysis of 7.9 million appointments has average grooming tips highest in December ($10.86) and strong from November to May, with summer lower ([MoeGo](https://www.moego.pet/blog/the-state-of-tipping-in-pet-care)). Generosity at Christmas may explain some of that.
- **Revenue.** The Census Bureau's unadjusted quarterly revenue for "other personal services", the group that contains pet care, fell 7-12% from the fourth quarter to the next first quarter in each of the five years from 2012-13 to 2016-17 ([FRED](https://fred.stlouisfed.org/data/REV8129TAXABL144QNSA), my calculation). Parking, photofinishing and other services are in the same group, and the figures are old. Human hair and nail services show no consistent dip ([FRED](https://fred.stlouisfed.org/data/REV8121TAXABL144QNSA)), so do not copy a beauty salon's calendar.
- **Jobs.** US pet care employment bottoms in February and tops out in July, but includes boarding and daycare. Monthly table, state figures and limits: [`../../02-pet-grooming/seasonality/demand-calendar.md`](../../02-pet-grooming/seasonality/demand-calendar.md).
- **Opinion.** 52.7% of 127 groomers said they were slower than usual in February 2026 ([The Daily Groomer](https://thedailygroomer.beehiiv.com/p/slow-season-poll-results)).

Revenue, jobs and the poll fit a winter low. Tips and revenue also fit a year-end high; jobs peak in July instead. None measures how far grooming moves, so confidence in any percentage for grooming stays low.

Reasonable reading: the December peak and January-February trough are near-universal in cold and temperate North America. Summer depends on your mix. Shops heavy in double-coated and shave-down breeds in hot climates run busy; shops in affluent vacation-leaving suburbs see holes in July and late August (unsourced inference).

## Google Trends: what it can and cannot tell you

Google Trends shows *relative* search interest scaled 0-100 within the place and period you pick; it is a sample, not counts, and low-volume terms show as zero or as noisy spikes ([Google Trends Help](https://support.google.com/trends/answer/4365533)). I could not retrieve the Trends chart for this file (the site returned a rate-limit error on December 24, 2026), so **no Trends numbers are cited here**. Third-party summaries of Trends data for grooming *products* (clippers, deshedding brushes) describe July-August peaks (Accio trend pages, per search summary, not opened) — that is tool shopping, not appointment demand, so do not lean on it.

Do it yourself in ten minutes:

1. Open trends.google.com, set country, set "Past 5 years".
2. Compare `dog groomer near me`, `dog grooming` and `mobile dog grooming`.
3. Switch the region to your state or province, then your metro if data appears. If the line is jagged or mostly zero, the area is too small — move back up a level.
4. Read only the shape: which months are consistently above and below the line's average in at least four of five years.
5. Note the lead: search interest rises *before* appointments do. If searches climb in early November, your new-client inquiries peak mid-November.

Trends reflects people *searching* — mostly new or switching customers. It says nothing about your regulars, who are the bulk of the book. Use it for acquisition timing (when to raise ad budgets, see [`../marketing-budgeting-planning/annual-marketing-calendar.md`](../marketing-budgeting-planning/annual-marketing-calendar.md)); use your own bookings for capacity planning.

## Build your own seasonal index (one hour)

1. Export two years of completed appointments with date and revenue from your booking software.
2. Count appointments per calendar week (pivot table). Also sum revenue per week.
3. Compute the average week. Divide each week by the average and multiply by 100. That is the **seasonal index**: 100 is average, 130 is 30% above.
4. Average the two years' indexes week by week to damp one-off events (a storm, a vacation, a staff departure). Mark weeks you were closed and exclude them.
5. Add a second column: **requests turned away** or waitlist length, if you log it. A week at index 115 with 20 people turned away is a much bigger peak than the index shows — bookings are capped by capacity, demand is not.
6. Color weeks above 110 (peak) and below 90 (trough).

Hypothetical result for a two-groomer suburban salon in Ohio:

| Weeks | Index | Label |
|---|---|---|
| Jan 10 - Feb 20 | 72-85 | Trough |
| Mar - mid May | 98-108 | Shoulder, rising |
| Week before Easter, week before Memorial Day / Victoria Day | 112-118 | Micro-peak |
| Jun - mid Aug | 95-105 | Shoulder |
| Last 2 weeks Aug | 84-90 | Micro-trough |
| Sep - early Nov | 98-104 | Shoulder |
| Nov 15 - Dec 24 | 118-135 (capped) | Peak |
| Dec 26 - Jan 9 | 60-80 | Post-holiday hole |

These figures are illustrative only.

## Segment the curve

One blended curve hides the useful part. Split by:

- **Service type**: full grooms vs baths and deshed. Deshedding follows the spring and fall coat change; full grooms follow occasions.
- **Client type**: standing-appointment regulars are flat; occasional clients (2-4 visits a year) create the peaks. If occasionals take December slots from regulars you lose twice ([peak-season-yield.md](peak-season-yield.md)).
- **New vs returning**: new-client inquiries by month tell you when acquisition spend works.
- **Day of week**: many shops have a weekly seasonality bigger than the annual one — Saturdays full all year, Tuesdays soft all year (unsourced observation). An off-peak fence is a day-of-week tool first.

## Regional and climate adjustments

- **Parasite season**: year-round in warm states such as Florida, Georgia, Alabama, Texas, California and Hawaii, and roughly March or April to late fall across most of the rest of the US ([AKC state guide](https://www.akc.org/expert-advice/health/whats-your-states-flea-and-tick-season/); it omits some states, and end dates range from July to December). Flea-bath demand follows it.
- **Everything else** — hot South, snowbelt, snowbird areas, coastal tourist towns and Canada, with a month-by-month promotion table — is in [weather-and-regional-calendars.md](weather-and-regional-calendars.md).
- **College towns** follow the academic calendar, not the national one.

## How a groomer makes money with this

- Build the index this week; it costs nothing and replaces every vendor claim on this page.
- Start logging turned-away requests during peak weeks (a tally sheet at the desk is enough). That number justifies longer hours, a premium slot fee or an added bather next year.
- Move ad and Google Business Profile effort to the 3-4 weeks *before* your new-client inquiry peak, as shown by your own data and the Trends shape for your state.
- Share the index with staff when planning vacations: time off belongs in trough weeks, all hands in peak weeks.
