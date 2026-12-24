---
title: employee-handbook-builder (OneWave AI)
domain: skills
type: ops-and-bookkeeping
angle: onewave-ai--employee-handbook-builder
skill_name: employee-handbook-builder
publisher: OneWave AI (onewave-ai, community)
source_url: https://github.com/onewave-ai/claude-skills/tree/main/employee-handbook-builder
kind: claude-skill
runs_on: [claude-code, cowork, any agent that reads SKILL.md folders]
requires: [none; web search for the state-law check; the docx skill for a formatted document]
licence: MIT
cost: free
maintenance: "onewave-ai/claude-skills 488 stars, last push 2026-12-04 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: cost
related: [cluster--anthropic-human-resources-plugin.md, owner-rx--sop-creator.md, legalzoom--legal-plugin.md, comparison.md, ../../02-pet-grooming/hiring-training-retention/retention-and-culture.md, ../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md, ../../02-pet-grooming/staffing-compensation/tips-handling.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

A single-file community skill (34 lines, about 560 words) in [onewave-ai/claude-skills](https://github.com/onewave-ai/claude-skills/tree/main/employee-handbook-builder), listed on [skills.sh](https://www.skills.sh/onewave-ai/claude-skills/employee-handbook-builder). It is written for a small business with no HR department. I read the whole skill file.

## What it does

Interviews the owner about how the business actually operates, drafts a plain-English employee handbook, marks every section where state or local law commonly differs, and produces an attorney-review list.

## Trigger conditions

Building a first handbook, modernizing an existing one, producing only the essential policies, or extracting what needs a lawyer from an existing draft.

## Inputs and outputs

Input: the owner's answers, section by section (employment basics, pay and timekeeping, time off, conduct, benefits and more), plus the state or states where staff work. Outputs: `employee-handbook.md` to hand to the docx skill, an acknowledgment form, a one-page summary of the ten policies staff ask about most, and a punch list of every state check with section references.

## Tools and connectors required

None. Web search is used to look up current state requirements for the flagged items.

## Method it encodes

- Document the real business, not the aspirational one. A policy the owner admits is not enforced is rewritten to what is enforced or removed, on the reasoning that an ignored written policy is a liability in a dispute.
- Second person, short sentences, concrete examples; each policy says what, why, and what happens otherwise.
- A required backbone includes equal-opportunity and anti-harassment sections, and the harassment reporting path must offer at least two routes.
- State-variable areas get an inline `[STATE CHECK: ...]` marker: sick-leave mandates, final-paycheck timing, meal and rest breaks, pay transparency, marijuana policy, non-compete enforceability, required postings.
- The attorney-review framing must appear inside the deliverable, not only in chat. The skill calls itself "Drafting support, not legal advice".
- Short beats long: a 15-page handbook that fits the business over a 60-page template.
- Multi-state teams are flagged per state.

## Quality and depth

Compact and opinionated, with good judgment about small employers. No reference files, no templates, no state-law content of its own; it depends on the model and on web search for the jurisdiction layer, and it says so.

## Maintenance, licence and cost

MIT; pack pushed three weeks before observation. The skills.sh listing showed low install numbers when seen in search results.

## Fit for a grooming business

High for any groomer with employees, and the best fit in this category for a job Anthropic's plugins do not cover. Grooming-specific policies the owner should add during the interview: tip handling and payout timing, commission calculation and what happens on refunds or redo grooms, tool and equipment responsibility, dress and safety (closed shoes, no dangling jewelry), bite and injury reporting, handling of aggressive or matted dogs, phone and social-media rules including posting client pets, client-ownership and non-solicitation expectations, and scheduling and no-call-no-show rules. Several of those (tips, wage deductions, non-competes) are precisely the areas where state law varies, so the `[STATE CHECK]` list will be long; budget for a real attorney review. See `../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md` and `../../02-pet-grooming/staffing-compensation/tips-handling.md`.

Solo groomers with no staff do not need it. Booth-rental salons should be careful: a handbook that directs independent renters like employees can undermine the contractor relationship; ask counsel.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Prevent expensive disputes: clear written rules on commission, tips, deductions and final pay remove the most common arguments.
- Protect the client list with a lawful, state-appropriate client-ownership policy instead of an unenforceable non-compete.
- Reduce turnover by making expectations and time-off rules predictable (`../../02-pet-grooming/hiring-training-retention/retention-and-culture.md`).
- Arrive at the attorney with a draft and a punch list; pay for an hour or two of review, not a from-scratch document.

Example prompt: "Build an employee handbook for my grooming salon in Arizona: five employees, groomers on commission with an hourly floor, bathers hourly, tips pooled by ticket. Interview me section by section, add policies for bite reporting, matted and aggressive dogs, tool care, and posting client pets on social media, and give me the list of what an Arizona employment attorney must check."
