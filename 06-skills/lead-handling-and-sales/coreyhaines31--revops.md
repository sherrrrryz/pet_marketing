---
title: revops (coreyhaines31/marketingskills)
domain: skills
type: lead-handling-and-sales
angle: coreyhaines31--revops
skill_name: revops
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/revops
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none; references CRM and scheduling tools the user already has]
licence: MIT
cost: free
maintenance: "skill v2.3.0; repo 68.2k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its six reference files"
jobs: [convert-leads, report-results]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--sales-enablement.md, cluster--anthropic-sales-plugin-rep-skills.md, ../crm-and-automation/, ../../05-lead-conversion/general/speed-to-lead/_overview.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/_overview.md, ../../05-lead-conversion/general/funnel-leak-diagnosis/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# revops (coreyhaines31/marketingskills)

## What it is

The revenue-operations design skill in Corey Haines' pack. Source: [SKILL.md](https://raw.githubusercontent.com/coreyhaines31/marketingskills/main/skills/revops/SKILL.md) (about 17k characters) with six reference files (`lifecycle-definitions.md`, `scoring-models.md`, `routing-rules.md`, `inbound-routing.md`, `automation-playbooks.md`, `pipeline-math.md`) and evals. I read the section structure, the speed-to-lead subsection and the opening of `inbound-routing.md`.

## What it does

Designs the plumbing between marketing and sales: lifecycle stage definitions, MQL and SQL criteria, lead scoring, routing rules, handoff SLAs, pipeline stages, CRM automations, deal-desk approvals, data hygiene and a metrics dashboard.

## Trigger conditions

When the user wants to design revenue operations, asks when a lead is ready for sales, or why sales and marketing disagree on lead quality. Outbound copy and email flows are handed to sibling skills.

## Inputs and outputs

Inputs: current funnel, tools, team structure, lead volume. Outputs: written definitions, scoring tables, routing decision trees, automation specifications and a metrics layout, as markdown.

## Tools and connectors required

None. It names CRM and scheduling tools in a tool-integration section but only produces designs.

## Method it encodes

- **Four principles:** one source of truth, define before you automate, measure every handoff, align the revenue team.
- **Speed-to-lead as a routing requirement:** the skill cites a figure attributed to Lead Connect that contact within five minutes makes qualification 21 times likelier, a tenfold drop after 30 minutes, and "effectively cold" after 24 hours, and tells the agent to alert immediately and escalate when the SLA is missed. These are quoted claims inside the skill, not verified here; sourced data is in `../../05-lead-conversion/general/speed-to-lead/_overview.md`.
- **Inbound routing playbook:** accept and record the form submission before depending on any enrichment lookup; never let a failed lookup erase or reject a lead; give each submission a stable ID so replayed webhooks do not create duplicate contacts, tasks or bookings; agree the branches and fallbacks in writing before building.
- **Routing methods** (round robin, territory, ownership) and a stage-hygiene checklist.

## Quality and depth

Deep and practical for a company with a sales team. The inbound-routing reference is the most reusable part: its failure-mode thinking (duplicates, lost leads, late enrichment) applies to any form-to-booking automation.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

Marginal for an owner-operator: MQL / SQL, deal desks and territory routing describe a world with marketers and reps. It becomes relevant for a multi-location group or franchise with a central booking line, where lifecycle definitions ("inquiry → quoted → booked → showed → rebooked"), a response-time SLA per channel and routing by ZIP are real design problems. For everyone else the lasting value is two rules: define the stages before buying automation, and build the form-to-booking flow so that a lead is saved first and enriched second. Pair with the stage list in `../../05-lead-conversion/general/lead-tracking-crm-pipeline/_overview.md`.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Multi-location: ask for a lifecycle and SLA document (five-minute response target in business hours, who owns after-hours, escalation if a lead is untouched for 30 minutes) and a routing tree by ZIP and service.
2. Before wiring a website form to a texting tool, ask it to list the failure modes (duplicate texts on webhook replay, form with no phone number, lead outside service area) and the fallback for each.
3. Ask for a five-number weekly dashboard: inquiries by source, median first-response time, quote-to-book rate, show rate, rebook rate.

Example prompt: "We have three salons and one phone line. Define our lead stages from first inquiry to second visit, set a response-time target for calls, texts, web forms and Instagram DMs, and write routing rules that send each lead to the right shop. List what must be true before we automate any of it."
