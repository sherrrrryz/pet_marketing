---
title: Agent and workflow templates (n8n, Zapier, Lindy)
domain: skills
type: skill-ecosystems-and-collections
angle: cluster--agent-templates-n8n-zapier-lindy
skill_name: n8n workflow templates; Zapier agents / MCP; Lindy templates
publisher: n8n; Zapier; Lindy
source_url: https://n8n.io/workflows/categories/marketing/
kind: format
runs_on: [n8n, zapier, lindy]
requires: [an account on the platform; accounts for each connected app]
licence: proprietary platforms; n8n templates are community-contributed
cost: platform subscription; Lindy page advertises $50 in free credits
maintenance: "listing pages read 2026-12-24"
verification: listing-only
jobs: [convert-leads, rebook-and-retain, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [mcp--servers-and-connectors.md, comparison.md, ../crm-and-automation/, ../lead-handling-and-sales/, ../../04-ai/no-code-workflows/setup-and-tools.md, ../../04-ai/no-code-workflows/missed-call-text-back.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Agent and workflow templates (n8n, Zapier, Lindy)

## What it is

The non-skill way to package a capability: a pre-built automation you copy into a hosted platform. Three were opened for this file. Only listing pages were readable, so individual templates are not catalogued here; see `../crm-and-automation/` and `../lead-handling-and-sales/` for specific ones.

- **n8n**: the marketing category page read "Top 4,274 Marketing workflow automation templates" on 2026-12-24 ([n8n](https://n8n.io/workflows/categories/marketing/)). Templates come from community creators.
- **Lindy**: the templates page presents 17 role-style agents (receptionist, sales development rep, customer service rep, account manager, bookkeeper among them) and advertises $50 in free credits ([Lindy](https://www.lindy.ai/templates)).
- **Zapier**: the agents templates page did not return readable content. What was verified instead is Zapier's entry in the cached official Claude marketplace: a plugin, sourced from `zapier/zapier-mcp`, that exposes Zapier actions across 8,000+ apps to the assistant.

## What it does

Runs on a trigger without anyone opening a chat: a missed call, a new form fill, a finished appointment. That is the job skills cannot do alone.

## Trigger conditions

An event or a schedule, defined in the platform. This is the structural difference from a skill, which waits for a person (or a scheduled agent session) to ask.

## Inputs and outputs

Input: connected app accounts and the template's settings. Output: an action in another app (a text sent, a row added, a draft created).

## Tools and connectors required

Each template is only as good as its connectors. For a groomer the question is always whether the booking system has a trigger the platform can see. Where it does not, the workable triggers are the phone system, the web form, the payment processor and the calendar.

## Method it encodes

Templates encode a wiring diagram, not judgement. They are strong where the logic is fixed (after a paid appointment, wait two hours, send a review request) and weak where the right answer depends on context (how to reply to an upset owner). The sensible division of labour:

- Template or Zapier flow: detect the event, fetch the record, deliver the message.
- Skill: decide what to say and whether to say it.
- Human: approve anything that touches money or a complaint.

Anthropic's `small-business` plugin already follows that split: it includes a Zapier connector and its skills are written to pause before anything is sent.

## Quality and depth

Unvetted and highly variable. n8n shows "verified creators" but the page did not describe template review. Volume (thousands of marketing templates) is not coverage: nothing on the pages read was specific to grooming or to local service businesses.

## Maintenance, licence and cost

Platforms are commercial and maintained; individual templates may be abandoned. Per-task or per-credit pricing means a busy salon should estimate monthly volume before committing (unsourced estimate: a 300-appointment month with a reminder, a review request and a rebooking nudge each is about 900 automated actions).

## Fit for a grooming business

Good for the always-on jobs: missed-call text-back, review requests, rebooking reminders. Poor as a home for strategy or copy. Legal exposure is real for automated texts and calls; see `../../04-ai/risks-and-compliance/_overview.md` before turning on anything that messages clients.

## How a groomer makes money with this

1. Start with one event: appointment completed, then a review request in the same words to every opted-in client. Have a person clear the day's list first, so nothing goes out after an injury or complaint.
2. Add missed-call text-back next; a mobile groomer with hands in a tub loses the most calls.
3. Let a skill draft the message templates so the automated texts sound like you.

Example prompt: "Draft the three text messages for my Zapier rebooking flow: 5 weeks, 7 weeks and 10 weeks after the last groom. Under 160 characters each, with my booking link and an opt-out line. Also write the filter: only clients with a recorded written opt-in and no future booking; never anyone who replied STOP, has an open complaint, or whose pet has died."
