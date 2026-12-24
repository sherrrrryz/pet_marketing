---
title: Meta Ads MCP Server / Meta Ads AI Connectors (Meta, official)
domain: skills
type: paid-ads
angle: meta--ads-mcp
skill_name: Meta ads MCP server
publisher: Meta
source_url: https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, any-mcp-client]
requires: [Meta ad account with access to the connectors, Facebook Login for Business sign-in]
licence: proprietary
cost: not stated on Meta's pages (third parties report no extra charge)
maintenance: "open beta announced 2026-04-29; developer-app access added 2026-07-16, blog updated 2026-09-22 (observed 2026-12-24)"
verification: read-readme
jobs: [run-ads, report-results, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [google--ads-mcp.md, cluster--third-party-ads-mcp-servers.md, comparison.md, ../../01-marketing/paid-search/_overview.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Meta Ads MCP Server / Meta Ads AI Connectors (Meta, official)

## What it is

A Meta-hosted MCP server at `https://mcp.facebook.com/ads` that lets an AI agent report on and manage Facebook and Instagram ads. Meta announced it on 29 April 2026 as part of "Meta Ads AI Connectors" (the MCP server plus a command-line tool), in what the announcement calls open beta ([Meta business news](https://business.meta.com/news/meta-ads-ai-connectors/)). There is no skill text or source code to read, so this file is based on Meta's overview, get-started and developer-blog pages.

## What it does

Meta's overview lists seven tool categories: reporting, ad creation and management, catalog creation and management, signals and datasets, help and troubleshooting, A/B tests and conversion lift studies, and activity logs.

**Read-only or write?** Read and write. The overview says it can create and edit ads, ad sets and campaigns. The [developer blog](https://developers.facebook.com/blog/post/2026/07/16/meta-ads-mcp-server/) (16 July 2026) adds deleting campaigns, ad sets and ads, and creating, updating and deleting custom audiences.

## Trigger conditions

None; the agent uses the tools once the connector is added and the user asks about Meta ads.

## Inputs and outputs

Inputs: a signed-in business user and plain-language requests. Outputs: performance tables, diagnostics, and created or changed ad objects.

## Tools and connectors required

The get-started page says owning a Meta developer app is not required. Sign-in is by Facebook Login for Business, or by access token. The minimum permission is the MCP management permission plus either read or management access to ads. Claude Code and ChatGPT are the clients named in the instructions. A third-party comparison page quotes Meta as saying not all ad accounts have access yet; I did not find that sentence on the pages I opened.

## Method it encodes

There is no method; it is a tool surface. The governance feature is "ads MCP server rules". According to the developer blog, rules define what an agent may do on a given ad account or catalog, for example read performance data while blocked from changing budgets, campaigns or creative, and an account can start in a read-only or approval-required posture and be widened later. Rules are set in Meta Business Suite, or in bulk by API.

Meta's overview and get-started pages do not state whether new ads are created paused or whether changes need confirmation. One competing vendor's README says Meta's server creates objects paused and that the AI client asks before activating; treat that as an unverified third-party claim.

## Quality and depth

First-party and hosted, so nothing to maintain. Still described by Meta as rolling out gradually. Documentation on safeguards and cost is thin.

## Maintenance, licence and cost

Proprietary hosted service. Cost is not stated by Meta on the pages read.

## Fit for a grooming business

Set-up is far easier than Google's server: add a connector URL and sign in. That makes it the one official ads connector a non-technical groomer could plausibly use today. The fit question is whether a groomer should run Meta ads through an agent at all. Meta is a demand-creation channel; for groomers it suits filling slow weeks, announcing a new location or mobile route, and re-reaching past clients. The connector can also delete campaigns and edit budgets, so the first step is to set rules to read-only or approval-required. It does nothing for Google, Local Services Ads, Yelp or Nextdoor. Channel choice is covered in [paid search for groomers](../../01-marketing/paid-search/_overview.md).

## How a groomer makes money with this

- Start read-only: ask weekly which ad sets are spending without messages, calls or bookings.
- Let the agent draft a small campaign, review it inside Ads Manager, and switch it on yourself.
- Before granting write access, set an account spending limit in Meta's own settings so no agent error can exceed it.

Example prompt: "Using the Meta ads connector in read-only mode, show spend, reach, link clicks and leads for each active ad set over the last 14 days. Tell me which to stop. Then draft, but do not create, a $10-a-day campaign for a first-groom offer within 5 miles of my salon."
