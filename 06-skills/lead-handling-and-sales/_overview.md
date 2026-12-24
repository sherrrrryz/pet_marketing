---
title: Lead handling and sales skills — overview
domain: skills
type: lead-handling-and-sales
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../crm-and-automation/, ../email-and-sms/, ../../05-lead-conversion/_taxonomy.md, ../../05-lead-conversion/general/speed-to-lead/_overview.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/general/objection-handling/_overview.md, ../../04-ai/no-code-workflows/missed-call-text-back.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Lead handling and sales skills — overview

## What this category covers

Packaged agent capabilities for the stretch between a new inquiry and a booked first appointment: responding to leads, qualifying them, quoting, handling objections, sales scripts and enablement, prospecting and outbound, and AI receptionist / voice-agent / chat-agent templates and connectors. CRM data plumbing and automation platforms belong to `../crm-and-automation/`; SMS and email marketing to `../email-and-sms/`; the knowledge these skills would apply is in `../../05-lead-conversion/`.

## Why it matters for grooming revenue

The grooming version of this job is narrow and repetitive: answer the phone, text, DM or web form fast; quote correctly from breed, size and coat condition; handle the price, wait-time and trust objections; take a deposit; book the first appointment. Every unanswered inquiry is a lost first visit and, usually, the recurring client behind it (the response-time and dollar cases are in `../../05-lead-conversion/general/speed-to-lead/_overview.md` and the `groomer-dollar-math` type in `../../05-lead-conversion/_taxonomy.md`). A groomer's hands are busy for most of the working day, which is exactly when leads arrive, so this is the job most worth handing to an agent.

## The landscape in a paragraph

Plenty of "sales" skills exist; almost none are for this job. Counting what was opened on 2026-12-24: Anthropic's `sales` plugin has 36 skills, its `customer-support` plugin 5, and its `small-business` plugin 8 sales-and-leads skills out of 44; Corey Haines' pack has 4 relevant skills; louisblythe's Sales-Skills has 122; seven B2B data vendors ship plugins in the official marketplace with well over 100 skills between them; and four voice-agent vendors (Synthflow, Vapi, Retell, ElevenLabs) plus Twilio publish skills or MCP servers. Nearly all of it assumes a salesperson selling to a company through a CRM, or a developer building telephony. **Skills that encode inbound, consumer, appointment-booking lead handling for a local service business can be counted on one hand:** Anthropic's `speed-to-lead` (email and forms only, worked examples in commercial HVAC), Boring Marketing's `speed-to-lead` (a call-log audit and text-back setup plan for home services), `service-enquiry-reply` from a community pack (a 110-word reply template skill for trades), a paid hair-salon receptionist designer whose text I could not read, and three unstarred receptionist-procedure repos. **None is written for pet grooming, none quotes from breed, size and coat condition, and none takes a booking deposit inside the conversation.** The parts that act without a human (voice agents, n8n templates, hosted agents) are separate products that need a prompt someone else has to write.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, how they differ, which to choose, what is missing |
| **Inbound lead response (local-service shaped)** | |
| [anthropic-small-business--speed-to-lead.md](anthropic-small-business--speed-to-lead.md) | First-party skill: sort inbound inquiries into four buckets, draft replies with real slots, owner approves |
| [boringmarketer--speed-to-lead.md](boringmarketer--speed-to-lead.md) | Call-log audit, leak ranking and missed-call text-back setup for local services |
| [mohitagw15856--service-enquiry-reply.md](mohitagw15856--service-enquiry-reply.md) | Short skill that writes the first reply, missed-call text, question bank and follow-up |
| [anthropic-small-business--lead-triage.md](anthropic-small-business--lead-triage.md) | Score and rank CRM leads; `call-list` wrapper blocks time to call the top five |
| [anthropic-small-business--proposal-builder.md](anthropic-small-business--proposal-builder.md) | Quote from your own price history; built for project proposals |
| [cluster--anthropic-customer-support-and-inbox.md](cluster--anthropic-customer-support-and-inbox.md) | Ticket triage, reply drafting, escalation, FAQ articles, refund replies, inbox sorting |
| **Scripts and enablement** | |
| [anthropic-sales--handle-objection.md](anthropic-sales--handle-objection.md) | Classify one live objection and answer it from your own evidence |
| [coreyhaines31--sales-enablement.md](coreyhaines31--sales-enablement.md) | Build objection tables, talk tracks and collateral |
| [louisblythe--sales-skills.md](louisblythe--sales-skills.md) | 122-skill B2B sales pack: LAER objection coaching and sales-bot design notes |
| [othmantmoulik--ai-setter.md](othmantmoulik--ai-setter.md) | Operating standard for DM / SMS appointment-setter bots |
| **Voice and chat agents (inbound conversation)** | |
| [synthflow--synthflow-plugin.md](synthflow--synthflow-plugin.md) | Official marketplace plugin: review calls, audit prompts, change a live voice agent safely |
| [vapi--vapi-skills.md](vapi--vapi-skills.md) | Vendor skill pack and MCP server for building and testing phone agents |
| [twilio--twilio-developer-kit.md](twilio--twilio-developer-kit.md) | Developer skills for ConversationRelay voice agents, messaging webhooks and compliance |
| [cluster--retell-and-elevenlabs-voice-agent-servers.md](cluster--retell-and-elevenlabs-voice-agent-servers.md) | Retell's API-proxy MCP server; ElevenLabs' agents skill and hosted MCP |
| [kissmyskills--ai-receptionist-hair-beauty-salons.md](kissmyskills--ai-receptionist-hair-beauty-salons.md) | Paid salon receptionist designer skill (listing only) |
| [cluster--community-receptionist-skills.md](cluster--community-receptionist-skills.md) | Three small repos of receptionist rules and one vendor connector |
| [cluster--automation-templates-missed-call-and-dm-booking.md](cluster--automation-templates-missed-call-and-dm-booking.md) | n8n and Zapier templates for missed-call text-back, DM replies and chat booking |
| [lindy--ai-receptionist.md](lindy--ai-receptionist.md) | Hosted receptionist role: answer, book, confirm, deposit invoice (listing only) |
| **B2B sales and outbound (low grooming fit)** | |
| [cluster--anthropic-sales-plugin-rep-skills.md](cluster--anthropic-sales-plugin-rep-skills.md) | lead-triage, route-lead, schedule-meeting, call-prep, draft-outreach, call-summary, pipeline-review, competitive-intelligence |
| [hubspot--hubspot-sales.md](hubspot--hubspot-sales.md) | HubSpot's rep-day plugin: log calls, follow up, daily brief |
| [coreyhaines31--revops.md](coreyhaines31--revops.md) | Lifecycle stages, scoring, routing and SLAs |
| [cluster--coreyhaines31-prospecting-and-cold-email.md](cluster--coreyhaines31-prospecting-and-cold-email.md) | List building and cold email; only useful for referral-partner outreach |
| [cluster--anthropic-small-business-pipeline.md](cluster--anthropic-small-business-pipeline.md) | grow-pipeline, lead-finder, outreach-composer: owner-facing list building and outreach; useful for referral partners only |
| [cluster--b2b-prospecting-data-plugins.md](cluster--b2b-prospecting-data-plugins.md) | Apollo, Clay, Lusha, ZoomInfo, Hunter, Leadfeeder, Vibe Prospecting |

