---
title: product-brainstorming (Anthropic product-management plugin)
domain: skills
type: strategy-and-planning
angle: anthropic-product-management--product-brainstorming
skill_name: product-brainstorming
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none]
licence: Apache-2.0
cost: free
maintenance: "installed product-management plugin v1.2.0; upstream repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the closing sections, after line 150"
jobs: [raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--marketing-council.md, coreyhaines31--marketing-ideas.md, ../../03-pet-marketing/grooming-offers/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# product-brainstorming (Anthropic product-management plugin)

## What it is

A conversational thinking-partner skill in Anthropic's `product-management` plugin, installed on this machine (local `SKILL.md`, first 150 lines read: the four modes and the frameworks; the closing sections were not read). It is written for software product managers but is the only installed first-party skill whose job is to challenge an idea before it becomes a plan.

## What it does

Runs one of four modes: explore a problem, generate solutions, test assumptions, or explore strategy. It produces conversation, not a document: questions, alternative options and the riskiest assumption with a cheap test.

## Trigger conditions

Exploring a new opportunity, generating answers to a product problem, stress-testing an idea, or wanting a sparring partner before settling on a direction.

## Inputs and outputs

Input is whatever the user says about the idea or problem. Output is dialogue. No files, no template.

## Tools and connectors required

None.

## Method it encodes

The skill tells the agent to be opinionated and push back. In problem exploration it asks who has the problem and what they do today, and separates symptoms from causes. In ideation it requires at least five to seven distinct approaches before judging any, including one that does the opposite and one that removes something. In assumption testing it lists every stated and unstated assumption across user, problem, solution, business, feasibility and adoption, finds the one that kills the idea if wrong, and proposes the cheapest test. Frameworks offered as tools rather than forms: How Might We questions, jobs to be done, opportunity-solution trees, first principles, SCAMPER.

## Quality and depth

About 2,600 words, single file. Well written and behaviour-focused. No marketing content at all: nothing on channels, pricing or offers.

## Maintenance, licence and cost

First-party, Apache-2.0, free.

## Fit for a grooming business

The method transfers; the examples (onboarding, tooltips, feature specs) do not. Useful when a groomer is weighing a structural change: a membership, a mobile van, a cat-only day, dropping low-margin breeds, a self-wash station. The owner must supply the facts (capacity, average ticket, rebooking rate) because the skill has none. For marketing-specific disagreement, `marketing-council` is the closer fit.

The sibling `roadmap-update` skill (Now / Next / Later boards, RICE and ICE scoring) was read and judged too software-specific to file; its prioritization frameworks could rank a groomer's project list but add little over a plain list.

## How a groomer makes money with this

- Before launching a membership, have it list the assumptions (enough clients on a four-to-six-week cadence, staff capacity on peak days, no cannibalizing of full-price visits) and design a ten-client pilot.
- Use ideation mode to get seven ways to fill Tuesdays, then pick two to test.
- Use the "what happens if we do nothing" question on any project that costs more than a week of revenue.

Example prompt: "Be my sparring partner. I run a solo home salon, six dogs a day, booked three weeks out. I am thinking of a $79/month unlimited-bath membership. List every assumption this depends on, tell me which one is riskiest, and give me the cheapest test."
