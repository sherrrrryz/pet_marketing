---
title: klaviyo-analyst (thatrebeccarae/claude-marketing)
domain: skills
type: email-and-sms
angle: thatrebeccarae--klaviyo-analyst
skill_name: klaviyo-analyst
publisher: Rebecca Rae Barton (thatrebeccarae/claude-marketing; README install path names dgtldept/claude-marketing)
source_url: https://github.com/thatrebeccarae/claude-marketing/tree/main/skills/klaviyo-analyst
kind: skill-pack
runs_on: [claude-code, cowork, claude-ai, cursor]
requires: [Klaviyo account, Klaviyo MCP server (recommended) or a Klaviyo API key for the fallback scripts]
licence: MIT
cost: free skill; needs a Klaviyo account
maintenance: "274 stars, last push 2026-12-15; skill metadata version 1.1.0, updated and tested 2026-05-14 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the last third of the skill text, the reference files and the scripts"
jobs: [rebook-and-retain, report-results]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: retention
related: [comparison.md, klaviyo--mcp-server.md, ../../01-marketing/email-sms-marketing/segmentation.md, ../../01-marketing/lapsed-customer-reactivation/lapsed-segmentation.md, ../../01-marketing/email-sms-marketing/core-automated-flows.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# klaviyo-analyst (thatrebeccarae/claude-marketing)

## What it is

A Klaviyo-specific audit and strategy skill from the `claude-marketing` pack, part of its `email-lifecycle` plugin alongside `klaviyo-developer` and an email composer. It ships a 21 KB `SKILL.md`, a `REFERENCE.md`, `EXAMPLES.md` and fallback Python scripts. It is the clearest example found of a *skill written to sit on top of a vendor MCP server*: its audit workflow is expressed as an ordered list of Klaviyo MCP tool calls. Verification note: roughly the first two thirds of the skill text was read; the reference and example files were not.

## What it does

Audits a Klaviyo account (flows, segments, campaigns, deliverability, event data, integrations, attribution) and turns findings into prioritized recommendations with implementation specs. It is an analyst, not a sender.

## Trigger conditions

Questions about Klaviyo marketing strategy, email or SMS automation, segmentation, flow optimization or lifecycle marketing. API and SDK questions are routed to `klaviyo-developer`.

## Inputs and outputs

Input is access to the account, preferably through the Klaviyo MCP with `?read-only=true` appended so write tools are disabled at the protocol level. Output follows a four-phase structure and ends in three-tier recommendations (finding with evidence, plain-language recommendation, build spec), sequential test plans, an estimated uplift against the current revenue baseline, and a phased roadmap.

## Tools and connectors required

Klaviyo's official MCP server at `https://mcp.klaviyo.com/mcp` (connector directory in Claude apps, or `claude mcp add` in Claude Code), with a local `uvx` install as an alternative. The author notes connectors need a paid Claude plan and that an Owner, Admin or Manager role is needed on the Klaviyo side. The skill says the MCP exposes "40+ tools"; Klaviyo's own tools page on 2026-12-24 lists far more, so the skill's inventory is dated. Without the MCP, the bundled scripts use an API key.

## Method it encodes

- **Four-phase audit**: status inventory (every list, segment, flow, campaign, metric, integration, profile property), configuration teardown per flow (trigger, smart-send, exclusions, timing, branching), data-structure audit (duplicate or missing events, properties collected but unused), then recommendations.
- **An ordered tool sequence** of thirteen read-only steps, from account details through flow and campaign reports to sampled events.
- **An essential-flows checklist** of ten flows: welcome, abandoned cart, browse abandonment, post-purchase, winback at 60–90 days, sunset, review request, replenishment, birthday, VIP.
- **Engagement tiers** by recency (active to 30 days, warm to 90, at-risk to 180, lapsed beyond) and RFM segmentation.
- **Benchmark tables** by business model, each with good, great and warning bands; no sources cited.
- SMS appears as a capability bullet (TCPA, quiet hours, opt-in) and a Klaviyo-versus-Attentive comparison, not as a compliance procedure.

## Quality and depth

Deep within its niche and practical about safety (read-only by default; a note distinguishing read tools from write tools). The trigger-architecture advice (prefer direct event triggers over segment-entry triggers fed by synced properties) is the kind of detail generic skills lack. Weak points: entirely e-commerce; the version tested is seven months old against a fast-moving server; unsourced benchmarks.

## Maintenance, licence and cost

MIT, free. Repo pushed 2026-12-15; this skill last marked tested 2026-05-14.

## Fit for a grooming business

Low as-is. Few groomers run Klaviyo, and the checklist revolves around carts, catalogs and orders. Two ideas are worth lifting into a grooming agent: the recency tiers (re-cut to grooming intervals, for example on-schedule, due, overdue, lapsed) and the "what flows are missing" checklist (re-written as confirmation, reminder, post-visit review ask, rebook nudge, win-back, birthday). A multi-location group that sells retail online and already uses Klaviyo is the only direct fit.

## How a groomer makes money with this

Before installing, have someone who reads code check the instructions and fallback scripts (we did not read the scripts), and keep that exact version. Any flow you build goes only to clients who opted in to that channel, and skips open complaints and pets that have died. Ask every client for a review the same way.

- If on Klaviyo: run the read-only audit to find the missing flow, typically no win-back or no review request, and build that one first.
- If not: borrow the tiering. Clients one to two weeks past their usual interval get a nudge; those far past it get the win-back; those gone a year get sunset. See `../../01-marketing/lapsed-customer-reactivation/lapsed-segmentation.md`.

Example prompt: "Use klaviyo-analyst in read-only mode. Inventory my live flows and tell me which of the essential flows are missing or have no exit filter for people who already booked. Rank fixes by expected revenue and say what evidence each is based on."
