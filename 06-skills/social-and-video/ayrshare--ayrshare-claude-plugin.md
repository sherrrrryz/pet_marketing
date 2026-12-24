---
title: Ayrshare Claude Code plugin and MCP server (Ayrshare)
domain: skills
type: social-and-video
angle: ayrshare--ayrshare-claude-plugin
skill_name: ayrshare
publisher: Ayrshare
source_url: https://github.com/ayrshare/ayrshare-social-media-api-claude-plugin
kind: claude-plugin
runs_on: [claude-code, claude-ai, any-mcp-client]
requires: [Ayrshare account and API key, social accounts linked in Ayrshare, Claude Code 2.1.119 or later]
licence: MIT (plugin); proprietary API service
cost: needs paid Ayrshare subscription from $149/month
maintenance: "21 stars, last push 2026-12-24, plugin version 0.4.0"
verification: read-skill-text-partial
unread: "no record of whether every skill and reference file in the package was read"
jobs: [fill-the-book, report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [comparison.md, postiz--postiz-agent.md, buffer--buffer-mcp.md, coreyhaines31--social.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Ayrshare Claude Code plugin and MCP server

## What it is

Ayrshare's official plugin for Claude Code. It bundles a hosted MCP server (`https://api.ayrshare.com/mcp`, API-key bearer auth), thirteen skills (post, plan-and-schedule-campaign, draft-in-brand-voice, generate, media, analytics, history, comments, messages, profiles, webhooks, errors, getting-started), three agents (social manager, insights analyst, profile manager), a setup command and a confirmation hook. Ayrshare is a social media API company whose usual customers are software products that post on behalf of their own users.

A separate repo, `ayrshare/marketingskills`, was also checked. It is an older copy of the coreyhaines31 pack (25 skills, last push 2026-02-04, 16 stars) with no Ayrshare-specific content: a search for the word "ayrshare" in its README and its `social-content` skill returned nothing. It is not cataloged separately.

## What it does

Publishes and schedules to the networks Ayrshare supports (its README names Facebook, Instagram, LinkedIn, X, TikTok, YouTube, Pinterest, Reddit, Telegram, Threads and Bluesky), validates posts against each network's rules first, reads post history for voice matching, reads analytics, manages comments and direct messages, and can boost posts as paid ads.

## Trigger conditions

Skills fire on plain-language intent such as posting to a network at a time, showing recent posts, or planning a week of posts. `/ayrshare:setup` is the only slash command. `plan-and-schedule-campaign` loads whenever more than one scheduled post is wanted.

## Inputs and outputs

Inputs: message, platforms, media links, a schedule time in ISO 8601 UTC, and optionally a profile key that selects which client account to act as. Outputs: post identifiers per scheduled item, validation results, analytics and history.

## Tools and connectors required

An Ayrshare API key entered through the plugin configuration dialog and stored in the system credential store. Media must be reachable by link. X needs the user's own developer credentials.

## Method it encodes

- A learn, act, observe, stay-safe loop: read history and past performance, publish, read analytics, validate and confirm.
- Suggest and approve: draft and validate everything, show the whole calendar, schedule only after one explicit approval.
- No bulk endpoint exists; a campaign is a loop of validate then create, one post at a time, with an idempotency key per post so retries cannot duplicate.
- One timing model per post: a fixed time, the next auto-schedule slot, or evergreen auto-repost.
- Recover failures with the retry tool, never by creating the post again.
- A pre-tool hook makes the client ask the user before any tool with a live effect runs, including posting, commenting, messaging and boosting.

## Quality and depth

The most carefully engineered publishing plugin reviewed: dry-run validation, an enforced confirmation hook, duplicate protection and a written list of gotchas. `draft-in-brand-voice` grounded in real post history is a feature the other schedulers lack. It carries no content strategy.

## Maintenance, licence and cost

Plugin is MIT and pushed on the day of observation. The service is not cheap: per [ayrshare.com/pricing](https://www.ayrshare.com/pricing/) (read 2026-12-24) Premium is $149/month for one profile, Launch $299/month for up to ten profiles with a 28-day trial, Business from $599/month; no free plan is listed. The pricing page lists the MCP server as new but does not say which plans include it.

## Fit for a grooming business

Poor value for a single salon: $149 a month buys what Buffer does free or Postiz does for $29. It makes sense in two cases. A chain or franchise with ten or more locations can use the multi-profile model, one profile per salon, at $299 a month. A grooming-software vendor or a builder of a "growth agent for groomers" product could use Ayrshare underneath to post on behalf of many salons without obtaining its own approvals from each social network. For that builder the validation, idempotency and confirmation-hook patterns are worth copying even if a different scheduler is used.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Single salon: skip it; use Buffer or Postiz.
2. Chain: one profile per location; have the agent adapt one weekly theme into location-specific posts (town name, local booking link, that salon's dogs, with each owner's written permission) and schedule them in one approved batch.
3. Use post history to keep each location's voice consistent when staff change.
4. Agent builders: reuse the design pattern of validate, show the full plan, single approval, idempotent create.

Example prompt: "For each of our 12 location profiles, plan next week's five posts from the shared theme 'summer de-shed', swapping in each town's name and booking link. Validate every post, show me the full calendar in one table, and schedule nothing until I approve."
