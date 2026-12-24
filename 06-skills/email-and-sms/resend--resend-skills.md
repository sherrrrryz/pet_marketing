---
title: resend plugin: Resend skills and MCP server (Resend, official)
domain: skills
type: email-and-sms
angle: resend--resend-skills
skill_name: resend (plugin: resend, email-best-practices, react-email, resend-cli, agent-email-inbox + Resend MCP)
publisher: Resend
source_url: https://github.com/resend/resend-skills
kind: claude-plugin
runs_on: [claude-code, cursor, grok, codex, any-agent-skills-client, any-mcp-client]
requires: [Resend account with a verified sending domain; OAuth for the hosted MCP or RESEND_API_KEY for SDK/CLI use]
licence: MIT
cost: free skills; needs a Resend account (pricing not checked)
maintenance: "resend-skills 227 stars, last push 2026-12-23, plugin v1.0.5; resend-mcp 593 stars, last push 2026-12-23; listed in the official Claude Code marketplace (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 59 reference files"
jobs: [rebook-and-retain]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: retention
related: [comparison.md, kostja94--email-marketing.md, cluster--openclaudia-email-skills.md, twilio--twilio-developer-kit.md, ../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md, ../../01-marketing/email-sms-marketing/list-building-and-consent.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# resend plugin: Resend skills and MCP server (Resend, official)

## What it is

Resend is a developer-focused email API. Its first-party plugin, `resend` in the official Claude Code marketplace and [resend/resend-skills](https://github.com/resend/resend-skills) on GitHub, bundles five skills and registers Resend's hosted MCP server at `https://mcp.resend.com/mcp`. It also installs with `npx skills add resend/resend-skills` and carries manifests for Cursor and Grok. Read in this session: the README, the plugin and MCP manifests, the full `email-best-practices` skill and its compliance reference, the opening of the `resend` skill, and the README of [resend/resend-mcp](https://github.com/resend/resend-mcp).

## What it does

- `resend`: how to use the Resend API correctly (single and batch sends, inbound mail, templates, webhooks, domains, contacts, broadcasts, segments, topics, automations, logs).
- `email-best-practices`: vendor-neutral guidance on deliverability, compliance, capture, list management, reliability and accessibility. This is the "deliverability skill" of the plugin and the piece of interest to this category.
- `react-email`: building HTML emails from React components.
- `resend-cli`: operating Resend from a terminal.
- `agent-email-inbox`: giving an AI agent its own inbox, with security levels.
- The MCP server: tool access to the Resend API to send and receive email and manage contacts, broadcasts and domains.

## Trigger conditions

`email-best-practices` loads when building email features, when mail goes to spam or bounces, when setting up SPF, DKIM or DMARC, implementing capture, checking CAN-SPAM, GDPR or CASL, or deciding transactional versus marketing. `resend` is told to load whenever Resend is mentioned at all.

## Inputs and outputs

Mostly code and configuration: the skills guide an agent writing an application that sends email. The best-practices skill outputs checklists and implementation patterns. The MCP returns API results.

## Tools and connectors required

Hosted MCP over streamable HTTP with OAuth (no key needed), or a local server package. SDK and CLI paths need `RESEND_API_KEY` and a verified domain.

## Method it encodes

`email-best-practices` is organized as a pipeline: form, validation, double opt-in, consent recorded, suppression check, idempotent send with retry, webhook events, suppression list updated, hygiene jobs. Eleven reference files hang off a routing table. Its starting advice by situation:

- New app: plan which emails are needed, then set up DNS authentication before the first send.
- Spam problems: check authentication first.
- Marketing email: capture consent, then legal requirements, then marketing practice, in that order.
- Production: retries with idempotency, then webhooks, then bounce and complaint handling.

The compliance reference gives a table for CAN-SPAM, GDPR and CASL (requirements, unsubscribe timing, penalties), marks itself as not legal advice, and notes the `List-Unsubscribe` header requirement for bulk senders. The marketing reference covers explicit and double opt-in, unsubscribe, segmentation, frequency and hygiene.

## Quality and depth

High quality, engineering-grade, with progressive disclosure and evals for one skill. As deliverability reference material it is the most complete skill found. It says nothing about SMS, and nothing about what to write.

## Maintenance, licence and cost

MIT, first-party, pushed the day before observation.

## Fit for a grooming business

Low for an owner, useful for a builder. A groomer does not write code against an email API; their ESP or booking software does the sending. Resend's own product also assumes a developer assembling unsubscribe handling and lists. Where this matters: anyone *building* a growth agent or booking product for groomers would use Resend-style infrastructure for transactional mail (confirmations, receipts, reminders) and should load `email-best-practices` to get consent, suppression and authentication right. A multi-location group with an in-house developer is the only direct user.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Indirectly: reminders and confirmations that actually arrive reduce no-shows, and correct authentication protects every other email the salon sends.
- For an agent builder: use the pipeline as the acceptance checklist for the email half of a grooming agent.

Example prompt (for a developer or technically minded owner): "Using email-best-practices, review how our booking site sends appointment confirmations and the monthly newsletter from the same domain. Tell me what DNS records and suppression handling we need, and which of the two counts as marketing."
