---
title: yearly-planner and growth-plan (digital-marketing-pro)
domain: skills
type: strategy-and-planning
angle: indranilbanerjee--yearly-planner
skill_name: yearly-planner (with growth-plan)
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/yearly-planner
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor, copilot-cli, other Agent Skills platforms per the plugin manifest]
requires: [a completed digital-marketing-pro engagement (Parts 1–7 and a Growth Plan); brand profile files under ~/.claude-marketing/]
licence: AGPL-3.0-only
cost: free
maintenance: "1.0k stars, last push 2026-12-22, plugin v3.48.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 90 (yearly-planner) and line 60 (growth-plan)"
jobs: [fill-the-book, rebook-and-retain, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: other
related: [comparison.md, cluster--digital-marketing-pro-campaign-and-pricing.md, anthropic-marketing--campaign-plan.md, coreyhaines31--marketing-plan.md, ../../02-pet-grooming/capacity-scheduling/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# yearly-planner and growth-plan (digital-marketing-pro)

## What it is

Two linked skills in Indranil Banerjee's `digital-marketing-pro` plugin (164 skills and a twelve-part agency engagement flow per its manifest), read at [github.com/indranilbanerjee/digital-marketing-pro](https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/yearly-planner) (first 90 lines of `yearly-planner`, first 60 lines plus outline of `growth-plan`). `yearly-planner` is the only skill found in this research whose stated output is a twelve-month marketing calendar, which is the artifact this category's grooming angle most needs.

## What it does

`growth-plan` produces "Part 8" of the engagement: an 11-section, 20–30 page strategy document with three-scenario forecasts and a 30/60/90-day plan. `yearly-planner` then turns it into an operational calendar: four quarterly themes, twelve monthly sub-sections, seasonal strategy, campaign architecture, content pillars, per-channel cadence, budget pacing and a quarterly review schedule.

## Trigger conditions

Asking to plan the whole year month by month (yearly-planner) or to write the strategy document for a client (growth-plan).

## Inputs and outputs

Both read files produced earlier in the plugin's flow: four core documents, preparation documents (campaign architecture, KPI tree, content pillars), a living project instruction file and the brand profile with geography. Both refuse to run if those are missing and instruct the user to complete earlier parts. Each month in the calendar gets a theme, two to four initiatives with owner and deadline, always-on activity, key dates, a weekly content overview, budget and KPI targets.

## Tools and connectors required

Declared tools are file read, write, edit and search only. No external connector is needed, but the prerequisite documents are.

## Method it encodes

Strategy before calendar; the calendar must trace back to the strategy rather than be invented. Seasonality is tied to the brand's geography: the skill ships an India market context file (festive season, wedding season, financial year-end, monsoon) and says to apply equivalent seasonality elsewhere. Each month separates new initiatives from always-on work and carries its own budget and targets. Quarterly reviews are scheduled in advance. The growth plan must present conservative, base and optimistic outcomes and stay under about 30 pages.

## Quality and depth

`yearly-planner` about 1,150 words, `growth-plan` about 1,570, each backed by a template file elsewhere in the plugin. The monthly anatomy is the best calendar structure seen. The cost is the dependency chain: it cannot be used alone, and it assumes an agency running a formal client engagement. Seasonality content is India-first; no US retail or pet calendar is included.

## Maintenance, licence and cost

Very active (pushed two days before observation). AGPL-3.0-only, which matters to anyone embedding it in a commercial product: AGPL carries copyleft obligations that extend to network use, so check them before building on it. Free to use.

## Fit for a grooming business

The structure is what a groomer wants; the route to it is not. No owner will complete seven agency parts to get a calendar. Borrow the monthly anatomy by prompt, or use Anthropic's `campaign-plan` once per season. The seasonal table would have to be replaced with a grooming one: spring shed, pre-summer shave-downs, back-to-school lull, pre-Thanksgiving and December holiday rush, January slump, plus local dates (this seasonal list is general trade knowledge, unsourced). Best suited to a chain with a marketing manager or an agency serving groomers.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Build a twelve-month grid with the same seven fields per month; pre-sell December slots in October and plan a January win-back for clients who opted in to messages, leaving out open complaints and pets that have died.
- Mark the annual price-increase date and the 60-day notice date in the calendar.
- Assign each month a budget and one booking KPI so slow months get the spend.

Example prompt: "Make me a twelve-month marketing calendar for a US dog grooming salon using this monthly structure: theme, two to four initiatives with owner and deadline, always-on activity, key dates, weekly content themes, budget, KPI targets. Use US pet-grooming seasonality, a February 1 price increase, and a $300 monthly budget."
