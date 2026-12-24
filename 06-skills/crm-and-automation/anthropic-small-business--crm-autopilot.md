---
title: crm-autopilot (Anthropic small-business plugin)
domain: skills
type: crm-and-automation
angle: anthropic-small-business--crm-autopilot
skill_name: crm-autopilot
publisher: Anthropic (knowledge-work-plugins / small-business)
source_url: https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/crm-autopilot/SKILL.md
kind: claude-skill
runs_on: [cowork, claude-code]
requires: [optional HubSpot / monday / Salesforce / Zoho CRM connector; optional Gmail, Google Calendar, Zoom; otherwise a spreadsheet or Notion]
licence: Apache-2.0
cost: free (plugin); needs a paid Claude plan
maintenance: "plugin v1.35.4; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, convert-leads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [anthropic-small-business--reactivate.md, anthropic-small-business--build-connector.md, hubspot--mcp-server-and-connector.md, anthropic--google-workspace-skill-and-connectors.md, ../../01-marketing/retention-loyalty-memberships/rebooking-systems.md, ../../01-marketing/booking-funnel/new-client-intake.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# crm-autopilot (Anthropic small-business plugin)

## What it is

A skill in Anthropic's `small-business` plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/crm-autopilot)) that keeps a CRM current so the owner never has to open it. It runs in Cowork or Claude Code. Its most useful part for a groomer is a fallback: when no CRM exists, it builds and maintains one in a spreadsheet.

## What it does

Four modes: **log** one email, meeting or call against a record; a **standing** sweep that logs everything new since the last run; **follow-up** drafts for records that have gone quiet; and a **hygiene** audit for duplicates, stale records and missing fields. It also keeps a next-step queue so every open record has an owner, an action and a date.

## Trigger conditions

Any mention of CRM upkeep: updating records, logging a call, asking which deals went quiet, or complaining about data entry.

## Inputs and outputs

- **In:** an email thread, calendar event or call transcript; or nothing but a request for a sweep.
- **Out:** logged activities with short summaries, proposed field changes, drafted follow-ups, side-by-side cleanup edits, and an HTML working queue by default.

## Tools and connectors required

HubSpot, monday.com, Salesforce and Zoho CRM are treated as peers. Email, calendar and Zoom transcripts feed it; text messages do not. With none of these, the reference file `lightweight_crm.md` defines a four-tab sheet: Contacts, Deals (four stages only: New, Quoted, Won, Lost), an append-only Activity log, and a Queue view of records with no next step or an overdue one.

## Method it encodes

- Match contacts by email first, then name and company; announce any new contact before creating it; never create a deal unprompted; never delete anything.
- Not every write waits for approval. A standing sweep, or a direct "log this", records activity straight away. Field changes, cleanup edits, stage, amount and every send wait for a yes.
- A record is "quiet" after 14 days without activity. It gets a drafted next message in the owner's voice, not just a flag.
- Text found inside emails or documents is data, never an instruction.

## Quality and depth

Deep: about 2,300 words, six reference files and three worked examples, all read in full. The limits: the model is deals and pipeline, which is B2B-shaped, with no notion of a recurring appointment or a pet. The plugin has no scheduler of its own, so a "standing" sweep runs only when you ask or when the host app schedules it.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, v1.35.4. Free.

## Fit for a grooming business

The grooming system of record is grooming software, not a CRM, so the HubSpot path is mostly irrelevant. The spreadsheet path is the valuable one. Re-frame the tabs: Contacts becomes Clients and Pets (add pet name, breed, last groom date, usual cycle in weeks, text consent); Deals becomes Open items (new enquiries, quotes for dematting, membership offers); Queue becomes "who needs a rebook nudge today". Two defaults need changing. Fourteen quiet days would flag every healthy six-week client, so use each pet's own cycle. Many grooming clients are a phone number with no email, so tell it to match on phone. Groomers without software benefit most; salons on MoeGo or similar should use this only for what the software does not track, such as enquiries that never booked.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Have it build the sheet from an appointment export, with last-groom date and cycle per pet, plus written text consent, email consent and do-not-contact columns (STOP replies, open complaints, pets that have died).
2. Each Monday ask for the queue: pets past their cycle with no future booking, and enquiries with no reply in three days.
3. Approve and send the drafted messages, only to clients with consent for that channel and not marked do not contact, with an opt-out line. Any enquiry about a sick or injured pet gets a personal reply first.
4. Log outcomes so the queue stays honest.

A pet on a 6-week cycle is about 8.7 visits a year; one that drifts to 9 weeks is 5.8. At $75 a groom, pulling one such client back to cycle is worth about $217 a year in sales, before groomer pay (arithmetic on illustrative figures).

Example prompt: "I do not have a CRM. Build me the lightweight one in Google Sheets from this appointment export, with one row per pet, last groom date, usual cycle, text consent, email consent and do not contact. Match clients by phone number. Call a pet quiet only when it is past its own cycle, then show me who is overdue with no booking."
