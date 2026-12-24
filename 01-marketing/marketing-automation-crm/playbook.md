---
title: Marketing Automation and CRM — 30-Day Playbook
domain: marketing
type: marketing-automation-crm
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./automation-map.md, ./data-hygiene-and-fields.md, ./booking-software-as-crm.md, ./lead-pipeline.md, ./integrations-and-zapier.md, ./scripts-and-templates.md, ./metrics.md, ../email-sms-marketing/playbook.md, ../booking-funnel/playbook.md, ../lapsed-customer-reactivation/playbook.md, ../retention-loyalty-memberships/playbook.md, ../email-sms-marketing/list-building-and-consent.md, ../email-sms-marketing/deliverability-and-10dlc.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-Day Playbook: From Calendar to CRM

Goal: in 30 days, with about 2-3 hours a week, a shop that uses its booking software as a calendar ends with clean Tier 1 data, six working automations, a lead tracker and a monthly routine. The message copy, consent wording and channel setup are built in the sibling playbooks ([email-sms](../email-sms-marketing/playbook.md), [booking-funnel](../booking-funnel/playbook.md), [retention](../retention-loyalty-memberships/playbook.md), [reactivation](../lapsed-customer-reactivation/playbook.md)); this playbook builds the layer underneath and wires them together. Time estimates are unsourced.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Before you start (30 minutes)

- [ ] Log in as the account owner; confirm you know which plan tier you are on.
- [ ] Export the full client, pet and appointment lists. Save dated copies in two places. This is the baseline and the backup.
- [ ] Print the [automation map](./automation-map.md).

## Week 1 — Audit (2-3 hours)

**Day 1: automation audit (45 min).** With the software open, mark each map row On / Off / Manual / Not possible. For every "On", send yourself the message from a test client and read it. Note stale prices, wrong hours, broken links.

**Day 2: data audit (45 min).** From the export, count for clients with a visit in the last 12 months:

| Check | Count | % |
|---|---|---|
| Missing or invalid mobile | | |
| Missing email | | |
| Marketing consent recorded (SMS) | | |
| Pets with a target interval | | |
| Blank acquisition source | | |
| Probable duplicates (same mobile) | | |

Targets are in [metrics.md](./metrics.md).

**Day 3: tier check (30 min).** Find the plan tier that includes rebook reminders and review requests ([booking-software-as-crm.md](./booking-software-as-crm.md)). Run the payback test: tier price gap ÷ what you keep per groom ($33.89 in the example commission salon, not the $85 ticket) = extra grooms per month needed. A worked audit is in [examples.md](./examples.md). Decide: upgrade, stay and run manually, or shortlist a switch.

**Day 4: decide systems of record (20 min).** Fill in the table in [crm-fundamentals.md](./crm-fundamentals.md). Write down who owns the texting number and whether it is registered ([deliverability-and-10dlc](../email-sms-marketing/deliverability-and-10dlc.md)).

**Day 5: start the lead tracker (15 min).** Create the sheet from [scripts-and-templates.md](./scripts-and-templates.md). From today, every inquiry gets a row.

## Week 2 — Clean and backfill (3 hours)

To do this in one sitting, use the [one-afternoon cleanup](./client-list-cleanup-afternoon.md), which has the spreadsheet formulas.

