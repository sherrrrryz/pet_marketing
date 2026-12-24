---
title: Gemini CLI extensions and Codex plugins (Google / OpenAI)
domain: skills
type: skill-ecosystems-and-collections
angle: cluster--gemini-extensions-and-codex-plugins
skill_name: Gemini CLI extensions; Codex plugins
publisher: Google (Gemini CLI); OpenAI (Codex)
source_url: https://geminicli.com/docs/extensions/
kind: format
runs_on: [gemini-cli, codex, chatgpt]
requires: [a terminal for the CLI routes; vendor account]
licence: formats are vendor-defined; contents carry their own licence
cost: vendor plan
maintenance: "docs read 2026-12-24"
verification: read-readme
jobs: []
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [openai--custom-gpts-and-chatgpt-plugins.md, agentskills--open-standard-and-npx-skills.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Gemini CLI extensions and Codex plugins

## What it is

The Google and OpenAI equivalents of a Claude Code plugin. A **Gemini CLI extension** is a shareable package documented at [geminicli.com/docs/extensions](https://geminicli.com/docs/extensions/). A **Codex plugin** is the OpenAI bundle documented at [learn.chatgpt.com/docs/plugins](https://learn.chatgpt.com/docs/plugins) (the old `developers.openai.com/codex/plugins` URL redirects there).

## What it does

Both wrap the same ingredients Claude plugins wrap, so a pack author can publish one set of `SKILL.md` folders with three thin manifests.

## Trigger conditions

Skills inside either package load by description match, as everywhere else.

## Inputs and outputs

| | Gemini CLI extension | Codex plugin |
|---|---|---|
| Can bundle (per docs read) | prompts, MCP servers, custom commands, themes, hooks, sub-agents, agent skills | skills, MCP servers, browser extensions, hooks |
| Install | `gemini extensions install <github-url>` | Plugins tab in ChatGPT desktop or web; `/plugins` in Codex CLI |
| Where it runs | Gemini CLI | ChatGPT (web, desktop, mobile) and Codex CLI; not the IDE extension |
| Gallery | `geminicli.com/extensions/browse/` | one shared directory for ChatGPT and Codex |
| Manifest seen in pack repos | `gemini-extension.json` | `.codex-plugin/plugin.json` |

The manifest file names in the last row come from the repo trees of `indranilbanerjee/digital-marketing-pro` and `nowork-studio/notfair-plugin` (both ship `gemini-extension.json`) and `coreyhaines31/marketingskills` (ships `.codex-plugin/plugin.json`), not from the vendor pages, which did not state them.

## Tools and connectors required

A terminal for Gemini CLI. The Gemini page also states that Gemini CLI was replaced by Antigravity CLI on 2026-06-18 for unpaid-tier and Google One users, so the consumer path there is in flux. Codex plugins have a click path through the ChatGPT desktop app. Hooks do not run in cloud ChatGPT tasks.

## Method it encodes

Neither format adds method; both are containers. What differs is vetting and reach. The Gemini page read did not describe how gallery extensions are ranked or vetted. The ChatGPT page says workspace admins can import and sync a GitHub marketplace, which mirrors Claude's organization-level control.

## Quality and depth

The interesting signal is on the pack side. Of the packs compared in this folder, these ship more than a Claude manifest:

- `coreyhaines31/marketingskills`: Claude plugin, Codex plugin, `npx skills`, ZIPs for Claude web and Perplexity.
- `indranilbanerjee/digital-marketing-pro`: Claude, Codex, Cursor, Grok, OpenClaw manifests and `gemini-extension.json`.
- `alirezarezvani/claude-skills`: mirror trees under `.gemini/`, `.codex/`, `.vibe/`, `.hermes/`.
- `nowork-studio/notfair-plugin`: Claude, Codex, Cursor manifests and `gemini-extension.json`.
- `AgriciDaniel/claude-seo`: Claude and Codex manifests.

## Maintenance, licence and cost

Both vendor formats are live and changing; names and install paths should be re-checked before writing instructions for a client.

## Fit for a grooming business

Low as a direct tool: Gemini's route is a command line. Relevant only in that a groomer's choice of assistant (Claude, ChatGPT, Gemini) no longer decides which packs are available, provided the pack ships the right manifest. A multi-location operator with IT help could standardise on one pack across staff who use different assistants.

## How a groomer makes money with this

1. Pick the assistant you already pay for; then pick a pack that officially supports it rather than converting one by hand. Before installing a community pack, have someone technical read its instructions and any scripts, and install that exact version.
2. If staff are split between ChatGPT and Claude, choose a pack with both manifests so review replies and client texts follow one method.

Example prompt: "List the skills this plugin added and tell me which one drafts a Google Business Profile post."
