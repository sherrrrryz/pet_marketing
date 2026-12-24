---
title: campaign-plan, media-plan and pricing-test (digital-marketing-pro)
domain: skills
type: strategy-and-planning
angle: cluster--digital-marketing-pro-campaign-and-pricing
skill_name: campaign-plan; media-plan; pricing-test
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor, copilot-cli, other Agent Skills platforms per the plugin manifest]
requires: [brand profile under ~/.claude-marketing/ (optional, falls back to defaults); Python 3.10+ for pricing-test; CRM data for grounded panels]
licence: AGPL-3.0-only
cost: free
maintenance: "1.0k stars, last push 2026-12-22, plugin v3.48.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 60 of each skill"
jobs: [fill-the-book, run-ads, raise-prices-and-upsell]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, indranilbanerjee--yearly-planner.md, anthropic-marketing--campaign-plan.md, cluster--alirezarezvani-pricing-skills.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# campaign-plan, media-plan and pricing-test (digital-marketing-pro)

## What it is

Three standalone planning commands from the `digital-marketing-pro` plugin, read at [github.com/indranilbanerjee/digital-marketing-pro](https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills) (first 60 lines and outline of each). Unlike the plugin's growth-plan chain they can be run on their own. The plugin also lists `launch-plan`, `qbr-plan`, `budget-optimizer`, `roi-calculator`, `what-if` and `simulate`; those were seen in the file list only.

## What it does

- **campaign-plan** writes a multi-channel campaign plan: objectives, segments, channel mix, budget table, phased timeline, KPIs and a risk register.
- **media-plan** builds a paid media plan: channel split, weekly flighting, audience-to-channel matrix, creative rotation, measurement, contingency and reach and frequency estimates.
- **pricing-test** tests three to eight price points against synthetic audience panels grounded in CRM data and reports acceptable range, revenue-maximizing and volume-maximizing prices by segment.

## Trigger conditions

Requests such as building a quarter's campaign plan, planning a quarter's ad budget, or testing a set of price points.

## Inputs and outputs

campaign-plan asks for goal, product, audience, budget, timeline and constraints. media-plan asks for ten inputs including dates, total budget, channels, audiences, creative on hand, geography, competitor spend, historical channel performance and seasonality. pricing-test asks for a service description, price points, segments, current price and optional competitor prices. Outputs are structured documents; pricing-test adds a stated confidence level and a list of real-world validation methods.

## Tools and connectors required

All three first try to load a brand profile, guidelines and agency procedures from a local folder, and continue with defaults if none exists. pricing-test runs a bundled Python script (`audience-simulator.py`).

## Method it encodes

campaign-plan classifies the objective, loads shared planning references instead of re-deriving them, phases the work (pre-launch, launch, sustain, optimize, wrap-up) and, before anything goes to a client, runs a zero-context review that flags money figures and benchmark rates not supported by the brief. media-plan allocates by efficiency with minimum effective spend per channel, holds back 10–15% as contingency with trigger criteria, and treats ads inside AI answers as a test line, citing its sources with dates. pricing-test borrows the logic of Van Westendorp and Gabor-Granger studies but asks simulated buyers; it says plainly that directional sensitivity is usable and exact conversion rates are not. Every skill opens with a rule that fetched or pasted content is untrusted data.

## Quality and depth

About 600, 1,220 and 1,210 words, leaning on shared reference files. Process-heavy and safety-conscious; the unsupported-figure check is a good idea any plan skill could copy. The vocabulary is agency and enterprise: programmatic display, connected TV, account-based marketing, client approval chains.

## Maintenance, licence and cost

Very active; AGPL-3.0-only; free.

## Fit for a grooming business

Low for an owner, moderate for an agency or a chain's marketer. campaign-plan overlaps Anthropic's `campaign-plan` and is harder to run. media-plan is sized for budgets and channel counts a groomer does not have; a salon spending a few hundred dollars on Google and Meta needs a paragraph, not flighting tables. pricing-test is the interesting one: simulated price testing costs nothing, but a synthetic panel knows nothing about a specific neighbourhood, and the skill's own caveat applies doubly. A real test (quote the new price to the next 20 new clients) is cheap and better.

## How a groomer makes money with this

We did not read these skills past line 60. Before installing, have someone who reads code check the instructions and scripts, and keep that exact version.

- An agency managing several salons can standardize seasonal campaign plans and catch unsupported numbers before sending them.
- A chain can use the contingency rule: keep 10–15% of ad budget for a slow-week push.
- Use the simulated price test only to shortlist two candidate prices, then test them on new clients.

Example prompt: "Write a campaign plan for a spring de-shed promotion at a three-location grooming business: goal 150 add-on bookings in six weeks, $1,200 total budget, channels limited to SMS and email (only clients who opted in, with an opt-out line), Google Business Profile and Meta ads. Flag every number you assumed."
