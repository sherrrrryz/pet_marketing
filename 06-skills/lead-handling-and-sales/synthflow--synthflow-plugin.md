---
title: Synthflow plugin — voice-agent management skills (Synthflow)
domain: skills
type: lead-handling-and-sales
angle: synthflow--synthflow-plugin
skill_name: synthflow (call-review, call-report, diagnose-call, prompt-review, safe-agent-change, regression-test, build-knowledge-base, build-action, debug-action, agency-audit)
publisher: Synthflow
source_url: https://github.com/SynthFlowAI/AnthropicPlugin
kind: claude-plugin
runs_on: [claude-code, cowork, claude-ai]
requires: [Synthflow account; hosted MCP server at mcp.synthflow.ai (regional US and EU endpoints); OAuth sign-in or API key for headless runs]
licence: MIT
cost: plugin free; needs a paid Synthflow voice-agent subscription (pricing not checked)
maintenance: "repo 1 star, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its four reference files"
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, vapi--vapi-skills.md, cluster--retell-and-elevenlabs-voice-agent-servers.md, kissmyskills--ai-receptionist-hair-beauty-salons.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/general/calling-texting-compliance/_overview.md, ../../04-ai/no-code-workflows/missed-call-text-back.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Synthflow plugin (Synthflow)

## What it is

The official plugin from Synthflow, a no-code AI voice-agent platform, listed in the Claude Code marketplace under "automation". It bundles two MCP servers (the account server and a no-login docs-search server) and ten skills. Sources: [README](https://github.com/SynthFlowAI/AnthropicPlugin) and the skills under `plugins/synthflow/skills/`. I read the README, `.mcp.json`, the frontmatter and step headings of six skills, and the review-philosophy section of `prompt-review`.

## What it does

It does not answer the phone itself; it lets Claude build, inspect and safely change the voice agent that does. MCP tool groups: agents (create, version, publish, roll back), calls (test calls, transcripts, analytics), knowledge bases, actions (API integrations used mid-call), phone numbers and contacts, simulations, webhook logs, docs.

| Skill | Job |
|---|---|
| `call-review` | Audit the last 100 calls (or a named period) against a problem checklist, with transcript evidence |
| `call-report` / `diagnose-call` | KPIs and counts / one call in depth |
| `prompt-review` | Read-only audit of an agent's prompt for contradictions, missing business context, unsafe transfers, compliance and regression risk |
| `safe-agent-change` | Baseline → draft → diff → publish on approval → verify → roll back |
| `regression-test` | Simulated-caller test suites, pass / fail with transcripts |
| `build-knowledge-base` | Turn a website, FAQ or pasted content into searchable items attached to the agent |
| `build-action` | Custom HTTP actions, information extractors, transfers, SMS, real-time booking (Cal.com, GoHighLevel), call-summary emails |
| `agency-audit` | The same across sub-accounts |

## Trigger conditions

"Review my calls", "what's wrong with this prompt", "add my website to the agent", "the agent should know our prices", "set up booking", "test the agent", "push this live", "roll back".

## Inputs and outputs

Input: an agent in a Synthflow workspace. Output: findings with severity and evidence, a draft and diff, simulation results, a created knowledge base or action.

## Tools and connectors required

A Synthflow account in the right region; without it only the docs search works. Browser OAuth means scheduled or CI runs need the API-key route described in Synthflow's docs.

## Method it encodes

- **Prompt review:** a prompt must be executable by a person with no hidden context; replace vague instructions with testable behavior. Its own example is that a pricing question gets the approved price range followed by an offer to book. Prompts split into Background, Behavior and Output. Mechanical checks first: tool count, prompt length, variable placement, rules next to the behavior they govern, and "physically impossible" instructions (the model has no clock and cannot count across turns).
- **Change control:** nothing goes live without a recorded baseline and explicit approval; some fields and attachments go live immediately, and the skill warns about them.
- **Evidence over impression:** call reviews triage cheaply first, then read transcripts.

## Quality and depth

Deep, operational, and written by people who run voice agents in production (10–18k characters per skill, with reference checklists). It encodes how to *maintain* a receptionist, not what a good receptionist says for any given trade.

## Maintenance, licence and cost

MIT, pushed two days before observation, 1 star (new). Usage costs are Synthflow's.

## Fit for a grooming business

This is a real path to "answer every call": the agent can take after-hours and overflow calls, answer hours / services / vaccine questions from a knowledge base, text a booking link, transfer urgent calls, and book through Cal.com or GoHighLevel. The plugin makes the weekly upkeep something an owner can ask for in plain language. Gaps: no grooming content at all (the groomer must supply the intake questions, breed-size-coat price ranges, matting policy and what never to promise); booking actions named in the skill do not include grooming software; and there is no deposit collection step. Grooming-specific risks to write into the prompt: never give a flat price for a doodle sight unseen, always ask about coat condition and last groom date, disclose that it is an AI. Suits salons and multi-location groups with missed-call volume; a solo groomer should start with missed-call text-back (`../../04-ai/no-code-workflows/missed-call-text-back.md`) before paying for voice.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Write three rules into the prompt first: tell callers it is an AI and whether the call is recorded (recording law varies by state and province), send sick or injured pets to a vet and to your phone instead of a booking, and give price ranges only. Build the knowledge base from your website and policies, then run `prompt-review` and test calls before going live. Approve every publish yourself.
2. Route only unanswered and after-hours calls to the agent at first.
3. Every Monday run `call-review` on the week's calls and ask which callers wanted to book and did not; call those back.
4. Use `regression-test` with six caller personas (injured pet, new doodle puppy, matted senior, price shopper, cat owner, existing client rescheduling) before every prompt change.

Example prompt: "Review last week's calls on my after-hours agent. List every call where the caller asked for a price or an appointment and the call ended without a booking link being texted, with the transcript line, and tell me what in the prompt caused it."
