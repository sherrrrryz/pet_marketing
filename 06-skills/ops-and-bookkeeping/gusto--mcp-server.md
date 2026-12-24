---
title: Gusto MCP server
domain: skills
type: ops-and-bookkeeping
angle: gusto--mcp-server
skill_name: Gusto MCP Server
publisher: Gusto
source_url: https://docs.gusto.com/app-integrations/docs/mcp
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, chatgpt, gemini, cursor, any-mcp-client]
requires: [Gusto account with full admin permissions; OAuth]
licence: proprietary
cost: free connector; needs a paid Gusto subscription
maintenance: "server version 0.1.0 per vendor docs; launched August 2025 with tool releases through September 2026 (observed 2026-12-24)"
verification: read-readme
jobs: []
grooming_fit: 3
applies_to: [salon, multi-location, mobile]
revenue_lever: cost
related: [anthropic-small-business--payroll-prep.md, wingspan--contractor-payments-plugin.md, intuit--quickbooks-plugin.md, comparison.md, ../../02-pet-grooming/staffing-compensation/pay-plan-design-playbook.md, ../../02-pet-grooming/staffing-compensation/tips-handling.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Gusto's official hosted MCP server for connecting an owner's own Gusto payroll account to an AI client ([vendor docs](https://docs.gusto.com/app-integrations/docs/mcp)). The base URL is `https://mcp.api.gusto.com`; Claude uses `https://mcp.api.gusto.com/anthropic`, which is the address in Anthropic's Small Business plugin configuration. A demo environment exists for testing. I read the vendor documentation page; I did not see individual tool schemas.

## What it does

The docs describe 72 tools across company and onboarding, bank connection, tax and business formation, reports, payroll, employees and organization, contractors, time tracking, pay schedules and utilities. It is not read-only: named write tools include `update_payroll`, `record_time`, company-member management, and `run_payroll`, which calculates and submits an existing unprocessed payroll.

## Trigger conditions

A connector, used when a task needs payroll data. Anthropic's `payroll-prep` skill is the main consumer: it reads payroll blockers, time records, time-off requests, rosters and pay schedules, writes approved hours with `update_payroll`, and by its own rule never calls `run_payroll`.

## Inputs and outputs

Natural-language requests in; payroll data, staged changes and (if allowed) submitted payroll out. Sensitive items such as bank account numbers, SSNs and signatures are not collected in chat; the docs say those go through Plaid or Gusto's own secure panels.

## Tools and connectors required

A Gusto account with global or full admin permission, OAuth 2.0 with PKCE, and scopes chosen at setup. Access is changed by disconnecting and reconnecting. The docs list Claude Pro or Max among required client subscription levels.

## Method it encodes

No workflow, but the vendor's usage guidance is unusually firm and worth following:

- Use it in isolation; do not connect other MCP servers in the same session.
- Use only trusted, established clients.
- Turn off automatic tool execution and confirm every call.
- Verify outputs before acting.
- Opt out of model training in the AI client, since Gusto's privacy commitment does not extend to it.

The "isolation" advice conflicts with multi-connector workflows such as Anthropic's `/plan-payroll`, which reads a ledger and a processor in the same session. An owner has to choose: follow Gusto's stricter advice and prepare the cash check separately, or accept the combined session with approvals on.

## Quality and depth

Broad tool coverage from the payroll vendor itself. Rate limits apply with unpublished thresholds. Version 0.1.0 and flag-gated compliance tools indicate a product still changing.

## Maintenance, licence and cost

Proprietary hosted service, no separate fee stated in the docs.

## Fit for a grooming business

Moderate. It is the highest-risk connector in this category because it can submit payroll, and the payoff for a small shop is modest: a salon with three to eight staff runs payroll in Gusto in a few minutes already. The value is in questions and checks: who has missing punches, what did payroll cost by person last quarter, what is the next run going to total, is anything blocking the run. Gusto pays by hours and salary; grooming commission has to be calculated outside (from POS sales by groomer) and entered as an amount, so the connector does not solve commission math, the minimum-wage floor test, or tip allocation. Those rules also vary by state; see `../../02-pet-grooming/staffing-compensation/tips-handling.md` and confirm with your payroll provider or accountant.

Recommended posture: connect with the narrowest scopes offered, keep per-call approval on, let the agent read and stage, and submit payroll yourself in Gusto.

## How a groomer makes money with this

- Catch payroll errors before they are paid: ask for anomalies against the last three runs.
- Track labor as a percent of service revenue monthly by combining payroll totals with POS sales; act when it drifts above your target (`../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md`).
- Shorten onboarding paperwork for a new hire so they are on the schedule sooner.
- For chains, compare labor cost per location on the same basis.

Example prompt: "Read-only in Gusto: for the pay period ending Saturday, list anyone with a missing clock-out, anyone over 40 hours in either week or over my state's daily limit if it has one, and the projected gross for the run compared with the last three runs. Do not update or run payroll."
