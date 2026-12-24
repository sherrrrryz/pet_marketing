---
title: Measuring Google Business Profile and Local SEO Results for a Grooming Business
domain: pet-marketing
type: google-business-profile-local-seo
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [tools.md, revenue-impact.md, fundamentals.md, ../marketing-metrics-and-benchmarks/_overview.md, ../inquiry-and-phone-conversion/_overview.md, ../reviews-and-reputation/_overview.md, ../rebooking-and-retention/_overview.md, ../../01-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Measuring Local SEO Results

Rank is not the goal. New clients are. This file defines the numbers Google gives you, the numbers it does not, and a 15-minute monthly scorecard that connects them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What Google's performance report counts

Definitions from Google ([Google: understand your Business Profile performance](https://support.google.com/business/answer/9918094?hl=en)):

| Metric | What it counts | Caveats |
|---|---|---|
| Views | Unique visitors who viewed the profile on Search and Maps. Each person counts once per day | Counts profile views only, so it can be lower than numbers in Google's notification emails |
| Searches | The search terms that showed the profile | Updated at the start of each month; can take up to 5 days to appear |
| Calls | Taps on the call button | Not calls answered, and not people who dialed the number by hand |
| Website clicks | Clicks on the website link | |
| Directions | People who requested directions | Adjusted for repeat taps, cancellations and spam |
| Bookings | Completed bookings | Only when bookings run through a connected booking provider |
| Messages | Distinct conversations | Only where a chat option exists |
| Interactions | The total of the action metrics | |

The report includes activity from both free listings and Google Ads on the profile, so a business running ads will see blended numbers.

## What these numbers cannot tell you

- **Whether the call was answered.** A groomer mid-groom misses calls. See [inquiry-and-phone-conversion](../inquiry-and-phone-conversion/_overview.md).
- **Whether the caller was new.** Existing clients tap Call to reschedule. A mature salon's call count is mostly existing clients (model-knowledge judgment).
- **Whether a website click became a booking.** That needs website analytics or the booking system.
- **Where on the map you rank.** That needs a grid tool ([tools.md](tools.md)).

So the profile report is a trend indicator. The true measure comes from the client record.

## The chain to measure

```
Searches that show you  ->  Profile views  ->  Interactions (call, site, book, directions)
   ->  New-client inquiries  ->  First appointments kept  ->  Second appointment booked
```

Each arrow is a ratio you can improve with a different file in this knowledge graph: rank ([ranking-factors.md](ranking-factors.md)), listing appeal ([photos-and-posts.md](photos-and-posts.md) and reviews), answer rate and scripts ([inquiry-and-phone-conversion](../inquiry-and-phone-conversion/_overview.md)), and rebooking ([rebooking-and-retention](../rebooking-and-retention/_overview.md)).

## Setting up attribution (one hour, once)

1. **Intake field.** Add a required "How did you find us?" field to the new-client form with fixed choices: Google search or Maps, Apple Maps, Yelp, Nextdoor, Facebook or Instagram, friend or neighbor (name), vet or other business (name), saw the van or shop, other. Fixed choices make it countable.
2. **Ask on the phone.** One line in the phone script: "And how did you hear about us?" Write it in the client notes.
3. **Tag the profile links.** Add tracking parameters to the website and booking links on the profile so analytics can separate profile traffic from other Google traffic. Example: `https://yourdomain.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp`. This is a long-standing practitioner convention (model knowledge). Do not put any personal data in the URL.
4. **Search Console.** Verify the website so you can see search queries and pages ([local-landing-pages.md](local-landing-pages.md)).
5. **Optional call tracking.** See [tools.md](tools.md).

## Monthly scorecard (15 minutes on the first Monday)

| Line | Source | This month | Last month | Same month last year |
|---|---|---|---|---|
| Profile views | GBP performance | | | |
| Calls | GBP performance | | | |
| Website clicks | GBP performance | | | |
| Bookings via profile | GBP performance or booking software | | | |
| Direction requests | GBP performance | | | |
| Total interactions | Sum | | | |
| Top 5 search terms | GBP performance | | | |
| Google rating / total reviews | Profile | | | |
| New reviews this month | Profile | | | |
| Reviews unanswered | Profile | | | |
| Photos added this month | Your count | | | |
| Average grid rank, main keyword | Grid tool, if used | | | |
| New clients who said Google | Client records | | | |
| New clients who said Apple, Yelp, Nextdoor | Client records | | | |
| First-visit revenue from Google clients | Booking software | | | |
| Of last quarter's Google clients, share who rebooked | Booking software | | | |

Compare with the same month last year, not only last month. Grooming is seasonal: demand rises before major holidays and in shedding and summer months (model knowledge; see [seasonal-and-holiday-campaigns](../seasonal-and-holiday-campaigns/_overview.md)).

## Derived ratios

| Ratio | Formula | Use |
|---|---|---|
| Action rate | Interactions / views | Is the listing persuasive? Falls when photos, rating or hours look weak |
| New-client yield | New Google clients / interactions | How many taps it takes to win a client |
| Review velocity | New reviews per month | Should never be zero; see [reviews-and-reputation](../reviews-and-reputation/_overview.md) |
| Review rate | New reviews / completed grooms | How well the ask is working |
| Value per Google client | First-year revenue from Google clients / number of Google clients | Feeds [revenue-impact.md](revenue-impact.md) |

There is no published grooming-specific benchmark for action rate or new-client yield that I could find. Use your own trailing three months as the baseline. As a planning figure only, the revenue model in this folder assumes 10% of interactions become a new client for a growing business (unsourced estimate).

Worked example: 1,400 views, 150 interactions, 13 new Google clients in the month.
- Action rate: 150 / 1,400 = 10.7%
- New-client yield: 13 / 150 = 8.7%
- If the average Google client is worth $340 in the first year ([revenue-impact.md](revenue-impact.md)), the month's cohort is worth 13 x $340 = $4,420 in sales, about $1,990 after groomer pay and supplies.

## Reading the search terms

The search-term list is free market research. Sort it into three groups:

- **Brand terms** (your name): demand created by referrals, signage, social and existing clients.
- **Category terms** ("dog groomer near me", "pet grooming [city]"): the competitive searches this folder is about.
- **Specific terms** ("cat groomer", "mobile dog grooming", "nail trim", "doodle groomer", "open Sunday"): unmet or niche demand.

Actions: a specific term with volume and no matching service on the profile means add the service and a page. A term for something you do not offer (for example cat grooming) appearing every month is a decision prompt: add it, or leave it. Growth in category terms without growth in calls means the listing appears but loses the click, so compare photos, rating and hours with the three businesses above you.

## Diagnosing with the numbers

| Symptom | Likely cause | Fix |
|---|---|---|
| Views flat, competitors busy | Rank outside the pack beyond a short radius | Grid scan; reviews; categories; pages |
| Views up, interactions flat | Listing unconvincing | Cover photo, recent reviews, hours, booking button |
| Calls up, new clients flat | Missed calls or weak phone conversion | Text-back, booking link, scripts |
| New clients up, revenue flat | First-timers not rebooking | Checkout rebooking |
| Sudden drop to near zero | Suspension or a wrong edit (hours, category, "temporarily closed") | [mistakes.md](mistakes.md) |
| Drop every Sunday and Monday | Closed days | Expected; keep booking link prominent |

## Multi-location

Run the same scorecard per location and rank the locations against each other on action rate, review velocity and new-client yield. The weakest location's gap to the best is the internal benchmark. KPI definitions shared across this domain are in [marketing-metrics-and-benchmarks](../marketing-metrics-and-benchmarks/_overview.md); general measurement theory is in the [01-marketing taxonomy](../../01-marketing/_taxonomy.md).

## How a groomer makes money with this

- Add the "How did you find us?" field today. Without it every other number is guesswork.
- Record this month's profile numbers as a baseline before making changes, so the lift can be seen.
- Each month pick the weakest arrow in the chain and work on that one only.
- Use the search-term list to decide which service to add or feature next; it is direct evidence of what local owners want.
- When Google clients prove their first-year value, you know your ceiling for paid acquisition: if a Google client brings $340 of revenue in year one, about $153 is left after groomer pay and supplies at a 45% margin. Use that $153 as the limit, not $340. Paying $40 for a lead that converts half the time ($80 per client) leaves about $73. See [paid-ads-for-groomers](../paid-ads-for-groomers/_overview.md).
