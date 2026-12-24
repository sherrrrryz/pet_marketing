---
title: plugin-dev toolkit (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--plugin-dev
skill_name: plugin-dev
publisher: Anthropic
source_url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev
kind: builder-tool
runs_on: [claude-code]
requires: [Claude Code]
licence: Apache-2.0 (claude-plugins-official repo)
cost: free
maintenance: "in claude-plugins-official, 50.5k stars, last push 2026-12-21; cached copy read locally"
verification: read-readme
jobs: []
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [anthropic--skill-creator.md, anthropic--cowork-plugin-management.md, anthropic--claude-plugins-and-marketplaces.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# plugin-dev toolkit (Anthropic)

## What it is

Anthropic's developer toolkit for building Claude Code plugins, listed in the official marketplace under the development category. The README and the outline of its `create-plugin` command were read from the locally cached marketplace copy; the seven skill files were not opened individually.

## What it does

Seven skills, one guided command and three helper agents:

- Skills: `hook-development`, `mcp-integration`, `plugin-structure`, `plugin-settings`, `command-development`, `agent-development`, `skill-development`.
- Command: `/plugin-dev:create-plugin`.
- Agents: `agent-creator`, `skill-reviewer`, `plugin-validator`.

## Trigger conditions

Developer phrasings, per the README: create a hook, add a PreToolUse hook, validate tool use, set up an MCP server in a plugin, organize a plugin's structure. The command is invoked explicitly, optionally with a one-line description of the plugin wanted.

## Inputs and outputs

Input: a plugin idea. Output: a plugin directory with manifest, components, README and validation results, ready for a marketplace.

## Tools and connectors required

Claude Code and a file system. Validation utilities are shell scripts bundled with the skills.

## Method it encodes

The create-plugin command runs eight phases, waiting for the user at key decision points:

1. Discovery: purpose and requirements.
2. Component planning: which of skills, commands, agents, hooks, MCP servers and settings are needed.
3. Detailed design and clarifying questions.
4. Structure creation: directories and manifest.
5. Component implementation, with the agent-creator helper for agents; legacy `commands/` only if explicitly requested.
6. Validation and quality check with the plugin-validator and component-specific checks.
7. Testing and verification in Claude Code.
8. Documentation and next steps for distribution.

It loads the relevant skill per phase, so the builder gets hook guidance only when building hooks. Compared with the two other Anthropic builder tools: `skill-creator` goes deepest on one skill and proves it with evals; `create-cowork-plugin` assembles a plugin conversationally for non-developers; `plugin-dev` is the only one that covers hooks, settings, validation scripts and marketplace publishing.

## Quality and depth

Thorough for engineers. Each skill follows progressive disclosure with references, examples and utility scripts, per the README. Nothing in it is about marketing or any business domain.

## Maintenance, licence and cost

Maintained by Anthropic in the official repo. Free.

## Fit for a grooming business

None for a groomer directly; this is for whoever builds the grooming growth agent as a distributable product. It becomes necessary at the point where that product needs things skills alone cannot do:

- A hook that blocks any outbound text or email until an approval record exists (the approval-gate pattern that `small-business` and `digital-marketing-pro` describe in prose, enforced in code).
- A bundled MCP connector to grooming booking software.
- Settings so each salon's keys and preferences live outside the skills.
- A validated marketplace entry so salons can install with one command or one click.

Relevant only to multi-location operators with technical staff, or to a vendor.

## How a groomer makes money with this

1. Owners: skip it; use `skill-creator` and the Cowork customizer.
2. Builders: prototype skills with `skill-creator`, assemble with `create-cowork-plugin`, then harden with `plugin-dev` (validator, approval hook, marketplace manifest) before giving it to salons.
3. Submit the finished plugin to the claude.ai directory so it receives the automated validation and security scan that listed plugins get.

Example prompt: "/plugin-dev:create-plugin A plugin for dog grooming salons with skills for rebooking, review replies and price-increase notices, a Square connector, and a hook that requires approval before any message is sent."
