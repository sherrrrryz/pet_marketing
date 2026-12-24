---
title: Fundamentals and a 14-day setup playbook for AI add-on recommendations
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, recommendation-rules-by-breed-and-coat.md, checkout-and-booking-upsells.md, scripts.md, tools-and-vendors.md, metrics-and-revenue-impact.md, ../../no-code-workflows/_overview.md, ../../data-and-integrations/_overview.md, ../../adoption-roadmap/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md, ../../../01-marketing/upsell-cross-sell-average-ticket/playbook.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Fundamentals and a 14-day setup playbook

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Fundamentals in one page

**What it is.** A system that decides, for each pet at each visit, which single add-on, plan or product to offer, and puts that offer in front of the owner or the groomer at the right moment.

**What "AI" means here.** Three layers, in order of how much they matter:

| Layer | What it does | Who or what does it |
|---|---|---|
| Rules | Coat, season, history and flags decide the offer | You, once, in a table ([rules file](recommendation-rules-by-breed-and-coat.md)) |
| Language model | Reads messy records (breed names, groomer notes), applies the rules, writes the message in your voice | ChatGPT, Claude or Gemini on a roughly $20-a-month plan ([price table, from vendor pages, Dec 2026](../../tools-landscape/general-assistants.md)) |
| Delivery | Booking page, text, offer card, checkout | Your grooming software and your staff |

