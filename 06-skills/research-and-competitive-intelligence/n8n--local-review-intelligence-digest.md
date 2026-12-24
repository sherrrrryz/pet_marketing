---
title: Weekly local review intelligence digest (n8n workflow template)
domain: skills
type: research-and-competitive-intelligence
angle: n8n--local-review-intelligence-digest
skill_name: "Send weekly local review intelligence digests from Google Maps via MintAPI and OpenAI"
publisher: n8n community template by "Max" (creator handle dziura)
source_url: https://n8n.io/workflows/16089-send-weekly-local-review-intelligence-digests-from-google-maps-via-mintapi-and-openai/
kind: agent-template
runs_on: [n8n]
requires: [n8n instance; MintAPI key; OpenAI API key; SMTP or email credential]
licence: not stated
cost: template free; MintAPI, OpenAI and n8n hosting billed separately (prices not verified)
maintenance: "listing shows last updated about 6 months before 2026-12-24"
verification: listing-only
jobs: [reviews-and-referrals, get-found]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [cluster--digital-marketing-pro-competitor-skills.md, apify--ultimate-scraper-and-mcp.md, outscraper--mcp.md, comparison.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Weekly local review intelligence digest (n8n workflow template)

## What it is

A free community workflow template on n8n's template site ([listing](https://n8n.io/workflows/16089-send-weekly-local-review-intelligence-digests-from-google-maps-via-mintapi-and-openai/)), filed under Market Research and AI Summarization. It is this category's non-Claude equivalent: a scheduled automation instead of a skill an agent loads. Verification is listing-only: I read the template's description page, not the workflow JSON, and I did not verify MintAPI as a service.

## What it does

Every week it searches Google Maps for businesses matching a query in a region, fetches their newest reviews, filters for low ratings and complaint keywords, asks an OpenAI model to write a digest of complaint themes, and emails it.

## Trigger conditions

A weekly schedule, or a manual run. There is no conversational trigger.

## Inputs and outputs

Configured values: search query, region, language, number of businesses, reviews per business, the rating and keyword filters, and a recipient. Output: a Markdown digest by email. The listing says Slack, Notion, Google Sheets or Airtable can replace the email step.

## Tools and connectors required

- an n8n instance, cloud or self-hosted;
- a MintAPI key, sent as a request header, for the Google Maps data;
- an OpenAI API key;
- an email credential.

## Method it encodes

A fixed six-step pipeline as described on the listing:

1. Trigger on schedule.
2. Search Maps for matching businesses, up to a limit.
3. Fetch the newest reviews for each, up to a per-business limit.
4. Keep low-rated reviews and those matching complaint keywords; build one prompt.
5. Send it to the model for a Markdown report. If the model call fails, fall back to a raw Markdown summary.
6. Email the digest.

The design choices are worth noting. It looks only at complaints, on the view that rivals' weaknesses are the actionable part. It filters before calling the model, which keeps cost down. It has a failure fallback so a digest still arrives.

## Quality and depth

Narrow and practical. It has what the Claude skills in this folder lack: it runs unattended on a schedule. It lacks what they have: no evidence labels, no counts or confidence levels (unless the prompt asks for them), no praise themes, no comparison with your own reviews, and no state between weeks, so it cannot say "new this week" beyond fetching newest reviews. Several similar templates appeared in the same search (SerpAPI with GPT-4 and Google Sheets; Apify with Slack and Sheets for monitoring and replying; Pinecone-based sentiment monitoring; Gemini-written market research reports from Maps reviews); I did not open those, so they are not cataloged.

## Maintenance, licence and cost

Community template, free to import, last updated roughly mid-2026 per the listing. It depends on a small third-party Maps data API that I could not assess; if that service changes or closes, the data node has to be swapped for another provider such as Apify or Outscraper. Running costs are the two APIs plus n8n.

## Fit for a grooming business

Direct. The query is simply "dog groomer" and the region is your town; nothing in the pipeline is SaaS-specific. It is the lowest-effort way in this folder to get a recurring "what are owners complaining about at other groomers near me" email, which is the raw material for offers and ad copy. Setting up n8n and three credentials is a one-time technical job that many owners would hand to a freelancer. Two additions make it much more useful: include your own business in the search so the same complaint filter runs on you, and ask the prompt for counts per theme and two quotes each.

The terms caution on scraped Maps reviews applies here as for the other scrapers ([apify--ultimate-scraper-and-mcp.md](apify--ultimate-scraper-and-mcp.md)): keep the digest internal and do not store reviewer identities.

## How a groomer makes money with this

- Before importing it, have someone technical read every step of the workflow file, which was not opened here.
- Read the digest on Monday; when a rival's complaints cluster (cancelled appointments, long waits), run a week of posts about what you do well there. Do not name the rival or hint at injuries.
- Track your own low-rated reviews in the same email and reply within a day. If one mentions an injury or illness, call your insurer first and do not discuss fault in public.
- Multi-location: one workflow per market, digests to each manager.

Example configuration brief for whoever sets it up: *"Query 'dog groomer', region [city, state], 12 businesses including ours, 20 newest reviews each, keep 1–3 star reviews plus any mentioning wait, late, matted, hurt, price, rude. Prompt the model for themes with counts, two short quotes per theme, and a separate section for our own salon. Send Mondays 7 am."*
