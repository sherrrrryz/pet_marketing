---
title: Anthropic legal plugin (review-contract, compliance-check, legal-risk-assessment and others)
domain: skills
type: ops-and-bookkeeping
angle: cluster--anthropic-legal-plugin
skill_name: review-contract, compliance-check, legal-risk-assessment, triage-nda, vendor-check, legal-response, signature-request, brief, meeting-briefing
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/legal
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Box, Egnyte, DocuSign, Atlassian, Slack, Gmail]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.3.0; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: cost
related: [anthropic-small-business--contract-review.md, legalzoom--legal-plugin.md, comparison.md, ../../02-pet-grooming/insurance-liability/_overview.md, ../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Anthropic's `legal` knowledge-work plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/legal)), nine skills described by its manifest as built for in-house legal teams. I read the opening sections of `review-contract` (358 lines), `compliance-check` (274) and `legal-risk-assessment` (265); the other six I saw by name only.

## What it does

- `review-contract`: clause-by-clause review against the organization's own negotiation playbook, with deviations, redlines and business impact.
- `compliance-check`: takes a planned action (its own examples include a cash-reward referral program and using customer testimonials in ads) and lists applicable regulations, requirements, approvals and risk areas, ending in proceed, proceed with conditions, or needs further review.
- `legal-risk-assessment`: a five-by-five severity and likelihood matrix with escalation criteria.
- Others: NDA triage, vendor agreement status checks, templated legal responses, e-signature routing, briefs and meeting briefings.

## Trigger conditions

Reviewing vendor or customer agreements; launching something that touches personal data, marketing claims or regulated activity; classifying how serious a legal issue is.

## Inputs and outputs

Inputs: a contract (file, link or paste) plus which side you are on, deadline and focus areas; or a description of the planned action. Outputs: markdown reports with tables; redline suggestions in text.

## Tools and connectors required

None required. `review-contract` looks for a playbook in a local settings file; without one it falls back to general standards. Document-store and DocuSign connectors are optional.

## Method it encodes

- Every skill states that it assists legal workflows and does not give legal advice, and that qualified review is needed.
- Contract review starts by gathering context (side, deadline, concerns, deal size) and then compares each clause with the playbook position.
- Compliance check maps an initiative to regulations and policies, then to a numbered requirements table with status and action.
- Risk scoring multiplies severity by likelihood, with financial-exposure bands defined as percentages of deal value.

## Quality and depth

Deep and well structured for its audience. The framing assumes a legal department with a playbook, a contract system and escalation paths. Regulation examples lean to data privacy (GDPR, CCPA, HIPAA).

## Maintenance, licence and cost

Apache-2.0, version 1.3.0.

## Fit for a grooming business

Low overall. For reading a lease or software contract, the Small Business plugin's `contract-review` is the better tool. One skill is worth a groomer's attention: `compliance-check`. Before launching a referral reward, a text-message campaign, a before-and-after photo policy, card-on-file no-show charging, or a membership with auto-renewal, it produces a list of the rule areas to look at. Treat that list as questions for a professional, not answers: the skill has no grooming-specific or state-specific rule set, and the rules that bite groomers (state auto-renewal laws, TCPA consent for texts, card-network rules on no-show fees, state grooming and facility rules) need local checking. This knowledge graph covers them in `../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md`, `../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md` and `../../02-pet-grooming/licensing-regulation/state-by-state-grooming-laws.md`.

None of the nine skills drafts a client-facing waiver, matted-coat release or service agreement.

## How a groomer makes money with this

- Run `compliance-check` before a new membership or deposit policy goes live; a policy that survives a chargeback or a complaint protects the revenue it was meant to protect.
- After an incident (a cut, a heat-stress event, a bite), do not score it first. Get the animal or person care at once, then call the insurer the same day, before promising money or admitting fault. Use the severity grid only afterwards, to organise questions for an attorney.
- For a chain, keep a short "playbook" file of standard positions for supplier and software contracts so every review is consistent.

Example prompt: "Compliance check: I want to keep a card on file and charge a 50% fee for no-shows and cancellations inside 24 hours, in Ohio, booked through my scheduling software. List the rule areas I need to check, what disclosure and consent I should collect, and what I should ask my payment processor and an attorney."
