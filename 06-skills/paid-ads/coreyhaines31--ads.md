---
title: ads (coreyhaines31/marketingskills)
domain: skills
type: paid-ads
angle: coreyhaines31--ads
skill_name: ads
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/ads
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none; optional ad-account exports or an ads MCP server]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill version 2.8.3 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 17 reference files"
jobs: [run-ads, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ad-creative.md, coreyhaines31--conversion-tracking.md, alirezarezvani--paid-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ads (coreyhaines31/marketingskills)

## What it is

The paid-media strategy skill in Corey Haines's `marketingskills` pack, the most-starred marketing skill pack on GitHub. It is a `SKILL.md` (about 32 KB) plus 17 reference files and an evals file, at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ads). It runs in any agent that reads the Agent Skills format.

## What it does

- Decides whether ads are worth running, on which channel, and with what budget split.
- Plans campaign structure, naming, audiences and bidding for Google, Meta and LinkedIn (with shorter notes on X, TikTok and ChatGPT Ads).
- Diagnoses a rising cost per acquisition and makes kill / keep / scale calls.
- Runs a weekly or daily account check and an itemized Google Ads audit from data the user supplies.

## Trigger conditions

Loads when the user wants to plan, run or fix paid ads on Google, Meta or LinkedIn, or asks a judgement question about them. Its description hands ad copy to `ad-creative` and pixel work to `conversion-tracking`.

## Inputs and outputs

Inputs: goal, target cost per acquisition, budget, offer, landing page, audience, and any past results. It first looks for a shared context file (`.agents/product-marketing.md`) so it does not re-ask. Outputs: a written plan or diagnosis in Markdown that ends with facts, hypotheses and missing data. Unavailable inputs are labelled missing instead of estimated.

## Tools and connectors required

None. The opening persona says the agent has account access, but the skill ships no connector; without an MCP server it works from pasted exports and screenshots.

## Method it encodes

The body is a router. For any live-account decision the agent must load the matching reference before answering, because thresholds live there. The references I saw listed cover: payback-period math (it argues against LTV:CAC as a planning number), a Google Search playbook (intent ladder, match-type gates, negatives, bidding by conversion volume, Performance Max guardrails), a Meta decision system, a LinkedIn B2B playbook, account-based marketing, an operating check that ends in HOLD / FIX / TEST / INVESTIGATE calls, audit guardrails with pass / fail / unknown scoring, a guide to reading Google Ads data honestly (withheld search terms, conversion-date quirks), and a 34-check Google audit aimed at Search, Shopping and Performance Max.

Opinions worth noting: raise budgets about 20% at a time; put audience knowledge into creative first and targeting second on Meta; merge any campaign that cannot reach roughly 15 to 30 conversions a month; hold broad match until 30+ monthly conversions, smart bidding and a tight negative list all exist.

## Quality and depth

Deep and current (dated platform notes through December 2026). Strong on evidence discipline. The weakness for this audience is framing: benchmarks in the Search playbook are labelled B2B SaaS (cost per lead $80 to $400+), and the worked examples are trials, demos and whitepapers.

## Maintenance, licence and cost

MIT, free, actively maintained (pushed two days before this review).

## Fit for a grooming business

What transfers: the intent ladder, match-type gates, negatives, the consolidation rule and the operating check. What does not: LinkedIn, account-based marketing, ecommerce feeds, and every benchmark. I searched the skill body and the Google, audit, setup and operating references for Local Services Ads, call tracking, store visits, radius targeting and small-budget guidance. The only hit was one checklist line about adding a call extension. A groomer spending $300 to $1,500 a month will never reach the conversion volumes the bidding rules assume, so the skill's own logic points to one consolidated Search campaign on manual or capped bidding. It will not tell them about Local Services Ads at all. See [paid search for groomers](../../01-marketing/paid-search/_overview.md) for the missing local layer.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Use it as a weekly reviewer, not a builder: export the search terms and campaign reports, then ask for HOLD / FIX / TEST calls.
- Supply the local facts it lacks: service radius, a monthly budget cap, the value of a first-year client, and that calls and bookings are the conversions.
- Pair it with [lsa-ads](garrettjsmith--lsa-ads.md) or [local-services-ads-manager](insightfulpipe--local-services-ads-manager.md) for the pay-per-lead product.

Example prompt: "I run a two-groomer salon and spend $900 a month on one Google Search campaign. Here is the last 30 days of search terms and campaign data. My first-year client value is $480. Run the operating check and tell me what to hold, fix or test, and list any data you are missing."
