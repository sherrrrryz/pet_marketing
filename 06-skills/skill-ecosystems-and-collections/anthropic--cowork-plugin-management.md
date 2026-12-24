---
title: cowork-plugin-management: cowork-plugin-customizer and create-cowork-plugin (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--cowork-plugin-management
skill_name: cowork-plugin-customizer; create-cowork-plugin
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/cowork-plugin-management
kind: builder-tool
runs_on: [cowork]
requires: [Cowork desktop app with access to mounted plugin directories and the outputs folder]
licence: Apache-2.0
cost: free
maintenance: "plugin v0.2.2; parent repo last push 2026-12-18; both skills listed as available in this session"
verification: read-skill-text-partial
unread: "no record of reading its four reference files"
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--skill-creator.md, anthropic--plugin-dev.md, anthropic--small-business-plugin.md, anthropic--knowledge-work-plugins.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# cowork-plugin-management (Anthropic)

## What it is

A two-skill plugin from [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/cowork-plugin-management) for people who are not developers: one skill tailors an existing plugin to a business, the other builds a new plugin by conversation. Both skill files were read from the repo.

## What it does

- `cowork-plugin-customizer` (9.7 KB): adapts a plugin's connectors and skill text to the tools and habits of one organization.
- `create-cowork-plugin` (13.3 KB): guides a new plugin from idea to a packaged `.plugin` file.

## Trigger conditions

Customizer: customize, set up, configure, tailor or tweak a plugin, its connectors or one of its skills. Creator: create, build, scaffold or design a plugin. Both declare a compatibility requirement for the Cowork desktop environment; the customizer aborts with an explanation if it cannot find the plugin's files (for example in a remote session).

## Inputs and outputs

Input: the name of an installed plugin, or a description of the workflow to package. Output: a modified or new plugin delivered as a `.plugin` file, with a plain-language summary of what changed and where each answer came from.

## Tools and connectors required

None required. If knowledge connectors (chat, documents, email) are attached, the customizer searches them for the organization's tool names, processes and conventions before asking the user.

## Method it encodes

Customizer:

1. Locate the plugin and check for `~~` placeholders. If present, run a generic setup that replaces every placeholder (the tool-category markers Anthropic's templates use). If absent, do either a scoped change to the part the user named or a general customization.
2. Gather intent with a single open question when the user gave no context.
3. Gather context from connected knowledge sources, then build a to-do list and work through it, asking only for what could not be found.
4. Search for MCP servers that match the tools identified and wire them in.
5. Package and summarize.

Two rules stand out: never rename the plugin or its skills, and keep all user-facing wording non-technical, with no mention of placeholders.

Creator: five phases (discovery, component planning, design and clarifying questions, implementation, review and package), with reference files for component schemas and example plugins. It teaches the same `~~` convention so that a plugin built for one salon can be shared and re-customized for another.

## Quality and depth

Short and procedural, with the right guard rails for lay users. Less rigorous than `skill-creator`: there is no test or evaluation loop, so a customized plugin is only as good as the answers supplied. The customizer's context-gathering step assumes a company with Slack and shared docs, which a solo groomer will not have; it then simply asks.

## Maintenance, licence and cost

Apache-2.0, maintained in Anthropic's repo, free. Cowork only.

## Fit for a grooming business

High, because it is the intended route from a generic plugin to a groomer's own. The realistic workflow: install `small-business`, then ask the customizer to swap in the salon's actual payment, email and calendar tools and to rewrite specific skills (for example, make `reactivate` use breed-based rebooking intervals and the salon's no-show policy). The `~~` convention is also how a "growth agent for groomers" could ship: one template plugin with placeholders for booking software, SMS tool and review platform, customized per salon in a conversation.

## How a groomer makes money with this

1. Customize `small-business` once: your tools, your service menu, your rebooking intervals by coat type.
2. Rewrite the win-back and review-reply skills with your policies: message only clients with a recorded written opt-in, skip STOP replies, open complaints and pets that have died, and send any review about an injury to you. Still read every draft.
3. Multi-location: customize once, share the `.plugin` file with each manager.

Example prompt: "Customize the small-business plugin for my grooming salon: we use Square for payments and appointments, Mailchimp for email, and our rebooking interval is 4 weeks for doodles and 8 weeks for short coats."
