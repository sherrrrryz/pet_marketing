---
title: Buffer MCP server (Buffer)
domain: skills
type: social-and-video
angle: buffer--buffer-mcp
skill_name: Buffer MCP
publisher: Buffer
source_url: https://developers.buffer.com/guides/integrations/mcp.md
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, chatgpt, codex, cursor, any-mcp-client]
requires: [Buffer account with channels connected, OAuth sign-in]
licence: proprietary
cost: free on Buffer Free plan (3 channels, 10 scheduled posts per channel); paid from $5 per channel per month at the listed yearly price
maintenance: "vendor-hosted at mcp.buffer.com; docs read 2026-12-24"
verification: read-readme
jobs: [fill-the-book, get-found, report-results]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, postiz--postiz-agent.md, metricool--metricool-mcp.md, coreyhaines31--social.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Buffer MCP server

## What it is

Buffer's official hosted server at `https://mcp.buffer.com/mcp`, described in its [developer guide](https://developers.buffer.com/guides/integrations/mcp.md). It is a connector, not a skill: it lets an assistant act on your Buffer account and contains no marketing method. Clients include Claude, ChatGPT, Codex and Cursor ([product page](https://buffer.com/mcp)). No public server code was found on Buffer's GitHub, so this entry rests on its documentation.

## What it does

Creates, edits, schedules, drafts, publishes and deletes posts; uploads photos, video and PDFs; saves ideas; manages post templates; lists channels; reports post metrics. It also has one ready-made prompt that reviews this week's scheduled posts.

## Trigger conditions

Any request to post, queue or review social content while the connector is on. A writing skill such as [coreyhaines31--social.md](coreyhaines31--social.md) can sit on top.

## Inputs and outputs

In: text, channel, time or queue slot, media, and extras such as a post type for Instagram, Facebook and Google. Out: the saved post with its status, or metrics.

## Tools and connectors required

A Buffer account with channels connected, plus a sign-in; an API key works for unlisted clients. In Claude, sending a photo straight from the chat needs Buffer added from Claude's directory and file transfers switched on ([Claude setup](https://developers.buffer.com/guides/integrations/claude.md)). Accounts connected before 2026-12-09 must reconnect to upload.

## Method it encodes

None about content. Behaviours to know:

- **It can publish for real.** A new post joins the queue by default and goes out by itself. It can also publish at once, or save a draft if you ask. Buffer advises leaving your assistant's approval prompts on.
- **Channels:** Instagram, Facebook, Google Business Profile, TikTok, YouTube, Pinterest, Threads, X, LinkedIn, Bluesky, Mastodon and Substack. Facebook Groups and personal Instagram profiles only get a reminder to post by hand.
- **Google Business Profile** takes What's New, Offer and Event posts, with one image, no video and no phone number in the text. Buffer has [no Google analytics](https://support.buffer.com/articles/using-google-business-profiles-with-buffer-CWwIBEqMjj).
- **No comment or review replies.** Buffer's own app handles Google reviews, but [the MCP connection cannot](https://support.buffer.com/articles/what-is-buffers-api-GtIYIQilz5).
- **Metrics** refresh daily. On Free, the date range must start within the last 31 days.
- **Limits:** Free allows 1,000 requests per channel per 30 days, up to 3,000, and 600 a day ([limits](https://developers.buffer.com/guides/api-limits.md)). One salon will rarely reach that.
- Access covers the whole account, and deleting a post is permanent.

## Quality and depth

Clear documentation and a narrow, predictable set of tools. It is the lowest-friction way to publish found in this category: no command line, no keys, and a free tier.

## Maintenance, licence and cost

Proprietary, run by Buffer, and included on every plan. Per [pricing](https://buffer.com/pricing) (read 2026-12-24): Free covers 3 channels with 10 scheduled posts each. Essentials is $5 per channel per month ($60 a year) with a fair-use cap and first-comment scheduling. Team is $10 and adds approval workflows. Those look like annual-billing rates, so expect to pay more month to month.

## Fit for a grooming business

The best starting point for a solo or home-based groomer. Three free channels cover Instagram, a Facebook Page and Google Business Profile, and ten posts per channel is two weeks at five a week. Connectors set up in Claude on the web also [work in its phone apps](https://support.claude.com/en/articles/11176164); test a photo upload from your phone before relying on it. Plan around four limits: use a professional Instagram account, post before-and-after videos somewhere other than Google, check Google results in Google itself, and answer reviews outside the assistant. There is no Nextdoor channel.

## How a groomer makes money with this

1. Open a free Buffer account and connect Instagram, your Facebook Page and your verified Google Business Profile.
2. Add Buffer in Claude or ChatGPT and sign in.
3. Put a standing rule in your instructions: save as draft, never publish without my yes.
4. On Sunday, hand over the week's photos (only those whose owners gave written permission) and notes, get five drafts per channel, and approve them in Buffer.
5. Post openings as Google updates or offers; see [Google Business Profile and local SEO](../../03-pet-marketing/google-business-profile-local-seo/_overview.md).
6. Each month, ask which Instagram and Facebook posts did best and repeat those.

Example prompt: "Check my Buffer channels. Draft, do not publish, five posts for next week on Instagram and my Facebook Page from these photos, all with the owner's written permission: Monday transformation, Tuesday brushing tip, Wednesday pet of the week, Thursday openings for Friday and Saturday, Friday team photo. Save them as drafts for 7am and list them for my approval."
