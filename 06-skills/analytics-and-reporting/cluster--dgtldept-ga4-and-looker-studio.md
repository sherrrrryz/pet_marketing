---
title: google-analytics, looker-studio, utm-attribution-strategy (dgtldept/claude-marketing cluster)
domain: skills
type: analytics-and-reporting
angle: cluster--dgtldept-ga4-and-looker-studio
skill_name: google-analytics, looker-studio, utm-attribution-strategy
publisher: Rebecca Rae Barton (dgtldept/claude-marketing, formerly thatrebeccarae/claude-marketing)
source_url: https://github.com/dgtldept/claude-marketing
kind: skill-pack
runs_on: [claude-code, cursor]
requires: [GA4 property ID and a Google service-account key for google-analytics; Python packages; none for the two guidance skills]
licence: MIT
cost: free
maintenance: "274 stars, last push 2026-12-15; skill metadata version 1.0.0, updated 2026-02-23 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "about two thirds of the main text, plus reference and example files"
jobs: [report-results, run-ads]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, google--analytics-mcp.md, coreyhaines31--analytics.md, coreyhaines31--attribution.md, anthropic-data--build-dashboard.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# google-analytics, looker-studio, utm-attribution-strategy (dgtldept/claude-marketing)

## What it is

Three of the six skills in the `analytics` plugin of `claude-marketing`, a 57-skill pack by Rebecca Rae Barton ([repository](https://github.com/dgtldept/claude-marketing); the earlier `thatrebeccarae/claude-marketing` address redirects to it). Each skill folder holds a `SKILL.md`, a `REFERENCE.md`, an `EXAMPLES.md` and, for two of them, Python scripts. Verification: the opening portion of each `SKILL.md` was read (roughly the first third); reference and example files were seen in the tree only. Two other skills in the same plugin, `html-report-builder` and `pro-report-builder`, were seen but not opened.

## What it does

- **google-analytics**: connects to the GA4 Data API through a bundled helper script and analyses traffic, sources, pages, engagement and conversions, comparing periods and suggesting improvements.
- **looker-studio**: expert guidance for building dashboards in Google's free Looker Studio: layout, data sources and connectors, blending, calculated fields, and a data-pipeline script.
- **utm-attribution-strategy**: a UTM naming taxonomy and attribution-model guidance for connecting spend to revenue.

## Trigger conditions

Requests about website metrics, traffic analysis or conversion rates; mentions of Looker Studio, Data Studio or marketing dashboards; questions about UTM parameters, campaign tracking or attribution.

## Inputs and outputs

`google-analytics` takes a question in plain language ("review the last 30 days", "top traffic sources", "compare this month to last") and returns a written analysis. `looker-studio` returns design guidance, formulas and step lists rather than a built dashboard, since the dashboard is built by hand in Google's interface. `utm-attribution-strategy` returns a naming convention and tagged URLs.

## Tools and connectors required

`google-analytics` needs a GA4 property ID and the path to a Google service-account key set as environment variables, plus Python packages (`google-analytics-data`, `pandas`, `python-dotenv`). That is a different route to the same data as Google's own [MCP server](google--analytics-mcp.md): a script with a service account instead of an MCP server with user credentials. The other two skills need nothing.

## Method it encodes

- **GA4 analysis workflow**: connect, fetch the metrics the question needs, then look for trends, behaviour patterns, bottlenecks and conversion opportunities, and report with recommendations.
- **Looker Studio**: an executive summary page versus detailed operational pages; date-range controls and filters; native free connectors (GA4, Google Ads, Google Sheets, Search Console, BigQuery) versus paid partner connectors; calculated fields with CASE statements and regular expressions for custom groupings.
- **UTM rules**: the five standard parameters with source, medium and campaign required; everything lowercase; hyphens as separators, never spaces.

Note a small conflict with [coreyhaines31--analytics.md](coreyhaines31--analytics.md), which prescribes underscores for event names; the two are talking about different things (URL parameters versus event names), but an agent holding both skills should be told which convention to use for links.

## Quality and depth

Medium. Practical and tool-specific, written by a practitioner, with examples and reference files alongside. Less methodologically strict than the Corey Haines skills (no closed-window or reconciliation rules seen in the portion read). Skill metadata shows version 1.0.0, tested March 2026.

## Maintenance, licence and cost

MIT, free. 274 stars, pushed nine days before observation.

## Fit for a grooming business

- **looker-studio** is the most useful of the three for a groomer, because Looker Studio is free, reads Google Sheets natively, and stays live. A groomer who keeps a monthly KPI sheet (built with [xlsx](anthropic--xlsx.md) and uploaded to Google Sheets) can have a permanent dashboard on a phone without paying for a BI tool or regenerating an HTML file each month, which is the limitation of [build-dashboard](anthropic-data--build-dashboard.md). The skill gives instructions; the owner or a helper still clicks through the build, about an hour the first time (unsourced estimate).
- **utm-attribution-strategy** is directly usable: a groomer needs perhaps six tagged links, and the lowercase-and-hyphens rule prevents the fragmented source names that make reports useless.
- **google-analytics** has the same ceiling as any GA4 tool (website only) plus a service-account setup most owners cannot do. Use it only where someone technical maintains the site.

None of the three mentions local or appointment businesses. Home-based groomers without a website need only the UTM skill, and only if they run links from social profiles to a booking page.

## How a groomer makes money with this

- Before installing, have someone read the instructions and any scripts, and keep that exact version; a community pack can change after you check it. If you use the google-analytics skill, give its Google key view-only access to the one property.
- Build one Looker Studio page from a Google Sheet of monthly KPIs and pin it to the phone's home screen; a number seen weekly gets managed ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Tag the Business Profile website link and booking link with UTMs so profile traffic stops being counted as "direct" or generic organic; that often reveals the profile as the top source and justifies time spent on photos and posts.
- Use one consistent campaign name per promotion across email, SMS and social so the promotion's bookings can be totalled.

Example prompt:

> Using the looker-studio and utm-attribution-strategy skills: (1) give me tagged URLs, lowercase with hyphens, for my Google Business Profile website button, GBP booking link, Instagram bio, Facebook page, monthly email and Google Ads; (2) walk me step by step through building a one-page Looker Studio report from my Google Sheet "Salon KPIs" with scorecards for new clients, rebook rate, no-show rate and average ticket, and a monthly trend chart.
