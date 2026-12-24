---
title: Hootsuite MCP servers — Perch, Nest, Lumen, Parliament (Hootsuite)
domain: skills
type: social-and-video
angle: hootsuite--mcp-servers
skill_name: Hootsuite MCP (Perch / Nest / Lumen / Parliament)
publisher: Hootsuite
source_url: https://www.hootsuite.com/integrations/mcp
kind: mcp-server
runs_on: [claude-ai, chatgpt, any-mcp-client]
requires: [active Hootsuite account with access to the matching product, social accounts connected in Hootsuite]
licence: proprietary
cost: needs paid Hootsuite subscription (plan tiers not stated on the page read)
maintenance: "vendor-hosted at mcp.hootsuite.com; vendor page read 2026-12-24"
verification: listing-only
jobs: [fill-the-book, convert-leads, report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [comparison.md, buffer--buffer-mcp.md, metricool--metricool-mcp.md, ayrshare--ayrshare-claude-plugin.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Hootsuite MCP servers

## What it is

Four vendor-hosted MCP servers that Hootsuite lists on its integrations page, each mapped to one of its products. Only the vendor's product page was read; no tool schemas or documentation of individual tools were opened, so treat capability detail as the vendor's summary.

| Server | Address | Purpose per the vendor |
|---|---|---|
| Perch | `mcp.hootsuite.com/perch` | Content creation, planning, drafting, cross-posting, scheduling, recommended times, analytics |
| Nest | `mcp.hootsuite.com/nest` | Social inbox: triage, assign, reply with saved responses, resolve, tag, review comments |
| Lumen | `mcp.hootsuite.com/lumen` | Listening: mentions, sentiment, trends, competitor intelligence, influencer discovery |
| Parliament | `mcp.hootsuite.com/parliament` | Employee advocacy: approved content for staff to share |

## What it does

Splits social work into four permissioned surfaces. Perch is the publisher. Nest is the only connector found in this category that handles the inbox, meaning comments and messages, as a first-class job. Lumen covers listening, which none of the other schedulers offer.

## Trigger conditions

Used when the relevant connector is enabled and the user asks to draft or schedule (Perch), work the inbox (Nest), check mentions or sentiment (Lumen), or share approved content (Parliament). The vendor says ChatGPT and Claude have pre-built connectors and that Microsoft Copilot and Gemini need a custom remote server added by an administrator.

## Inputs and outputs

Not documented on the page read beyond the capability list.

## Tools and connectors required

An active Hootsuite account, access to the specific product behind each server, and social accounts already connected in Hootsuite. Sign-in is through the Hootsuite workspace and permissions follow the user's account.

## Method it encodes

None about content. The vendor states that organisations keep control over publishing and that human review is part of the flow. Hootsuite also publishes separate legal terms for the MCP servers.

## Quality and depth

Cannot be judged from the product page. The four-server split is a sensible permission design for teams: the person who answers comments does not need publishing rights.

## Maintenance, licence and cost

Proprietary, vendor-run. The page does not say which plans include which server, nor list rate limits, regions or supported networks per server. No price is quoted here because none was on the page read; unlike Buffer and Metricool, the page mentions trials and demos but no free plan.

## Fit for a grooming business

Marginal for a single salon on cost and complexity. Relevant in two situations. A multi-location chain that already pays for Hootsuite gets agent access for free in the sense that the connectors sit on the existing subscription; Nest would let an assistant triage comments and messages across all locations, which is where booking questions arrive. And Parliament matches a real grooming tactic, groomers sharing the salon's posts to their own followers, but only at a staff size that justifies the product. For everyone else, the lesson is the gap it exposes: none of the affordable connectors handles the inbox.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

1. If you already pay for Hootsuite: enable only Nest in Claude or ChatGPT.
2. Each morning ask the assistant to list unanswered comments and messages that mention price, availability or booking, and draft replies using your saved responses; send after review. Messages about a sick, injured or badly matted pet go to a person, with no booking link.
3. Use Lumen to watch mentions of your salon name and the town plus "groomer" for recommendation requests you can answer.
4. If you do not already pay for Hootsuite: do not start for this; use Buffer and answer messages natively.

Example prompt: "Using Hootsuite Nest: show me every unresolved Instagram and Facebook conversation from the last 48 hours across our four salon profiles that asks about price or appointments. Draft a reply to each from our saved responses with the right location's booking link, and assign any complaint, or any mention of a sick, injured or badly matted pet, to the location manager with no draft. Send nothing."
