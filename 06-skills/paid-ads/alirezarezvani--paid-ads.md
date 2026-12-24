---
title: paid-ads and ad-creative (alirezarezvani/claude-skills)
domain: skills
type: paid-ads
angle: alirezarezvani--paid-ads
skill_name: paid-ads; ad-creative
publisher: Alireza Rezvani (alirezarezvani)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/paid-ads
kind: skill-pack
runs_on: [claude-code, codex, gemini-cli, cursor]
requires: [none; Python for the bundled scoring and validation scripts]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; both skills v1.0.0, metadata updated 2026-03-06 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its five reference files or two scripts"
jobs: [run-ads]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ads.md, coreyhaines31--ad-creative.md, thatrebeccarae--google-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# paid-ads and ad-creative (alirezarezvani/claude-skills)

## What it is

Two ads skills in the `marketing-skill` folder of Alireza Rezvani's large multi-domain pack (the repository description claims 410 skills) at [github.com/alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/paid-ads). `paid-ads` is 13 KB with five reference files and two Python scripts. `ad-creative` is 11 KB with two references and one script.

## What it does

- `paid-ads`: campaign strategy for Google, Meta, LinkedIn and X, covering structure, targeting, bids, retargeting and budgets, with an account health score and a return-on-ad-spend model.
- `ad-creative`: ad copy for search and social, checked against platform character limits and policy by a validator script.

## Trigger conditions

`paid-ads` for campaign strategy on the four platforms; `ad-creative` for any ad copy request, before writing. Each description points to the other for the adjacent job.

## Inputs and outputs

Both read `.claude/product-marketing-context.md` if it exists, then ask about goals, offer, audience and current state. Outputs: a Markdown plan, a numeric health score from the scorer script, and validated copy sets.

## Tools and connectors required

None beyond Python for the scripts. No connector is included; data is pasted.

## Method it encodes

The opening of `paid-ads` is the same text as [Corey Haines's `ads` skill](coreyhaines31--ads.md): the same persona sentence, the same four context blocks, the same platform table and the same account tree and naming convention. It looks like a derivative of an earlier version of that skill. It lacks the 17 reference playbooks the original now carries, and it reads the older context filename.

What it adds is the scoring system. Each check is weighted by severity (critical 5.0, high 3.0, medium 1.5, low 0.5), category scores roll up into a platform score by fixed weights (for Google, conversion tracking 25% and wasted spend 20% lead the list), and platforms are combined by budget share. The reference says a single critical failure should sink a category, on the reasoning that a missing conversion tag invalidates everything after it. It includes a "3× CPA kill rule" and one small-budget flag: a cost-per-acquisition target under $5 with less than $50 a day cannot exit the learning phase.

`ad-creative` positions the agent as a creative director and runs every line through the validator before delivery.

## Quality and depth

Shallow to medium. The scripts are the differentiator; the prose is older and thinner than the skill it resembles. Metadata on both skills is dated March 2026 while the repository itself was pushed in December, so these two skills do not appear to be actively revised.

## Maintenance, licence and cost

MIT, free. Large, popular repository; these skills look static.

## Fit for a grooming business

Low. Everything useful here exists in a better-maintained form elsewhere: strategy in [coreyhaines31/ads](coreyhaines31--ads.md), scored audits in [thatrebeccarae/google-ads](thatrebeccarae--google-ads.md) or [Paid Ads](agricidaniel--paid-ads.md), copy in [coreyhaines31/ad-creative](coreyhaines31--ad-creative.md). The one reason to pick it is if the owner already uses this pack for other work and wants a character-limit validator that runs locally. I found no Local Services Ads, call tracking, local targeting or Business Profile content in either skill body or the scoring reference. See [paid search for groomers](../../01-marketing/paid-search/_overview.md) for the local layer.

## How a groomer makes money with this

We have no record of reading the scripts. Before running the validator, have someone who reads code check the instructions and scripts, and keep that exact version.

- Use the validator to catch over-length headlines before pasting them into Google Ads.
- Borrow the severity idea when reading any audit: fix tracking failures before anything else, because every other number depends on them.
- Prefer the upstream skill for strategy.

Example prompt: "Write 15 headlines and 4 descriptions for a responsive search ad for my cat and dog grooming salon in Raleigh, then run the validator and show me any line over the limit or likely to be disapproved."
