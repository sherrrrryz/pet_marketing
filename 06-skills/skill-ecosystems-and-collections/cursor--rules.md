---
title: Cursor rules and AGENTS.md (Cursor)
domain: skills
type: skill-ecosystems-and-collections
angle: cursor--rules
skill_name: Cursor rules (.cursor/rules/*.mdc) and AGENTS.md
publisher: Cursor
source_url: https://docs.grok.com/build/agents-window/rules
kind: format
runs_on: [cursor]
requires: [Cursor editor]
licence: proprietary product; rule files are plain text you own
cost: needs a Cursor plan
maintenance: "docs read 2026-12-24 (cursor.com/docs/context/rules redirected to docs.grok.com)"
verification: read-readme
jobs: []
grooming_fit: 1
applies_to: [multi-location]
revenue_lever: other
related: [agentskills--open-standard-and-npx-skills.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cursor rules and AGENTS.md (Cursor)

## What it is

Rules are reusable instruction files that a coding editor injects into the model's context. The documentation URL `cursor.com/docs/context/rules` returned a permanent redirect to [docs.grok.com/build/agents-window/rules](https://docs.grok.com/build/agents-window/rules) on 2026-12-24; that page documents the "Agents Window" with mixed Grok Build and Cursor naming and still uses `.cursor/rules` paths. This file describes what that page states and nothing more.

## What it does

Keeps standing guidance ("always write in our brand voice", "our site uses this page template") in front of the model without re-typing it.

## Trigger conditions

Project rules carry frontmatter fields `description`, `globs` and `alwaysApply`. From those, a rule applies always, attaches when matching files are open, is picked by the agent from its description, or is invoked manually by @-mention.

## Inputs and outputs

Four kinds, per the page: project rules in `.cursor/rules` with the `.mdc` extension (version-controlled); user rules (global preferences); team rules managed from a dashboard on Team and Enterprise plans; and `AGENTS.md`, a plain markdown file in the project root or subfolders, where nested files combine and the more specific one wins.

## Tools and connectors required

The editor. Rules can also arrive bundled in plugins from marketplaces. The page read does not mention `SKILL.md`; skills reach Cursor through the `npx skills` CLI (skills.sh lists Cursor as a supported agent) and through packs that ship a `.cursor-plugin/plugin.json` (digital-marketing-pro and notfair do).

## Method it encodes

Rules are always-on or file-scoped context, not on-demand procedures. Compared with a skill:

- No progressive disclosure: an always-applied rule costs context on every request.
- No bundled scripts or reference folders.
- File-glob activation fits code ("when editing `*.tsx`") and has no natural meaning for marketing tasks.

`AGENTS.md` is the part that matters outside Cursor. Several marketing packs read for this folder ship an `AGENTS.md` at repo root (coreyhaines31, claude-seo, localseoskills, digital-marketing-pro, openclaudia) as the lowest-common-denominator instruction file for any agent.

## Quality and depth

A thin format by design. `dgtldept/claude-marketing` shows the conversion pattern: its README describes generating one Cursor rule file per skill from the same source.

## Maintenance, licence and cost

Product documentation is live but its hosting and branding changed, so re-check before relying on any path or field name.

## Fit for a grooming business

Low. This is a developer-tool format. It matters to a groomer only indirectly: if an agency or freelancer maintains the salon's website in such an editor, a rules file is where the salon's voice, service list and local-SEO page template should live so every edit follows them. A multi-location group with an in-house web person is the only realistic user.

## How a groomer makes money with this

1. If a contractor builds your site with an AI editor, ask for an `AGENTS.md` in the repo containing your services, prices, service area, booking link and tone, so pages stay consistent and you can hand the site to another contractor.
2. Do not pay for a "Cursor rules pack" for marketing; the same content as skills runs in tools you can actually use.

Example prompt (for the contractor's agent): "Follow AGENTS.md. Add a service-area page for Cedar Park using the mobile-grooming page template."
