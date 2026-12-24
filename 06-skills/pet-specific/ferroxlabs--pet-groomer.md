---
title: pet-groomer (FerroxLabs / foundry-skills)
domain: skills
type: pet-specific
angle: ferroxlabs--pet-groomer
skill_name: pet-groomer
publisher: FerroxLabs (skill metadata author "foundry-skills")
source_url: https://github.com/FerroxLabs/wayland/blob/main/src/process/resources/skills-library/bodies/skills/home-household/pet-groomer/SKILL.md
kind: claude-skill
runs_on: [claude-code, codex, cursor, any-skills-compatible-agent]
requires: [none]
licence: "Apache-2.0 (skill frontmatter); host repo AGPL-3.0"
cost: free
maintenance: "FerroxLabs/wayland 623 stars, last push 2026-12-11 (observed 2026-12-24); skill version 1.0.0"
verification: read-skill-text-partial
unread: "the text after line 80, seen in outline"
jobs: [rebook-and-retain]
grooming_fit: 2
applies_to: [salon, mobile, home-based]
revenue_lever: retention
related: [comparison.md, theneoai--pet-groomer.md, ../../02-pet-grooming/service-menu/, ../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../04-ai/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# pet-groomer (FerroxLabs / foundry-skills)

## What it is

A 480-line `SKILL.md` in the skills library bundled with FerroxLabs' Wayland agent (and mirrored in the same publisher's `murage` repo). It is filed there under `home-household / pet-care`. It is a pet-owner grooming guide, not a business skill. It is listed on [skillsdirectory.com](https://www.skillsdirectory.com/skills/ferroxlabs-pet-groomer) with a Grade A security scan dated 2 September 2026 and an install command (read the skill's files first; a security grade does not replace that) `npx -y skills add FerroxLabs/wayland --skill pet-groomer --agent claude-code`.

## What it does

Answers "how do I groom my pet" questions: coat-type identification, brushing and bathing protocols, nail trimming, ear cleaning, dental hygiene, tool selection, mat removal, grooming schedules, handling anxious pets, and when to use a professional instead of doing it at home.

## Trigger conditions

Its description says to load when a user asks about pet grooming topics in that list, and not to load when the request needs professional specialized advice or is an emergency.

## Inputs and outputs

It tells the agent to ask ten intake questions first (species, breed, coat type, task, current frequency, tolerance, skin conditions, tools on hand, home vs professional, age). Output is a text guide with tables and checklists.

## Tools and connectors required

None.

## Method it encodes

Reference tables rather than a workflow. The most reusable one maps eight dog coat types to shedding level, brushing frequency and professional grooming interval, for example long/flowing and wavy/textured coats (Shih Tzu, Poodle, doodles) every 4 to 6 weeks, short dense and double coats every 6 to 8 weeks, smooth coats every 8 to 12 weeks. A second table covers four cat coat types. It opens with a health note (matting causes skin infection, never use human products, see a vet for pain or lumps). I read the first 80 lines in full and the section list; the remainder follows the same table-and-checklist pattern.

## Quality and depth

Deep for a consumer guide (17 KB), clearly structured, generic in voice. The auto-generated description repeats itself and the "when to use" block is boilerplate, which suggests templated mass production (the same library holds `pet-trainer`, `pet-behaviorist`, `new-pet-guide`, `dog-training-fundamentals`). Nothing about pricing, booking, marketing or running a salon.

## Maintenance, licence and cost

Free. Skill frontmatter says Apache-2.0 while the repository licence is AGPL-3.0; anyone redistributing should resolve that. Repo actively pushed.

## Fit for a grooming business

Low as a growth tool. Two honest uses: (1) the coat-type interval table is a ready seed for a salon's own rebooking-cadence table; (2) it can draft client-education content (aftercare sheets, "how often should my doodle be groomed" posts). The "professional vs DIY" framing is written for owners and occasionally steers them toward doing it themselves, so a salon should edit before publishing anything it produces.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Turn the coat-type table into a rebooking rule: every client leaves with a next date set by coat type. Moving a doodle from an 8-week to a 6-week cycle adds about 2.2 visits a year; at $95 that is roughly $200 per dog per year in sales, before groomer pay (unsourced estimate, illustrative).
- Generate breed-specific aftercare cards that end with the recommended return date.

Example prompt: "Using the coat-type intervals in the pet-groomer skill, write a one-paragraph take-home note for each of these 12 breeds that explains why they need to come back in N weeks and what happens to the coat if they wait longer. Friendly, no scare tactics."
