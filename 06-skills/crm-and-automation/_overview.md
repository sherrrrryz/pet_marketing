---
title: CRM and automation skills — overview
domain: skills
type: crm-and-automation
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, ../_taxonomy.md, ../pet-specific/_overview.md, ../email-and-sms/_overview.md, ../lead-handling-and-sales/_overview.md, ../ops-and-bookkeeping/_overview.md, ../../01-marketing/retention-loyalty-memberships/_overview.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md, ../../03-pet-marketing/reminders-email-sms-winback/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# CRM and automation skills — overview

## What this category covers

The generic customer-data and automation layer an AI agent can use on behalf of a groomer:

- **CRM connectors** (HubSpot, monday CRM, Airtable, Notion, HighLevel, Pipedrive, Zoho) and the skills shipped with them.
- **Workflow automation** (Zapier, Make, n8n, and the meta-connectors Composio, Activepieces, Pipedream).
- **Booking and calendar connectors** (Google Calendar and Gmail, Calendly, Square bookings, Jobber, Cal.com).
- **Retention, churn and win-back skills.**
- **Memory and task skills** that act as the owner's back office.

Not covered here: grooming software and its APIs ([pet-specific](../pet-specific/_overview.md)), email and SMS sending tools ([email-and-sms](../email-and-sms/_overview.md)), lead conversations and sales skills ([lead-handling-and-sales](../lead-handling-and-sales/_overview.md)), payments and bookkeeping ([ops-and-bookkeeping](../ops-and-bookkeeping/_overview.md)).

## Why it matters for grooming revenue

Grooming revenue is repeat revenue. The knowledge of what to do sits in [retention, loyalty and memberships](../../01-marketing/retention-loyalty-memberships/_overview.md) and [lapsed-customer reactivation](../../01-marketing/lapsed-customer-reactivation/_overview.md). This category is about whether an agent can actually *do* it: see who is overdue, send the nudge, refill the cancelled slot, and remember what happened. That requires access to client and appointment data, and most of that data lives in grooming software that has no agent connector. So the practical question for nearly every groomer is how to get a usable copy of the data in front of an agent.

## Connectors versus skills

The distinction runs through every file here:

- A **connector** (MCP server) can read or change real data: bookings, contacts, messages. It carries no judgment.
- A **skill** is method only: instructions for the agent. It can do nothing without data pasted in or a connector.
- A **plugin** usually bundles both.

## How a groomer without an open-API grooming system can still wire the four core routines

This recipe combines what the files in this folder verified. It assumes only that the grooming software can export clients and appointments as CSV (check yours in the pet-specific category).

**Step 1. Make one sheet the agent can read.** Export weekly (nightly if reminders depend on it) into a Google Sheet or Airtable base with one row per pet: client name, phone, email, text consent, pet name, birthday, last groom date, usual cycle in weeks, next booking date, 12-month spend, preferred days, plus a "do not contact" column for STOP replies, open complaints or injuries, clients who moved and pets that have died. Leave out card numbers and home addresses. Add a Waitlist tab: client, pet, size, days wanted, date added. [crm-autopilot](anthropic-small-business--crm-autopilot.md) will build a sheet like this; [build-connector](anthropic-small-business--build-connector.md) explains why a scheduled export is the reliable path.

**Step 2. Pick who sends.** Email: the Gmail connector. Text: your existing business texting app, or Twilio through Zapier, Make or n8n. Texting needs consent and sender registration ([TCPA](../../01-marketing/legal-compliance/tcpa-sms-and-calls.md), [10DLC](../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md)).

**Step 3. Wire the routines.** Every routine first drops rows marked "do not contact". Rebooking, win-back, birthday and open-slot messages are marketing: text only clients with a recorded written opt-in, include an opt-out line, and let a person approve each batch.

| Routine | Rule on the sheet | Who runs it | Files |
|---|---|---|---|
| Rebooking reminder | last groom + cycle weeks is within 7 days, and next booking is empty | Weekly, agent-drafted and owner-approved | [google-workspace](anthropic--google-workspace-skill-and-connectors.md), [zapier](zapier--zapier-mcp-plugin.md), [templates](cluster--sheet-to-sms-reminder-templates.md) |
| Day-before reminder | appointment date is tomorrow | Standing automation only, and only if the grooming software does not already send one | [appointment-reminders](zapier--home-services-appointment-reminders.md) |
| Lapsed-client win-back | more than cycle + 4 weeks since last groom, ranked by spend (our rule; the skill itself waits for over twice the usual gap) | Monthly, with the owner approving each list and message | [reactivate](anthropic-small-business--reactivate.md) |
| Waitlist fill | a cancellation row is added; match waitlist rows on day and size | On demand the moment a slot opens; the owner approves the offer | [zapier](zapier--zapier-mcp-plugin.md), [calendly](calendly--calendly-mcp.md) |
| Birthday message | pet birthday falls in the next 30 days | Monthly batch of drafts | [google-workspace](anthropic--google-workspace-skill-and-connectors.md), [airtable](airtable--airtable-plugin.md) |

