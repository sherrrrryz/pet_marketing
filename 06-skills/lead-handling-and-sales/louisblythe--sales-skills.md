---
title: Sales-Skills pack (louisblythe / Apparate)
domain: skills
type: lead-handling-and-sales
angle: louisblythe--sales-skills
skill_name: Sales-Skills (122 skills, including objection-handling, appointment-booking, lead-qualification, callback-scheduling, ghost-recovery-sequences, meeting-confirmation-reminder-logic, handoff-detection)
publisher: louisblythe (built by Apparate)
source_url: https://github.com/louisblythe/Sales-Skills
kind: skill-pack
runs_on: [claude-code, cursor, codex, gemini-cli]
requires: [none]
licence: not stated
cost: free
maintenance: "256 stars, last push 2026-11-17 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--sales-enablement.md, anthropic-sales--handle-objection.md, othmantmoulik--ai-setter.md, ../../05-lead-conversion/general/objection-handling/_overview.md, ../../05-lead-conversion/general/front-desk-training-and-accountability/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Sales-Skills pack (louisblythe / Apparate)

## What it is

A community pack of 122 `SKILL.md` folders that, by its own README, adapts Corey Haines' marketingskills for B2B sales and is aimed at SDRs, account executives and revenue leaders. Install per skill with `npx skills add louisblythe/Sales-Skills --skill <name>`. Source: [repo](https://github.com/louisblythe/Sales-Skills). I read the README opening, the first 80 of the 122 skill names, and the frontmatter and section structure of `objection-handling` (about 9.9k characters) and `appointment-booking` (about 9.7k characters). The repo carries no licence file. The alirezarezvani/claude-skills sales-adjacent skills (`sales-engineer`, `revenue-operations`, `deal-desk`) were also checked and are noted in the overview rather than given a file: they are SaaS finance and pre-sales tools with no lead-conversation content.

## What it does

Two kinds of skill sit side by side. One kind coaches a human seller: discovery, active listening, building rapport, closing, negotiation, objection handling. The other kind is design guidance for a *sales bot*: appointment booking, lead-qualification logic, intent detection, callback scheduling, conversation memory, handoff detection, ghost-recovery sequences, meeting confirmation and reminder logic, negative-sentiment de-escalation, channel fallback, compliance handling, out-of-scope requests.

## Trigger conditions

`objection-handling`: when the user wants to address prospect concerns or mentions pushback, "they said no", or common objections. `appointment-booking`: building or improving a sales bot's calendar integration and autonomous scheduling.

## Inputs and outputs

Inputs: a description of the selling situation or the bot being built. Outputs: frameworks, example responses, flow designs and practice exercises in markdown. No scripts or connectors.

## Tools and connectors required

None.

## Method it encodes

- **Objection handling:** objections are information; understand before responding; validate before countering; stay non-defensive. The LAER sequence (listen, acknowledge, explore, respond). Sections for price, timing, trust / risk, need and authority objections; surfacing hidden objections; preventing objections through early discovery and clear expectations; a don't list (arguing, defending, discounting immediately, talking over); five practice drills including role-play and an objection journal.
- **Appointment booking for bots:** reduce friction, respect time, confirm and remind, fail gracefully. Conversation-based versus link-based booking; availability rules; time-zone handling; meeting types (discovery call, demo); round-robin, territory and skill-based routing; a reminder sequence; edge cases (no availability, rescheduling, cancellation); no-show handling.

## Quality and depth

Broad and medium-depth. It reads as a textbook: correct, generic, with little that is specific to any tool or trade and no evals. The sheer number of narrowly named skills (for example separate skills for objection recognition, objection handling and objection-pattern learning) makes it hard to know which to load.

## Maintenance, licence and cost

Free; 256 stars; last pushed five weeks before observation; licence not stated, so reuse terms are unclear.

## Fit for a grooming business

Marginal. The human-coaching skills are the more transferable half: LAER and the practice drills are a ready-made front-desk training block, and "don't immediately discount" is the right instinct for price shoppers. The bot-design half assumes B2B meetings (demos, executives, round-robin between reps, time zones), most of which does not apply to a neighborhood salon. A groomer building a chat booking flow gets more usable rules from [ai-setter](othmantmoulik--ai-setter.md) and the [community receptionist skills](cluster--community-receptionist-skills.md). Compared with [sales-enablement](coreyhaines31--sales-enablement.md), which builds an objection sheet for *your* business, this pack teaches the general technique.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Read each skill file in full before loading it, and keep that copy. Then load `objection-handling` and run its role-play drill with front-desk staff for ten paid minutes a week, using your real objections (price, wait time, deposit).
2. Start the objection journal it recommends: one line per objection heard, what was said, whether they booked. After a month you have the data to write your own script sheet.
3. Use the no-show and reminder sections of `appointment-booking` as a checklist against your booking software's settings.

Example prompt: "Using LAER, role-play a caller who says $95 for a small-dog groom is too much. Play the caller, let me answer, then score my reply on listen, acknowledge, explore and respond, and show a better version that doesn't discount."
