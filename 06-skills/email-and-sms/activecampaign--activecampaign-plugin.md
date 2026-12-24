---
title: ActiveCampaign plugin (ActiveCampaign, official)
domain: skills
type: email-and-sms
angle: activecampaign--activecampaign-plugin
skill_name: activecampaign (plugin with six skills, five commands, two agents and an MCP connection)
publisher: ActiveCampaign
source_url: https://github.com/ActiveCampaign/activecampaign-plugin
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor, any-agent-skills-client]
requires: [ActiveCampaign account, OAuth to ActiveCampaign's MCP server]
licence: MIT
cost: free plugin; needs a paid ActiveCampaign account
maintenance: "7 stars, last push 2026-12-22; listed in the official Claude Code marketplace (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book, report-results]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [comparison.md, klaviyo--mcp-server.md, mailchimp--mcp-server.md, ../../01-marketing/email-sms-marketing/core-automated-flows.md, ../../01-marketing/email-sms-marketing/segmentation.md, ../../01-marketing/lapsed-customer-reactivation/win-back-sequences.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ActiveCampaign plugin (ActiveCampaign, official)

## What it is

ActiveCampaign's first-party plugin, listed as `activecampaign` in the official Claude Code marketplace cached on this machine and published at [ActiveCampaign/activecampaign-plugin](https://github.com/ActiveCampaign/activecampaign-plugin). Unlike a bare connector it bundles *skills plus MCP*: six skills (Reporting Analyst, Campaign Strategist, Automation Builder, Contact Operations, Deals & CRM, Deliverability Advisor), five read-only report commands, two agents (Marketing Planner, Data Operations) and a connection to `https://mcp.app-us1.com/http`. It follows the open Agent Plugins format, so the skills and MCP config also work in Codex and Cursor; commands and agents are Claude Code only. The README and all six skill files were read.

## What it does

Analyzes the account, plans campaigns and automations, drafts and edits email campaigns inside ActiveCampaign, manages contacts, tags, lists and fields, operates the deals CRM, and advises on deliverability. Contact Operations can create or update contacts, tags, lists and custom fields, import in bulk, and **enrol a contact in an existing automation, which can set off real messages**. Deals & CRM can edit deals and move every deal in a stage at once.

## Trigger conditions

Skills load on their own when the conversation matches: campaign planning or "what should I send?" (campaign-strategist); workflows, triggers, drip or welcome series (automation-builder); spam, bounces or authentication (deliverability-advisor). Commands such as `/activecampaign:automation-audit` and `/activecampaign:audience-health` are typed by the user.

## Inputs and outputs

Input is the OAuth-connected account. Outputs include a campaign brief (goal, audience, type, timing), audience recommendation with size, content direction with subject options, a timing recommendation backed by the account's own history, and next steps; reports from the commands; and, for writes, a preview followed by the change and a verification read.

## Tools and connectors required

ActiveCampaign's MCP server via OAuth; the plugin stores no keys. Each skill declares the exact MCP tools it may call in `allowed-tools`.

## Method it encodes

- **Read, preview, confirm, execute, verify** on every write, on top of the host's own permission prompt.
- Campaign strategist: check recent campaigns first to avoid fatigue; never recommend blasting the whole list; cite the account's own numbers; check whether contacts are already inside automations. For a new email it must ask two things in one message (which images, which brand kit), call the generator once, poll for completion and never invent the name, subject or copy itself, because ActiveCampaign's generator writes them.
- Automation builder: pattern library (welcome, nurture, re-engagement at 60–90 days unopened, abandoned cart, deal-stage, birthday), a trigger-selection table, branching guidance, "keep it simple", recommend goals, and check for conflicting automations. Tags are described as the bridge: adding a tag can set an automation running, so tag writes are treated as sends and warned about.
- Deliverability advisor: authentication checklist and diagnosis by symptom using campaign and contact data.
- **Stated limits**: it cannot send or schedule campaigns, cannot create automations or edit their steps (design here, build in the UI), cannot compute aggregate metrics, and cannot read DNS.

## Quality and depth

Medium-deep and unusually honest; each skill repeats what the server cannot do so the agent does not over-promise. The combination of vendor knowledge and gated tools is the model the other ESPs lack. The marketing guidance itself is standard. It cannot send SMS or touch appointments, and there is no legal or consent content.

## Maintenance, licence and cost

MIT plugin, first-party, pushed two days before observation; low star count reflects newness, not abandonment. ActiveCampaign pricing was not checked.

## Fit for a grooming business

Good, for groomers who use or would adopt ActiveCampaign. It is a general small-business automation tool with date-based triggers, tags and a simple CRM, which matches how a salon thinks (tag "new client", date field "last groom"). The agent can prepare the audience, tag the right contacts and leave a finished draft, and the owner presses send. Contact lists filter by email, status, tag, list and dates, not by a custom field such as "last groom", so overdue clients need a tag or list built elsewhere. The win-back and birthday patterns transfer directly. The automation itself still has to be assembled by hand in the builder, which is the hard part for a non-technical owner.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

Before tagging, drafting or switching anything on, leave out contacts who unsubscribed, have an open complaint, moved away or whose pet has died, and anyone with no recorded consent to marketing email (Canada requires it).

- Run `/activecampaign:automation-audit` to see whether the welcome and win-back automations exist and where people drop out.
- Ask for contacts with no open in 90 days, tag them (after the preview shows the count and any automation it would trigger), and have a re-engagement draft generated.
- Use the birthday pattern with a pet-birthday date field for an add-on offer. Take a pet off the list the day you hear it has died.

Example prompt: "Show me the contacts tagged 'overdue 8 weeks' and tell me which automations that tag would trigger. Then draft a win-back campaign for them using my brand kit, leaving out anyone unsubscribed, with an open complaint or whose pet has died. Don't tag or enrol anyone until I confirm."
