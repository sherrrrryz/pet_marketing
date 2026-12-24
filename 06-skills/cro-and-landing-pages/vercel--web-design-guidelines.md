---
title: web-design-guidelines (Vercel)
domain: skills
type: cro-and-landing-pages
angle: vercel--web-design-guidelines
skill_name: web-design-guidelines
publisher: Vercel (vercel-labs/agent-skills)
source_url: https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli]
requires: [access to the site's source files]
licence: not stated (agent-skills repo); MIT for the upstream web-interface-guidelines rules
cost: free
maintenance: "vercel-labs/agent-skills 36.3k stars, last push 2026-12-11; rules repo vercel-labs/web-interface-guidelines 1.5k stars, last push 2026-10-05 (observed 2026-12-24); skill version 1.1.0"
verification: read-skill-text-partial
unread: "parts of the linked guidelines page, read in outline"
jobs: [convert-leads]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: acquisition
related: [comparison.md, anthropic-design--accessibility-review.md, cluster--core-web-vitals-and-pagespeed.md, kostja94--pagina-page-builder.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# web-design-guidelines (Vercel)

## What it is

A code-review skill in Vercel's [`agent-skills`](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) pack. The `SKILL.md` is a thin wrapper; the substance is a bundled rules file pinned to a specific commit of Vercel's public [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) (about 8k characters, read at outline level with the Forms, Images and Touch sections read in full).

## What it does

Reads the UI source files the user names and reports every place they break the guidelines, in a terse `file:line` list an editor can click through.

## Trigger conditions

Requests such as "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices". If no files are given it asks which to review.

## Inputs and outputs

Input: a file path or glob pattern in a codebase. Output: findings grouped by file, one line each, no narrative. It does not look at a rendered page, a URL or a screenshot.

## Tools and connectors required

File access in a coding agent. The skill tells the agent to use the bundled rules snapshot and not to fetch rules from the network; it records the upstream commit and a checksum, with a documented procedure to refresh.

## Method it encodes

Rule sections: accessibility, focus states, forms, animation, typography, content handling, images, performance, navigation and state, touch and interaction, safe areas and layout, dark mode, locale, hydration safety, hover states, content and copy, plus an anti-pattern list to flag. Examples of rules with direct conversion consequences:

- Form inputs need `autocomplete`, a meaningful `name`, and the correct `type` and `inputmode` (so a phone field brings up the number pad and autofill works).
- Never block paste; labels must be clickable; errors appear inline beside the field and the first error receives focus.
- The submit button stays enabled until the request starts, then shows progress.
- Images need explicit width and height (prevents layout shift); below-the-fold images lazy-load; the critical above-the-fold image gets fetch priority.
- `touch-action: manipulation` to remove the double-tap delay; avoid auto-focus on mobile.

It is a compliance checker: no prioritization, no judgement about what matters most, no business context.

## Quality and depth

Deep on front-end craft, zero on marketing. The pinned, checksummed rules file is a good supply-chain practice other packs lack. Several rules assume React/Next.js idioms.

## Maintenance, licence and cost

Free. The `agent-skills` repository shows no licence in GitHub's metadata (so treat reuse terms as not stated); the upstream guidelines are MIT. Both are maintained by Vercel; the rules repo was last pushed in October 2026.

## Fit for a grooming business

Low for owners, real for developers. It only works on source code, so a salon on Wix, Squarespace, a booking-software mini-site or a WordPress theme it did not write gets nothing from it. It becomes relevant when a page has been generated as code by an agent (for example with `anthropic--frontend-design.md` or `cluster--alirezarezvani-landing-page-generators.md`) or when a multi-location chain has a custom site: running it before publishing catches the small form and tap defects that quietly lose mobile bookings.

For owners without code, `anthropic-design--accessibility-review.md` (works on a URL or screenshot) and the tools in `cluster--core-web-vitals-and-pagespeed.md` cover the same ground from the outside.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- If an agent built your landing page as HTML, have it run this skill on the file before publishing and fix every Forms, Images and Touch finding.
- Chains: add it to the web agency's pre-release checklist for location and booking pages.
- The form rules alone (number pad on the phone field, autofill, inline errors) may reduce abandoned contact and quote forms on phones (unsourced estimate).

Example prompt: "Run web-design-guidelines on ./site/index.html and ./site/book.html. Report only findings in the Forms, Images, Performance and Touch sections, then fix them. The phone field must open the numeric keypad and support autofill."