**Step 4. Write results back.** Mark each row with what was sent and when, so the next run does not repeat it.

**Step 5. Keep the owner in the loop.** Every Anthropic and Zapier skill read here requires approval before a message is sent. Keep that rule.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, decision table and gaps |
| [anthropic-small-business--reactivate.md](anthropic-small-business--reactivate.md) | Win-back workflow for local businesses; works from an export |
| [anthropic-small-business--crm-autopilot.md](anthropic-small-business--crm-autopilot.md) | Keeps a CRM current; builds a spreadsheet CRM when none exists |
| [anthropic-small-business--build-connector.md](anthropic-small-business--build-connector.md) | How to reach a tool with no connector: directory, Zapier, export |
| [cluster--anthropic-productivity-memory-and-tasks.md](cluster--anthropic-productivity-memory-and-tasks.md) | Installed memory and task skills as the owner's back office |
| [anthropic--google-workspace-skill-and-connectors.md](anthropic--google-workspace-skill-and-connectors.md) | Gmail, Calendar, Drive connectors and the built-in editing skill |
| [hubspot--mcp-server-and-connector.md](hubspot--mcp-server-and-connector.md) | Official HubSpot MCP and its import and lookup skills |
| [monday--monday-crm-plugin.md](monday--monday-crm-plugin.md) | Ten monday CRM skills; builder, automations, sequences |
| [airtable--airtable-plugin.md](airtable--airtable-plugin.md) | Official Airtable MCP and ops skills; best step up from a sheet |
| [notion--notion-plugin.md](notion--notion-plugin.md) | Official Notion MCP and tracker designer; weak as a CRM |
| [highlevel--highlevel-mcp-server.md](highlevel--highlevel-mcp-server.md) | Official HighLevel MCP: contacts, calendar, SMS, workflows in one |
| [cluster--other-crm-connectors.md](cluster--other-crm-connectors.md) | Pipedrive, Zoho, Keap, Salesforce, Carta: status and why to skip |
| [zapier--zapier-mcp-plugin.md](zapier--zapier-mcp-plugin.md) | Zapier MCP and onboarding skills; the main bridge |
| [zapier--home-services-appointment-reminders.md](zapier--home-services-appointment-reminders.md) | Nearest packaged day-before reminder skill |
| [make--make-mcp-server.md](make--make-mcp-server.md) | Run prebuilt Make scenarios as agent tools |
| [czlonkowski--n8n-mcp-and-n8n-skills.md](czlonkowski--n8n-mcp-and-n8n-skills.md) | Build n8n workflows with an agent; for builders and chains |
| [cluster--meta-connectors.md](cluster--meta-connectors.md) | Composio, Activepieces, Pipedream, Zapier Agents |
| [calendly--calendly-mcp.md](calendly--calendly-mcp.md) | Official Calendly MCP: bookings, links, no-shows, contacts |
| [cluster--booking-and-field-service-connectors.md](cluster--booking-and-field-service-connectors.md) | Square bookings, Jobber, Cal.com; Acuity and Housecall Pro have none |
| [cluster--saas-churn-and-customer-success-skills.md](cluster--saas-churn-and-customer-success-skills.md) | Cancel-flow and dunning skills; useful for memberships only |
| [cluster--sheet-to-sms-reminder-templates.md](cluster--sheet-to-sms-reminder-templates.md) | n8n and Zapier templates as the non-Claude equivalent; one is solid but has no opt-out, one is empty |

## The landscape

Twenty skill files cover roughly 80 individual skills and servers, most of them inside vendor plugins. The field splits in three. **Vendor connectors** are plentiful and official: HubSpot, monday, Airtable, Notion, Zapier, Make, Calendly, Square, Jobber, Pipedrive, Zoho and HighLevel all run hosted MCP servers, and several ship their own skills. Dated launches seen were in 2026 (Pipedrive in June and Jobber in November per vendor pages; Calendly in March per a search result). **Retention method** is thin: the two big community packs (coreyhaines31/marketingskills at 68k stars, alirezarezvani/claude-skills at 32k) each carry a SaaS cancel-flow skill and little else on keeping customers. **Local-business workflows** come from two publishers only: Anthropic's `small-business` plugin (44 skills, including `reactivate` and `crm-autopilot`) and Zapier's vertical plugins (home services, real estate). Nothing in this category was written for grooming or for any recurring-appointment business with a pet or child as the subject. The most starred project, n8n-mcp (23k), is a builder's tool.

