---
title: google-workspace skill and the Gmail / Google Calendar / Drive connectors (Anthropic)
domain: skills
type: crm-and-automation
angle: anthropic--google-workspace-skill-and-connectors
skill_name: google-workspace
publisher: Anthropic
source_url: https://support.claude.com/en/articles/10166901-using-the-gmail-and-google-calendar-integrations
kind: claude-skill
runs_on: [claude-ai, cowork]
requires: [Google account; Google Drive, Docs, Sheets, Slides, Gmail and Calendar connectors]
licence: proprietary
cost: free with a Claude account and a Google account
maintenance: "built-in skill, read locally 2026-12-24; connector help page read 2026-12-24"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [anthropic-small-business--crm-autopilot.md, cluster--sheet-to-sms-reminder-templates.md, zapier--zapier-mcp-plugin.md, ../email-and-sms/_overview.md, ../../01-marketing/booking-funnel/reminders-and-confirmations.md, ../../03-pet-marketing/reminders-email-sms-winback/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# google-workspace skill and the Gmail / Google Calendar / Drive connectors (Anthropic)

## What it is

Two things that work together. The **connectors** are Anthropic's first-party links from Claude to Gmail, Google Calendar and Google Drive (plus Docs, Sheets and Slides editors); they can act on data. The **`google-workspace` skill** is a built-in Anthropic skill, read in full on this machine, that teaches the agent how to use those connectors without damaging the owner's files; it is method only. For a groomer with no CRM, a Google Sheet plus Gmail plus Calendar is the cheapest working stack there is.

## What it does

Per [Anthropic's help page](https://support.claude.com/en/articles/10166901-using-the-gmail-and-google-calendar-integrations):

- **Gmail:** search and read mail, draft, send, reply, forward, manage labels. Each send, reply or forward asks for approval, except in Auto mode, where it can go out without asking.
- **Calendar:** view events, create, update and delete them, find shared free time, manage attendees, answer invitations, set up recurring events. So Claude can change real appointments.
- **Drive:** search and read files, upload, create folders; share, move or trash only files Claude created. The help page does not mention Google Forms.

The skill adds rules for creating and editing Docs, Sheets and Slides, with a reference file and a helper script per app.

## Trigger conditions

The skill loads before the first Drive, Docs, Sheets or Slides call whenever the task creates or changes a Google file, or the owner gives a Google link and asks for a change. It explicitly does not load for read-only questions or for Office and PDF files.

## Inputs and outputs

- **In:** a file name or link, or a request such as "add a column for last groom date".
- **Out:** the same file, edited in place, with the link unchanged; or a new Sheet, Doc or deck; Gmail drafts; calendar events.

## Tools and connectors required

All of the above connectors. The skill is blunt about the failure mode: Drive can create a file but cannot edit one, so without the Sheets connector every "change" becomes a second file. In that case the skill tells the agent to stop and ask the owner to switch the connector on.

## Method it encodes

- **A change goes in the same file.** Never recreate a file to avoid an edit.
- **Read before writing, and verify after.** Re-read the file after each edit; an accepted call is not proof.
- **One batch per step**, since batches apply all-or-nothing.
- **Sheets parses input like the app does**, so text can silently become a number or a date. The Sheets reference says to store IDs, ZIP codes and other number-like text with a leading apostrophe.
- **Never trash what the owner did not ask to delete**; Drive cannot restore.
- **Drive may refuse changes to files it did not create**, even ones the owner owns. Skip, carry on, and report which files were refused.
- **Say what the connectors cannot do**: Claude cannot see the owner's screen or selection, images need a public URL, uploads of large files often fail.

## Quality and depth

About 3,000 words in the main file, four reference files (Docs, Sheets, Slides, charts; roughly 24,000 words together), four Python helper scripts and a failure table. It is engineering guidance, not marketing knowledge. It contains nothing about what a client sheet should hold or what a reminder should say.

## Maintenance, licence and cost

First-party and bundled with Claude; no separate licence or price. The connectors are available to all Claude users according to the help page; Team and Enterprise owners can switch them off or decide whether actions may run without asking. Rate limits follow Google's quotas.

## Fit for a grooming business

High for the solo and small-salon owner who already lives in Gmail and Google Calendar. Three honest limits. First, there is no SMS: Gmail reaches email only, and groomers' clients answer texts. Second, nothing runs on a timer here; Claude acts when asked, unless a scheduled task or a separate automation tool calls it. Third, Google Calendar is not a booking system: no deposits, no client self-booking, no pet records. Third-party alternatives exist (`taylorwilsdon/google_workspace_mcp`, 3.7k stars, MIT, seen as repo metadata only and not read), but a non-technical owner should use the first-party connectors.

## How a groomer makes money with this

1. Keep one client sheet: client, pet, phone, email, last groom date, cycle in weeks, next booking, birthday, email consent, written marketing-text consent, and do not contact (STOP or unsubscribe, open complaint, pet has died). Keep Auto mode off so nothing is sent without your approval.
2. Weekly: "Who is past cycle with no next booking, has email consent and is not marked do not contact?" Have Claude draft a Gmail to each, in your voice, with the pet's name.
3. Monthly: draft birthday emails for next month's pets with a small add-on offer, using the same two checks. Marketing emails need your mailing address and a way to opt out.
4. When a slot opens, ask for the waitlist rows that match the day and draft the offer; text it yourself, only to clients with written consent, with an opt-out line.

Each recovered rebooking is one groom (say $75) that would otherwise slip a few weeks. The method for what to send is in [rebooking systems](../../01-marketing/retention-loyalty-memberships/rebooking-systems.md).

Example prompt: "Open my 'Clients' Google Sheet. List every pet whose last groom is more than its cycle plus one week ago and has no next booking. Leave out anyone without email consent or marked do not contact. Draft, but do not send, a short Gmail to each owner offering my two open slots on Thursday."
