---
title: seo-audit (coreyhaines31/marketingskills)
domain: skills
type: seo-and-local-seo
angle: coreyhaines31--seo-audit
skill_name: seo-audit
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/seo-audit
kind: skill-pack
runs_on: [claude-code, claude-ai, cursor, codex, any-agent-skills-client]
requires: [none; Search Console / analytics access helps; a browser tool or Rich Results Test for schema checks]
licence: MIT
cost: free
maintenance: "68,194 stars, last push 2026-12-22 (observed 2026-12-24); skill version 2.3.1"
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [anthropic-marketing--seo-audit.md, coreyhaines31--schema.md, garrettjsmith--local-seo-audit.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# seo-audit (coreyhaines31/marketingskills)

## What it is

The audit skill in Corey Haines's marketing pack: a 13 KB `SKILL.md` that routes to nine reference files, three of them a local SEO branch. The main file and all nine references were read.

## What it does

Diagnoses why a site or page is not ranking: crawlability, indexing, speed, on-page, titles, content quality, international set-up, and — through the local branch — Google Business Profile, map pack, citations, reviews and location pages.

## Trigger conditions

Requests to audit or diagnose SEO, "why did traffic drop", "why won't this page rank", questions about canonicals, redirects or hreflang, and local SEO questions.

## Inputs and outputs

It first looks for a product-context file (`.agents/product-marketing.md`) and asks only for what is missing. For local work it asks for the business model (storefront, travels to customers, both, online only), real locations and hours, profile and site URLs, and what evidence exists. Output is findings with source, date, customer impact and confidence; prioritized changes with an owner and a way to verify; and the requested artifact — field-level profile edits, a citation cleanup table, review drafts, a location-page outline or a measurement plan.

## Tools and connectors required

None. It explicitly warns that a plain fetch cannot see JavaScript-injected JSON-LD, so "no schema found" must be confirmed in a rendered browser or Google's Rich Results Test.

## Method it encodes

The general audit follows a strict order: crawl and index first, then technical foundations, on-page, content quality, authority. Pages already in positions 8–20 are the fastest wins: make the smallest useful change, answer the question in the first two sentences, add internal links, wait three to four weeks, and stop after two rounds. Titles run about 50–60 characters and are unique per page, though no title pattern is given for a local service page.

The local branch is the most cautious local guidance in this folder:

- Keep **Maps / local pack** and **organic website results** as two separate problems with separate evidence.
- Fix in this order: ineligible, duplicate, unverified or suspended profile → wrong contact facts and links → missing categories, services and pages → trust (reviews, citations, local mentions).
- Service-area rule: listing another town "does not create a new location", and declaring a bigger area does not move you closer to the searcher.
- Never publish a hidden home address to satisfy a citation checklist; skip directories that demand it.
- Citations: fix and merge before adding; compare meaning, not punctuation; a directory count proves nothing.
- Reviews: neutral ask to every customer, no gating, no incentives, no scripted wording.
- Schema: Google's LocalBusiness rich result requires an address, so a hidden-address business should not expect it from `areaServed` alone.
- Measure booked appointments and qualified calls, not rank alone; never promise a top-three placement.

## Quality and depth

Deep on reasoning and policy, deliberately light on local tactics. It gives no posting cadence, photo count or target review number. That restraint keeps a profile safe but leaves an owner wanting a checklist with principles. It notes that Google discontinued the Q&A API on 3 November 2025, which several other skills in this folder still get wrong.

Two warnings from the other references matter to an owner:

- Google misreported Search Console impressions from 13 May 2025 to 27 April 2026, the skill says. Compare clicks, not impressions, click rate or average position, across those dates.
- Do not change a page's date without a real edit.

The skill discloses that Magister, a tool it lists, is the maintainer's own product.

## Maintenance, licence and cost

MIT, free, pushed two days before this review, 68k stars.

## Fit for a grooming business

Strong with light adaptation. The pack leans toward software companies, but the main file also lists local-business and multilingual problems, and the local branch handles home-based and mobile cases correctly. A groomer supplies the facts: base address, towns served, hours, services, booking link. It knows no grooming categories or pet directories.

The international reference matters only if you want, say, a Spanish version of the site. Its useful rule: translate the whole page at its own web address, or do not publish it.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Ask for the field-level edit table for the Google profile and apply it; correct categories, services, hours and booking link are what turn a Maps view into a booking.
- Use the citation cleanup table to find the old phone number or old address that is sending callers nowhere.
- Home-based groomers: use its hidden-address rules to stay inside Google's guidelines.

Example prompt: "Audit my local search presence. I'm a home-based dog groomer in Olathe, KS; customers come to my garage salon by appointment but I hide my address. Site: example.com. Give me a field-by-field edit list for my Google Business Profile and tell me which directories I should skip because they would expose my home address."
