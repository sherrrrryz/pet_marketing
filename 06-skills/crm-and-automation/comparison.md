---
title: CRM and automation skills — comparison
domain: skills
type: crm-and-automation
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, ../_comparison-matrix.md, ../_gaps-and-opportunities.md, ../pet-specific/_overview.md, ../../01-marketing/retention-loyalty-memberships/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# CRM and automation skills — comparison

Two kinds of thing are compared here and they are kept apart: **connectors**, which can act on data, and **skills**, which are method only. Plugins that bundle both appear in the connector table with their skills named. "Setup difficulty" is rated for a non-technical owner: **easy** = add from a directory and sign in; **moderate** = several sign-ins plus choices or testing; **hard** = needs a builder (config files, API keys, hosting, or designing automations).

## 1a. Connectors and bundled plugins (can act on data)

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Setup difficulty | Local-business fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [Gmail / Calendar / Drive connectors + google-workspace skill](anthropic--google-workspace-skill-and-connectors.md) | Anthropic | connector + skill | Claude apps | email, calendar, files, Sheets editing | deep (file editing), none (marketing) | high on file safety | Google account | edited files, drafts, events | easy | 4 | free |
| [Zapier MCP + plugin](zapier--zapier-mcp-plugin.md) | Zapier | plugin | most MCP clients | actions in 10,000+ apps; builds Zaps | medium | high on onboarding conduct | Zapier account, per-app sign-in | live actions, deployed workflows | moderate | 4 | calls free until 2027-01-05, then plan tasks |
| [Zapier home-services appointment-reminders](zapier--home-services-appointment-reminders.md) | Zapier | plugin | Claude apps | day-before texts from a job schedule | shallow | medium | Zapier, field-service app, texting app | sent texts, daily workflow | moderate | 4 | plan tasks + texting fees |
| [HighLevel MCP](highlevel--highlevel-mcp-server.md) | HighLevel | connector | Claude, ChatGPT, Cursor, Codex | contacts, calendar, SMS, email, workflows, more | deep (717 actions) | none | HighLevel sub-account | executed operations, previews | easy to connect, moderate to use safely | 4 | HighLevel subscription |
| [Calendly MCP](calendly--calendly-mcp.md) | Calendly | connector | DCR-capable MCP clients | bookings, availability, links, no-shows, contacts | medium (55 tools) | none | Calendly account | lists, links, bookings | easy | 3 | Calendly plan |
| [Square bookings, Jobber, Cal.com](cluster--booking-and-field-service-connectors.md) | Square; Jobber; Cal.com | connectors | MCP clients | Square: whole API. Jobber: read-mostly. Cal.com: bookings | Square deep/raw; Jobber narrow; Cal.com medium | Jobber: drafts only | vendor account | raw API data, lists | Square moderate; Jobber easy; Cal.com hard | 3 | vendor plan |
| [HubSpot MCP + hubspot, import-contacts](hubspot--mcp-server-and-connector.md) | HubSpot | connector + skills | Claude, ChatGPT, Gemini, any OAuth MCP client | CRM records, activities, segments, email drafts | deep | medium | HubSpot account | tables, record links, import widget | easy to connect, moderate to model pets | 3 | free CRM tier works |
| [monday CRM plugin](monday--monday-crm-plugin.md) | monday.com | plugin (10 skills) | Claude Code, Cowork | boards, automations, sequences, reporting | deep | high, candid about limits | monday CRM | boards, docs, dashboards in monday | moderate | 3 | paid seats |
| [Airtable plugin](airtable--airtable-plugin.md) | Airtable | plugin (8 skills) | Claude Code, Codex, Cursor | bases, schema, records; ops scaffolds | deep on scoping | medium, asks scope first | Airtable account | a base with views | moderate | 3 | free tier exists |
| [Notion plugin](notion--notion-plugin.md) | Notion | plugin | Claude Code and apps | pages, databases, tracker design | medium | medium | Notion account | databases, pages | easy | 2 | free tier exists |
| [Make MCP](make--make-mcp-server.md) | Make | connector | Claude, ChatGPT | run prebuilt scenarios; manage account | medium | none | Make account + built scenarios | scenario outputs | easy to connect, hard to build scenarios | 3 | run tools on all plans |
| [n8n-mcp + n8n-skills](czlonkowski--n8n-mcp-and-n8n-skills.md) | czlonkowski | connector + 14 skills | Claude Code, Cursor, ChatGPT | build and repair n8n workflows | deep | high on build discipline | n8n instance + API key | n8n workflows | hard | 2 | free; hosting extra |
| [Composio, Activepieces, Pipedream, Zapier Agents](cluster--meta-connectors.md) | various | connectors / hosted agents | MCP clients | many apps via one connection | broad, shallow | none | platform account | actions | Activepieces easy; Composio, Pipedream hard | 2 | free tiers |
| [Pipedrive, Zoho, Keap](cluster--other-crm-connectors.md) | vendors | connectors | Claude, ChatGPT | pipeline CRM records | listing-level | none read | vendor account | records | easy | 2 | vendor plan |

