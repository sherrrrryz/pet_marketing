---
title: Sheet-to-SMS appointment reminder templates (n8n and Zapier marketplaces)
domain: skills
type: crm-and-automation
angle: cluster--sheet-to-sms-reminder-templates
skill_name: n8n templates 17123 and 6491; Zapier template "Send text reminders … from Google Sheets … via Twilio"
publisher: Manik Chandra Dhor (youthfireit); Marth - Business Automation; Zapier
source_url: https://n8n.io/workflows/17123-send-appointment-confirmations-reminders-and-reviews-with-sheets-gmail-and-twilio/
kind: agent-template
runs_on: [n8n, zapier]
requires: [Google Sheets; Twilio for SMS; Gmail for email; Google Calendar for template 6491]
licence: not stated
cost: "n8n 17123: $149; n8n 6491: $2; Zapier template: price not stated; plus platform and Twilio fees"
maintenance: "17123 last updated about 5 months before 2026-12-24; 6491 about 10 months before"
verification: read-skill-text-partial
unread: "the Zapier template, seen as a listing only"
jobs: [rebook-and-retain, reviews-and-referrals, fill-the-book]
grooming_fit: 3
applies_to: [home-based, mobile, salon]
revenue_lever: retention
related: [czlonkowski--n8n-mcp-and-n8n-skills.md, zapier--zapier-mcp-plugin.md, zapier--home-services-appointment-reminders.md, anthropic--google-workspace-skill-and-connectors.md, ../email-and-sms/_overview.md, ../../01-marketing/booking-funnel/reminders-and-confirmations.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Sheet-to-SMS appointment reminder templates (n8n and Zapier marketplaces)

## What it is

The non-Claude equivalents in this category: ready-made automation templates that read appointments from a Google Sheet or calendar and send reminders and follow-ups. For the two n8n templates I read the workflow definition that n8n's public template API returns; the Zapier one was read as a listing only. Several similar n8n templates appeared in search and were not opened.

| Template | Platform | Price on listing | Trigger | Messages |
|---|---|---|---|---|
| [Send appointment confirmations, reminders and reviews with Sheets, Gmail & Twilio (17123)](https://n8n.io/workflows/17123-send-appointment-confirmations-reminders-and-reviews-with-sheets-gmail-and-twilio/) | n8n | $149 | every 3 hours or manual | confirmation, reminders 3 days and 1 day before, no-show rebooking message, review request |
| [Automated client journey appointment reminders & follow-ups with Twilio (6491)](https://n8n.io/workflows/6491-automated-client-journey-appointment-reminders-and-follow-ups-with-twilio/) | n8n | $2 | new Google Calendar event; weekly schedule for re-engagement | none configured: an empty outline of a welcome, reminder, thank-you and offer |
| [Send text reminders to clients about upcoming appointments from Google Sheets, and send SMS via Twilio](https://zapier.com/templates/details/594c3414ad9decb964732fb0ec97be1524272ec00c3cd08e8f4e47a980ce203c) | Zapier | not stated | not stated | SMS reminder |

## What it does

- **17123:** reads an "Appointments" sheet, checks each row's status and date in a set timezone, builds email or SMS from editable templates, sends by Gmail or Twilio according to a per-row channel column, writes back status and last-contacted date to prevent duplicates, emails the owner on failures, and sends a run summary (optionally to Slack). Its "win-back" is **only a message to no-shows**, not to lapsed clients. The default channel is email. Someone has to set each row's status by hand, because "completed" and "no-show" drive the messages.
- **6491:** all ten steps are empty, so the buyer gets a diagram. The listing describes this flow: on a new calendar event, looks the client up in a sheet or Airtable, sends a welcome to new clients or a reminder to returning ones, waits until after the appointment to send a thank-you with a review link, and weekly finds clients who have not rebooked within a set period (the listing's example is 30 days) and sends an offer.
- **Zapier template:** uses Google Sheets, Filter, Delay and Twilio; the listing gives no step detail.

## Trigger conditions

Not agent skills. They run on a schedule or app event once activated.

## Inputs and outputs

- **In (17123):** a sheet with columns such as AppointmentID, Name, Email, Phone, AppointmentDate, Status, Channel, LastContacted.
- **Out:** sent messages, updated rows, an owner digest.

## Tools and connectors required

An n8n instance or a Zapier account; Google Sheets and Gmail sign-ins; a Twilio account and number for SMS. Setup for 17123 is five steps of connecting credentials and filling a configuration node. No AI model is required.

## Method it encodes

17123 covers confirm, remind, ask for a review and rebook no-shows. It does not find clients past their cycle. Two good engineering habits are visible in 17123: a written-back "last contacted" field to stop duplicate sends, and owner alerts on failure. Reminder days, timezone and holding weekend messages are settings. The review message carries both a public review link and a private-feedback link; offer both to everyone, or drop the private one, so it does not become review gating.

## Quality and depth

17123 is a competent, conventional workflow; 6491 is not usable as sold. Neither has consent handling, opt-out processing or quiet hours, all of which a US business texting customers needs. For a stronger base see n8n 20316 in [the email-and-sms cluster](../email-and-sms/cluster--n8n-zapier-appointment-reminder-templates.md).

## Maintenance, licence and cost

Third-party sellers on n8n's marketplace; no licence stated; updated 5 and 10 months before observation. Running costs: n8n hosting or cloud plan, or Zapier tasks, plus Twilio per-message fees and US 10DLC registration (see [deliverability and 10DLC](../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md)).

## Fit for a grooming business

Medium. The shape is right: this is the "CSV export → sheet → automation" route for a groomer whose software has no open API. A weekly or nightly export of appointments into the sheet is all the template needs. What a groomer must add: pet name and service columns, a cycle-weeks column and a new step that finds pets past their cycle, a consent column, and opt-out handling. Check first that the grooming software is not already sending reminders. Buying a $149 template is not necessary: an agent with [n8n-skills](czlonkowski--n8n-mcp-and-n8n-skills.md) or the [Zapier plugin](zapier--zapier-mcp-plugin.md) can build the same flow from a description, and the listings serve as a specification.

## How a groomer makes money with this

1. Have someone who knows the tool read every step of a template before connecting accounts. Create the sheet with the columns above, plus written marketing-text consent and do not contact (STOP replies, open complaint or injury, pet has died), and paste in next week's appointments.
2. Start with one message type: the day-before reminder with "reply C to confirm".
3. Only once those two columns are filtered and STOP replies are recorded, add the next-morning review request (same wording for everyone, no reward), then the past-cycle nudge, each with an opt-out line. Hold automatic messages while an injury or complaint is being handled, but do not use complaints to decide who is ever asked for a review.
4. Read the owner digest daily for failures.

Reminders protect existing revenue (fewer no-shows); the review request and past-cycle nudge add to it. See [reminders and confirmations](../../01-marketing/booking-funnel/reminders-and-confirmations.md) for timing guidance.

Example prompt (to an agent with an automation connector): "Build what n8n template 17123 describes, for my sheet: every evening, text tomorrow's clients a reminder with the pet's name, mark the row as reminded, and email me anything that failed. Add a consent column and skip rows where it is not 'yes'. Add a do-not-contact column and skip those too. Leave it off until I have tested it on my own number."
