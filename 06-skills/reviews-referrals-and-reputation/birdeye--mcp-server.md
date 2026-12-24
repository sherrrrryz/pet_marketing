---
title: Birdeye MCP Server (official)
domain: skills
type: reviews-referrals-and-reputation
angle: birdeye--mcp-server
skill_name: Birdeye MCP Server
publisher: Birdeye
source_url: https://docs.birdeye.com/mcp/tools/overview
kind: mcp-server
runs_on: [claude-ai, chatgpt, any-mcp-client]
requires: [Birdeye subscription, Birdeye OAuth sign-in]
licence: proprietary
cost: needs paid Birdeye subscription (pricing is quote-only; which plans include MCP not stated)
maintenance: "vendor-hosted; launch post dated 2026-08-03; tools page read 2026-12-24"
verification: listing-only
jobs: [reviews-and-referrals, report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: retention
related: [comparison.md, zapier--review-and-referral-mcp-tools.md, cluster--review-data-readers.md, ../../01-marketing/reviews-reputation/tools-and-vendors.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Birdeye MCP Server (official)

## What it is

Birdeye, a reputation and customer-experience platform sold mainly to multi-location businesses, hosts its own MCP server. Its [launch post](https://birdeye.com/blog/birdeye-mcp-server/) (dated 2026-08-03) describes 30 tools across 11 product areas; the [tools overview in its docs](https://docs.birdeye.com/mcp/tools/overview) listed 47 tools when read on 2026-12-24 and describes them as read-only. Of the review-platform vendors named in the brief for this category, Birdeye and Reputation are the only two found with a first-party server; Podium, NiceJob, GatherUp, Grade.us, Trustpilot and Yelp (for owner actions) were not.

Do not confuse it with GitHub repositories named `birdeye-mcp`: the ones opened wrap Birdeye.so, an unrelated crypto data service.

## What it does

Lets an AI assistant query a Birdeye customer's own account data:

- **Reviews:** individual reviews, rating and volume over time, counts by source and by star rating, response rate and average response time over time and by location, review-derived NPS.
- **Review requests:** a usage report and a conversion report for requests sent by email and SMS, and QR scan counts.
- **Surveys, listings, tickets, social:** survey responses, listing sync status and completeness, ticket data, social performance.
- **Competitors and AI search:** competitor reviews and metrics, and how AI engines describe and cite the business.

## Trigger conditions

Tool calls from an assistant after the owner connects the server. No skill ships with it.

## Inputs and outputs

Input: natural-language questions scoped to the signed-in user's products, permissions and locations. Output: structured data the assistant summarizes.

## Tools and connectors required

A Birdeye account and sign-in through Birdeye's OAuth. The launch post says results depend on which Birdeye products the customer has. Neither page read gives the server URL or says which plans include it.

## Method it encodes

None. It is data access. The absence of write tools is itself a design position: **it cannot post a review reply, send a review request, send a survey or create a ticket.** Those stay inside the Birdeye product. An agent can read the unanswered reviews and draft replies, but a person pastes them into Birdeye or Google.

## Quality and depth

Wide read coverage, and the review-request conversion tools are the only ones found in this category that let an agent measure an ask program (requests sent against reviews received). The tool count differs between the blog post and the docs, which suggests the server is still growing. Verified from the vendor's pages only.

## Maintenance, licence and cost

Vendor-maintained. Birdeye does not publish prices; the vendor comparison in [tools and vendors](../../01-marketing/reviews-reputation/tools-and-vendors.md) notes it is quote-only and usually sold on annual contracts.

## Fit for a grooming business

Low for most groomers: Birdeye is priced and built for chains, and an independent salon gets review requests from its grooming software for far less. It fits a multi-location grooming operator already on Birdeye, who can ask one question across all sites instead of opening eleven dashboards. A separate Zapier-hosted Birdeye toolset exists with some write actions (customers, appointments, tickets) but no review reply or request action; see [the Zapier file](zapier--review-and-referral-mcp-tools.md).

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Multi-location: rank salons by response rate, response time and new reviews in the last 30 days, and send each manager the three unanswered reviews that are oldest.
- Check the ask: pull the review-request conversion report monthly. If 400 requests produce 12 reviews, the message or the timing is wrong, and fixing it is worth more than any new tool.
- Use `get_review_count_by_rating_by_employee` to see which groomers' clients leave reviews, then copy what those groomers say at pickup. Use it for coaching, not for quotas or prizes.

Example prompt: "Using Birdeye, for the last 90 days show each of my six salons: new Google reviews, average rating, response rate, average response time, and review requests sent versus reviews received. Flag any salon with unanswered 1 to 3 star reviews and draft replies for me to post myself. If a review mentions a hurt or sick pet, flag it with no draft; I will call my insurer first."
