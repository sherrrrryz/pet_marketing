---
title: cro, landing-page-audit and ab-test-plan (digital-marketing-pro)
domain: skills
type: cro-and-landing-pages
angle: digital-marketing-pro--cro
skill_name: cro / landing-page-audit / ab-test-plan
publisher: Indranil Banerjee (indranilbanerjee/digital-marketing-pro)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/cro
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor]
requires: [python3.10+ for scripts, plugin brand profile (optional)]
licence: AGPL-3.0
cost: free
maintenance: "1.0k stars, last push 2026-12-22 (observed 2026-12-24); plugin version 3.48.0"
verification: read-skill-text-partial
unread: "all reference files except the landing-page one"
jobs: [convert-leads, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--cro.md, coreyhaines31--ab-testing.md, cluster--alirezarezvani-cro-suite.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/website-conversion-optimization/benchmarks.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# cro, landing-page-audit and ab-test-plan (digital-marketing-pro)

## What it is

The conversion module of Indranil Banerjee's `digital-marketing-pro` plugin ([source](https://github.com/indranilbanerjee/digital-marketing-pro/tree/main/skills/cro)), a large agency-oriented plugin (its manifest claims 164 skills and 24 agents). The module is a 16k-character `cro` skill with six reference files (11k to 17k characters each), two slash-command skills (`landing-page-audit`, `ab-test-plan`), a `cro-specialist` agent definition and Python scripts for sample size and significance. The `cro` skill, `landing-page-audit` skill and the landing-page reference were read; the other references were sized and outlined only.

## What it does

Scores a landing page, plans and reads A/B tests with real arithmetic, optimizes forms, pricing pages and checkout, and logs each recommendation with a metric and a due date so it can be checked later.

## Trigger conditions

`cro`: any request to audit or improve a landing page, form, pricing page or checkout, to size or interpret a test, to prioritize conversion fixes, or to diagnose a low-converting funnel. `landing-page-audit`: one specific URL and the question why it is not converting. `ab-test-plan`: how many visitors per variant and how long to run.

## Inputs and outputs

Inputs: URL or description, baseline conversion rate, monthly traffic, the conversion goal (the audit command lists "call" among valid goals), business model, traffic sources, device split, test history, tech stack and constraints. For message match it wants the upstream ad or email text. Outputs: a scored audit (six dimensions, each 1 to 10) with the top five fixes; a section-by-section report with severity and ICE scores; a test plan; a form specification with before/after field list; and a table of recommendation / metric / expected direction / check-by date.

## Tools and connectors required

Python 3.10 or newer for a sample-size script, `significance-tester.py`, `campaign-tracker.py` and `recommendation-tracker.py`. A brand profile stored under `~/.claude-marketing/brands/` is read automatically if the plugin's brand-setup has been run; without it the skill proceeds on general practice. No external accounts.

## Method it encodes

- A **weighted 0 to 100 landing-page score**: above-fold clarity 20%, call-to-action and form 20%, trust 15%, copy 15%, visual design 10%, mobile 10%, speed 10%, backed by a 55-item checklist and score bands (below 40 means rebuild).
- The slash command uses a simpler six-dimension version: above-fold clarity, trust signals, form friction, message match, page speed, mobile experience.
- Tests follow an if/then/because hypothesis, ICE ranking, one variable, no peeking, and scripts for sample size and significance. It warns that absolute and relative minimum detectable effect differ by orders of magnitude.
- Every recommendation must carry a metric, a direction and a future check date or the tracker script refuses it. This is the most disciplined follow-through in the category.
- An explicit **low-traffic rule**: sites with fewer than roughly 1,000 conversions a month should skip split tests, implement best practice directly, measure before and after, and use small-sample user testing.
- Edge cases for regulated industries, seasonal peaks and mobile-first vs desktop-first.
- Each skill opens with an instruction to treat fetched content as untrusted data.

## Quality and depth

Deep: the largest CRO body of text found (about 100k characters across the module). The scoring rubric makes audits comparable over time. Weaknesses: heavyweight plugin machinery (brand profiles, agents, trackers) that a solo groomer does not need; B2B/e-commerce examples; the checklist rewards removing navigation and showing customer logos, which is wrong for a local salon site.

## Maintenance, licence and cost

Free. AGPL-3.0-only, which matters only to someone building a product on top of it: a derived "growth agent for groomers" offered as a service would have to publish its source. Pushed two days before observation.

## Fit for a grooming business

Useful with re-framing. The scored rubric, the mobile and speed dimensions, the message-match check for Google Ads landing pages, and above all the low-traffic rule and the check-by-date table suit a local business well. A groomer should install it only if willing to carry the whole plugin; otherwise borrow the method (score, fix top five, set a check date).

## How a groomer makes money with this

- Before installing, have someone technical read the plugin's instructions and scripts, and keep to that version.
- Score the homepage and the top service page, fix the five highest-impact items, re-score in 30 days against bookings.
- For any Google Ads or Local Services traffic, run the message-match check with the ad text pasted in.
- Use the check-by table as a monthly owner ritual: which changes moved online bookings.

Example prompt: "/digital-marketing-pro:landing-page-audit https://mysalon.example/dog-grooming. Traffic: Google Maps and a search ad that says 'Same-week dog grooming in Tacoma'. Target action: call or online booking. I get about 900 visits a month, so do not propose A/B tests; give me before/after measures with check dates."
