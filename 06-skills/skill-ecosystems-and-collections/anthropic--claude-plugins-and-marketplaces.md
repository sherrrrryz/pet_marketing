---
title: Claude plugins and plugin marketplaces (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--claude-plugins-and-marketplaces
skill_name: Claude plugins (Claude Code, Cowork, claude.ai) and marketplaces
publisher: Anthropic
source_url: https://claude.com/docs/plugins/overview
kind: format
runs_on: [claude-ai, claude-desktop, cowork, claude-code]
requires: [a Claude account; per-connector accounts with each outside service]
licence: format documented by Anthropic; each plugin carries its own licence
cost: free format; connected services billed by their providers
maintenance: "docs read 2026-12-24; claude-plugins-official 50.5k stars, last push 2026-12-21"
verification: read-readme
jobs: []
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--claude-skills-format.md, cluster--official-directories.md, anthropic--small-business-plugin.md, anthropic--cowork-plugin-management.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Claude plugins and plugin marketplaces (Anthropic)

## What it is

A plugin packages skills, MCP connectors, commands and agents so they install as one unit. Anthropic's consumer docs are at [claude.com/docs/plugins/overview](https://claude.com/docs/plugins/overview); the Claude Code side is at [code.claude.com/docs/en/discover-plugins](https://code.claude.com/docs/en/discover-plugins). A marketplace is a catalog (a `marketplace.json`) that lists plugins and where to fetch them.

## What it does

Gives one install for a whole job function. The Anthropic `small-business` plugin, for example, is 44 skills plus 35 pre-wired connectors in one click (see [anthropic--small-business-plugin.md](anthropic--small-business-plugin.md)).

## Trigger conditions

After install, the plugin's skills fire on matching requests exactly as stand-alone skills do, and appear as slash commands in the form `/<plugin>:<skill>`.

## Inputs and outputs

A plugin folder holds `.claude-plugin/plugin.json` (manifest), optional `.mcp.json` (connectors), `skills/`, `commands/`, `agents/`, and in Claude Code optionally hooks. Cowork packages it as a `.plugin` file.

## Tools and connectors required

Two install paths, and the difference matters for a non-technical owner:

- **claude.ai / desktop app / Cowork:** open Plugins (or Customize > Plugins), pick a listed plugin, add a marketplace URL, or upload a plugin. A plugin is saved to the account, so it is then available in chat, Cowork and Claude Code without reinstalling.
- **Claude Code:** `/plugin marketplace add owner/repo` then `/plugin install name@marketplace`, with user, project or local scope. Plugins installed this way stay on that machine.

## Method it encodes

The format's opinion is separation of concerns: skills hold method, `.mcp.json` holds tool wiring, and customization swaps one without rewriting the other. Anthropic's knowledge-work plugins mark tool-specific spots with `~~` placeholders so a customizer skill can replace "your CRM" with the real product.

Trust model, as documented:

- Directory-listed plugins get automated validation and a security scan on every version; those checks do not cover a plugin added from a marketplace URL or uploaded by the user.
- In Claude Code a plugin can run hooks, monitors, MCP server processes and `bin/` executables with the user's privileges; the docs open with the statement that a plugin "can execute arbitrary code on your machine with your user privileges" ([security page](https://code.claude.com/docs/en/plugins/security)).
- Auto-update is on by default for the official marketplace and off for most third-party ones, so files reviewed once can change later where it is on.

## Quality and depth

The format is mature: scopes, dependencies, per-plugin context-cost display (tokens added every turn and when invoked) for official-marketplace plugins, and org-level controls on Team and Enterprise.

## Maintenance, licence and cost

Actively maintained. The official repo README (cached copy read locally) says third-party submissions have moved to `claude.ai/directory/manage` and that `marketplace.json` is being reduced to Anthropic's own plugins. The cached manifest still lists 316 plugins.

## Fit for a grooming business

Best practical unit for a groomer: one click, connectors included, approvals built in. Baggage: most plugins assume a team with Slack, a CRM and a data warehouse. Chat skips a plugin's agents and hooks; Cowork and Claude Code run them. Community packs that only document `/plugin marketplace add` need Claude Code or the "Add marketplace" option in claude.ai.

## How a groomer makes money with this

1. Install from the listed directory first (scanned), not from a pasted GitHub URL. Check what each plugin may read, send or change, and keep approval on.
2. Prefer plugins whose connectors match what you already pay for (Square, QuickBooks, Mailchimp, Google Calendar, Canva).
3. In Claude Code, run `claude plugin details <name>` to see what a plugin adds to every session and remove unused ones.

Example prompt: "Which of my installed plugins has a skill for winning back clients who have not booked in 10 weeks? Run it on this export (first name, pet name, last visit, opt-in status). Include only clients with a recorded written opt-in; leave out anyone who replied STOP, has an open complaint, or whose pet has died. Drafts only."
