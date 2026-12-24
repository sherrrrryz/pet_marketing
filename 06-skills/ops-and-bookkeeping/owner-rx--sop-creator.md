---
title: sop-creator (OwnerRx)
domain: skills
type: ops-and-bookkeeping
angle: owner-rx--sop-creator
skill_name: sop-creator
publisher: OwnerRx (owner-rx, community)
source_url: https://github.com/owner-rx/ownerrx-tools/tree/main/skills/sop-creator
kind: claude-skill
runs_on: [claude-code, cowork, any agent via `npx skills add`]
requires: [none; optional `FOUNDER_CONTEXT.md` file with business context]
licence: not stated
cost: free
maintenance: "0 stars, last push 2026-02-26 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [anthropic-operations--process-doc.md, onewave-ai--employee-handbook-builder.md, cluster--anthropic-office-file-skills.md, comparison.md, ../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../02-pet-grooming/safety-animal-handling]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

A community skill (244 lines, about 1,360 words) in [owner-rx/ownerrx-tools](https://github.com/owner-rx/ownerrx-tools/tree/main/skills/sop-creator), a small set of skills the README says was built for the OwnerRx AI Cohort, a program for business owners. Also listed on [skills.sh](https://skills.sh/owner-rx/ownerrx-tools/sop-creator). I read the first half of the skill file in full (execution logic, writing rules and most of the output format).

## What it does

Turns an unstructured description of a routine into a standard operating procedure that someone new could follow, written at a fifth-grade reading level.

## Trigger conditions

Requests for SOPs, process documentation, operational guides, or step-by-step instructions for a repeatable process.

## Inputs and outputs

Input: a process description, typed or dictated loosely. The skill extracts the process name, who performs it, tools, the expected end state and any safety or compliance points, and asks at most five clarifying questions in batches of two or three. If a `FOUNDER_CONTEXT.md` file exists in the project, it reads business name, voice and tools from it. Output: a markdown SOP in a fixed structure: version, date, owner and audience header; purpose; who does this; tools you need; starting requirements checklist; numbered steps with "what you should see" and warnings; quality check; common problems and fixes.

## Tools and connectors required

None.

## Method it encodes

Hard writing constraints, stated as non-negotiable:

- Sentences of 10-15 words at most, common words, jargon explained at first use.
- One action per step; each step starts with a verb.
- The expected result follows each critical step.
- Warnings come before destructive or irreversible actions.
- Quality checks must be measurable, not subjective.
- A common-problems section is mandatory.
- Assume zero prior knowledge; explain why for non-obvious steps; leave screenshot placeholders.
- Never invent steps: only what the owner described or confirmed is documented.
- Version information is required on every SOP.

## Quality and depth

Medium depth, high usability. It is a writing discipline more than process expertise, and the discipline is right for frontline staff. Its examples lean to software tasks ("Click", "Open"). It ends with a self-check list before presenting.

## Maintenance, licence and cost

No licence file is stated in the repository metadata, the repo has no stars, and the last push was about ten months before observation. Treat it as an unmaintained but readable reference; the absence of a licence means reuse rights are unclear.

## Fit for a grooming business

High for the job, with the maintenance caveat. Compared with Anthropic's `process-doc`, this skill writes for the person doing the work instead of for a manager: no RACI, plain words, one action per step, what you should see. That suits a new bather learning kennel-dryer safety or a receptionist learning check-in. Its "never invent steps" rule matters in grooming, where a made-up safety step is worse than a missing one; the owner must supply procedures consistent with trade safety practice (`../../02-pet-grooming/safety-animal-handling`, `../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md`). Good first SOPs: opening and closing, check-in with coat assessment, bathing and drying sequence with dryer limits, sanitation between dogs, bite or injury response, end-of-day cash-up and deposit, van stocking and water and power checks for mobile units.

Because the skill is only instructions and a template, the same rules can be copied as a prompt into any agent if installing an unlicensed, stale skill is unappealing.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Train a new bather faster with written steps, but keep them supervised until you have watched them handle and dry dogs safely.
- Cut redo grooms and incidents by making the safe way the written way.
- Make days off possible for the owner: a closing and cash-up SOP someone else can follow.
- Standardize across locations so quality, and reviews, do not depend on which shop a client visits.

Example prompt: "Create an SOP for cage drying at my salon for a brand-new bather. I'll describe how we do it: towel dry first; check breed, age and health against our no-cage-dry list (short-faced dogs, seniors, puppies, heart or breathing trouble, muzzled or stressed dogs are hand dried only); wire kennel, room air only, never heat; timer that cuts the power at 15 minutes; someone in the room watching the whole time, with a hands-on check every 5 minutes. If a dog pants hard, drools or seems weak: dryer off, dog out, call a vet at once. Ask me anything you need, then write it with warnings and a quality check."
