---
title: Data and integrations — overview
domain: ai
type: data-and-integrations
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [data-you-need-to-capture.md, export-and-cleanup.md, grooming-software-apis-and-integrations.md, connecting-tools.md, backups-and-security.md, playbook.md, prompts-and-templates.md, by-business-type.md, mistakes-and-failure-modes.md, revenue-impact-and-metrics.md, ../ai-x-pet-grooming/grooming-software-ai-features/_overview.md, ../tools-landscape/automation-platforms.md, ../no-code-workflows/_overview.md, ../risks-and-compliance/privacy-and-client-data.md, ../../01-marketing/marketing-automation-crm/data-hygiene-and-fields.md, ../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/required-fields.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Data and integrations — overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What this type covers

Every AI use in this knowledge graph needs two things before it can earn anything: **facts about your clients and pets**, and **a way to reach those facts**. This folder is about both.

- **Data:** which fields to record, how to keep them clean, how to get them out of your grooming software as a file.
- **Integrations:** how your grooming software, phone, forms, reviews, accounting and AI assistant pass information to each other: native integrations, Zapier or Make, webhooks, APIs, and MCP connectors (the newer way an AI assistant reads a business system directly).
- **Protection:** backups, logins, and what to do if a laptop or account is lost.

It does not list AI features inside grooming software (that is [grooming software AI features](../ai-x-pet-grooming/grooming-software-ai-features/_overview.md)), compare automation platform prices (that is [automation platforms](../tools-landscape/automation-platforms.md)), give click-by-click automation recipes (that is [no-code workflows](../no-code-workflows/_overview.md)) or explain privacy law (that is [privacy and client data](../risks-and-compliance/privacy-and-client-data.md)).

## Why it matters for revenue

A groomer's client list is a stream of predictable repeat visits. Three pieces of data decide whether AI, or any reminder system, can protect that stream:

| If this is missing or wrong | This stops working | Typical cost |
|---|---|---|
| Mobile number, or it is a landline | Reminders, rebook nudges, win-back texts | Each unreachable client on a 6-week cycle at $80 is about $690 a year in sales (8.7 visits x $80; about $300 kept in a commission salon) that depends on them remembering |
| Last visit date and rebook interval per pet | "Who is overdue?" lists, churn warnings | You cannot find lapsed clients, so you cannot win them back |
| Text marketing opt-in with date | Any promotional text | Either you cannot send, or you send with legal exposure: see [TCPA rules](../risks-and-compliance/tcpa-and-ai-calls-texts.md) |
| Lead source on new clients | Knowing which marketing pays | You keep paying for the channel that does not work |

The second constraint is reach. As of Dec 2026, most grooming-specific platforms either publish no way for outside tools to read their data or keep it behind an enterprise plan; general booking platforms such as Square and Acuity are far more open. Details and evidence are in [grooming-software-apis-and-integrations.md](grooming-software-apis-and-integrations.md). For most single-location groomers the realistic route is a regular export file plus an AI assistant, and that route is good enough for nearly every money-making use.

## Map of this folder

| File | What it gives you |
|---|---|
| [data-you-need-to-capture.md](data-you-need-to-capture.md) | The 30 fields that matter, ranked by what each unlocks; an intake form field list; a 10-minute data audit |
| [export-and-cleanup.md](export-and-cleanup.md) | How to export from each platform, the seven cleanup jobs, a standard file layout, a monthly routine |
| [grooming-software-apis-and-integrations.md](grooming-software-apis-and-integrations.md) | Per-vendor table: export, native integrations, Zapier, API, webhooks, AI connector, with sources and "unverified" marks |
| [connecting-tools.md](connecting-tools.md) | Native vs Zapier vs webhook vs API vs MCP in plain English; which to use for which job; what each costs |
| [backups-and-security.md](backups-and-security.md) | The 3-copy backup routine, login hygiene, staff access, a lost-laptop and ransomware plan |
| [playbook.md](playbook.md) | A 30-day plan from "my data is a mess" to a working monthly AI review of the book |
| [prompts-and-templates.md](prompts-and-templates.md) | Copy-paste prompts for analysing an export, plus a data dictionary and a client data-update text |
| [by-business-type.md](by-business-type.md) | What to do differently as a home-based solo, mobile van, salon or multi-location operator |
| [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) | Fifteen ways data and integrations go wrong, with the fix for each |
| [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md) | Dollar math for three business sizes, and the seven numbers that show data health |

Standard angles not written as separate files: `fundamentals` is folded into [connecting-tools.md](connecting-tools.md); `tools-and-vendors` would repeat [tools-landscape](../tools-landscape/_overview.md) and the vendor table here; `numbers-and-benchmarks` has too few trustworthy public figures to stand alone, so the ones that exist sit in [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md).

## The three highest-payoff actions

1. **Export your clients, pets and appointments today and save the file in two places.** It takes 10-20 minutes where there is an export button, protects the asset the business is built on, and is the input for every "ask AI about my book" prompt. Steps: [export-and-cleanup.md](export-and-cleanup.md).
2. **Fix the five fields that make clients reachable and findable:** mobile number, text opt-in, last visit, rebook interval, lead source. A 3-groomer salon with 700 active clients typically has 8-15% of records missing at least one of these (unsourced estimate). Field list and audit: [data-you-need-to-capture.md](data-you-need-to-capture.md).
3. **Run one overdue-client prompt on the cleaned export every month.** Text only clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays. For that salon, winning back 15 lapsed clients in the first month at $80 is $1,200 of first-visit sales, about $510 kept after groomer pay and supplies, against about 45 minutes of work. Prompt: [prompts-and-templates.md](prompts-and-templates.md).

Only after those three does it make sense to pay for Zapier, a webhook build or an API.

## Neighbouring types

- [Grooming software AI features](../ai-x-pet-grooming/grooming-software-ai-features/_overview.md): what the software itself does; its [switching and data export](../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md) file covers migration between platforms.
- [No-code workflows](../no-code-workflows/_overview.md): the recipes; its [integration access](../no-code-workflows/grooming-software-integration-access.md) file has the trigger-level detail per vendor.
- [Tools landscape](../tools-landscape/_overview.md): prices for automation platforms, assistants, voice agents.
- [Build vs buy](../build-vs-buy/_overview.md): when a custom integration is worth paying a developer for.
- [Risks and compliance](../risks-and-compliance/_overview.md): privacy, consent, texting law.
- [Foundations: context and memory](../foundations/context-and-memory.md): giving an assistant standing knowledge of your shop.
- [Predictive analytics and churn](../ai-x-marketing/predictive-analytics-and-churn/_overview.md) and [AI rebooking and win-back](../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md): what to do with clean data once you have it.
- General marketing: [data hygiene and fields](../../01-marketing/marketing-automation-crm/data-hygiene-and-fields.md), [integrations and Zapier](../../01-marketing/marketing-automation-crm/integrations-and-zapier.md).
- Lead conversion: [required intake fields](../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/required-fields.md), [lead source attribution](../../05-lead-conversion/general/lead-tracking-crm-pipeline/lead-source-attribution.md).
- Skills: [CRM and automation skills](../../06-skills/crm-and-automation/_overview.md).

## How a groomer makes money with this

- **This week:** export, save two copies, and count how many active clients have no mobile number and no future appointment. That count times your average ticket is the size of the first opportunity.
- **This month:** follow [playbook.md](playbook.md). The end state is a 45-minute monthly routine: export, clean, ask the assistant five questions, send one win-back batch to opted-in clients.
- **Before buying any AI tool:** ask how it will get your calendar, clients and prices. If the answer is "it can't", it can take a message but cannot book. Check your platform's row in [grooming-software-apis-and-integrations.md](grooming-software-apis-and-integrations.md).
- **Do not pay for an integration to solve a data-entry problem.** If the phone number was never typed in, no connector will find it.
