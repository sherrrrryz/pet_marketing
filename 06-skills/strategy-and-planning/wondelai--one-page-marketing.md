---
title: one-page-marketing (wondelai/skills)
domain: skills
type: strategy-and-planning
angle: wondelai--one-page-marketing
skill_name: one-page-marketing
publisher: Wondel.ai (wondelai)
source_url: https://github.com/wondelai/skills/tree/main/one-page-marketing
kind: skill-pack
runs_on: [claude-code, codex, cursor, windsurf, pi, other agentskills.io agents]
requires: [none]
licence: MIT
cost: free
maintenance: "3.8k stars, last push 2026-12-24, skill v1.5.1 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its ten reference files"
jobs: [get-found, convert-leads, fill-the-book, rebook-and-retain, reviews-and-referrals, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--marketing-plan.md, cluster--hormozi-offer-skills.md, openai-academy--small-business-gpt-templates.md, ../../01-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# one-page-marketing (wondelai/skills)

## What it is

A small-business marketing-plan skill from Wondel.ai's MIT-licensed pack of book-derived frameworks, read at [github.com/wondelai/skills](https://github.com/wondelai/skills/tree/main/one-page-marketing). It encodes the nine-square "1-Page Marketing Plan" framework (the book is by Allan Dib). The repo ships the same skills for Claude Code, Codex, Cursor, Windsurf and Pi. Of everything catalogued here it is the only full-plan skill whose stated audience is a small business.

## What it does

Builds or scores a plan on a 3 × 3 grid. Before (prospect): target market, message, media. During (lead): capture, nurture, convert. After (customer): experience, lifetime value, referrals.

## Trigger conditions

Owner phrasings such as not knowing where to start with marketing, asking which channels to use, needing a marketing plan, or leads going cold. Single-page conversion problems are routed to a sibling skill.

## Inputs and outputs

Input is a description of the business and what marketing exists today. Output is a filled nine-square plan; when the user asks for an audit, a score out of 10 based on how many squares pass a one-question test each, with the failures named in plain words.

## Tools and connectors required

None.

## Method it encodes

Marketing is a sequential process, not a set of disconnected tactics. Each square has a core concept, key insights, a table of applications and copy patterns. Target market: score niches on personal fulfilment, value to the market and profitability, and go narrow. Message: a provable answer to why buy from you rather than the nearest competitor; if a competitor's name fits the message, it is too generic. Media: direct response only, trackable, one channel mastered before a second, cost to acquire compared with customer lifetime value. Capture and nurture: build a contact database because only a small share of a market is ready to buy now; respond to enquiries within minutes. After: map moments of truth, raise lifetime value, and ask for referrals with a script and a system instead of hoping. The quick diagnostic sets hard tests such as knowing acquisition cost per channel and a lifetime-value-to-acquisition-cost ratio of at least 3:1.

## Quality and depth

About 3,500 words plus ten reference files (one per square and a blank template with two worked examples) and routing evals in the repo. Concrete and scoreable. Local-service examples appear in its tables (a plumber, homeowners in a named area). It is a faithful summary of one book, so its numbers (response-time claims, opt-in targets) are the book's and are not sourced in the skill.

## Maintenance, licence and cost

MIT, free; the repo was pushed on the day of observation and lists 50 skills plus guided "journeys" such as `grow-business`.

## Fit for a grooming business

Strong. The nine squares fit a grooming business without translation: a niche (doodles within five miles), a message, Google Business Profile and neighbour mail as media, a booking link as capture, reminder texts as nurture, the first visit as conversion, the handover as experience, rebooking cadence and add-ons as lifetime value, and a referral ask. The "after" row is where groomers usually have the most unclaimed money. Weak spots: lead magnets and five-email sequences are less natural for a service people need in days, and nothing addresses capacity, seasonality or grooming prices.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Score the current marketing; most salons will fail squares 8 and 9, which are the cheapest to fix.
- Write one specific niche-and-message line and put it on the Google profile and van.
- Calculate annual client value against the cost of one new client before buying ads.

Example prompt: "Score my grooming salon against the nine squares and fill the gaps. Facts: 380 active clients, mostly small breeds, 70% from Google, no reminder texts, no referral ask, average ticket $72, visits every 7 weeks. Give me the one-page plan and the three squares to fix first."
