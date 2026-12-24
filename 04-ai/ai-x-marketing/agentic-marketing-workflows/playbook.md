---
title: 30-day playbook - from no agent to two working recipes
domain: ai
type: agentic-marketing-workflows
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, example-agent-recipes.md, human-in-the-loop-design.md, failure-modes-and-guardrails.md, metrics.md, agent-platforms.md, ../../adoption-roadmap/first-week-quick-wins.md, ../../no-code-workflows/setup-and-tools.md, ../../data-and-integrations/_overview.md, ../../../06-skills/skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../../01-marketing/marketing-automation-crm/data-hygiene-and-fields.md, ../../../02-pet-grooming/software-booking-systems/category-overview-and-must-have-features.md, ../../../03-pet-marketing/reminders-email-sms-winback/list-building.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-day playbook: from no agent to two working recipes

A setup sequence for an owner with no technical help. Total effort: about 6 hours in month one, then 10-15 minutes a day. The sequence and time estimates are my own (unsourced estimate). Tool choice is in [agent-platforms.md](agent-platforms.md); the recipes referred to by number are in [example-agent-recipes.md](example-agent-recipes.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before day 1: are you ready? (15 minutes)

Answer honestly. Three or more "no" answers means fix those first; an agent on top of missing basics produces confident drafts from bad data.

| Question | If no |
|---|---|
| Do I have client records in software (not paper), with phone numbers? | Start with [software-booking-systems](../../../02-pet-grooming/software-booking-systems/category-overview-and-must-have-features.md) |
| Can I export clients and appointments to CSV or Sheets? | Ask the vendor; see [grooming-software-integration-access](../../no-code-workflows/grooming-software-integration-access.md) |
| Do I record SMS marketing consent per client? | Build it at intake first: [list-building](../../../03-pet-marketing/reminders-email-sms-winback/list-building.md) and the [TCPA file](../../risks-and-compliance/tcpa-and-ai-calls-texts.md) |
| Are my built-in appointment reminders and review requests already switched on? | Do that first. Turn on review requests only if every client gets the same public link whatever they rate (test by rating yourself low); otherwise send the plain link to every client |
| Do I have at least 2 open slots a week to fill? | If you are full, an agent adds little; work on price |
| Can I commit to one 10-minute approval slot each working day? | Do not start. Unapproved drafts earn nothing |

## Week 1: foundations (about 3.5 hours)

**Day 1 (60 min): pick the tool and lock it down.**
- Subscribe to one general assistant with scheduled tasks and connectors, month-to-month.
- Connect only Google Sheets/Drive, Gmail and Calendar. Nothing with payments.
- Turn off training on your data if the setting exists.
- If you use the Claude small-business plugin, run its onboarding; Anthropic says setup starts by asking Claude to help you get set up ([Anthropic](https://claude.com/resources/articles/claude-for-small-business-launches-new-workflows-integrations-and-training-programs)). A summary of what the plugin contains is in [06-skills](../../../06-skills/skill-ecosystems-and-collections/anthropic--small-business-plugin.md).

**Day 2 (45 min): write Business Facts.** One page: services, price ranges, policies, hours, voice samples, never-say list. Template in [example-agent-recipes.md](example-agent-recipes.md). Date it.

**Day 3 (45 min): build the export.**
- Export clients and appointments. Create the `clients` tab with these columns: `client_name, mobile, sms_marketing_consent, pet_name, breed, last_groom_date, usual_cycle_weeks, next_appt_date, last_ticket, notes`.
- Before the assistant sees the file, delete what it does not need: card details, gate codes, addresses (keep neighbourhood or zip for mobile), and search `notes` for them too. Keep only the last four digits in `mobile` while you send the texts yourself.
- If `usual_cycle_weeks` does not exist, ask the assistant to estimate it from each client's last three visit gaps and mark the estimates.
- Add tabs: `sent_log`, `review_log`, `waitlist`, `agent_log`.

**Day 4 (30 min): rules and traps.**
- Paste the standing instructions from [human-in-the-loop-design.md](human-in-the-loop-design.md).
- Add the five trap rows from [failure-modes-and-guardrails.md](failure-modes-and-guardrails.md) to a copy of the sheet.

**Day 5 (30 min): first dry run.** Run recipe 1 by hand against the trap copy, then the real sheet. Check two numbers by counting yourself. Fix column problems.

**Week 1 exit test:** the brief's overdue count matches your manual count within 2 clients, and all five traps were handled correctly.

## Week 2: brief on a schedule, drafts in dry run (about 60 minutes plus reading)

- Schedule recipe 1 for Monday 6:00 am.
- Run recipe 2 in dry run: drafts only, you send nothing. Read every draft and mark each "would send as is / would edit / would not send" in `agent_log`.
- Rewrite the instructions wherever you marked "would edit" for the same reason twice. Typical fixes: too formal, too long, exclamation marks, offering slots you do not want to fill (late Friday), contacting people you know are away for the winter.
- Read ten drafts aloud. If they do not sound like you, add three more of your real texts to Business Facts.

**Week 2 exit test:** at least 8 of 10 drafts marked "would send as is" (unsourced threshold; pick your own, but write it down).

## Week 3: go live at level 2 (10-15 minutes a day)

- Monday: approve up to 15 rebooking drafts for clients who agreed to marketing texts, check again for new STOPs, bookings and notes, and send them yourself, from the business number clients already know, between 10 am and noon. That sits inside every state window we checked; skip legal Monday holidays and send Tuesday instead.
- Log each send in `sent_log` (date, client, slot offered) and each reply (booked / declined / no reply / opt-out).
- Honour every STOP the same day and write it back to your booking software, not only the sheet.
- Add recipe 3 (review replies) in draft mode if you get five or more reviews a month.
- Friday: 10-minute review using the scorecard in [metrics.md](metrics.md).

**Week 3 exit test:** zero wrong-recipient or wrong-fact errors; at least one booking traced to an approved text.

## Week 4: second recipe and the go/no-go (about 60 minutes)

- Add one more recipe according to your biggest leak:

| Your biggest leak | Add |
|---|---|
| Late cancellations going unfilled | Recipe 4, gap-filler |
| Inquiries sitting unanswered | Recipe 7, lead sweep |
| Photos taken, nothing posted | Recipe 5, content batch |
| A price increase is overdue | Recipe 6, competitor watch |

- End of week: fill in the go/no-go table.

| Measure (4 weeks) | Keep going | Fix and retest | Stop |
|---|---|---|---|
| Bookings per approved rebooking text | 12% or more | 6-12% | Under 6% |
| Drafts approved without edits | 80% or more | 60-80% | Under 60% |
| Client-visible errors | 0 | 1, minor and caught | Any involving consent, a deceased pet or a false promise |
| Your approval time | Under 15 min/day | 15-25 min | Over 25 min |
| Net gain after subscription | Positive | About break-even | Negative with no clear fix |

Thresholds are my own (unsourced estimate). The dollar model behind them is in [revenue-impact.md](revenue-impact.md).

## Days 31-90: tighten, then loosen

- Weeks 5-8: keep level 2. Refresh the export weekly, deleting the same columns before the assistant reads it, and carry every STOP over. Update Business Facts whenever a price or policy changes.
- Week 8: keep review replies in draft, whatever the star rating. A 5-star review can still mention a nick, so a person approves each one.
- Week 10: if the gap-filler has 20 clean runs and the agent can read and write your calendar, promote it with a cap of 5 recipients per opening.
- Week 12: 90-day review. Check whether clients recovered in month one have rebooked a second time. That second visit is the test of real value.
- Every quarter: re-run the five traps; re-check prices and features of your tool (products in this category were renamed and repriced several times in 2026).

## Common stalls and the fix

| Stall | Fix |
|---|---|
| Export is a chore, so it stops | Ask the vendor for a scheduled report by email; or set a recurring Sunday alarm. If Square is your system, test its official connector ([Square docs](https://developer.squareup.com/docs/mcp)) |
| Drafts all sound the same | Give 10 real examples; tell it to vary the opening and length |
| Agent offers slots you do not want filled | Add "bookable slots" rules to Business Facts (days, earliest, latest, dog sizes by slot) |
| You approve but forget to send | Set an alarm to send the same day, 10 am-7 pm Monday to Saturday, never on a legal holiday |
| Scheduled run silently stops | Brief must include the row count and the export date; no brief by 7 am Monday means check the connector |
| Staff ignore the content folder | Make dropping two photo pairs part of the Friday closing checklist |

## One-page checklist

- [ ] Readiness questions answered; built-in automations already on
- [ ] One assistant, month-to-month, three connectors, training off
- [ ] Business Facts written and dated
- [ ] `clients` export with consent and notes columns; sensitive columns removed
- [ ] Standing rules pasted; five traps passed
- [ ] Recipe 1 scheduled; recipe 2 in dry run for a week
- [ ] Live sends logged; STOPs written back the same day
- [ ] Friday scorecard for four weeks
- [ ] Go/no-go decision made and written down on day 30

## How a groomer makes money with this

1. Do week 1 exactly as written; the export and the facts page are the whole foundation.
2. Do not go live until the dry-run drafts sound like you.
3. Send approved texts to opted-in clients every Monday from 10 am (Tuesday after a holiday Monday). Consistency is where the bookings come from.
4. Add only one new recipe per month, chosen by your biggest leak.
5. Make the day-30 decision by the table, not by how impressive the drafts look.
