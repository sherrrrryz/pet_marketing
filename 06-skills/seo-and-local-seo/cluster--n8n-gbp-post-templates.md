---
title: n8n workflow templates for Google Business Profile posts (non-Claude equivalent)
domain: skills
type: seo-and-local-seo
angle: cluster--n8n-gbp-post-templates
skill_name: "Generate and approve Google Business Profile posts with Gemini and Telegram (n8n 18596); Automate Google Business Profile posts with GPT-4 & Google Sheets (n8n 6165)"
publisher: Bitclick Solutions (18596); Muhammad Qaisar Mehmood (6165)
source_url: https://n8n.io/workflows/18596
kind: agent-template
runs_on: [n8n]
requires: [n8n instance; Google Sheets and Drive; Gemini or OpenAI API key; Telegram bot (18596); Google OAuth client with approved Business Profile API quota (6165)]
licence: not stated
cost: 18596 free on the n8n template page; 6165 listed at $25; plus model API usage and n8n hosting
maintenance: "18596 last updated about 4 months before 2026-12-24; 6165 about 10 months before (per the template pages)"
verification: listing-only
jobs: [get-found, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--gbp-posts.md, mangollc--seo-local.md, local-falcon--mcp.md, comparison.md, ../crm-and-automation/, ../../04-ai/no-code-workflows/]
sourcing: web-researched
last_updated: 2026-12-24
---

# n8n workflow templates for Google Business Profile posts

## What it is

Two packaged automations from n8n's public template library that do, as a scheduled workflow, what the GBP post skills in this folder do as instructions. They are the non-Claude equivalent for this category. Verified from the template listing pages only; the workflow JSON was not opened, so node-level behaviour is as described by the authors (`verification: listing-only`). Zapier lists similar "ChatGPT + Google Business Profile + Schedule" templates; those appeared in search results and were not opened.

## What it does

- **18596 (Bitclick Solutions, free):** onboards a business from its website, builds a per-client knowledge base, and each Monday drafts one piece of profile content per client with Gemini, sends it to Telegram for approve or veto, and records the outcome.
- **6165 (Qaisar, $25):** each day reads the next unpublished topic from a Google Sheet, writes a post with GPT-4, generates an image, posts it to the profile and marks the row published.

## Trigger conditions

A schedule (Monday 8 am; daily 9 am) plus, for 18596, a new-client form.

## Inputs and outputs

18596 takes a website URL, photos uploaded to Drive and a Telegram chat ID; it outputs drafts, a history log and "learnings". 6165 takes a sheet with Topic and Status columns and outputs live posts.

## Tools and connectors required

Both need an n8n instance and model API keys. 6165's page says to enable the Google My Business API in Google Cloud, create an OAuth client, and **request quota from Google because it defaults to zero** — the same barrier any self-built profile integration hits. 18596's page does not list Business Profile API access and does not explain how an approved draft reaches Google; that step should be checked in the workflow before relying on it.

## Method it encodes

**18596** is the more interesting design:

- Crawl the business's own site (robots file, sitemap, key pages) and have the model extract tone, differentiators, audience, services and **forbidden claims** into a sheet.
- Choose one content item per client per week by a priority cascade: promo post, photo caption, update or service description.
- Track which photos have been used.
- Human approval by default through Telegram buttons; an autopilot mode per client.
- **A veto becomes a rule:** when a draft is rejected, the model turns the rejection into a writing rule stored for that client and applied to later drafts.
- A password-protected dashboard to pause clients or switch modes.

**6165** is a straight pipeline with no approval and an AI-generated image on every post.

## Quality and depth

As automation patterns they are sound and go further than any skill here on one point: learning from rejections. As local SEO they are thin — no category, service-rotation, seasonal or offer logic beyond what the prompt contains. 6165's unreviewed daily posting with generated images is the opposite of what every careful skill in this folder advises (real photos, verified offers, owner approval), and a generated picture of a dog that was never in the salon is a trust and policy risk. Both are templates from individual authors with no support commitment; one is 10 months stale.

## Maintenance, licence and cost

No licence stated on the listing pages. 18596 free; 6165 $25. Running costs are an n8n plan or self-hosting plus model usage.

## Fit for a grooming business

Moderate. The pattern fits groomers very well: a weekly post chosen from real photos, approved from the owner's phone in one tap. The implementation does not fit a typical salon owner, who will not run n8n or apply for Google API quota. It suits a freelancer or agency running posts for several pet businesses, and it is a direct design reference for a groomer growth agent: site-derived brand facts, a photo-use ledger, phone approval, veto-to-rule learning. Never use the no-approval, generated-image variant for a real business.

## How a groomer makes money with this

- If you have a technical helper, have them read every step of the workflow file before importing it, and leave autopilot off. Then adopt the approval pattern: one drafted post with a real before-and-after photo lands on your phone every Monday; you tap approve. Load only photos whose owners gave written permission.
- Feed it a sheet of real topics — slow-day offer, add-on of the month, seasonal reminder, new groomer introduction — so posts sell open slots and upsells.
- If you have no helper, get the same result with a posts skill ([garrettjsmith--gbp-posts.md](garrettjsmith--gbp-posts.md) or [mangollc--seo-local.md](mangollc--seo-local.md)) and ten minutes of pasting a week.

Example prompt (to the builder configuring the workflow's content prompt): "Write one Google Business Profile post for {{business}} in {{city}} about {{topic}}. Use only facts in the knowledge sheet. Never state prices or offers that are not in the Offers tab. First 80 characters must name the service and the town. End with 'Book online' and the booking URL. Use the attached real photo; do not generate an image."
