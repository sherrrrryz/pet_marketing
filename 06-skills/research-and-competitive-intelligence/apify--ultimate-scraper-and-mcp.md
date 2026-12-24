---
title: apify-ultimate-scraper skill and Apify MCP server (Apify)
domain: skills
type: research-and-competitive-intelligence
angle: apify--ultimate-scraper-and-mcp
skill_name: apify-ultimate-scraper; Apify MCP server
publisher: Apify
source_url: https://github.com/apify/agent-skills/tree/main/skills/apify-ultimate-scraper
kind: mcp-server
runs_on: [claude-code, claude-ai, chatgpt, cursor, codex, any-mcp-client]
requires: [Apify account; Apify CLI v1.5.0+ for the skill, or the hosted MCP at https://mcp.apify.com with OAuth]
licence: MIT (MCP server); agent-skills repo licence not stated
cost: connecting is free; Actor runs are billed (free plan includes $5 of monthly usage per the MCP README)
maintenance: "apify/agent-skills 2.6k stars, last push 2026-12-10; apify/apify-mcp-server 22.3k stars, last push 2026-12-24 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 16 reference files"
jobs: [reviews-and-referrals, get-found, raise-prices-and-upsell, run-ads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [outscraper--mcp.md, firecrawl--firecrawl-plugin.md, coreyhaines31--customer-research.md, anthropic-product-management--synthesize-research.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# apify-ultimate-scraper skill and Apify MCP server

## What it is

Two packagings of the same marketplace of scrapers ("Actors"). The skill ([apify/agent-skills](https://github.com/apify/agent-skills/tree/main/skills/apify-ultimate-scraper)) drives the Apify CLI and ships an Actor index, a gotchas file and 14 workflow guides. The official MCP server ([apify/apify-mcp-server](https://github.com/apify/apify-mcp-server), hosted at `mcp.apify.com`) lets any MCP client search the store, read an Actor's inputs and price, run it and read results. Apify is not in the official Claude marketplace list in the brief; its README gives its own plugin install route. I read the skill, the review-analysis and competitive-intel workflow files, part of the Actor index and the MCP README, plus the store page of the Google Maps Scraper.

## What it does

Structured extraction from Google Maps, Yelp, Facebook, Instagram, TikTok, ad libraries and many other platforms. For this category: list local businesses, pull their review text, and monitor rivals' ads and web pages.

## Trigger conditions

The skill's description covers lead generation, brand monitoring, competitor analysis, review analysis, trend research and more across named platforms. The MCP has no trigger; its tools are available once connected.

## Inputs and outputs

Search strings and a location, or business URLs. Results are datasets fetched as JSON or CSV; the skill offers a "quick answer" (top five in chat) or a dated file.

## Tools and connectors required

An Apify account and token or OAuth sign-in. Per the README, searching the store and reading Actor details work without an account; running anything needs one.

## Method it encodes

- Pick the Actor from the index or by store search; fetch its input schema live instead of guessing field names; read the gotchas file; run; fetch; report with dataset and run links.
- **Review pipeline (from the workflow file):** find businesses with the Google Maps Scraper (`compass/crawler-google-places`), pipe their URLs into the Google Maps Reviews Scraper, optionally run the Yelp review scraper in parallel, merge by date, and label every review with the business name before theme extraction.
- **Competitive pipelines:** Meta ad library scraping by competitor name; traffic and backlink scrapers; a website change detector for pricing pages.
- **Cost control (MCP README):** pass a maximum total charge or maximum items per run; store search shows only free and pay-per-event Actors that pass the platform's agent-safety filters; full-permission Actors need one-time approval.
- Gotcha noted for Maps: set the language explicitly and use specific location queries.

## Quality and depth

A routing-and-recipes skill: thin on analysis, strong on the exact pipes between Actors. The store page for the Google Maps Scraper lists category, address, phone, website, price bracket, opening hours, rating distribution, review tags, reviews and "people also search", priced from $1.50 per 1,000 places with reviews around $5 per 10,000 on the free tier ([store page](https://apify.com/compass/crawler-google-places), figures as shown 2026-12-24), and warns that some fields such as popular times are often missing.

## Maintenance, licence and cost

Both repos are active; the MCP server is MIT. Telemetry is on by default in the MCP server according to its README.

## Fit for a grooming business

Very high for data, with a caveat. This is the cheapest verified way I found to get several hundred Google and Yelp reviews per competitor in a table, and the Maps scraper returns the business category field, which is the nearest thing to a competitor GBP category audit in this folder. The caveat is terms of service. Google's Maps Platform terms, which bind customers of Google's own APIs, prohibit exporting or scraping Maps content and name copying "business names, addresses, or user reviews" ([section 3.2.3(a)](https://cloud.google.com/maps-platform/terms)). Third-party scrapers collect from the public site outside that contract; I did not verify how Google's or Yelp's general site terms treat this, so treat it as a legal grey area. Sensible practice: small volumes for your own analysis, drop reviewer names, do not republish review text, and never use it to contact reviewers.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Pull 300 reviews for each of four rivals for a few dollars, then hand them to a synthesis skill to rank what local owners praise and complain about.
- Scrape the Meta ad library monthly for rivals' offers and match the best one.
- Compare the category field across top-ranked rivals with your own profile.

Example prompt: *"With Apify: find 'dog groomer' places near [city, state], max 40. For the 5 with the most reviews, get the 200 newest Google reviews each (stars, text, date, owner response; no reviewer names). Cap total spend at $5, save one CSV labelled by business, and show me each business's category and price bracket."*