## Choices made

- Anthropic's `small-business` plugin was not in the starting list; it was found while reading the knowledge-work-plugins repo and turned out to hold the most relevant first-party skills, so three of its skills have their own files and three outbound ones (`grow-pipeline`, `lead-finder`, `outreach-composer`) share a cluster. `reactivate` and `crm-autopilot` are filed in `../crm-and-automation/`.
- Vendor connectors are filed here only where the product *is* the lead conversation (voice and chat agents). Twilio's SMS-marketing use and Zapier / n8n as platforms are other categories' to catalog.
- Star counts, versions and dates are as observed on 2026-12-24. Vendor prices were not researched.

## Checked and dropped

- `apollo-skills` (official marketplace): Apollo GraphQL developer tooling, not Apollo.io sales. Irrelevant.
- `intercom` (official marketplace; `intercom/claude-plugin-external`, MIT, last push 2026-10-27): four skills for analyzing existing Intercom conversations and installing the Messenger in a web app. A developer and support-analytics tool for companies already on Intercom; no lead-handling method. No file.
- `vibe-prospecting`: marketplace entry read, but the source repo returned 404; kept only as a listing-only row in the B2B data cluster.
- alirezarezvani/claude-skills (31.6k stars, MIT): `sales-engineer` (RFP analysis, proof-of-concept planning), `revenue-operations` (pipeline coverage, forecast accuracy), `deal-desk` (discount approvals), `support-ops` (SLA and staffing math from ticket exports). Frontmatter read; all SaaS-company tooling with no lead-conversation content. No file.
- Anthropic partner-built `apollo` and `common-room` plugins in knowledge-work-plugins: B2B duplicates of the marketplace cluster. Not opened beyond the file list.
- HubSpot `HubSpot-Partner` plugin: agency book-of-business skills. Out of scope.
- Bland AI: no vendor MCP server found; two tiny community servers only. Dropped.
- Twilio ConversationRelay "receptionist templates": none found as a maintained package; `twilio-labs/call-gpt` (last push 2024-12-13) and `twilio-samples/speech-assistant-openai-realtime-api-node` (last push 2025-09-02) are ageing code samples.
- Lindy template URLs (`/templates/ai-receptionist`, `/templates/lead-qualifier`): both served a generic executive-assistant page. Only the `/hire/receptionist` role page could be read.
- Relevance AI: only use-case marketing pages surfaced in search ("qualify and book meetings", "MQL qualifier"), both B2B; no template page was opened or verified. Dropped.
- ManyChat / Chatfuel templates: search surfaced freelancer gigs and a third-party paid bundle (Chatimize), no first-party salon or booking template page. Not opened, not cataloged.
- Custom GPTs for sales scripts or objection handling: search returned blog posts and prompt libraries but no GPT Store listing I could open. None cataloged.
- n8n workflow 4083 (multi-channel AI sales agent): URL returned 404. Dropped.
- Seen in search, not opened, not cataloged: Agensi "AI phone receptionist designer" listings, an OpenClaw `ai-receptionist` skill tied to Solvea, a Tessl-listed `call-to-book` skill flagged as risky by the registry, streetai-aaas appointment templates on SkillsMP, `OmateLabs/speed-to-lead-agent`, Telnyx, Voiceflow and monday.com lead-qualifier templates, and the other six trades in the KissMySkills receptionist kit.
- Grooming-software AI receptionists (MoeGo and others) were not researched here; they belong to the `pet-specific` category in `../_taxonomy.md`.