There is no predictive model in this stack. A shop with a few hundred pets does not have the data to train one, and the vendors that advertise learned recommendations (in the beauty-salon market) run them across thousands of locations ([Zenoti](https://www.zenoti.com/blog/the-add-on-your-guest-would-have-said-yes-to) cites 3,500+). I found no grooming software that documents breed- or history-based AI add-on suggestions as of Dec 2026; see [tools-and-vendors.md](tools-and-vendors.md).

**Why it earns money.** Most add-ons go unsold because nobody asked, or the wrong thing was offered. A relevant, priced, one-tap offer to every eligible pet fixes both. The work that used to depend on a confident front-desk person becomes a list.

**What it cannot do.**
- See the dog. Coat condition on the day beats any record. The groomer overrides the list.
- Fix a bad menu. If add-ons are unpriced, untimed or unprofitable, start with [the add-on catalog](../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md).
- Create capacity. An add-on that makes the day run late is a loss.

**Minimum data you need.** Pet name, breed, last three visit dates, last three invoices with line items, groomer notes, and whether the owner has agreed to marketing texts. If your software cannot export invoice line items, you can still run coat and season rules; you lose the history rules.

## The 14-day playbook

Designed for an owner with about 45 minutes a day. A solo groomer can compress it to a weekend.

### Days 1-2: Fix the menu

- List every add-on with price, minutes added, product cost and who can perform it.
- Delete or reprice anything under about $1 of margin per minute of table time (unsourced rule of thumb).
- Mark each add-on **time-neutral** (nail grind, facial, teeth, cologne, paw balm) or **time-adding** (de-shed, conditioning, de-mat). Time-neutral add-ons can be sold right up to the visit; time-adding ones must be sold before the day is scheduled.
- End state: 6 to 10 add-ons, one maintenance plan, 10 to 15 retail SKUs.

### Day 3: Export and clean

- Export clients, pets and 12 to 18 months of appointments and invoices.
- Delete columns the model does not need: phone, email, street address, card details. Keep an ID so you can match rows back. See [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).
- In your AI tool's settings, turn off training on your data if the plan allows it, or use a business plan.

### Day 4: Tag coats

- Prompt the model to add a coat-group column from breed and notes, with a confidence column.
- Hand-check every low-confidence row and a sample of 30 others. Fix and save. This file is an asset; keep it.

### Day 5: Write the rules

- Fill in the coat-to-offer table, season windows for your climate, history rules and blocks from [recommendation-rules-by-breed-and-coat.md](recommendation-rules-by-breed-and-coat.md).
- Decide the "none" cases. Write them down.

### Day 6: First run and audit

- Run the rules prompt on next week's appointments.
- Audit 20 rows by hand with your best groomer. Score each: right offer, acceptable, wrong, blocked-but-offered.
- Target before going live: no blocked-but-offered, and wrong under 2 in 20. If not, tighten the rule wording and rerun.

### Day 7: Baseline

- From last month's invoices, record: attach rate, add-on revenue per appointment, average ticket, retail sales per 100 appointments, and attach rate per groomer. Definitions in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md). Without a baseline you will never know if this worked.

### Days 8-9: Booking page and templates

- Attach three add-ons to each coat-specific service on the booking page, with durations.
- Load the pre-visit and mid-groom templates from [scripts.md](scripts.md) into your software.
- Confirm which clients have marketing-text consent. If you have never collected it, add a consent line to your intake form now and send offers only to those who agree; everyone else gets the check-in card only.

### Day 10: Staff briefing (30 minutes)

- Show the daily offer card. Explain the one-offer rule and the "do not ask twice" rule.
- Practice the line "No problem at all."
- Agree the mid-groom cutoff time and who adds accepted add-ons to tickets.
- If you pay a commission or spiff on add-ons, state it now, pay it through payroll and check how it affects overtime first. Design help: [staff-incentives-for-add-ons.md](../../../02-pet-grooming/add-ons-upsells/staff-incentives-for-add-ons.md).

### Days 11-14: Pilot on half the book

- Send pre-visit offers, to opted-in clients only, for one groomer's appointments or for alternate days. Keep the rest as the comparison.
- Tally: offers sent, accepted, declined, no reply, complaints, minutes over schedule.
- At the end of day 14, check for errors only: wrong offers, blocked pets, complaints, late days. Four days is far too few to judge the gain. Keep the two groups going until each has about 200 appointments (about four weeks for a salon; a solo groomer can compare with last quarter instead), then compare attach rate and add-on dollars per appointment.

### After day 14: the weekly loop (30 minutes)

| When | Task |
|---|---|
| Friday | Export next week's appointments, run the rules prompt, skim the output |
| Friday | Paste offers for opted-in clients into scheduled texts (or approve the automation's drafts), timed 10am-7pm Monday to Saturday, no legal holidays, with business name and STOP line |
| Each sending day | Before texts go out, cancel any to a client who has opted out, complained or lost the pet since Friday |
| Each morning | Print the offer card |
| Daily | Add accepted add-ons to tickets with durations |
| Monthly | Update the declined-twice list, check metrics, change one rule |
| Quarterly | Update season windows and prices; re-tag new pets |

## Go / no-go after the pilot

| Result | Decision |
|---|---|
| Attach rate up 8 points or more, no complaints, days on time | Roll out to the whole book; add the maintenance-plan offer |
| Attach rate up 3-7 points | It may be chance: run four more weeks, and improve the weakest touchpoint meanwhile (usually check-in) |
| Under 3 points | The problem is menu or price, not targeting. Go back to day 1 |
| Any complaint about pressure, or more than 2% of recipients texting STOP in a month (unsourced threshold) | Halve the send volume, tighten the "none" rules |

## Should you automate it?

Not at first. Run it by hand for a month. Once the rules are stable, the export-to-draft step can be automated with Zapier or Make and an AI step, with a human approving the batch; see [no-code-workflows](../../no-code-workflows/_overview.md). Fully unattended sending of AI-written offers is not worth the risk for the 30 minutes it saves; one wrong offer to a client whose dog just died costs more than a year of add-ons.

## Worked example: home-based solo groomer

Assumptions: 5 dogs a day, 5 days a week, about 108 appointments a month, average ticket $75, current attach rate about 10% at $12.

- Setup: one weekend. Menu (2 hours), export and coat tagging (2 hours), rules (1 hour), templates (1 hour).
- Weekly: 15 minutes on Sunday to generate offers and schedule texts to opted-in clients for Monday to Saturday.
- If attach rises from 10% to 30%: 22 more add-ons x $12 = **$264 a month**, about $3,170 a year in sales and $2,850 after product and card fees, all time-neutral add-ons so the day does not lengthen.
- Cost: an AI subscription you may already have, about $20 a month.
- If six doodle clients also move to a four-week maintenance cycle (about +$320 a year each, see [membership-and-package-design.md](membership-and-package-design.md)): another $1,900 a year in sales, about $1,800 kept, but only if there are open slots.

## How a groomer makes money with this

- Do days 1 to 7 before spending anything on software. The menu, the coat tags and the baseline are the parts no tool will do for you.
- Pilot on half the book so you get a real comparison, not a feeling.
- Protect the schedule: sell time-adding add-ons before the day is built, time-neutral ones any time.
- Keep the weekly loop to 30 minutes. If it takes longer, simplify the rules rather than adding tools.
- Use the go / no-go table and act on it. A system that lifts attach by 2 points is telling you to fix pricing instead.