## Checked and dropped

- `carta-crm` (official marketplace): investor CRM, irrelevant. One line in the other-CRM cluster.
- `salesforce-development` (official marketplace): developer tooling. One line in the same cluster.
- `catalyst-by-zoho` (official marketplace): serverless developer platform, not Zoho CRM. One line.
- `integromat/make-mcp-server` (GitHub): returned 404 via the API; the hosted Make server replaced it.
- Acuity Scheduling, Housecall Pro, Keap: no official MCP server found; third-party servers seen in search results were not opened and are not cataloged individually.
- `calcom/cal-mcp`: exists but stale (last push 2025-05-22, no licence); kept as a table row only.
- `taylorwilsdon/google_workspace_mcp` and `googleworkspace/cli`: repos exist (metadata seen), not read; mentioned in passing only.
- Zapier Agents: page read; no template relevant to appointment businesses; row in the meta-connectors cluster.
- coreyhaines31 `marketing-loops` and `revops`: exist; owned by strategy-and-planning and lead-handling; linked, not cataloged.
- Anthropic `sales` plugin skills `customer-health`, `renewal-radar`, `crm-hygiene-check`; `customer-support` plugin; HubSpot-Partner plugin: seen in file listings, B2B account management, not read and not cataloged.
- Anthropic `small-business` skills `call-list`, `speed-to-lead`, `outreach-composer`, `review-reputation`: exist; belong to lead-handling and reviews categories.
- Zapier real-estate, sales and customer-support plugins: exist in the same repo; not relevant enough to read.

## Choices made

- HubSpot's sales skills were left to lead-handling-and-sales; only the connector, the router skill and `import-contacts` are here.
- Zapier's home-services `appointment-reminders` is filed here (booking automation) though the pet-specific category may cite it as a nearest substitute.
- `build-connector` is filed here, not under ecosystems, because it is the method for the export-to-sheet route.
- Links to sibling categories (`../pet-specific/`, `../lead-handling-and-sales/`, `../email-and-sms/`, `../ops-and-bookkeeping/`, `../skill-ecosystems-and-collections/`, `../strategy-and-planning/`) and to the root matrix and gaps files point at files other writers produce; several did not exist yet on 2026-12-24.
- Dollar figures in "How a groomer makes money" sections are illustrative arithmetic unless a source file is linked.

## Related knowledge in other domains

- [Retention, loyalty and memberships](../../01-marketing/retention-loyalty-memberships/_overview.md) and [rebooking systems](../../01-marketing/retention-loyalty-memberships/rebooking-systems.md)
- [Lapsed-customer reactivation](../../01-marketing/lapsed-customer-reactivation/_overview.md)
- [Reminders and confirmations](../../01-marketing/booking-funnel/reminders-and-confirmations.md) and [waitlist and gap filling](../../01-marketing/booking-funnel/waitlist-and-gap-filling.md)
- [Core automated email and SMS flows](../../01-marketing/email-sms-marketing/core-automated-flows.md)
- [No-shows and deposits](../../02-pet-grooming/no-shows-deposits/_overview.md) and [waitlists and fill-the-gaps](../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md)
- [Rebooking and retention for groomers](../../03-pet-marketing/rebooking-and-retention/_overview.md) and [reminders, email, SMS and win-back](../../03-pet-marketing/reminders-email-sms-winback/_overview.md)
- [AI domain taxonomy](../../04-ai/_taxonomy.md) and [lead conversion taxonomy](../../05-lead-conversion/_taxonomy.md)

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Get a weekly export of clients and appointments into one sheet. This is the single step that unlocks everything else.
2. Run the past-cycle list every Monday, take out everyone who has not opted in to marketing texts or is marked "do not contact", and send the nudges by hand from agent-drafted messages.
3. Run a win-back once a month with [reactivate](anthropic-small-business--reactivate.md): the top 15 opted-in clients by spend, then the next 15.
4. Keep a waitlist tab and offer every cancelled slot within minutes, one client at a time, to people who joined the list.
5. Automate only the day-before reminder, and only if your software does not already do it.
6. Add memberships later, and use the churn skills for cancellations and failed cards. Have the renewal terms checked locally, keep cancelling easy, and let a person approve any retry or fee.
