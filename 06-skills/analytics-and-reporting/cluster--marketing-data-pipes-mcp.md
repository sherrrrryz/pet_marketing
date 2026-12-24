---
title: Hosted marketing-data MCP connectors — Supermetrics, Dataslayer, Funnel, Coupler.io (cluster)
domain: skills
type: analytics-and-reporting
angle: cluster--marketing-data-pipes-mcp
skill_name: Supermetrics MCP, Dataslayer MCP, Funnel MCP, Coupler.io MCP
publisher: Supermetrics; Dataslayer; Funnel; Coupler.io
source_url: https://supermetrics.com/mcp
kind: mcp-server
runs_on: [claude-ai, cowork, claude-code, chatgpt, any-mcp-client]
requires: [paid subscription to the respective vendor; ad / analytics accounts connected inside the vendor]
licence: proprietary
cost: "Dataslayer from EUR 17/mo (annual billing); Supermetrics Starter $59/mo but MCP tied to Data API access; Coupler.io Professional plan or higher; Funnel price not stated"
maintenance: vendor-hosted services; pages read 2026-12-24
verification: listing-only
jobs: [report-results, run-ads]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [comparison.md, windsor-ai--claude-plugin.md, google--analytics-mcp.md, anthropic-marketing--performance-report.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Hosted marketing-data MCP connectors: Supermetrics, Dataslayer, Funnel, Coupler.io

## What it is

Four commercial services that already pull data out of ad and analytics platforms for dashboards, each of which now exposes that data to AI assistants through a hosted MCP server. They are near-substitutes for each other and for [Windsor.ai](windsor-ai--claude-plugin.md), so they are filed together. **Verification: vendor product pages only**; no tool lists or server instructions were read, so behaviour inside an agent is unverified.

| Vendor | Page read | What the page states |
|---|---|---|
| Supermetrics | [supermetrics.com/mcp](https://supermetrics.com/mcp), [pricing](https://supermetrics.com/pricing) | Live marketing data for Claude, ChatGPT, Copilot, n8n and other MCP clients. 14-day trial without a card. Pre-wired in Anthropic's `marketing` plugin at `mcp.supermetrics.com/mcp` (seen in the installed plugin's `.mcp.json`). |
| Dataslayer | [dataslayer.ai/mcp](https://dataslayer.ai/mcp) | 75+ marketing and analytics platforms; one-click connectors for Claude and ChatGPT; states the assistant can analyse but never change campaigns (read-only); OAuth 2.1; available from the Starter plan, from EUR 17 per month billed annually; 15-day trial. |
| Funnel | [funnel.io/funnel-mcp](https://funnel.io/funnel-mcp) | "600+ channels"; query prepared data using your own metric definitions; can also manage fields, sources, budgets and exports with approval in chat; requires being a Funnel customer; price not on the page. Listed in the Claude connector directory per the page. |
| Coupler.io | [coupler.io/mcp](https://www.coupler.io/mcp) | 400+ sources; exposes data flows already configured in Coupler.io; mentions CSV upload; requires at least the Professional plan. |

## What it does

Each gives an agent one connection through which it can ask for spend, clicks, conversions, sessions and similar metrics across many platforms, without the user building API access to each platform.

## Trigger conditions

Not applicable (tool servers). In Anthropic's marketing plugin, Supermetrics fills the "marketing analytics" slot that [performance-report](anthropic-marketing--performance-report.md) checks before asking the user to paste data.

## Inputs and outputs

Input: a plain-language question. Output: data rows for the agent to summarise. Funnel adds configuration actions.

## Tools and connectors required

A paid account with the vendor, with each source connected there first, and an AI client that supports custom connectors.

## Method it encodes

None visible from the product pages. These are pipes. Funnel's page emphasises that the agent uses the customer's own metric definitions, which is a real advantage where definitions have been set up, and irrelevant where they have not.

## Quality and depth

Unassessed beyond marketing pages. One inconsistency worth recording: the Supermetrics MCP page says MCP is unlocked with any subscription and elsewhere ties it to plans that include Data API access, while the pricing page shows Data API access only on the Enterprise tier. Confirm with the vendor before buying for MCP use.

## Maintenance, licence and cost

Proprietary hosted services. Prices as read on 2026-12-24: Supermetrics Starter $59 per month (monthly billing) and Growth $222; Dataslayer from EUR 17 per month on annual billing; Coupler.io Professional plan minimum (price not captured); Funnel not stated. All are recurring costs on top of the AI subscription.

## Fit for a grooming business

Low for a single salon. These products exist to solve an agency's or an in-house marketing team's problem: many ad accounts, many platforms, a warehouse or dashboard to feed. A groomer running one Google Ads account and one Business Profile can read both screens in five minutes, or paste two CSV exports into [xlsx](anthropic--xlsx.md). None of the four pages mentions grooming or appointment software, so the retention and ticket numbers that drive a groomer's profit are still outside the pipe.

Where one might be justified: a multi-location group or franchise with separate ad accounts per location and a marketing manager. Even then, compare against Windsor.ai first, whose free and $23 tiers and Google Business Profile coverage were verified in this research; Business Profile coverage was not checked for these four. Dataslayer's stated read-only design is the safest of the group for an owner nervous about an agent changing campaigns.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- For most groomers the money move is not buying one. Spend the $20 to $60 a month on a deposit-enabled booking tool or review requests before a data pipe.
- Whichever one you connect, give it view-only access to ad accounts, so an agent cannot change a budget.
- A multi-location owner should trial one (all four advertise trials or demos) for a single job: a monthly table of spend, calls and cost per booked new client by location, which tells you which location's budget to move ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- If an agency already reports to you through Supermetrics or Funnel, ask for MCP access to your own data so you can question it directly instead of waiting for the monthly PDF.

Example prompt (multi-location, connector attached):

> Using the connected marketing data, give me last month's spend, clicks, conversions and cost per conversion by location across Google Ads and Meta, with the change from the month before. Label every number as platform-reported. I will supply booked new clients per location from my booking software so we can compute true cost per booked new client.
