---
title: gingr integration skill (bdunk881 / AutoFlow)
domain: skills
type: pet-specific
angle: bdunk881--gingr
skill_name: gingr
publisher: bdunk881 (paperclipai repo, written for an "AutoFlow" agent platform)
source_url: https://github.com/bdunk881/paperclipai/blob/dev/skills/gingr/SKILL.md
kind: claude-skill
runs_on: [claude-code, any-skills-compatible-agent]
requires: [Gingr API key and facility subdomain]
licence: not stated (no licence file)
cost: free to read; needs a Gingr subscription
maintenance: "0 stars, last push 2026-08-22, default branch dev (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 60, seen in outline"
jobs: [rebook-and-retain, fill-the-book, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: retention
related: [comparison.md, gingr--partner-api.md, andymclucas--moego-monday-sync.md, cluster--veterinary-skills.md, ../../04-ai/no-code-workflows/grooming-software-integration-access.md, ../../02-pet-grooming/recurring-revenue-programs/]
sourcing: web-researched
last_updated: 2026-12-24
---

# gingr integration skill (bdunk881 / AutoFlow)

## What it is

A 219-line skill that teaches an agent how to work with Gingr, the boarding, daycare, grooming and training management platform. It is the only community skill found that targets a pet-care software API by name. It lives in a personal repository with no stars and no licence, written for the author's own automation platform, so treat it as a reference design and not as a supported product.

## What it does

Describes Gingr's data model and a set of event-driven routines: reservation confirmation with vaccine check, pre-arrival vaccine verification, check-in and check-out report cards with owner updates, daycare pass and package depletion outreach, capacity and waitlist management, recurring weekly daycare, holiday peak booking cadence, and grooming reminders on a 4 to 8 week recurrence. It also mentions pushing revenue to QuickBooks.

## Trigger conditions

When an agent needs to read or write Gingr data for a non-clinical pet-services business. It tells the agent to use an ezyVet skill for veterinary clinics and Square for pet retail.

## Inputs and outputs

Inputs: API key and subdomain per facility; event or schedule triggers. Outputs: messages to owners, updated records, reports.

## Tools and connectors required

Direct HTTPS calls to Gingr's REST API. Without a key the skill is only documentation.

## Method it encodes

An entity table (owner, pet, reservation, service, room or run, daycare pass, package, membership, sale, payment, vaccine record, behaviour note, emergency contact, vet, feeding and medication schedule) and the business logic around each. The opinions that matter: vaccine compliance gates boarding and daycare access; capacity is a hard limit, so occupancy and waitlist are daily routines; holidays run at several times normal demand and need an advance-booking push; pass depletion is the renewal trigger; behaviour notes are a staff-safety field.

One caution from cross-checking: the skill gives the auth header as `X-Gingr-API-Key`, while Gingr's own published API specification (v1.9.5, read 2026-12-24) defines the header `X-Api-Key`. Verify every endpoint and header against the vendor spec before use; see [gingr--partner-api.md](gingr--partner-api.md).

## Quality and depth

Good domain modelling and a sensible list of routines. Unverified against the live API, as the header mismatch shows, and I read the first 60 lines plus the structure, not every workflow. No scripts, no tests.

## Maintenance, licence and cost

Single author, last pushed August 2026, non-default branch naming, no licence. Could disappear.

## Fit for a grooming business

Gingr's base is boarding and daycare facilities that also groom; a grooming-only salon is more likely on MoeGo. For a facility on Gingr, the routine list is a ready backlog for an automation project: pass-depletion outreach and holiday pre-booking are direct revenue. The grooming-specific part is thin (one line on reminder cadence).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- For the first two ideas, text only clients with a recorded written opt-in to marketing texts (in Canada, email needs consent too). Leave out anyone who replied STOP, has an open complaint, or whose pet has died, and include an opt-out line.
- Pass or package depletion outreach: message opted-in clients with one visit left, offering renewal with a small bonus. Renewals bought before the pass runs out keep the client on a cycle.
- Holiday pre-booking: six weeks ahead, offer last year's holiday clients first pick of slots with a deposit. Full holiday weeks at full price beat last-minute discounting.
- Grooming recurrence: for every boarding or daycare dog with no groom in 8 weeks, offer an exit bath or groom at checkout.

Example prompt: "Using a read-only Gingr key (confirm header and endpoints against the official spec first), list active clients whose daycare pass has one or zero visits left and no future purchase. Include only clients with a recorded written opt-in to marketing texts; leave out anyone who replied STOP, has an open complaint, or whose pet has died. Draft a renewal text for each with the dog's name and an opt-out line. Do not send."
