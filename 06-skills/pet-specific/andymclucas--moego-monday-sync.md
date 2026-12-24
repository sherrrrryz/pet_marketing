---
title: moego-monday-sync (a working groomer's private project skill)
domain: skills
type: pet-specific
angle: andymclucas--moego-monday-sync
skill_name: moego-monday-sync
publisher: andymclucas (project repo for a grooming salon in Brisbane, Australia)
source_url: https://github.com/andymclucas/Barkinbeautiful/blob/main/.claude/skills/moego-monday-sync/SKILL.md
kind: claude-skill
runs_on: [claude-code]
requires: [MoeGo report export (.xlsx), the project's own database and scripts]
licence: not stated (no licence file - not reusable without permission)
cost: free to read
maintenance: "0 stars, last push 2026-12-23 (observed 2026-12-24) - actively used"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: capacity
related: [comparison.md, moego--open-api-and-ai.md, bdunk881--gingr.md, ../../04-ai/no-code-workflows/grooming-software-integration-access.md, ../../02-pet-grooming/capacity-scheduling/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# moego-monday-sync (a working groomer's private project skill)

## What it is

A 671-line project-level Claude Code skill in the public repository of a real grooming salon that is building its own booking system and migrating off MoeGo. It is not a product and carries no licence, so it cannot be copied. It is recorded because it is the single most detailed piece of grooming-software integration knowledge found in any skill, and because of what it reveals: an owner with a developer on hand reconciles MoeGo data from **spreadsheet exports**, not from an API.

## What it does

Every Monday it pulls MoeGo's appointment report, compares it with the salon's own system, and produces a divergence report: bookings MoeGo has that the new system lacks, and dogs cancelled in MoeGo that still show as live. An accompanying script can apply cancellations in one transaction; creating appointments is done by a reviewed, hand-written script per run.

## Trigger conditions

A weekly schedule, or any request to sync, migrate or reconcile MoeGo.

## Inputs and outputs

Input: a MoeGo export file. Output: a report by default; writes only with an explicit apply flag and a person present.

## Tools and connectors required

The repo's own Node scripts and database. No MoeGo API key is used, which is consistent with MoeGo's API being issued through an account manager rather than self-service (see [moego--open-api-and-ai.md](moego--open-api-and-ai.md)).

## Method it encodes

Hard-won rules, stated with the incident that produced each one:

- Report first, write never by default. A dry run is the normal mode.
- Separate windows for separate jobs. Missing and cancelled bookings are checked across the whole three-week pull; field-level differences only for the first fortnight, because those need a human to judge. A single short window had created a rolling blind spot that hid 29 future bookings in one week.
- Match on pet and client and date together. Matching on pet name and date alone cancelled the wrong owner's dog in testing, because two dogs with the same name were booked the same day.
- Hold back anything already in progress. A dog that has been checked in is at the salon, so a cancellation in the source system is stale.
- Which export matters: the appointment-schedule report carries a scheduled time; the older appointment-list export did not, which had made creating appointments impossible.

## Quality and depth

Excellent as engineering notes: specific, dated, self-correcting, with numbered "traps". It is entirely specific to one salon's data model. It contains client names in its examples, which is a privacy lapse in a public repo and another reason not to redistribute it.

## Maintenance, licence and cost

Pushed the day before observation. No licence.

## Fit for a grooming business

Not installable by anyone else. Its value is as a specification for a reusable "grooming software export reconciler" skill, and as a warning list for anyone building an agent that writes to a grooming calendar: name collisions, stale cancellations, look-ahead windows and missing time fields will bite.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Indirectly: a board that is wrong three weeks out causes double bookings, wrong staffing and bad rebooking quotes. If you run two systems during a migration, reconcile weekly over the full booking horizon, not just the next few days.
- If you hire someone to connect an AI agent to your calendar, hand them the five rules above as acceptance criteria before any write access is switched on.

Before you upload either file, delete every column except pet name, client name, date, time and status.

Example prompt (for a generic agent with a MoeGo export): "Compare this MoeGo appointment-schedule export with this Google Calendar export for the next 21 days. Match on pet name, client name and date together. List bookings in one and not the other, and cancellations that still show as live. Report only, change nothing."
