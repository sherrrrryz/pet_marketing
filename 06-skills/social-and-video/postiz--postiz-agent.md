---
title: postiz (Postiz agent plugin, CLI and MCP server)
domain: skills
type: social-and-video
angle: postiz--postiz-agent
skill_name: postiz
publisher: Postiz / Gitroom (Nevo David)
source_url: https://github.com/gitroomhq/postiz-agent
kind: claude-plugin
runs_on: [claude-code, cowork, cursor, gemini-cli, any-mcp-client]
requires: [Postiz account or self-hosted Postiz, Postiz CLI (npm) or hosted MCP server, OAuth or POSTIZ_API_KEY, social accounts connected in Postiz]
licence: AGPL-3.0
cost: needs paid Postiz subscription from $29/month (7-day trial), or free self-hosted
maintenance: "postiz-agent 632 stars, last push 2026-12-22, plugin version 2.0.38; postiz-app 44.4k stars, last push 2026-12-23"
verification: read-skill-text
jobs: [fill-the-book, get-found, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, buffer--buffer-mcp.md, ayrshare--ayrshare-claude-plugin.md, coreyhaines31--social.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# postiz (Postiz agent plugin)

## What it is

The official agent package for Postiz, an open-source social scheduler. It is listed in the official Claude Code plugin marketplace as `postiz` (source `gitroomhq/postiz-agent`, homepage postiz.com/agent). The repository holds a 961-line `SKILL.md` that teaches an agent to drive the `postiz` command-line tool, plugin manifests for Claude, Cursor, Grok and Gemini, and an MCP configuration pointing at a hosted server (`https://mcp.postiz.com/mcp-oauth-dynamic`).

## What it does

Publishes and schedules. An agent can list connected channels, read each channel's settings schema, upload media, create drafts or dated posts (including threads and comments), and pull channel and post analytics. The skill description lists 28+ channels, among them Instagram, Facebook Page, TikTok, YouTube, Threads, Pinterest and Google My Business.

## Trigger conditions

Loads when the user wants to schedule or publish social posts, manage connected channels, upload media or read analytics through Postiz. The Claude plugin restricts the skill to `postiz` shell commands.

## Inputs and outputs

Inputs: post text, media files, target channel identifiers, a schedule time (required, ISO format) and per-platform settings. Outputs: JSON from the CLI with post identifiers, upload paths and analytics.

## Tools and connectors required

The Postiz CLI (`npm install -g postiz`) with a device-flow login or an API key, or the hosted MCP server with OAuth. The skill stresses that these are separate sign-ins: a connected MCP server does not authenticate the CLI, and unattended scheduled runs need the API key set in their own environment. Nothing works without an account that already has social channels connected.

## Method it encodes

Four hard rules come first:

1. Check authentication before any command.
2. Every media file must go through `postiz upload`; raw paths and external links are rejected by providers.
3. For TikTok use the direct-post method unless the user wants to finish in the app. The other method only drops the file in the TikTok inbox while the API still reports success.
4. Fetch a channel's settings and honour its rules before scheduling, because inapplicable settings are discarded silently.

Then a seven-step loop: authenticate, discover, fetch dynamic data, prepare media, post, analyze, and resolve posts whose analytics are missing by linking them to the platform's content. A channel flagged for reconnection is not an error; keep posting and tell the user.

## Quality and depth

Very deep on mechanics, with example JSON for TikTok, YouTube, Reddit and multi-platform posts. It reads like documentation written after real failures (silent TikTok non-publishing, discarded settings). It has no opinion on what to post and no approval gate of its own; drafts exist but confirmation is left to the agent or host.

## Maintenance, licence and cost

AGPL-3.0. Very active: both repos pushed within two days of observation. Hosted pricing per [postiz.com/pricing](https://postiz.com/pricing) (read 2026-12-24): Standard $29/month for 5 channels, Team $39 for 10, Pro $49 for 30, Ultimate $99 for 100, unlimited posts, 7-day trial; MCP, CLI and API are included on every plan. Self-hosting is free but the owner must obtain their own platform app approvals.

## Fit for a grooming business

The strongest publish-capable option where one account must reach Instagram, Facebook, TikTok and Google Business Profile together, which is the groomer's core set. Five channels on the $29 plan covers a single salon. The friction is setup: a command-line tool and API keys are not owner-friendly, so the hosted MCP route inside Cowork or Claude is the realistic path for a non-technical user, and Buffer's free plan is the cheaper start (see [buffer--buffer-mcp.md](buffer--buffer-mcp.md)). No Nextdoor channel is listed. The TikTok rule matters for groomers because video is the main format and a silently unpublished Reel is a lost day.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Connect Instagram, Facebook Page, TikTok and Google Business Profile in Postiz once.
2. Each evening, send the agent the day's best before/after photos and clip, only where the owner gave written permission; have it upload, draft captions and create drafts for tomorrow morning.
3. Approve drafts in the Postiz calendar from a phone.
4. Monthly, ask for post analytics and repeat the top three formats.
5. Multi-location: one Postiz group per salon.

Example prompt: "Using Postiz: upload these three files from today's groom of Luna the sheepdog (owner's written permission on file), create drafts for Instagram (carousel), Facebook Page, TikTok (direct post) and Google Business Profile for 7:30am tomorrow, each with a caption ending in our booking link. Show me the drafts before scheduling anything."
