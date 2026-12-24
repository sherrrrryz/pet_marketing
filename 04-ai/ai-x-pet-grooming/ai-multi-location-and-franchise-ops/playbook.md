---
title: 90-day rollout playbook by chain size — 2-3 locations, 4-10, franchisor, single franchisee
domain: ai
type: ai-multi-location-and-franchise-ops
angle: playbook
applies_to: [multi-location, salon, mobile]
revenue_lever: capacity
related: [_overview.md, weekly-table-for-2-to-5-shops.md, shared-calls-for-small-groups.md, central-person-cost.md, location-benchmarking.md, centralized-ai-contact-center.md, brand-governance.md, local-pages-at-scale.md, revenue-impact.md, ../../adoption-roadmap/_overview.md, ../../build-vs-buy/_overview.md, ../../data-and-integrations/_overview.md, ../../../02-pet-grooming/software-booking-systems/_overview.md, ../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md, ../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 90-day rollout playbook by chain size

This file merges the `playbook` and `by-business-type` angles: the steps are the same, but what is worth doing changes sharply with the number of locations. All time and cost figures are planning estimates from experience (unsourced estimate) unless linked elsewhere in this folder.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## First, which row are you?

| You are | Locations | What AI is worth doing now | What to skip |
|---|---|---|---|
| Solo owner opening shop #2 | 1 to 2 | Brand file; one shared knowledge sheet; same software at both | Everything else in this folder |
| Small chain | 2-3 salons or 2-4 vans | Weekly scorecard; brand file and policy; location pages; AI receptionist per location with manual overflow | Central contact center; listing platforms; data warehouse |
| Regional chain | 4-10 | All of the above plus central AI front door with cross-location booking; monthly brand check; call scoring | Custom-built agents; enterprise listing suites unless 10+ |
| Franchisor or 10+ | 10+ | Central data, franchisee scorecards, manual AI section, vendor-negotiated tools, listing platform | Dictating franchisee prices or staffing via the tool |
| Single franchisee | 1-5 units inside a brand | Whatever the franchisor permits: scorecard across your own units, local posts, review replies | Tools that conflict with the manual; separate websites |

A mobile fleet follows the same rows with "van" for "location" and territory pages for location pages. Route density, not walk-in visibility, drives the fleet's numbers; see [../mobile-route-optimization/_overview.md](../mobile-route-optimization/_overview.md) and [../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md](../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md).

## Preconditions (week 0)

AI across locations runs on shared data. Before starting, be able to answer yes to four questions:

1. Are all locations on the same grooming software, in one account with location-level reporting? If not, migrate first: [../grooming-software-ai-features/switching-and-data-export.md](../grooming-software-ai-features/switching-and-data-export.md).
2. Is the service menu named identically everywhere? "Bath & Tidy" at one shop and "Mini Groom" at another makes every comparison wrong.
3. Does each location have its own tracked phone number and its own Google Business Profile?
4. Is there one person, by name, who owns the weekly review? If the answer is "the AI," stop.

## Days 1-30: see

| Week | Action | Output | Owner time |
|---|---|---|---|
| 1 | Write the 12 metric definitions ([location-benchmarking.md](location-benchmarking.md)). Fix ring-up habits that differ | One-page definitions | 2 h |
| 1 | Start counting answered vs missed calls per location | Baseline answer rate | 30 min setup |
| 2 | First weekly export; run the review prompt; verify the top gap by hand | Scorecard v1, one finding | 1 h |
| 2 | Draft the brand file and the one-page AI policy ([brand-governance.md](brand-governance.md)) | Two documents | 3 h |
| 3 | Send the location data sheet to managers ([local-pages-at-scale.md](local-pages-at-scale.md)) | Rows coming back | 30 min |
| 3 | Manager meeting: hand out policy and brand file; watch each load it | Everyone set up | 1 h |
| 4 | Second and third scorecards. Pick one gap per location | Month-one targets | 1 h/week |

Spend so far: one or two assistant subscriptions. Do not sign a contract in month one.

## Days 31-60: fix the cheap things

| Week | Action | Chain size |
|---|---|---|
| 5 | Copy the best location's check-in and checkout wording to the weakest. Align deposit and reminder settings chain-wide; give existing clients 30-60 days' notice of a new or higher deposit, and get their written agreement to a new one | All |
| 5-6 | Publish rebuilt location pages for shops with complete data rows; refresh Google profiles | All |
| 6 | Add the per-location knowledge sheet ([centralized-ai-contact-center.md](centralized-ai-contact-center.md)). It serves human staff as well as any agent | All |
| 7 | 2-3 locations: turn on an AI receptionist after-hours at the shop with the worst answer rate, once a test urgent call has reached a real person and the greeting says it is an AI and the call is recorded. Staff offer the other shop manually when lead time exceeds 7 days | 2-3 |
| 7 | 4-10 locations: write the eight routing rules; shortlist two vendors that integrate with your booking software; run both on test calls | 4-10 |
| 8 | First monthly brand check; three corrections per location | All |
| 8 | Re-measure the month-one gaps on a 4-week rolling basis | All |

## Days 61-90: add the front door (4+ locations) and lock the routine

| Week | Action |
|---|---|
| 9 | Pilot the central agent after-hours at one location, once a test urgent call has reached a real person and the greeting says it is an AI and the call is recorded. Listen to the first 50 calls |
| 10 | Add business-hours overflow at the pilot shop. Fix knowledge-sheet gaps daily |
| 11 | Turn on cross-location offers for new clients only, once test calls show zero wrong-location bookings |
| 12 | Extend to a second and third location. Start scoring 20 call transcripts (names, phones and addresses removed) per location per month against one rubric |
| 13 | 90-day review: answer rate, recovered bookings, gap movement, manager feedback. Decide keep, expand or cancel |

Chains of 2-3 stop at week 8 and repeat the monthly cycle, using the stop rules below. That is a complete programme for that size.

## Stop rules for 2 to 5 shops

Roll out in this order. Do not start a step until the one before has passed.

| Step | Start with | Passes when | Stop or go back when |
|---|---|---|---|
| 1. Same counts everywhere ([table](weekly-table-for-2-to-5-shops.md)) | All shops | Counts tie two weeks running | Still not tying at week 4: fix ring-up habits, nothing else |
| 2. One job per shop | The shop with the largest gap | One number moves over four weeks | Nothing moves in eight weeks: more tools will not help |
| 3. Desks cover each other's calls ([rules](shared-calls-for-small-groups.md)) | Quietest desk helps the busiest | Two weeks of logged calls, callbacks on time | The helping desk's own answer rate drops 5 points |
| 4. AI after hours | One shop with missed calls **and** open slots | 50 calls heard, no wrong price or shop, urgent transfer tested | Any urgent call reaches nobody: off the same day |
| 5. AI as last ring in open hours | Same shop | Recovered bookings leave 3x the tool cost over 60 days | Under 1x for two months: cancel |
| 6. Next shop | The next-worst answer rate with open slots | Same tests again | That shop is full: skip it |
| 7. Central person | Only if named desk hours leave the schedules ([math](central-person-cost.md)) | Hours are gone by day 120 | They are not: end the role or cut the hours |

Keep one shop unchanged until step 5 has passed, so you can tell the tool's effect from the season. With only two shops, the other shop is your comparison.

**Can the smallest groups afford it?** Allow the owner two hours a week for the first eight weeks. If you do not have them, do steps 1 and 2 and stop.

## Franchisor version

The same 90 days, with four differences:

1. **Pilot with volunteers.** Three to five franchisees who want it, including one sceptic. Mandates before proof poison the rollout.
2. **Publish unit economics.** Show pilot units' before-and-after in contribution dollars, net of the fee, using [revenue-impact.md](revenue-impact.md). Franchisees pay technology fees already and will ask what this adds.
3. **Settle the three contract questions first**: who owns the client when overflow crosses territories; who owns consent and opt-out records for central texting; who owns call recordings and data. See [brand-governance.md](brand-governance.md).
4. **Put it in the manual** as standards (brand file, approved tools, data rules), and keep staffing and pricing decisions with franchisees. This is a liability boundary as much as a courtesy; confirm with franchise counsel.

A franchise advisory council sign-off before system-wide launch is worth the month it costs.

## Single-franchisee version

You control less, so do the parts inside your fence:

- Ask the franchisor the six questions in [franchise-examples.md](franchise-examples.md).
- Run your own scorecard across your units from the reports you can export.
- Use an assistant with the brand's guidelines loaded for local posts and 4-5 star review replies, if the manual allows local content.
- Do not connect third-party AI tools to the franchisor's POS without written permission. It may breach the agreement and the data terms.
- Bring results to the franchisor. Multi-unit franchisees with numbers get their tools approved.

## Staffing the programme

| Role | 2-3 locations | 4-10 locations | Hours/week |
|---|---|---|---|
| Scorecard owner | Owner | Operations lead | 1 |
| Brand and approvals | Owner | Marketing lead or strongest manager | 1-2 |
| Knowledge sheet | Each manager | Each manager | 0.25 each |
| Call and transcript review | Owner | Rotating manager | 1 |

If nobody has these hours, do only the scorecard. An unowned AI agent answering the phone with a stale knowledge sheet is worse than voicemail.

## Decision gates

- **After day 30:** did the scorecard surface a gap you believe? If no, your data is not comparable yet. Fix definitions; do not proceed.
- **After day 60:** did at least one copied practice move a number? If no, the constraint is management follow-through, and more tools will not help.
- **After day 90:** is recovered contribution at least 3x the tool spend at pilot locations? At 1-3x, allow one 30-day fix. Below 1x, cancel. Method: [../ai-receptionist-and-phone/measuring-recovered-revenue.md](../ai-receptionist-and-phone/measuring-recovered-revenue.md).

For where this sits in a broader AI adoption sequence, see [../../adoption-roadmap/_overview.md](../../adoption-roadmap/_overview.md). For buying versus building agents, [../../build-vs-buy/_overview.md](../../build-vs-buy/_overview.md).

## How a groomer makes money with this

1. Find your row in the first table and cross out everything in "what to skip."
2. Clear the four preconditions. Same software and same service names come before any AI.
3. Run days 1-30 at near-zero cost. The scorecard pays first.
4. In days 31-60, copy what your best shop already does. This is where most of the money is for chains under 4 locations.
5. Only chains of 4+ with open capacity somewhere should buy a central phone agent, and only after a measured baseline.
6. Hold the three decision gates. Keep what clears 3x, give 1-3x one 30-day fix, cancel below 1x.
