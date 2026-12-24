---
title: build-connector (Anthropic small-business plugin)
domain: skills
type: crm-and-automation
angle: anthropic-small-business--build-connector
skill_name: build-connector
publisher: Anthropic (knowledge-work-plugins / small-business)
source_url: https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/build-connector/SKILL.md
kind: claude-skill
runs_on: [cowork, claude-code]
requires: [Claude connector directory; Zapier MCP for tools with no native connector; otherwise a scheduled export]
licence: Apache-2.0
cost: free (plugin); Zapier plan if a Zap or task-priced action is used
maintenance: "plugin v1.35.4; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [zapier--zapier-mcp-plugin.md, anthropic-small-business--crm-autopilot.md, cluster--sheet-to-sms-reminder-templates.md, ../pet-specific/_overview.md, ../../01-marketing/booking-funnel/tools-and-vendors.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# build-connector (Anthropic small-business plugin)

## What it is

A skill in Anthropic's `small-business` plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/build-connector)) for the moment you name a tool Claude cannot reach. It is a method, not a connector. The main text and all four reference files were read in full.

## What it does

Pins down the exact product and the one thing you need from it, looks for a way in, reports cost, effort and obstacles, connects, tests on your real data, then says which other skills can now use it and how it is likely to break.

## Trigger conditions

You ask whether Claude can connect to a tool, say there is no API, or name software that is not listed. Other skills in the plugin also hand off here.

## Inputs and outputs

- **In:** the exact product (a login page address helps), the data or action needed, how often, and what it is for.
- **Out:** a three-line finding before anything is built, then a tested connection or export routine.

## Tools and connectors required

Claude's connector directory and the public registry of MCP servers for the search, and Zapier for tools found in neither. The export route needs only your software's own reporting settings.

## Method it encodes

- **Fixed order:** an existing Claude connector; then Zapier; then a scheduled export; then an honest no with a manual workaround. It never writes custom code against a tool's API.
- **Narrow the request.** "Connect my software" has no end; "pull tomorrow's appointments each evening" can be built today.
- **Prefer the boring option.** A CSV that always arrives beats a clever link that fails silently.
- **Zapier has two modes.** By default Claude calls Zapier only when a skill runs, and nothing happens in the background. A standing automation that runs by itself is the exception, and keeps billing.
- **Trim permissions.** Switching on a Zapier app can enable every action, including delete and send. The skill lists what came on and turns off the rest.
- **Price it first.** Zapier charges per task, so the skill estimates your monthly volume and warns against bulk history pulls.
- **Safe access:** read-only where possible, never a password in chat, ideally a separate user account.
- **Every write needs your approval**, whatever you asked for.
- **Show the data and ask if it is right.** Afterwards, treat an empty result as a fault until proven otherwise, and check that scheduled files are still arriving.

## Quality and depth

About 1,500 words plus four substantial references. Strong on risk, cost and failure. It knows no grooming software by name, and its examples come from field service. One gap: the plugin's routing list is not updated until Anthropic's next release, so you must remember which skills can use your new connection.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic, version 1.35.4 (2026-12-16). Free, but the plugin needs a [paid Claude plan](https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin), and Zapier may add a bill.

## Fit for a grooming business

This is the position most groomers are in: client records sit in MoeGo, Gingr, DaySmart Pet or similar. The [pet-specific category](../pet-specific/_overview.md) tracks which offer an API or a Zapier app. Check that Zapier has the exact action you need, not just the app, and that your software plan includes access. For most, a weekly export is the sensible answer. It is enough for win-back, rebooking lists and reports, and it avoids the per-task cost of pulling a year of appointments through Zapier. It is too slow for same-day needs such as filling a cancellation. The wiring recipe is in [_overview.md](_overview.md).

## How a groomer makes money with this

Before any win-back or offer goes out, leave out opt-outs, open complaints, clients who moved and pets that have died. Texts need a written opt-in, and in Canada so does email.

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Ask how your grooming software can be reached, for one named job.
2. If the answer is "export only", schedule a weekly appointment and client export, or set a reminder to download it.
3. Give that file to `reactivate` for win-backs and `report-builder` for weekly numbers.
4. Add a standing automation only where timing matters, such as a day-before reminder your software does not already send.

The money comes from the work this unblocks, not from the connection. The saving is skipping a paid integration project that a weekly file can replace.

Example prompt: "I use [grooming software]. Check whether there is a Claude connector or a Zapier app for it. I only need a weekly list of clients whose last appointment was more than 8 weeks ago. Read-only. Tell me the cheapest reliable way and what it would cost each month."
