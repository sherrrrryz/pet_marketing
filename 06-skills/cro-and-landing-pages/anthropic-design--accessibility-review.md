---
title: accessibility-review (Anthropic design plugin)
domain: skills
type: cro-and-landing-pages
angle: anthropic-design--accessibility-review
skill_name: accessibility-review
publisher: Anthropic (knowledge-work-plugins, design plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/design
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Figma and project-tracker connectors]
licence: Apache-2.0
cost: free
maintenance: "installed v1.2.0; anthropics/knowledge-work-plugins 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-design--design-critique.md, vercel--web-design-guidelines.md, cluster--core-web-vitals-and-pagespeed.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# accessibility-review (Anthropic design plugin)

## What it is

A slash-command skill in Anthropic's `design` plugin, read from the installed copy (plugin version 1.2.0; upstream at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/design)). One `SKILL.md` of about 4k characters.

## What it does

Audits a design or live page against WCAG 2.1 level AA and returns findings grouped by the four WCAG principles, with severity and a fix for each.

## Trigger conditions

"Audit accessibility", "check a11y", "is this accessible?", or a review of contrast, keyboard navigation, touch-target size or screen-reader behaviour before handoff. Invoked as `/accessibility-review <Figma URL, URL or description>`.

## Inputs and outputs

Input: a Figma link, a page URL, a screenshot or a description. Output: a markdown audit with a summary count (critical / major / minor), findings tables under Perceivable, Operable, Understandable and Robust that cite the specific criterion, a colour-contrast table (foreground, background, ratio, required, pass or fail), a keyboard-navigation table, a screen-reader table, and a short priority-fix list.

## Tools and connectors required

None required. With a design tool connected it reads exact colour values, font sizes and target sizes; with a project tracker connected it can open a ticket per finding. With only a screenshot the agent estimates contrast and target size by eye and cannot test keyboard or screen-reader behaviour at all.

## Method it encodes

A quick-reference list of the criteria that matter most in practice: alt text (1.1.1), semantic structure (1.3.1), text contrast of at least 4.5:1 and 3:1 for large text (1.4.3), non-text contrast (1.4.11), keyboard operability (2.1.1), focus order and visible focus (2.4.3, 2.4.7), touch targets of at least 44 by 44 CSS pixels (2.5.5), error identification and labels (3.3.1, 3.3.2), and name/role/value (4.1.2). It lists eight common failures (missing form labels, focus traps in modals, auto-playing media and so on) and a five-step testing order: automated scan, keyboard only, screen reader, contrast check, zoom to 200%.

It is honest about its limits: it notes that automated scanning catches roughly 30% of issues and tells the user to follow up with real assistive technology.

## Quality and depth

Shallow to medium: a compact checklist and a thorough output template, no scripts, no automated testing. It targets WCAG 2.1; the Pagina and Vercel skills in this folder reference newer 2.2 criteria. It is aimed at product designers handing work to engineers.

## Maintenance, licence and cost

Apache-2.0, free, maintained by Anthropic.

## Fit for a grooming business

Moderate, and more commercial than it sounds. Three of its checks are conversion checks in disguise for a local, phone-first audience:

- **Touch targets**: a Call or Book control smaller than about 44px, or crowded against other links, loses taps.
- **Contrast**: pale-grey prices and hours on white, or text over photos, are unreadable outdoors on a phone.
- **Form labels and error messages**: placeholder-only fields and vague errors are a common cause of abandoned booking and contact forms.

There is also a risk angle: US small businesses do receive ADA-related demand letters over website accessibility (unsourced, from general knowledge; how exposed a given salon is depends on state and circumstances and needs local legal advice). An audit plus fixes is a cheap precaution, not a guarantee of compliance.

What does not transfer: Figma inspection, ticket creation, ARIA detail an owner on a hosted builder cannot change. Many issues inside a third-party booking widget can only be reported to the vendor. Suits all business types; multi-location chains with custom sites get the most from the full audit.

## How a groomer makes money with this

- Run it on the homepage and booking page URL; fix what the site builder lets you fix: button size, colours, alt text on photos, visible field labels.
- Send the booking-widget findings to the software vendor's support.
- Re-check after theme changes. Older owners and anyone on a cracked or sunlit phone benefit, which is a real share of pet owners.

Example prompt: "/accessibility-review https://mysalon.example/book. I can only change colours, text sizes, button sizes and image alt text in my site builder. List the issues in that set first, with the exact contrast ratios, then list separately what I should report to my booking-software vendor."
