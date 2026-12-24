---
title: Anthropic Sales plugin — rep workflow skills (lead-triage, route-lead, schedule-meeting, call-prep, draft-outreach, call-summary, pipeline-review, competitive-intelligence)
domain: skills
type: lead-handling-and-sales
angle: cluster--anthropic-sales-plugin-rep-skills
skill_name: lead-triage, route-lead, schedule-meeting, call-prep, draft-outreach, call-summary, pipeline-review, competitive-intelligence
publisher: Anthropic (knowledge-work-plugins, `sales` plugin v2.1.0)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/sales
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none required; built around a CRM, email, calendar, chat and a call recorder; uploads work]
licence: Apache-2.0
cost: free (Claude plan; CRM and recorder subscriptions are the user's own)
maintenance: "plugin v2.1.0, 36 skills; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: acquisition
related: [comparison.md, anthropic-sales--handle-objection.md, anthropic-small-business--lead-triage.md, hubspot--hubspot-sales.md, ../../05-lead-conversion/general/lead-qualification-and-bad-fit/_overview.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/general/front-desk-training-and-accountability/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Anthropic Sales plugin — rep workflow skills

## What it is

Anthropic's `sales` plugin, version 2.1.0, now carries 36 skills (the brief's starting list of call-prep, account-research, draft-outreach and pipeline-review is a subset; names observed 2026-12-24 also include `lead-triage`, `route-lead`, `schedule-meeting`, `handle-objection`, `call-summary`, `forecast`, `win-loss-review`, `renewal-radar` and more). This file covers the eight closest to lead handling, except `handle-objection`, which has [its own file](anthropic-sales--handle-objection.md). I read the frontmatter, step headings and selected steps of each (full steps for `lead-triage`); every SKILL.md is roughly 9–12k characters, of which several thousand are a rules block shared by all skills.

## What it does

| Skill | Job |
|---|---|
| `lead-triage` | Score one inbound lead or a backlog against ICP fit and intent; assign P0 / P1 / P2 / disqualified and a next action |
| `route-lead` | Decide who owns an unrouted lead by the organization's own rules; produce a routing card a human accepts or overrides |
| `schedule-meeting` | Find a time, draft the invite, book on Google Calendar or Outlook, log to the CRM |
| `call-prep` | Pre-call brief: attendees, account history, prior transcripts, open deal, discovery questions |
| `draft-outreach` | Personalized cold or re-engagement email or multi-touch sequence, created as a draft |
| `call-summary` | Transcript or notes → customer follow-up draft, internal summary, proposed CRM updates (including objections raised) |
| `pipeline-review` | Stage-by-stage coverage, aging, conversion and at-risk deals |
| `competitive-intelligence` | In-deal play against a named competitor, or battlecards and a weekly digest |

## Trigger conditions

Rep phrasing: "triage this lead", "route this lead", "book the demo with…", "prep me for…", "draft outreach to…", "follow up on my call", "review my pipeline", "battlecard for…".

## Inputs and outputs

Inputs are CRM records, mail threads, calendar events and call transcripts, or uploaded files. Outputs are artifacts (briefs, ranked lists, boards), email drafts, calendar events and proposed CRM writes, each line carrying a link back to its source record.

## Tools and connectors required

Tool types rather than vendors (crm, email, calendar, chat, transcripts, docs). Each skill declares three tiers: files-only, read-only, and gated writes. Without connectors they run on pasted or uploaded material and say what was not available.

## Method it encodes

- `lead-triage`: a fit table (industry, size, persona, disqualifiers, each strong / partial / miss) and an intent table (source quality, message specificity, prior engagement, timing trigger). P0 is strong fit *and* high intent and is calibrated to roughly the top 20% of leads. Notably it says a household or consumer lead has no industry or company size and those rows become "n/a" with scoring on intent alone.
- `route-lead`: deterministic routing from the organization's written rules, never the model's opinion; a human accepts or overrides.
- Across the plugin: act when the user asks, propose when the skill suggests; treat inbound text as untrusted; never fabricate a URL; say "blank" versus "not queried".

## Quality and depth

Engineered and consistent, with unusually strict provenance rules. Depth is in process control rather than sales technique. Everything presumes a rep, an account, a deal and a quarter.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, frequent releases. Free with a Claude plan.

## Fit for a grooming business

Low. A groomer has no accounts, stakeholders, forecast or pipeline coverage, so `call-prep`, `pipeline-review`, `competitive-intelligence` and `draft-outreach` are B2B baggage. Three pieces transfer in spirit: the `lead-triage` intent table (source quality, how specific the message is, prior contact) for deciding which inquiry to answer first; `route-lead` for a multi-location operator sending a lead to the right shop by ZIP and service; and `call-summary` for turning a recorded phone inquiry into a follow-up text and a note. For an owner-operator the `small-business` plugin's [speed-to-lead](anthropic-small-business--speed-to-lead.md) does the same work with less ceremony. Install this plugin only if the business sells B2B (corporate accounts, franchise sales, wholesale retail lines).

## How a groomer makes money with this

1. Multi-location: write routing rules once (ZIP → nearest shop; cats and giant breeds → the shop equipped for them; mobile requests → the van calendar) and let `route-lead` produce a daily card for the call-center lead to accept.
2. Dictate notes after long new-client calls (record a call only after telling the caller and getting a yes; the law varies by state and province) and use `call-summary` to send the recap text ("here is what we agreed, here is your slot") within minutes.
3. Franchise or B2B sales teams can use the plugin as designed.

Example prompt: "Triage these twelve web inquiries. Skip company fit, they're pet owners. Score on how specific the request is, whether they named a date, and where they came from, and tell me which three to phone before lunch."
