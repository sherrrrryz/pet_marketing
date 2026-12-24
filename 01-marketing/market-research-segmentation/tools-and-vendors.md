---
title: Tools and vendors for local market research, surveys and mapping
domain: marketing
type: market-research-segmentation
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [demographic-data-sources.md, customer-surveys-and-interviews.md, site-and-territory-selection.md, ../marketing-automation-crm/booking-software-as-crm.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../direct-mail-offline/eddm-and-postcards.md, ../../04-ai/tools-landscape/, ../../06-skills/research-and-competitive-intelligence/]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and vendors

A single-location groomer can do everything in this folder with free tools. Paid tools earn their cost only for multi-location site selection or when owner time is the constraint. Vendor prices change often; figures below were read on vendor pages in December 2026 unless marked otherwise.

## Free stack (recommended for most shops)

| Job | Tool | Cost | Notes |
|---|---|---|---|
| Households, income, housing by ZCTA | data.census.gov ([Census FAQ on ZIP-level data](https://www.census.gov/data/what-is-data-census-gov/guidance-for-data-users/frequently-asked-questions/how-can-i-find-data-for-zip-codes-on-data-census-gov.html)) | Free | Tables DP02, DP03, DP04 |
| Quick mapped profile with competitor counts and consumer spending | [Census Business Builder](https://www.census.gov/data/data-tools/cbb.html) | Free ([Census Bureau](https://www.census.gov/topics/business-economy/small-business/about/powerful-data.html)) | Customer data down to tract level; business counts only at city or county level ([Census tips](https://www.census.gov/content/dam/Census/data/data-tools/cbb/cbb-tips-tricks.pdf)); exports reports |
| Neighborhood-level household counts with age, size and income filters | [USPS EDDM tool](https://www.usps.com/business/every-door-direct-mail.htm) | Free with a USPS.com account; mailing costs $0.26 per piece for EDDM Retail flats | Carrier-route level |
| Competitor list | Google Maps, Facebook, Nextdoor, Yelp | Free | Manual sweep, about 2 hours |
| Client map | Google My Maps or any spreadsheet map add-on | Free (unsourced) | Import a CSV of client ZIPs or addresses; strip names before uploading anywhere |
| Client segmentation | Booking-software export + Google Sheets or Excel pivot table | Free | See [../marketing-automation-crm/booking-software-as-crm.md](../marketing-automation-crm/booking-software-as-crm.md) |
| Surveys | Google Forms | Free with a Google account (unsourced) | Enough for every survey in this folder |
| Surveys, nicer forms | Tally | Free tier with unlimited forms and submissions under fair use; Pro $24 a month ([Tally pricing](https://tally.so/pricing)) | |
| Interview recording | Phone voice memo; video-call recording | Free | Ask permission on the recording |
| Transcript clustering, data pulls | A general AI assistant | Free to about $20 a month (unsourced) | See [../../04-ai/tools-landscape/](../../04-ai/tools-landscape/) |

## Survey tools with tight free tiers

| Tool | Limits and price | Verdict for a small shop |
|---|---|---|
| SurveyMonkey | Free: 10 questions per survey and a limited number of responses, disclosed only after sign-up. Team plans need 3 users and annual billing ([SurveyMonkey pricing](https://www.surveymonkey.com/pricing/), which showed Canadian dollars: CA$38 per user per month) | Not needed |
| Typeform | Free: 10 responses a month across all forms. Basic: 100 responses a month, $39 month to month or $28 a month billed yearly ([Typeform pricing](https://www.typeform.com/pricing)) | Attractive forms, but the free cap is too low for a client survey |

Many grooming booking platforms include a post-visit rating or review request. Use that for ongoing satisfaction ([../customer-experience-service-recovery/nps-csat-feedback.md](../customer-experience-service-recovery/nps-csat-feedback.md)) and a form tool for research projects.

## Mapping and drive-time tools

| Tool | Use | Cost |
|---|---|---|
| Google Maps directions at the relevant hour | Manual drive-time checks between a site and neighborhood centers, or between mobile stops | Free |
| openrouteservice | Free isochrone (drive-time polygon) service built on OpenStreetMap; the free plan allows 500 isochrone requests a day ([openrouteservice](https://openrouteservice.org/), per search summary). It is mainly an API, so it suits the technically comfortable | Free |
| Smappen | Point-and-click drive-time areas with demographics | Free plan: 10 areas, 100 imported pins ([Smappen](https://www.smappen.com/pricing/)). Paid prices did not display when I opened the page; older third-party listings show Pro at $199 a month, so check before planning on it |
| Route planners for mobile | Stop sequencing | See [../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md](../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md) |

A no-cost substitute for isochrones: on Google Maps, check the drive time from the site to 8-10 points around it at 8 a.m. and 5 p.m., and draw the 10-minute boundary by hand.

## Paid data and reports

| Product | What it is | When it is worth it |
|---|---|---|
| AVMA Pet Ownership and Demographics Sourcebook | Detailed ownership rates by household type | $475 for non-members, 2025 edition (per search summary). Worth it for a multi-unit operator or franchise development team; not for one shop |
| APPA reports (National Pet Owners Survey, Dog Report) | Owner behavior and spending | Member or purchase access; headline numbers are free on [APPA's site](https://americanpetproducts.org/industry-trends-and-stats) |
| IBISWorld industry report (Pet Grooming and Boarding) | Industry revenue, trends, cost structure | Useful in a bank loan package; often available free through a public library or a Small Business Development Center (unsourced) |
| Esri consumer segmentation and spending data | Lifestyle segments by neighborhood | Census Business Builder already includes Esri consumer-spending data ([Census flyer](https://www.census.gov/content/dam/Census/data/data-tools/cbb/cbb-flyer.pdf)); full Esri tools are priced for chains |
| Commercial real-estate brokers' demographic packets | 1-3-5 mile ring reports | Free from the listing broker; ask for drive-time versions |

## Free human help

- **SCORE mentors** (US) advise at no cost, and **Small Business Development Centers** give one-to-one business advising ([SBA](https://www.sba.gov/local-assistance/resource-partners/small-business-development-centers-sbdc); that page does not state a price for SBDCs). Ask whether they hold subscriptions to paid databases.
- **Public library business librarians** can run demographic and industry reports at no charge (unsourced).
- **Local economic development offices** publish traffic counts, new-housing permits and retail gap studies.

## Privacy when using tools

Client lists are personal data. Before uploading to a mapping or AI tool, remove names, phone numbers and emails; ZIP or street-level location and visit counts are enough for every analysis in this folder. State privacy laws differ ([../legal-compliance/privacy-laws-by-state.md](../legal-compliance/privacy-laws-by-state.md)); AI-specific risks are in [../../04-ai/risks-and-compliance/](../../04-ai/risks-and-compliance/).

## Recommended setups

| Business | Stack | Monthly cost |
|---|---|---|
| Home-based or solo mobile | data.census.gov, Google Maps, Google Forms, spreadsheet | $0 |
| Single salon | Same + Census Business Builder + USPS EDDM tool | $0 |
| Mobile fleet (2+ vans) | Same + a route planner + drive-time mapping | $0, or the current price of a paid mapping plan |
| Multi-location or franchise | Same + paid drive-time and demographic mapping + AVMA sourcebook for the model inputs | $100+ and a one-time $475 |

## How a groomer makes money with this

- Spend nothing on research tools until a decision is worth more than $10,000. The free stack answers every question a single shop has.
- Use the USPS EDDM tool to select only carrier routes that match your best clients; trimming a 10,000-piece mailing to the best 5,000 saves $1,300 in postage at $0.26 a piece.
- Ask the listing broker for a drive-time demographic packet before paying for mapping software.
- Book a free SBDC or library session before a lease or loan and leave with an IBISWorld report and a ring study at no cost.
