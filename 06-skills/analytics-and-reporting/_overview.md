---
title: Analytics and reporting skills — overview
domain: skills
type: analytics-and-reporting
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, ../_taxonomy.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/paid-search/conversion-tracking.md, ../../01-marketing/booking-funnel/_overview.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Analytics and reporting skills

## What this category covers

Installable agent capabilities whose main job is telling a business owner what happened and what worked: performance reports, metric reviews, attribution, tracking set-up, dashboards, general data analysis, and the connectors that bring GA4, ad-platform, call and behaviour data into an agent. Ads-only conversion tracking belongs to `paid-ads/`; Search Console to `seo-and-local-seo/`; A/B testing to `cro-and-landing-pages/`; Square and Stripe reporting to `ops-and-bookkeeping/`. Those are linked, not catalogued here.

## Why it matters for grooming revenue

A groomer's profit turns on a few numbers that almost nobody looks at monthly. They are not marketing-dashboard numbers and they do not live in a data warehouse:

| KPI | Working definition | Where the data lives |
|---|---|---|
| Rebook rate | Completed appointments followed by another booking within the client's normal cycle (use 8 weeks if unsure) divided by completed appointments, measured only on periods old enough to have closed | Grooming software appointment export |
| New clients per month by source | First-ever completed appointments, grouped by the answer to "how did you hear about us" | Client export plus intake question |
| No-show rate | No-shows and same-day cancellations divided by scheduled appointments | Appointment export (status column) |
| Average ticket | Service plus add-on plus retail revenue divided by completed appointments | Appointment or point-of-sale export |
| Revenue per groomer-hour | Revenue divided by hours a groomer was scheduled to work | Export plus the staff schedule |
| Cost per booked new client | Channel spend divided by new clients who named that channel and completed a first visit | Ad platform spend plus the two rows above |
| Review count and rating | New reviews in the period and the all-time average | Google Business Profile |

