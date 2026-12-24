---
title: Read-only review data connectors (Yelp, Trustpilot, Reputation, DataForSEO-backed skills)
domain: skills
type: reviews-referrals-and-reputation
angle: cluster--review-data-readers
skill_name: Yelp Fusion AI MCP; HasData Yelp and Trustpilot MCP; Reputation MCP Server; openclaudia google-reviews; LocalSEOData review tools
publisher: Yelp; HasData; Reputation; OpenClaudia; LocalSEOData (via garrettjsmith/localseoskills)
source_url: https://github.com/Yelp/yelp-mcp
kind: mcp-server
runs_on: [claude-code, claude-ai, cursor, chatgpt, any-mcp-client]
requires: [an API key or account per service: Yelp Fusion AI key, HasData key, Reputation subscription, DataForSEO or AIsa key, LocalSEOData credits]
licence: Apache-2.0 (Yelp/yelp-mcp); MIT (HasData repos, openclaudia-skills); proprietary (Reputation, LocalSEOData)
cost: "Yelp: free trial then paid; HasData: 1,000 free credits a month (about 100 calls); DataForSEO and LocalSEOData: pay per call; Reputation: enterprise subscription"
maintenance: "Yelp/yelp-mcp 30 stars, pushed 2026-12-04; HasData/yelp-mcp 5 stars and HasData/trustpilot-mcp 0 stars, both pushed 2026-12-08; OpenClaudia/openclaudia-skills 779 stars, pushed 2026-12-01 (observed 2026-12-24)"
verification: read-readme
jobs: [reviews-and-referrals, report-results]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, birdeye--mcp-server.md, garrettjsmith--review-management.md, boringmarketer--reviews.md, ../../03-pet-marketing/reviews-and-reputation/platform-rules-google-yelp-nextdoor-facebook.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Read-only review data connectors (cluster)

## What it is

A group of connectors and one skill that can **read** review data and nothing else. None can post a reply or send a request. They are grouped because a groomer would use any of them for the same thing: pulling ratings, counts and review text, usually for competitors.

| Item | What it is | Owner's own reviews? | Reply or request? |
|---|---|---|---|
| [Yelp/yelp-mcp](https://github.com/Yelp/yelp-mcp) | Yelp's official server for Yelp Fusion AI. One tool, `yelp_agent`, answers natural-language questions about local businesses | Only as any consumer sees them | No |
| [HasData/yelp-mcp](https://github.com/HasData/yelp-mcp) | Hosted scraper API: business search, one business in full, the full review feed | Public pages only | No |
| [HasData/trustpilot-mcp](https://github.com/HasData/trustpilot-mcp) | Hosted scraper API: company search, profile with TrustScore and reply statistics, reviews with filters | Public pages only | No |
| Reputation MCP Server | Reputation's first-party server: reviews, listings and its RepScore, for existing customers ([trade press report, 2026-11-13](https://www.destinationcrm.com/Articles/CRM-News/CRM-Across-the-Wire/Reputation-Launches-MCP-Server-177518.aspx)) | Yes, for subscribers | No; reported as read-only |
| [openclaudia google-reviews](https://github.com/OpenClaudia/openclaudia-skills/tree/main/skills/google-reviews) | A skill that runs a Node script against DataForSEO's business-info endpoint | Rating, count, star distribution only | No |
| LocalSEOData review tools | `google_reviews`, `review_velocity`, `multi_platform_reviews`, `reputation_audit`, as documented in the [localseoskills tool skill](https://github.com/garrettjsmith/localseoskills/blob/main/skills/localseodata-tool/SKILL.md) | Yes, any listing | No |

## What it does

Returns ratings, review counts, distributions, review text, owner-reply statistics and, in LocalSEOData's case, velocity trends and sentiment, for one business or a set of competitors.

## Trigger conditions

Tool calls. The openclaudia skill loads when the user asks to check Google reviews, compare ratings or audit competitor reviews.

## Inputs and outputs

Input: a business name and location, a Yelp or Trustpilot identifier, or a place ID. Output: JSON, or for openclaudia's batch mode a markdown table of rating, count and address.

## Tools and connectors required

Each needs its own key. Yelp Fusion AI keys start on a free trial. HasData states 1,000 free credits a month at 10 credits per call. DataForSEO charges per call; the openclaudia skill warns about large batches. LocalSEOData prices in credits (the tool skill lists 1 credit per 10 Google reviews, 6 for a velocity report, 30 for a reputation audit, plus more for sentiment).

## Method it encodes

Almost none. Points worth knowing:

- **Yelp's official server is consumer discovery**, not business-owner tooling. Its README describes search, questions about a business, and restaurant reservations on request. Replying to Yelp reviews through software is a separate partner API: Yelp's [review response endpoint documentation](https://docs.developer.yelp.com/reference/create-review-response) sits on a partner host and lists prerequisites including the feature being enabled for the location by Yelp sales and an approved owner photo. No MCP server wrapping that endpoint was found.
- **Trustpilot has no first-party MCP server** in anything found; the options are scrapers and integration-platform wrappers. Trustpilot is rarely where pet owners review a local groomer in any case.
- **HasData reads public pages**, which may conflict with the review site's terms. The [boringmarketer reviews skill](boringmarketer--reviews.md) tells its agent not to use review-scraping services for Google for that reason.
- **Reputation** is sold to multi-location enterprises (the report names automotive, healthcare, property management, food and retail).
- The openclaudia skill returns only the first matching business and defaults its location to a city in British Columbia, so the location must always be passed.

## Quality and depth

Thin as skills; adequate as data pipes. Read from READMEs, one skill file and one news report; Reputation's own documentation was not opened.

## Maintenance, licence and cost

See frontmatter. The Yelp and HasData repositories were pushed within three weeks of observation.

## Fit for a grooming business

Limited. A groomer's own Google reviews are better read through a Google Business Profile connector or an export. These tools help with competitor counts and competitor complaint mining, which a groomer does a few times a year. For a single salon, reading three competitors' listings by hand, as the boringmarketer skill prescribes, costs nothing. Paid data makes sense for multi-location operators tracking many markets.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Quarterly: pull rating, review count and recent pace for the five nearest groomers, and set your monthly review target from the gap.
- Mine competitors' 1 to 3 star reviews for recurring complaints (long holds, surprise matting fees, no updates) and turn the ones you already beat into promises on your website and profile.
- Do not pay for any of these to read your own reviews; use an export.

Example prompt: "Use the review data tool to get rating, total Google reviews and reviews in the last 90 days for these five groomers in [city]: [names]. Then list the most common complaints in their 1 to 3 star reviews from the last two years, with counts and one quote each. Tell me what each call cost."
