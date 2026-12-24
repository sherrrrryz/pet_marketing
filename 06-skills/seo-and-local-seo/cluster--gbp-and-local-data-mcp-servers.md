---
title: Google Business Profile and local-data MCP servers — Local SEO Data, BrightLocal, Ryze, community GBP servers (and no official Google one)
domain: skills
type: seo-and-local-seo
angle: cluster--gbp-and-local-data-mcp-servers
skill_name: Local SEO Data MCP; BrightLocal MCP; Ryze google-business-profile-mcp; community GBP MCP servers
publisher: Local SEO Data; BrightLocal; Ryze AI; various individuals
source_url: https://localseodata.com
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, any-mcp-client]
requires: [vendor account per server; Google Business Profile ownership or manager access for profile reads]
licence: proprietary services (Ryze skill repo MIT)
cost: Local SEO Data free 400 credits then from $5 pay-as-you-go or $9/month; BrightLocal needs its Grow plan; Ryze pricing not checked
maintenance: see body, observed 2026-12-24
verification: read-readme
jobs: [get-found, reviews-and-referrals, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [local-falcon--mcp.md, cluster--seo-data-mcp-servers.md, cluster--garrettjsmith-localseoskills-rest.md, comparison.md, ../reviews-referrals-and-reputation/, ../../01-marketing/local-seo-google-business-profile/tools-and-vendors.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Google Business Profile and local-data MCP servers

## What it is

The connectors that let an agent see — and in a few cases change — a business's local presence. Local Falcon has its own file ([local-falcon--mcp.md](local-falcon--mcp.md)). This file covers the others, verified at different depths:

| Server | Publisher | Verified from | Can it write to a Google profile? |
|---|---|---|---|
| Local SEO Data — `https://mcp.localseodata.com/mcp` | Local SEO Data (default data layer of garrettjsmith/localseoskills; the pack's author is tied to it per the pack README) | vendor home page, pack README, `localseodata-tool` skill | No — README says it cannot publish to a profile or post replies |
| BrightLocal MCP — `https://mcp.brightlocal.com/mcp` | BrightLocal (official) | vendor launch post (dated 10 Dec 2026 on the page); endpoint from a search snippet of the vendor help centre (page itself returned 403) | Sources conflict: the launch post says read only with write planned; help-centre snippets describe choosing read-only or read-and-write when connecting (update a location, run a report). No review-reply or post tool found |
| Ryze connector — `https://connector.get-ryze.ai/mcp`, with five skills | Ryze AI (`Ryze-AI-Adgent/google-business-profile-mcp`, 92 stars, MIT, pushed 2026-12-03) | repo README, connector README, `gbp-audit` skill | One write only: a new review reply after the exact text is confirmed in chat |
| Community GBP servers | individuals | tool code or documentation, read for [the reviews cluster](../reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md) | **Yes.** All four read there (A1-x-Tech, waseemnasir2k26, Insightful Pipe, Sprites) can post review replies, and all can publish posts or edits |
| Official Google server | — | searched; none found | — |

## What it does

- **Local SEO Data:** the vendor page says 67 tools over MCP and REST: local pack, Maps and organic results, geo-grid scans from 3×3 to 25×25, profile and review data, citation audit, a one-call local audit, keyword volume, competitor gaps, Apple and Bing listings, AI-answer checks, scheduled monitors. Public data, so it works for any business including competitors, without profile ownership.
- **BrightLocal:** connects an existing BrightLocal account to Claude, ChatGPT, Mistral or n8n; the launch post describes asking about locations, reviews and review sentiment, and Local Search Grid reports.
- **Ryze:** reads a connected profile's details, reviews, posts, calls, directions and website clicks. Its bundled skills — `gbp-audit`, `local-seo-audit`, `map-pack-compare`, `review-reply`, `local-ai-visibility` — also work with no server, from pasted data or exports. `gbp-audit` compares the listing against owner-confirmed values (hours, phone, booking link) per location and ships a small comparison script.

## Trigger conditions

MCP servers have none of their own; the paired skills decide. Ryze's `gbp-audit` loads on requests to audit a listing or explain a drop in calls.

## Inputs and outputs

Business name and location (Local SEO Data); an authorized account (BrightLocal, Ryze). Outputs are structured tool results the agent turns into reports.

## Tools and connectors required

Each needs its vendor account. Self-hosting a community GBP server needs a Google Cloud project and approved Business Profile API quota; several sources reviewed (an n8n template page, a search summary of a community server) note the quota defaults to zero until Google approves access.

## Method it encodes

- **Local SEO Data** encodes cost transparency: per-call credit prices (a local-pack check 2 credits, a 5×5 grid or full audit 50), free history retrieval, and warnings in the tool skill that some AI and keyword numbers are country-wide and must not be presented as local.
- **Ryze `gbp-audit`** encodes an owner-in-control rule: read tools only, the owner makes every edit, and a fix is reported complete only after the owner confirms it is visible. It checks wrong hours, phones and broken links first, then completeness, review themes and changes in customer actions between two matching periods. It also limits its own promotion to one mention per reply.
- **BrightLocal** — method not readable; the help page was blocked.

## Quality and depth

Local SEO Data is the cheapest way found to give an agent real local-pack and profile data. Ryze's skill text is careful and usable offline, but the skills double as lead generation for a hosted product. The community servers have 0 to 8 stars and very different safeguards: one blocks every reply without a one-time token, another enforces nothing. They would hold the keys to a business's public listing, so read [the comparison](../reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md) first.

## Maintenance, licence and cost

See table and frontmatter. Vendor prices as read on 2026-12-24.

## Fit for a grooming business

Good for reading; for acting, look to the servers named below. A groomer can cheaply let an agent see the profile, reviews and local pack; Ryze adds first-party performance numbers. For writing (posts, services, hours), Local Falcon and [Windsor.ai](../analytics-and-reporting/windsor-ai--claude-plugin.md) are the documented hosted choices. A salon should not self-host a zero-star server against its only Google listing.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Connect Local SEO Data (free credits) and ask for a local audit and a pack check on three keywords; that is under a dollar and replaces guesswork.
- With Ryze or exports, compare calls, direction requests and website clicks for the last 28 days against the same period last year; a drop in calls with steady views usually means a wrong number, wrong hours or a broken booking link.
- Use the audit output to drive the fix list in [garrettjsmith--gbp-optimization.md](garrettjsmith--gbp-optimization.md).

Example prompt: "Using Local SEO Data, check who is in the local pack for 'dog groomer near me' and 'cat grooming' in Bend, OR, pull my profile (Muddy Paws Grooming) and the top three competitors' profiles, and tell me the differences in categories, services, photos and review pace. Tell me the credit cost before running anything over 50 credits."