So the test applied to every skill in this folder is simple: **can it work from a CSV or spreadsheet export and a plain-language question?** Skills that need a warehouse, an SDK or an event stream score low however good they are. The meaning of these numbers, and what to do when they move, is in [customer lifetime value and unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md).

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, how the skills differ, which to pick per job, gaps |
| [anthropic--xlsx.md](anthropic--xlsx.md) | Built-in spreadsheet skill; turns exports into a formula-driven KPI workbook. Fit 5 |
| [anthropic-small-business--report-builder.md](anthropic-small-business--report-builder.md) | Defines a recurring report once, saves it and reruns it from an export; checks its own totals. Fit 5 |
| [anthropic-small-business--growth-pulse.md](anthropic-small-business--growth-pulse.md) | One page on whether marketing and sales are working, with ranked actions. Fit 4 |
| [anthropic-small-business--business-pulse.md](anthropic-small-business--business-pulse.md) | Cash, sales, commitments and a watch list, ending in one priority. Fit 4 |
| [cluster--anthropic-small-business-briefs-and-reports.md](cluster--anthropic-small-business-briefs-and-reports.md) | monday-brief and report-pack: merge the pulse with saved reports. Fit 4 |
| [anthropic-marketing--performance-report.md](anthropic-marketing--performance-report.md) | Report skeleton with scorecard, wins, misses, 2x2 of actions; accepts pasted or CSV data. Fit 4 |
| [anthropic-data--analyze.md](anthropic-data--analyze.md) | Plain-question analysis over a file with built-in sanity checks. Fit 4 |
| [anthropic-data--explore-data.md](anthropic-data--explore-data.md) | Profiles a new export and flags the quality problems that corrupt KPIs. Fit 4 |
| [anthropic-data--validate-data.md](anthropic-data--validate-data.md) | Reviews an analysis for the classic errors before anyone acts on it. Fit 4 |
| [anthropic-data--build-dashboard.md](anthropic-data--build-dashboard.md) | One self-contained HTML dashboard from pasted or uploaded data. Fit 4 |
| [cluster--anthropic-data-viz-and-stats.md](cluster--anthropic-data-viz-and-stats.md) | Chart selection and statistical caution; background skills. Fit 3 |
| [cluster--anthropic-data-sql-and-context.md](cluster--anthropic-data-sql-and-context.md) | SQL and warehouse-context skills; low fit, one reusable interview pattern. Fit 2 |
| [anthropic-product-management--metrics-review.md](anthropic-product-management--metrics-review.md) | North Star and health-metric scorecard; right structure, software vocabulary. Fit 3 |
| [coreyhaines31--attribution.md](coreyhaines31--attribution.md) | Reconciling platform claims with real bookings; treats self-reported source seriously. Fit 4 |
| [coreyhaines31--analytics.md](coreyhaines31--analytics.md) | Tracking plans, UTMs, GA4, plus strict calculation principles. Fit 3 |
| [alirezarezvani--campaign-analytics.md](alirezarezvani--campaign-analytics.md) | Python scripts for ROI, funnel drop-off and rule-based attribution from JSON. Fit 3 |
| [cluster--digital-marketing-pro-reporting.md](cluster--digital-marketing-pro-reporting.md) | Agency-grade report, KPI-tree and client-report skills. Fit 3 |
| [cluster--dgtldept-ga4-and-looker-studio.md](cluster--dgtldept-ga4-and-looker-studio.md) | GA4 script skill, Looker Studio guidance, UTM taxonomy. Fit 3 |
| [windsor-ai--claude-plugin.md](windsor-ai--claude-plugin.md) | Hosted connector with a free tier that reads Google Business Profile, ads and GA4. Fit 4 |
| [google--analytics-mcp.md](google--analytics-mcp.md) | Google's official GA4 MCP server; website-only data, developer setup. Fit 3 |
| [callrail--mcp.md](callrail--mcp.md) | Official and community call-tracking connectors; phone attribution and missed calls. Fit 4 |
| [microsoft--clarity-mcp.md](microsoft--clarity-mcp.md) | Free session-recording and heatmap data for the website. Fit 3 |
| [cluster--marketing-data-pipes-mcp.md](cluster--marketing-data-pipes-mcp.md) | Supermetrics, Dataslayer, Funnel, Coupler.io; agency-scale pipes. Fit 2 |
| [cluster--product-analytics-plugins.md](cluster--product-analytics-plugins.md) | PostHog, Amplitude, Fullstory, Looker; built for software products. Fit 2 |
| [accoil--product-tracking-skills.md](accoil--product-tracking-skills.md) | Seven SaaS instrumentation skills, installed here; not for groomers. Fit 1 |
| [n8n--monthly-multichannel-report-template.md](n8n--monthly-multichannel-report-template.md) | Non-Claude equivalent: scheduled monthly PDF report workflow for agencies. Fit 2 |

## The landscape in a paragraph

