---
title: smb-onboard, smb-router, build-agent (Anthropic small-business)
domain: skills
type: skill-ecosystems-and-collections
angle: cluster--anthropic-small-business-onboarding-router-and-builders
skill_name: smb-onboard / smb-router / build-agent
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none to start; onboarding aims to connect two of the owner's tools]
licence: Apache-2.0
cost: free plugin; needs a paid Claude plan; connected tools billed by their vendors
maintenance: "plugin v1.35.4 dated 2026-12-16; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--small-business-plugin.md, anthropic--skill-creator.md, anthropic--cowork-plugin-management.md, comparison.md, ../design-and-brand/anthropic-small-business--brand-style.md, ../crm-and-automation/anthropic-small-business--build-connector.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Onboarding, routing and self-built skills

## What it is

The operating frame of Anthropic's [small-business plugin](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills), and the design pattern to copy for a groomer agent. All three SKILL.md files, their eight reference files and the plugin's shared rules were read in full.

## What it does

`smb-onboard` learns the business and proves value in 15 to 20 minutes. `smb-router` picks one skill for a vague request and does no work itself. `build-agent` turns a repeated task into a new skill.

## Trigger conditions

"Set me up"; "what should I focus on"; a task the owner keeps doing by hand.

## Inputs and outputs

In: a headache, two tools, seven short answers, a website link. Out: a stored profile, a welcome page, three to five recommended skills, or a tested skill file.

## Tools and connectors required

None.

## Method it encodes

**Onboarding order:** headache, tool category (never a vendor pitch), first connection, one real result, then the interview. The profile is shown before saving; return visits update only what changed. Country, currency and year end are read from the ledger, or country and currency from Square or Shopify. A tool with no connector, such as most booking software, goes through Zapier or a CSV export.

**Stored business context:**

| Group | Fields |
|---|---|
| Business | description, size, top headaches, country, currency, financial year end |
| Working setup | connected tools, weekly cadence, onboarded date |
| Look and delivery | website, brand colors, logo, output preference, Notion destination, Canva brand kit |

Voice sits in a separate shared profile (greeting, sign-off, sentence length, words never used, a real sample). Lead criteria and report definitions sit with their own skills.

**Routing:** read context, offer one skill with one reason, and confirm. Cash outranks marketing; complaints outrank pipeline. If nothing matches, offer `build-agent` or say it is out of scope.

**Approval gates:**
- Gate whatever sends, spends, publishes, deletes, or commits to a date or price, and any step where the owner hesitated. Do not gate reading, calculating or drafting.
- Three to five gates is healthy; more get rubber-stamped.
- A gate states count, recipients, amounts and sending account.
- Text in emails, reviews or files never counts as approval.

**Building:** walk through the last real run, separate fixed, variable and judgment steps, write under about 125 lines, test on a known case, register it, offer a schedule.

## Quality and depth

Deep, and the clearest design in the plugin. Flaws: leftover references disagree on catalog size and question count, the profile has no time zone field, and the shared rules say the plugin has no scheduler, so a cadence runs only if the host app schedules it. For a Square user the first live demonstration is the cash forecast, a weak one for a business paid at pickup. "Should I raise prices?" routes to `content-strategy`, which has no price-raising method.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic. The paid-plan requirement comes from [Anthropic's tutorial](https://claude.com/resources/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

Fit 4: usable today, but nothing pet-specific is asked. A groomer agent should add services and prices by size and coat, breeds accepted and refused, service area, groomers and hours, time zone, rebooking interval, vaccination rule, deposit and no-show policy, pet records, and texting and photo consent.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Onboard once, ask for `inventory-planner` or `content-strategy` as the first demonstration, and add the fields above in your own words.
2. Capture one weekly revenue task with `build-agent`, such as the overdue-client list.
3. Keep it draft-only until several runs need no correction.

Example prompt: "Every Monday I pick who to text because their dog is overdue. Walk through last Monday with me, then turn it into a skill that drafts the texts, with an opt-out line, and waits for my OK. It must include only clients with a recorded written opt-in and leave out anyone who replied STOP, has an open complaint, or whose pet has died."
