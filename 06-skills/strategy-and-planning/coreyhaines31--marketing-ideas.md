---
title: marketing-ideas (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--marketing-ideas
skill_name: marketing-ideas
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-ideas
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.0.5 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the reference files, which hold the 139 ideas"
jobs: [fill-the-book]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--marketing-plan.md, cluster--coreyhaines31-partnerships-events-free-tools.md, celeryhq--local-business-marketing.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketing-ideas (coreyhaines31/marketingskills)

## What it is

An idea-library skill in Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-ideas). Its own title is "Marketing Ideas for SaaS". The main file is an index; the 139 ideas live in a reference file, which was not opened.

## What it does

Picks three to five tactics from a numbered library of 139 according to the user's product, stage, budget and timeline, then explains how to implement the chosen ones.

## Trigger conditions

Requests for marketing ideas or growth tactics, what to try next with little time or money, or what to do after the obvious channels. Full plans go to `marketing-plan`; single channels go to the channel skills.

## Inputs and outputs

Reads the shared context file, asks about product, audience and stage if unclear. Output is a short list of ideas with implementation detail in a set format.

## Tools and connectors required

None.

## Method it encodes

Curation over brainstorming: the agent chooses from a fixed, numbered library rather than inventing. Seventeen categories are indexed, among them content and SEO, competitor pages, free tools, paid ads, social and community, email, partnerships, events, PR, launches, product-led tactics, content formats, unconventional tactics, platforms, international and developer marketing. Guidance is cut by stage (pre-launch, early, growth, scale), by budget, by timeline, and by use case such as needing leads fast or growing on a low budget. One deep-dive reference covers guerrilla and direct-mail tactics with a three-rule test: relevance, relationship-building, precise targeting.

## Quality and depth

Main file about 850 words; two reference files and evals. The numbering lets `marketing-plan` cross-reference every idea with a status, which is clever. The library itself is the limit: Product Hunt, Chrome extensions, integration marketing, lifetime deals, developer relations and app marketplaces are a large share of it.

## Maintenance, licence and cost

MIT, free, actively maintained. alirezarezvani/claude-skills carries a near-copy under the same name with the same 139-idea framing (see [cluster--alirezarezvani-pricing-skills.md](cluster--alirezarezvani-pricing-skills.md)).

## Fit for a grooming business

Low as shipped. Judging from the category index, perhaps a fifth of the library applies to a local service: referrals, win-back email, short-form video, partnerships, giveaways, awards, review sites, direct mail. The rest assumes a software product and an online audience. A groomer who asks it for ideas will get tactics that need heavy filtering, unless the prompt forbids software tactics. The direct-mail rule set is the most transferable piece. A groomer-specific idea library (vet and pet-store partnerships, adoption-day tie-ins, breed meetups, new-mover mailers, seasonal de-shed pushes) is a clear gap; see `comparison.md`.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Ask for only low-budget, local, in-person or list-based ideas and pick two per quarter to test.
- Use the direct-mail rules to design a 200-piece new-neighbour postcard before paying for a wider drop.
- Keep a numbered list of tried ideas and results so the same failed tactic is not repeated.

Example prompt: "Give me five ideas from your library that work for a local dog grooming salon with a $200 monthly budget. Exclude anything that needs a software product, an app store or a B2B audience. For each: steps, cost, and how I count bookings from it."