Twenty-six files cover roughly 50 individual skills, plugins and servers. Three kinds of publisher dominate. **Anthropic** supplies the generic method layer (the `data` plugin's ten skills, `performance-report`, `metrics-review`, built-in `xlsx`) and, in its `small-business` plugin, five owner-facing report skills; all of them accept an uploaded file. **Community pack authors** (Corey Haines, Alireza Rezvani, Indranil Banerjee, Rebecca Rae Barton) supply marketing-specific methods: attribution, tracking plans, campaign maths, report templates; every one is written for SaaS, e-commerce or agencies. **Vendors** supply connectors: Google for GA4, Microsoft for Clarity, CallRail, PostHog, Amplitude, Fullstory, and the marketing-data aggregators Windsor.ai, Supermetrics, Dataslayer, Funnel and Coupler.io. Nothing found in this category was built for an appointment-based local service business, and nothing connects to grooming software. The practical consequence is that a groomer's reporting stack today is spreadsheet-first: exports in, a saved report definition on top, one optional connector for Google Business Profile.

## Checked and dropped

- `kostja94/marketing-skills` analytics skills (`tracking`, `traffic`, `ai-traffic`): exist in the repository tree; not opened, overlap with the tracking skills already catalogued.
- `alirezarezvani/claude-skills` `analytics-tracking`: opened; near-duplicate of the Corey Haines `analytics` skill, noted inside [alirezarezvani--campaign-analytics.md](alirezarezvani--campaign-analytics.md) instead of a separate file. The same repository's `product-analytics`, `saas-metrics-coach` and `linkedin-analytics` were seen in the tree and skipped as SaaS- or LinkedIn-specific.
- `dgtldept/claude-marketing` `html-report-builder` and `pro-report-builder`: seen in the tree, not opened.
- `digital-marketing-pro` `attribution-model`, `attribution-report`, `agency-dashboard`: seen, not opened; mentioned in the cluster file.
- Looker Studio MCP server: no official one was looked for beyond the Looker (enterprise) plugin; Looker Studio appears only as a guidance skill.
- Other n8n reporting templates (12124, 10062, 13993): seen in search results, not opened.
- Third-party CallRail wrappers (Zapier, Composio, Swydo, Truto, Ryze): seen in search results, not opened; the official server makes them unnecessary.
- Pendo, Datadog, Grafana, BigQuery, AWS analytics and NetSuite plugins in the official marketplace: read as marketplace entries, dropped as irrelevant to a groomer.
- `coreyhaines31` `conversion-tracking` and `ab-testing`: owned by `paid-ads/` and `cro-and-landing-pages/`.
- Google Search Console connectors: owned by `seo-and-local-seo/`. Square and Stripe reporting: owned by `ops-and-bookkeeping/`.

## Choices made

- "thatrebeccarae/claude-marketing" now resolves to `dgtldept/claude-marketing`; filed under the current name.
- The Anthropic `data` plugin's ten skills were split into four single files (the ones a groomer would call by name) and two clusters.
- Microsoft Clarity was given its own file rather than joining the product-analytics cluster because it is free and website-focused.

## Related knowledge in other domains

- [Customer lifetime value and unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md): what the KPIs mean and the dollar models behind them; see also [cohort analysis](../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md) and [CAC and payback](../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md).
- [Paid search conversion tracking](../../01-marketing/paid-search/conversion-tracking.md) and [paid ads for groomers](../../03-pet-marketing/paid-ads-for-groomers/_overview.md).
- [Booking funnel](../../01-marketing/booking-funnel/_overview.md), including [missed calls and speed to lead](../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md).
- [Rebooking and retention](../../03-pet-marketing/rebooking-and-retention/_overview.md) and [retention, loyalty and memberships](../../01-marketing/retention-loyalty-memberships/_overview.md).
- [Google Business Profile and local SEO](../../03-pet-marketing/google-business-profile-local-seo/_overview.md) and [reviews and reputation](../../01-marketing/reviews-reputation/_overview.md).
- [Capacity and scheduling](../../02-pet-grooming/capacity-scheduling/_overview.md) for revenue per groomer-hour.
- AI domain taxonomy: [../../04-ai/_taxonomy.md](../../04-ai/_taxonomy.md); lead-conversion taxonomy: [../../05-lead-conversion/_taxonomy.md](../../05-lead-conversion/_taxonomy.md).

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Export appointments and clients from the grooming software on the first Monday of each month, and remove phones, addresses and card details the report does not need.
2. Describe the seven KPIs above to [report-builder](anthropic-small-business--report-builder.md) once, then rerun the saved report each month and ask for three actions (the exact combination, and a fallback without that plugin, is in [comparison.md](comparison.md)).
3. Add one intake question on acquisition source so cost per booked new client can be computed at all.
4. Act on the largest gap. Worked example: a salon with 300 completed grooms a month at an $80 average ticket and a 55% rebook rate that lifts rebooking to 65% keeps about 30 more appointments a month on the books, roughly $2,400 a month in sales before groomer pay, before spending anything on new-client marketing (illustrative arithmetic, not a benchmark).
