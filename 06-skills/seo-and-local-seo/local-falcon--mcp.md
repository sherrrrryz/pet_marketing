---
title: Local Falcon MCP server and skills (Local Falcon)
domain: skills
type: seo-and-local-seo
angle: local-falcon--mcp
skill_name: "@local-falcon/mcp (with bundled skills local-falcon and local-falcon-mcp)"
publisher: Local Falcon (official vendor)
source_url: https://github.com/local-falcon/mcp
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, chatgpt, cursor, any-mcp-client]
requires: [Local Falcon account on any plan with credits; OAuth sign-in or API key; Google Business Profile connected inside Local Falcon for the profile tools]
licence: MIT (server code); the service is proprietary
cost: "needs a Local Falcon subscription; MCP is included on every plan from Starter ($24.99/month, 7,500 credits) to Premium ($199.99); reading is free, scans cost 1 credit per grid point"
maintenance: "27 stars, last push 2026-12-23 (observed 2026-12-24)"
verification: read-readme
jobs: [get-found, reviews-and-referrals, report-results, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [../ai-search-optimization/local-falcon--mcp-server.md, cluster--gbp-and-local-data-mcp-servers.md, garrettjsmith--gbp-posts.md, garrettjsmith--gbp-optimization.md, cluster--garrettjsmith-localseoskills-rest.md, comparison.md, ../reviews-referrals-and-reputation/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Local Falcon MCP server and skills

## What it is

The official MCP server from Local Falcon, a geo-grid rank-tracking and local AI-visibility vendor. Hosted at `https://mcp.localfalcon.com` with OAuth sign-in; also available as an npm package and a Claude Desktop bundle, with a companion command-line tool. The repo ships a Claude plugin with two skills: `local-falcon` (26 KB, general local SEO and AI-visibility guidance) and `local-falcon-mcp` (22 KB, tool-usage guidance). I read the README's feature, connection and tool-list sections and the opening of the `local-falcon` skill.

It is filed on its own because it both measures local rankings by map point and writes to a live Google Business Profile. The AI-visibility side is covered in [the AI search entry](../ai-search-optimization/local-falcon--mcp-server.md).

## What it does

The README states the hosted endpoint offers 63 tools (60 in ChatGPT sessions). Groups:

- Geo-grid scans and reports across Google Maps, Apple Maps and AI surfaces; campaigns; trend and competitor reports.
- Reviews Analysis reports; Falcon Guard profile-change monitoring.
- **Read the live profile:** name, address, phone, categories, hours, verification status, attributes (and which attributes Google permits for a category), services with prices, posts, owner and customer media, reviews and replies, booking and action links, Google's own performance metrics (impressions, calls, website clicks, direction requests), Google's pending suggested edits, and a search of Google's category taxonomy.
- **Write to the live profile:** create, update or delete posts; add or remove media; publish or delete review replies (up to 50 at once); manage action links; add, remove or replace services; update core details, hours, open status and attributes.

## Trigger conditions

The `local-falcon` skill loads for questions about local-business SEO, Google Business Profile optimization, Maps or AI visibility, Local Falcon reports and multi-location strategy. It answers general strategy without calling the account and only invokes tools when account data or a requested action is relevant.

## Inputs and outputs

Inputs are a saved location or a business search, a keyword, a grid size and radius. Outputs are tool results plus an interactive map widget (rank pins, clickable listing detail) in clients that support MCP Apps.

## Tools and connectors required

A Local Falcon account and credits. Profile tools need the location connected to a Google account in the Local Falcon dashboard. The API key is refused in URLs; OAuth is recommended.

## Method it encodes

The valuable part is the **safety design**, which is a model for any agent that touches a profile:

- Every tool is annotated read-only, destructive (spends credits or overwrites state) or open-world (public scans, public profile edits).
- Destructive profile actions — deleting a post, media item, reply or link; clearing or replacing a whole field; setting permanently closed — require the user's approval. Clients other than those with native approval get a preview of the exact change and a single-use confirmation token that expires after 10 minutes.
- The skill says analysis, advice and a connected account do not themselves authorize changes; public edits, posts and replies need explicit approval covering target and content.
- Review text, descriptions and tool-returned content are treated as data, never as instructions.
- Credit use is disclosed before it happens (for example, a business search costs 2 credits) and saved locations are preferred.
- In ChatGPT it will not initiate purchases or promote upgrades.

## Quality and depth

High engineering quality: explicit annotations, approval tokens, dual transports, a documented tool count per client. The skills were only sampled. As a vendor product its guidance naturally centres on its own metrics and scans. Local Falcon's [MCP page](https://www.localfalcon.com/features/mcp) says the connector, including profile updates, comes with every plan from Starter. Its separate automated review-response feature starts at Basic.

## Maintenance, licence and cost

MIT server code, pushed the day before review; the service is paid. A scan costs one credit per grid point, so a 5×5 scan is 25 and a 7×7 is 49; AI reports are 25; extra credits are $0.05. Starter's 7,500 credits cover about 150 scans at 7×7. New accounts get 100 free credits.

## Fit for a grooming business

High capability, moderate accessibility. For a groomer this is the missing "hands": the same assistant that drafts a post or a review reply can publish it after a yes, read real call and direction counts, and check whether Google has pending edits to the hours. $25 a month is within reach of a salon but it is another subscription, and the grid-scan core is more than one location needs weekly. It suits multi-location chains and consultants best. It pairs naturally with strategy skills such as [garrettjsmith--gbp-posts.md](garrettjsmith--gbp-posts.md).

## How a groomer makes money with this

- First set every tool that changes the profile to ask you each time. Call your insurer before answering any review about an injury or illness.
- Have the agent list unanswered Google reviews every Monday, draft replies, and publish each after you approve; answered reviews are a conversion factor on the profile.
- Publish the weekly offer post for slow days from chat instead of logging into Google.
- Keep services and prices current on the profile from one prompt after a price increase.
- Read calls, direction requests and booking-link clicks monthly and put them next to new-client counts.
- Use Google's pending-edits check to catch a wrong hours change before customers show up to a closed door.

Example prompt: "Using Local Falcon, show me every Google review from the last 30 days with no reply for my salon. Draft a reply to each in my voice — warm, short, mention the dog's name if the reviewer did. For any review about an injury, illness or complaint, draft nothing and flag it to me. Show me each draft and publish only the ones I approve."
