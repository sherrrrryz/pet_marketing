---
title: email-sequence (Anthropic marketing plugin)
domain: skills
type: email-and-sms
angle: anthropic-marketing--email-sequence
skill_name: email-sequence
publisher: Anthropic (knowledge-work-plugins, `marketing` plugin 1.2.0)
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Klaviyo or HubSpot connector]
licence: Apache-2.0
cost: free
maintenance: "installed v1.2.0; repo anthropics/knowledge-work-plugins 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book, raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, coreyhaines31--emails.md, klaviyo--mcp-server.md, ../../01-marketing/email-sms-marketing/core-automated-flows.md, ../../01-marketing/lapsed-customer-reactivation/win-back-sequences.md, ../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# email-sequence (Anthropic marketing plugin)

## What it is

The email skill inside Anthropic's own `marketing` knowledge-work plugin, installed on this machine (v1.2.0) and published in [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins). A single `SKILL.md` of about 10.6 KB, no reference files, no scripts. It is invoked as `/email-sequence [sequence type]` or loads when the user asks for a drip, nurture, onboarding or win-back flow.

## What it does

Designs a multi-email sequence end to end: a strategy pass, full copy for every email, timing, branching, exit and suppression rules, a text flow diagram, A/B test ideas and a metrics list. It drafts; it never sends.

## Trigger conditions

Requests to create, design, build or draft an email sequence, drip campaign, nurture flow or onboarding series; the description also names re-engagement, win-back and product-launch flows.

## Inputs and outputs

Asks for sequence type (eight named types: onboarding, lead nurture, re-engagement, product launch, event follow-up, upgrade/upsell, win-back, educational drip), goal, audience, optional email count and cadence, brand voice, and any offers or links. Output is a fixed set of sections: overview table (number, subject, purpose, timing, CTA, condition), full drafts with 2–3 subject options and preview text each, an ASCII flow diagram, a branching-logic list, 2–3 A/B tests and a metrics plan, followed by a menu of follow-up offers.

## Tools and connectors required

None. The plugin's `CONNECTORS.md` maps the placeholder `~~email marketing` to Klaviyo (pre-configured in `.mcp.json` at `https://mcp.klaviyo.com/mcp`) with Mailchimp, Brevo and Customer.io as alternatives, and `~~marketing automation` to HubSpot. Even with those connected, the skill only tells the agent to *describe* how to build the flow in the platform and to use CRM lifecycle data for segmentation. With nothing connected it delivers copy-paste text plus a five-step generic set-up checklist.

## Method it encodes

Strategy before copy: define a narrative arc, map each email to a journey stage, decide how urgency escalates, and name the one action that means the recipient should exit. Each email gets one primary CTA, short paragraphs, subject lines under roughly 50 characters and non-repeating preview text. Flow control is explicit: engagement-based branches, exit on conversion, re-entry rules, and suppression if the person is in another sequence, has unsubscribed or contacted support in the last 48 hours. Each sequence type has a default skeleton (for example win-back as 3–5 emails over 30 days: check-in, what is new, offer, feedback request, goodbye). A benchmark table gives open, click, conversion and unsubscribe ranges for four sequence types, with no sources cited.

## Quality and depth

Medium depth, well structured, entirely generic. Strengths: the output contract is complete and predictable, and suppression/exit logic is treated as mandatory, which most hobby skills omit. Weaknesses: no SMS at all, no compliance content (no CAN-SPAM footer, consent or unsubscribe checks), no deliverability guidance, unsourced benchmarks, and a SaaS vocabulary (features, upgrade, trial). No evals or references ship with it.

## Maintenance, licence and cost

Anthropic-maintained, Apache-2.0, free. Version 1.2.0 installed; upstream repo pushed 2026-12-18.

## Fit for a grooming business

The skeleton transfers; the vocabulary does not. A groomer must re-map "onboarding" to a new-client welcome series, "win-back" to lapsed clients past their rebooking interval, and "upgrade/upsell" to add-ons or a membership. The agent has to be told the trigger is an appointment event, not a signup, and that open-rate branches are unreliable. It writes nothing for text messages, where most grooming reminders actually go. Suits any business type that already has an email tool; the home-based solo groomer gets the least from branching diagrams.

## How a groomer makes money with this

The skill checks nothing legal. Before loading any sequence into a sending tool, limit it to clients with email consent (required in Canada), add your mailing address and a working unsubscribe link, and leave out open complaints and clients whose pet has died.

- Generate a three-email new-client welcome series (what to expect, how to prep the dog, rebook at 4–6 weeks) and paste it into the ESP or grooming software once.
- Generate a lapsed-client win-back with an explicit exit when a booking is made, so nobody who has rebooked keeps getting "we miss you" mail.
- Use the overview table as the build sheet for whoever sets up the automation.

Example prompt: "/email-sequence win-back. Audience: dog owners whose last groom was 10+ weeks ago and who agreed to marketing email; leave out unsubscribes, open complaints and pets that have died. Goal: a booked appointment. Trigger is days since last visit, exit when they book. Three emails, plain friendly voice, one booking link, no discount until email three, my mailing address and an unsubscribe link in each."
