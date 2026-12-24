---
title: Anthropic human-resources plugin (interview-prep, draft-offer, onboarding, comp-analysis, policy-lookup and others)
domain: skills
type: ops-and-bookkeeping
angle: cluster--anthropic-human-resources-plugin
skill_name: interview-prep, draft-offer, onboarding, comp-analysis, policy-lookup, performance-review, recruiting-pipeline, people-report, org-planning
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Slack, Gmail, Notion, Atlassian]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.3.0; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: capacity
related: [cluster--anthropic-small-business-hiring.md, anthropic-operations--process-doc.md, comparison.md, ../../02-pet-grooming/hiring-training-retention/performance-management.md, ../../02-pet-grooming/hiring-training-retention/retention-and-culture.md, ../../02-pet-grooming/staffing-compensation/wage-benchmarks-us-canada.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Anthropic's `human-resources` knowledge-work plugin ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources)): nine skills for people-operations teams. I read the opening sections of `interview-prep` (37 lines), `draft-offer` (82), `onboarding` (104), `comp-analysis` (92) and `policy-lookup` (94). The remaining four I saw by name only.

## What it does

- `interview-prep`: a structured interview kit: four to six competencies, behavioral and situational questions with probes, a 1-4 scorecard, a debrief template.
- `draft-offer`: an offer letter built from role, level, location, pay, start date and manager.
- `onboarding`: a pre-start, day-one, week-one and 30/60/90-day plan.
- `comp-analysis`: market benchmarking, band placement and equity modeling.
- `policy-lookup`: answers staff questions from a pasted or connected handbook.
- `performance-review`, `recruiting-pipeline`, `people-report`, `org-planning`: review cycles, pipeline tracking, headcount reporting, org design.

## Trigger conditions

Phrases such as "interview plan for", "scorecard for", a candidate ready for an offer, a start date coming up, "what should we pay a [role]", or a plain-language policy question.

## Inputs and outputs

Short structured inputs per skill; outputs are markdown documents and tables. No files are produced unless paired with the docx skill.

## Tools and connectors required

None. The plugin's connectors are collaboration and knowledge-base tools; it has no payroll or HRIS connector bundled.

## Method it encodes

- Interviews: same questions for every candidate, questions mapped to competencies, scored on rubrics instead of impressions, more than one interviewer.
- Offers: a compensation table with base, equity, signing bonus and target bonus.
- Onboarding: a checklist that assumes accounts, laptop, Slack, a buddy and recurring meetings.
- Compensation: total compensation as base plus equity plus bonus plus benefits, varied by level, location and company stage.

## Quality and depth

Shallow to medium; mostly output templates with a few principles. The assumptions are those of a venture-funded office employer: equity, levels, laptops, salaried roles. Compared with the Small Business plugin's hiring skills, these have no fairness constraints written out, no approval gates and no file outputs.

## Maintenance, licence and cost

Apache-2.0, version 1.3.0.

## Fit for a grooming business

Low. For hiring, `job-post-builder` and `hiring-screener` in the Small Business plugin do the same work with small-employer defaults; use those (see `cluster--anthropic-small-business-hiring.md`). What is still worth taking from this plugin:

- `interview-prep`'s principle of scored, identical questions transfers directly to a groomer working interview.
- `policy-lookup` is useful once a chain has an employee handbook: staff or managers ask about PTO, tips, dress and phone rules and get the handbook's answer rather than a guess.
- `performance-review` could shape a quarterly groomer review, but the content (rebooking rate, average ticket, add-on rate, redo rate) must come from `../../02-pet-grooming/hiring-training-retention/performance-management.md`.

`comp-analysis` does not fit: it has no notion of commission, tips or a minimum-wage floor, and cites no source for grooming wages. Use `../../02-pet-grooming/staffing-compensation/wage-benchmarks-us-canada.md` and `../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md` instead. Employment law (overtime, tip rules, final pay, non-competes) varies by state and none of these skills checks it.

## How a groomer makes money with this

- Run every groomer candidate through the same scored working interview. Pay them for the time (unpaid trial work can break wage law; check locally) and check your insurance covers them. Fewer bad hires means fewer redo grooms and lost clients.
- Load the handbook once and let managers at each location get consistent answers, reducing owner interruptions.
- Hold a short structured review each quarter focused on rebooking and add-on rates; those two numbers move revenue per groomer.

Example prompt: "Build an interview scorecard for a bather position at my salon. Competencies: safe handling of nervous dogs, drying technique, cleanliness and pace, communication with groomers, reliability. Give me two behavioral questions and one hands-on task per competency, scored 1 to 4 with a description of each level. The hands-on part is a paid trial, supervised at all times."
