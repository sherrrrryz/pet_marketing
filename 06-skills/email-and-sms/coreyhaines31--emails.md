---
title: emails (coreyhaines31/marketingskills)
domain: skills
type: email-and-sms
angle: coreyhaines31--emails
skill_name: emails
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/emails/SKILL.md
kind: skill-pack
runs_on: [claude-code, codex, cursor, any-agent-skills-client]
requires: [none; optional ESP MCP or the pack's CLI wrappers]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill version 2.2.4 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, coreyhaines31--sms.md, alirezarezvani--email-sequence.md, anthropic-marketing--email-sequence.md, ../../03-pet-marketing/price-increases-and-communication/announcement-templates.md, ../../01-marketing/email-sms-marketing/core-automated-flows.md, ../../01-marketing/lapsed-customer-reactivation/win-back-sequences.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# emails (coreyhaines31/marketingskills)

## What it is

The lifecycle-email skill in Corey Haines's `marketingskills` pack, the most-starred marketing skill pack found (68.2k stars on 2026-12-24). It is a `SKILL.md` plus four reference files (`sequence-templates.md`, `email-types.md`, `price-change-sequence.md`, `copy-guidelines.md`), all read in full; its test cases were not. Installed with `npx skills add` or as a Claude Code / Codex plugin. Its sibling `cold-email` covers unsolicited outreach.

## What it does

Plans, writes, audits and corrects automated email sequences for people who have opted in: welcome, nurture, onboarding, re-engagement, post-purchase, plus a three-email price-change notice for existing customers.

## Trigger conditions

Loads when the user wants to create or improve an automated sequence, or asks what to send, when, or whether a flow is working. Texts go to `sms`.

## Inputs and outputs

Reads a shared context file (`.agents/product-marketing.md`) first, including what was already tested, then asks for what is missing: sequence type, audience, trigger, goal. Output is a sequence header (trigger, goal, length, timing, exit conditions), a block per email, and a metrics plan.

## Tools and connectors required

None to draft. It points to guides for Customer.io, Mailchimp, Resend, Kit and others. The skill itself does not send.

## Method it encodes

- One job per email, value before the ask, fewer and more relevant emails, an obvious next step.
- Default shapes: welcome 5–7 emails over about two weeks; re-engagement 3–4 emails over two weeks, ending in stay or unsubscribe.
- Testimonials and numbers may only come from the user's own material; otherwise it leaves a marked placeholder.
- A ban list for machine-sounding writing, including fake reply subject lines.
- When correcting a draft, change only what is wrong and keep accurate details.
- The price-change file will not set prices or authorize sending. It confirms old price, new price and date, handles clients who keep the old rate, and writes heads-up, reminder and effective-date emails.
- A dated note warns that personal Gmail stops sending from outside addresses in January 2027. Check this if you send as your own domain from a free Gmail account.

## Which references help a groomer

- **Most useful:** `price-change-sequence.md`.
- **Useful:** `copy-guidelines.md`, and the welcome and re-engagement outlines in `sequence-templates.md`. These are bullet outlines, not finished emails.
- **Partly useful:** `email-types.md`, a checklist of 24 email types. Keep new customer, review request, referral, milestone, newsletter, seasonal and price update; the rest is trials, plan upgrades, usage reports and billing.

## Advice to override

- **Review requests.** `email-types.md` suggests asking only customers who gave a high score for a review and routing unhappy ones to private follow-up. Google prohibits selecting only happy customers. Ask everyone the same way; see [FTC reviews and endorsements](../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md).
- **Lapsed trigger.** Its 30–60 days of inactivity would catch clients on a normal six- to eight-week schedule. Trigger on being two or more weeks past the client's own usual interval.
- **Legal basics.** There is no consent check and no reminder to include a mailing address and unsubscribe link. See [can-spam.md](../../01-marketing/legal-compliance/can-spam.md) and [canada-casl.md](../../01-marketing/legal-compliance/canada-casl.md).
- **Discounts and deadlines.** The third re-engagement email is a limited-time incentive. Drop it, or use a deadline you will keep.

## Quality and depth

Deep and opinionated. The anti-fabrication rules and price-change logic are the most rigorous in this category. Weaknesses: examples assume software subscriptions, and there is no rebooking or appointment flow.

## Maintenance, licence and cost

MIT, free, very actively maintained (skill at v2.2.4).

## Fit for a grooming business

Strong with light adaptation. The welcome, re-engagement and price-change material maps to a new-client series, lapsed-client win-back and a price announcement. The first invoice at the new rate becomes your next appointment on or after the date.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Announce a price increase with the three-email structure, about four to six weeks ahead, and an old-rate grace period for standing-appointment clients.
- Build a 3–4 email lapsed-client flow, for clients who agreed to marketing email and leaving out open complaints and pets that have died, that ends by asking whether to keep them on the list.
- Write a new-client welcome that leads with coat-care advice before asking for the rebook.

Example prompt: "Use the emails skill. I'm raising full-groom prices by $8 on March 1. Clients on a 6-week standing schedule keep the old price through May. Write the heads-up, reminder and effective-date emails; link is my booking page; include my mailing address and an unsubscribe line; no invented testimonials."
