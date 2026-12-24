---
title: product-marketing context (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--product-marketing
skill_name: product-marketing
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/product-marketing
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [file-system access to write .agents/product-marketing.md]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.4.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--marketing-plan.md, coreyhaines31--offers.md, cluster--alirezarezvani-c-level-advisors.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# product-marketing context (coreyhaines31/marketingskills)

## What it is

The foundation skill of Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/product-marketing) (main file and brand-voice reference, both in full). It creates and maintains one context document that nearly every other skill in the pack reads before asking questions.

## What it does

Captures positioning in a single versioned file at `.agents/product-marketing.md`. Its 15 sections cover what the business sells, who it is for, problems, competitors, differentiation, objections, switching, customer language, brand values and voice, proof, goals, optional ad notes and a log of learnings.

## Trigger conditions

Starting a new project, creating or updating the context document, asking what belongs in it, checking whether positioning or the ideal customer is clear enough, or logging what was learned.

## Inputs and outputs

Two paths: auto-draft from an existing codebase (README, landing pages, copy) and correct it, or a section-by-section interview. Output is the markdown file with a version number and changelog. A multi-client layout (`.agents/brands/<slug>/`) supports agencies.

## Tools and connectors required

None beyond a folder to write in. In a pure chat client the document would have to be pasted back each session.

## Method it encodes

Ask once, reuse everywhere. Interview one section at a time rather than dumping all questions. Push for the customer's exact words over polished descriptions, because verbatim phrases make later copy land. Keep objections and "who this is not for" alongside the ideal customer. Version the file and record what changed and why.

Parts worth knowing:

- **Brand values** each state what they cost the business, which separates a real value from a slogan.
- **Brand voice** is built from 10 to 20 real writing samples, as a table of what each trait means and does not mean, with tone by situation. The owner confirms it.
- **Paid ads** (optional) records a target cost, a hard limit, and what an agent may not do without approval.
- **Learnings** keeps about 20 active findings, each with its evidence and status.

## Quality and depth

About 2,500 words with a brand-voice reference file and evals. It is a simple, well-designed pattern and the main reason the pack's other skills feel consistent. Personas are marked B2B only, and several fields assume companies as customers.

The gap for a groomer: no section holds a service menu, prices by size and coat, service area, policies, weekly capacity or permission to text and email clients. Add them yourself.

## Maintenance, licence and cost

MIT, free, actively maintained. The same pattern is copied in other packs (alirezarezvani's `marketing-context`, digital-marketing-pro's brand profile).

## Fit for a grooming business

High, with re-labelling. The skill recommends drafting from a codebase, which a groomer does not have, so ask for the interview and feed it the website text, Google reviews and price list. Replace company fields with household ones: neighbourhoods served, breeds and coat types, owner types (doodle owners on a six-week cadence, seniors' dogs, anxious dogs). The customer-language section is where review quotes go. `jobs` is empty because the file earns nothing by itself; it makes every later skill ask fewer questions and write in the salon's real voice. It is good groundwork for a groomer growth agent once the missing sections are added. Leave a blank rather than let the agent guess a value, cost or proof point.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Spend 30 minutes once building the file; every later campaign, offer and price letter starts from true facts instead of generic pet copy.
- Paste the 30 best reviews so messaging uses clients' own phrases.
- Record objections ("too expensive", "my dog hates groomers") and the answers that work at the front desk.

Example prompt: "Build my marketing context file by interview. I am a home-based groomer, no website code to read. I will paste my service menu, prices, 25 Google reviews and my cancellation policy. Treat 'target audience' as pet households, not companies, and skip B2B personas. Add sections for service menu and prices by size, service area, policies, weekly capacity and contact permission. Leave blanks where I have not told you."
