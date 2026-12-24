---
title: referral-program (alirezarezvani / claude-skills)
domain: skills
type: reviews-referrals-and-reputation
angle: alirezarezvani--referral-program
skill_name: referral-program
publisher: Alireza Rezvani (alirezarezvani/claude-skills, marketing-skill folder)
source_url: https://github.com/alirezarezvani/claude-skills/blob/main/marketing-skill/skills/referral-program/SKILL.md
kind: skill-pack
runs_on: [claude-code, codex, gemini-cli, cursor]
requires: [none; Python 3 for the bundled ROI calculator]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; skill metadata version 1.0.0, updated 2026-03-06 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its two reference files or one script"
jobs: [reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [comparison.md, coreyhaines31--referrals.md, mbfinotti--referral-incentive-design.md, ../../03-pet-marketing/referral-programs/_overview.md, ../../03-pet-marketing/referral-programs/benchmarks.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# referral-program (alirezarezvani/claude-skills)

## What it is

A referral and affiliate program skill in the `marketing-skill` folder of a large multi-domain skill library ([skill text](https://github.com/alirezarezvani/claude-skills/blob/main/marketing-skill/skills/referral-program/SKILL.md)). The repository mirrors each skill into Codex, Gemini and other agent folders. This skill ships two reference files and one Python script. The library has no review-response or reputation skill of its own; its only review material is a set of reply templates inside `local-seo-manager`, written around an appliance-repair example.

## What it does

Designs a new referral program, diagnoses an underperforming one, or launches an affiliate program, and models the economics with a calculator.

## Trigger conditions

Designing or fixing a referral, affiliate or ambassador program, before rewards are set.

## Inputs and outputs

Inputs: what is sold, the ideal customer, lifetime value, acquisition cost by other channels, B2B or B2C, and for an existing program its referral rate, conversion rate and reward structure. The calculator takes JSON: lifetime value, acquisition cost, number of active customers, monthly referral rate, referrals per referrer, referral conversion rate, referrer and friend rewards, monthly overhead, churn, months to model. Outputs: a program spec, a scorecard against benchmarks, an ROI comparison of reward options, program copy, or an affiliate launch checklist.

## Tools and connectors required

None. The calculator is a local script the agent runs; without Python the agent can do the same arithmetic by hand. Nothing is sent or published.

## Method it encodes

- Three modes: design, optimize, affiliate launch.
- The same four-stage loop as the coreyhaines skill (trigger, share, convert, reward), with more explicit advice per stage: pre-filled but editable share message, personal link, immediate reward notification.
- Decision rule on sidedness: under a 1% referral rate go double-sided; above 5% single-sided is more profitable.
- Sizing rule: account credit at least 10% of the first month's value; cash capped at 30% of the first payment; a reward under 5% of lifetime value is flagged as too small.
- Tiered rewards capped at three levels.
- A benchmark table for diagnosis: program awareness, active referrers, share rate, referred conversion, reward redemption. The figures are stated without sources.
- "Proactive triggers": the agent is told to flag asking at signup, undersized rewards, missing reward notifications, generic share messages, lost attribution, and affiliates without a partner kit.
- One listed trigger moment is an NPS prompt after support that leads to a referral ask for scores of 9 to 10. That is fine for referrals. Copying the same filter onto a public review request would be review gating.

## Quality and depth

Medium. Compared with [coreyhaines31's referrals](coreyhaines31--referrals.md) it is close to a sibling: same loop, same before-starting questions, same referral-versus-affiliate split. What it adds is the numeric rules of thumb, the diagnostic benchmark table and a runnable calculator. What it lacks is any review, testimonial or compliance content. Examples are SaaS milestones ("your 10th team member joined").

## Maintenance, licence and cost

MIT, free. The repository is active; this skill's own metadata was last updated in March 2026.

## Fit for a grooming business

The calculator is the reason to use it. A groomer can enter real numbers and see whether a $20-and-$20 offer pays back, which most referral advice never checks. Everything about in-app prompts, dashboards and feature unlocks is irrelevant. "Active users" becomes active clients; "aha moment" becomes the first pickup where the owner sees the dog. Check the stated benchmarks against [grooming referral benchmarks](../../03-pet-marketing/referral-programs/benchmarks.md) before trusting them.

## How a groomer makes money with this

This skill ships a script and reference files we have no record of reading. Before installing or running it, have someone who reads code check them, and keep that exact version. Rewards go to clients only: give nothing of value to vets, clinics or their staff ([rules](../../01-marketing/legal-compliance/vet-referral-fees-and-co-venture-rules.md)), and tell the friend the referrer is rewarded.

- Model before launching. Example inputs: 400 active clients, 3% refer in a month, 1.5 referrals each, 40% convert, $20 to the referrer and $20 to the friend, $0 overhead. That is about 7 new clients a month for about $290 in rewards, roughly $40 per new client, or about $80 if half would have come anyway, to compare with what Google Ads costs you (illustrative arithmetic on assumed rates, not a benchmark).
- Use the sidedness rule: if almost nobody refers today, make the offer double-sided.
- Use the proactive-trigger list as a pre-launch check: is the referrer told the same day their friend booked?

Example prompt: "Run the referral ROI calculator for my grooming salon: lifetime gross profit per client [my figure, after groomer pay and supplies, not sales], acquisition cost $45, 400 active clients, 3% refer per month, 1.5 referrals each, 40% convert, $20 reward each side, no software cost, 3% monthly churn, 12 months. Then compare against $10 each side and against a free nail trim for the referrer only."
