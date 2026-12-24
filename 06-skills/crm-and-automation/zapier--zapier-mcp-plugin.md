---
title: Zapier MCP server and plugin (Zapier)
domain: skills
type: crm-and-automation
angle: zapier--zapier-mcp-plugin
skill_name: zapier (skills zapier-quickstart, zapier-connect, zapier-detect-workflows, zapier-status)
publisher: Zapier
source_url: https://github.com/zapier/mcp/tree/main/plugins/zapier
kind: claude-plugin
runs_on: [claude-ai, cowork, claude-code, chatgpt, gemini-cli, cursor, codex, any-mcp-client]
requires: [Zapier account; each app signed in through Zapier]
licence: MIT (plugin); proprietary service
cost: "tool calls free until 2027-01-05 per the plugin manifest; some actions and all standing Zaps use Zapier plan tasks"
maintenance: "plugin v1.2.2; repo zapier/mcp 477 stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book, convert-leads, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [zapier--home-services-appointment-reminders.md, anthropic-small-business--build-connector.md, make--make-mcp-server.md, czlonkowski--n8n-mcp-and-n8n-skills.md, cluster--sheet-to-sms-reminder-templates.md, ../../01-marketing/booking-funnel/reminders-and-confirmations.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Zapier MCP server and plugin (Zapier)

## What it is

Zapier's hosted MCP server (`mcp.zapier.com`) exposes actions in more than 10,000 apps to an AI client, with Zapier holding the sign-ins ([docs](https://docs.zapier.com/mcp/home)). The official plugin, in the Claude Code marketplace and at [zapier/mcp](https://github.com/zapier/mcp), wraps it with four onboarding skills. The same repo carries vertical plugins for home services, real estate, sales and customer support. Note the marketplace entry points at `zapier/zapier-mcp`, which now resolves to `zapier/mcp`.

## What it does

Two different things, which owners tend to confuse:

- **On-demand actions.** Claude reads or writes in a connected app when asked: find a row, send a text through a texting app, add a calendar event.
- **Zap workflows.** A standing automation on Zapier that runs on a trigger or schedule without Claude. The client can build and deploy one from a description.

The skills: `zapier-quickstart` (first run), `zapier-connect` (fix connection and sign-in), `zapier-detect-workflows` (notice repeated work and offer to automate it), `zapier-status` (health check, audit for duplicates, troubleshooting).

## Trigger conditions

`zapier-connect` when no Zapier tools are present or a call returns an authentication error. `zapier-quickstart` for new users. `zapier-detect-workflows` when the owner repeats a request or describes a habit, a schedule or manual work; it stays silent on one-off requests.

## Inputs and outputs

- **In:** which apps the owner uses; a plain-language description of the job.
- **Out:** a live result from the owner's own apps, one approved write, and optionally a deployed Zap workflow or a saved skill.

## Tools and connectors required

A Zapier account and a sign-in per app. Clients must support MCP over Streamable HTTP. A server runs in agentic mode (the AI adds actions as needed) or managed mode (a fixed set the owner chose). Nothing works offline.

## Method it encodes

- **Value first.** With an app connected, read it before asking questions; with nothing connected, help pick two apps and show both sign-in links together.
- **Read, then one useful write the owner approves**, so the owner sees something real land before any offer to keep it running.
- **Evidence, not habit.** Propose automations from the stated goal or the live data, not from which apps happen to be connected.
- **Suggest a workflow once.** Count even a repeated read as a repeat; check for a matching app event before assuming only the owner can start it; "leave it manual" is a valid outcome.
- **Never ask for or paste a token or API key**; sign-in is always through the provider.
- Plain words, one question per message, no tool names in what the owner sees.

## Quality and depth

Carefully engineered for non-technical users; much of the text is about how clients render messages and how not to over-pitch. It contains no business knowledge of its own. Coverage depends entirely on which apps have a Zapier integration and what triggers each exposes.

## Maintenance, licence and cost

Plugin MIT, actively maintained. Pricing is in flux: the docs say tool calls are free for a limited time and the manifest gives 5 January 2027; actions with their own price and all Zaps draw on the Zapier plan's tasks. Recheck before budgeting.

## Fit for a grooming business

The most practical bridge between grooming software and an agent, on one condition: the grooming software must have a Zapier app with usable triggers (the [pet-specific category](../pet-specific/_overview.md) records which do). If it does, "new appointment", "appointment cancelled" and "new client" events can feed a sheet, a texting app and a review request. If it does not, Zapier still helps from a Google Sheet filled by exports. Setup is moderate: account creation and per-app sign-ins are easy; choosing triggers and testing a Zap needs patience. Costs scale with task volume, so a daily reminder Zap for 25 appointments can exceed a free plan quickly (check current plan limits).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Switch on only the actions you need, with delete and send set to ask first. Connect the grooming software (or the export sheet), a texting app and Google Business Profile.
2. Have Claude run each job once by hand and approve the result.
3. Before leaving any Zap running, make it check for a recorded written opt-in to marketing texts and a "do not contact" flag (STOP replies, open complaint or injury, pet has died), and include an opt-out line. Hold automatic messages while an injury or complaint is being handled, but do not use complaints to decide who is ever asked for a review.
4. Keep three Zaps: cancellation → text the first three waitlist matches; completed appointment → review request next morning, same wording for everyone; six weeks after last visit with no booking → nudge.
5. Run `zapier-status` monthly to find broken or duplicate Zaps.

A waitlist Zap that refills two cancellations a week at $80 is about $8,000 a year in sales, before groomer pay and Zapier costs (illustrative arithmetic).

Example prompt: "When a row in my 'Cancellations' sheet is added, find up to three people on the 'Waitlist' sheet who want that weekday, have text consent marked yes and are not marked do not contact, and draft a text offering the slot. Show me one run before you turn anything on."
