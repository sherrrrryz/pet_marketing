---
title: CallRail MCP server (CallRail) and community callrail-mcp
domain: skills
type: analytics-and-reporting
angle: callrail--mcp
skill_name: CallRail MCP (official, hosted); callrail-mcp (community, pghdma)
publisher: CallRail; Steve Japalucci / pghdma (community server)
source_url: https://apidocs.callrail.com/
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, any-mcp-client]
requires: [CallRail account with tracking numbers; OAuth sign-in (official) or API v3 key (community)]
licence: proprietary (official); MIT (community)
cost: "needs paid CallRail: Lead Tracking $50/month (5 local numbers, 250 minutes, 25 texts) up to $195 for Lead Conversion Complete, plus usage; no extra charge stated for the connector"
maintenance: "official: documented in CallRail API docs, read 2026-12-24; community pghdma/callrail-mcp: 2 stars, last push 2026-12-22"
verification: read-readme
jobs: [report-results, convert-leads, run-ads]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--attribution.md, windsor-ai--claude-plugin.md, ../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# CallRail MCP server (CallRail) and community callrail-mcp

## What it is

CallRail is a call-tracking service: it issues phone numbers per marketing source and records which source produced each call. Two MCP routes to its data were verified.

1. **Official hosted server.** CallRail's API documentation at [apidocs.callrail.com](https://apidocs.callrail.com/) has an "MCP Overview" section describing a server at `https://mcp.callrail.com/mcp`, an official connector in the Claude connector directory, and an app in the ChatGPT app directory.
2. **Community server.** [pghdma/callrail-mcp](https://github.com/pghdma/callrail-mcp), an open-source Python server by an agency owner, wrapping the CallRail REST API v3 with, per its description, 57 tools.

## What it does

Per CallRail's documentation, the official server lets the user ask about call data, analyse performance and trace lead journeys in plain language. The tool list is published:

- **Read:** calls, transcripts and transcript search, recordings, call summaries and trends by source, pages viewed before a call, text conversations, form submissions, a lead's full timeline, tags, trackers, companies and users.
- **Write:** `create_call` (dials a real customer), `send_text_message` (150 an hour, 1,000 a day, opt-out wording added if missing), `update_call`, `update_form_submission`, and creating, editing or deleting tags, trackers, companies and users.

Write tools run at once and some cannot be undone; they are labelled so the AI client can ask first. Nothing reads appointments.

The community README lists the questions its author asks: last week's calls grouped by source, every missed call this month, all activity for one phone number, a call transcript, why a call did not count as a Google Ads conversion, and billing breakdowns by client. It can also tag calls and provision tracking numbers, the latter behind an explicit billing confirmation.

## Trigger conditions

Not applicable; tool servers called when a question concerns phone calls, missed calls or call source.

## Inputs and outputs

Input: a plain-language question. Output: call lists, counts by source, transcripts where the plan includes them, summarised by the agent.

## Tools and connectors required

A CallRail account with tracking numbers already placed on the website, the Business Profile and ads. Official route: OAuth with the user's CallRail login, no API key, scoped to that user's permissions. Community route: an API key created by an account administrator, and a local Python install. Without a CallRail account there is no fallback; the nearest substitute is the call log exported from the phone system or the call counts in Google Business Profile insights.

## Method it encodes

None; it is a data connector. The official documentation's design points are permission scoping (the agent sees what the user sees) and a statement that the server proxies the API without storing call data beyond serving requests. The community server's notable opinion is cost safety: actions that incur CallRail charges require a confirmation parameter.

## Quality and depth

The official route is the lower-effort and lower-risk choice for an owner: no keys, directory install. The community server is richer for agencies (cross-client billing, conversion debugging) but is a two-star personal project, however actively pushed. The official documentation is thorough: every tool is named and described.

## Maintenance, licence and cost

Official: maintained by the vendor as part of the product. Community: MIT, pushed two days before observation. CallRail's [pricing page](https://www.callrail.com/pricing) lists Lead Tracking at $50 a month, Lead Tracking Complete $95, Lead Conversion $150 and Lead Conversion Complete $195, billed monthly, plus usage. Transcription allowances are listed under the Conversion plans; check before counting on transcripts. The page does not say which plans include the connector.

## Fit for a grooming business

Call tracking is the missing half of a groomer's attribution. Web analytics sees clicks; a large share of grooming bookings arrive by phone, and the booking software records them as "phone" with no source. A tracking number on the Business Profile, one on the website and one on ads turns "we got 140 calls" into "74 from the profile, 41 from ads, 25 from the site", and the missed-call list is a direct revenue recovery list.

The fit depends on already paying for call tracking. For a salon with a receptionist problem and paid ads, it is worth it. For a home-based solo groomer who books by text, it is not. Mobile groomers who answer while driving benefit most from the missed-call view. Be cautious with the write tools: an agent that can place calls and send texts on the business's behalf needs explicit rules, and text messaging to clients carries consent requirements that should be checked before any automation. Swapping the number on a Google Business Profile also affects listing consistency; the trade-offs belong to the `seo-and-local-seo/` category.

## How a groomer makes money with this

- Before switching on recording or transcripts, check your state or provincial rules and have every caller told at the start of the call. Connect with a CallRail user that can only view reports, if your plan allows it.
- Ask weekly for missed calls from first-time callers and call them back the same day. Each recovered caller is a potential recurring client, which is why missed calls are costed in [missed calls and speed to lead](../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md).
- Ask for calls by source by month and divide ad spend by first-time callers who booked; that is cost per booked new client with phone bookings included ([unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md)).
- Ask which hours produce the most unanswered calls and staff the phone, or an answering service, for those hours only.

Example prompt:

> Using CallRail, read only: for last month list first-time callers whose call was missed or under 20 seconds, with the tracking source and time of day. Then give me total first-time calls by source and the hours of the week when we miss the most. Do not place calls or send any texts.
