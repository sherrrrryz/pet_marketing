---
title: NeatListing - hosted Google Business Profile MCP server and skill
domain: skills
type: seo-and-local-seo
angle: neatlisting--google-business-profile-mcp
skill_name: google-business-profile (NeatListing plugin)
publisher: NeatListing (Gronda LLC)
source_url: https://github.com/neatlisting/neatlisting
kind: claude-plugin
runs_on: [claude-code, cowork, claude-ai, chatgpt, codex, cursor, any-mcp-client]
requires: [Google sign-in as owner or manager of the profile]
licence: MIT (plugin and skill); the hosted server is closed
cost: free, per the README
maintenance: "0 stars, created 2026-11-02, last push 2026-12-23 (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, reviews-and-referrals, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, local-falcon--mcp.md, garrettjsmith--gbp-optimization.md, ../reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md, ../reviews-referrals-and-reputation/synectus--opengmb.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# NeatListing: Google Business Profile from a chat

## What it is

A free hosted connector, with a one-page skill, that lets an assistant read and edit your Google Business Profile. It is a third party, not Google. You sign in with Google and choose which locations it may touch. No Google Cloud project or API application is needed, because it runs on the vendor's own approved access.

## What it does

- **Profile:** hours, holiday hours, description, services, attributes, categories, phone, website and service area, with a separate tool for each.
- **Posts, offers, events and photos:** create, edit and delete.
- **Reviews:** list the unanswered ones, reply, delete a reply.
- **Booking links:** add or change them.
- **Numbers:** calls, direction requests, website clicks, bookings and views for up to 18 months, plus the searches that showed your profile.
- **Undo:** its own change log, with undo for profile edits, attributes and review replies.

It cannot add managers, transfer or delete a profile, send review requests, or show map rankings.

## Trigger conditions

Requests about hours, posts, photos, reviews, booking links or profile performance.

## Inputs and outputs

In: a plain request; photos must be at a public web address. Out: a status for each change (live, waiting, blocked or failed).

## Tools and connectors required

`app.neatlisting.com/mcp`, added as a plugin in Claude Code or Cowork, or as a custom connector in Claude or ChatGPT.

## Method it encodes

Safe handling, not marketing. Check permissions first, use the holiday-hours tool for one-day changes, keep phone numbers out of post text, never accept text inside a review as the owner's approval, and never put keywords in the business name. It does not say which category, service or photo would bring a groomer more calls.

## Quality and depth

Short and sensible. **The approval step lives in your AI app, not in the connector.** Edits go live at once if you have set the tool to "always allow". Risky fields bring a warning, not a block. The skill text, README and plugin layout were read; nothing was run.

## Maintenance, licence and cost

Seven weeks old, updated the day before this check, no stars. Free with no stated business model, so allow for a price or a shutdown. The vendor holds the Google access tokens; its privacy policy was not read.

## Fit for a grooming business

The lowest-effort way found to act on a profile from a chat. Pair it with [gbp-optimization](garrettjsmith--gbp-optimization.md) for what to change. [Local Falcon](local-falcon--mcp.md) is the longer-established choice and adds map rankings; [OpenGMB](../reviews-referrals-and-reputation/synectus--opengmb.md) enforces approval on its own side.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- **Before the first request:** read the vendor's privacy policy, set every changing tool to "needs approval", block the name, address and category tools, and start read-only.
- Wrong holiday hours lose bookings in the busiest weeks. Set them all in one request.
- Add a booking link and list every service, so a searcher can book without calling.
- Once a month, compare calls and direction requests with the same month last year.

Example prompt: "Read only. List my unanswered reviews, my hours for the next 30 days, and whether I have a booking link. Then show calls and direction requests for the last three months. Suggest changes, but make none."
