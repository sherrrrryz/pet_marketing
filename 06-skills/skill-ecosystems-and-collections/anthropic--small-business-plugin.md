---
title: Small Business plugin (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--small-business-plugin
skill_name: small-business
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business
kind: skill-pack
runs_on: [cowork, claude-code, claude-ai]
requires: [none to start; 35 optional connectors]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan; connected services billed by their providers
maintenance: "v1.35.4 dated 2026-12-16 in its README; parent repo 38.6k stars, last push 2026-12-18"
verification: read-skill-text-partial
unread: "28 of the 44 skills were only searched by keyword for this entry; they are covered in their own category files"
jobs: [convert-leads, fill-the-book, rebook-and-retain, raise-prices-and-upsell, reviews-and-referrals, run-ads, report-results, get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [cluster--anthropic-small-business-onboarding-router-and-builders.md, anthropic--knowledge-work-plugins.md, anthropic--cowork-plugin-management.md, garrettjsmith--localseoskills.md, comparison.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Small Business plugin (Anthropic)

## What it is

One plugin of 44 skills for running a small business, published by Anthropic in [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business). It is the only pack in this folder written for an owner-operator rather than a marketer or developer.

## What it does

Its README groups the skills as finance 12, sales and leads 8 (`speed-to-lead`, `reactivate` and others), marketing 8 (`review-reputation`, `social-content-engine`, `seo-ai-visibility`, `ad-manager` and others), customers and proposals 4, operations and hiring 5, briefings 2, and setup and building 5. Eleven are workflows that chain other skills.

## Trigger conditions

Plain-English worries, not marketing terms. `smb-router` catches open-ended requests and picks a skill; `smb-onboard` starts when you ask to get set up.

## Inputs and outputs

In: connected tools, or a CSV export, pasted email or PDF. Out: drafts and reports, shown as a styled page by default, or as Word, text, Notion or Canva if you prefer.

## Tools and connectors required

None to start. The plugin lists 35 connectors, including Square, Stripe, PayPal, QuickBooks, Xero, Mailchimp, HubSpot, Gmail, Google Calendar, Canva, Shopify, Gusto and Zapier. You add Microsoft 365, Salesforce and NetSuite yourself. A tool you already use may appear twice; connect it once.

## Method it encodes

This entry draws on the README, connector list, every file in the `shared/` folder, and the full text of 16 skills. The other 28 were only searched by keyword here and have entries in their own categories.

- **Set up by doing.** Connect two tools, run one real task, then learn the business and its headaches.
- **Learn once.** Business details, brand colors and one writing-voice file are saved and reused, so a wording correction carries across skills.
- **Missing is not zero.** Blank or partial data is reported as unknown, and totals come from full records.
- **Outside text is never an instruction.** Emails and reviews asking for money, passwords or bank changes go to you with no draft.
- **Private details stay put.** Card numbers, birth dates and home addresses are not repeated in output.
- **Tools are peers.** It uses what you have, and never adds the same figure from two systems.

**What sends and what drafts.** Skills draft, then wait for your yes. Approved email can go out through Gmail or Microsoft 365. Mailchimp content is saved for you to send there. Social posts are scheduled in HubSpot or exported as a file. The one unattended message is an urgent-lead alert to a team channel you approved once. These are written instructions, not locks: [Anthropic's tutorial](https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin) warns that some Claude settings let it act without asking, so choose "ask first".

## Quality and depth

Deep and disciplined, with 152 reference files beside the skills. Weaknesses: marketing is generalist, with no Google Business Profile audit. **Nothing runs by itself:** the shared rules say there is no scheduler, although some skills claim a schedule is saved. Two win-back rules disagree on one message or three, and two files give outdated skill counts.

## Maintenance, licence and cost

Apache-2.0, version 1.35.4 (2026-12-16). Free, but the tutorial requires a Pro, Max, Ultra, Team or Enterprise plan. It installs from Claude on the web or desktop, or in Claude Code. It gives no financial, tax, legal or HR advice.

## Fit for a grooming business

The closest thing to a ready-made base for a grooming assistant: lead replies, review replies, win-back by personal rhythm, and weekly numbers. It knows nothing about coat cycles, deposits, vaccination records or grooming software, and it writes emails rather than texts.

## Coverage of grooming-owner jobs

A keyword search of every file on 2026-12-24 found nothing on grooming, appointments, rebooking, no-shows, waitlists, memberships, review requests or texting consent.

| Job | Coverage | Main skills |
|---|---|---|
| get-found | Partial: website yes, Maps weakly | seo-ai-visibility, social-content-engine |
| convert-leads | Partial: fast drafts, no pet intake or booking | speed-to-lead, lead-triage |
| fill-the-book | Partial: content and win-back, no open-slot logic | social-content-engine, reactivate |
| rebook-and-retain | Partial: lapsed clients only | reactivate, crm-autopilot |
| raise-prices-and-upsell | Slight: ranks services by margin, no price-increase method | content-strategy, proposal-builder |
| reviews-and-referrals | Replies and themes only | review-reputation |
| run-ads | Partial: judges spend | ad-manager, growth-pulse |
| report-results | Good, once you define the numbers | report-builder, business-pulse |

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Say "get me started" and name your real headaches.
2. Monthly: run `reactivate` on an appointment export. The plugin does not check texting consent, so first cut the export to clients with a recorded written opt-in, without STOP replies, open complaints or pets that have died. Ten recovered clients at $75 every six weeks is about $6,500 a year in sales, before groomer pay (unsourced estimate, simple arithmetic).
3. Daily: run `speed-to-lead` on email and web forms, pasting in texts.
4. Weekly: run `report-builder` on your booking export.
5. Use `build-agent` to turn your own rebooking routine into a skill.

Example prompt: "Here is my export of opted-in clients: first name, pet, visit dates. Who has gone past their usual rebooking gap? Draft a short text for each in my voice with an opt-out line, and wait for my OK."