## Related knowledge in the other domains

- Lead-to-booking method: `../../05-lead-conversion/_taxonomy.md`, especially [speed-to-lead](../../05-lead-conversion/general/speed-to-lead/_overview.md), [phone-call-handling](../../05-lead-conversion/general/phone-call-handling/_overview.md), [text-and-sms-conversion](../../05-lead-conversion/general/text-and-sms-conversion/_overview.md), [objection-handling](../../05-lead-conversion/general/objection-handling/_overview.md), [lead-qualification-and-bad-fit](../../05-lead-conversion/general/lead-qualification-and-bad-fit/_overview.md), [lead-tracking-crm-pipeline](../../05-lead-conversion/general/lead-tracking-crm-pipeline/_overview.md), [front-desk-training-and-accountability](../../05-lead-conversion/general/front-desk-training-and-accountability/_overview.md), [calling-texting-compliance](../../05-lead-conversion/general/calling-texting-compliance/_overview.md).
- Grooming specifics an agent would need: [grooming-intake-before-quoting](../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md), [breed-and-species-specific-leads](../../05-lead-conversion/pet-industry-specifics/breed-and-species-specific-leads/_overview.md), [grooming-booking-policies-at-first-contact](../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/_overview.md), [grooming-scripts-and-templates](../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md), [pet-owner-trust-and-safety-questions](../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/_overview.md), [grooming-software-lead-capture](../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/_overview.md).
- Building the automations: `../../04-ai/no-code-workflows/missed-call-text-back.md`, `../../04-ai/no-code-workflows/lead-form-to-booking.md`, `../../04-ai/_taxonomy.md`.
- Deposits and no-shows: `../../02-pet-grooming/no-shows-deposits/`. Booking funnel: `../../01-marketing/booking-funnel/`.

## How a groomer makes money with this

Set two rules in every script, skill and phone agent first. A pet that is hurt or ill is told to call a vet now, gets no booking, and a person is alerted. A person approves each quote and booking until the replies have been checked, and card details are never taken in a message. Have someone read any community skill, scripts included, before installing it.

1. Measure first: run a call-log audit ([Boring Marketing speed-to-lead](boringmarketer--speed-to-lead.md)) to learn how many callers never get a reply.
2. Fix the cheapest leak: switch on missed-call text-back (one text per call, your business name, an opt-out line, no offer), and use a reply skill ([service-enquiry-reply](mohitagw15856--service-enquiry-reply.md) or [Anthropic speed-to-lead](anthropic-small-business--speed-to-lead.md)) so every text, DM and form gets a correct, range-based answer with two slots within minutes.
3. Write one business sheet (intake questions, price ranges by size and coat, deposit, service area, declines) and reuse it in every skill and any AI receptionist.
4. Build the objection sheet once ([sales-enablement](coreyhaines31--sales-enablement.md)) and practice it weekly.
5. Only then consider a voice agent, and tell callers they are speaking to an AI and being recorded where your state requires it, and maintain it with evidence ([Synthflow](synthflow--synthflow-plugin.md), [Vapi](vapi--vapi-skills.md)).
6. Skip paid B2B prospecting tools unless you are selling to businesses. For referral partners, `lead-finder` and `outreach-composer` work from web research and drafts.
