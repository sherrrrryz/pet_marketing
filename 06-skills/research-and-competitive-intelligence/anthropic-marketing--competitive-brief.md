---
title: competitive-brief (Anthropic marketing plugin)
domain: skills
type: research-and-competitive-intelligence
angle: anthropic-marketing--competitive-brief
skill_name: competitive-brief
publisher: Anthropic (knowledge-work-plugins, `marketing` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing/skills/competitive-brief
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [web search; optional SEO connector (Ahrefs / Similarweb) per the plugin's CONNECTORS.md]
licence: Apache-2.0
cost: free (paid SEO connectors optional)
maintenance: "installed v1.2.0; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, fill-the-book, raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [anthropic-product-management--competitive-brief.md, coreyhaines31--competitor-profiling.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# competitive-brief (Anthropic marketing plugin)

## What it is

A single-file skill (about 13 KB, no reference files or scripts) in Anthropic's `marketing` knowledge-work plugin, installed on this machine at v1.2.0. It runs wherever the plugin runs (Cowork, Claude Code) and is invoked as `/competitive-brief <competitor or segment>`. Source: [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing/skills/competitive-brief).

## What it does

Researches named competitors by web search and writes a positioning and messaging comparison: per-competitor profiles, a messaging matrix, a content gap analysis, opportunities, threats and three to five recommended actions. It then offers a one-page battlecard, gap-exploiting messaging, a deeper dive or a monitoring plan.

## Trigger conditions

Loaded when the user runs the slash command or asks for a competitive analysis, competitor research or market comparison; the description also mentions battlecards, unclaimed messaging angles, and reacting to a competitor's move.

## Inputs and outputs

Needs competitor names (required), plus optionally your own positioning and a focus list (messaging, features, content, news, pricing, audience). Output is a seven-part markdown brief dated with the research date. Your own column in the matrix is only filled when you supplied your positioning.

## Tools and connectors required

Web search is the only hard requirement. The plugin's connector file maps an SEO slot to Ahrefs and Similarweb, but the skill text never requires them. With no web tool it degrades to whatever the user pastes.

## Method it encodes

- **Source list.** Primary sources are the competitor's own site, blog, social profiles, press and job posts; secondary are review sites, analyst reports, news, social listening, SEO tools, filings and forums. The review sites named are software ones (G2, Capterra, TrustRadius, Product Hunt).
- **Profile template.** Overview, messaging analysis (tagline, value proposition, three to five themes, tone, how they frame the problem), product positioning, content strategy, strengths, weaknesses (including complaint themes from reviews).
- **Messaging frameworks.** Value proposition broken into promise, evidence, mechanism, uniqueness; a narrative read (villain, hero, transformation, stakes); a five-point strength check (clarity, differentiation, proof, consistency, resonance).
- **Content gap tables** by topic and by format.
- **Positioning.** A fill-in positioning statement, a 2x2 map with suggested axes, four category strategies, and a list of pitfalls (for example, positioning against a rival instead of for a customer need).
- **Battlecard.** Their pitch, honest strengths, weaknesses, your differentiators with proof, objection handling, "landmine" questions, win/loss themes.
- **Cadence.** Deep analysis quarterly, a monthly scan, alerts in between.

It is a template-and-framework skill: it tells the agent what sections to fill, not how to verify a claim. There is no rule separating observed fact from inference.

## Quality and depth

Medium depth. Strong on messaging analysis, which most rivals skip. Weak on evidence discipline and silent on local signals: nothing about Google Business Profile, map pack, service menus, booking flows or price lists. The example axes and sources are all B2B SaaS.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic, free. Installed v1.2.0.

## Fit for a grooming business

The messaging half transfers well: how does the salon two streets away describe itself, what does it promise nervous-dog owners, what proof does it show? The SaaS baggage (funding, analyst reports, webinars, job posts as strategy signals, enterprise axes) is noise for a groomer. The owner must tell the agent to swap in local sources — Google reviews, Yelp, Nextdoor, Facebook, the competitor's price page and booking widget — and local axes (price vs. specialization, walk-in convenience vs. one-on-one calm). It collects no structured local data, so pair it with a connector from [comparison.md](comparison.md). Suits any business type; a multi-location operator gets most from the battlecard for front-desk staff.

## How a groomer makes money with this

- Find a claim nobody local owns and that is always true of your shop ("cat-only Tuesdays", "one dog at a time, no cages", "senior-dog specialists") and put it in the GBP description, homepage headline and ad copy.
- Turn the objection-handling table into a phone script for "the place down the road is $15 cheaper".
- Re-run quarterly; a competitor that adds mobile service or a membership is a prompt to respond before clients drift.

Example prompt: *"/competitive-brief Compare my salon (one-on-one grooming, no cage drying, $85 small-dog full groom) with [Salon A], [Salon B] and the PetSmart on [street]. Ignore SaaS sources; use their websites, Google and Yelp reviews, Facebook pages and price lists. Give me the messaging matrix, the positioning nobody has claimed, and a five-line phone script for price objections."*
