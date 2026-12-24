---
title: job-post-builder and hiring-screener (Anthropic Small Business plugin)
domain: skills
type: ops-and-bookkeeping
angle: cluster--anthropic-small-business-hiring
skill_name: job-post-builder, hiring-screener
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/job-post-builder
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none for drafts; optional Gmail, Google Calendar, Google Drive or Microsoft 365, DocuSign, Gusto, Trello; the docx skill for Word output]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan
maintenance: "plugin v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: capacity
related: [cluster--anthropic-human-resources-plugin.md, anthropic-operations--process-doc.md, comparison.md, ../../02-pet-grooming/hiring-training-retention/recruiting-channels-and-job-ads.md, ../../02-pet-grooming/hiring-training-retention/interview-and-working-test.md, ../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../02-pet-grooming/hiring-training-retention/groomer-shortage-data.md]
sourcing: web-researched
last_updated: 2026-12-24
---

## What it is

Two linked skills in Anthropic's Small Business plugin: [`job-post-builder`](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/job-post-builder) and [`hiring-screener`](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/hiring-screener). The first produces the hiring packet; the second runs the funnel from applications to first day. Both skill texts and all 13 reference files were read in full.

## What it does

- **job-post-builder**: from a short brief, writes the job post, a staged interview guide with scoring anchors, a resume-screening rubric and an offer-letter template, as Word files. Optionally prepares a DocuSign draft through the browser, never sent unapproved.
- **hiring-screener**: scores applications against that rubric only, bands them, drafts replies to every applicant, proposes interview slots, and generates an onboarding checklist with a payroll-setup handoff.

## Trigger conditions

Hiring for a role, job descriptions, interview questions or offer letters for the builder; resumes, applicants or "who should I interview" for the screener.

## Inputs and outputs

Inputs: role brief, pay figure or band, interview process; then the applications (uploads or a mail inbox). Outputs: three DOCX documents; a ranked shortlist with quoted evidence; invite, hold and decline drafts; calendar invites; an onboarding checklist.

## Tools and connectors required

Both work from uploads alone, with drafts as the deliverable. Connectors add sending, scheduling and e-signature, each behind approval.

## Method it encodes

Builder:
- Researches three to five comparable live postings and existing documents before writing; if neither is available it says so and does not invent market norms.
- Every required qualification must be checkable from a resume.
- Pay is a number or band, or the section is omitted. "Competitive" is not accepted.
- For businesses under about 25 people the default is a 20-minute phone screen, a working interview and a short final talk. Each stage has four to six questions with scoring anchors for the role.

Screener:
- No rubric, no scoring. It builds one with the owner: three or four must-haves, then weighted extras scored 0 to 3, none worth more than 40%.
- Never scores on name, age, gender, photo, address, school prestige, gaps or formatting; evidence is quoted for every score.
- Four bands, including "cannot assess" for a missing fact, which gets a question instead of a rejection.
- Everyone hears back; declines are kind and prompt with no invented reasons.
- Never files employment paperwork or creates a payroll record on its own; the owner decides the hire.

## Quality and depth

Deep; the fairness rules are specific and practical. The builder's examples are office roles; the screener's is an HVAC shop, closer to a salon. The offer letter assumes a salaried employee with a 401(k) and an IP agreement, and has no terms for commission, tips, tools or client non-solicitation.

## Maintenance, licence and cost

Apache-2.0; maintained with the plugin.

## Fit for a grooming business

Strong with adaptation. Hiring groomers and bathers is a capacity constraint for many shops (`../../02-pet-grooming/hiring-training-retention/groomer-shortage-data.md`). What transfers: checkable requirements, a stated pay structure, structured interviews, fast replies. What a groomer must add: the pay model (commission rate, hourly floor, tips, tool allowance), the content and scoring of the hands-on test and whether it is paid (`../../02-pet-grooming/hiring-training-retention/interview-and-working-test.md`), breed and handling requirements, and where groomers actually look (grooming Facebook groups, grooming schools), since the skill's research step looks at general job boards. Applications often arrive by text or DM with a portfolio of photos rather than a resume; no reference covers scoring photos, though the "cannot assess" band turns a missing fact into a question. Delete offer-letter benefits you do not provide; the letter and any non-compete language need local legal review (`../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md`).

## How a groomer makes money with this

- Fill an empty table faster. Each week a grooming table sits empty is lost revenue at that table's full weekly capacity.
- Post pay and schedule up front to cut unqualified applicants.
- Reply to every applicant within a day; in a small local labor pool, reputation as an employer travels.
- Reuse the same working-test scorecard for every hire, and keep the skill's check-ins at week one, day 14 and day 30.

Example prompt: "We're hiring an experienced dog groomer for our salon: 50% commission with an hourly floor, Tuesday to Saturday, must be comfortable with doodles and large breeds, tools provided except shears. Build the job post, a phone-screen guide, a scored sheet for a paid, supervised working interview (one bath-and-full-groom), and an offer letter template for a commission employee, with no benefits we have not listed."
