---
title: Google Business Profile MCP servers that read reviews and post replies (community cluster)
domain: skills
type: reviews-referrals-and-reputation
angle: cluster--google-business-profile-mcp-servers
skill_name: google-business-profile MCP servers (A1-x-Tech, waseemnasir2k26, Insightful Pipe, Sprites)
publisher: third parties (no official Google server)
source_url: https://github.com/A1-x-Tech/mcp-google-business
kind: mcp-server
runs_on: [claude-code, claude-ai, chatgpt, cursor, codex, gemini-cli, any-mcp-client]
requires: [Google Business Profile owner or manager access, and for self-hosted servers a Google Cloud project with approved Business Profile API access]
licence: MIT (all four repositories)
cost: self-hosted free; Insightful Pipe from $29.99/month; Sprites paid plans with trial (price not stated in README)
maintenance: "A1-x-Tech 8 stars, pushed 2026-12-12; waseemnasir2k26 0 stars, pushed 2026-10-11; Insightful-Pipe 5 stars, pushed 2026-10-10; sprites-ai 0 stars, pushed 2026-12-05 (observed 2026-12-24)"
verification: read-readme
jobs: [reviews-and-referrals, get-found, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, ryze-ai--review-reply.md, zapier--review-and-referral-mcp-tools.md, cluster--n8n-google-review-automation-templates.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Google Business Profile MCP servers (community cluster)

## What it is

Google publishes no MCP server for Business Profile; none was found in this research, and the Sprites README states the same. Every server that lets an agent read and answer Google reviews is a third party sitting on Google's Business Profile APIs. **All four opened here can post a public reply.** Tool code or capability documents were read for the two self-hosted servers, and documentation for the two hosted ones, whose service code is not public:

| Server | Hosting | Review tools named in README | Write control |
|---|---|---|---|
| [A1-x-Tech/mcp-google-business](https://github.com/A1-x-Tech/mcp-google-business) | Self-hosted (npm `mcp-google-business`), 26 tools | Reads reviews; `reply_to_review` (overwrites any existing reply), `delete_review_reply`; also posts, location updates and a `raw_request` that can call any Google endpoint | **None in the server.** Tools are only labelled as writes; any confirmation comes from the AI client |
| [waseemnasir2k26/google-business-profile-mcp](https://github.com/waseemnasir2k26/google-business-profile-mcp) | Self-hosted, Python | 10 tools, including `list_reviews`, `draft_review_reply`, `approve_reply`, `post_review_reply`, `create_post` | Writes off by default; each reply needs a single-use approval token, minted by a person at the command line unless `GBP_ALLOW_MCP_APPROVE=true` lets the model mint it |
| [Insightful-Pipe/google-my-business-mcp-server](https://github.com/Insightful-Pipe/google-my-business-mcp-server) | Hosted remote server, 25 actions (16 read, 9 write) | `get_reviews`, `reply_to_review`, `delete_review_reply`, plus posts, media and menus | Per-action switches, a read-only connection option, destructive actions off by default; no per-reply approval described |
| [sprites-ai/google-business-profile-mcp-server](https://github.com/sprites-ai/google-business-profile-mcp-server) | Hosted remote server, 6 read and 14 write tools | Reads reviews and ratings; writes review replies, posts, profile fields | Reply shown on an approval card, or released with `approve_change` and a gate id |

Two newer servers have their own files: [OpenGMB](synectus--opengmb.md), which enforces approval, and [NeatListing](../seo-and-local-seo/neatlisting--google-business-profile-mcp.md), which is free and hosted. `manavbudhia-dev/gmbmcp` was opened and left out: it has no licence, needs your own Google API approval, and its author says it was never tested against the live service.

Another option, the Ryze hosted connector, is covered with [its review-reply skill](ryze-ai--review-reply.md). Zapier's hosted MCP also exposes a Google reply action; see [the Zapier file](zapier--review-and-referral-mcp-tools.md).

## What it does

Gives an agent tools to list locations, read reviews with rating and reply status, post or update the owner's reply, publish posts, and read performance metrics (calls, direction requests, website clicks).

## Trigger conditions

These are tool servers, not skills; they act when the agent calls a tool. Pair one with a reply skill so the agent has a method, not only a button.

## Inputs and outputs

Input: an authorized Google account with owner or manager rights on the profile. Output: structured review and profile data, and write actions against the live profile.

## Tools and connectors required

The gate is Google, not the server. Google's [prerequisites page](https://developers.google.com/my-business/content/prereqs) says a Cloud project has a quota of 0 queries per minute until a "Basic API Access" application is approved, and that the applicant must manage a profile that has been verified and active for at least 60 days and have a website for the business. Both self-hosted READMEs repeat this. The hosted servers (Insightful Pipe, Sprites, Ryze) run on the vendor's approved project, so the owner only signs in, at the price of routing profile access through that vendor.

## Method it encodes

Little, by design, but the write-safety designs differ and matter:

- **waseemnasir2k26** has the strictest gate read anywhere in this category. A reply can be posted only with a token bound to the exact text, single-use, expiring after 15 minutes, minted outside the model's reach by default; there is a daily write cap (default 10) and an audit log. Its draft tool uses templates in three tones. It also ships an n8n workflow that sends a weekly digest of unanswered reviews with drafts to Slack.
- **A1-x-Tech** enforces nothing itself: its own documentation leaves confirmations to the AI client. It also sends anonymous telemetry unless `ASKADS_TELEMETRY=0` is set. Set every write tool, and `raw_request` above all, to ask each time.
- **Sprites** says a reply publishes only on approval and that replies should not be automated blind.
- **Insightful Pipe** lets the account owner switch individual actions off or connect read-only. Once replying is on, no approval of each reply is described, so set the tool to "ask every time" in the client.

None of these servers sends a review request to a customer. Google's API has no such function; requests go out by text or email through other tools.

## Quality and depth

Thin evidence of use: star counts are between 0 and 8, and none has an independent review. The two hosted products are commercial funnels with documentation repositories. No server was installed or run.

## Maintenance, licence and cost

All four repositories are MIT, but for Insightful Pipe and Sprites that covers the documentation, not the hosted service. Self-hosting costs nothing but the Google approval wait and some set-up skill. Insightful Pipe states plans from $29.99 a month with a 7-day trial. Sprites says the connector is included in every plan after a short trial and gives no price in the README.

## Fit for a grooming business

These servers let an agent post a Google reply directly. So do Zapier, Windsor.ai and Local Falcon ([its entry](../seo-and-local-seo/local-falcon--mcp.md)), which need no Google API application. For a solo groomer with 5 to 15 reviews a month, pasting an approved draft into the Google app takes seconds, and a connector adds account risk for little gain. It earns its keep for multi-location operators, or for anyone who wants a scheduled weekly "unanswered reviews" check. A home-based groomer with a service-area profile younger than 60 days cannot get API approval for the self-hosted route.

## How a groomer makes money with this

Before self-hosting any of these, have someone who reads code check the server's code and scripts and keep that exact version. Before connecting a hosted one, check what access it asks for and start read-only. Then:

- Reply rate and speed without daily effort: schedule a weekly read-only pull of unanswered reviews, approve drafts in one sitting, post through the connector.
- Multi-location: one prompt compares rating, review pace and unanswered count per salon, so the manager with the stale profile is visible.
- Keep every write tool on per-use approval. A wrong public reply to an injury complaint costs more than any time saved.

Example prompt: "Using the Google Business Profile connector, list reviews from the last 14 days at both locations that have no owner reply. Draft a reply to each using the review-reply skill, but if a review mentions a hurt or sick pet, only flag it for me. Show me each review with its draft and wait; post only the ones I approve, one at a time."
