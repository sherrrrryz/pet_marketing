---
title: experiments (GrowthBook agent skills)
domain: skills
type: cro-and-landing-pages
angle: growthbook--experiments
skill_name: experiments (in the growthbook plugin, with feature-flags, analytics, gb-setup, growthbook-docs)
publisher: GrowthBook
source_url: https://github.com/growthbook/skills
kind: claude-plugin
runs_on: [claude-code, cursor, codex]
requires: [GrowthBook account and API key (cloud or self-hosted), GrowthBook SDK installed in the site's code, a connected data source with metrics]
licence: MIT
cost: free skills; needs a GrowthBook account (pricing not checked)
maintenance: "33 stars, last push 2026-12-23 (observed 2026-12-24); main GrowthBook repo 8.7k stars"
verification: read-skill-text-partial
unread: "six workflow reference files"
jobs: [report-results]
grooming_fit: 1
applies_to: [multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--ab-testing.md, digital-marketing-pro--cro.md, ../analytics-and-reporting/_overview.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# experiments (GrowthBook)

## What it is

GrowthBook is an open-source feature-flagging and experimentation platform. Its official agent plugin ([growthbook/skills](https://github.com/growthbook/skills), listed in the Claude Code marketplace as `growthbook`) contains five skills that call the GrowthBook REST API through a small bundled helper script, with no MCP server. The README and the `experiments` router skill were read; the six workflow reference files under it were seen in the listing only.

## What it does

`experiments` covers the A/B-test lifecycle inside a GrowthBook account: brainstorm ideas grounded in past stopped experiments, design a launchable spec (hypothesis, variations, metrics, sample size), create and start the experiment and wire it to a feature flag, refresh and interpret results, stop a test and optionally roll out the winner, and search or record durable "Learnings". Sibling skills handle the flag lifecycle (create, target, schedule, ramp, monitored rollout with auto-rollback), the metric catalog and analytics, API-key set-up and documentation lookup. The README counts 27 workflows in all.

## Trigger conditions

Mentions of experiments, split tests, variations, hypotheses, sample size, guardrail metrics, sample-ratio mismatch, chance to win, lift, declaring a winner, "have we tested this before" or "record this learning". Bandit experiments are recognized and redirected to the GrowthBook UI; flags, analytics and key configuration go to the sibling skills.

## Inputs and outputs

Input: an experiment idea or an existing experiment's name or ID, with an API key in the environment or in a config file written by `gb-setup`. Output: created or updated experiments and flags in the account, result interpretations, links into the GrowthBook app, and stored Learnings.

## Tools and connectors required

A shell to run the `gb-call` helper, a GrowthBook API key, and behind that a working GrowthBook installation: SDK in the website or app code, a data warehouse or analytics source connected, and metrics already defined. The skill creates none of these; when a metric is missing it tells the user to create it in the GrowthBook UI first.

## Method it encodes

- A router pattern: the skill file is a short index, and the agent reads only the one workflow file that matches the stage. This keeps context small.
- Methodology authority: the launch workflow is stated to be written by GrowthBook's head of data science and overrides both the other files and the agent's general A/B-testing intuition. The router names GrowthBook's own defaults (Bayesian by default, sequential testing widens intervals) and carries no statistics of its own.
- Design and brainstorm steps write nothing; flag changes go through draft, review and publish.
- Metrics must already exist and must live on the experiment's data source, or creation fails.
- Trusted links: the app origin comes from the helper, never derived from the API URL.

## Quality and depth

High as an operator's manual for one product: precise, guarded and maintained by the vendor (pushed the day before observation). It is not a teaching skill; for experiment reasoning in plain language `coreyhaines31--ab-testing.md` is better.

## Maintenance, licence and cost

MIT skills. GrowthBook itself is open source with a hosted option; account pricing was not checked.

## Fit for a grooming business

Essentially none for an independent groomer. The prerequisites (SDK in the site code, a data source, defined metrics, an engineering workflow with feature flags) do not exist on a Wix, Squarespace or booking-software site, and the traffic to reach a conclusion does not exist either (see the arithmetic in `coreyhaines31--ab-testing.md`). It is recorded here because it is the only experimentation platform plugin in the official marketplace, and because it shows what real testing infrastructure involves.

Who could use it: a franchise or large chain with a custom booking front end, an in-house or agency developer, and pooled traffic across dozens of locations; or a grooming-software vendor testing its own client-facing booking flow. For them, the monitored-rollout skill (ramp a new booking flow to 10% of visitors with a guardrail on completed bookings and automatic rollback) is the most valuable piece.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Independents: skip it. Make best-practice changes and compare before and after.
- Chains with a custom site: test big structural questions across all locations at once (deposit required vs not; show prices vs "from" prices; request form vs live calendar) with completed bookings as the goal metric and no-show rate as a guardrail.
- Record every result as a Learning so new marketing staff do not rerun old tests.

Example prompt (chain with GrowthBook installed): "Use the experiments skill. Design, but do not launch, a test of showing the next three available slots on every location page versus the current 'Book now' button. Goal metric: completed online bookings. Guardrail: calls to the location. First check our Learnings for anything similar."
