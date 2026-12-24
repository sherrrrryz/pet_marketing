---
title: Playbook — a 30-day setup and a 90-minute monthly segmentation routine
domain: ai
type: ai-personalization-and-segmentation
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, rfm-and-behavioral-segments.md, llm-segmentation-from-a-csv.md, offer-matching.md, metrics-and-revenue-impact.md, ../ai-crm-and-marketing-automation/playbook.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/_overview.md, ../../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../../01-marketing/email-sms-marketing/playbook.md, ../../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook: 30-day setup, then 90 minutes a month

This playbook assumes a 250 to 1,000-client business with grooming software that can export appointments and send filtered or pasted-list messages. Smaller and larger variations are in [by-business-type.md](by-business-type.md). Time and result figures in this file are planning estimates (unsourced estimate), not measured benchmarks.

Fix one thing before starting: rebooking at checkout. A client who leaves with the next appointment booked never enters a rebook segment. If under half of clients leave pre-booked, do [prebooking-system.md](../../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md) first; it is worth more than everything below.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Week 1: data (about 3 hours)

| Day | Task | Done when |
|---|---|---|
| 1 | Export appointment history (24 to 36 months) and the client list | Two CSV files on your computer |
| 1 | Check the export has: client ID, date, status (completed / cancelled / no-show), services, amount | All five present. If status is missing, ask the vendor how to include it |
| 2 | Make a stripped copy with names, phones, emails and addresses removed | `appointments_stripped.csv` |
| 2 | Clean merge fields with the audit prompt in [personalization-tokens-vs-generated-copy.md](personalization-tokens-vs-generated-copy.md) | Zero all-caps names, zero notes in name fields |
| 3 | Add a `deceased` flag or tag in your software and set it for every pet you know has died | Staff know how to set it |
| 3 | Confirm how marketing opt-in is stored for SMS and for email | You can filter on it. If you cannot, stop and fix consent first: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md) |

## Week 2: segments (about 2 hours)

1. Run the segmentation prompt in [llm-segmentation-from-a-csv.md](llm-segmentation-from-a-csv.md), or the spreadsheet formulas in [rfm-and-behavioral-segments.md](rfm-and-behavioral-segments.md).
2. Run the four verification checks. Do not skip the revenue reconciliation.
3. Write the segment counts on one page:

```
Date: ________   Active clients (12 months): ____
Booked ____  Regular ____  Stretcher ____  New-not-returned ____
Occasional ____  Lapsing ____  Lost ____
Opted in to SMS: ____   Opted in to email: ____
```

4. Tag clients in your software with their segment, or save one list per segment in a spreadsheet with `client_id` joined back to phone and email.
5. Pick the two segments with the most recoverable revenue. For most shops these are New-not-returned and Stretchers.

## Week 3: offers and copy (about 2 hours)

1. Fill in four rows of the matrix in [offer-matching.md](offer-matching.md): Regulars, New-not-returned, Stretchers, Lapsing.
2. Draft templates with the segment-variant prompt. Read each one aloud. Cut anything you would not say at the front desk.
3. Load templates into your software. Set fallbacks for empty tokens.
4. Decide the holdout: every client whose `client_id` ends in 0 or 1 gets no marketing message this month (a 20% holdout; use only 0 for 10% on larger lists). The rule is arbitrary on purpose, so it is not biased by who you like.
5. Send yourself and one staff member every template as a test. Check the links, the opt-out line and the business name.

## Week 4: first sends (about 1.5 hours)

| Day | Send | To | Size (650-client salon) |
|---|---|---|---|
| Tuesday 10:00 | Stretcher nudge with two real slots and the health and bite question | Stretchers, opted in, not booked, not holdout | ~60 |
| Wednesday 10:00 | Second-visit message | New-not-returned at ratio 0.7 or more, opted in, not booked, not holdout | ~40 |
| Thursday 10:00 | Lapsing step 1 (reason, slot, health and bite question) | Lapsing, opted in, not booked, not holdout | ~55 |
| Following Monday | Lapsing step 2 (incentive, 7-day expiry) | Lapsing who did not reply, book or opt out (check again that day) | ~45 |

