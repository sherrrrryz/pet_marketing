---
title: Single-file local SEO skills — local-seo-optimizer (OneWave), local-seo (kostja94), rank-local (SEOJuice)
domain: skills
type: seo-and-local-seo
angle: cluster--single-file-local-seo-skills
skill_name: local-seo-optimizer; local-seo; rank-local
publisher: OneWave AI; kostja94; calm-north (SEOJuice)
source_url: https://github.com/OneWave-AI/claude-skills/tree/main/local-seo-optimizer
kind: skill-pack
runs_on: [claude-code, cursor, codex, any-agent-skills-client]
requires: [none; OneWave's skill uses web search and fetch]
licence: MIT (all three repos)
cost: free
maintenance: "OneWave-AI/claude-skills 488 stars, pushed 2026-12-04; kostja94/marketing-skills 1,208 stars, pushed 2026-12-12; calm-north/seojuice-skills 23 stars, pushed 2026-02-27 (all observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [alirezarezvani--local-seo-manager.md, garrettjsmith--gbp-optimization.md, coreyhaines31--seo-audit.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Single-file local SEO skills

## What it is

Three one-file skills that each try to cover all of local SEO in a few kilobytes, with no reference files, scripts or connectors.

- **`local-seo-optimizer`** — OneWave AI, in a 200+ skill pack: `github.com/OneWave-AI/claude-skills/tree/main/local-seo-optimizer`
- **`local-seo`** — kostja94, in a 160+ skill marketing pack (v2.0.0): `github.com/kostja94/marketing-skills/tree/main/skills/seo/local`
- **`rank-local`** — calm-north / SEOJuice, in a 14-skill SEO pack (v1.0.0): `github.com/calm-north/seojuice-skills/tree/main/skills/rank-local`

## What it does

All three audit a Google Business Profile, check NAP, plan citations and reviews, and comment on location pages and schema.

## Trigger conditions

Mentions of local SEO, Google Business Profile, Maps ranking, NAP, citations, reviews or "near me".

## Inputs and outputs

- OneWave: business category, service area and the top 5–10 "money searches"; returns a fix list with evidence per recommendation.
- kostja94: reads a root project context file; returns findings split into observed, inferred, proposed and unverified.
- SEOJuice: returns a "Local SEO Strategy" document: profile completeness, name-and-address errors, a listings table with status and priority, current and target review pace, and pages to create.

## Tools and connectors required

None. OneWave searches your money terms and fetches competitor profiles, which works only as far as a generic fetch can read Google results. SEOJuice ends by promoting its own free audit and schema tools and a separate connector that can reply to reviews; the skill works without them.

## Method it encodes

**OneWave (the most opinionated):** five steps — baseline, profile audit, review engine, NAP sweep, website local layer. Rules: primary category first, always; compare against the real map-pack winners; no fake reviews, review gating or keyword-stuffed names; flag doorway pages instead of building them; re-audit at four to six weeks. The review step produces a concrete system: when to ask (the skill says the moment of delight; ask every client, not only the happy ones), the exact ask message with a direct link, and a weekly cadence to close the gap to the top three.

**kostja94 (the most compliance-minded):** hands schema and location pages to sibling skills. Hard prohibitions: no keywords in the name, no P.O. boxes or unstaffed virtual offices, no fake or incentivized reviews, and never edit a live profile without explicit approval. Confirms storefront, service-area or hybrid first. Citations: correct and de-duplicate before adding; Google, Apple, Bing, Yelp, Facebook, Nextdoor, then trusted vertical directories.

**SEOJuice (the plainest checklist):** six steps — profile audit, NAP, citations, reviews, local content, schema. Gives the review-link pattern, reply templates for positive, negative and suspected-fake reviews, and a guide of two to five new reviews a month. Says 30 accurate listings beat 200 poor ones. Still recommends seeding Q&A, which other skills here say is being phased out.

## Quality and depth

I read all three in full. Shallow to medium, at roughly 4–8 KB each. They are near-duplicates in coverage and adequate for a first pass. OneWave is the best of the three for an owner because it insists on comparing against real competitors and outputs a review-ask system. kostja94 is the safest to hand to an autonomous agent. SEOJuice is the easiest to read and the least maintained (no push since February 2026). Its directory list has no pet section, and it says to use a specific schema type but offers none for groomers.

## Maintenance, licence and cost

All MIT and free. See frontmatter for stars and dates.

## Fit for a grooming business

Good general fit (4 for OneWave, 3 for the other two; unchanged after the full read). None knows grooming, handles hidden home addresses in detail or covers multi-location beyond a sentence, and none can change a live profile. Their advantage is size: a single file a groomer can paste into a Claude Project or a custom GPT and use the same day, with no plugin, terminal or paid data.

## How a groomer makes money with this

- Read the whole file before you paste or install it, and keep the copy you read.
- Use OneWave's "why is [competitor] outranking me?" on the salon that sits above you for "dog groomer near me"; copy what is copyable (category, services listed, photo volume, review pace).
- Take its review-ask output — message plus direct link. Use the same neutral wording for every client, happy or not. Print it on a pick-up card, or text it only to clients with a recorded written opt-in, with "Reply STOP to opt out". Leave out anyone who replied STOP.
- Use SEOJuice's two-to-five-a-month figure as a floor, not a ceiling.
- Use kostja94's four-bucket report when someone else will act on it, so guesses are not mistaken for facts.

Example prompt: "Why is Bark Avenue Grooming outranking me for 'dog groomer near me' in Tacoma? I'm Suds & Scissors, same neighborhood. Compare our Google profiles field by field — categories, services, photos, review count and pace, replies — and give me one neutral review request for all clients to print on a pick-up card: no reward, no hint about what to write."
