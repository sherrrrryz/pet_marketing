---
title: design-critique (Anthropic design plugin)
domain: skills
type: cro-and-landing-pages
angle: anthropic-design--design-critique
skill_name: design-critique
publisher: Anthropic (knowledge-work-plugins, design plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/design
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Figma connector]
licence: Apache-2.0
cost: free
maintenance: "installed v1.2.0; anthropics/knowledge-work-plugins 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-design--accessibility-review.md, coreyhaines31--cro.md, anthropic--frontend-design.md, ../design-and-brand/_overview.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# design-critique (Anthropic design plugin)

## What it is

A slash-command skill in Anthropic's `design` knowledge-work plugin, read from the copy installed on this machine (plugin version 1.2.0; upstream at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/design)). One short `SKILL.md`. Category 15 (`design-and-brand`) owns design critique in general; it is filed here because its practical use for a groomer is reviewing a web page or booking screen.

## What it does

Gives structured feedback on a design, mockup or screenshot across five lenses and ends with three prioritized recommendations.

## Trigger conditions

Phrases such as "review this design", "critique this mockup", "what do you think of this screen", or sharing a Figma link or screenshot for feedback at any stage from exploration to polish. Invoked directly as `/design-critique <Figma URL, screenshot or description>`.

## Inputs and outputs

Inputs: the design itself (Figma URL, image file or a description), context (what it is, who it is for, what stage), and an optional focus such as "mobile only". Output: a markdown report with an overall impression, a usability table with red/yellow/green severity, visual-hierarchy notes (what the eye lands on first and whether that is right), a consistency table, accessibility checks, a "what works well" list and three priority recommendations.

## Tools and connectors required

None required: a phone screenshot is enough. If a design tool (Figma) is connected it pulls the file and inspects components and tokens; if a user-feedback source is connected it cross-references tickets. Neither matters to a typical groomer.

## Method it encodes

Five lenses in order:

1. First impression in about two seconds: what draws the eye, is that the right thing, is the purpose obvious.
2. Usability: can the user reach their goal, are interactive elements obvious, are there unnecessary steps.
3. Visual hierarchy: reading order, emphasis, whitespace, type.
4. Consistency: spacing, colour, type, and similar things behaving alike.
5. Accessibility: contrast, touch-target size, readability, alt text.

Feedback rules: be specific (its example is a button competing with the navigation), explain why, propose an alternative, say what works, and match the stage of the design.

## Quality and depth

Shallow by design: about 3.5k characters, a framework and an output template with no numeric thresholds and no domain knowledge. Its value is the forced structure and the fact that it works from a screenshot, which is the only artifact most owners can produce. It says nothing about conversion, copy, speed or local-business content.

## Maintenance, licence and cost

Apache-2.0, free, maintained by Anthropic; installed here as part of Cowork's design plugin.

## Fit for a grooming business

High as a first-look tool precisely because it needs nothing but screenshots. The two-second question ("what draws the eye first, and is that correct?") is the right question for a booking-focused page: on a phone the answer should be the service promise and the Book or Call control, not a slideshow or a cookie notice. The usability lens catches extra steps in a booking widget; the accessibility lens catches small tap targets and pale text.

Limits: it will not tell the owner that prices, hours or reviews are missing unless told the page's job. State the context in the prompt. It also critiques look, not load time. Pair with `coreyhaines31--cro.md` for conversion structure and `anthropic-design--accessibility-review.md` for a fuller accessibility pass.

Suits every business type, including home-based groomers whose "site" is a booking-software landing page or a link-in-bio page.

## How a groomer makes money with this

- Screenshot the homepage, the top service page and each step of the booking flow on your phone; run the critique on each; fix the three priority items per screen.
- Run the same critique on the two nearest competitors and note what their first screen does that yours does not.
- Repeat after any redesign; ten minutes per quarter.

Example prompt: "/design-critique (attached: 4 phone screenshots of my booking flow). Context: mobile dog-grooming van, visitors arrive from Google Maps on phones, the only goal is a completed booking request or a call. Focus on mobile, on what the eye hits first, and on any step I could remove."
