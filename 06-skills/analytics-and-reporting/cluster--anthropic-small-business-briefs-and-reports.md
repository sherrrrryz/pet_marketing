---
title: monday-brief and report-pack (Anthropic Small Business plugin chains)
domain: skills
type: analytics-and-reporting
angle: cluster--anthropic-small-business-briefs-and-reports
skill_name: monday-brief, report-pack
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none; whatever business-pulse and report-builder can reach; optional Google Calendar and mail for the week ahead; Slack or Teams only if posting is requested]
licence: Apache-2.0
cost: free (Claude plan)
maintenance: "inside plugin v1.35.4 (2026-12-16); both skill folders last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-small-business--business-pulse.md, anthropic-small-business--report-builder.md, anthropic-small-business--growth-pulse.md, n8n--monthly-multichannel-report-template.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../skill-ecosystems-and-collections/cluster--anthropic-small-business-onboarding-router-and-builders.md, ../../01-marketing/marketing-analytics-attribution/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# monday-brief and report-pack (Anthropic Small Business plugin chains)

## What it is

Two short chain skills in Anthropic's `small-business` plugin. Neither computes anything itself; each sequences [business-pulse](anthropic-small-business--business-pulse.md) and [report-builder](anthropic-small-business--report-builder.md) and merges the result. Sources: [monday-brief/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/monday-brief/SKILL.md) (about 8.8k characters) and [report-pack/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/report-pack/SKILL.md) (about 6.2k characters). Neither has reference files. The growth-side weekly brief, `marketing-monday`, is filed separately in this catalog.

## What it does

| Chain | Order | Extra leg | Ends with |
|---|---|---|---|
| `monday-brief` | business-pulse (Monday preset), then saved weekly reports | Reads the week's calendar and open mail threads | One merged page closing on a single priority |
| `report-pack` | report-builder (the owner's saved pack), then business-pulse for the same period | None | One briefing: pack summary, two or three lines of context, the workbook |

## Trigger conditions

`monday-brief`: asking for a Monday brief, to start the week, or what the owner needs to know this week, or a scheduled start-of-week run. `report-pack`: asking for the usual report, the weekly or monthly numbers, or for numbers to arrive on a schedule.

## Inputs and outputs

Inputs: nothing beyond what the two underlying skills discover; with no calendar or mail, `monday-brief` asks for the week's three big commitments. Outputs: one HTML page each (or the owner's stored format), a dated copy of the Monday brief saved to the owner's drive, the XLSX from the pack, and an optional short post to Slack or Teams.

## Tools and connectors required

None. Both degrade to whatever is connected, or to pasted and uploaded data.

## Method it encodes

- **One document, not stapled reports.** Cash, sales and pipeline appear once; a saved report's finding is folded into the section it belongs to.
- **One set of numbers.** Later steps cite the pulse; they never recompute it or run it twice.
- **Silence about what is missing.** If no saved report matches, `monday-brief` skips that step without apology and never starts a report interview on a Monday morning.
- **The week's shape, not a calendar readout:** where the real work blocks are, which day is already lost.
- **Close on one thing with a reason** (a deadline, a dollar amount, a person waiting), never five priorities.
- **Scheduled means no questions.** A scheduled `report-pack` run asks nothing and never skips a delivery because a source failed; it ships with the gap named.
- **Cadence offered once, after a useful run,** never before and never twice.
- **Gates:** reading is ungated. Posting to a channel waits for approval, and an unflattering number triggers an extra check before posting to a channel with non-leadership members. Follow-up emails or invites it suggests are drafted, never sent.

## Quality and depth

Shallow by design: they are orchestration and editorial rules. The value is the merge discipline and the rules for unattended runs, which are the clearest statement in this folder of how a scheduled report should behave.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, plugin version 1.35.4 dated 2026-12-16. Free. Scheduling relies on the host's scheduled-task feature; how reliably it runs was not tested here.

## Fit for a grooming business

Fit 4. A weekly page that arrives without being asked is the reporting habit most groomers lack, and the "one thing" close suits an owner who reads it between dogs. The limits are inherited: the pulse is cash-and-pipeline shaped, so the page only shows bookings, open slots, rebooking and no-shows if the owner has first saved a grooming report in `report-builder`. `report-pack` suits a multi-location owner who wants the same pack per salon each month.

## How a groomer makes money with this

1. Save a weekly grooming report in `report-builder` (bookings, open slots, rebooking rate, no-shows, new clients by source).
2. Schedule `monday-brief` for early Monday; read the one thing and do it.
3. For several locations, schedule `report-pack` monthly and compare salons on the same definitions.

Example prompt: "Start my week. Use Square, my calendar and my saved weekly grooming report. One page, and finish with the one thing I should do today and why."
