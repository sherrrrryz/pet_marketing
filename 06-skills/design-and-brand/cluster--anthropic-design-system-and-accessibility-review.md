---
title: design-system and accessibility-review (Anthropic design plugin)
domain: skills
type: design-and-brand
angle: cluster--anthropic-design-system-and-accessibility-review
skill_name: design-system, accessibility-review
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none (optional Figma and project-tracker connectors)]
licence: Apache-2.0 (upstream repo; no licence file in the installed copy)
cost: free with a Claude plan
maintenance: "installed design plugin v1.2.0; upstream repo 38.6k stars, last push 2026-12-18"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic-design--design-critique.md, cluster--figma-plugin-skills.md, comparison.md, ../cro-and-landing-pages/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# design-system and accessibility-review (Anthropic design plugin)

## What it is

Two more skills from Anthropic's `design` plugin (installed v1.2.0; family at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). Both are slash commands that output a structured markdown report. They are grouped here because both are built for software product teams and are marginal for a groomer.

## What it does

- `/design-system` has three modes: audit a component library for naming inconsistencies and hard-coded values, document a component (variants, states, accessibility notes), or extend the system with a new pattern.
- `/accessibility-review` audits a design or page against WCAG 2.1 AA and lists findings by principle with severity and a fix.

## Trigger conditions

Design-system: auditing, documenting or extending tokens and components. Accessibility: "audit accessibility", "check a11y", "is this accessible", or a review before handoff.

## Inputs and outputs

Input: a Figma URL, a web URL, a screenshot or a description. Output: an audit with summary counts, tables per category, a color-contrast table and ranked fixes.

## Tools and connectors required

None required. Figma lets the agent inspect real color values and component properties; a project tracker lets it file tickets per finding. Without connectors the review relies on what the model can see or fetch.

## Method it encodes

Design-system defines the system as tokens, components and patterns and holds four principles, the first being consistency over creativity. The audit scores token coverage and component completeness.

Accessibility-review carries a short WCAG reference grouped as perceivable, operable, understandable and robust: 4.5:1 contrast for normal text, 3:1 for large text and interface elements, keyboard access, visible focus, 44 by 44 pixel touch targets, labels on inputs. It lists eight common failures and a five-step test approach, and it admits that automated checks catch only about a third of issues, so manual screen-reader testing is still needed.

## Quality and depth

Shallow. Each is a few kilobytes of checklist and template with no reference files. Accurate, but no more than a competent summary.

## Maintenance, licence and cost

Ships with the design plugin at v1.2.0. The upstream repo (38.6k stars, last push 2026-12-18) is Apache-2.0; the installed copy carries no licence file.

## Fit for a grooming business

`design-system` assumes a component library and has almost nothing to give a salon; a groomer's "design system" is a one-page brand sheet, which the brand-identity skill covers better. `accessibility-review` has a narrow but real use: a booking page with pale gray text, tiny tap targets or unlabeled form fields loses bookings from older clients and from anyone on a phone in sunlight. Accessibility complaints against small-business websites are also a legal exposure in the US; that needs checking with a local attorney, not a skill.

## How a groomer makes money with this

- Run the accessibility review on the booking page and contact form once. Fix contrast and tap-target findings first; both affect every mobile visitor.
- Check the brand colors: if the logo color fails 4.5:1 on white, pick a darker shade for text before printing menus and signs.
- Ignore `design-system` unless a web developer is building a custom site.

Example prompt: "/accessibility-review Here is my online booking page URL and a phone screenshot. Check text contrast, button size and form labels, and give me a short fix list I can send to my website person."
