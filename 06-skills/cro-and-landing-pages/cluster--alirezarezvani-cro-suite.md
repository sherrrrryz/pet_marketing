---
title: CRO suite — page-cro, form-cro, popup-cro, signup-flow-cro, ab-test-setup (alirezarezvani/claude-skills)
domain: skills
type: cro-and-landing-pages
angle: cluster--alirezarezvani-cro-suite
skill_name: page-cro / form-cro / popup-cro / signup-flow-cro / ab-test-setup / onboarding-cro / paywall-upgrade-cro
publisher: Alireza Rezvani (alirezarezvani/claude-skills)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/page-cro
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor, gemini-cli]
requires: [python3 for the bundled scripts (optional)]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05 (observed 2026-12-24); skill metadata version 1.0.0, updated 2026-03-06"
verification: read-skill-text-partial
unread: "most of five of the seven skills, and the script"
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--cro.md, coreyhaines31--popups.md, coreyhaines31--ab-testing.md, cluster--alirezarezvani-landing-page-generators.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# CRO suite (alirezarezvani/claude-skills)

## What it is

Seven CRO skills in the `marketing-skill/skills/` folder of Alireza Rezvani's large multi-domain pack ([source](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills)): `page-cro`, `form-cro`, `popup-cro`, `signup-flow-cro`, `ab-test-setup`, `onboarding-cro`, `paywall-upgrade-cro`. `page-cro` and `form-cro` were read in full; `popup-cro`, `signup-flow-cro` and `ab-test-setup` at frontmatter level; `onboarding-cro` and `paywall-upgrade-cro` were seen in the file listing only. The same repository also has a `cro-advisor` under `c-level-advisor/`, which is a Chief *Revenue* Officer persona, not conversion optimization.

## What it does

The same jobs as the coreyhaines31 skills (page audit, form audit, popup design, signup flow, test planning), each with a small Python script that does a mechanical first pass.

## Trigger conditions

`page-cro`: a homepage, landing, pricing or feature page that gets few signups, sales or clicks. `form-cro`: a lead, contact, demo or checkout form that underperforms or is being designed. `popup-cro`: creating or fixing a popup, modal, exit-intent, slide-in or banner. `signup-flow-cro`: low registration or trial-start conversion. `ab-test-setup`: before planning or launching any split test, or when asked whether a result is significant.

## Inputs and outputs

Inputs mirror the Haines skills: page type, single conversion goal, traffic source; for forms, the field list and what each field is used for downstream. `page-cro` output opens with a numeric score from its script, then quick wins, high-impact changes, test ideas and copy alternatives. `form-cro` output is an issue/impact/fix/priority audit, a recommended form design (required and optional fields, order, labels, error messages, layout) and test hypotheses.

## Tools and connectors required

Python 3 for the scripts; no accounts or API keys. `conversion_audit.py` takes an HTML file or a URL and counts buttons, CTA-like links, form fields, testimonial markers, logo images and social-proof numbers. `form_field_analyzer.py` takes a JSON description of a form and flags field count, required ratio and high-friction fields. `ab-test-setup` names a `sample_size_calculator.py`, and `signup-flow-cro` a `funnel_drop_analyzer.py` (not opened). Without Python the skills still work as checklists.

## Method it encodes

`page-cro` is word-for-word close to an earlier version of coreyhaines31's page skill: the same seven ranked dimensions, the same page-type frameworks, the same output blocks, and it reads the older `product-marketing-context.md` file name. It is best understood as a **fork of the Haines skill with a script bolted on**. It lacks the later Haines additions (phone-width first-screen check, three-answers test, count table).

`form-cro` is tighter than its ancestor and states numeric thresholds: three to five fields as the working ceiling for lead forms, seven or more required fields as a high-priority finding, each required field must have a named downstream use, phone/company-size/address named as the main abandonment drivers, validation on blur, never clear fields on error, value-specific button text. A playbook reference file carries the detail.

## Quality and depth

Medium. The scripts are the differentiator: they give a repeatable number, which is useful for before/after comparison, but the HTML scan is keyword- and tag-based and will not see a third-party booking widget loaded in an iframe or by JavaScript. Version 1.0.0 dated March 2026 while the upstream it derives from has moved on.

## Maintenance, licence and cost

MIT, free. The repository is active (pushed 2026-12-05) but these particular skills show no version bump since March 2026.

## Fit for a grooming business

Same transfer and same SaaS baggage as the Haines `cro` skill, one notch lower because the phone-first rule is missing and the form rule treats a phone-number field as a problem to justify. For a groomer the phone number is the lead. Useful specifically when the owner (or an agent) wants a quick, scriptable score on a saved copy of the homepage before and after edits.

Choose this over coreyhaines31 only if you are already installing the alirezarezvani pack for other reasons; do not install both, the overlap is near-total.

## How a groomer makes money with this

- Before installing, have someone technical read the instructions and every script, and keep to that version.
- Save the homepage HTML, run the audit script, record the score, fix what it flags (no visible button, no review count, too many fields), run again.
- Describe the contact or quote form to `form-cro` and cut to name, mobile, dog and message.

Example prompt: "Use page-cro on this saved copy of my mobile-grooming homepage. Goal: tap-to-call or the 'Request a visit' form. Run the audit script first, then give me quick wins. Treat the phone field as required and justified."