## 1b. Skills (method only)

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Setup difficulty | Local-business fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|---|
| [reactivate](anthropic-small-business--reactivate.md) | Anthropic | skill (in plugin) | Cowork, Claude Code | win-back of quiet customers | medium, chained | very high | none required; export works | HTML cards with copy buttons | easy | 5 | free |
| [crm-autopilot](anthropic-small-business--crm-autopilot.md) | Anthropic | skill (in plugin) | Cowork, Claude Code | CRM upkeep; spreadsheet CRM | deep (6 references, 3 examples) | very high | none required; sheet works | HTML queue, diffs | easy | 4 | free |
| [build-connector](anthropic-small-business--build-connector.md) | Anthropic | skill (in plugin) | Cowork, Claude Code | reaching unsupported tools | medium | very high ("prefer the boring option") | Zapier for one path | a tested connection or export routine | moderate | 4 | free |
| [productivity: memory, tasks, start, update](cluster--anthropic-productivity-memory-and-tasks.md) | Anthropic | plugin (4 skills) | Cowork, Claude Code | owner's memory and to-dos | medium | medium | none | CLAUDE.md, memory files, TASKS.md, dashboard | easy | 3 | free |
| [churn-prevention (Haines)](cluster--saas-churn-and-customer-success-skills.md) | coreyhaines31 | skill-pack | cross-agent | cancel flows, save offers, dunning | deep | high | none | text plan | easy | 3 (memberships only) | free |
| [churn-prevention (Rezvani)](cluster--saas-churn-and-customer-success-skills.md) | alirezarezvani | skill-pack | cross-agent | same | medium | high | Python for calculator | text plan, calculator output | easy to moderate | 3 (memberships only) | free |
| [customer-success-manager](cluster--saas-churn-and-customer-success-skills.md) | alirezarezvani | skill-pack | cross-agent | B2B account health scoring | deep (scripts) | medium | Python, JSON input | scores as text or JSON | hard | 1 | free |
| [Sheet-to-SMS templates](cluster--sheet-to-sms-reminder-templates.md) | n8n and Zapier marketplace sellers | agent-template | n8n, Zapier | confirmations, reminders, reviews, no-show rebooking from a sheet | medium (17123); none (6491 is an empty outline) | low | Sheets, Twilio, Gmail | sent messages, updated rows | hard (n8n), moderate (Zapier) | 3 | $2 to $149 + fees |

## How they actually differ

**Scope.** The connectors divide by what they hold. HighLevel is the only one that holds the whole retention loop (contacts, calendar, two-way SMS, email, workflows) in one account. Calendly, Square and Jobber hold bookings. HubSpot, monday, Pipedrive and Zoho hold contacts and deals, with no native appointment or pet. Airtable, Notion and Google Sheets hold whatever the owner designs. Zapier, Make, n8n and the meta-connectors hold nothing; they move data between the others.

