---
title: marketing-monday (Anthropic small-business plugin)
domain: skills
type: strategy-and-planning
angle: anthropic-small-business--marketing-monday
skill_name: marketing-monday
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/marketing-monday
kind: claude-skill
runs_on: [cowork, claude-code]
requires: [one of PayPal / Shopify / HubSpot or file exports; optional Square, Stripe, Mailchimp, QuickBooks, Gmail]
licence: Apache-2.0
cost: free (connected tools carry their own subscriptions)
maintenance: "small-business plugin v1.35.4 dated 2026-12-16; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24); not installed on this machine"
verification: read-skill-text
jobs: [report-results, fill-the-book, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--marketing-loops.md, anthropic-marketing--campaign-plan.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketing-monday (Anthropic small-business plugin)

## What it is

A workflow skill in Anthropic's `small-business` plugin (44 skills, v1.35.4), read at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/marketing-monday). It chains two sibling skills, `growth-pulse` and `review-reputation`, adds a competitor scan, and returns one weekly growth page. It is the nearest first-party thing to a standing "what do I do about marketing this week" planner for an owner-operator.

## What it does

Answers four questions in one read: is growth working, what are customers saying, what did competitors change, and which three actions matter this week. Offers once to run on a weekly schedule.

## Trigger conditions

Owner phrasings such as asking how marketing is doing, wanting a weekly growth check or Monday growth brief, asking what to do about growth this week, or asking to set up a weekly marketing update.

## Inputs and outputs

Inputs: connected payment, CRM, email and ad tools, or CSV exports and pasted reviews; a saved competitor watchlist (asked for on first run). Output: a one-page brief with a headline, numbers with comparisons, customer themes with verbatim quotes, dated competitor changes, and exactly three ranked actions, each with the number that justifies it and a rough value. Review replies are a separate approval queue.

## Tools and connectors required

One of PayPal, Shopify or HubSpot is enough; Square, Stripe, Mailchimp, QuickBooks, Gmail and TikTok Ads add layers. The sibling `growth-pulse` text states that zero connectors is supported: it asks for exports and builds the same page from files.

## Method it encodes

Pull every source in parallel; compute five views (channel trend, funnel conversion, campaign return, product performance, sentiment) and mark anything missing "n/a" rather than dropping it. Then look for the connections between views: sentiment sliding while revenue holds is treated as an early warning; a growing quiet-customer list beside a new competitor is read as churn with a cause. Competitor findings must separate observed facts from inference and be dated. Actions are capped at three and ranked by impact, not ease. If nothing needs to change, the skill is told to say so rather than invent tasks. Nothing posts, sends or spends without per-item approval; win-back work is handed to the `reactivate` skill.

## Quality and depth

About 1,650 words plus the two chained skills and `growth-pulse` reference files for data sources and thresholds. Unusually disciplined about honesty (no blended attribution, no invented numbers, quiet weeks reported as quiet). Weakness for this category: it reviews and prioritizes; it does not build an annual plan, an offer or a price change.

## Maintenance, licence and cost

First-party, Apache-2.0, actively versioned. Free; value depends on what is connected.

## Fit for a grooming business

Written for owner-operators, so the tone fits. The data model leans to e-commerce and B2B pipelines (deals, SKUs, win rate). A groomer's facts live in grooming software (MoeGo, Gingr, DaySmart and similar), none of which appears in the connector list read here, so expect the export path: weekly appointment, rebooking and revenue reports as CSV. Square users get a native revenue layer. Works for all four business types; chains should run it per location.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Run it weekly from a Square or grooming-software export so the three actions are driven by real rebooking and revenue numbers.
- Put the two or three nearest competitors on the watchlist to catch price moves before deciding your own increase.
- Use the quiet-customer signal as the trigger for a win-back text you approve, only to clients with a written opt-in, leaving out open complaints and pets that have died.

Example prompt: "Give me my Monday growth brief. Attached: last week's and the prior week's appointment export, with names, phones, emails and addresses removed, and my Square sales summary. Competitors to watch: [three local salons]. I care about rebooking rate and new-client count."
