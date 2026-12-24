---
title: Agentic marketing workflows - overview
domain: ai
type: agentic-marketing-workflows
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [what-agents-can-do-today.md, agent-platforms.md, human-in-the-loop-design.md, example-agent-recipes.md, failure-modes-and-guardrails.md, playbook.md, by-business-type.md, metrics.md, revenue-impact.md, ../../no-code-workflows/_overview.md, ../../ai-growth-agent-opportunity/_overview.md, ../../risks-and-compliance/_overview.md, ../../../06-skills/skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../../06-skills/crm-and-automation/_overview.md, ../../../01-marketing/marketing-automation-crm/_overview.md, ../../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../../05-lead-conversion/general/conversion-automation-and-ai/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Agentic marketing workflows

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What this type is

An AI agent is software that is given a goal and a set of tools, plans its own steps, and keeps going until the job is done or it gets stuck. That is different from a chat assistant (which answers when asked) and from a fixed automation (which runs the same steps every time). This folder covers agents that plan and run marketing tasks for a grooming business: weekly growth briefs, lapsed-client rebooking drafts, review replies, cancellation gap-filling, content batches, competitor watches and unanswered-lead sweeps.

As of December 2026 the products are real and usable by a non-technical owner: general assistants with scheduled tasks and connectors (Claude, ChatGPT Work, Gemini), workflow builders with agent steps (Zapier Agents, Make, n8n, Lindy), CRM "AI employees" (GoHighLevel) and advisors inside ad accounts (Google). They are also renamed and repriced often, and the label "agent" is applied loosely; details and dates are in [what-agents-can-do-today.md](what-agents-can-do-today.md) and [agent-platforms.md](agent-platforms.md).

## Why it matters for grooming revenue

Most groomers lose money in the same quiet way: the rebooking text that never gets sent, the cancelled slot that stays empty, the Facebook inquiry answered three days late. Owners know what to do and do not have the hands free to do it. An agent's value is that the preparation happens every week without them: the overdue list is built, the drafts are written with real open slots, and all that is left is ten minutes of approving and sending.

The honest size of the prize, modelled in [revenue-impact.md](revenue-impact.md): roughly $120 to $360 a month net for a single operation on conservative assumptions, about 0.6-2.5% of revenue, capped by how many open slots you have. That is worth an afternoon of setup for an under-booked shop. It is not worth it for a home-based groomer with a full book, and it is not the 20-30% growth that agent vendors imply. Fixed automations inside your booking software, and a person asking for the next appointment at checkout, come first.

The risk side is specific to agents: they take actions, and a wrong action reaches a client. Every recipe here therefore ends in a list you approve, and money, discounts, health remarks and deletions stay permanently off limits.

## Files in this folder

| File | What it contains |
|---|---|
| [what-agents-can-do-today.md](what-agents-can-do-today.md) | Definitions; the five-level autonomy ladder; what is shipping in Dec 2026; a task-by-task verdict for grooming marketing; reliability benchmarks; the data-access wall; where an agent is not worth it |
| [agent-platforms.md](agent-platforms.md) | Five families of agent products with dated prices and caveats; a decision path; a 10-minute pre-purchase check; realistic stack costs by business size |
| [human-in-the-loop-design.md](human-in-the-loop-design.md) | The two-question rule for what needs approval; a grooming action map; the approval queue and item format; copy-paste standing instructions; graduation and demotion rules; the time cost of review |
| [example-agent-recipes.md](example-agent-recipes.md) | Seven recipes with copy-paste instructions: Monday brief, rebooking drafter, review replies, cancellation gap-filler, content batch, competitor watch, lead sweep; the two input files every recipe needs |
| [failure-modes-and-guardrails.md](failure-modes-and-guardrails.md) | Four real cases; a 14-row failure table for grooming; the guardrail checklist; five trap rows to test with; a 15-minute incident runbook; owner mistakes |
| [playbook.md](playbook.md) | A 30-day rollout from readiness check to go/no-go, week by week, then days 31-90; common stalls and fixes |
| [by-business-type.md](by-business-type.md) | What to run, skip and watch for in a home-based solo, a mobile van, an independent salon and a multi-location group, with worked months |
| [metrics.md](metrics.md) | The agent log, a 10-line weekly scorecard, honest revenue attribution with a holdout, the 90-day retention test, promote / fix / cancel rules |
| [revenue-impact.md](revenue-impact.md) | Dollar model for three businesses by recipe; costs including review time; sensitivity table; how agents rank against other uses of the same effort |

Standard angles merged elsewhere: `fundamentals` into what-agents-can-do-today; `tools-and-vendors` into agent-platforms; `prompts-and-templates` into example-agent-recipes and human-in-the-loop-design; `mistakes-and-failure-modes` into failure-modes-and-guardrails; `numbers-and-benchmarks` into what-agents-can-do-today (reliability) and revenue-impact (money).

## The three highest-payoff actions

1. **Run the lapsed-client rebooking drafter every Monday and send the approved texts from 10 am (Tuesday after a holiday Monday), only to clients who agreed to marketing texts and have not opted out.** It needs a $20 assistant, a weekly export with a consent column (phones, emails and addresses removed, model training off) and a one-page facts file. Modelled at $280 to $750 of bookings a month depending on business size, of which $130 to $235 is extra money after costs of the groom and clients who would have returned anyway ([revenue-impact.md](revenue-impact.md), [example-agent-recipes.md](example-agent-recipes.md) recipe 2).
2. **Add the cancellation gap-filler if you lose three or more slots a week,** texting opted-in clients only. A filled hole is worth about $94 to a mobile van ($110 less fuel and supplies), about $65 to a home groomer and about $32 to a commission salon (recipe 4).
3. **Set the guardrails before the first live run.** Read-only data access, the standing rules, the skip-word list and the five trap rows take about 90 minutes and prevent the two failures that cost real money: texts without consent and texts to the wrong person ([failure-modes-and-guardrails.md](failure-modes-and-guardrails.md), [human-in-the-loop-design.md](human-in-the-loop-design.md)).

## Reading order

Under-booked and new to this: [what-agents-can-do-today.md](what-agents-can-do-today.md), then [playbook.md](playbook.md), then recipes 1 and 2. Already using automations: [agent-platforms.md](agent-platforms.md) and [human-in-the-loop-design.md](human-in-the-loop-design.md). Deciding whether to bother at all: [revenue-impact.md](revenue-impact.md) and your section of [by-business-type.md](by-business-type.md).

## Neighbouring types

Inside 04-ai:

- [no-code-workflows](../../no-code-workflows/_overview.md): fixed trigger-and-step automations. Use these when the steps never vary; they are cheaper and more predictable than an agent.
- [ai-lead-capture-chat-and-dm](../ai-lead-capture-chat-and-dm/_overview.md): text, chat and DM agents that talk to prospects.
- [ai-receptionist-and-phone](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md): voice agents.
- [ai-crm-and-marketing-automation](../ai-crm-and-marketing-automation/_overview.md): AI inside CRM, email and SMS platforms.
- [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md): the sequences and offers the rebooking recipe draws on.
- [ai-review-management](../ai-review-management/_overview.md) and [ai-marketing-analytics-and-reporting](../ai-marketing-analytics-and-reporting/_overview.md): depth behind the review and brief recipes.
- [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md): what your booking system already does.
- [tools-landscape](../../tools-landscape/automation-platforms.md): vendor and price truth across the market.
- [risks-and-compliance](../../risks-and-compliance/_overview.md): TCPA, disclosure, privacy and FTC rules.
- [prompt-library](../../prompt-library/marketing-prompts.md): the master prompt collection.
- [build-vs-buy](../../build-vs-buy/_overview.md), [cost-and-roi](../../cost-and-roi/_overview.md), [adoption-roadmap](../../adoption-roadmap/roadmap-by-business-type.md).
- [ai-growth-agent-opportunity](../../ai-growth-agent-opportunity/_overview.md) and [trends-and-outlook](../../trends-and-outlook/_overview.md): where this is heading.

Other domains:

- [06-skills: small-business plugin](../../../06-skills/skill-ecosystems-and-collections/anthropic--small-business-plugin.md), [CRM and automation skills](../../../06-skills/crm-and-automation/_overview.md), [agent templates for n8n, Zapier and Lindy](../../../06-skills/skill-ecosystems-and-collections/cluster--agent-templates-n8n-zapier-lindy.md), [review skills](../../../06-skills/reviews-referrals-and-reputation/comparison.md): packaged agent skills that implement several recipes here.
- [01-marketing: marketing automation and CRM](../../../01-marketing/marketing-automation-crm/_overview.md) and [lapsed customer reactivation](../../../01-marketing/lapsed-customer-reactivation/_overview.md).
- [02-pet-grooming: capacity and scheduling](../../../02-pet-grooming/capacity-scheduling/_overview.md) and [software and booking systems](../../../02-pet-grooming/software-booking-systems/vendor-comparison.md).
- [03-pet-marketing: rebooking and retention](../../../03-pet-marketing/rebooking-and-retention/_overview.md).
- [05-lead-conversion: conversion automation and AI](../../../05-lead-conversion/general/conversion-automation-and-ai/_overview.md).

## How a groomer makes money with this

1. Check you have open slots, an exportable client list and a consent column. Without all three, fix those first.
2. Subscribe to one general assistant month-to-month and follow [playbook.md](playbook.md) for 30 days.
3. Run two recipes only: the Monday brief and the rebooking drafter. Approve in one fixed ten-minute slot and send the same morning.
4. Log every approved item and its outcome; apply the cancel rules in [metrics.md](metrics.md) at day 30 and day 60.
5. Add the gap-filler or the lead sweep only after the first two have produced bookings you can count.
