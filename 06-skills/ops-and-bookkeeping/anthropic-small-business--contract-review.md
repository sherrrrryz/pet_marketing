---
title: contract-review (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: anthropic-small-business--contract-review
skill_name: contract-review
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/contract-review
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none (paste or upload); optional Gmail / Microsoft 365, Google Drive, DocuSign; the docx skill for the redline]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [cluster--anthropic-legal-plugin.md, legalzoom--legal-plugin.md, comparison.md, ../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md, ../../02-pet-grooming/staffing-compensation/booth-rental-and-chair-rent.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

A lightweight contract-reading skill in Anthropic's Small Business plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/contract-review)), written for owners with no lawyer on staff. The skill text and all five reference files were read in full.

## What it does

Reads an NDA, service agreement, lease or vendor contract, identifies the parties and type, works through eight risk categories from an owner's operating and cash point of view, returns a severity-ranked summary with negotiation suggestions in plain English, and exports a marked-up redline as a separate Word file.

## Trigger conditions

"Review this contract", "what am I signing", "red flags", "check the payment terms", or an uploaded or forwarded agreement.

## Inputs and outputs

Input: the document (attachment, paste, or fetched from mail, a file store or DocuSign only when nothing was handed over). Output: red and yellow flags quoting the exact clause, key terms, missing clauses, a negotiation playbook, and a redlined DOCX (or a numbered list of changes). It ends with a reminder to use an attorney.

## Tools and connectors required

None required. Connectors are used only to fetch a document, and only from an account confirmed as the owner's.

## Method it encodes

- Use what the user already gave before touching any connector; never browse recent files.
- Read the whole document first, because the dangerous clauses often sit in exhibits and schedules.
- Establish which side the user is on before analyzing.
- Categories are ordered by typical severity. Payment and cash flow come first (Net-30 treated as standard, Net-60 and beyond flagged; acceptance periods that allow slow-walking; missing late-payment terms). Liability and indemnification second (uncapped liability is always flagged). Then termination, intellectual property, scope changes, non-compete and exclusivity, confidentiality and data, and operations (auto-renewal, governing law, assignment).
- Output is tiered by severity with a suggested counter-position for each issue.

## Quality and depth

Medium-deep, oriented to B2B services contracts. It accepts leases, but no category covers rent escalators, common-area charges, personal guarantees, repairs or zoning, so name those yourself. Check its labels against the clause: one worked example heads a clause "uncapped liability" when it is capped at three months' fees.

## Maintenance, licence and cost

Apache-2.0; maintained with the plugin.

## Fit for a grooming business

Useful for the contracts a groomer signs, not for the ones a groomer writes. The best target is booking software: one worked example is a software agreement with a 60-day renewal notice, a data license and data export after cancellation. Others are a lease, a van lease or upfit, a payment processor, booth rental, or a franchise. Payment-terms analysis is mostly irrelevant because groomers are paid at the counter. The documents groomers most need, a service agreement with a no-show and deposit policy, a matted-coat release, a senior or medical-condition release, a vaccination policy, are drafting jobs this skill does not do. Enforceability depends on state law and on how the form is presented and signed; see `../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md` and `../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md`, and have a local attorney review. This skill's output is not legal advice.

## How a groomer makes money with this

- Before signing a lease renewal, have the skill list every cost escalator, personal guarantee, repair obligation and exit clause; rent is one of the largest fixed costs a salon has.
- Before switching grooming software, find the auto-renewal date, the cancellation notice period and the data-export terms.
- Review the merchant agreement for rate-change and early-termination clauses.
- Take the severity list to a one-hour attorney consult instead of paying for a full read.

Example prompt: "Here is the 5-year lease renewal for my salon. I'm the tenant. List every clause that can raise my cost (rent increases, common-area charges, repairs), anything I'm personally guaranteeing, any limit on running a grooming salon there, what I owe if I leave early, and what I should push back on, most serious first. Give me a redline I can send to the landlord's agent after my attorney looks at it."
