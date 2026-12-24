---
title: Vapi skills and MCP server (Vapi)
domain: skills
type: lead-handling-and-sales
angle: vapi--vapi-skills
skill_name: VapiAI/skills (create-assistant, vapi-prompt-builder, create-tool, create-call, create-phone-number, create-squad, create-structured-output, create-campaign, simulations, setup-webhook, setup-api-key and others) plus the Vapi MCP server
publisher: Vapi
source_url: https://github.com/VapiAI/skills
kind: skill-pack
runs_on: [claude-code, cowork, claude-ai, cursor, codex, chatgpt, gemini-cli, any-mcp-client]
requires: [Vapi account and VAPI_API_KEY, or OAuth to the hosted connector at mcp.vapi.ai (US accounts only per the README)]
licence: MIT stated in skill frontmatter; repo licence field not set
cost: skills free; Vapi usage is paid per minute (pricing not checked)
maintenance: "VapiAI/skills 75 stars, last push 2026-12-17; VapiAI/mcp-server 58 stars, MIT, last push 2026-12-23 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 77 reference files"
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, multi-location, mobile]
revenue_lever: acquisition
related: [comparison.md, synthflow--synthflow-plugin.md, twilio--twilio-developer-kit.md, cluster--retell-and-elevenlabs-voice-agent-servers.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Vapi skills and MCP server (Vapi)

## What it is

Vapi is a developer platform for voice AI agents. It publishes a cross-agent skill pack ([VapiAI/skills](https://github.com/VapiAI/skills), installable with `npx skills add VapiAI/skills`, as a Claude plugin named `vapi`, and as a ChatGPT / Codex plugin) and an MCP server ([VapiAI/mcp-server](https://github.com/VapiAI/mcp-server), hosted at `mcp.vapi.ai`). It is not in the official Claude marketplace cache on this machine; it has its own marketplace. I read the skills README, the frontmatter and structure of `vapi-prompt-builder` and `create-assistant`, the core workflow and intake of the prompt builder, and the MCP server's tool list.

## What it does

Lets a coding agent build a phone agent end to end: design the system prompt, create the assistant, attach tools, provision a US phone number, route inbound calls, place outbound calls, run simulated-caller tests, and read call history. MCP tools cover assistants, calls, phone numbers, tools, simulations (personalities, scenarios, suites, runs) and goal tracking with "call health" issues. `create-campaign` handles outbound campaigns; `create-squad` splits a job across several assistants with handoffs.

## Trigger conditions

Creating or validating a phone or web voice agent; writing, improving or auditing a voice prompt; building an intake or handoff workflow; adding guardrails; testing an agent; wiring a webhook.

## Inputs and outputs

Input: a business goal or an existing prompt, plus the tools the agent may use. Output: a production prompt, API payloads or created resources, test scenarios, and an audit with findings.

## Tools and connectors required

A Vapi account. The Claude plugin's OAuth connector removes API-key handling but is described as US-only. Without an account the prompt-builder skill still produces a usable prompt on paper.

## Method it encodes

- **Classify the request** as create, improve or audit, then **decide the shape**: one assistant or a squad. If unclear, stop and ask before drafting.
- **Capability grounding:** every input, artifact and action claimed in the prompt must be possible on the actual call channel with the tools that exist (a caller cannot upload a photo on a voice call).
- **Minimal intake:** prefer a full draft with stated assumptions over a questionnaire; always establish caller types and intents, success criteria, what the agent may and must not collect, and escalation rules.
- **Trust boundaries:** separate values that are server-trusted, caller-spoken, tool-returned or model-derived before letting any of them drive an action.
- **Voice optimization:** brevity, turn-taking, error recovery, spoken formatting of numbers and dates, clean call endings.
- **Readiness pass:** separate confirmed configuration from assumptions before calling anything ready.

## Quality and depth

Deep and current (prompt builder about 11k characters with eight reference files; `create-assistant` at version 3.0). More developer-oriented than Synthflow's plugin: it expects someone comfortable with API keys, webhooks and JSON.

## Maintenance, licence and cost

Actively maintained by the vendor. Skills are free; calls are billed by Vapi.

## Fit for a grooming business

Technically strong, practically a stretch for an owner without a developer. Where it fits: a multi-location group or a tech-comfortable owner who wants a custom receptionist that follows their exact intake and can call a booking API. The capability-grounding rule matters for grooming specifically: a voice agent cannot see a matted coat, so the prompt must text a photo request and give a range, not a price (see `../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md`). The squad pattern maps to a router plus a new-client intake agent plus an existing-client rescheduling agent. Nothing grooming-specific ships with it, and connecting to grooming software is custom tool work. Outbound campaigns to consumers raise TCPA consent questions; check `../../05-lead-conversion/general/calling-texting-compliance/_overview.md` first.

## How a groomer makes money with this

Before installing, have someone who reads code check the instructions and scripts, and keep that exact version.

1. Use `vapi-prompt-builder` alone (no account needed) to draft a receptionist prompt from your policies, then paste it into whatever voice tool you already pay for.
2. If you build on Vapi, start with inbound overflow only, tell callers it is an AI and whether calls are recorded (the law varies by state and province), and define one goal ("caller received a booking link or a callback time") so goal performance can be tracked weekly.
3. Write simulations for your five hardest callers and re-run them after every change.

Example prompt: "Design a single-assistant voice prompt for a dog grooming salon's after-hours line. It collects name, phone, breed, weight, last groom date and whether the coat is matted, gives only the price ranges in this table, never promises a time, texts the booking link, and for a sick or injured pet says to call a vet now, then transfers to my cell. List every assumption you made."
