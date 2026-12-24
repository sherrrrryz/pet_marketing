---
title: twilio-developer-kit: Twilio skills and docs MCP (Twilio, official)
domain: skills
type: email-and-sms
angle: twilio--twilio-developer-kit
skill_name: twilio-developer-kit (57 skills incl. twilio-compliance-traffic, twilio-compliance-onboarding, twilio-marketing-promotions-advisor, twilio-notifications-alerts-advisor, twilio-send-message)
publisher: Twilio
source_url: https://github.com/twilio/ai
kind: claude-plugin
runs_on: [claude-code, cursor, codex, any-agent-skills-client]
requires: [Twilio account, Account SID and auth token or API key, a registered number; code to run the sends]
licence: MIT
cost: free skills; Twilio usage is pay-per-message (pricing not checked)
maintenance: "46 stars, last push 2026-12-21; public beta; listed in the official Claude Code marketplace (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: retention
related: [comparison.md, coreyhaines31--sms.md, indranilbanerjee--send-sms.md, eztexting--mcp-server.md, cluster--n8n-zapier-appointment-reminder-templates.md, ../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md, ../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../02-pet-grooming/no-shows-deposits/reminder-cadence.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# twilio-developer-kit: Twilio skills and docs MCP (Twilio, official)

## What it is

Twilio's first-party kit for AI coding agents: [twilio/ai](https://github.com/twilio/ai), listed as `twilio-developer-kit` in the official Claude Code marketplace. It contains 57 `SKILL.md` files (counted in the repo tree on 2026-12-24) across Twilio and SendGrid, plus a Twilio MCP server. Both are labelled public beta. Read in this session: the README, the MCP README, and the skills `twilio-compliance-traffic` (full), `twilio-marketing-promotions-advisor`, `twilio-compliance-onboarding`, `twilio-notifications-alerts-advisor` and `twilio-send-message` (substantial parts).

## What it does

Teaches a coding agent which Twilio products to use, in what order, and what will fail. Skill types: set-up, planner ("advisor") skills that qualify a use case before any code, product skills, and guardrail skills. Voice-agent and receptionist skills in the same kit belong to the lead-handling category (see `../_taxonomy.md`).

**The MCP server does not send messages.** `https://mcp.twilio.com/docs` exposes two tools, a documentation search and a schema retrieval. Twilio's docs describe it as read-only, with no account connection; executing API calls is listed as a future feature. An older alpha project, [twilio-labs/mcp](https://github.com/twilio-labs/mcp) (114 stars, MIT, last push 2026-02-14), does expose Twilio's public API as MCP tools via `npx @twilio-alpha/mcp` with an API key, and warns against running community MCP servers alongside it.

## Trigger conditions

Automatic when a prompt matches. The marketing advisor fires on campaign, bulk SMS, drip, re-engagement, opt-in, TCPA or A2P wording; the notifications advisor on reminders, confirmations and alerts, explicitly including appointment reminders; `twilio-compliance-traffic` is meant to be used proactively once traffic is working.

## Inputs and outputs

Inputs are a developer's description of what they want to build. Outputs are qualifying questions, an architecture recommendation, which further skills to load, and code (Python and Node samples).

## Tools and connectors required

A Twilio account, credentials in environment variables, the Twilio SDK and somewhere to run code. Without them the skills still work as planning and compliance reference.

## Method it encodes

- **Qualify before coding.** The advisors sort a request into discovery, validation or build mode, then ask a fixed set of questions (what, channel, audience size, geography, existing CRM, success tracking). The word "text" must not be assumed to mean SMS.
- **Notifications are not marketing.** Reminders and confirmations are transactional with lighter consent needs, but a US local number still needs A2P 10DLC registration for every use case, and unregistered sends fail.
- **Registration first.** `twilio-compliance-onboarding` calls skipping registration the top onboarding mistake and gives timelines by sender type (campaign review 10–15 business days for 10DLC, 3–5 for toll-free verification), the four elements of an opt-in "message flow" description, and why campaigns get rejected.
- **Traffic rules.** `twilio-compliance-traffic` tabulates TCPA consent tiers (informational versus marketing texts, AI voice treated as autodialed), quiet hours of 8am–9pm recipient-local, do-not-call handling, GDPR, HIPAA, CAN-SPAM, a consent-record schema and opt-out keywords. Its CANNOT list is blunt: Twilio does not enforce these rules for you, public link shorteners get filtered, and regulations change.
- **Always send through a Messaging Service** with a status callback, which also handles STOP keywords automatically.

## Quality and depth

Deep, precise and candid about limits. The split between "onboarding" and "traffic" compliance is the clearest treatment of US text-message rules among everything catalogued here. Audience is developers; nothing here writes marketing copy.

## Maintenance, licence and cost

MIT, first-party, pushed three days before observation, beta with no support SLA.

## Fit for a grooming business

Direct fit is low: a groomer should not be writing Twilio code, and their booking software or a texting app already wraps this. Indirect value is high for whoever builds the automation. The compliance skills are the best available reference for an agent that must decide "is this text a reminder or a promotion, and am I allowed to send it now?", and the notifications advisor names appointment reminders as a core case. Suits multi-location groups with a developer, and builders of a grooming agent.

## How a groomer makes money with this

Before any win-back or offer goes out, leave out opt-outs, open complaints, clients who moved and pets that have died. Texts need a written opt-in, and in Canada so does email.

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- If commissioning a custom reminder or win-back system, hand the builder these skills so registration is started two to three weeks before launch and promotional texts are separated from reminders.
- Use the consent-record schema as the template for what the salon's intake form must capture.

Example prompt: "Using the Twilio skills, plan (don't build yet) an SMS set-up for a 2-location grooming salon: 24-hour appointment reminders with reply-to-confirm, plus an occasional promo to opted-in clients. Tell me what to register, how long it takes, and which messages need which consent."
