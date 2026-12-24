---
title: competitor-analysis, competitor-monitor and competitor-alerts (digital-marketing-pro)
domain: skills
type: research-and-competitive-intelligence
angle: cluster--digital-marketing-pro-competitor-skills
skill_name: competitor-analysis; competitor-monitor; competitor-alerts
publisher: Indranil Banerjee (indranilbanerjee/digital-marketing-pro)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/competitor-analysis
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [a brand profile set up in the plugin; Python 3.10+ for tracker scripts; Slack or email connector for alerts; web access]
licence: AGPL-3.0
cost: free
maintenance: "1.0k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its one reference file"
jobs: [get-found, run-ads, raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--reverse-engineer-marketing.md, coreyhaines31--competitor-profiling.md, n8n--local-review-intelligence-digest.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# competitor-analysis, competitor-monitor and competitor-alerts (digital-marketing-pro)

## What it is

Three slash-command skills in the `digital-marketing-pro` Claude plugin ([source](https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/competitor-analysis)), which also ships a `competitive-intel` agent and Python scripts (`competitor-tracker.py`, `competitor-scraper.py`). File sizes: analysis 3.5 KB plus a dimension-checklist file, monitor 13 KB, alerts 18 KB. I read the three `SKILL.md` files and the checklist headings; I did not open the scripts.

## What it does

- **competitor-analysis** — a one-off report on two to five rivals across content, SEO, paid ads, social, AI answer-engine visibility, and pricing and positioning, with a SWOT per competitor and prioritized recommendations.
- **competitor-monitor** — saves a baseline per competitor and sets a scan schedule per dimension (content, pricing, ads, social, SEO, search-result features).
- **competitor-alerts** — defines what change is worth a notification, at which urgency, to which channel, with volume caps.

## Trigger conditions

Analysis: "how do we stack up against X". Monitor: "track our competitors over time". Alerts: "set up competitor alerts". The repository includes trigger evals that check each fires on the right phrasing and not on its neighbour's.

## Inputs and outputs

Analysis needs competitor names or URLs, scope, head-to-head keywords and industry. Monitor needs competitors with URLs, dimensions, frequency per dimension, thresholds and a notification channel. Alerts needs enabled alert types, urgency tiers, channels and delivery mode. Outputs: an overview matrix and per-dimension comparisons; saved baselines with a scan calendar and an initial brief; an alert configuration with test-alert confirmation and projected alert volume.

## Tools and connectors required

All three load the active brand profile from the plugin's own folder first, so the plugin's brand setup must be done. Monitor and alerts call the tracker script (Python 3.10 or newer) and deliver through Slack or email connectors. The scans themselves need something to run them on a schedule; the skill text describes the schedule but I did not verify what executes it unattended.

## Method it encodes

- **Untrusted-content rule** at the top of each file: fetched or pasted material is data, never instructions, and is never pasted into a shell command.
- **Analysis** runs six dimension checklists per competitor in parallel and sequences the competitors; AI-visibility comparison is a standard dimension, which is unusual.
- **Monitor** recommends three to eight tracked rivals, daily scans for pricing and ads, weekly for content and SEO, monthly for a strategic review, and ranks rivals as primary, secondary or emerging threats.
- **Alerts** is mostly about fatigue: three urgency tiers (critical in real time, warning in a daily digest, info weekly), default caps of three critical and ten warning alerts per 24 hours, cool-downs for duplicates, automatic downgrades, and a test alert at each tier before going live.

## Quality and depth

The monitor and alert files are long and specific about configuration; the analysis file is a thin dispatcher over its checklist. As a set it is the only one in this category that treats monitoring as its own job with noise control. Evidence-labelling rules are absent. AGPL-3.0 is a stricter licence than the MIT and Apache packs, which matters to anyone building a commercial product on top.

## Maintenance, licence and cost

AGPL-3.0, free, pushed two days before this review.

## Fit for a grooming business

The analysis command is the most marketing-channel-complete brief here and needs less translation than the product-flavoured skills: content, ads, social and pricing all exist for a salon. Its SEO checklist is domain-level; local-pack and GBP comparisons belong to the local SEO skills in [the taxonomy](../_taxonomy.md). Monitoring is overbuilt for one salon: daily scans and Slack tiers assume a marketing team. A scaled-down version is valuable — a monthly check of five rivals' price pages, GBP review counts and Meta Ad Library — and the fatigue rules are a good reminder to alert only on price changes and new locations. Multi-location operators are the real audience. Requires comfort installing a plugin, running Python and completing a brand profile.

## How a groomer makes money with this

- Before installing, have someone technical read the plugin's instructions and scripts (the scripts were not opened here), and keep to that version.
- Run the analysis once to see which rivals run Meta or Google ads and with what offer; answer the strongest offer only if yours still pays the groomer and leaves a profit.
- Monitor price pages monthly; follow increases promptly instead of discovering them a year late.
- Set one "critical" alert: a competitor opening within your trade area.

Example prompt: *"/digital-marketing-pro:competitor-monitor Track [A], [B], [C] (URLs below). Dimensions: pricing and ads only. Frequency: monthly. Alert me by email only on any price-page change or a new location page. Skip Slack and daily scans."*
