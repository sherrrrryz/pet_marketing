---
title: frontend-design (Anthropic), with a note on web-artifacts-builder
domain: skills
type: cro-and-landing-pages
angle: anthropic--frontend-design
skill_name: frontend-design
publisher: Anthropic
source_url: https://github.com/anthropics/skills/tree/main/skills/frontend-design
kind: claude-skill
runs_on: [claude-code, claude-ai, cowork]
requires: [none]
licence: Apache-2.0 (plugin LICENSE file); skill frontmatter points to LICENSE.txt
cost: free
maintenance: "official marketplace plugin v1.1.1, cached locally; anthropics/skills 211k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-design--design-critique.md, cluster--alirezarezvani-landing-page-generators.md, wix--wix-plugin.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/website-conversion-optimization/website-platforms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# frontend-design (Anthropic)

## What it is

Anthropic's visual-design skill for building web pages and interfaces. It exists in two places with the same text: the `frontend-design` plugin in the official Claude Code marketplace (read from the local cache, plugin version 1.1.1) and the [`anthropics/skills`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) repository (full files compared on 2026-12-24 and identical). A single `SKILL.md`, no scripts or references.

## What it does

Guides the agent to produce a page with a deliberate, subject-specific look instead of the default generated style: palette, typography, layout, motion and on-page writing. It is a design-direction skill, not a conversion skill and not a deployment tool.

## Trigger conditions

Loads when the agent is building new UI or reshaping an existing one and needs aesthetic direction, typography choices, or to avoid templated defaults.

## Inputs and outputs

Input: a brief. If the brief does not say what the subject is, the skill tells the agent to propose a concrete subject, audience and primary job and confirm it. Output: first a short design plan (four to six named hex colours, typefaces and their roles, a layout concept with ASCII wireframes, guiding principles), then code, typically a single HTML page or components.

## Tools and connectors required

None. It suggests taking screenshots for self-critique where the environment allows. Publishing the result is a separate matter (see the site-builder files in this folder).

## Method it encodes

- Ground the design in the subject's own world: its materials, vernacular and audience. A toy brand and an analyst dashboard should not look alike.
- The hero opens with the most characteristic thing about the subject, in whatever form fits; the big-number-plus-gradient treatment is called out as a default to avoid.
- One or two typefaces chosen on purpose, a clear type scale, line length under about 80 characters.
- A candid list of current generated-design tells: cream background with serif and terracotta accent; near-black with one acid accent; newspaper hairlines; identical rounded cards with soft shadows; all-caps eyebrow labels, middle-dot meta strings, arrows on buttons.
- Two passes: write the plan, test it against "would I have produced this for any similar brief", revise, then build.
- Avoid accenting a single word in a headline.
- Restraint: one bold element, everything else quiet; a quality floor of responsive-to-phone, visible focus, reduced motion.
- Motion only where it draws attention once or answers a user action.
- A writing section: name things as users understand them; a button says what happens; one job per written element. The skill's own phrasing is that words are there "to make it easier to understand and use".
- The brief always wins: if the client asks for one of the default looks, follow it.

## Quality and depth

About 9k characters, all judgement and no boilerplate; the most useful design guidance of any page-building skill reviewed. It contains nothing about conversion structure: no call-to-action placement, proof, forms, speed or local-business elements. When the brief lacks copy, it lets the agent write its own, so check every price, claim and review on the page.

## Maintenance, licence and cost

Free. Maintained by Anthropic in both the marketplace and the skills repository.

## Fit for a grooming business

High as the "make it not look generic" half of a page build. A grooming brand has a rich subject world (coats, towels, tile, a specific neighbourhood, the owner's own dogs) and this skill pushes the agent to use it, which matters when every competitor uses the same template. The owner must supply real photos and facts and must pair it with a structure source (`coreyhaines31--cro.md` or `../../01-marketing/website-conversion-optimization/_overview.md`), otherwise the result can be beautiful and still bury the Book button. Suits any business type; the output is code, so a non-technical owner needs an agent that can also publish.

### Note: web-artifacts-builder

`anthropics/skills` also carries [`web-artifacts-builder`](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) (read in full). It is tooling, not guidance: shell scripts that scaffold a React + TypeScript + Tailwind + shadcn/ui project and bundle it into one HTML file for a claude.ai artifact, with a single style warning against centred layouts, purple gradients and Inter. It needs Node and a shell and is meant for multi-component interactive artifacts. Grooming fit 2: overkill for a brochure page, plausible for a small interactive tool such as a price estimator by breed and coat.

## How a groomer makes money with this

- Have an agent draft the homepage or a campaign page with this skill, using your own photos and colours, so the site looks like your salon and not like a template.
- Ask for the design plan first and approve it before any code is written.
- Publish through a connected site builder and track bookings before and after the redesign.

Example prompt: "Use frontend-design. Brief: homepage for a one-groomer cat-only salon in Portland called Whisker Room; audience is anxious cat owners; the page's one job is a booked appointment (button links to my booking URL) or a tap-to-call. Photos are in ./photos. Show me the design plan and wireframe first, phone layout before desktop."
