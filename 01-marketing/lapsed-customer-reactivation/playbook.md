---
title: Lapsed Customer Reactivation — Playbook (7-Day Setup and Weekly Routine)
domain: marketing
type: lapsed-customer-reactivation
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [lapsed-segmentation.md, win-back-sequences.md, database-reactivation-campaign.md, win-back-offers.md, scripts-and-templates.md, metrics.md, tools-and-vendors.md, ../marketing-automation-crm/automation-map.md, ../retention-loyalty-memberships/rebooking-systems.md, ../email-sms-marketing/list-building-and-consent.md, ../legal-compliance/tcpa-sms-and-calls.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook: Build the Reactivation System in 7 Days, Run It in 20 Minutes a Week

This is the order of operations. Each step links to the file with the detail. Time estimates assume a single-location shop with 500-1,000 client records (unsourced estimates).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Day 1 — Data (60-90 minutes)

- [ ] Export all clients with last-visit date, visit count, total spend, pet details, phone, email, address, notes and consent flags.
- [ ] Add or confirm an **expected interval** for every pet ([`lapsed-segmentation.md`](lapsed-segmentation.md), Step 1).
- [ ] Compute the lateness ratio and segment: overdue / at-risk / lost ([formulas](lapsed-list-spreadsheet-method.md)).
- [ ] Write down the counts, and how many late clients came back on their own last year.

**Done when:** you can say "we have __ overdue, __ at-risk, __ lost."

## Day 2 — Clean and protect (45-60 minutes)

- [ ] Build the suppression list: opt-outs, deceased or rehomed pets, fired clients, moved, open complaints. Hold dogs 12 or older, and ill pets, for a personal decision.
- [ ] Classify contact permission per client: marketing-text consent / reminder-only / email only / mail only ([`../email-sms-marketing/list-building-and-consent.md`](../email-sms-marketing/list-building-and-consent.md)).
- [ ] Confirm your texting number is registered and your tool appends opt-out language ([`tools-and-vendors.md`](tools-and-vendors.md)).
- [ ] Update your intake and check-in forms so every returning client re-confirms contact preferences.

**Done when:** every lapsed client has a permitted channel or is suppressed.

## Day 3 — Decide offers and rules (30 minutes)

- [ ] Choose the at-risk value-add (one add-on you can deliver in under 10 minutes).
- [ ] Choose the lost-tier credit ($15-$25) and expiry windows ([`win-back-offers.md`](win-back-offers.md)).
- [ ] Write the guardrails on one page: single-use, non-stackable, once per 12 months, tagged in the record.
- [ ] Decide who gets a phone call (suggested: top 20% by prior 12-month value, last visit within 12 months; [who you may call](phone-win-back-call-guide.md)).

## Day 4 — Load the words (45 minutes)

- [ ] Copy and adapt templates from [`scripts-and-templates.md`](scripts-and-templates.md): A1, A3, B1, B3, C1, C3, D1, D3, two emails, one postcard.
- [ ] Test each against a record with missing fields.
- [ ] Print the reply-handling table for whoever answers the phone and texts.

## Day 5 — Build the always-on sequences (60-90 minutes)

- [ ] In your booking software or messaging tool, create Sequence A (overdue) with exit-on-booking ([`win-back-sequences.md`](win-back-sequences.md)).
- [ ] Create Sequence D (one-and-done) if the tool allows a visit-count condition.
- [ ] If the tool cannot automate B and C, create saved filters or a weekly task instead (see the routine below).
- [ ] Run all sequences against your own number and email. Book a test appointment mid-sequence and confirm the messages stop.

No automation available? Skip to the manual routine; a weekly list and ten texts to consenting clients beat an automation nobody built.

## Day 6 — Tracker and baseline (30 minutes)

- [ ] Create the tracker sheet (columns in [`database-reactivation-campaign.md`](database-reactivation-campaign.md)).
- [ ] Record baseline: active clients, the share of late clients who return unprompted, overdue / at-risk / lost counts, last month's reactivations (probably unknown — write "0 tracked").
- [ ] Add a `Reactivated` tag or source code in the booking system so returning lapsed clients can be counted ([`metrics.md`](metrics.md)).

## Day 7 — Launch the backlog campaign

- [ ] Count open slots for the next four weeks.
- [ ] Send Wave 1 per [`database-reactivation-campaign.md`](database-reactivation-campaign.md) and staff the replies.

---

## The weekly routine (20 minutes, every Monday)

| Minutes | Task |
|---|---|
| 0-3 | Open the lapsed list. Note new overdue this week and total at-risk. |
| 3-8 | Scan the **new at-risk** names. Flag the top 5 by value for a personal text or call from their groomer. Check notes for anything sensitive. |
| 8-15 | Send those 5 personal texts or make the calls. |
| 15-18 | Review last week's replies still open: "check back in a month" tasks due, unanswered questions, offers expiring. |
| 18-20 | Log reactivations and reasons in the tracker. |

**Assign a named owner.** In a salon it is usually the front-desk lead; for a solo groomer it is Monday morning before the first dog.

## The monthly routine (30 minutes, first Monday)

- [ ] Re-run segmentation (or check the software's lapsed list is populating).
- [ ] Compute the six numbers in [`metrics.md`](metrics.md).
- [ ] Read the reason tags. Pick one cause and decide a fix.
- [ ] Check opt-out and complaint counts; if opt-outs on any message exceed about 3% (unsourced rule of thumb), rewrite or retire it.
- [ ] Mail postcards to the month's B4 and C2 clients.
- [ ] Send handwritten notes to up to five top-value lost clients.

## The annual routine

- [ ] One full database reactivation campaign before your slowest period.
- [ ] One [why-they-left survey](why-they-left-survey.md) to former regulars.
- [ ] Archive records over 24 months with no response; delete data you no longer need if your privacy policy or state law says so ([`../legal-compliance/privacy-laws-by-state.md`](../legal-compliance/privacy-laws-by-state.md)).
- [ ] Review offer economics: second-visit rate with and without each offer.

## Decision rules to post near the desk

1. Open slots this week? Text overdue clients who gave marketing consent, and call the rest, **before** discounting or boosting ads.
2. No reply after the sequence? Stop. Do not improvise extra messages.
3. Any mention of a hurt or unwell pet? Phone at once and send them to a vet. Any other problem? The owner replies the same day.
4. Any mention of a pet's death or a move? Stop every reminder at once, then a person sends condolence or good wishes. No offer.
5. Every returning client is asked about any change in health, or any bite, before a slot is given, and leaves with the next appointment booked.
6. No offer goes out without an expiry date and a tag on the record.

## Minimum viable version (for a solo groomer with one hour)

1. Sort clients by last visit date.
2. Pick the 25 best dogs you have not seen in 8+ weeks.
3. Text A3 by hand to those who gave written consent to marketing texts, 10 a.m.-7 p.m., Monday to Saturday. Email or [call](phone-win-back-call-guide.md) the rest. Skip old or ill dogs.
4. Reply to everyone the same day. Ask about any change in health, any bite and current vaccines, then book the clear ones.
5. Repeat with the next 25 next week.

## How a groomer makes money with this

- The seven-day build costs about six hours and no new software for most shops; in the example salon the first campaign returns about $1,085 of contribution after its own cost, so the build may take a season to pay back. In the low case the campaign loses about $230, so start with a small wave and no postcards.
- The 20-minute Monday routine is the steady part. In the [example](revenue-impact.md) it adds two or three extra clients a month.
- The monthly reason review converts win-back from a recurring expense into a shrinking one, because each fix reduces next month's lapsed inflow.
- Rule 5 (rebook before they leave) is what turns a reactivation into recurring revenue instead of a single visit.
