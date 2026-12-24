---
title: Paid Ads, formerly Claude Ads (AgriciDaniel/claude-ads)
domain: skills
type: paid-ads
angle: agricidaniel--paid-ads
skill_name: paid-ads (root skill `ads`, plus 33 `ads-*` sub-skills)
publisher: Daniel Agrici (AgriciDaniel)
source_url: https://github.com/AgriciDaniel/claude-ads
kind: claude-plugin
runs_on: [claude-code, claude-ai, codex, cursor, gemini-cli]
requires: [ad-account CSV exports or GAQL JSON; optional Python 3.11-3.13 runtime; optional ads MCP server]
licence: MIT
cost: free
maintenance: "12.0k stars, last push 2026-12-13, plugin version 3.0.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 38 reference files"
jobs: [run-ads, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: cost
related: [google--ads-mcp.md, meta--ads-mcp.md, thatrebeccarae--google-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Paid Ads, formerly Claude Ads (AgriciDaniel)

## What it is

A paid-media audit and operations plugin for Claude Code, also packaged for Codex and as a Markdown-only ZIP for claude.ai, at [github.com/AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads). Version 3.0.0 renamed the plugin from `claude-ads` to `paid-ads`. It is the heaviest-engineered ads skill I found: a root `ads` skill, 33 sub-skills, a Python package, JSON schemas, a safety policy and tests.

## What it does

Sub-skills I saw in the repository tree: one audit skill per platform (Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Reddit, Pinterest, Snapchat, X), plus `ads-audit`, `ads-math`, `ads-plan`, `ads-budget`, `ads-create`, `ads-creative`, `ads-generate`, `ads-launch`, `ads-monitor`, `ads-optimize`, `ads-test`, `ads-report`, `ads-landing`, `ads-attribution`, `ads-server-side-tracking`, `ads-competitor`, `ads-setup` and others. The README says active scoring exists only for Google (10 controls) and Meta (7 controls); the other platforms get structured findings without a composite score.

## Trigger conditions

Slash commands such as `/paid-ads:ads audit google`, or natural language on claude.ai. The `ads-google` description covers Search, Shopping, Performance Max, Demand Gen, search terms, negatives and conversion tracking, and is marked read-only.

## Inputs and outputs

Inputs: a setup profile (business model, goal, main conversion, monthly spend, approval rules) and evidence, meaning raw Google or Meta CSV exports or GAQL JSON with date range, currency and timezone. Outputs: schema-validated JSON findings where each control is pass, fail, unknown or not applicable, rendered to Markdown, HTML or PDF, plus Google Ads Editor bulk files for reviewed negatives or bid targets.

## Tools and connectors required

Full use needs a local Python environment for the deterministic diagnostics. Without it the claude.ai ZIP caps inline arithmetic at 25 rows. MCP servers are optional and, when present, must be locked read-only before an audit.

## Method it encodes

Numbers first, prose second: Python computes search-term waste, budget-limited impression share, Performance Max channel mix and Meta creative fatigue before the model writes anything. Platform optimization scores are treated as vendor incentives, not account health. Missing data stays unknown.

It refuses several things on purpose. It will not suggest negative keywords without a search terms report and an overblocking review, and will not hand out starter negative lists. Its budget and benchmark references reject fixed platform mixes and universal minimum budgets. Account changes stop at a draft unless a mutation gate passes: tested adapter, diff with blast radius, owner approval with ceilings, rollback action and verification after the write. Its MCP reference tells operators to pin Google's server to a reviewed version and allow only read tools.

## Quality and depth

Deep, dated and source-linked. The cost is complexity: installer scripts, a hash-locked virtual environment and vocabulary (control registry, claim ledger) written for agencies.

## Maintenance, licence and cost

MIT, free. Last push 2026-12-13. A reference file I read was marked verified 2026-11-27 with a refresh date.

## Fit for a grooming business

The README says it is built for agencies, consultants and in-house teams, and that is accurate. A groomer with one Search campaign gets a trustworthy waste audit from the claude.ai ZIP and two CSV exports, which is real value at low effort. The rest is over-built for them. I searched the root skill and the Google audit, budget, benchmark and conversion references for Local Services Ads, call tracking, store visits and local-business handling. I found one scored control on call assets (and the retirement of call-only ads in February 2027) and one on geographic targeting accuracy, and nothing on Local Services Ads. Low-volume accounts will see many controls return unknown. See [paid search for groomers](../../01-marketing/paid-search/_overview.md).

## How a groomer makes money with this

- Before installing, have someone who reads code check the instructions and scripts, and keep that exact version. The Markdown-only ZIP is the simpler route.
- Once a quarter, export the campaign and search terms reports and run the Google audit to find spend on terms that never book.
- Use `ads-math` to work out break-even cost per booked client from margin and first-year value.
- Keep everything in draft mode; apply changes yourself in Google Ads.

Example prompt: "Audit this Google Ads search terms export and campaign export (last 90 days, USD, Central time). I'm a single-location dog groomer spending about $700 a month. Show me wasted spend by word pattern, tell me which controls you could not check, and draft a negative keyword list for me to review. Do not change anything."
