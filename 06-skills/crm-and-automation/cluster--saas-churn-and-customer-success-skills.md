---
title: SaaS churn and customer-success skills — churn-prevention (coreyhaines31), churn-prevention and customer-success-manager (alirezarezvani)
domain: skills
type: crm-and-automation
angle: cluster--saas-churn-and-customer-success-skills
skill_name: churn-prevention; customer-success-manager
publisher: Corey Haines (coreyhaines31); Alireza Rezvani (alirezarezvani)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/churn-prevention
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor, gemini-cli]
requires: [none; alirezarezvani skills include Python scripts that need Python 3.7+]
licence: MIT
cost: free
maintenance: "coreyhaines31/marketingskills 68.2k stars, last push 2026-12-22, skill v2.0.9; alirezarezvani/claude-skills 31.6k stars, last push 2026-12-05, skills v1.0.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [rebook-and-retain]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [anthropic-small-business--reactivate.md, ../strategy-and-planning/_overview.md, ../email-and-sms/_overview.md, ../../01-marketing/retention-loyalty-memberships/membership-design.md, ../../02-pet-grooming/recurring-revenue-programs/_overview.md, ../../01-marketing/legal-compliance/gift-card-and-membership-auto-renewal-law.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# SaaS churn and customer-success skills

## What it is

Three method-only skills from the two largest community marketing packs. Corey Haines's [`churn-prevention`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/churn-prevention) and Alireza Rezvani's [`churn-prevention`](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/churn-prevention) are near-duplicates in scope and structure: same three modes, same five-stage cancel flow, same reason-to-offer mapping idea. Rezvani's [`customer-success-manager`](https://github.com/alirezarezvani/claude-skills/tree/main/business-growth/skills/customer-success-manager) is a different thing: B2B account health scoring. None connects to any data. The same Haines pack also has `marketing-loops` (recurring agent jobs, including a churn-signal watch), which is filed under [strategy-and-planning](../strategy-and-planning/_overview.md) and only linked here.

## What it does

- **Both churn-prevention skills:** design a cancellation flow (exit survey, a save offer matched to the reason, clear confirmation, post-cancel follow-up), improve an existing one, or set up failed-payment recovery (retries and a dunning email sequence).
- **customer-success-manager:** three Python scripts that score customer health, churn risk and expansion potential from a JSON file, plus QBR and success-plan templates.

## Trigger conditions

Haines: when the user wants to reduce churn or asks why customers cancel, or whether to offer a discount or a pause; it sends win-back email requests to the pack's `emails` skill. Rezvani: designing a cancel flow, save offers, exit surveys or dunning; health scores go to `customer-success-manager`.

## Inputs and outputs

- **In:** churn rate, subscriber count, billing provider, plan structure, cancellation reasons; for the CSM scripts, a JSON file with usage, support, relationship and contract fields per account.
- **Out:** a flow design, survey options, offer map, email sequence and metrics plan as text; the scripts print scores as text or JSON.

## Tools and connectors required

None. Haines's skill points to billing and retention tools (Stripe, Churnkey and similar) and reads a product-marketing context file if present. Rezvani's churn skill sizes revenue at stake with a calculator script first.

## Method it encodes

- **Two kinds of churn.** Voluntary (the customer decides) and involuntary (the payment fails) need different fixes; the second is often easier.
- **One-question exit survey**, 5–8 options, most common first, no guilt.
- **Match the offer to the reason.** Too expensive → modest discount or downgrade; not using it → pause; temporary need → pause; closed business → no offer. Haines sets 20–30% for 2–3 months as the range and warns that 50% trains people to cancel for deals.
- **Pause, capped at 1–3 months.**
- **Never hide the cancel option.** Haines's text adds that offers must be ones the business has approved and that cancellation steps must stay available; it cites US law on simple cancellation.
- **Dunning:** a four-email sequence over about 10 days, blame-free wording, a direct update link.
- **Measure saves by later retention**, not the click.
- **CSM skill:** weighted health score (usage 30%, engagement 25%, support 20%, relationship 25%).

## Quality and depth

Haines: about 3,100 words, two reference files, evals, version 2.0.9, kept current (it tracks the 2025–26 status of the FTC click-to-cancel rule). Rezvani's churn skill: about 1,700 words, two references and a calculator, last updated March 2026; thinner and less cautious. The CSM skill is well engineered but its inputs (seat counts, login frequency, executive sponsors) do not exist in a grooming business.

## Maintenance, licence and cost

Both MIT and free. Haines's pack is the more actively maintained.

## Fit for a grooming business

Useful for one grooming product only: **memberships and prepaid plans**. A groomer running a monthly membership on a card has exactly the SaaS problems these skills solve: members cancelling, and cards failing. The reason-to-offer map translates well (too expensive → move from 4-week to 6-week plan; moving away or pet died → no offer, send condolences; seasonal → pause for winter). The dunning sequence transfers almost unchanged. What is baggage: in-app cancel pages, feature roadmaps, MRR, cohort tooling, A/B tests. Most grooming churn is not a cancellation at all; it is a client who silently does not rebook, which these skills do not address. For that, use [reactivate](anthropic-small-business--reactivate.md). `customer-success-manager` rates 1 for a groomer; it is recorded because it is prominent. Auto-renewal rules vary by state ([membership auto-renewal law](../../01-marketing/legal-compliance/gift-card-and-membership-auto-renewal-law.md)).

## How a groomer makes money with this

First check that the agreement members signed covers billing, retries, pauses and plan changes. Honor a cancellation request at once, whether or not the client answers a question or hears an offer. If a pet has died, cancel, make no offer and stop all messages. Have a person check a failed payment before retrying the card. Have someone read any script before running it.

1. Write a one-question "why are you cancelling?" list for your membership and an approved response for each reason.
2. Add a pause option (one or two cycles) and a step-down plan.
3. Set up four failed-card messages over ten days with a payment link.
4. Track how many saved members are still active 90 days later.

With 60 members at $70 a month, cutting monthly cancellations from 4 to 3 keeps about $840 of annualized revenue per month of improvement (illustrative arithmetic).

Example prompt: "I run a grooming membership: $70 a month for one full groom, 60 members, billed through Square. Design a simple cancellation conversation for my front desk, with one question and the right response to each answer, and a failed-card text sequence. No dark patterns."
