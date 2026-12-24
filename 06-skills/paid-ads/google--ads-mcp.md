---
title: Google Ads MCP Server (Google, official)
domain: skills
type: paid-ads
angle: google--ads-mcp
skill_name: google-ads-mcp
publisher: Google (googleads)
source_url: https://github.com/googleads/google-ads-mcp
kind: mcp-server
runs_on: [claude-code, cursor, codex, gemini-cli, any-mcp-client]
requires: [Google Cloud project with the Google Ads API enabled, OAuth credentials with the adwords scope, Python 3.11+ and pipx for local use, API access level for production accounts]
licence: Apache-2.0
cost: free software; Cloud Run hosting needs a billing-enabled Google Cloud project
maintenance: "1.3k stars, 426 forks, last push 2026-12-18, release v0.0.7 on 2026-12-14, repository created 2025-10-03 (observed 2026-12-24)"
verification: read-readme
jobs: [run-ads, report-results]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [meta--ads-mcp.md, cluster--third-party-ads-mcp-servers.md, agricidaniel--paid-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Google Ads MCP Server (Google, official)

## What it is

Google's own open-source Model Context Protocol server for the Google Ads API, published at [github.com/googleads/google-ads-mcp](https://github.com/googleads/google-ads-mcp) and documented at [developers.google.com](https://developers.google.com/google-ads/api/docs/developer-toolkit/mcp-server). It is self-run: locally over stdio, in a container, or on Google Cloud Run. Google does not host it for you.

## What it does

Three read tools: run a query in Google Ads Query Language, list the customer accounts the signed-in user can reach, and fetch field metadata for a resource. Six write tools: create assets (text, image, YouTube video, sitelink, callout, structured snippet), upload a video, manage labels, manage label associations, manage negative keywords, and manage shared negative keyword sets. It also exposes four reference resources (API discovery document, metrics, segments, release notes).

**Read-only or write?** Both, with a narrow write surface. Google's documentation page describes limits: it cannot link assets to campaigns, manage positive keywords, or create or change campaigns, ad groups, ads, budgets or bids. Older descriptions of this server as strictly read-only are out of date; at least one skill pack reviewed here still says so.

## Trigger conditions

Not a skill, so nothing auto-loads. An agent uses it when the tools are connected and the user asks about their Google Ads data.

## Inputs and outputs

Inputs: a customer ID and a query or a change proposal. Outputs: rows of account data, or for writes a list of proposed change items plus a checksum.

## Tools and connectors required

A Google Cloud project with the Google Ads API enabled, OAuth credentials, and for production accounts an approved API access level. Google's page says developer tokens were retired on 9 September 2026. Local use needs Python 3.11+, pipx and the gcloud command-line tool. This is a developer set-up, not a one-click connector.

## Method it encodes

The safety design is "Propose & Confirm". Every write tool runs first as a dry run that returns human-readable change items and a checksum bound to the account and parameters. The change is applied only on a second call that repeats the same parameters with that checksum; a missing or mismatched checksum is rejected. The negative keyword tools add warnings for single-word broad negatives, checks for conflicts with active positive keywords, and a disclosure of how many campaigns a shared list touches.

All tools are enabled by default. Operators can switch tool groups or single tools off in a configuration file to make a read-only deployment. The HTTP mode adds per-user sign-in and structured audit logging. The README warns that connecting an agent exposes all accessible account data to that client.

## Quality and depth

First-party, tested (the tree has unit and smoke tests), and changing quickly: seven releases, with tool names changed at v0.0.6. The version number signals an early product.

## Maintenance, licence and cost

Apache-2.0, free. Releases on 2026-09-10, 09-25, 10-09, 11-02 and 12-14.

## Fit for a grooming business

For a groomer directly: poor. The set-up needs a cloud project and command-line work that no salon owner should attempt. For a growth agent built for groomers: this is the right foundation for the read side, because it is free and first-party, and the write side is limited to the safest useful action, adding negative keywords. An agent that can read search terms and propose negatives, with the owner confirming, covers the highest-value weekly task in a small Search account. It cannot raise a budget or pause a campaign, which removes the worst failure modes.

On Local Services Ads: the server's query tool passes Google Ads Query Language through, and [another skill reviewed here](insightfulpipe--local-services-ads-manager.md) contains queries against Local Services lead and campaign resources. So reading LSA leads through this server looks possible, but that is my inference and I did not test it. Nothing in the README mentions LSA.

## How a groomer makes money with this

- Do not install it yourself. Ask whoever manages your ads, or a future grooming agent, to connect it in read-only mode first.
- Weekly use: pull search terms, find spend on queries that never book, and confirm a negative keyword proposal.
- Monthly use: pull cost, calls and bookings by campaign for the report in [paid search for groomers](../../01-marketing/paid-search/_overview.md).

Example prompt: "Using the Google Ads connector, list the search terms from the last 30 days that cost more than $10 with zero conversions. Propose exact and phrase negatives at campaign level, show me the dry-run change list and any conflicts with my keywords, and wait for my yes before confirming."
