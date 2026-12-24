---
title: reactivate (Anthropic small-business plugin)
domain: skills
type: crm-and-automation
angle: anthropic-small-business--reactivate
skill_name: reactivate
publisher: Anthropic (knowledge-work-plugins / small-business)
source_url: https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/reactivate/SKILL.md
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [one of CRM / payments (Square, Stripe, PayPal) / storefront / ledger connector, or an exported customer list; optional Gmail or Microsoft 365 to send]
licence: Apache-2.0
cost: free (plugin); needs a paid Claude plan
maintenance: "plugin v1.35.4; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [anthropic-small-business--crm-autopilot.md, anthropic-small-business--build-connector.md, cluster--saas-churn-and-customer-success-skills.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md, ../../01-marketing/retention-loyalty-memberships/_overview.md, ../../03-pet-marketing/reminders-email-sms-winback/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# reactivate (Anthropic small-business plugin)

## What it is

The win-back workflow in Anthropic's `small-business` plugin ([source](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/reactivate/SKILL.md)), written for owner-run businesses rather than software companies. The skill was read in full; it has no reference files of its own.

## What it does

Finds customers who have gone quiet, ranks them by past value, drafts a short win-back sequence for each, sends only what you approve and logs the result. It chains three sibling skills: `review-reputation` (who and why), `outreach-composer` (messages) and `crm-autopilot` (the log).

## Trigger conditions

Worries about customers drifting away: who has not been in lately, how to win back regulars, or one named client you have not heard from.

## Inputs and outputs

- **In:** purchase or visit history from a connected tool or an export, the offer you will honor, and optionally reviews and complaints that explain the silence.
- **Out:** a ranked list showing each customer's usual rhythm and current gap; three messages per customer on a page with copy buttons; and a recap of drafts, sends, replies and stops.

## Tools and connectors required

A customer database, a payment processor (Square, Stripe, PayPal), a store or accounting software supplies the history. Gmail or Microsoft 365 adds sending. Mailchimp can hold drafts but cannot send from here. With nothing connected, an exported customer list goes in and drafts come out for you to send. That makes it usable with grooming software that has no connector.

## Method it encodes

- **Quiet is relative to each customer.** The sibling skill sets the line: over twice their usual gap is quiet, over three times is gone.
- **Check the dates first.** If visit dates bunch on one or two days, they are import dates. This matters if you have switched booking software.
- **Rank by past value** and keep the list short; its example is fifteen names, not two hundred.
- **A bad review followed by silence is a phone call**, not an email.
- **Confirm the offer before writing.** "No offer, just a check-in" is a fine answer.
- **Three messages, at days 0, 10 and 28.** The first acknowledges the gap and asks what happened, with no pitch. The second says what is new. Only the third carries the offer and a deadline.
- **Any reply stops the sequence.** A complaint stops it at once and goes to the complaint skill.
- **Approvals:** the list first, then message one for each customer, then the send. Follow-ups need their own yes.

## Quality and depth

About 1,850 words, specific about what not to do. Weak points: it is email-first with no texting route, and it has no consent check, although its messaging sibling does stop when someone asks to be removed. Nothing calculates the gaps for you to verify, so spot-check a few. No scheduler sends message two; set a reminder. The `review-reputation` reference says to stop after one message, so decide which rule you want.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic, version 1.35.4 (2026-12-16). Free, but needs a [paid Claude plan](https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

Close to ideal. Grooming runs on 4-to-8-week cycles, so "past their own pattern" is the right test, though twice the usual gap is late for grooming; ask for 1.5 times. You supply an appointment export with client, pet, service, date and price. Ask for the pet's name in each message, and remove clients who moved or whose pet died. To text instead of email, shorten the drafts and send them through your own texting tool after checking consent under [TCPA rules](../../01-marketing/legal-compliance/tcpa-sms-and-calls.md). Multi-location owners should run it per shop.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Export 18 months of appointments as a CSV.
2. Run the skill. Strike anyone who opted out, has no consent for that channel (Canada requires it for email too), has moved or whose pet has died. Add your mailing address and a way to opt out, and choose the offer, such as a free nail trim with a full groom.
3. Contact the top 15 by past spend, and phone anyone with a complaint. Do the next 15 a few weeks later.
4. Book replies the same day, and log outcomes so the next run skips them.

Illustrative math: of 30 lapsed clients, 6 returning for a $75 groom every six weeks is roughly $3,900 a year in sales, before groomer pay (unsourced estimate; [revenue impact](../../01-marketing/lapsed-customer-reactivation/revenue-impact.md) has sourced ranges).

Example prompt: "Here is my appointment export. Who is past 1.5 times their own usual gap between grooms? Rank by last year's spend and show me the top 15, leaving out anyone marked opted out, open complaint, moved or pet deceased. After I confirm the list, draft win-backs that use the pet's name. The only offer I will honor is a free nail trim, in the last message only."
