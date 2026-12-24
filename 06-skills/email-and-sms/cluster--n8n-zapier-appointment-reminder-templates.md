---
title: n8n and Zapier templates for appointment reminders, no-show recovery and rebooking texts
domain: skills
type: email-and-sms
angle: cluster--n8n-zapier-appointment-reminder-templates
skill_name: n8n workflow templates 6491, 19004, 20316; Zapier template "Send reminder SMS via Twilio for Google Calendar events one day in advance"
publisher: n8n community creators (Marth, Keith Uy, Luca); Zapier
source_url: https://n8n.io/workflows/19004
kind: agent-template
runs_on: [n8n, zapier]
requires: [Google Calendar, Twilio account with an SMS-capable number, Google Sheets or Airtable, Gmail; OpenAI key for template 20316]
licence: not stated
cost: 19004 free; 6491 $2; 20316 $49; Zapier template price not stated; plus n8n or Zapier plan and Twilio usage
maintenance: "n8n pages show last update 4 months ago (19004), 3 months ago (20316), 10 months ago (6491) as of 2026-12-24"
verification: read-skill-text-partial
unread: "the Zapier template, seen as a listing only"
jobs: [rebook-and-retain, fill-the-book, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based]
revenue_lever: retention
related: [comparison.md, twilio--twilio-developer-kit.md, coreyhaines31--sms.md, ../../02-pet-grooming/no-shows-deposits/reminder-cadence.md, ../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md, ../../04-ai/no-code-workflows/setup-and-tools.md, ../../01-marketing/legal-compliance/_overview.md, ../_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# n8n and Zapier templates for appointment reminders, no-show recovery and rebooking texts

## What it is

The non-Claude equivalent of a "reminder and rebooking skill": pre-built automation workflows that a groomer imports into n8n or switches on in Zapier. Four were opened on 2026-12-24. For the three n8n templates I read the full workflow definition from the public template API; the Zapier one was read as a listing only. Nothing was imported or run. General workflow-automation platforms and their MCP servers are owned by the crm-and-automation category (see `../_taxonomy.md`); these templates are filed here because their whole job is sending reminder and win-back messages.

| Template | Creator | Price | What it does |
|---|---|---|---|
| [n8n 19004, "Recover missed appointments with Google Calendar, Twilio, Gmail and Sheets"](https://n8n.io/workflows/19004) | Keith Uy | free | Hourly: finds calendar events from the last three hours carrying a marker word (for example "no-show"), skips ones already handled, texts a rebooking link if a phone number is in the event description, emails the same link, logs to a sheet |
| [n8n 6491, "Automated client journey appointment reminders & follow-ups with Twilio"](https://n8n.io/workflows/6491-automated-client-journey-appointment-reminders-and-follow-ups-with-twilio/) | Marth | $2 | **An empty outline.** All ten steps ship with no settings. Described as: new calendar event triggers a lookup in Sheets or Airtable; new clients get a welcome text, returning clients a reminder; after the appointment a thank-you with a review link; a weekly job texts an offer to clients who have not rebooked within a set period (example 30 days) |
| [n8n 20316, "Reduce appointment no-shows and refill slots with Google Calendar, Sheets, Twilio, Gmail and OpenAI"](https://n8n.io/workflows/20316) | Luca | $49 | Every 15 minutes: plans confirmations (a 48-hour ask and a 24-hour nudge), waitlist offers for freed slots, recall messages and staff reports; sends by SMS or email according to each client's channel and opt-out status; classifies replies with OpenAI and updates the calendar; routes unclear replies to the front desk |
| [Zapier, "Send reminder SMS via Twilio for Google Calendar events one day in advance"](https://zapier.com/templates/details/a0dafd82111c9da18c835e8ca8514cc6bc71c70cdf7ce91d9e4a2a4382f30520) | Zapier | not stated | Google Calendar, Formatter and Twilio; one text the day before. The page gives only a one-line summary |

## What it does

Between them: day-before reminders, confirmation requests, no-show recovery, post-visit review asks, lapsed-client offers and waitlist backfill.

## Trigger conditions

Not agent-triggered. They run on calendar events or schedules (hourly, every 15 minutes, weekly) once activated.

## Inputs and outputs

Inputs: appointments in Google Calendar, with the client's phone number in the event description or in a client sheet; message text placeholders to edit; a booking or review link. Outputs: texts and emails to clients and a log row per action.

## Tools and connectors required

Google and Twilio credentials in every case; Sheets or Airtable as the client list; Gmail for the email leg; OpenAI for reply classification in 20316 (Twilio is optional there if email-only). Without a registered Twilio number, US texts will not deliver.

## Method it encodes

- Calendar as the source of truth and a spreadsheet as the CRM.
- 6491 only sketches a chain (new or returning client, reminder, thank-you with review link, re-engagement offer). There is nothing configured to run.
- 20316 is the strongest by a distance. It logs the action before sending, tracks opt-outs per channel and honours STOP replies, sends only inside a window (8:00 to 20:00 by default), offers freed slots to a waitlist, and escalates uncertain replies to a person. It has a `recall_weeks` setting **per service**, so a bath and a full groom can have different rebooking intervals. It creates and deletes calendar events.
- 19004 de-duplicates so nobody gets two rebooking nudges. Its text has no opt-out line.

## Quality and depth

Uneven. 20316 is a real system with opt-out and sending hours, though it does not record how consent was given. 19004 is small and works for one job. 6491 calls itself AI-powered, has no AI step and is not usable as sold. Only 20316 supports an interval per service, and none stores one per pet. A weekly "offer" text to lapsed clients is marketing, which the reminder legs are not; the templates do not separate the two.

## Maintenance, licence and cost

Community-maintained; no licence stated on the pages; prices as in the table. Running costs are the automation platform plus per-message Twilio charges.

## Fit for a grooming business

Good as a starting point for a solo or small salon that books in Google Calendar rather than grooming software. A groomer already on MoeGo, Gingr or similar gets reminders natively and gains little. The pieces that are hard to get elsewhere are the no-show recovery text and the waitlist backfill. Required changes: per-dog rebooking intervals; a consent column that is actually checked, and opt-out handling in anything but 20316; registration of the sending number; plain-language message edits. Budget a few hours of set-up or a freelancer.

## How a groomer makes money with this

- **Do this first.** Have someone who knows n8n read every step before you connect accounts. Treat rebooking, waitlist, review and offer texts as marketing: add an "SMS marketing consent" column (written opt-in) and a "do not contact" column (STOP replies, open complaints or injuries, pets that have died), filter on both, and put an opt-out line in each message. See `../../01-marketing/legal-compliance/_overview.md`.
- Then test no-show recovery on your own number and turn it on: a rebooking link within hours of a missed appointment may recover some of that visit.
- Use the waitlist leg of 20316 to refill cancellations the same day, with a person approving calendar changes at first.
- Add a post-visit review ask, the same for every client who agreed to texts, with no reward. Hold automatic messages while an injury or complaint is being handled, but do not use complaints to decide who is ever asked for a review.

Example instruction to an agent or freelancer: "Import n8n template 19004. Change the marker word to NOSHOW, set the text to 'Hi {name}, we missed {pet} today at Bark Avenue. Rebook here: {link} Reply STOP to opt out', only text clients whose sheet row has marketing_text_ok = yes and do_not_contact blank, record STOP replies in the sheet, and never send outside 10am–7pm Central, Monday to Saturday. Leave it switched off until I have tested it."
