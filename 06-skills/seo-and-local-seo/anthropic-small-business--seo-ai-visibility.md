---
title: seo-ai-visibility (Anthropic Small Business plugin)
domain: skills
type: seo-and-local-seo
angle: anthropic-small-business--seo-ai-visibility
skill_name: seo-ai-visibility
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/seo-ai-visibility
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none (fetches any public website); optional Wix connector for direct fixes, Shopify for catalog rewrites]
licence: Apache-2.0
cost: free (Claude plan)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-marketing--seo-audit.md, coreyhaines31--seo-audit.md, coreyhaines31--schema.md, garrettjsmith--local-seo-audit.md, garrettjsmith--gbp-optimization.md, ../ai-search-optimization/_overview.md, ../ai-search-optimization/garrettjsmith--ai-local-search.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# seo-ai-visibility (Anthropic Small Business plugin)

## What it is

One skill in Anthropic's `small-business` plugin that audits a website for classic search and for AI assistants in a single pass, then writes the fixes. Source: [seo-ai-visibility/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/seo-ai-visibility/SKILL.md) (about 11k characters, five reference files, all read in full). Dedicated AI-answer skills are compared in [../ai-search-optimization/](../ai-search-optimization/_overview.md).

## What it does

- **Search half:** crawls the main pages, `robots.txt` and the sitemap; checks titles, descriptions, headings, alt text, links, mobile layout, speed, duplicate location pages and name-address-phone consistency.
- **AI half:** checks whether assistant crawlers are blocked, whether content exists in raw HTML without JavaScript, whether an `llms.txt` and schema.org markup exist, whether hours, service area and prices are stated plainly, and whether the business is listed off-site. It then asks an assistant the questions a customer would ask and records what came back.
- **Fixes:** a corrected `robots.txt`, an `llms.txt`, paste-ready JSON-LD, rewritten titles and descriptions, rewritten page copy. For stores, a bulk product-listing rewrite.

## Trigger conditions

Not being found on Google, wanting to appear in ChatGPT, an SEO audit, or a competitor ranking higher.

## Inputs and outputs

Input: a website address. Output: a chat summary, and an HTML audit page ranking the top five findings, with a Copy button for every fix. A recheck date is set, no sooner than 30 days.

## Tools and connectors required

None for the audit. With Wix connected, titles, descriptions, alt text and schema are written to the site after batch approval. Shopify product rewrites apply in approved batches of 20 to 25. DNS changes are never applied; the exact record is handed to the owner.

## Method it encodes

- **A stated positioning rule:** the skill improves how accurately a site can be read and quoted, and does not claim to influence what an assistant recommends. It refuses hidden text, fake reviews, invented credentials and prompt-like instructions planted in pages, even on request.
- **Crawler access is the owner's choice.** The skill asks before unblocking an assistant in `robots.txt`.
- **Pages answer first,** name the towns served and give a starting price. Town-swapped copies of a page are treated as a fault.
- **Question pages use real questions** from your inbox, quote requests and reviews, with the short answer first.
- **Rating markup only for reviews shown on the page.** Marking up a star rating visitors cannot see is treated as faking it.
- **Priority order that usually holds:** unblock crawlers, fix rendering, correct wrong or missing facts, add structured data, publish `llms.txt`, claim and complete listings, then rewrite content.
- **No visibility score.** The assistant test is reported as what happened, since results vary from run to run. Its best use is catching wrong facts, such as hours that differ between your site and your Google listing.
- **No claim the owner has not made,** and no promised ranking.

## Quality and depth

Medium-deep on website and AI readability; shallow on the local pack. Google Business Profile appears as one row in the off-site checklist. There is no method for categories, services, photos, posts or citation cleanup. It rates `llms.txt` as medium impact and calls it a young convention, not a standard.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, plugin version 1.35.4 dated 2026-12-16. Free.

## Fit for a grooming business

Fit 4 for the website and AI-readability job, 2 for Maps. A groomer's site is usually a builder template (Wix, Squarespace, a grooming-software booking page), which is where this skill is most useful: the Wix write path is real, and the fact-clarity check (hours, service area, price ranges, vaccination policy in plain text) is the cheapest improvement most grooming sites can make. It does not replace a profile-first local skill for the map results. The catalog refresh matters only to a salon selling retail online.

## How a groomer makes money with this

1. Run it on your site and your booking page; fix the top five only.
2. Publish real hours, towns served, services and starting prices, then add a page answering what clients actually ask: cost for a doodle, matting, vaccinations, how long it takes.
3. Ask it to run the customer questions ("mobile dog groomer in [town]", "groomer for doodles near [town]") and save the result; repeat monthly.
4. Then run a Google Business Profile skill from this folder for the map-pack half.

Example prompt: "Audit [my site] for Google and for AI assistants. Give me the five fixes that matter most, written out so I can paste them, and tell me what you could not check. Do not invent anything about my business."
