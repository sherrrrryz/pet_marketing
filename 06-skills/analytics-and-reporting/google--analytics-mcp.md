---
title: Google Analytics MCP server (Google)
domain: skills
type: analytics-and-reporting
angle: google--analytics-mcp
skill_name: google-analytics-mcp (PyPI package analytics-mcp)
publisher: Google (googleanalytics GitHub organisation)
source_url: https://github.com/googleanalytics/google-analytics-mcp
kind: mcp-server
runs_on: [gemini-cli, claude-code, any-mcp-client]
requires: [GA4 property, Google Cloud project with Analytics Admin and Data APIs enabled, Google credentials, Python 3.10+ with pipx]
licence: Apache-2.0
cost: free
maintenance: "4.0k stars, last push 2026-12-21 (observed 2026-12-24)"
verification: read-readme
jobs: [report-results, run-ads]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, windsor-ai--claude-plugin.md, cluster--dgtldept-ga4-and-looker-studio.md, coreyhaines31--analytics.md, ../../01-marketing/booking-funnel/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Google Analytics MCP server (Google)

## What it is

Google's own open-source MCP server for Google Analytics 4 ([repository](https://github.com/googleanalytics/google-analytics-mcp)), published under the `googleanalytics` GitHub organisation and on PyPI as `analytics-mcp`. The README describes a local or remote multi-tenant server built on the Analytics Admin API and Data API. Its setup instructions are written for Gemini; it works with any MCP client, Claude included.

## What it does

Lets an agent query a GA4 property in plain language. From the README's tool list:

- **Account and property information**: account summaries, property details, linked Google Ads accounts, annotations, the list of key events (conversions).
- **Reports**: a general report tool, a funnel report, a conversions report (ad cost, conversions, return on ad spend, attribution models), and custom dimensions and metrics.
- **Realtime** report.
- **Optional writes**: create an annotation, a custom dimension or a key event, available only when the server is started with an explicit write flag and a broader permission scope.

## Trigger conditions

No trigger text; it is a tool server. The agent calls it when a question needs website traffic or conversion data.

## Inputs and outputs

Input: a question; the agent chooses dimensions, metrics and date ranges. Output: report rows returned to the agent, which it summarises.

## Tools and connectors required

A GA4 property with data in it; a Google Cloud project with two APIs enabled; credentials for a Google user with access to the property, carrying the read-only Analytics scope; Python and pipx on the machine. This is the highest setup bar of any connector in this folder. Without it there is nothing to degrade to; export a GA4 report as CSV instead and use [anthropic-data--analyze.md](anthropic-data--analyze.md).

## Method it encodes

None in the skill sense. It exposes data and leaves interpretation to the agent or to a companion skill. The one design opinion visible in the README is safety: read-only by default, with writes behind a flag.

## Quality and depth

The official source for GA4 data, well maintained (pushed three days before observation, 4,047 stars). It is a pipe, not an analyst; pair it with a method skill such as [coreyhaines31--analytics.md](coreyhaines31--analytics.md) or [anthropic-marketing--performance-report.md](anthropic-marketing--performance-report.md).

## Maintenance, licence and cost

Apache-2.0, free. GA4 itself is free for the volumes a groomer has.

## Fit for a grooming business

Moderate, limited by two facts.

First, **GA4 sees only the website**. For many groomers most demand never touches the site: it goes from Google Maps to a phone call, or to a booking link hosted by the grooming software. GA4 answers "which pages and sources bring people to my site and do they click Book", which is a useful but small share of the picture. It cannot report rebook rate, no-shows or average ticket.

Second, **the setup is developer work**. A Google Cloud project, API enablement and local credentials are beyond most owners. An owner who wants GA4 numbers in an agent without that work has two realistic routes: a hosted aggregator such as [Windsor.ai](windsor-ai--claude-plugin.md), which reads GA4 through an OAuth sign-in, or a monthly CSV export from the GA4 interface.

Where it earns a place: a multi-location brand, or a salon with a real website funnel and paid search, that has someone technical to set it up once. The funnel report is the valuable tool: landing page to booking-page view to booking-button click, by traffic source. Home-based groomers without a site can skip it.

Search Console data, the companion source for organic search, is catalogued in the `seo-and-local-seo/` category.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Ask for booking-button clicks by source and by landing page. A page with traffic and no clicks is a page to fix before buying more traffic ([booking funnel](../../01-marketing/booking-funnel/_overview.md)).
- Ask for the device split on the booking page. If mobile visitors click through at half the desktop rate, the mobile booking flow is costing bookings every week.
- Combine sessions by source with new clients by source from the intake form for a rough website-to-client rate per channel, feeding [unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md).

Example prompt:

> Using the Google Analytics connection, for the last 90 days show sessions, booking-button clicks and click rate by traffic source and by landing page, split mobile versus desktop. Then run a funnel from home page to services page to booking click. Tell me the single page or step losing the most potential bookings.
