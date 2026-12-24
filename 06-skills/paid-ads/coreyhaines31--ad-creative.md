---
title: ad-creative (coreyhaines31/marketingskills)
domain: skills
type: paid-ads
angle: coreyhaines31--ad-creative
skill_name: ad-creative
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/ad-creative
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill version 2.13.7 (observed 2026-12-24)"
verification: read-skill-text
jobs: [run-ads, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ads.md, alirezarezvani--paid-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ad-creative (coreyhaines31/marketingskills)

## What it is

The ad copy and creative skill from Corey Haines's `marketingskills` pack: a 28 KB `SKILL.md`, 11 reference files, an HTML review template and evals, at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ad-creative). It runs anywhere Agent Skills load.

## What it does

- Writes headlines, descriptions and primary text for Google responsive search ads, Meta, LinkedIn, TikTok and X.
- Iterates on existing ads from performance data.
- Produces batches of static ad concepts from a grounded folder of inputs.
- Runs a creative strategy loop: which ads are worth making, in what order, with a monthly retro.

## Trigger conditions

Loads when the user wants ad creative written or judged, or asks which ad, hook or angle to run or stop. Campaign strategy goes to `ads`; landing pages go to the pack's copywriting skill.

## Inputs and outputs

Inputs: platform and format, offer, audience and awareness stage, current ads and their numbers if any, brand constraints. It reads `.agents/product-marketing.md` and a brand or design file when present. Outputs: copy sets checked against character limits, each test stated as a hypothesis naming the metric, the comparison and the expected direction.

## Tools and connectors required

None. Performance data can be pasted or a CSV; the pack also points to optional command-line tools and paid connectors. Making images or video needs a separate paid tool: the reference estimates $3 to $25 per 100 images and $3 to $6 per faceless video.

## Method it encodes

Four modes: from scratch, iterate from data, scaled static batches, and the strategy loop. The most distinctive rule is grounding. Batch production needs winning ads, 50 to 100 customer reviews and ad comments, and every concept must cite its source. If winning ads or reviews are missing, the agent must stop and ask. Invented claims, statistics and testimonials are banned.

It carries the platform limits (responsive search ads: 15 headlines of 30 characters, 4 descriptions of 90), tells the agent to verify every line fits, and bans common AI phrasing.

What the references add:

- **Format ranking.** Founder stories, creator partnerships and multi-product grids rank highest for reaching strangers. Before/after, FAQ and guarantee ads are for people already considering you. Plain review cards rank near the bottom unless the review is unusually specific. The ranking comes from one practitioner working with large Meta budgets.
- **Roadmap.** Rank ideas by evidence: your own results first, hunches last.
- **Fake-interface videos.** One reference teaches staged text-message, ChatGPT and AirDrop ads, with rules that claims be true and the scene not pass as real. Another ranks fake phone-screen ads as not worth making.

## Quality and depth

I read the main file and all 11 references; I did not read the evals or the review-page template. Deep and dated, with a rule against invented proof repeated almost everywhere. But most of the bulk is video production and national-brand Meta advice. The platform limits cover Google, Meta, LinkedIn, TikTok and X, with nothing on Google Local Services, Nextdoor or Yelp.

## Maintenance, licence and cost

MIT, free, pushed 2026-12-22.

## Fit for a grooming business

The writing rules are the most transferable of the generic ads skills. Groomers have the raw material the grounding rule wants: Google reviews full of owner language. Modes 1 and 2 fit a one-campaign account. Mode 3 and most video references do not. The score stays at 4 for that core.

Supply your services and prices, towns, proof points and claims to avoid. Ask for the town in headlines and call-first copy; neither is built in. Skip the staged chat ads: a fake client conversation is a trust risk for a local shop. Never use a generated dog as your work, and get the owner's permission for before/after photos. Local ad copy patterns are in [paid search for groomers](../../01-marketing/paid-search/_overview.md) and [local-ppc-ads](cluster--garrettjsmith-local-ppc-and-map-ads.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Paste 50 recent reviews, have the skill pull the phrases owners use, then write a full responsive search ad set from them.
- Each quarter, paste the asset report (which headlines are rated low) and ask for replacements with a stated hypothesis.
- For Meta, test one founder message ("why I started grooming nervous dogs") against one real before/after photo the owner has agreed to in writing.

Example prompt: "Here are 60 of our Google reviews and our service menu. Write one responsive search ad for 'dog groomer near me' in Plano TX: 15 headlines, 4 descriptions, every line within the character limit, at least two headlines with the city, and tell me which review each angle came from. No claims we can't prove."
