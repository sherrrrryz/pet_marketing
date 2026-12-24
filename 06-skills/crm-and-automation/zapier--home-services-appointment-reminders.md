---
title: appointment-reminders and home-services-setup (Zapier for Home Services)
domain: skills
type: crm-and-automation
angle: zapier--home-services-appointment-reminders
skill_name: appointment-reminders (plugin zapier-home-services)
publisher: Zapier
source_url: https://github.com/zapier/mcp/tree/main/plugins/zapier-home-services
kind: claude-plugin
runs_on: [claude-ai, cowork, claude-code]
requires: [Zapier account; a field-service app (Jobber, Housecall Pro, ServiceTitan, ServiceM8, Workiz); a texting app (Quo, RingCentral, Twilio)]
licence: MIT (plugin); proprietary service
cost: free plugin; Zapier plan tasks for standing automations; texting app fees
maintenance: "plugin v0.2.0; repo zapier/mcp 477 stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, reviews-and-referrals, convert-leads]
grooming_fit: 4
applies_to: [mobile, salon, home-based]
revenue_lever: capacity
related: [zapier--zapier-mcp-plugin.md, cluster--booking-and-field-service-connectors.md, cluster--sheet-to-sms-reminder-templates.md, ../pet-specific/_overview.md, ../../02-pet-grooming/no-shows-deposits/_overview.md, ../../01-marketing/booking-funnel/reminders-and-confirmations.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# appointment-reminders and home-services-setup (Zapier for Home Services)

## What it is

A vertical plugin from Zapier for plumbing, HVAC, roofing, electrical, cleaning and landscaping companies ([source](https://github.com/zapier/mcp/tree/main/plugins/zapier-home-services)). It contains six skills on top of the Zapier MCP server. Two are filed here: `appointment-reminders` and `home-services-setup`. The others (`new-lead-intake`, `estimate-follow-up`, `google-reviews`, `job-lookup`) belong to the lead-handling and reviews categories. It is the nearest thing found to a packaged "day-before reminder" skill for an appointment business; nothing equivalent exists for grooming software. The [pet-specific category](../pet-specific/_overview.md) may also reference it as a nearest substitute.

## What it does

`appointment-reminders` texts customers before a visit with the arrival window and the technician's name, either once for tomorrow's schedule or every evening as a standing Zapier workflow. `home-services-setup` connects the field-service app and one lead source, then shows one useful result from the owner's own data.

## Trigger conditions

Phrases such as "text tomorrow's customers", "send appointment reminders", "cut down no-shows", "every evening, send reminders for tomorrow's jobs". The setup skill fires on "I run a plumbing company", "what can you take off my plate", or when Zapier or the apps are not yet connected.

## Inputs and outputs

- **In:** tomorrow's jobs from the schedule (customer, phone, address, arrival window, technician); a send time; a sending number.
- **Out:** one message template, the recipient list with anyone lacking a mobile number flagged, a sent and skipped report; or a published daily workflow.

## Tools and connectors required

Zapier MCP plus a supported schedule source and a texting app. If Zapier is not signed in, the skill routes to setup first. The plugin README states it runs no code locally; details go to Zapier and on to the connected apps.

## Method it encodes

The skill is short (about 250 words) and procedural:

- **One-off run:** pull tomorrow's jobs, draft a single template, show template and recipients, send only after approval, report.
- **Standing run:** confirm send time, which jobs (tomorrow's, excluding cancelled), template and sending number; build a scheduled workflow; test it against tomorrow's real schedule without sending; publish only after approval; tell the owner how to pause it for holidays.
- **Use the arrival window from the schedule; never promise an exact time.**
- The template asks the customer to reply to confirm or call to reschedule.
- Setup asks three questions together (which app, where leads come from, how you text), enables the smallest useful set of actions, and never claims an app works with Zapier until a discovery call finds it.

## Quality and depth

Thin but correct. It has the right safety shape (preview, approve, test without sending, pause instructions) and no depth on timing, confirmation handling, no-show follow-up or consent. Version 0.2.0.

## Maintenance, licence and cost

MIT, maintained in the same repo as the main Zapier plugin. Free to install; the daily workflow consumes Zapier tasks and each text costs whatever the texting app charges.

## Fit for a grooming business

Mobile groomers are the closest match: they have routes, arrival windows and a named groomer, exactly the fields this skill uses. A few mobile groomers run on Jobber or Housecall Pro, in which case it works nearly as written. For everyone else the app list is wrong. What transfers is the pattern, and an agent with the base Zapier plugin can reproduce it against a grooming app's Zapier integration or a schedule sheet. Changes a groomer needs: the pet's name in the message, drop-off window instead of arrival window for salons, a pre-groom instruction line (for example about feeding or matting), and a two-step cadence. Most grooming software already sends reminders, so check before building a duplicate; double reminders annoy clients. Texting requires consent and a registered sending number; see [10DLC and deliverability](../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. If your booking system does not text reminders, build the evening run for tomorrow's appointments.
2. Add "Reply C to confirm"; anyone silent by 9 am gets a call, and the slot goes to the waitlist if they cancel.
3. Pause on holidays.

No-shows are pure lost capacity: at 2 a week and $80 each, halving them recovers about $4,000 a year in sales, before groomer pay (illustrative arithmetic; see [cost of no-shows](../../02-pet-grooming/no-shows-deposits/cost-of-no-shows-math.md)).

Example prompt: "Every evening at 6, text tomorrow's clients from my schedule sheet: pet name, drop-off window, and 'reply C to confirm'. Test it on tomorrow's list without sending and show me the messages first."
