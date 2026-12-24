---
title: marketing-loops (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--marketing-loops
skill_name: marketing-loops
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-loops
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [a scheduler in the host agent; data connectors for whatever each loop checks]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v1.9.1 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 75, seen in outline, and seven reference files"
jobs: [rebook-and-retain, report-results, get-found]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [comparison.md, anthropic-small-business--marketing-monday.md, coreyhaines31--marketing-ideas.md, ../../01-marketing/retention-loyalty-memberships/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketing-loops (coreyhaines31/marketingskills)

## What it is

A skill for designing recurring marketing jobs that an AI agent runs on a schedule or trigger, in Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-loops) (first 75 lines in full, the rest by outline; the loop catalogue's headings were listed). It is the closest thing in this category to a design manual for an always-on growth agent.

## What it does

Helps pick or author a "loop": a repeatable workflow with a cadence, an action condition, steps, a self-check, remembered state, a stopping rule and a defined output. It ships a catalogue of ready loops and guidance on composing them.

## Trigger conditions

The user wants a recurring marketing task automated, or asks what a weekly or daily automated check should do, remember, and when it should stop. One-off ideas go to `marketing-ideas`.

## Inputs and outputs

Asks what outcome the loop protects or grows, picks the closest catalogue loop, tunes cadence, confirms what needs human approval, then schedules it. Output is a loop specification and, in agents that support it, a scheduled task.

## Tools and connectors required

Scheduling depends on the host (the skill says the loop body is agent-agnostic while scheduling is environment-specific). Each loop also needs access to its signal: rankings, ad accounts, CRM, inboxes.

## Method it encodes

Nine required parts per loop; a loop without a stop condition, self-check or state handling is called a liability. It separates how often a loop looks from when it acts, noting that most runs of a good loop find nothing to do. Cadence must match how fast the signal really changes: weekly for rankings and competitor changes, every few days for ad fatigue, daily or on-trigger for churn signals, monthly for content decay. It lists when not to loop: when strategy or creative direction is the real work, when the action would publish or spend without review, when data is too sparse to mean anything, or when nobody acts on the output. A guardrails reference covers a two-tier action model, spend and send caps, CAN-SPAM, GDPR and FTC rules, an always-escalate list and a kill switch. Advice on adoption: start with tracking and a weekly review, not everything at once.

## Quality and depth

About 1,500 words in the main file and seven references (catalogue, guardrails, orchestration, state, template, SEO operator, outbound operator) plus evals. Operationally mature. The catalogue headings seen cover SEO and content, paid, earned and social, outbound and activation: software-company loops.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

The anatomy is exactly what a groomer's agent needs; the catalogue is not. No shipped loop watches the things that move grooming revenue: clients overdue for their usual cadence, unfilled slots in the next seven days, new reviews awaiting a reply, no-show patterns, the waitlist. The sparse-signal warning matters for small salons. A groomer or builder would author new loops from the template, and would need the booking system's data, which usually means exports.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- In every loop, include only clients with a recorded written opt-in to marketing texts; leave out STOP replies, open complaints and pets that have died.
- Author an "overdue client" loop: daily check, act when a dog passes its usual interval by two weeks and has not been contacted within 30 days, draft a text for approval.
- Author an "open slots" loop: each morning, if tomorrow has gaps, draft a waitlist message.
- Keep sends gated behind approval and capped per week.

Example prompt: "Design a loop using your nine-part anatomy: every weekday at 8am read my appointment export, find clients more than 14 days past their normal rebooking interval, keep only those with a written marketing-text opt-in, no STOP reply, no open complaint and no deceased pet, draft a personal text with an opt-out line for each for my approval, send nothing, never contact the same client twice in 30 days, and stop if more than 15 drafts are produced in one run."
