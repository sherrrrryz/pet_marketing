---
title: Product-analytics plugins — PostHog, Amplitude, Fullstory, Looker (cluster)
domain: skills
type: analytics-and-reporting
angle: cluster--product-analytics-plugins
skill_name: posthog, amplitude, fullstory, looker
publisher: PostHog; Amplitude; Fullstory; Google (Looker)
source_url: https://github.com/PostHog/ai-plugin
kind: claude-plugin
runs_on: [claude-code, cowork, cursor, codex, gemini-cli, any-mcp-client]
requires: [an account with the respective analytics product, with its tracking installed in a website or app]
licence: MIT (PostHog, Amplitude, Fullstory plugins); Apache-2.0 (Looker plugin); underlying products proprietary or usage-priced
cost: plugins free; each needs its vendor's product (pricing not checked)
maintenance: "PostHog installed v1.6.0, 110 stars, push 2026-12-23; Amplitude 51 stars, push 2026-12-21; Fullstory 11 stars, push 2026-12-23; Looker 59 stars, push 2026-12-21, beta (observed 2026-12-24)"
verification: read-readme
jobs: [report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [comparison.md, microsoft--clarity-mcp.md, google--analytics-mcp.md, accoil--product-tracking-skills.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Product-analytics plugins: PostHog, Amplitude, Fullstory, Looker

## What it is

Four vendor plugins in the official Claude Code marketplace that connect an agent to a product-analytics or business-intelligence platform. They are grouped because they share one audience (software product and data teams) and one limitation for groomers. READMEs and marketplace entries were read; individual skill files inside them were not.

| Plugin | Source | What the README says |
|---|---|---|
| PostHog (installed here, v1.6.0) | [PostHog/ai-plugin](https://github.com/PostHog/ai-plugin) | Official plugin giving access to PostHog analytics, feature flags, experiments, error tracking and insights through a hosted MCP server with OAuth. Installs in Claude Code, Cursor, Codex, Gemini CLI and others. Includes a gate that asks before sensitive writes, and optional capture of Claude Code sessions to PostHog's LLM analytics. |
| Amplitude | [amplitude/mcp-marketplace](https://github.com/amplitude/mcp-marketplace) | Official plugin whose README pitch is "Turn your AI assistant into a product analyst". The repository holds about 38 skills, including chart and dashboard analysis and creation, experiment monitoring, tracking-plan audit, daily and weekly briefs, and replay-based UX audit. Also the default product-analytics connector in Anthropic's marketing and data plugins. |
| Fullstory | [fullstorydev/fullstory-skills](https://github.com/fullstorydev/fullstory-skills) | Connects to the Fullstory MCP server (more than 30 tools per the README) and adds skills for building segments, metrics and funnels and linking every answer to the sessions behind it. Describes scheduled "loops" such as a weekly drop-off review. |
| Looker | [GoogleCloudPlatform/looker-plugin](https://github.com/GoogleCloudPlatform/looker-plugin) | Packages Google's prebuilt Looker MCP server; explore models, run queries, build dashboards and write LookML. Marked beta. This is enterprise Looker, not the free Looker Studio. |

## What it does

Each lets an agent query events, funnels, cohorts, session replays or modelled business data that already exist inside the vendor's platform, and in some cases create charts, dashboards or experiments there.

## Trigger conditions

Vendor skills load on requests naming the platform or its objects (a chart, a dashboard, an experiment, a session). The PostHog plugin installed on this machine exposes three slash commands, all concerned with sending Claude Code session logs to PostHog rather than with marketing analytics.

## Inputs and outputs

Input: a plain-language question about product usage. Output: numbers, charts or links back into the vendor's interface.

## Tools and connectors required

An account on the platform and, critically, **its tracking code installed in a product that generates events**. No account, no data. None offers a paste-a-spreadsheet mode.

## Method it encodes

Varies. The Fullstory README describes the most explicit analytical discipline: reuse segments and metrics the team already built before creating new ones, verify the result, and return a link so a person can check the agent's work. Amplitude's skill list encodes recurring analyst routines (daily brief, weekly brief, experiment monitoring). PostHog's and Looker's plugins are closer to raw tool access plus safety gates.

## Quality and depth

High for their intended users, all vendor-maintained and pushed within a week of observation. Depth for a non-software business is beside the point.

## Maintenance, licence and cost

Plugin code is open source (MIT or Apache-2.0). Each depends on a commercial platform whose pricing was not checked in this research.

## Fit for a grooming business

Low, stated plainly. These tools measure how users behave inside a digital product. A grooming salon's product is a haircut. Its "events" (appointment booked, completed, no-show, rebooked) live in grooming software, which none of these platforms reads and into which a groomer cannot install a tracking script. A groomer who installed PostHog or Amplitude on a brochure website would get page views, which GA4 and [Clarity](microsoft--clarity-mcp.md) already provide free and more simply.

Who might use one: a franchise or software-enabled chain that has built its own customer app or booking site and employs a product or data person; or a company building a growth agent for groomers, which would use them to measure its own product. For the cohort and retention questions these tools are famous for, a groomer gets the same answer from an appointment export and the method in [cohort analysis](../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md).

They are recorded here because they are prominent in the marketplace and pre-wired into Anthropic's plugins, so a groomer exploring Cowork will see them and should know to pass.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- By not buying one. The time and subscription go further on booking-software reports and a monthly spreadsheet review ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- If you own a custom booking app, connect whichever of these it already uses and ask one question monthly: where in the booking flow do new users drop out.
- Borrow the idea, not the tool: a weekly brief of the same five numbers, produced on a schedule, is the habit these plugins sell.

Example prompt (only for a chain with its own booking app instrumented in PostHog):

> Using PostHog, show the funnel from "booking started" to "service selected" to "time selected" to "booking confirmed" for new users in the last 30 days, split by mobile and desktop, and tell me the step with the largest drop.
