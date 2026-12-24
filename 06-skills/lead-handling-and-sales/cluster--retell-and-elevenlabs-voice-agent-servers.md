---
title: Retell AI MCP server and ElevenLabs agents skill / hosted MCP
domain: skills
type: lead-handling-and-sales
angle: cluster--retell-and-elevenlabs-voice-agent-servers
skill_name: Retell MCP server; ElevenLabs `agents` skill and hosted MCP server
publisher: Retell AI; ElevenLabs
source_url: https://docs.retellai.com/get-started/mcp-server
kind: mcp-server
runs_on: [claude-code, claude-ai, cursor, codex, any-mcp-client]
requires: [Retell account and API key; ElevenLabs account (API key for the skill, OAuth for the hosted MCP)]
licence: Retell server proprietary hosted; ElevenLabs skills MIT
cost: connectors free; voice minutes billed by each vendor (pricing not checked)
maintenance: "Retell docs page live 2026-12-24; elevenlabs/skills 658 stars, last push 2026-12-22; elevenlabs/elevenlabs-mcp 1.6k stars, last push 2026-08-20 and marked deprecated in favor of the hosted server (observed 2026-12-24)"
verification: read-readme
jobs: [convert-leads]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, synthflow--synthflow-plugin.md, vapi--vapi-skills.md, kissmyskills--ai-receptionist-hair-beauty-salons.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Retell AI MCP server and ElevenLabs agents skill / hosted MCP

## What it is

Two more voice-agent vendors that expose their platform to an AI client. They are clustered because, unlike Synthflow and Vapi, neither ships a set of opinionated maintenance skills for receptionists: Retell offers a thin API-proxy MCP server, ElevenLabs a single broad `agents` skill plus a hosted MCP server.

- **Retell AI:** [official docs page](https://docs.retellai.com/get-started/mcp-server) read through WebFetch. Remote server at `mcp.retellai.com`, bearer-token auth with a Retell API key.
- **ElevenLabs:** [elevenlabs/skills](https://github.com/elevenlabs/skills) (the `agents/SKILL.md` frontmatter and section structure read; about 37k characters) and the README of [elevenlabs/elevenlabs-mcp](https://github.com/elevenlabs/elevenlabs-mcp), which states that the local server is deprecated in favor of a hosted one at `api.elevenlabs.io/v1/mcp` using OAuth.

Bland AI was checked: only two small community MCP servers were found (7 stars and 1 star), no vendor-published one, so it is not cataloged.

## What it does

- **Retell:** three generic tools (list API endpoints, get an endpoint's schema, invoke an endpoint) that together reach the whole account API: create, update and publish agents; place phone and web calls; list and review calls; import and provision numbers; manage knowledge bases and voices; create chat agents; run test cases and QA; alert rules and webhook tests.
- **ElevenLabs `agents` skill:** instructions for building a voice agent with the CLI, Python or JavaScript SDK: system-prompt structure, built-in and webhook tools, workflows, procedures, guardrails, agent testing, a website widget, and outbound calls. Other skills in the pack are audio utilities (text-to-speech, speech-to-text, dubbing) outside this category.

## Trigger conditions

Retell: any request to manage a Retell account from an MCP client. ElevenLabs: creating voice assistants, customer-service bots, or configuring an agent's tools, workflows and procedures.

## Inputs and outputs

Input: natural-language requests plus the account. Output: created or changed agents, calls placed, call lists, test results; from the ElevenLabs skill, code and configuration files ("agents as code").

## Tools and connectors required

An account and credentials for each. Retell's docs advise least-privilege keys, keeping tool confirmation on, and approving each invoke call individually because "always allow" would cover delete and publish.

## Method it encodes

Retell's server encodes almost no method: it is the API with schema validation (unknown arguments are rejected before the API is called). ElevenLabs' skill does encode a prompt structure for agents: personality (a named character with a few traits), environment, tone, and goal, with numbered steps for multi-step flows, followed by tools and guardrails. Neither says anything about how to qualify a caller or book an appointment for a given trade.

## Quality and depth

Retell: complete coverage, zero opinion. ElevenLabs: a long, well-kept developer reference. Neither has call-review or safe-publish skills comparable to [Synthflow's](synthflow--synthflow-plugin.md), nor a prompt-audit skill comparable to [Vapi's](vapi--vapi-skills.md).

## Maintenance, licence and cost

Both vendor-maintained. A community Retell server (`abhaybabbar/retellai-mcp-server`, 40 stars, last push 2026-04-09) predates the official one. Per-minute pricing was not checked.

## Fit for a grooming business

Indirect. These are the pipes through which an agent could administer a receptionist; the receptionist's behavior still has to come from somewhere. For a grooming owner the realistic pattern is: write the receptionist prompt with a script-level skill (for example the [salon receptionist designer](kissmyskills--ai-receptionist-hair-beauty-salons.md) or [Vapi's prompt builder](vapi--vapi-skills.md)), paste it into Retell or ElevenLabs through their dashboards, and use the MCP server later for call pulls ("list last week's calls under 20 seconds"). Retell's generic invoke tool is powerful enough to delete or publish agents, so an owner should keep approvals on. ElevenLabs' website widget is a quick way to put a voice or chat agent on a salon site.

## How a groomer makes money with this

1. If you already run a Retell or ElevenLabs receptionist, connect the MCP server, keep approval on for every call it makes, and ask weekly for calls that ended without a booking link or callback, then phone those people.
2. Use Retell's test-case tools to check the agent against an injured-pet caller (who must be sent to a vet), a matted-dog caller and a price shopper before changing the prompt.
3. If you have no voice agent yet, choose the vendor on booking integration and price, not on the MCP server.

Example prompt: "Using my Retell account, list every inbound call from the last 7 days that lasted over 30 seconds and did not trigger the send-booking-link tool. Give me caller number, time and a one-line summary so I can call them back."
