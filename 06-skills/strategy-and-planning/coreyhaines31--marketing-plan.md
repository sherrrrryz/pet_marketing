---
title: marketing-plan (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--marketing-plan
skill_name: marketing-plan
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-plan
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [none required; optional Ahrefs / GA4 / Stripe MCP or exports; writes to ~/marketing-plans/]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v1.2.8 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 14 reference files"
jobs: [get-found, fill-the-book, rebook-and-retain, reviews-and-referrals, raise-prices-and-upsell, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--product-marketing.md, coreyhaines31--marketing-ideas.md, wondelai--one-page-marketing.md, indranilbanerjee--yearly-planner.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketing-plan (coreyhaines31/marketingskills)

## What it is

The planning flagship of Corey Haines's MIT-licensed skill pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-plan). It casts the agent as a fractional CMO producing a 12-month plan. Installed with `npx skills add coreyhaines31/marketingskills`, so it runs in Claude Code and other coding agents.

## What it does

Builds a 13-section plan organized by the AARRR funnel (acquisition, activation, retention, referral, revenue): executive summary, strategic frame, scored current state, one section per funnel stage, a 90-day roadmap, a 12-month outlook, an operations stack, an idea bank cross-referencing the pack's 139 ideas, and measurement with owners and open decisions.

## Trigger conditions

Requests for a full marketing, growth or go-to-market plan, a 90-day plus 12-month roadmap, or help sequencing several initiatives with a fixed team and budget. It tells the agent not to load for single-channel work or idea lists.

## Inputs and outputs

Three phases: intake and research saved to a file, an interactive review of each section, then a compiled `final_plan.md`. State is kept under `~/marketing-plans/<client-slug>/` so the session can resume. Output is one long markdown document meant to paste into Notion.

## Tools and connectors required

None mandatory. It checks for SEO, analytics and billing connectors and otherwise uses what the user provides. It needs file-system access, so it suits coding agents more than chat.

## Method it encodes

Strong opinions. Marketing is treated as a compounding portfolio of small assets rather than a campaign calendar; every move must name its mechanism and a leading indicator or be labelled an experiment with a kill rule. A "problem size × frequency" gate checks the market before planning. The current state is scored 0–5 on a 17-section rubric. Budget is set by a revenue-based or goal-based formula with a 10–20% experimental layer; effort is split 70/20/10 across current, next and experimental work. The 90-day roadmap runs unblock, foundation, velocity, compound, with owners. The plan must show what is being skipped and why, and unknowns (especially acquisition cost) go to an explicit open-decisions list.

## Quality and depth

About 4,200 words plus 14 reference files (methodology, template, rubric, budget planning, market sizing, a worked example) and an evals file. The deepest planning skill found. Its weakness is audience: funding-stage tiers, ARR phases, hiring a first marketer and seven client archetypes that are all software, hardware or commerce companies. No local-service archetype exists.

## Maintenance, licence and cost

Very actively maintained, MIT, free.

## Fit for a grooming business

The skeleton is right for a grooming chain or an ambitious salon: funnel-tagged moves, honest capacity, a 90-day roadmap with owners. The baggage is heavy: investor language, "activation" defined as app onboarding, an idea bank of software tactics. A groomer would need to tell it to drop funding stages, define activation as first visit completed and rebooked, and swap the idea bank for local tactics. Overkill for a solo groomer; `one-page-marketing` suits them better.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Use the 0–5 current-state scoring to find the weakest stage (often retention or referral) and spend the first 90 days there.
- Use the goal-based budget formula with grooming numbers: new clients needed × cost to acquire one, checked against annual client value.
- Keep the "skipped and why" list to stop chasing every new channel.

Example prompt: "/marketing-plan my-salon. We are a three-groomer salon, not a startup: ignore funding stages and SaaS metrics. Acquisition = new pet households, activation = first groom rebooked, retention = visits per dog per year, revenue = average ticket and add-ons. Budget $600/month, owner does the marketing 3 hours a week."
