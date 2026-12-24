---
title: prospecting and cold-email (coreyhaines31/marketingskills)
domain: skills
type: lead-handling-and-sales
angle: cluster--coreyhaines31-prospecting-and-cold-email
skill_name: prospecting, cold-email
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/prospecting
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none required; refers to Apollo, Clay, ZoomInfo, Sales Navigator, Google Maps, email-sending tools]
licence: MIT
cost: free (data and sending tools are separate paid products)
maintenance: "prospecting v1.10.0, cold-email v2.4.0; repo 68.2k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 12 reference files"
jobs: [reviews-and-referrals]
grooming_fit: 2
applies_to: [salon, mobile, multi-location]
revenue_lever: referral
related: [comparison.md, cluster--b2b-prospecting-data-plugins.md, coreyhaines31--sales-enablement.md, ../../05-lead-conversion/general/calling-texting-compliance/_overview.md, ../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/_overview.md, ../../01-marketing/referrals-word-of-mouth/]
sourcing: web-researched
last_updated: 2026-12-24
---

# prospecting and cold-email (coreyhaines31/marketingskills)

## What it is

The two outbound skills in Corey Haines' pack. Sources: [prospecting/SKILL.md](https://raw.githubusercontent.com/coreyhaines31/marketingskills/main/skills/prospecting/SKILL.md) (about 25k characters, twelve reference files including `local-prospecting.md` and `compliance.md`) and [cold-email/SKILL.md](https://raw.githubusercontent.com/coreyhaines31/marketingskills/main/skills/cold-email/SKILL.md) (about 25k characters, thirteen reference files covering deliverability, follow-ups, personalization, reply handling and experiment design). I read both section structures, the prospecting branch table and the opening of the local-prospecting reference.

## What it does

`prospecting` builds and qualifies a target list: define the ICP, discover candidates, qualify, score, output a lead sheet. `cold-email` writes and runs B2B cold outbound: openers, follow-up sequences, sender setup, deliverability, multichannel cadence, reply handling and result reading.

## Trigger conditions

`prospecting`: finding and qualifying prospects for outbound, who to target first, which signal matters. `cold-email`: writing or diagnosing B2B cold outbound and its deliverability.

## Inputs and outputs

Inputs: what you sell, to whom, where. Outputs: a chat table or CSV lead sheet with a qualification reason per row; email copy, subject lines, a follow-up sequence, a sending checklist and an experiment plan.

## Tools and connectors required

None to run. Real use needs a data source and a sending tool; the prospecting skill points to licensed data and forbids scraping LinkedIn.

## Method it encodes

- **Four branches chosen at intake:** SaaS, non-SaaS B2B, Local SMB, and demand-signal (first customers). The Local SMB branch is for someone *selling to* local businesses: it qualifies shops, gyms, salons and clinics on activity, proximity and website status (no site / social only / weak site), sourced from Google Maps, Yelp and directories.
- **Five phases** with compliance guardrails and a quality check before any list is finalized.
- **Cold email rules stated in the description itself:** send from secondary domains, verify lists first, turn off open tracking, stop every channel when a prospect replies, and avoid recognizable AI phrasing.
- Write like a peer, one low-friction ask, personalization that connects to the problem, and treat sends as experiments with sample-size discipline.

## Quality and depth

Among the deepest skills in the pack, versioned and evaluated. Strictly business-to-business.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

Low for the core grooming job. A groomer's customers are households, and cold email or cold text to consumers is both ineffective and legally risky (see `../../05-lead-conversion/general/calling-texting-compliance/_overview.md`). The Local SMB branch points the wrong way: it treats a salon as the *prospect*. It is, in fact, the playbook marketing agencies use to find groomers to sell to, which is worth knowing when those emails arrive. The narrow legitimate use is partner outreach: building a list of vets, trainers, daycares, pet stores, breeders, rescues, apartment managers and realtors within the service area and writing a short peer-to-peer note proposing a referral arrangement. For that, the list discipline (active business, proximity, a named decision-maker) and the one-ask email format transfer well.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Use the Local SMB branch to list every vet clinic, trainer, daycare and pet-friendly apartment complex within your service radius, with the manager's name and a reason each is a fit.
2. Use `cold-email` for a three-touch partner sequence: one sentence about who you are, one concrete offer (new-puppy first-groom card for their clients, valid once the puppy's own vet says its vaccines allow it), one ask (a ten-minute call or dropping off cards). Include your mailing address and an opt-out, and check Canada's consent rules. The offer goes to pet owners, never to a vet clinic or its staff.
3. Track replies per segment; mobile groomers should start with apartment and HOA managers, salons with vets and trainers. Referral mechanics are in `../../01-marketing/referrals-word-of-mouth/`.

Example prompt: "Use the local branch. List vet clinics and dog trainers within 8 miles of ZIP 78704 that are clearly active, with the owner or practice manager where public. Then write a 70-word first email offering their new-puppy clients a free intro bath with us once their vet says vaccines allow it, and two follow-ups. Include my mailing address and an opt-out line. No reward to the clinic."
