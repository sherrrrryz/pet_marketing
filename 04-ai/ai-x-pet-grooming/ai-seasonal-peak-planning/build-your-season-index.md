---
title: "Build your own season index with AI"
domain: ai
type: ai-seasonal-peak-planning
angle: build-your-season-index
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, ../../../02-pet-grooming/seasonality/demand-calendar.md, ../../ai-x-marketing/predictive-analytics-and-churn/demand-forecasting.md, ../../ai-x-marketing/predictive-analytics-and-churn/when-data-is-too-small.md, ../../data-and-integrations/export-and-cleanup.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Build your own season index

No vendor or trade body appears to publish grooming bookings by month. The [shared index](../../../02-pet-grooming/seasonality/demand-calendar.md) is a planning guess: 85 in January and February, 110 in December, where 100 is a normal week. Yours takes about half an hour and beats it.

## What you need

- Completed visits for two full years: date and dog type are enough. One year works, but only as a hint.
- The days you were open. List closures, storms, vacations and weeks with a groomer missing.
- A log of people you could not fit in, even a rough one. Call logs and chat transcripts can supply it.

## The prompt

```
Use code. Files: visits.csv (date, dog_type, status) and open_days.csv
(date, open yes/no, note).
1. Count completed visits per open day for each calendar week, two years.
2. Divide by the average for that year, x 100 = index. Use each year's own
   average, so growth does not look like season.
3. Show both years side by side and the average. Mark weeks where the two
   years differ by more than 15 points as "unclear".
4. Leave out weeks with a note such as storm, vacation or staff gap, and
   list them.
5. Show the four highest and four lowest weeks.
6. Split by dog type only where a group has at least 10 visits a week.
Do not smooth, forecast or fill missing weeks. Show visit counts beside
every index.
```

## Read it properly

| You see | It probably means |
|---|---|
| December only a little above 100 | You were full. Look at people turned away |
| A low week in one year only | Weather, illness or your vacation |
| Both years low from mid-January to late February | A real gap. Plan for it |
| Summer flat | Do not hire for summer |
| A dip of 5 points | Noise at this size. Five dogs a day is about 25 a week, and one missing dog is 4 points |

## Unmet demand

Take out names and phone numbers first, and give each caller an ID.

```
From these call summaries and chat logs, November 1 to December 24, count
people who asked for a groom and got no date they accepted. One person once.
Columns: week, new or existing client, dog type, asked-for week.
Use "unclear" rather than guessing. Give the ID of each record counted.
```

Then: `visits done + people turned away = demand that week`. If you did 25 and turned away 9, demand was about 34, or 136% of capacity. Some of those nine called three other groomers, so treat it as a ceiling.

## Turn it into decisions

| Index | Do | Do not |
|---|---|---|
| Under 90 | Rebook into it, train, repair, take time off | Cut prices for everyone |
| 90 to 105 | Run as normal | |
| Over 105, or people turned away | Regulars first, extra planned days, deposits | Buy ads for that week |

## How a groomer makes money with this

- Find your four weakest weeks. Those are the only weeks that need an offer.
- Start the turned-away log today. A two-column note on the phone will do.
- Book your own vacation in the weakest week. It displaces the fewest dogs.
