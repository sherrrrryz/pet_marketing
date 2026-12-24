---
title: cro (coreyhaines31/marketingskills)
domain: skills
type: cro-and-landing-pages
angle: coreyhaines31--cro
skill_name: cro
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/cro
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22 (observed 2026-12-24); skill metadata version 2.2.1"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--alirezarezvani-cro-suite.md, coreyhaines31--ab-testing.md, coreyhaines31--popups.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/booking-funnel/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# cro (coreyhaines31/marketingskills)

## What it is

The page-and-form conversion skill in Corey Haines's `marketingskills` pack ([source](https://github.com/coreyhaines31/marketingskills/tree/main/skills/cro)): a `SKILL.md`, three reference files, one small Node script and an evals file. It runs in any agent that reads Agent Skills and replaces the pack's former `page-cro` and `form-cro` skills.

## What it does

- Audits a marketing page (homepage, landing, pricing, feature, blog) and says what to change first.
- Audits lead, contact, demo and quote forms field by field.
- Simplifies a cluttered page and proves it with before/after counts.
- Produces a backlog of test hypotheses by page type.

## Trigger conditions

Loads when the user wants more conversions from a page or form, asks what to change first or whether to add or remove a field, or shares a URL for feedback. Account signup, onboarding, popups and split tests go to sibling skills.

## Inputs and outputs

Inputs: the page (URL, HTML or screenshot), page type, the single primary conversion goal, and where traffic comes from. It reads a product-marketing context file (`.agents/product-marketing.md`) if there is one, then asks for what is missing: conversion rate, the steps after the page, and what has been tried.

Output: a markdown report in four fixed blocks: quick wins, high-impact changes, test ideas, and two or three alternative headlines and button labels with rationale. A form audit adds a fix and priority per problem and a recommended field list.

## Tools and connectors required

None. With web access the agent reads the live page; otherwise paste the copy or a screenshot. The optional `screen-counts.mjs` script needs Node; it counts words and flags jargon and weak button labels, not buttons or steps.

## Method it encodes

Seven dimensions, ranked by impact: a clear offer (understood within about five seconds), headline, call to action, visual hierarchy, trust signals, objections, friction. Opinions worth noting:

- One primary action per page; button text should name the value, not the mechanism.
- A **phone-first first-screen check**: at phone width, before scrolling, the promise, at least one proof point and the phone number or primary action must all be visible.
- Landing pages repeat the ad's message and drop extra navigation.
- `references/screen-simplification.md` adds a "three answers" test (what is it, what do I get, where do I act) and a count table: words, filled buttons, other exits, steps before the result.
- `references/form.md` treats every field as a cost and suggests splitting a form into steps past five or six fields, easy questions first. It says to make the phone field optional where possible and put it late, the opposite of what a groomer wants. Its completion-loss percentages per field have no source.
- `references/experiments.md` is a bare list of test ideas by page type, with no warning about how much traffic a test needs.

## Quality and depth

I read the main file, all three references, the script and the evals. Structured, specific and regularly revised; the simplification reference is the strongest part, and it protects prices and warnings from cuts. Weaknesses: examples are mostly software (free trial, demo request, customer logos). Booking appears only as calendar-embed tests on demo pages, and before/after images as one test idea. Nothing on maps, hours, service menus or click-to-call tracking.

## Maintenance, licence and cost

MIT, free. The most-starred marketing skill pack found (68.2k stars on 2026-12-24), pushed two days earlier.

## Fit for a grooming business

Strong with light adaptation. The five-second test, single action, phone-width check and step count transfer directly to a booking page. The quote-form advice suits a new-client form (breed, size, coat, last groom): short steps, saved progress, a stated reply time. Ignore the pricing-tier, logo-wall and demo-routing advice. Tell the agent that the conversion is "book online or tap to call", that most visitors are on a phone, and that the phone number is required. Treat its test ideas as changes to make, not split tests; one salon rarely has the traffic. See `../../01-marketing/website-conversion-optimization/_overview.md` for the page standards this skill lacks.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run it on the homepage and on each service page; implement the quick wins the same day (button label, phone number in the header, review count beside the button).
- Use the count table to cut the steps between landing and a confirmed appointment; compare with `../../01-marketing/booking-funnel/online-booking-ux.md`.

Example prompt: "Use the cro skill on my grooming salon homepage (URL). The only goal is a booked first appointment via the Book Now button or a tap-to-call. 80% of visitors are on phones from Google Maps. Give me quick wins I can make in my site builder today, and run the three answers test at phone width."
