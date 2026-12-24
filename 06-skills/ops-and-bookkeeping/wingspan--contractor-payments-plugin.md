---
title: Wingspan plugin (contractor onboarding and draft payables)
domain: skills
type: ops-and-bookkeeping
angle: wingspan--contractor-payments-plugin
skill_name: wingspan (checking-payments, connect, creating-draft-payables, finding-contractors, onboarding-contractors, outstanding, troubleshooting-connection, using-wingspan-tools)
publisher: Wingspan
source_url: https://github.com/wingspanHQ/mcp-claude-plugin
kind: claude-plugin
runs_on: [claude-code, cowork, codex]
requires: [Wingspan account on the paying-company side; OAuth to the Wingspan MCP server]
licence: MIT
cost: free plugin; needs a Wingspan subscription (pricing not checked)
maintenance: "0 stars, default branch `staging`, last push 2026-11-19 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: []
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: cost
related: [gusto--mcp-server.md, anthropic-small-business--tax-season-organizer.md, comparison.md, ../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md, ../../02-pet-grooming/staffing-compensation/booth-rental-and-chair-rent.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Wingspan's plugin in the official Claude Code marketplace ([repo](https://github.com/wingspanHQ/mcp-claude-plugin)). Wingspan is a platform companies use to onboard, collect paperwork from and pay independent contractors. The plugin bundles eight skills and the Wingspan MCP server at `https://api.wingspan.app/v3/mcp`; the repo also ships a Codex manifest. I read the README and the opening of the `creating-draft-payables` skill (186 lines).

## What it does

From the paying company's side: search the contractor roster; check whether a contractor can be paid and what is blocking it (not signed up, missing tax form, missing certificate of insurance); report what is owed this month and what was paid last quarter; trace one payment's history; preview the next payroll run; invite contractors to an engagement; and create payables as drafts.

## Trigger conditions

Questions such as who do we pay, what do we owe, why is this payment held up, who has not signed up; requests to add contractors or log a payment or hours at a rate.

## Inputs and outputs

Contractor names or emails, engagement names, amounts, hours, rates and due dates in; roster and payment answers, previews and draft payables out.

## Tools and connectors required

A Wingspan account with permission to see contractors and payments. The agent sees what the signed-in user sees.

## Method it encodes

A strict preview-then-apply protocol for writes:

1. Call the create tool with no mode; it defaults to preview and writes nothing, while resolving each contractor and engagement and checking amounts and dates.
2. Show the full preview: per-row amounts, total, engagement, warnings, rows that cannot be created.
3. Wait for a yes. An earlier instruction to log payments does not count as consent; the preview is what is approved.
4. Apply with a fresh request ID and the same rows, so a retry cannot duplicate.

Everything created is a draft. In the README's words, "it never sends money, and paying stays in the Wingspan app."

## Quality and depth

Small but carefully designed; the idempotent, preview-first write pattern is a good model for any money-adjacent connector. Very low adoption signals (no stars, default branch named `staging`).

## Maintenance, licence and cost

MIT; last push about five weeks before observation. Wingspan's own pricing was not checked.

## Fit for a grooming business

Narrow. It applies only to a salon that pays independent-contractor groomers and already uses, or is willing to adopt, Wingspan. Most grooming employers pay staff as W-2 employees through ordinary payroll, and booth renters pay the salon rather than the reverse. Where a salon does engage true independent contractors, the useful parts are collecting W-9s and insurance certificates before first payment and having clean records for 1099s.

The bigger issue is classification, not tooling. Whether a commission groomer working your schedule with your clients can lawfully be treated as a contractor depends on federal and state tests, and some states apply strict ones; a payments tool does not make a worker a contractor. Read `../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md` and get advice in your state before building a workflow on this.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Avoid 1099 penalties and January scrambles by having tax forms on file before the first payment.
- Require a certificate of insurance from contract groomers and see who is missing one, which limits your exposure if a dog is injured.
- Keep draft payables reviewed by the owner so no payment goes out on an agent's say-so.

Example prompt: "In Wingspan, which of our contract groomers are missing a W-9 or certificate of insurance? Then preview draft payables for last week: 14 grooms at 38 each for one, 11 at 38 for the other, due Friday. Show me the preview and wait."
