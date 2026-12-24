---
title: sales-enablement (coreyhaines31/marketingskills)
domain: skills
type: lead-handling-and-sales
angle: coreyhaines31--sales-enablement
skill_name: sales-enablement
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/sales-enablement
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "skill v2.4.5; repo 68.2k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its six reference files"
jobs: [convert-leads, raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-sales--handle-objection.md, coreyhaines31--revops.md, cluster--coreyhaines31-prospecting-and-cold-email.md, ../../05-lead-conversion/general/objection-handling/_overview.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/general/front-desk-training-and-accountability/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# sales-enablement (coreyhaines31/marketingskills)

## What it is

The sales-collateral skill in a heavily starred community marketing pack (68.2k stars when observed), installed with `npx skills add coreyhaines31/marketingskills`. Source: [SKILL.md](https://raw.githubusercontent.com/coreyhaines31/marketingskills/main/skills/sales-enablement/SKILL.md) (about 21k characters) plus six reference files (`objection-library.md`, `cold-call-scripts.md`, `demo-scripts.md`, `deck-frameworks.md`, `one-pager-templates.md`, `win-loss-analysis.md`) and an `evals.json`. I read the section structure and the objection-handling section in full; reference files by name only.

## What it does

Produces what a seller says or hands over: pitch decks, one-pagers, objection-handling documents, battle cards, demo scripts and talk tracks, ROI calculators, sales case studies, proposal templates and playbooks.

## Trigger conditions

When the user wants sales collateral, asks what to give a rep or champion, or asks how to answer an objection or make the case. It hands public comparison pages, buyer research, website copy, cold email and offer design to sibling skills.

## Inputs and outputs

Inputs: product, buyer, deal situation, and proof (case studies, numbers). Outputs: markdown documents and scripts; objection handling comes in two formats, a one-screen quick-reference table for live calls and a detailed training document with talk tracks and role-play scenarios.

## Tools and connectors required

None. Pure instruction skill.

## Method it encodes

- **Five principles:** sales uses what sales trusts; situation-specific beats generic; scannable beats comprehensive; tie everything to business outcomes; only claims a rep can defend.
- **Objection categories:** price, timing, competition, authority, status quo, technical.
- **Per-objection record:** the statement exactly as heard, why they say it, the response approach, a proof point, and a follow-up question.
- **Live-deal mode:** when given one objection from a real conversation, answer that conversation: pin down who said what and what happens next, name the likely concern, give one response usable as written, use only defensible proof, and say when *not* to fight because the fit is genuinely wrong.
- **Feedback loop:** log live objections; they feed the library and win-loss analysis.
- Refuses to invent a stat, a customer or a competitor's number, and warns against repeating a buyer's claim about a competitor as fact ("half the price" may not be the same scope).

## Quality and depth

Deep, well organized, versioned, with evals. Compared with Anthropic's [handle-objection](anthropic-sales--handle-objection.md) it is the better *builder* of a reusable script bank, where Anthropic's is the better *grounder* in CRM evidence. About two thirds of it (decks, ROI calculators, demo scripts, proposals) is B2B SaaS.

## Maintenance, licence and cost

MIT, free, very actively maintained (version 2.4.5, push two days before observation).

## Fit for a grooming business

Useful for one thing and useful for it immediately: building the front-desk objection sheet and call talk tracks. The quick-reference table format is exactly what a receptionist needs taped next to the phone, and the "when not to fight" rule matches the bad-fit guidance in `../../05-lead-conversion/general/lead-qualification-and-bad-fit/_overview.md`. The "same scope?" warning is the right answer to a cheaper-competitor comparison (does their price include dematting, nails, a hand scissor finish?). The "technical" category maps to safety and handling questions. Decks, ROI calculators and demo scripts are irrelevant unless the business is selling franchises or corporate accounts. The skill has no notion of consumer emotion around a pet; layer `../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/_overview.md` on top.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Give it your price list, policies (deposit, matting, late fee) and five strong reviews; ask for a one-screen objection table covering price, wait time, deposit, "I'll ask my partner", a past bad experience, and "I just bathe him at home".
2. Ask for the detailed version with role-play scenarios and use it for 15 minutes of front-desk practice weekly; scoring rubric in `../../05-lead-conversion/general/front-desk-training-and-accountability/_overview.md`.
3. Ask for a one-page leave-behind for vets and pet stores that explains who you are a good referral for.

Example prompt: "Build me a one-screen objection table for a grooming salon front desk: the objection as clients actually say it, why they say it, a two-sentence response, one proof point from these reviews, and a follow-up question that leads to booking. Include when we should let the client go."
