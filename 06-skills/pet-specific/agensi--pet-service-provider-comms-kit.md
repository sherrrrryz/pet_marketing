---
title: Pet Service Provider Comms Kit (Agensi)
domain: skills
type: pet-specific
angle: agensi--pet-service-provider-comms-kit
skill_name: pet-service-provider-comms-kit
publisher: Ahmed Albadri, distributed on agensi.io
source_url: https://www.agensi.io/skills/pet-service-provider-comms-kit
kind: claude-skill
runs_on: [claude-ai, claude-code, chatgpt, codex, cursor, vscode, any-mcp-client]
requires: [Agensi MCP server with OAuth sign-in]
licence: not stated
cost: free (listing); the listing's FAQ also mentions purchasing, so confirm at install
maintenance: "version 1.0, last updated 2026-12-12, 4 uses, no ratings (observed 2026-12-24)"
verification: listing-only
jobs: [rebook-and-retain, reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, ai-hive--pet-grooming-portfolio-builder.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../03-pet-marketing/reviews-and-reputation/_overview.md, ../../02-pet-grooming/safety-animal-handling/_overview.md, ../../04-ai/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Pet Service Provider Comms Kit (Agensi)

## What it is

A client-communication skill for pet businesses, listed on [agensi.io](https://www.agensi.io/skills/pet-service-provider-comms-kit) under Business & Operations. Of everything found, it is the closest to something a groomer would use daily. I could read the listing only; Agensi serves skills through its own MCP server after sign-in, so the skill text is not public. The same marketplace also lists a consumer `pet-care-routine` skill, which is for owners and not catalogued.

## What it does

Per the listing, it drafts five kinds of message:

- Grooming report cards covering coat condition and mood, without diagnosing health issues.
- Incident reports that describe behaviour factually without labelling the animal.
- Intake forms for vaccine records and emergency vet contact.
- Daily boarding and daycare updates (meals, play).
- Training summaries with at-home exercises.

## Trigger conditions

When a groomer, daycare or boarding operator, or trainer needs to write up a session or incident for an owner.

## Inputs and outputs

Input: a plain description of what happened. Output: a structured, ready-to-send message in the right format.

## Tools and connectors required

The Agensi MCP server with OAuth. There is no connection to grooming software, so the message has to be copied into MoeGo, Gingr, SMS or email by hand.

## Method it encodes

Two rules are visible from the listing and both are the right ones for this trade: observe, do not diagnose (a groomer notes "red, warm skin under the left ear" and suggests a vet visit, never names a condition); and describe behaviour, do not label ("snapped twice when the dryer started", not "aggressive"). These match groomer scope-of-practice and liability concerns. How the skill structures each document, and whether it includes a rebooking prompt, cannot be confirmed without the text.

## Quality and depth

Unknown depth: the listing describes a prompt-based skill with no external API, and its FAQ says a manager should review the output. No deeper public source exists. Four uses and no ratings mean no evidence of field testing. The listing says it passed a security scan on 2026-08-28 and had a human review. The free-versus-purchase inconsistency on the page is a small warning about listing accuracy.

## Maintenance, licence and cost

Version 1.0, updated twelve days before observation. Licence not stated. Distribution depends on Agensi staying up.

## Fit for a grooming business

Medium. The subject is right for any groomer, but the text cannot be read before sign-in and nothing shows it beats a good prompt, so I score it 3 until someone reads it. Report cards are a proven retention and review tool, and most groomers skip them because writing one per dog takes time. Incident wording is where owners get into trouble. A groomer would still need to add their own next-appointment line and review link. Suits every business type; for multi-location it gives consistent wording across staff.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Send a report card after every normal groom, ending with the recommended return date. Add a rebooking link only for clients with a recorded written opt-in to marketing texts who have not replied STOP. If anything went wrong, send no card until a person has spoken to the owner. If report cards lift on-the-spot rebooking from 40 to 55 percent for a salon doing 120 grooms a month at $85, that is 18 more pre-booked visits a cycle (unsourced estimate, illustrative).
- Send review requests as a separate message, in the same words to every opted-in client, not only the ones whose dog had an easy day. Picking happy clients is review gating. Pause all automatic messages while an injury or complaint is open.
- After an incident: get the animal care first, phone the owner, and call your insurer the same day. Then have a manager check the written report: facts only, with no blame, no promise to pay and no "she is fine".

Example prompt: "Bella, 4-year-old goldendoodle, full groom. Matting behind ears and armpits, shaved those areas short. Calm for bath, nervous for nails, took two breaks. Slight redness under left ear. Write the report card. Recommend 5 weeks, include no offers, and suggest the owner have a vet look at the ear without naming a condition."
