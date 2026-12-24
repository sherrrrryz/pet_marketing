---
title: ab-testing (coreyhaines31/marketingskills)
domain: skills
type: cro-and-landing-pages
angle: coreyhaines31--ab-testing
skill_name: ab-testing
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/ab-testing
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22 (observed 2026-12-24); skill metadata version 2.0.9"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [report-results]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--cro.md, growthbook--experiments.md, digital-marketing-pro--cro.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ab-testing (coreyhaines31/marketingskills)

## What it is

The experimentation skill in Corey Haines's pack ([source](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ab-testing)): a 13k-character `SKILL.md`, two references (a sample-size guide and test templates) and evals. Runs in any Agent Skills host.

## What it does

Plans a test (hypothesis, variants, metrics, sample size, duration), supervises it (what to check, what not to touch), reads the result, and runs an ongoing experiment programme with a prioritized backlog and a playbook of winners.

## Trigger conditions

Loads when the user wants to plan, run or read an A/B test, or asks a judgement call: is the result real, can we stop, which version won, is this worth testing at all. Tracking set-up goes to `analytics`; page fixes go to `cro`.

## Inputs and outputs

Inputs: what is being improved, baseline conversion rate, traffic volume, the smallest lift worth detecting, tools available, prior tests. Outputs: a written test plan, a pre-launch checklist, a result interpretation, and a documented playbook entry per experiment.

## Tools and connectors required

None. It names PostHog, Optimizely, VWO, LaunchDarkly and Split as implementation options and links to public sample-size calculators, but does no calculation with code.

## Method it encodes

- Hypothesis template: because of an observation, a change will cause an outcome for an audience, confirmed by named metrics.
- One variable per test; primary, secondary and guardrail metrics declared in advance.
- A quick-reference table of visitors needed per variant at 95% confidence and 80% power. At a 5% baseline, detecting a 20% relative lift needs about 8,200 visitors per variant; at 10% baseline about 3,800.
- No peeking: fix the sample size first and do not stop early or extend a finished test until it turns significant.
- Careful statistics for a marketing skill: it explains what a p-value is and is not, asks for effect intervals, and labels unplanned segment findings as exploratory.
- Opt-in elements (a video, a calculator, a chat widget) should be analysed on the exposed group only.
- Programme layer: ICE scoring, monthly re-prioritization, weekly and quarterly review cadences.

## Quality and depth

Deep and unusually rigorous. The sample-size reference also covers duration rules, multiple variants, sequential testing and a section on what to do when the required sample is too large.

## Maintenance, licence and cost

MIT, free; actively revised.

## Fit for a grooming business

Low, and the skill's own table shows why. A single-location groomer's site typically gets a few hundred to a couple of thousand visits a month (unsourced estimate). At 1,000 visits a month and a 5% booking rate, a two-variant test for a 20% lift needs 16,400 visitors, which is over a year. The honest use of this skill for a groomer is the opposite of its title: ask it whether a test is worth running, get told no, and instead ship the best-practice change and compare before and after.

What does transfer: the hypothesis sentence (forces a reason for each change), guardrail thinking (a shorter booking form must not raise no-shows), the experiment log, and its caution about over-reading small numbers. Multi-location chains and franchises with pooled traffic across many location pages are the only grooming businesses that can run real tests, and even they should test big changes (deposit vs no deposit, online booking vs request form), not button colours.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before changing the booking flow, write the hypothesis and the guardrail in the skill's format; review after 60 days with the same metrics.
- Keep the playbook file: "what we changed, when, bookings before and after". It prevents repeating failed ideas.
- For anything that does have volume (SMS reminder wording sent to the whole client list, Google Ads headlines), use the sample-size table to decide whether a split is feasible.

Example prompt: "Use the ab-testing skill. My salon site gets 1,100 visits a month and 48 online bookings. I want to test a $15 deposit at booking. Is an A/B test feasible? If not, design a before/after comparison with a guardrail on no-show rate and tell me how long to run it."
