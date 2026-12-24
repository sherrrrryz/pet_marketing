---
title: HubSpot Sales plugin (HubSpot)
domain: skills
type: lead-handling-and-sales
angle: hubspot--hubspot-sales
skill_name: hubspot-sales (call-prep, contact-lookup, daily-brief, follow-up, import-contacts, log-call, onboarding, pipeline-pulse, hubspot)
publisher: HubSpot
source_url: https://github.com/HubSpot/hubspot-mcp-plugins/tree/main/HubSpot-Sales
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [HubSpot account and the HubSpot MCP connector at mcp.hubspot.com]
licence: Apache-2.0
cost: plugin free; needs a HubSpot account (plan requirements not checked)
maintenance: "repo 5 stars, last push 2026-10-12 (observed 2026-12-24)"
verification: read-readme
jobs: [convert-leads, rebook-and-retain]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-small-business--lead-triage.md, cluster--anthropic-sales-plugin-rep-skills.md, ../crm-and-automation/, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# HubSpot Sales plugin (HubSpot)

## What it is

HubSpot's own plugin in the official Claude Code marketplace, covering a salesperson's day inside HubSpot. Source: [HubSpot/hubspot-mcp-plugins](https://github.com/HubSpot/hubspot-mcp-plugins) (`HubSpot-Sales` folder; a sibling `HubSpot-Partner` plugin exists for agency partners). I read the marketplace entry, the skill list, the `.mcp.json`, and the frontmatter of `follow-up`, `log-call` and `daily-brief`; the skill bodies (7–9k characters each) were not read in full, hence `read-readme`. The CRM connector itself belongs to `../crm-and-automation/`; this file covers the rep-facing skills.

## What it does

- `import-contacts`: bring contacts and deals into HubSpot.
- `daily-brief`: a prioritized morning brief from HubSpot plus calendar, email, chat and meeting notes, deduplicated against existing tasks.
- `call-prep`: context for an upcoming call.
- `follow-up`: a personalized follow-up or outreach email grounded in deal context, notes and email history, opened in HubSpot pre-populated so it is sent with tracking.
- `log-call`: turn a spoken or typed account of a conversation into a note, updated lead status and lifecycle stage, deal changes and a follow-up task.
- `pipeline-pulse`: surface stalling deals.
- `contact-lookup`, `onboarding`, and a general `hubspot` skill.

## Trigger conditions

Written aggressively into the descriptions: any past-tense account of a conversation ("just got off the phone with…") triggers `log-call`; "follow up with X", "ping X", "reach out to X" trigger `follow-up`; "good morning" or "what's on my plate" triggers `daily-brief`.

## Inputs and outputs

Input: a contact or deal name and a plain-language description of what happened. Output: HubSpot records written back (notes, tasks, stages), a draft email inside HubSpot, or a markdown brief.

## Tools and connectors required

The HubSpot MCP server is mandatory; there is no paste-your-data fallback in what I read. Calendar, email and Slack are optional extras for the brief.

## Method it encodes

"Describe what happened and the CRM gets updated": one sentence from the user becomes a note, a status change and a next task. Follow-ups are grounded in the record's history rather than written cold, and sending stays in HubSpot so tracking works. Briefs schedule tasks by effort and avoid suggesting what is already a task.

## Quality and depth

Medium. Tight, well-triggered, vendor-specific. Two specialist sub-agents (`account-research`, `brief-fetcher`) sit behind the skills. It assumes deals, close dates and deal stages.

## Maintenance, licence and cost

Apache-2.0. The repo's last push was 2026-10-12, older than most of this category, with 5 stars; treat as maintained by the vendor but not fast-moving.

## Fit for a grooming business

Low to marginal, because almost no groomer runs HubSpot: client records live in grooming software (MoeGo, Gingr, DaySmart Pet and others; see `../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/_overview.md`); whether any of those ships its own agent plugin was not checked in this category and belongs to the `pet-specific` category in `../_taxonomy.md`). For the minority that do use HubSpot's free CRM to track inquiries, `log-call` is a real time-saver for a front desk ("just spoke to Dana about her two doodles, wants Saturday, sending vaccine records") and `follow-up` produces the quote-chasing message. Deals, forecasts and pipeline pulse are baggage. The pattern is the thing to copy: a dictated sentence after each call that becomes a lead record and a follow-up task.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. If you already use HubSpot for inquiries, make `log-call` the rule after every new-client call so no quote goes unrecorded.
2. Each morning ask for the brief and act on "quoted, not booked" contacts first.
3. If you do not use HubSpot, do not adopt it for this; get the same behavior from the Anthropic [small-business plugin](anthropic-small-business--speed-to-lead.md) with a spreadsheet.

Example prompt: "Just got off the phone with Maria Lopez, new client, 70 lb husky, wants a deshed, I quoted $120 to $150, she's checking with her husband. Log it, set status to quoted, and remind me to text her tomorrow at 10."