- [ ] **Merge duplicates** (sort by mobile). 30-45 min.
- [ ] **Backfill `target_interval_weeks`** for every active pet: median gap of the last four visits, or the groomer's judgment. Do the 100 highest-spend pets first. 60-90 min.
- [ ] **Convert free-text sources to the pick list.** 20 min.
- [ ] **Mark deceased pets and moved clients** that staff know about. Ask every groomer; they know more than the database. Do this first, and clear any queued messages ([hard stop](./automation-map.md#hard-stop-when-a-pet-has-died)). 15 min.
- [ ] **Consent capture going forward:** add the separate marketing-consent checkbox to the intake form and a counter QR / keyword for existing clients ([list-building-and-consent](../email-sms-marketing/list-building-and-consent.md)). Do not bulk-tick consent for existing clients.
- [ ] **Counter script, starting now:** "Still the number ending 0142? Would you like texts when Mochi's due and when a spot opens up? Just tick here." The client ticks or initials; a spoken yes is not written consent.
- [ ] **Checkout habit:** groomer states the interval ("Mochi should be back in 5 weeks") and it is entered before payment.

## Week 3 — Switch on the core six (3 hours)

**Do row 6 first.** Nothing marketing goes out until the stops work. Then build rows 1-5 in order; write each as Trigger / Condition / Action / Exit first ([frameworks.md](./frameworks.md)). Settings and a test script for the first five are in [first-five-automations.md](./first-five-automations.md). Marketing rows (3 and 4) go out only 10am-7pm, Monday to Saturday, never on a legal holiday.

| # | Map rows | Build notes |
|---|---|---|
| 1 | B1, B5, B6 confirmation + two-way reminder + unconfirmed task | Probably on already; fix wording and add the unconfirmed rule |
| 2 | V4 receipt with next date or rebook link | Template edit |
| 3 | R1 due-date rebook prompt | The key build. Condition must include "no future appointment". If the software cannot, schedule the Monday manual list instead |
| 4 | P1 + P3 review request with complaint pause | Ask everyone; route complaints to the owner |
| 5 | L1 + L3 missed-call text-back and lead alert | In the phone system or booking tool; alert to the owner's phone |
| 6 | H1 + H2 + H3 opt-out, failed-message and pet-has-died handling | Confirm STOP works by texting it from a test phone; mark a fake pet deceased and confirm nothing sends |

After each build: test with a fake client using your own mobile, then with one friendly real client.

## Week 4 — Leads, second wave, routine (2-3 hours)

- [ ] **Lead capture recipe** ([integrations recipe 1](./integrations-and-zapier.md)): web form → sheet + alert + auto-reply that says "If your pet is hurt or unwell, call a vet now". 45 min.
- [ ] **Follow-up cadence** on quoted leads who said OK to it: +4 hours and day 2, from the tracker, inside texting hours. Start by hand.
- [ ] **Second wave:** P2 second-visit flow, R2 overdue sequence A, R3 one-and-done. Copy from the linked owner files.
- [ ] **One-time reactivation** of the backlog is now possible because the data is clean: schedule the 21-day campaign in [database-reactivation-campaign](../lapsed-customer-reactivation/database-reactivation-campaign.md), paced to capacity.
- [ ] **Write the automation inventory** (one page: map ID, tool, owner account, last tested).
- [ ] **Set the recurring calendar blocks** below.

## The standing routine

| When | What | Time |
|---|---|---|
| Daily, twice | Work the lead tracker by next-action date | 5 min |
| Monday | Due-not-booked list: check automation sent, text stragglers who gave marketing consent (10am-7pm), call A-tier | 10-20 min |
| Friday | First-timers with no second visit; week's lead count and lost reasons | 10 min |
| Weekly | Fix bounced emails / failed texts | 10 min |
| Monthly, 1st | Export backup; duplicate merge; Tier 1 completeness; self-test every automation with your phone; scorecard ([metrics.md](./metrics.md)) | 45 min |
| Quarterly | Tag and pick-list cleanup; inventory review; kill what nobody can explain; recheck vendor plan and price | 45 min |

## Day-30 definition of done

- [ ] Tier 1 fields at or above target for active clients.
- [ ] Six core automations tested and listed in the inventory.
- [ ] Every inquiry of the last two weeks is in the tracker with a stage.
- [ ] Baseline numbers recorded: rebook rate at checkout, due-not-booked count, inquiry-to-booked rate, review requests sent.
- [ ] A dated export saved outside the booking software.

## If you only have one hour

1. Export the client list (backup). 2. Filter "last visit 6-10 weeks ago, nothing booked", and text those people personally with two openings and the question "any change in health, or any bite, since last time?" (only those with written marketing consent, 10am-7pm, Monday to Saturday; call the others unless they asked you to stop). Book nothing until they answer; an unwell pet goes to its vet, not into a slot. First take out any pet that has died and any open complaint. 3. Start the paper lead log. None of this needs new software.

## How a groomer makes money with this

- Week 2's interval backfill and week 3's R1 build put every active dog on a clock that prompts itself. [Which file counts that gain](./revenue-impact.md).
- The Monday list fills gaps two weeks out; the lead tracker recovers quotes that went quiet; the review request compounds into map-pack visibility ([../local-seo-google-business-profile/](../local-seo-google-business-profile/_overview.md)).
- Do not skip the day-30 baseline. Sixty days later, compare the same four numbers; multiply the *extra* grooms by what you keep per groom, not by the ticket, and take off software and hours. That is the argument for or against the higher plan tier. What to build next depends on how full you are: [by-stage.md](./by-stage.md).