Rules for the first month:

- Stagger sends across days so the front desk can answer replies within 15 minutes. A fast reply to "do you have Friday?" is where the booking is won.
- Send between 10:00 and 18:00 local time, never on Sunday or a legal holiday. State quiet-hour rules differ; see the compliance link above.
- Regulars and Booked clients receive nothing.
- Log every send: date, segment, count sent, count held out.

## The monthly routine (90 minutes, first Monday)

| Minutes | Step |
|---|---|
| 10 | Export the two files; make the stripped copy |
| 15 | Run the refresh prompt; run the totals and revenue checks |
| 10 | Read the movement list: wins, early warnings, net change per segment |
| 15 | Contact the early-warning names personally (regulars who slipped): text if opted in, otherwise call |
| 15 | Count last month's results: bookings within 14 days, sent vs holdout, discount redeemed |
| 10 | Update segment tags or lists |
| 15 | Queue this month's sends for Stretchers, New-not-returned and Lapsing |

Quarterly, add 30 minutes: send the single "still with us?" message to opted-in clients newly in Lost, remove non-responders from SMS lists, and re-read the templates for staleness.

## Seasonal overlays

Segments decide who; the calendar decides what else is worth saying. Layer these onto the routine:

| When | Segment | Message |
|---|---|---|
| Early October | Regulars, high-ticket first | Holiday slots open to you first, 48 hours before everyone else |
| Late October | Stretchers and Occasional | Holiday slots are open; December fills by mid-November |
| March | Double-coat owners, any segment not booked | De-shed season |
| May | Occasional, long coats | Summer cut options, with a note on why shaving a double coat is not advised |
| The slowest week of your year | `flexible_day` flag | Mid-week openings |

Campaign ideas by season are in [seasonal-and-holiday-campaigns](../../../03-pet-marketing/seasonal-and-holiday-campaigns/).

## When to automate

Run it by hand for three months first. You will change the rules several times, and manual runs make the changes cheap. Automate when all three are true:

1. The segment rules have not changed for two months.
2. Your software can trigger on days-since-last-visit and exclude clients with a future appointment natively, or you have a tested workflow that does (see [no-code-workflows](../../no-code-workflows/_overview.md)).
3. Someone still reads the monthly numbers.

The parts to automate first: the routine rebooking reminder at day 35 or day 63 by coat group (it keeps clients from becoming Stretchers), and the day-2 new-client message. Both go only to opted-in clients, and the day-2 message must be held whenever the visit has a complaint, injury or health note. The Lapsing sequence can stay monthly and manual without losing much.

## Checklist before any send

- [ ] List filtered to marketing opt-in for this channel (blank = no), with opt-outs and open complaints removed today
- [ ] Clients with a future appointment removed
- [ ] `deceased`, medical-hold and do-not-contact flags removed
- [ ] Holdout IDs removed
- [ ] One message per household
- [ ] Token fallbacks tested
- [ ] Business name and opt-out line present
- [ ] Slots named in the message really are open
- [ ] Any message naming a slot asks "Any health change or bite since last visit?", and nothing is booked until a person has read the answer
- [ ] Someone is available to reply for the next two hours

## What results to expect in 90 days

For the 650-client salon, a reasonable outcome is 8 to 15 extra grooms a month after holdout adjustment, a visibly smaller Stretcher segment, and a few hundred dollars a month of discounts no longer given. If you see nothing after three months, the usual causes are in [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md): low opt-in coverage, slow replies to inbound texts, or a full calendar with no slots to offer.

## How a groomer makes money with this

1. Block four sessions in the calendar this month: 3 hours, 2 hours, 2 hours, 1.5 hours.
2. Finish week 1 before touching AI. Bad exports and missing opt-in status sink more programs than bad prompts.
3. Start with three sends only: Stretchers, New-not-returned, Lapsing.
4. Staff the phone and text line on send days.
5. Keep the 90-minute monthly session and the one-page count sheet. The count sheet over six months is the proof that it works or does not.
6. Automate only what has been stable for two months.
