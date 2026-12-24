---
title: Gmail connector (Google, in the Claude connector directory)
domain: skills
type: email-and-sms
angle: google--gmail-connector
skill_name: Gmail connector
publisher: Google
source_url: https://claude.com/marketplace/connectors/gmail
kind: mcp-server
runs_on: [claude-ai, cowork, claude-code]
requires: [Google account sign-in]
licence: proprietary
cost: free with a Google account; Claude plan requirements not stated on the listing
maintenance: "listing marked 'Listed March 2026'; connected in this session (observed 2026-12-24)"
verification: read-readme
jobs: [convert-leads, rebook-and-retain, reviews-and-referrals]
grooming_fit: 3
applies_to: [home-based, mobile, salon]
revenue_lever: retention
related: [comparison.md, coreyhaines31--emails.md, mailchimp--mcp-server.md, ../_taxonomy.md, ../../01-marketing/email-sms-marketing/list-building-and-consent.md, ../../01-marketing/legal-compliance/_overview.md, ../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Gmail connector (Google, in the Claude connector directory)

## What it is

The Gmail connector in Claude's connector directory, shown as "Made by Google" on its [listing page](https://claude.com/marketplace/connectors/gmail). It is also connected in the session that wrote this file, where its tool names could be seen directly. Anthropic's `marketing` plugin leaves a `gmail` slot in its `.mcp.json` with an empty URL, to be filled by this connector. It is a one-to-one mailbox tool, not an email-marketing platform, and it has no skill text.

## What it does

Searches and reads mail and threads, creates and updates drafts, sends new messages, replies and forwards, manages labels and filters, and moves mail to trash or spam. The listing shows 29 tools.

## Trigger conditions

None of its own. An agent uses it when asked to find, summarize, draft or send email from the user's own mailbox.

## Inputs and outputs

Google sign-in. Outputs are message and thread contents, or confirmation that a draft was saved or a message sent.

## Tools and connectors required

Just the connector. Tool names seen on the listing and in this session include `search_threads`, `get_thread`, `get_message`, `create_draft`, `update_draft`, `list_drafts`, `send_message`, `reply`, `forward`, `create_label`, `label_thread`, `create_filter`, `trash_thread` and spam-marking tools.

## Method it encodes

None. The relevant facts for this category:

- **It can send**, not only draft. `send_message`, `reply` and `forward` are real sends from the owner's address; the only gate is the AI client's permission prompt. A cautious set-up has the agent stop at `create_draft`.
- **It is not a bulk sender.** There are no list, segment, unsubscribe, suppression or campaign-report tools. Using a personal mailbox to send promotions to hundreds of clients gives none of the unsubscribe handling, postal-address footer or authentication checks that the marketing skills in this folder require (see `kostja94--email-marketing.md`), and risks the account's standing with Google.
- **Reading the inbox is where the value is**: finding every enquiry that never got an answer, or every client who emailed about rescheduling.
- The `emails` skill in coreyhaines31/marketingskills carries a dated warning (checked 2026-12-06) that Google ends third-party "Send as" in personal Gmail in January 2027, which affects anyone sending salon mail from a non-Google address through personal Gmail. Verify against Google's own notice before acting.

## Quality and depth

A capable mailbox connector with a wide tool list. For marketing it is the wrong tool used often, because it is the one tool every solo groomer already has. Mail content read through it is untrusted input: an agent with send rights reading a malicious message is a known risk, so drafts-then-approve is the sensible mode.

## Maintenance, licence and cost

First-party from Google, listed since March 2026 according to the listing. Proprietary. Four of the 29 tools were not visible in the page excerpt read.

## Fit for a grooming business

Mixed. For the home-based or mobile groomer with 80–300 clients and no ESP, Gmail plus an agent covers the personal end of the job well: individual rebooking nudges, replies to price questions, a personal note after a first visit, a one-to-one price-increase letter to long-standing clients. That is closer to conversation than marketing, and overlaps with the lead-handling category (see `../_taxonomy.md`). It does not replace an ESP for newsletters or automated sequences, and it sends no texts.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Each Monday, have the agent search for unanswered enquiries from the past week and draft replies with the booking link. Any message about a sick, injured or painful pet, a complaint or an accident comes to you with no booking link. Unanswered leads are the cheapest revenue to recover.
- Draft (not send) individual rebook notes to the ten clients most overdue, using each dog's name and last service, for the owner to review and send. Skip anyone who asked not to be emailed, has an open complaint or whose pet has died. These are marketing: add a mailing address and a way to opt out, and in Canada write only with consent.
- Label and summarize review-related or complaint emails so you see them the same day. If a pet or person may be hurt, call your insurer before admitting fault or offering money.

Example prompt: "Search my Gmail for messages in the last 14 days that mention 'appointment', 'groom' or 'price' and that I haven't replied to. For each, create a draft reply in my usual tone with my booking link. If a message mentions illness, injury, pain, severe matting or a complaint, do not draft a booking reply; list it for me first. Do not send anything."
