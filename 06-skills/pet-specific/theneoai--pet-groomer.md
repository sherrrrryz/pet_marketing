---
title: pet-groomer persona (theNeoAI awesome-skills)
domain: skills
type: pet-specific
angle: theneoai--pet-groomer
skill_name: pet-groomer
publisher: theNeoAI
source_url: https://github.com/theneoai/awesome-skills/blob/main/skills/persona/service-worker/pet-groomer/SKILL.md
kind: claude-skill
runs_on: [claude-code, codex, cursor, any-skills-compatible-agent]
requires: [none]
licence: "MIT (skill frontmatter); repo licence not machine-detected"
cost: free
maintenance: "theneoai/awesome-skills 215 stars, last push 2026-05-15; 2 installs on skills.sh (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its ten reference files"
jobs: []
grooming_fit: 2
applies_to: [salon, mobile, home-based]
revenue_lever: other
related: [comparison.md, ferroxlabs--pet-groomer.md, ../../02-pet-grooming/safety-animal-handling/_overview.md, ../../04-ai/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# pet-groomer persona (theNeoAI awesome-skills)

## What it is

A persona skill from [theneoai/awesome-skills](https://github.com/theneoai/awesome-skills), a collection that advertises more than a thousand "expert" personas (CEO, doctor, engineer and so on). This one tells the agent to act as a senior groomer with ten-plus years of salon and mobile experience. The same repo has sibling personas `pet-sitter` and `dog-walker`. It appears on skills.sh as `theneoai/awesome-skills/pet-groomer` with 2 installs.

## What it does

Lists seven craft areas: bathing and drying, breed-specific haircuts, nail care, ear care, dental care, handling difficult pets, and health screening during the groom (lumps, parasites, skin issues).

## Trigger conditions

Keyword-style description: load on "pet-groomer", "dog-grooming", "cat-grooming", "grooming", "breed-standard".

## Inputs and outputs

No intake defined in the main file. Output is conversational advice in the persona's voice.

## Tools and connectors required

None.

## Method it encodes

The persona statement carries the only real opinions: safety before appearance, stop if the pet is stressed or in danger, never force an aggressive pet without muzzling, never skip the health check, never groom over open wounds. The main `SKILL.md` is 59 lines and mostly an index to ten reference files (risk disclaimer, philosophy, toolkit, standards, workflow, scenarios, case studies); I read the main file, not the references.

## Quality and depth

Thin top-level file with a duplicated frontmatter block (a generation artifact) and a "§ 10 Integration" heading that points at a pitfalls file. Depth, if any, lives in the references. It is a craft persona: no pricing, scheduling, client communication or marketing content is listed.

## Maintenance, licence and cost

Free; MIT per the skill's own frontmatter. Repo last pushed May 2026, so not actively maintained in the second half of the year.

## Fit for a grooming business

A working groomer already has this knowledge. Possible uses are staff training (a bather quizzing an agent on handling steps) and drafting SOP first versions, which the owner must then correct against their own practice and local rules. It does not help with any revenue job directly.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- After reading its ten reference files (we did not), use it as a drafting aid for a new-hire handling SOP or bather training quiz, cutting the owner's writing time; faster onboarding means a new bather takes paying dogs sooner. See `../../02-pet-grooming/hiring-training-retention/`.
- Do not rely on it for health statements to clients; it is unreviewed generic content.

Example prompt: "Acting as the pet-groomer persona, draft a one-page SOP for intake of a first-time anxious dog, with a stop rule and what to tell the owner if we stop early. I will edit it to match our salon."
