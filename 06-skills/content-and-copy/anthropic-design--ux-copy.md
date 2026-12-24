---
title: ux-copy (Anthropic design plugin)
domain: skills
type: content-and-copy
angle: anthropic-design--ux-copy
skill_name: ux-copy
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/ux-copy
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none]
licence: Apache-2.0
cost: free (needs a paid Claude plan)
maintenance: "installed v1.2.0; upstream repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--copywriting.md, cluster--cursor-copy-rules.md, comparison.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ux-copy (Anthropic design plugin)

## What it is

A short skill in Anthropic's `design` plugin (v1.2.0, installed locally; source at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/ux-copy)) for interface microcopy: buttons, error messages, empty states, confirmations, tooltips, loading and onboarding text.

## What it does

Writes or reviews the small pieces of text a person reads while trying to do something on a screen, and returns a recommendation with alternatives and reasoning.

## Trigger conditions

The `/ux-copy` command, or questions such as what a button should say, how to word a confirmation dialog, or a request to review an error message.

## Inputs and outputs

Wants four things: the screen or flow, what the user is trying to do and how they feel, the tone, and constraints such as character limits. Returns a fixed block: recommended copy per element, a table of three options with tone and best use, a rationale, and notes for translators.

## Tools and connectors required

None. If a knowledge base is connected it pulls the voice guide; if Figma is connected it looks at the screen for context and length limits.

## Method it encodes

- Five principles: clear, concise, consistent, useful, human.
- **Patterns.** CTAs start with a verb and name the outcome ("Create account", never "Submit"). Errors follow what happened, why, how to fix. Empty states follow what this is, why it is empty, how to start. Confirmations name the action and its consequence and label buttons with the action instead of OK and Cancel.
- **Tone by state.** Success may celebrate lightly, errors are empathetic and helpful, warnings are clear and actionable.
- It asks the writer to consider the reader's emotional state before choosing words, which is the part most generic copy skills skip.

## Quality and depth

Shallow (3.4 KB, one file). The patterns are correct and standard, the output format is tidy, and there is nothing else: no examples beyond one line each, no evals, no checks.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, free with a plugin-capable plan.

## Fit for a grooming business

Narrow but real. A groomer does not design software, yet the booking flow is full of microcopy the owner controls: the button label on the website and Google Business Profile, the text on the online booking form, deposit and cancellation notices at checkout, the confirmation message, the "no openings this week" empty state, the waitlist prompt, the intake-form field labels. Which of these a given booking tool lets the owner edit varies and needs checking in the tool's settings. The error-message structure also suits a declined-card or a missed-vaccination-record notice. Localization notes matter for salons serving Spanish-speaking clients. SMS and email bodies belong to the email-and-sms category.

## How a groomer makes money with this

- Replace "Submit" or "Contact us" with a specific action ("Book a groom", "Check Saturday openings"). Specific CTAs are standard conversion advice; see [website conversion](../../01-marketing/website-conversion-optimization/_overview.md).
- Rewrite the deposit notice so it explains what happens and why in one line at the moment of payment, which reduces abandoned bookings and later disputes.
- Turn the "fully booked" dead end into a waitlist capture: what this is, why it is empty, how to get the next cancellation.

Example prompt: "/ux-copy Online booking for a dog grooming salon. The client has just picked a time and now sees a $25 deposit request. They are a first-time client and a little wary. Friendly, plain tone, max 140 characters for the notice and 20 for the button. Give me three options."
