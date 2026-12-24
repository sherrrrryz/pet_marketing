---
title: process-doc and the Anthropic operations plugin
domain: skills
type: ops-and-bookkeeping
angle: anthropic-operations--process-doc
skill_name: process-doc (also capacity-plan, vendor-review, compliance-tracking, runbook, risk-assessment, change-request, process-optimization, status-report)
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/process-doc
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Slack, Gmail, Notion, Atlassian, Asana]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.3.0; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: capacity
related: [cluster--anthropic-office-file-skills.md, cluster--alirezarezvani-finance-and-bizops.md, cluster--anthropic-small-business-hiring.md, comparison.md, ../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../02-pet-grooming/capacity-scheduling/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

`process-doc` is the SOP-writing skill in Anthropic's `operations` plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations)), a nine-skill plugin for operations teams. This file covers `process-doc` in detail and notes three neighbors I also opened: `capacity-plan`, `vendor-review` and `compliance-tracking`. The other five I saw by name only.

## What it does

Turns a process described in conversation or pasted notes into a standard operating procedure with a fixed structure.

## Trigger conditions

Formalizing a process that lives in someone's head, clarifying who owns what, writing an SOP for a handoff, or documenting before someone leaves.

## Inputs and outputs

Input: a description, existing notes, or just the process name, after which the skill asks questions. Output: a markdown document with owner, last-updated date and review cadence; purpose; scope; a RACI table; a process flow; detailed steps (who, when, how, output); an exceptions table; metrics.

## Tools and connectors required

None. Connectors only help store the result (Notion, Confluence) or pull context.

## Method it encodes

A template more than a method. The opinion it carries is in the required sections: every SOP names an owner and a review cadence, every step names a role and a trigger, exceptions are written down, and the process has measures. It is short (82 lines, under 400 words) and gives no guidance on interviewing the person who does the work, level of detail, photos or checklists.

Neighbors:
- `capacity-plan` (113 lines): asks for team, workload and upcoming work; gives utilization targets (75-80% for specialists) and warns against planning to 100%. Framed for project teams, not appointment books.
- `vendor-review` (104 lines): total cost of ownership, risk, performance and a comparison matrix for a new or renewing supplier.
- `compliance-tracking` (44 lines): SOC 2, ISO 27001, GDPR, HIPAA, PCI. Not relevant to a salon beyond PCI basics handled by the card processor.

## Quality and depth

Shallow to medium. Clean structure, little domain knowledge. RACI is overhead for a five-person shop.

## Maintenance, licence and cost

Apache-2.0, plugin version 1.3.0.

## Fit for a grooming business

Moderate. Written procedures are what let an owner step off the table and what make a second location possible: opening and closing, check-in and vaccination check, matted-dog protocol, dryer and kennel safety, incident and injury response, sanitation between dogs, end-of-day cash-up, van restock. The skill gives a consistent shell for those. The groomer supplies all the content, and should drop RACI for a simple "who does it" line, add photos, and print one-page checklist versions (the `docx` or `pdf` skill). Safety procedures should follow the trade guidance in `../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md`, not be invented by the agent. `vendor-review` is handy when comparing grooming software or distributors. `capacity-plan` does not model a booking calendar; see `../../02-pet-grooming/capacity-scheduling/_overview.md` for the real method.

## How a groomer makes money with this

- Cut training time for a new bather or groomer by handing over written procedures on day one; faster ramp means earlier revenue from that table.
- Reduce costly incidents and refunds with a written matted-coat and injury protocol that every staff member follows the same way.
- Make the business less dependent on the owner, which is a precondition for a second location or a sale.
- Use `vendor-review` to compare two software quotes on three-year total cost before switching.

Example prompt: "Write an SOP for dog check-in at my salon: greet, confirm vaccination record, coat and skin check with the owner present, stop and refer to a vet if the dog looks ill, hurt or in pain, matting assessment and signed release before any shave, confirm the service and price, pickup time, and notes in the booking system. Skip the RACI; just name the role for each step. Then give me a one-page checklist version to laminate."
