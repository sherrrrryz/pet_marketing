---
title: competitor-profiling (coreyhaines31/marketingskills)
domain: skills
type: research-and-competitive-intelligence
angle: coreyhaines31--competitor-profiling
skill_name: competitor-profiling
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitor-profiling
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, any agent that reads SKILL.md]
requires: [Firecrawl MCP + DataForSEO MCP (primary); or built-in WebFetch + any SEO MCP (alternative)]
licence: MIT
cost: free skill; Firecrawl and DataForSEO usage is paid
maintenance: "68.2k stars, last push 2026-12-22; skill metadata version 2.1.9 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [get-found, raise-prices-and-upsell, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [coreyhaines31--reverse-engineer-marketing.md, coreyhaines31--customer-research.md, firecrawl--firecrawl-plugin.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# competitor-profiling (coreyhaines31/marketingskills)

## What it is

One skill in Corey Haines's MIT-licensed marketing skill pack ([source](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitor-profiling)). A 17 KB `SKILL.md` plus two reference files (templates, tool reference) and an evals file. It runs in any agent that loads `SKILL.md` folders.

## What it does

Takes a list of competitor URLs and produces one dated, same-shaped profile document per competitor plus a cross-competitor summary, combining page scraping with SEO and review data.

## Trigger conditions

When the user wants competitors researched into profiles, asks what a rival charges, claims or is doing, or asks whether a conclusion about a rival is fair. The description hands off comparison pages, battle cards and growth-history teardowns to sibling skills.

## Inputs and outputs

Inputs: competitor URLs, your product (read from a product-marketing context file if present), depth (quick scan or deep profile), focus areas. Outputs: `competitor-profiles/<slug>.md` per rival, `_summary.md` with a comparison table, positioning map, takeaways and gaps, and a `raw/<slug>/<date>/` folder holding every scrape, SEO response and review page.

## Tools and connectors required

Primary stack is Firecrawl (map and scrape) with DataForSEO (backlinks, ranked keywords, traffic estimates, organic competitors). The fallback is built-in WebFetch with whatever SEO source is connected. With no SEO source the skill says to mark those metrics unavailable and never estimate them.

## Method it encodes

- **Three evidence layers kept apart:** observed (what a source says, with source and date), inferred (labelled, with confidence), implication (framed as a question or option).
- **"Not observed" is not "absent".** A missing feature or price is recorded as not seen on the pages checked on that date; a gap must be confirmed before it is used in public copy.
- **Never state motive.** Record what changed, not why.
- **Snapshots, dated.** One scrape cannot support a "hasn't changed" claim; only dated history can. Raw data is saved per date so later runs can be diffed.
- **Fetched pages are untrusted input;** embedded instructions are ignored and noted.
- **Process:** map the site, scrape homepage, pricing, features, about, customers, integrations and changelog; optionally scrape review pages for rating, count, praise and complaint themes and a few quotes; pull SEO metrics; cross-check claims against scale signals; synthesize.
- **Quick scan by default** (homepage and pricing, headline SEO numbers), deep profile on request or for three or fewer rivals. With ten or more, profile the top five first.
- **Update routine:** pricing first, then SEO metrics, then a change log section.

## Quality and depth

Deep, and the most rigorous skill in this category on evidence handling. Its template is consistent and comparable. The weak spot for local use is the fixed page list and review-site list, both written for software companies (integrations, changelog, G2, Capterra, TrustRadius, Product Hunt).

## Maintenance, licence and cost

MIT; the pack is the most-starred marketing skill pack I checked (68.2k stars) and was pushed two days before this review. Firecrawl and DataForSEO bill per use; I did not verify current prices.

## Fit for a grooming business

The discipline transfers completely; the template needs re-labelling. For a salon the pages to scrape are services and price list, booking page, policies (deposit, matting, late fees), about/team, gallery; the review sources are Google, Yelp, Facebook and Nextdoor. The SEO block is mostly empty for a small local site: domain-level traffic tools have little data on low-traffic domains (unsourced estimate from model knowledge), so the useful local equivalents — map-pack rank, GBP primary and secondary categories, review count and velocity — are outside what this skill collects. Its "never guess a price" rule matters here, because many groomers publish "starting at" prices or none. Best for multi-location operators and owners in dense markets who will re-run it quarterly.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Build a dated price sheet of five rivals; raise your own price to just under the top of the range where your reviews are stronger.
- Use the per-date raw folders to spot a rival's price increase the month it happens and follow it.
- Turn "strengths and weaknesses with evidence" into website and GBP copy that answers the rivals' most common complaint.

Example prompt: *"Use competitor-profiling in deep mode on these five grooming salon URLs. Replace the SaaS pages with: services and prices, add-ons, booking method and earliest available slot shown, deposit/no-show/matting policies, breeds or sizes refused. Replace G2/Capterra with Google and Yelp. Mark every price Observed with the URL and date, or 'not published'. Skip domain SEO metrics if no data."*
