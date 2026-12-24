---
title: lead-triage and call-list (Anthropic Small Business plugin)
domain: skills
type: lead-handling-and-sales
angle: anthropic-small-business--lead-triage
skill_name: lead-triage (with its wrapper call-list)
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/lead-triage
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [HubSpot preferred; optional Google Calendar, mail, Apollo or Clay for enrichment; CSV or pasted list works]
licence: Apache-2.0
cost: free (Claude plan; HubSpot and enrichment credits are the user's own)
maintenance: "skill v0.1.1 inside plugin v1.35.4 (2026-12-16); repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-small-business--speed-to-lead.md, cluster--anthropic-sales-plugin-rep-skills.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/_overview.md, ../../05-lead-conversion/general/lead-sources-and-intent/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# lead-triage and call-list (Anthropic Small Business plugin)

## What it is

Two linked skills in Anthropic's `small-business` plugin. `lead-triage` scores the leads already sitting in a CRM and ranks who to call; `call-list` runs `lead-triage`, takes the top five, blocks calendar time and drafts follow-ups. Sources: [lead-triage/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/lead-triage/SKILL.md) (about 7.7k characters, three reference files, all read in full) and [call-list/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/call-list/SKILL.md) (about 5k characters).

## What it does

Pulls HubSpot contacts in the Lead or MQL lifecycle stage, scores each on four dimensions, returns a ranked list with a talking point per lead, renders it as an HTML board, and offers follow-up drafts and call slots.

## Trigger conditions

"Prioritize my leads", "who should I call first", score or rank leads, a pipeline question. A bare "pipeline" makes it ask whether the owner wants a stage overview or a call list. "Call list" or "who am I calling today" goes to the wrapper.

## Inputs and outputs

Inputs: HubSpot contact, company and note data, or a CSV / pasted list. Outputs: ranked list (all leads if ten or fewer, top five for 11–30, top eight above 30), a one-paragraph talking point each, optional email drafts, optional proposed 30-minute slots in the next two business days, an HTML triage board.

## Tools and connectors required

HubSpot is the tested path. Without it `lead-triage` continues on an export or rough list, but `call-list` says to stop, so with a sheet ask for `lead-triage`. Enrichment through Apollo or Clay is metered: the skill must state the row count and credit cost and get a yes first.

## Method it encodes

- **Four score dimensions:** engagement (email replies, opens and site visits in the last 30 days), company fit (industry and headcount), urgency (lead age plus words such as "ASAP" in notes), and points taken off for any contact in the last seven days, most in the first 24 hours.
- **Lead age favors waiting:** a lead 7 to 21 days old earns more points than one under a week old.
- **Honesty check on the ranking:** if top and bottom composite scores are within 10 points the CRM has no signal, and the skill must say so and order by plain CRM facts rather than present a fake ranking.
- **Approval gates:** never sends email, never creates events or changes lifecycle stage without the owner's yes, never includes existing customers.

## Quality and depth

Medium depth. It is a B2B scoring model at heart: company fit means nothing for a pet owner, and calls and texts earn no engagement points. The score is described as 0 to 100, but the listed points cannot add up to more than 75, and the worked example shows a 78. Use the order, not the number.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, marked version 0.1.1 (younger than `speed-to-lead`). Free. The scoring reference does not say which HubSpot plan its fields need.

## Fit for a grooming business

Marginal. A grooming inquiry is usually booked or lost within a day or two (unsourced estimate), so a scored backlog rarely exists, and the default scoring would rank yesterday's inquiry below last week's. The transferable pieces are the "call these five people today, here is what to say, here is when" routine and the refusal to rank when there is no signal. A groomer would redefine the dimensions: recency of inquiry, service value (large doodle versus nail trim), whether a quote was already sent, and source (referral beats cold ad lead). Useful mostly to salons and multi-location operators that already log inquiries in a CRM or sheet; a solo groomer does not need it.

## How a groomer makes money with this

1. Keep a simple unbooked-inquiries sheet (name, phone, pet, date, source, quoted price) as in `../../05-lead-conversion/general/lead-tracking-crm-pipeline/_overview.md`.
2. Once a day, hand the sheet to the skill and ask for the five worth a callback, with one line to open each call.
3. Block 20 minutes after the last dog to make those calls; unbooked quotes that get a second contact are the cheapest bookings available.

Example prompt: "Here is my sheet of people who asked about grooming in the last 14 days and didn't book. Ignore your usual scoring. Rank by how recently they asked, newest first, and how big the groom is, give me the top five to call today with one opening line each, and draft a short text for those who agreed to texts from us, with an opt-out line. Leave out anyone who said no or STOP, and list any sick or injured pet for me separately."
