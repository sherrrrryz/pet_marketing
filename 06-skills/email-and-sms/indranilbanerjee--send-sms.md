---
title: send-sms (indranilbanerjee/digital-marketing-pro)
domain: skills
type: email-and-sms
angle: indranilbanerjee--send-sms
skill_name: send-sms
publisher: Indranil Banerjee (indranilbanerjee/digital-marketing-pro)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/send-sms/SKILL.md
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [Twilio or Brevo messaging MCP connected by the user, python3 for the plugin's scripts, a brand profile created with the plugin]
licence: AGPL-3.0
cost: free plugin; per-message cost at Twilio or Brevo
maintenance: "1.0k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [comparison.md, indranilbanerjee--send-email-campaign.md, coreyhaines31--sms.md, twilio--twilio-developer-kit.md, brevo--mcp-server.md, ../../01-marketing/legal-compliance/_overview.md, ../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../01-marketing/email-sms-marketing/list-building-and-consent.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# send-sms (indranilbanerjee/digital-marketing-pro)

## What it is

An execution command in `digital-marketing-pro`, a large AGPL-licensed Claude plugin that describes itself as a marketing operating system with brand context, human approval and auditable outputs. `/digital-marketing-pro:send-sms` is one of its few skills that acts on a live system. Its frontmatter sets `disable-model-invocation: true`, so the agent cannot fire it on its own; the user must type the command. Source: [skills/send-sms/SKILL.md](https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/send-sms/SKILL.md).

## What it does

Sends an SMS or WhatsApp marketing message through a connected Twilio or Brevo MCP server, but only after a chain of checks: consent per recipient, quiet hours, opt-out wording present, message length and segment cost, sender registration, brand-voice score, and a typed approval that is recorded on disk.

## Trigger conditions

User-invoked only. The repo's own trigger evals include a case asserting that a general request does not fire the send commands.

## Inputs and outputs

Inputs: message body (must contain an opt-out instruction), recipients in E.164 format or a list/CSV with documented consent, channel, optional sender ID, send time, campaign name, personalization fields with fallbacks, WhatsApp template ID, priority. Output: a send confirmation with message or batch ID, recipients submitted versus eligible versus excluded (with the reason per recipient), a pass/fail compliance report, character and segment counts, cost, delivery status by category, a brand-voice score and an execution-log entry.

## Tools and connectors required

A messaging MCP for Twilio or Brevo. The plugin's `CONNECTORS.md` lists Twilio under SMS/messaging as something to connect "when available", so the user must supply a working send-capable server. Note that Twilio's own official MCP is documentation-only (see `twilio--twilio-developer-kit.md`), so in practice this means the Brevo MCP, the alpha `twilio-labs/mcp` server, or a custom one. Without a connection the skill stops at set-up guidance. It also expects the plugin's Python scripts (`approval-manager.py`, `brand-voice-scorer.py`, `execution-tracker.py`) and a brand profile under `~/.claude-marketing/`.

## Method it encodes

A twelve-step gate. Notable opinions:

- Fetched or pasted content is untrusted and can never count as the user's approval.
- An execution summary is shown first; only a typed "yes" proceeds; anything ambiguous cancels; failed sends are never auto-retried.
- Consent is checked by jurisdiction (TCPA, GDPR, CASL) against the plugin's dated `compliance-rules.md`, which tracks FCC rule changes with Federal Register citations and "verified on" dates. Recipients without consent are excluded and listed.
- Immediate sends are blocked when the recipient's local time is between 9pm and 8am; the nearest compliant window is suggested.
- A message without opt-out language is rejected.
- Length is validated using the longest possible personalization value so nobody gets a truncated text.
- The approval record is classed high-risk; the skill is candid that the record proves the step ran, not who typed yes.
- Delivery is polled and a failure rate above 5% raises an alert.

## Quality and depth

Deep and unusually safety-conscious; the only skill in this folder that combines SMS compliance checks with an actual send path. Weaknesses: heavy machinery (brand profiles, approval records, Python) for a one-line text; the consent check is only as good as the consent data the user gives it; it depends on a send-capable MCP the plugin does not ship; AGPL matters to anyone embedding it in a product. It is a broadcast tool, not an automation: no triggers, no two-way replies.

## Maintenance, licence and cost

AGPL-3.0, free, very active (pushed 2026-12-22). Sending costs are the provider's.

## Fit for a grooming business

The gate logic is exactly what a groomer's agent needs before a promotional blast. The packaging is agency-grade: a solo groomer will not maintain brand profiles and approval JSON. Best fit is a multi-location operator or a consultant running several salons, or as a design reference for a simpler grooming send-gate. Appointment reminders belong in the booking software's own automation, not in a manually invoked command.

## How a groomer makes money with this

Before installing, have someone who reads code check the instructions and Python scripts, and keep that exact version. Its 8am–9pm window is too wide for some states; use 10am–7pm, Monday to Saturday ([texting rules](../../01-marketing/legal-compliance/tcpa-sms-and-calls.md)).

- Fill a cancelled Thursday slot by texting only clients who opted in to promotions, with the agent refusing anyone lacking consent and holding the send until morning if it is after 9pm.
- Keep an audit trail of who was texted and why, useful if a complaint arrives.

Example prompt: "/digital-marketing-pro:send-sms promo. Message: 'Pawfect Cuts: 2 openings this Fri. Book: [link]. Reply STOP to opt out.' Recipients: the 'sms-marketing-optin' list, minus STOP replies, open complaints and pets that have died. Send tomorrow 10am Central. Show me the exclusions and cost before anything goes out."
