---
title: Instagram Graph API MCP servers (jlbadano/ig-mcp and similar community servers)
domain: skills
type: social-and-video
angle: cluster--instagram-graph-api-mcp
skill_name: ig-mcp (and adelaidasofia/instagram-mcp, AleemHaider/instagram-mcp)
publisher: jlbadano (community); others community
source_url: https://github.com/jlbadano/ig-mcp
kind: mcp-server
runs_on: [claude-code, claude-ai, any-mcp-client]
requires: [Instagram professional account, Meta developer app, long-lived access token with publish permissions, Python 3.10+, public URLs for media]
licence: MIT
cost: free (self-run)
maintenance: "jlbadano/ig-mcp 222 stars, last push 2026-12-22; adelaidasofia/instagram-mcp 25 stars, last push 2026-12-18; AleemHaider/instagram-mcp 15 stars, last push 2026-05-29"
verification: read-readme
jobs: [fill-the-book, convert-leads, report-results]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, buffer--buffer-mcp.md, postiz--postiz-agent.md, hootsuite--mcp-servers.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Instagram Graph API MCP servers

## What it is

Community-built MCP servers that wrap Meta's official Instagram Graph API so an assistant can act on one Instagram Business or Creator account directly, with no scheduling product in between. The README of the best-maintained one, `jlbadano/ig-mcp`, was read in full for this file. Two others were confirmed to exist through repository metadata only: `adelaidasofia/instagram-mcp` and `AleemHaider/instagram-mcp`, whose descriptions claim similar read, publish, comment and insight tools.

No official Meta MCP server for organic Instagram or Facebook posting was found. Meta's hosted connector, as described in another plugin's connector guide, covers ads. Likewise no official TikTok server that publishes video through a standard sign-in was found; TikTok posting runs through schedulers such as Postiz and Buffer.

## What it does

Per the `ig-mcp` README: reads profile, recent media and insights; publishes a feed photo, a Reel, a Story or a carousel of two to ten items; polls processing status; reads, replies to, hides and deletes comments; turns comments on or off; checks the rolling publishing quota; lists and reads direct-message conversations and sends replies; and manages access tokens. With one of its two sign-in modes it can also search hashtags and read public data on other business accounts. It ships three prompt templates for engagement analysis, content strategy and hashtag analysis.

## Trigger conditions

Used when the server is configured and the user asks to publish to Instagram, read comments or messages, or review Instagram performance.

## Inputs and outputs

Inputs: media by public link, caption, optional cover image. Outputs: media identifiers, container status, insight metrics, comment and conversation lists.

## Tools and connectors required

This is the catch. The owner must have an Instagram professional account, create a Meta developer app, choose between Facebook Login (needs a linked Facebook Page) and Instagram Login (no Page, fewer features), obtain a long-lived token with content-publish, insights and comment permissions, and run a Python server locally. Direct messaging needs a permission that often requires Meta's advanced access review. Tokens expire and must be refreshed. Media has to be hosted somewhere public first.

## Method it encodes

None about content. It has no approval gate; whether a human confirms a post depends on the client's own permission prompts. The README warns against exposing its optional HTTP mode without a proxy and authentication.

## Quality and depth

The README is thorough: two authentication paths, permission lists, a note on which Meta features each path cannot reach, and separate guides for tokens and messaging. As software it is active, with a push two days before observation. As a product for a small business it is a developer tool.

## Maintenance, licence and cost

MIT, free, community-maintained with no vendor behind it. A solo maintainer can stop at any time, and Meta's API changes would then break it.

## Fit for a grooming business

Low for an owner, interesting for a builder. A groomer should not set up a Meta developer app to save $5 a month. What makes this cluster worth recording is capability: it is the only free route found by which an assistant can read and answer Instagram comments and direct messages, which is where pet owners ask about price and availability. That makes it a building block for a lead-response agent rather than for content. The same publishing quota and token rules would apply to anything built on it. Auto-replying to messages raises disclosure and consent questions covered in the AI domain.

## How a groomer makes money with this

1. Owners: use Buffer or Postiz for posting and answer messages in the Instagram app; revisit only if a technical helper sets this up.
2. With a technical helper: have them read the server's code first and keep that exact version, leave publishing permission off the token, then run it on the salon computer, limited to reading comments and messages and drafting replies for approval.
3. Each morning have the assistant list unanswered comments and messages that mention price, booking or a breed, with a suggested reply and the booking link. Any message about a sick, injured or badly matted pet goes to you with no booking link.
4. Answering a booking question within the hour instead of the next day is the gain; count new bookings that started in direct messages before and after.

Example prompt: "Using the Instagram tools: list every comment and direct message from the last 24 hours on my salon account that asks about price, availability or booking. For each, draft a friendly two-sentence reply with my booking link, but list any that mention a sick, injured or badly matted pet separately for me to answer. Do not send anything; show me the drafts."
