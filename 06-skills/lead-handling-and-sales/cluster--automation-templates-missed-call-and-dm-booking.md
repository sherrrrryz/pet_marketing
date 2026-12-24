---
title: Automation templates for missed-call text-back and DM / chat booking (n8n and Zapier)
domain: skills
type: lead-handling-and-sales
angle: cluster--automation-templates-missed-call-and-dm-booking
skill_name: n8n workflows 22664, 15103, 7783, 20386; Zapier template "Send follow up SMS after missed call with Twilio"
publisher: n8n community creators (Jessy Mariau, iamvaar, Aziz B, Eshal Naveed); Zapier
source_url: https://n8n.io/workflows/22664-text-back-missed-calls-and-answer-after-hours-sms-questions-with-twilio-openai-and-google-sheets/
kind: agent-template
runs_on: [n8n, zapier]
requires: [n8n (cloud or self-hosted) or Zapier; Twilio number; an LLM API key; Google Sheets or Calendar; for DMs a Meta app with WhatsApp Business and Instagram messaging permissions; GoHighLevel for workflow 15103]
licence: not stated (n8n template terms)
cost: "workflow 22664 is $19; 15103, 7783 and 20386 are free; plus n8n or Zapier plan, Twilio per-message fees and LLM usage"
maintenance: "per n8n pages on 2026-12-24: 22664 updated 3 days earlier; 7783 updated 24 days earlier; 20386 about 2 months earlier; 15103 about 8 months earlier"
verification: listing-only
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, boringmarketer--speed-to-lead.md, twilio--twilio-developer-kit.md, othmantmoulik--ai-setter.md, ../crm-and-automation/, ../../04-ai/no-code-workflows/missed-call-text-back.md, ../../04-ai/no-code-workflows/lead-form-to-booking.md, ../../05-lead-conversion/general/calling-texting-compliance/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Automation templates for missed-call text-back and DM / chat booking

## What it is

The non-Claude equivalent of a lead-handling skill: importable workflow templates. Four n8n templates and one Zapier template are cataloged from their public listing pages (opened through WebFetch; the workflow JSON itself was not downloaded, so this is `listing-only`). The automation platforms themselves belong to `../crm-and-automation/`.

| Template | Author | Price | What it does |
|---|---|---|---|
| [n8n 22664](https://n8n.io/workflows/22664-text-back-missed-calls-and-answer-after-hours-sms-questions-with-twilio-openai-and-google-sheets/) "Text back missed calls and answer after-hours SMS questions…" | Jessy Mariau | $19 | Missed call → hours check → text-back; after hours an LLM answers from a FAQ sheet only; captures leads and emails the owner |
| [n8n 15103](https://n8n.io/workflows/15103-recover-missed-calls-and-book-hvac-appointments-with-gohighlevel-twilio-gemini/) "Recover missed calls and book HVAC appointments…" | iamvaar | free | Missed call → CRM contact and opportunity → SMS → LLM judges the reply → sends scheduling link → marks booked |
| [n8n 7783](https://n8n.io/workflows/7783-ai-powered-salon-booking-with-gpt-google-calendar-and-email-confirmations/) "AI-powered salon booking with GPT, Google Calendar & email confirmations" | Aziz B | free | Web chat agent collects service, stylist, date and contact details, confirms, writes a calendar event, emails confirmation |
| [n8n 20386](https://n8n.io/workflows/20386-reply-to-whatsapp-and-instagram-booking-dms-using-openai-and-google-sheets/) "Reply to WhatsApp and Instagram booking DMs…" | Eshal Naveed | free | Meta webhooks → contact lookup → LLM intent and reply → lead capture, staff email, human handoff with a pause window |
| [Zapier](https://zapier.com/templates/details/0c5947e11b6b6cda505b649174751aa16e80edfe818e06146f3508067bf1fb48) "Send follow up SMS after missed call with Twilio" | Zapier | not stated | Twilio plus a filter step; the page gives no further detail |

## What it does

Together they cover the four mechanical pieces of the grooming lead job: text back a missed call, answer simple questions after hours, hold a booking conversation in web chat or DM, and write the appointment somewhere.

## Trigger conditions

Not agent-triggered: each runs on an event (Twilio call-status webhook, inbound SMS, Meta message webhook, web chat submission).

## Inputs and outputs

Inputs: the event plus business facts kept in a Google Sheet tab or pasted into the system prompt. Outputs: SMS or DM replies, sheet rows (leads, conversations), CRM records, calendar events, owner alerts.

## Tools and connectors required

See frontmatter. 22664 needs a six-tab Google Sheet; 15103 needs exact GoHighLevel pipeline, stage and custom-field names; 20386 needs a verified WhatsApp Business number and an Instagram business account on a Meta app.

## Method it encodes

- **22664 is the careful one:** replies are restricted to FAQ rows and validated (format, length, facts matched to the sheet); any failure, timeout or cap sends a fixed message and hands off; urgent leads alert immediately while others go in an overnight digest; STOP / START / HELP, repeat callers, withheld numbers and landlines are handled; the caller's phone number is not sent to the LLM; it starts in preview mode.
- **15103 is a pipeline:** three sub-workflows keyed to CRM stages (SMS sent, link sent, booked). Its reply check only accepts a plain yes, and it depends on a preview model.
- **7783** confirms a draft summary with the user before collecting contact details and booking.
- **20386** pauses the bot for a set number of hours once a human takes over, and its page warns that accuracy depends entirely on keeping the prompt current.

## Quality and depth

Uneven, as expected from a marketplace. 22664 shows production thinking; 15103 is a demo-grade chain; 7783 is a simple happy path with no availability check described; the Zapier page is a stub. None is tested against grooming.

## Maintenance, licence and cost

Individual creators, no guarantees. Running costs are the platform plan, Twilio messages and LLM calls.

## Fit for a grooming business

The right *shape* for the highest-value fix (missed-call text-back) and the only cataloged items that act without a human in the loop. For a groomer the honest ranking is: first use the missed-call auto-reply already in the phone system or grooming software; second, a hosted tool; third, these templates, which need someone comfortable with webhooks and API keys and willing to maintain them. 22664's FAQ-sheet design suits grooming well (hours, vaccines, service area, price ranges as rows). 7783 is salon-flavored but books into Google Calendar, not grooming software, and asks nothing about the pet. US texting still requires A2P 10DLC registration and consent rules: see `../../05-lead-conversion/general/calling-texting-compliance/_overview.md`.

## How a groomer makes money with this

1. Solo and home-based: skip the templates; switch on built-in missed-call text-back and follow `../../04-ai/no-code-workflows/missed-call-text-back.md`.
2. Before importing any template, have someone who knows n8n read every step and prompt; we saw only the listing pages. Any message about a sick, injured or painful pet must go to a person, with "call a vet now if it is urgent", never to a bot booking.
3. Salon with a tech-comfortable owner: 22664 with a FAQ tab of 30 grooming answers, in preview mode for a week, then live after hours only.
4. Instagram-heavy salons: 20386, tested on your own account first, with the handoff window set to cover your working day so staff replies are never talked over.

Example prompt (to an agent helping configure 22664): "Write the FAQ tab for my grooming salon as 30 rows of question and approved answer, covering hours, service area, vaccines, price ranges by weight, matting policy, deposit and how to book. Keep every answer under 240 characters and never state a single fixed price. Add a row that sends any sick, injured, painful or badly matted pet to me and to a vet, not to booking."
