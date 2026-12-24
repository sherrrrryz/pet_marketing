---
title: Third-party ads MCP servers (Windsor.ai, Pipeboard, Markifact, Adspirer, Ryze, cohnen/mcp-google-ads)
domain: skills
type: paid-ads
angle: cluster--third-party-ads-mcp-servers
skill_name: windsor-ai plugin; Pipeboard meta-ads-mcp; Ads by Markifact; Adspirer; Ryze AI; cohnen/mcp-google-ads
publisher: Windsor.ai; Pipeboard; Markifact; Adspirer; Ryze AI; cohnen
source_url: https://github.com/windsor-ai/claude-windsor-ai-plugin
kind: mcp-server
runs_on: [claude-code, claude-ai, chatgpt, cursor, any-mcp-client]
requires: [an account with the vendor and OAuth to each ad platform; cohnen needs your own Google Ads API credentials]
licence: mixed (see table)
cost: free tiers, then about $23 to $249 a month (see table)
maintenance: see table (observed 2026-12-24)
verification: read-readme
jobs: [run-ads, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [google--ads-mcp.md, meta--ads-mcp.md, cluster--other-platform-ads-connectors.md, comparison.md, ../../01-marketing/paid-search/_overview.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Third-party ads MCP servers

## What it is

Hosted connectors from companies other than the ad platforms, which sit between an AI client and one or more ad accounts. They exist because Google's official server needs developer set-up and Meta's covers only Meta. Six were checked. Verification depth differs and is stated per row.

| Server | What I opened | Reads | Changes | Safety model stated | Cost | Maintenance and licence |
|---|---|---|---|---|---|---|
| **Windsor.ai plugin** ([repo](https://github.com/windsor-ai/claude-windsor-ai-plugin)) | README, `.mcp.json`, `google-ads` and `windsor-manage` skill text; listed in the official Claude plugin marketplace cached on this machine | 350+ sources including Google, Meta, TikTok, LinkedIn and Microsoft Ads, GA4, Business Profile | Pause or enable, budgets, bids, negatives, create Search and Performance Max campaigns, Meta campaigns and lead forms | Read, propose, confirm, execute; one change per confirmation; new campaigns created paused; spend-affecting actions return a preview token first | Vendor's own comparison page: free tier with 1 source and 1 account; Basic $23 a month | MIT, 2 stars, pushed 2026-12-23 |
| **Pipeboard** ([repo](https://github.com/pipeboard-co/meta-ads-mcp)) | README | Meta (130+ tools) and, through the wider service, Google, TikTok, Snap, Reddit and more | Campaigns, creatives, budgets; a "generic mutate" tool on Google | Explicit confirmation on writes; new campaigns start paused where supported | README: free plan then paid tiers. A competitor's page lists Pro at $29.90 a month (not checked on Pipeboard's site) | Business Source License 1.1; 1.4k stars; **repository archived**, last push 2026-12-01; hosted service continues per README |
| **Ads by Markifact** ([Claude directory listing](https://claude.com/plugins/ads-by-markifact), [facts page](https://www.markifact.com/facts)) | Directory listing and vendor facts page | 50+ platforms | Campaigns, budgets, bids, keywords, audiences, creatives | Every write waits for approval; Team plan can restrict to read-only | Free trial credits; Pro $79 a month; Team from $249 | Listing v1.0.14 dated 2026-12-18; repo MIT, 64 stars |
| **Adspirer** ([llms.txt](https://www.adspirer.com/llms.txt)) | Vendor's machine-readable summary | Google, Meta, LinkedIn, TikTok, Amazon, ChatGPT Ads | Create Search and Performance Max campaigns, pause and enable; scheduled agents described as ranging up to fully autonomous | Not described on the page read | Free 15 tool calls a month; $49, $99, $199 tiers | Hosted; not otherwise checked |
| **Ryze AI** ([site](https://www.get-ryze.ai)) | Home page only | Google, Meta, Microsoft, TikTok, LinkedIn ads plus analytics | Yes; describes agents that apply changes | Approve and deny buttons shown in the demo; autonomy level unclear | "Flat monthly fee", no figure on the page | Hosted; not otherwise checked |
| **cohnen/mcp-google-ads** ([repo](https://github.com/cohnen/mcp-google-ads)) | README | Google Ads: list accounts, run queries, campaign and ad performance | None seen in the tool list | Not applicable | Free; needs your own developer token and OAuth client | MIT, 730 stars, last push 2025-10-16 |

## What it does

Reporting across ad accounts in plain language, and for five of the six, changes to live campaigns after some form of confirmation.

## Trigger conditions

Connectors do not auto-load. Windsor.ai and Markifact also ship skills that load on phrases such as "pause", "budget" or "wasted spend".

## Inputs and outputs

Input: a signed-in vendor account with ad accounts linked. Output: tables, and change previews followed by executed changes.

## Tools and connectors required

Each needs OAuth from the vendor to the ad platform. That gives a third company standing access to the ad account.

## Method it encodes

The Windsor.ai skills are the only ones here whose text I read, and they encode a real procedure: never guess field or action names; resolve the target to an ID before changing it; budgets are absolute values, never deltas, so read the current value first; show Google money in both dollars and micros; never claim a change succeeded without the tool's result; never invent budgets, bids or copy. An `/optimization-review` command is described as read-only and safe to run unattended.

## Quality and depth

Uneven. Windsor.ai is documented and in the official marketplace. Pipeboard's code repository is archived. cohnen's server is stale by a year and predates Google's own. Vendor comparison pages are marketing and contradict each other on details.

## Maintenance, licence and cost

See the table. None of the hosted services takes a share of ad spend on the pages I read.

## Fit for a grooming business

These are what makes agent-run ads reachable for a non-technical owner: sign in, link the account, ask questions. For a groomer the read side is the win, since a weekly plain-English answer to "what did I waste" replaces a report nobody reads. The write side is where risk sits (see [comparison](comparison.md)). At grooming budgets a $79 to $249 monthly tool is hard to justify against $300 to $1,500 of ad spend; the free tiers of Windsor.ai (one source, one account) and Adspirer (15 calls a month) roughly match what a single-location shop needs. None of the pages read mentions Local Services Ads or call tracking. Windsor.ai's plugin also reads Google Business Profile, which matters more to a groomer than a fifth ad platform. Background on the channel: [paid search for groomers](../../01-marketing/paid-search/_overview.md).

## How a groomer makes money with this

- Before connecting, check what access the vendor asks for, pick read-only where offered, and set spending limits inside the ad platform.
- Connect one Google Ads account on a free tier and run a wasted-spend review each week.
- Approve negative keywords and pauses one at a time. Refuse budget increases proposed by the agent until you have checked bookings.
- Revoke the vendor's access in your Google account if you stop using it.

Example prompt: "Run the read-only optimization review on my Google Ads account for the last 30 days. Number each proposal, show the spend behind it, and do not change anything until I reply with the numbers I approve."
