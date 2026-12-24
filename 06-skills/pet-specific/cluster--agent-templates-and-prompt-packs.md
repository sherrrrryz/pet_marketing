---
title: Cluster - non-Claude equivalents for groomers (n8n templates, Jotform agent, custom GPTs, prompt guides)
domain: skills
type: pet-specific
angle: cluster--agent-templates-and-prompt-packs
skill_name: n8n 12746 "Send AI pet grooming reminders and follow-ups"; n8n 7554 "Automate pet grooming posts & bookings"; Jotform Pet Service Appointment Scheduler; Beginners in AI "AI for Dog Groomers"
publisher: hyrum-hurst (QuarterSmart); hyxcreation; Jotform; Beginners in AI
source_url: https://api.n8n.io/api/templates/workflows/12746
kind: agent-template
runs_on: [n8n, jotform, chatgpt, claude-ai]
requires: [n8n instance, Twilio, email, Google Sheets, Slack, OpenAI key for 12746; Telegram, Facebook Page, Google Calendar, Google Sheets for 7554; Jotform account]
licence: not stated
cost: free templates; usage costs for Twilio, model calls and hosting; Beginners in AI sells a $39 prompt library
maintenance: "n8n 12746 created 2026-01-16, 60 views; n8n 7554 created 2025-08-18, 1,287 views; Jotform template 4 clones (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the Jotform agent, seen as a page only"
jobs: [rebook-and-retain, fill-the-book, convert-leads, get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: retention
related: [comparison.md, cluster--ai-receptionists-for-pet-businesses.md, ../crm-and-automation/, ../../04-ai/no-code-workflows/rebooking-reminder.md, ../../04-ai/no-code-workflows/social-content-pipeline.md, ../../04-ai/no-code-workflows/setup-and-tools.md, ../../02-pet-grooming/no-shows-deposits/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - non-Claude equivalents for groomers

## What it is

Packaged grooming capabilities outside the skill format: workflow templates, a clonable chat and voice agent, custom GPTs and a prompt guide. For the two n8n templates I read the full workflow definition from the public template API; the Jotform agent and the guide were read as pages only. Nothing was imported or run.

## What it does

**n8n template 12746 - grooming reminders and follow-ups** (free, by an automation engineer at QuarterSmart). Per its description: sends personalised SMS and email reminders with grooming prep tips, tracks confirmations and replies in Google Sheets, posts the daily schedule to groomers in Slack, sends a thank-you or reschedule message after the appointment, and compiles a weekly engagement report. Built on GPT-4o mini, Twilio, email, Google Sheets and Slack. It reads appointments from a sheet, not from grooming software. **The workflow does not do what the description says, and should not be switched on as it stands:**

- The confirmation check runs straight after the reminder. Anyone not already marked "Yes" is emailed a "missed your appointment" message the day before the appointment.
- Nothing receives replies, so confirmations are never recorded.
- Confirmed clients get their thank-you on the morning of the appointment, probably before the groom.
- The "weekly" report runs with every daily run.
- There is a pet-type field but no breed, and no consent or opt-out step.

**n8n template 7554 - grooming posts and bookings by Telegram bot** (free). Two commands. `/post` takes the next unposted row from a Google Sheet, has a vision model write a caption for the pet photo, publishes to a Facebook Page at once, with no approval step, and marks the row done; it can also run on a schedule. `/book` collects pet name, date and time, checks Google Calendar for a clash and writes the event; it answers the owner in Telegram, not the client. Default captions are in Tagalog and the time zone is +08:00, so both need changing. No size, breed or coat intake.

**Jotform "Pet Service Appointment Scheduler" agent template.** A clonable conversational agent that collects owner contact details, pet name, age and breed and service preference, and handles rescheduling and reminders. The page lists deployment as chatbot, voice or phone agent, SMS, WhatsApp, Instagram, Messenger and Gmail, tied to a Jotform appointment form. It names grooming salons as users. Pricing is Jotform's general plan pricing.

**Beginners in AI - "AI for Dog Groomers"** (published 13 May 2026). A how-to article, not a skill, as the brief anticipated. Seven paste-ready prompts: a voice set-up prompt, a three-message SMS set (confirmation, day-before reminder, no-show follow-up), a pickup text from dictated notes, a weekly five-post Instagram planner, a reply explaining a doodle groom price, and a public reply to a one-star review. It describes ten "plays" as Claude Skills without publishing skill files, and sells a $39 general prompt library, a $125 class and a $29 audit.

**Custom GPTs.** Web search surfaced one GPT Store listing, "Data Privacy for Pet Grooming Services", and directory mentions of a "Pet Grooming Guru" and "PetCare Guru". None was opened in ChatGPT, so none is catalogued. No groomer business-growth GPT with visible traction was found.

**Not found.** No grooming or veterinary template in Zapier's, Make's or Lindy's own galleries surfaced in search. Wonderchat's "Pet Grooming Booking AI Agent Template" page is a generic product landing page, not a template. Voiceflow's pet-groomer page returned "gone". A paid n8n "grooming booking recovery" template from Ciela redirected to another domain and was not read. cursor.directory, claude-plugins.dev and agentskill.sh returned no grooming results to a page fetch (their search may need a browser).

## Trigger conditions

Schedules and inbound messages (n8n); inbound chat or call (Jotform).

## Inputs and outputs

A Google Sheet of appointments or content in; texts, emails, posts, calendar events and a weekly report out.

## Tools and connectors required

See frontmatter. None reads from MoeGo, Gingr or any grooming system, so the sheet has to be kept in step with the real calendar by hand or by export.

## Method it encodes

Template 12746 aims at the standard reminder loop (remind with prep tips, capture confirmation, follow up after, report weekly) but wires the last three steps wrongly. The prompt guide encodes tone more than process. None encodes coat-type rebooking intervals, deposits or intake rules.

## Quality and depth

Sketches rather than finished tools, with low adoption (60 views for the reminder template). The double-entry problem is the real cost: a reminder workflow that runs off a stale sheet texts the wrong people.

## Maintenance, licence and cost

Templates are free; running costs are Twilio messages, model calls and n8n hosting.

## Fit for a grooming business

Medium. Best for a solo or home-based groomer who keeps the calendar in Google Calendar or a sheet anyway. A salon on grooming software already has reminders built in and gains mainly from the social-posting flow and the weekly report. Texting clients needs consent and opt-out handling: see `../../01-marketing/legal-compliance/_overview.md`.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Borrow the reminder template's idea, not its wiring: one reminder the day before, and a separate workflow after the visit that states the recommended return date with a booking link. The second is marketing: send it only to clients with a recorded written opt-in, with an opt-out line, and have a person clear the day's list first so nobody with an injury, a complaint or a STOP reply gets it. A better-built base is in [the reminder template cluster](../email-and-sms/cluster--n8n-zapier-appointment-reminder-templates.md).
- Use the photo-to-caption flow, with an approval step added, to post every finished groom you have a release for; consistency beats polish.
- Paste the guide's price-explanation and one-star-reply prompts into a saved project, and read every draft before posting. If a review mentions an injury or illness, post nothing until you have checked the facts and called your insurer.

Example prompt: "Write three texts in my voice: a booking confirmation with our late policy, a day-before reminder with prep tips for a nervous dog, and a no-show follow-up that offers one reschedule before the deposit is forfeited."
