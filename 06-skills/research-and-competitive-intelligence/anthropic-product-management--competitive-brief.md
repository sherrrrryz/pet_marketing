---
title: competitive-brief (Anthropic product-management plugin)
domain: skills
type: research-and-competitive-intelligence
angle: anthropic-product-management--competitive-brief
skill_name: competitive-brief
publisher: Anthropic (knowledge-work-plugins, `product-management` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/competitive-brief
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [web search; optional knowledge-base and chat connectors]
licence: Apache-2.0
cost: free
maintenance: "installed v1.2.0; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [raise-prices-and-upsell, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [anthropic-marketing--competitive-brief.md, coreyhaines31--competitor-profiling.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# competitive-brief (Anthropic product-management plugin)

## What it is

The product-management plugin's skill of the same name as the marketing one, but a different text (about 15 KB, single file). Installed here at v1.2.0; source in [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/competitive-brief). Invoked as `/competitive-brief <competitor or feature area>`.

## What it does

Produces a product-side competitive brief: competitor overview, a rated feature comparison matrix, positioning analysis, strengths and weaknesses, opportunities, threats, and "strategic implications" (what to build, accelerate, drop, match or differentiate on). Follow-ups offered: executive one-pager, battle cards, a how-to-win guide, a monitoring plan.

## Trigger conditions

Used when a decision about what to offer depends on rivals: feature prioritization, deciding where to match versus differentiate, sales battle cards, board or investor material.

## Inputs and outputs

Asks three scoping questions: which competitors or feature area, which focus (full comparison, one feature area, pricing and packaging, go-to-market, positioning), and what decision the brief informs. Output is markdown with tables for the comparisons and a short implications section.

## Tools and connectors required

Web search. If a knowledge base or chat tool is connected, it also looks for earlier competitive documents and internal mentions; neither exists for a typical groomer, and the skill works without them.

## Method it encodes

- **Define the competitive set in four rings:** direct (same problem, same customer, same way), indirect (same problem, different approach, including doing nothing), adjacent (could move in) and substitutes.
- **Feature comparison with a rating scale**, not ticks: Strong / Adequate / Weak / Absent, or 0–5 for deep dives. Group capabilities by what buyers evaluate; weight by what customers care about; rate on real experience and reviews, not marketing claims.
- **Positioning analysis** through a four-level message architecture: category claimed, differentiator, promised outcome, proof points. Then look for unclaimed, crowded, emerging and vulnerable positions.
- **Win/loss analysis:** interview questions for won and lost customers, segmenting reasons, common patterns (feature gap, pricing structure, incumbent advantage, trust).
- **Market trends:** a six-question frame per trend, a signal-versus-noise test, and four responses (lead, fast-follow, monitor, ignore).
- **Stated opinions:** be honest about where rivals are ahead; note pricing caveats; treat reviews as the best unfiltered source; date the analysis because it goes stale.

## Quality and depth

Medium to deep on frameworks, shallow on data collection (a one-line list of things to search). It overlaps the marketing version on positioning and battle cards, but adds the competitor rings, the rating scale, win/loss and trends, and drops messaging and content analysis. Like its sibling it has no observed-versus-inferred rule.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, free, v1.2.0 installed.

## Fit for a grooming business

Reframe "features" as the service menu and policies and this becomes the better of the two Anthropic briefs for a groomer's pricing and menu decisions. The four rings map neatly: direct = other salons; indirect = mobile vans and home-based groomers; adjacent = vets, daycares and pet stores adding grooming; substitutes = self-wash stations and owners clipping at home. The rating scale works for a row-by-row menu comparison (de-shedding, teeth brushing, cat grooming, express service, online booking, deposits, pickup windows, Sunday hours). Win/loss questions turn into what to ask a new client who just switched from another groomer, or a lapsed one. Drop funding, changelogs, job posts and analyst sources.

## How a groomer makes money with this

- Build the service-menu matrix for five local rivals; any row where you are "Strong" and everyone else is "Weak" or "Absent" is a premium-priced add-on or a headline.
- Any row where everyone but you is "Adequate" (for example online booking) is a conversion leak to close first.
- Use the win-interview questions on the next ten new clients: what did they compare, what nearly sent them elsewhere. That is free positioning research.

Example prompt: *"/competitive-brief Feature area: full-groom service and policies for small dogs within 5 miles of [ZIP]. Competitors: [A], [B], [C], PetSmart [location], and the mobile van [D]. Treat 'features' as services, add-ons, booking method, deposit/no-show policy, hours and wait time for a first appointment. Rate each Strong/Adequate/Weak/Absent with the evidence URL, and tell me where to differentiate versus match."*
