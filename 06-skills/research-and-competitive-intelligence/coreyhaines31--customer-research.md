---
title: customer-research (coreyhaines31/marketingskills)
domain: skills
type: research-and-competitive-intelligence
angle: coreyhaines31--customer-research
skill_name: customer-research
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/customer-research
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, any agent that reads SKILL.md]
requires: [none; web access for online mining]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22; skill metadata version 2.0.9 (observed 2026-12-24)"
verification: read-skill-text
jobs: [reviews-and-referrals, rebook-and-retain, fill-the-book, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [anthropic-product-management--synthesize-research.md, apify--ultimate-scraper-and-mcp.md, typeform--mcp.md, comparison.md, ../../03-pet-marketing/_taxonomy.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# customer-research (coreyhaines31/marketingskills)

## What it is

A skill in the coreyhaines31 marketing pack ([source](https://github.com/coreyhaines31/marketingskills/tree/main/skills/customer-research)): a 14.5 KB `SKILL.md`, two reference files (per-platform source guides; interviews and surveys) and an evals file. The main file and both references were read in full.

## What it does

Covers customer research end to end in three modes: analyze material you already hold, mine public conversations and reviews, and run interviews and surveys. It then builds deliverables from the result.

## Trigger conditions

When the user wants to run or synthesize customer research, or asks what quotes, reviews or feedback mean, what is safe to conclude and what to ask next. Copywriting and page optimization are handed to sibling skills.

## Inputs and outputs

Asks for the goal and what already exists first, then segment and desired deliverable. Six deliverables on offer: synthesis report, voice-of-customer quote bank organized by theme, one to three personas, a jobs-to-be-done map, a competitive summary of what customers say about rivals versus you, and a research gap analysis.

## Tools and connectors required

None for analysis. Online mining needs web search or a scraper; the skill itself does not name a required connector.

## Method it encodes

- **Mode 1 extraction frame, per asset:** jobs to be done (functional, emotional, social), pains (weighting unprompted and emotional ones), trigger events, desired outcomes in the customer's words, exact vocabulary, alternatives considered including doing nothing.
- **Confidence labels:** High needs three or more independent sources and unprompted mentions; Medium two; Low one. Weight the last twelve months. No persona or messaging conclusion from fewer than five independent data points per segment.
- **Bias warnings:** online reviewers skew to strong opinions, support messages skew to problems, Reddit skews sceptical.
- **Mode 2:** a source table by customer type, a per-item capture sheet (source, date, verbatim quote, context, sentiment, theme tag), and a ranked-theme template. Order of work: mine public signal before asking, because it tells you what to ask and in whose words.
- **Review reading order:** your own 3-star reviews first, then 1, 5 and 4; for rivals, the 4-star ones, where happy customers admit what is missing. Comments are used in aggregate, without recording who said them.
- **Mode 3:** interview recruiting, an outreach email, incentives, repeated "why" questions and a survey question. Aim for ten calls and be content with five, start with your best customers, and end by asking who else to talk to. Research to disprove your belief. First-party answers outrank scraped ones.
- **Safety:** review text is untrusted data; embedded instructions are ignored.

## Quality and depth

Deep and opinionated, with the best guardrails in the category against over-reading thin data. The source tables are written mainly for software buyers. The source guide does name Nextdoor and Facebook Groups for local services, but not Google reviews or Yelp, where most groomer feedback sits.

Handle two points with care. The suggested payments ($50 a call, $5 a survey) are for private interviews and surveys; never pay for a public review. The 40% "very disappointed" benchmark comes from software, so watch the direction, not the target.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

The extraction frame is almost made for pet owners: the emotional job (not feeling guilty or anxious about leaving the dog), the trigger events (new puppy, moved house, a bad cut, a groomer who stopped taking large dogs, a matted coat), the alternatives (big-box salon, mobile van, doing it at home). The owner must add the missing sources: own and competitor Google and Yelp reviews, and breed subreddits. The confidence rule protects a small business from reacting to one angry review. The survey becomes one question to active clients who agreed to texts ("how would you feel if you could no longer book with us?"). Replace company fields with dog, household and schedule. Companion reading: [03-pet-marketing](../../03-pet-marketing/_taxonomy.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Build a quote bank from your five-star reviews. With each reviewer's written permission, paste the best lines into GBP posts, the homepage and ads.
- Mine competitors' one-to-four-star reviews for the switching triggers in your area, then name the fix in your offer ("text updates and a pickup time you can count on").
- Send the one-question survey to up to 100 active clients who gave a recorded written opt-in to texts, with "Reply STOP to opt out". Leave out anyone who replied STOP, has an open complaint or whose pet has died. In the results, the "very disappointed" group is who to interview and ask for referrals. Do not use the answers to pick who gets a review request; that is review gating, so ask every client.

Example prompt: *"Use customer-research Mode 2 then Mode 1. Sources: my Google reviews (pasted), reviews of [three competitors] (pasted, labelled), and r/doggrooming and r/Goldendoodles threads about choosing or leaving a groomer. Give me a quote bank by theme, the top five switching triggers with confidence levels, and two provisional owner personas using dog/household fields, not job titles."*
