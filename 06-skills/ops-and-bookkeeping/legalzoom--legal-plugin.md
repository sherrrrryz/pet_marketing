---
title: LegalZoom plugin (review-contract, attorney-assist)
domain: skills
type: ops-and-bookkeeping
angle: legalzoom--legal-plugin
skill_name: legalzoom (review-contract command, attorney-assist skill)
publisher: LegalZoom
source_url: https://github.com/legalzoom/claude-plugins/tree/main/plugins/legalzoom
kind: claude-plugin
runs_on: [claude-code, cowork, claude-ai]
requires: [LegalZoom connector; LegalZoom Business Attorney Plan for attorney consultations]
licence: not stated
cost: free plugin; attorney plan quoted in the skill at $43.17/mo, billed $259 every 6 months (as written in the skill text on 2026-12-24)
maintenance: "1 star, last push 2026-11-06 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [anthropic-small-business--contract-review.md, cluster--anthropic-legal-plugin.md, comparison.md, ../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md, ../../02-pet-grooming/insurance-liability/incident-legal-exposure.md, ../../02-pet-grooming/no-shows-deposits/policy-design.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

LegalZoom's plugin in the official Claude Code marketplace ([repo](https://github.com/legalzoom/claude-plugins)). It has one command, `/review-contract`, and one skill, `attorney-assist`, backed by LegalZoom's hosted MCP server at `https://www.legalzoom.com/mcp/claude/v1`. I read the plugin README and the first part of `attorney-assist` (350 lines); I did not open the `review-contract` command file.

## What it does

- `/review-contract`: per the README, analyzes an uploaded PDF or DOCX or pasted text and returns risk-scored findings with suggested redlines.
- `attorney-assist`: checks whether the user's LegalZoom plan includes attorney consultations, matches a consultation topic and attorney, shows availability and books a consultation, passing the conversation and analysis to the attorney.

## Trigger conditions

The user asks about lawyers or legal help, or a contract review turns up high risks or low-confidence findings.

## Inputs and outputs

A contract or a legal question in; AI findings, and a booked attorney consultation with context attached, out.

## Tools and connectors required

The LegalZoom connector must be enabled. Attorney consultations require the Business Attorney Plan; the skill text describes it as including 30-minute consultations on new matters, attorney review of documents up to 10 pages, and a short attorney-drafted letter.

## Method it encodes

- A strict no-simulation rule: if any LegalZoom tool call fails, the workflow stops. The agent may not invent entitlement results, availability slots or confirmations, and may not produce output that imitates a LegalZoom system response. Different error codes get different handling (authentication errors stop without retry; timeouts retry).
- Entitlement is checked first. If the user has no plan, the skill presents the plan and price and is instructed not to use urgency or limited-time language.
- The handoff preserves context so the attorney does not start from zero.
- The plugin states it does not provide legal advice and that AI analysis needs professional review.

## Quality and depth

`attorney-assist` is long and operationally careful. It is also a sales channel for a paid plan, and the text reads accordingly; the anti-pressure rules are a reasonable mitigation. No licence is stated for the repo.

## Maintenance, licence and cost

Last push about seven weeks before observation. The plan price above is what the skill text displays, not a price I verified on LegalZoom's site; check current pricing.

## Fit for a grooming business

This is the only item in the category that connects an owner to a licensed attorney, and that is exactly where groomers need a human: client-facing legal documents. A no-show and deposit policy, a grooming service agreement, a matted-coat or senior-pet release, a photo release, an employee handbook and a booth-rental agreement can all be drafted by an agent, but whether they hold up depends on state law. A sensible flow is: draft with the `docx` skill using the trade guidance in this knowledge graph (`../../02-pet-grooming/no-shows-deposits/policy-design.md`, `../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md`), then use a short attorney review. LegalZoom's attorney network is general business law; there is no indication of pet-industry specialization, so brief the attorney on the specifics. A local attorney or your insurer's risk resources may serve equally well; the plugin simply shortens the path.

A waiver does not replace insurance or safe handling, and in many places cannot excuse negligence; see `../../02-pet-grooming/insurance-liability/incident-legal-exposure.md`.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Get the no-show and card-on-file policy reviewed once, have each client accept it in writing, and have a person check each charge before it goes through (`../../02-pet-grooming/no-shows-deposits/cost-of-no-shows-math.md`).
- Have the matted-coat and medical-condition releases checked so they do what you think they do.
- Before signing a lease or franchise agreement, pair AI review with a 30-minute consult on the flagged clauses.
- Keep legal spend predictable instead of paying hourly for first reads.

Example prompt: "Here is my draft grooming service agreement with a 24-hour cancellation fee, card-on-file consent and a matted-coat release. I'm in Colorado. Review it, list the clauses most likely to cause trouble, and if my plan allows, set up an attorney consultation and pass along this draft and your findings."