**Who can send a message.** This is the practical dividing line. Gmail can send email after approval (in Claude's Auto mode, possibly without it). HighLevel can send SMS and email immediately. Zapier, Make and n8n can send through a texting app. HubSpot's page lists marketing email drafts only. Jobber's connector cannot send anything. Calendly, Airtable and Notion do not message at all. A groomer whose clients respond to texts needs HighLevel, an automation platform with a texting app, or a human thumb.

**Who can run on a timer.** Zapier, Make, n8n, Activepieces, monday automations, Airtable automations and HighLevel workflows run without the owner present. Everything Anthropic-published here acts only when asked, unless something else schedules it.

**Depth and opinionatedness.** The Anthropic small-business skills are the most opinionated in the folder: fixed gates, things never to do, and a specific message structure for win-backs. monday's skills are the most candid about connector limits. Zapier's skills are opinionated about conduct with a non-technical user and silent on business method. The vendor connectors without skills (HighLevel, Calendly, Square, Make) carry no judgment at all, so results depend on the agent's instructions.

**Required tools.** Only four items work with nothing connected: `reactivate`, `crm-autopilot`, the productivity skills and the churn skills. Everything else needs an account somewhere.

**Output format.** Anthropic's small-business skills default to a styled HTML page with copy buttons. monday writes boards and docs back into monday. HubSpot returns compact tables and record links. The community churn skills return text plans.

**Generic versus local-business fit.** Two publishers wrote for owner-operators: Anthropic (`small-business`) and Zapier (`home-services`). Every other item assumes a sales team or a builder. None assumes a recurring appointment with a cycle length.

**Overlap and redundancy.**

- The two `churn-prevention` skills are near-duplicates: same modes, same five-stage flow, same reason-to-offer mapping. Haines's is longer, versioned and more careful about approved offers and cancellation law. Use that one.
- `crm-autopilot`, HubSpot's `hubspot` and `log-call` skills, monday's `log-activity` and `meeting-to-deal`, and Pipedrive's notes-to-records feature all do the same "log it for me" job. `crm-autopilot` is the only one that is CRM-neutral and has a no-CRM path.
- Zapier, Make, n8n, Activepieces, Pipedream and Composio overlap almost completely as "reach an app with no connector". They differ in who can set them up and what they cost at volume.
- Zapier's `appointment-reminders` and the n8n templates implement the same day-before reminder. The Zapier skill has better safety steps; the n8n template 17123 covers more message types but has no opt-out handling, and its win-back is only a no-show message.
- Airtable `sales-ops` and monday `workspace-builder` both scaffold a CRM from a description. monday builds into a product with automations and sequences attached; Airtable gives a freer schema with formula fields.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Find who is past their rebooking cycle | [crm-autopilot](anthropic-small-business--crm-autopilot.md) spreadsheet CRM on a Google Sheet via the [Google connectors](anthropic--google-workspace-skill-and-connectors.md) | [Airtable](airtable--airtable-plugin.md) with a next-due formula | Works from an export; no new subscription; Airtable is better once there are several pets per client |
| Win back lapsed clients | [reactivate](anthropic-small-business--reactivate.md) | [HighLevel MCP](highlevel--highlevel-mcp-server.md) draft workflow, if already on HighLevel | Per-customer rhythm, ranked by value, no-pitch first message, stop-on-complaint rule |
| Day-before reminders | The grooming software's own reminders | [Zapier appointment-reminders](zapier--home-services-appointment-reminders.md) pattern on a schedule sheet | Do not duplicate what the system of record already sends |
| Fill a cancelled slot from the waitlist | [Zapier MCP](zapier--zapier-mcp-plugin.md) on a waitlist sheet | [Calendly](calendly--calendly-mcp.md) single-use link, for Calendly users | Speed matters; a triggered automation beats a weekly routine |
| Birthday messages | [Google connectors](anthropic--google-workspace-skill-and-connectors.md) monthly draft batch | [Airtable](airtable--airtable-plugin.md) birthday view plus automation | Low volume, low urgency; drafts are enough |
| Connect grooming software that has no connector | [build-connector](anthropic-small-business--build-connector.md) | [Activepieces](cluster--meta-connectors.md) | Fixed order: directory, Zapier, export; refuses raw API builds |
| Reduce membership cancellations and failed cards | [churn-prevention (Haines)](cluster--saas-churn-and-customer-success-skills.md) | Rezvani's version | Better maintained; warns against unapproved offers |
| Track enquiries that have not booked | [crm-autopilot](anthropic-small-business--crm-autopilot.md) queue | [monday CRM](monday--monday-crm-plugin.md) | Four stages, next-step queue, drafted follow-ups |
| Email marketing with segments for a chain | [HubSpot MCP](hubspot--mcp-server-and-connector.md) | [HighLevel MCP](highlevel--highlevel-mcp-server.md) | Segments and email drafts; import skill handles the export |
| High-volume reminders at low cost (chain or agency) | [n8n-mcp + n8n-skills](czlonkowski--n8n-mcp-and-n8n-skills.md) | [Make MCP](make--make-mcp-server.md) | No per-task fee when self-hosted; needs a builder |
| Remember shop rules and keep growth to-dos alive | [productivity plugin](cluster--anthropic-productivity-memory-and-tasks.md) | [Notion](notion--notion-plugin.md) | Plain files, no account; decode-before-acting habit |
| Solo groomer on Square Appointments | [Square MCP](cluster--booking-and-field-service-connectors.md) read-only + `reactivate` | Export to sheet | Customers, bookings and spend in one place; changing bookings needs a paid Appointments plan ([details](../pet-specific/square--mcp-server.md)) |

## What is missing

1. **No official connector to grooming software in this layer.** Every routine here depends on an export or a third-party bridge such as [Cotlet](../pet-specific/cotlet--grooming-software-browser-mcp.md). No skill knows the export formats of MoeGo, Gingr, DaySmart Pet or others, or maps them to a standard client-pet-visit sheet. A "grooming export normalizer" skill would remove the largest setup barrier.
2. **No skill models a recurring-appointment business.** Nothing computes a per-pet cycle, a next-due date, a "past cycle" segment or a rebooking rate. `reactivate` describes per-customer rhythm in prose but ships no calculation; the CRM skills think in deals and stages.
3. **No pet as a first-class record.** Every CRM schema is contact-company-deal. One client with three dogs on different cycles has no home without custom design.
4. **No SMS-first retention skill with consent built in.** `reactivate` is email-first. No skill in this folder (only `send-sms` in email-and-sms) checks text consent, quiet hours, opt-out handling or sender registration before proposing a text, and the one reminder skill that texts (`appointment-reminders`) does not mention consent.
5. **No waitlist-fill skill.** Matching a cancelled slot to waitlisted clients by day, dog size and groomer, then offering it in order with a time limit, exists nowhere as a packaged skill.
6. **No rebook-at-checkout or standing-appointment skill.** The cheapest retention lever (booking the next visit before the client leaves) has no agent support: no end-of-day list of clients who left without a next booking.
7. **No reminder skill for drop-off businesses.** The only packaged one assumes a technician and an arrival window. Salons need drop-off windows, pre-groom instructions and confirm-or-release logic tied to a deposit policy.
8. **No birthday or milestone skill** (pet birthday, gotcha day, first-groom anniversary, puppy-to-adult transition).
9. **No membership-specific churn skill for service businesses.** The churn skills assume an in-app cancel page and software billing; a front-desk cancellation conversation and a pause-for-winter option have to be translated by hand.
10. **Nothing schedules the Anthropic skills.** `crm-autopilot` describes a standing sweep and `reactivate` a multi-week sequence, but both rely on the host to schedule them; a groomer has to remember to ask, or pair them with a scheduled task.
11. **Acuity, Housecall Pro and Keap have no official connectors**, and Jobber's is read-mostly, so popular non-grooming booking tools used by groomers still need a bridge.
12. **No duplicate-reminder guard.** No skill checks whether the system of record already sends a reminder before building another.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. **This week:** export clients and appointments to one sheet; ask an agent with the Google connectors for the past-cycle list. Leave out anyone without consent for the channel you use, anyone who opted out, open complaints and pets that have died. Send up to 20 nudges, each with an opt-out line. If 25% book at $75 a groom, that is about $375 in sales before groomer pay, and some would have booked anyway (illustrative arithmetic).
2. **This month:** run `reactivate` on the 15 highest-spending lapsed clients who agreed to messages on that channel, leaving out opt-outs, moved clients and pets that have died; then the next 15; phone anyone with a complaint on file.
3. **Next:** add a waitlist tab (with written text consent) and one Zap that drafts an offer, for you to send, when a cancellation is logged.
4. **Only then:** consider a second system. Choose Airtable if you want structure, HighLevel only if an agency already runs it for you, HubSpot only with thousands of contacts.
5. **Do not buy** a pipeline CRM, an n8n server or a $149 template before the weekly export routine has run for a month. The routine, not the tool, produces the rebookings.
