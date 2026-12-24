---
title: alirezarezvani/claude-skills finance and business-operations skills (month-end-close, financial-analyst, process-mapper, capacity-planner)
domain: skills
type: ops-and-bookkeeping
angle: cluster--alirezarezvani-finance-and-bizops
skill_name: month-end-close, financial-analyst, process-mapper, capacity-planner
publisher: alirezarezvani (community)
source_url: https://github.com/alirezarezvani/claude-skills
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, opencode]
requires: [none; Python standard library to run the bundled scripts; CSV or JSON exports]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "all but the opening of each skill, plus reference files and scripts"
jobs: [report-results]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: cost
related: [anthropic-small-business--month-end-prep.md, cluster--anthropic-finance-plugin.md, anthropic-operations--process-doc.md, comparison.md, ../../02-pet-grooming/capacity-scheduling/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Four skills from the large community pack [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills), in its `finance/` and `business-operations/` folders. The pack as a whole is compared in the `skill-ecosystems-and-collections` category (see `../_taxonomy.md`). I read the opening sections of each of the four skill files; I did not read or run the bundled scripts.

## What it does

- `month-end-close` (81 lines): a three-gate close built on three scripts: a close-calendar planner, a reconciliation matcher that must prove to zero, and a flux (variance) analyzer.
- `financial-analyst` (153 lines): ratio analysis, DCF valuation, budget variance and rolling forecasts in a five-phase workflow.
- `process-mapper` (110 lines): documents a process as a swim-lane diagram and finds the bottleneck with fixed rules.
- `capacity-planner` (260 lines): sizes a team that handles queued work using Erlang C and builds a quarterly hiring plan.

The same folders also hold `saas-metrics-coach`, `stock-analysis`, `passive-deal-screener`, `procurement-optimizer` and `vendor-management`, which I listed but did not open.

## Trigger conditions

Running or speeding up a close, reconciling a bank statement to the ledger, explaining variances; valuing a business or explaining a budget miss; documenting a process and finding where work waits; asking how many staff are needed.

## Inputs and outputs

CSV or JSON files the user exports (GL cash account, bank statement, trial-balance comparison, a process described as stages with durations). Outputs are script reports: matched and unmatched items, flagged variances needing explanation, ASCII swim-lanes, ranked bottlenecks, staffing tables.

## Tools and connectors required

None, by design: the close skill describes itself as standard-library scripts with no network and no ERP connection. This makes it portable across agents and useless without exports.

## Method it encodes

- Close: the critical path sets the close date, so speed up only that. Reconciliation matches by reference, then by amount within a date window, then pairs transposed digits (7,980 versus 7,890) as one correcting entry. An opening-balance difference blocks sign-off until traced to the prior period. Every material variance needs a quantified, evidenced explanation; "timing" alone is rejected. Thresholds are the user's policy and must be stated.
- Process mapping: each stage is typed as value-add, wait or rework with typical and slow durations; health is judged by the share of value-add time; one constraint is named and the recommendation targets only it.
- Capacity: sizing at 70, 80 and 90% utilization with a risk band, then a hiring sequence with ramp time and attrition.
- Financial analyst: validate inputs, compute ratios in five families, sanity-check DCF outputs.

## Quality and depth

Structurally serious: scripts, example files, reference notes citing audit and lean sources, and deterministic checks instead of model judgment. The audience is a finance or operations team in a mid-size company; examples are SaaS and enterprise. I did not execute anything, so script quality is unverified.

## Maintenance, licence and cost

MIT, very popular, pushed within three weeks of observation.

## Fit for a grooming business

Low. A groomer does not have a general ledger export, a close calendar with reviewers, or a queue to model with Erlang C. Anthropic's `month-end-prep` covers the close with connectors and owner-language output. Two ideas transfer:

- The transposition check and prove-to-zero discipline are good habits for whoever keeps a chain's books.
- The value-add versus wait framing suits a salon's day: a dog's time in the shop is mostly waiting (kennel before bath, kennel drying, waiting for pickup). Mapping check-in to pickup with real durations shows whether the constraint is tubs, dryers, tables or pickup timing, which is the capacity question in `../../02-pet-grooming/capacity-scheduling/_overview.md`.

`capacity-planner` assumes interrupt-driven tickets, not appointments, and should not be used to size a grooming team. `financial-analyst`'s DCF is relevant only when buying or selling a salon, and then with a broker or accountant.

## How a groomer makes money with this

- Map one dog's path through the shop with timings; if dryers are the constraint, a second dryer may add more daily capacity than a second groomer.
- For a chain bookkeeper: have someone technical read the skill's instructions and scripts, keep that exact version, and remove account numbers from the files. Then use the matcher on bank and ledger exports to find transposed or unrecorded items quickly.
- Use variance explanations as a monthly discipline: every expense line that moved more than a set amount gets a written reason.

Example prompt: "Document our full-groom process from check-in to pickup as stages with typical and slow durations I'll give you, mark each as value-add, wait or rework, and tell me which single stage limits how many dogs we can finish per day."
