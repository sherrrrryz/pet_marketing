---
title: campaign-plan (Anthropic marketing plugin)
domain: skills
type: strategy-and-planning
angle: anthropic-marketing--campaign-plan
skill_name: campaign-plan
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing/skills/campaign-plan
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none]
licence: Apache-2.0
cost: free
maintenance: "installed marketing plugin v1.2.0; upstream repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book, rebook-and-retain]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, indranilbanerjee--yearly-planner.md, coreyhaines31--offers.md, ../../03-pet-marketing/grooming-offers/_overview.md, ../../01-marketing/offers-pricing-psychology/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# campaign-plan (Anthropic marketing plugin)

## What it is

A single-file skill in Anthropic's `marketing` knowledge-work plugin, installed on this machine and published at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing/skills/campaign-plan). It runs in Claude Code and Cowork as the `/campaign-plan` command or when a user asks to plan a campaign.

## What it does

Turns a goal ("fill January", "launch a membership") into a ten-section campaign brief: overview with a measurable objective, audience, key messages, channel strategy, a week-by-week content calendar table, the list of assets to produce, success metrics, budget split, risks, and next steps.

## Trigger conditions

Loaded when the user runs the slash command or asks to plan, design or build a campaign, a launch, a lead-generation push or an awareness effort, or wants a dated content calendar with dependencies.

## Inputs and outputs

Asks for four things before writing: goal, target audience, timeline with fixed dates, and budget range (optional; without it the plan stays channel-agnostic). Optional extras: product, differentiators, past results, brand rules, geography. Output is a formatted brief in chat, followed by an offer to deepen a section, draft the assets, or re-cut the plan for another budget.

## Tools and connectors required

None. One line says to pull historical benchmarks if a product-analytics connector is attached; otherwise the user supplies numbers. Nothing is sent or published.

## Method it encodes

A five-part spine: objective, audience, message, channel, measure. Objectives are classed as awareness, consideration, conversion, retention or advocacy and must be SMART. Messaging follows a four-question ladder (why care, what is the solution, why you, what to do). Channels are picked from owned / earned / paid tables with "best for", typical metrics and effort level, chosen by where the audience is and what budget exists. The calendar is built backward from milestones, with production lead times (for example, several business days for an email or landing page), funnel-stage coverage, and about a fifth of slots left open. Budget guidance: put most paid spend on the highest-confidence channel, keep a test reserve and a 10–15% contingency. Metric tables are given per campaign type.

## Quality and depth

About 2,100 words, no reference files, scripts or evals. It is a solid template with sensible defaults, not an opinionated strategist: it will not tell you a campaign idea is weak, and it has no offer, pricing or seasonality logic. Examples and benchmarks are B2B (MQLs, webinars, whitepapers, percent-of-revenue budgets for SaaS).

## Maintenance, licence and cost

First-party, Apache-2.0, free. Ships inside a plugin whose other skills (email-sequence, draft-content, performance-report) pick up the calendar's assets.

## Fit for a grooming business

The structure transfers almost unchanged; the vocabulary does not. A groomer must replace "MQL" with booked appointments, drop webinars and guest posts, and add the channels the tables omit: Google Business Profile posts, SMS to the client list, front-desk scripts, door hangers. It plans one campaign, not a year; pair it with a calendar skill for the annual view. Suits every business type, most useful to salons and chains with a client list and at least one staff member to hand tasks to.

## How a groomer makes money with this

- Plan one campaign per slow period (post-holiday January, late-summer back-to-school) with a booked-appointments target instead of "awareness".
- Use the dependency column so the booking link and offer terms exist before any text goes out, and send marketing texts only to clients with a recorded written opt-in, with an opt-out line. Leave out open complaints and pets that have died. Canada needs consent for email too.
- Re-run with "budget $0" to get an owned-channel-only version.

Example prompt: "/campaign-plan Fill 40 open weekday slots in the three weeks after New Year at my two-groomer salon. Audience: 600 past clients, a third not seen in 10+ weeks. Channels I have: SMS and email (only clients who opted in, no open complaints or deceased pets), Google Business Profile, Instagram. Budget $150. Measure by appointments booked, not clicks."
