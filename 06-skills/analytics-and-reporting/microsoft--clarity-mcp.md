---
title: Microsoft Clarity MCP server (Microsoft)
domain: skills
type: analytics-and-reporting
angle: microsoft--clarity-mcp
skill_name: clarity-mcp-server (npm @microsoft/clarity-mcp-server)
publisher: Microsoft
source_url: https://github.com/microsoft/clarity-mcp-server
kind: mcp-server
runs_on: [claude-code, claude-ai, cursor, any-mcp-client]
requires: [Microsoft Clarity project installed on the website, Clarity sign-in, Node.js 16+]
licence: MIT
cost: free (Clarity is a free product per Microsoft; model knowledge, not re-verified)
maintenance: "161 stars, last push 2026-11-17 (observed 2026-12-24)"
verification: read-readme
jobs: [report-results, convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, google--analytics-mcp.md, cluster--product-analytics-plugins.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/booking-funnel/online-booking-ux.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Microsoft Clarity MCP server (Microsoft)

## What it is

Microsoft's open-source MCP server for Clarity, its website behaviour-analytics tool ([repository](https://github.com/microsoft/clarity-mcp-server)). Clarity records how visitors use a site (session recordings, heatmaps, frustration signals). The server is a Node package launched with `npx` from an MCP client's configuration. The README names Visual Studio Code and Claude Desktop as clients.

## What it does

Per the README, it lets an agent:

- query Clarity analytics: traffic metrics, behaviour insights and performance statistics, filtered by browser, device, country and other dimensions;
- retrieve session recordings for review;
- read Clarity's "AI Visibility" data: citation metrics, top queries and cited pages for a verified domain, AI crawler activity, and topic reports;
- answer questions from Clarity's documentation.

## Trigger conditions

Not applicable; a tool server, used when a question is about how visitors behave on the website.

## Inputs and outputs

Input: plain-language questions with optional filters and date ranges. Output: metrics and lists of recordings returned to the agent for summary.

## Tools and connectors required

A Clarity project with its tag installed on the site, a Clarity account with access to the project, Node.js, and an MCP client that can run local servers. Sign-in is by OAuth with the Clarity account; the README says the older data-export token method is being deprecated. Without Clarity installed there is nothing to read, and the site needs a few weeks of traffic before the data means anything.

## Method it encodes

None. It is a data connector with no analysis instructions. Interpretation is left to the agent or a companion skill; the conversion-optimization skills catalogued in the `cro-and-landing-pages/` category are the natural pairing.

## Quality and depth

Official and maintained, though less actively than the Google Analytics server (last push five weeks before observation). The README is clear on installation and authentication. The exact tool list was not captured in this research beyond the feature summary.

## Maintenance, licence and cost

MIT. Free to run. Clarity has no usage charge according to Microsoft's positioning of the product (stated from model knowledge; confirm on Microsoft's site).

## Fit for a grooming business

Clarity answers a question GA4 cannot: not "how many people reached the booking page" but "what did they do there and where did they give up". For a salon whose website carries a booking flow, a price list and a new-client form, that is directly actionable. A free tool with a free connector is also the right price.

Constraints. It only helps businesses with a website that gets meaningful traffic; a one-page site with 150 visits a month yields too few recordings to generalise from. It does not see inside a booking widget hosted on the grooming software's domain. Installing the Clarity tag and running a local Node server are small technical tasks most owners will hand to whoever built the site. Session recordings capture visitor behaviour, so the site's privacy notice should mention it; requirements vary by state and should be checked locally.

It is filed here rather than with the product-analytics plugins in [cluster--product-analytics-plugins.md](cluster--product-analytics-plugins.md) because it is free, website-focused and realistic for a local business, where those are not.

## How a groomer makes money with this

- Before recording visitors, update the privacy notice, check local consent rules, and play back a test visit to confirm that typed names, phone numbers and pet details are hidden.
- Ask where mobile visitors abandon the booking or new-client form. Shortening a form or moving the "Book now" button above the price list is a one-time fix that lifts every later visitor ([online booking UX](../../01-marketing/booking-funnel/online-booking-ux.md)).
- Ask for pages with the most "rage clicks" or dead clicks. A phone number that is not tappable on mobile is a common finding and a direct loss of calls.
- Review ten recordings of visitors who came from ads and left without booking before raising the ad budget ([website conversion optimization](../../01-marketing/website-conversion-optimization/_overview.md)).

Example prompt:

> Using Clarity for the last 30 days: on mobile only, which pages have the highest share of sessions with rage clicks or dead clicks, and where do visitors who open the booking page most often leave? Pull five recordings of sessions that reached the booking page and left, and summarise what went wrong in each.
