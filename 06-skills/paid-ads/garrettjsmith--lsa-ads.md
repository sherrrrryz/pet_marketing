---
title: lsa-ads (garrettjsmith/localseoskills)
domain: skills
type: paid-ads
angle: garrettjsmith--lsa-ads
skill_name: lsa-ads
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/lsa-ads
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor]
requires: [none; optional LSA Spy and Local Falcon MCP servers for ranking data]
licence: MIT
cost: free
maintenance: "168 stars, last push 2026-12-21, skill version 1.1.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: [run-ads, get-found, convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [insightfulpipe--local-services-ads-manager.md, cluster--garrettjsmith-local-ppc-and-map-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# lsa-ads (garrettjsmith/localseoskills)

## What it is

An advisory skill for Google Local Services Ads (LSA), the pay-per-lead units at the top of local results. It is one skill in Garrett Smith's `localseoskills` pack, an 11 KB `SKILL.md`, read in full, at [github.com/garrettjsmith/localseoskills](https://github.com/garrettjsmith/localseoskills/tree/main/skills/lsa-ads). The pack's other skills are filed under `seo-and-local-seo/`; this one is filed here because its job is paid.

## What it does

- Checks whether LSA is available in the user's country and category.
- Explains setup, verification and the Google Verified badge.
- Gives a ranking-factor model and an optimization playbook.
- Covers lead handling, crediting of bad leads, metrics and multi-location management.

## Trigger conditions

Loads when the user mentions LSA, Local Services Ads, Google Verified (or the older Guaranteed and Screened names), pay per lead, LSA ranking, leads, disputes or budget. Map-pack ads and ordinary geo-targeted search ads are routed to sibling skills.

## Inputs and outputs

It asks six questions: category and eligibility, service areas, current status, answer rate and lead volume, weekly budget and target cost per lead, and who answers the phone. Output is conversational advice with a next-step table pointing at other skills in the pack.

## Tools and connectors required

None for advice. For live ranking data it points to an LSA Spy connector and to Local Falcon for geographic visibility. Without them the agent works from what the owner reports.

## Method it encodes

Country first: the skill lists the 11 countries where LSA runs, dated and linked to Google, and tells the agent to stop if the user is elsewhere. Then eligibility: always confirm category and area in Google's checker before quoting budgets.

It records the October 2025 change in which Google merged its three trust badges into one Google Verified badge and ended the money-back guarantee program, and tells the agent not to promise a guarantee. It ranks responsiveness as the largest lever: answer every call in business hours, return missed calls within 15 minutes, answer messages within an hour. Then reviews, proximity, hours, budget and complaint history. Budget advice is to start on automatic bidding, move to manual bids when offered, and watch weekly pacing. For bad leads it gives a five-step dashboard dispute within 30 days, lists wrong service and out-of-area leads as creditable, and calls not disputing a common mistake. Leads should be marked booked so the system learns. Benchmarks are given for home services, legal and healthcare, flagged as market-dependent.

## Quality and depth

Medium depth and clear, but out of date on three points:

- **Lead disputes: the skill is wrong.** Google states "Manual lead disputes are no longer supported" ([Google Ads Help](https://support.google.com/google-ads/answer/18550592?hl=en)). Charged leads are reassessed automatically, usually within 30 days, and leads for a job type or area you do not serve are no longer credited ([Local Services Help](https://support.google.com/localservices/answer/15100654?hl=en)). The [InsightfulPipe LSA skill](insightfulpipe--local-services-ads-manager.md) has this right. Pages checked 2026-12-24.
- **Platform.** It never mentions that Google is moving LSA into Performance Max with pay-per-lead goals, in phases from August 2026 ([Google](https://support.google.com/google-ads/answer/17213585?hl=en)).
- **Bidding.** That move removes manual bids, which the skill recommends.

Its partial category list includes veterinarian but not pet grooming; Google's own list of supported verticals does include pet grooming ([Google](https://support.google.com/google-ads/answer/17326460?hl=en)). It also calls responsiveness the biggest factor in one place and reviews the first in another.

## Maintenance, licence and cost

MIT, free, pushed 2026-12-21. Small project by star count, but actively edited.

## Fit for a grooming business

This is one of only two skills found that are about LSA at all, and the only one that covers set-up. Fit was lowered from 4 to 3 because its credit, bidding and platform advice no longer matches Google. The responsiveness and review advice applies directly to a salon where the groomer cannot pick up mid-groom. Check your own address in Google's tool; current platform detail is in [our Local Services Ads notes](../../01-marketing/paid-search/local-services-ads.md). No benchmark here is for pet care, and the skill gives no dollar guidance for small weekly budgets.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run Google's eligibility checker for your ZIP and category, then use the skill to plan verification and profile set-up.
- Fix the phone first: decide who answers during grooming hours, because the skill ranks responsiveness as the biggest LSA factor and calls missed calls the largest waste of spend.
- Mark every booked lead as booked. Ignore the dispute steps: switch off services and ZIP codes you do not want, and rate bad leads in the lead survey.

Example prompt: "I'm a mobile dog groomer in the Phoenix suburbs. Google's checker says Local Services Ads are open to me. I can spend $100 a week and I miss about a third of calls while I'm grooming. Plan my LSA set-up, service area and call handling. Manual disputes and manual bidding are gone, so leave them out, and tell me what to check each week."
