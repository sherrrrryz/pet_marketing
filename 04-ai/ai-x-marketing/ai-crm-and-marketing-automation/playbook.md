---
title: 30-day playbook — setting up AI-assisted CRM and automation in a grooming business
domain: ai
type: ai-crm-and-marketing-automation
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, lifecycle-flows.md, deliverability-and-consent.md, prompts-and-templates.md, metrics-and-revenue-impact.md, by-business-type.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/setup-and-tools.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/playbook.md, ../../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md, ../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md, ../../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-day playbook

A plan an owner can run in about 12 hours spread over four weeks, with $0-$40 of new software. It assumes you already use grooming software with client texting. Time and result figures are unsourced estimates from practice unless linked. If you are also adopting other AI tools, sequence this inside the broader [adoption-roadmap](../../adoption-roadmap/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: three go / no-go checks

| Check | If no |
|---|---|
| Do you have open capacity in the next 3 weeks (at least 4-5 slots a week)? | Do weeks 1 and 2 only. Skip win-back and campaigns; work on price and [prebooking](../../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md) |
| Can your software export clients with last-visit and next-appointment dates? | Ask support. Without next-appointment date you cannot suppress, and should not automate nudges |
| Do you know who has opted in to marketing texts? | Treat everyone as email-only for promotions until you collect opt-in ([deliverability-and-consent.md](deliverability-and-consent.md)) |

## Week 1: data and plumbing (about 4 hours)

**Day 1. Baseline (30 min).** Write down, from your software's reports for the last 90 days:

- Active clients (visited in last 90 days)
- Lapsed clients (last visit 90-365 days ago, no future appointment)
- Percent of checkouts that leave with a next appointment
- New clients per month and how many came back within 10 weeks
- No-show rate

These five numbers are your "before". Definitions are in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).

**Day 2. Export and clean (60 min).** Export the client list to CSV. Remove payment data, street addresses, emails and phone numbers; keep the client ID so you can match rows back. Open a chat assistant (use a business plan or settings that do not train on your data; see [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md)) and run the list-cleaning prompt in [prompts-and-templates.md](prompts-and-templates.md). Output: likely duplicates, missing coat types, and a count per segment. Check emails and phone numbers in the spreadsheet itself (formulas are under the prompt). Fix the top 100 clients' records by hand in the software.

**Day 3. Consent (45 min).** Add the marketing-text checkbox to booking and intake forms. Brief staff on the checkout line. Confirm appointment texts and marketing texts have separate opt-out status in your software; if not, ask support how STOP is handled.

**Day 4. Email authentication (60 min).** SPF, DKIM, DMARC per the checklist in [deliverability-and-consent.md](deliverability-and-consent.md). Confirm 10DLC registration status with your texting provider; if it is not registered, apply today, because approval can take days or weeks and week 2 depends on it.

**Day 5. Fact sheet (45 min).** One page that every AI draft will use: business name, who signs messages, services and price ranges by size, interval by coat type, hours, address or service area, policies (deposit, late, matting, vaccines), the health and bite questions, "hurt or ill: vet now, no slot", "tight circling mat or sores: vet first", booking link, three sentences in your natural voice. Save it. This page is the difference between useful and generic output.

## Week 2: the two money flows (about 3 hours)

Both flows invite a booking. Text only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line; send everyone else the email version. Set each flow to stop on an opt-out, a pet's death, or an open injury or complaint.

**Flow A: first-visit follow-up.** Spec in [lifecycle-flows.md](lifecycle-flows.md) (flow 3). Draft with the flow prompt. Three messages.

**Flow B: rebook nudge.** Spec flow 4. Two texts and one email. Trigger at interval minus 10 days; suppress on future appointment.

For each:

1. Draft with AI (15 min).
2. Edit: cut every sentence you would not say at the counter (10 min).
3. Build in the grooming software (20 min).
4. Test: create a fake client with your own phone and email, backdate a groom, confirm the message arrives with correct merge fields, book an appointment, confirm the next message does not send (20 min).
5. Turn on for real. Tell staff what clients will receive and when, so nobody is surprised by "I got your text".

**Also this week:** fix checkout rebooking. Automation catches leftovers; the main event is asking at pickup. Scripts in [rebooking-at-checkout-scripts](../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md).

## Week 3: the back list (about 3 hours)

**One-time win-back pass.** Take lapsed clients (90-365 days). Split:

| Segment | Size (salon example) | Channel | Message |
|---|---|---|---|
| Lapsed 90-180 days, SMS marketing opt-in | 90 | Text | Check-in plus two slot options and "Any change in health, or any bite, since last time?"; confirm only after the answer |
| Lapsed 90-180 days, email only | 110 | Email | Same question, "tell us first if so", then the booking link |
| Lapsed 181-365 days | 200 | Email, text only if opted in | "We'd love to see {pet} again. Any change in health, or any bite, since last time?" plus what is new; small offer only if you need to fill slots |
| Over 365 days | not mailed | none | Leave unless you have capacity to burn; many have moved or the pet has died |

Send texts 10am-7pm, Monday to Saturday, never on a legal holiday. Send in batches of 50 a day so replies do not swamp you and so slots still exist when people answer. Before each batch, remove anyone who has opted out, booked, has an open complaint, is flagged do-not-rebook, or whose pet has died. Campaign mechanics are in [database-reactivation-campaign](../../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md).

**Then turn on the standing win-back flow** (flow 5), with texts to opted-in clients only, so nobody quietly lapses again.

**Add flows 2 and 6** (pre-visit onboarding, and a review ask that sends every client the same link, by text only to clients who agreed to marketing texts) if time allows.

## Week 4: measure, tune, decide (about 2 hours)

**Measure.** Pull the same five numbers. Add: messages sent per flow, replies, bookings within 14 days, opt-outs, complaints.

**Read transcripts.** Open 20 real reply threads. Look for confusion ("who is this?"), annoyance, and questions the message should have answered.

**Tune one thing per flow.** Typical first fixes:

- Add the business name to the first five words.
- Replace a booking link with "reply YES", then ask about any change in health, or any bite, before you confirm.
- Move the nudge 3-4 days earlier for short-interval dogs.
- Shorten, but keep the business name and STOP line.

**Decide on more software** using this table:

| Finding after 30 days | Next step |
|---|---|
| Flows produce bookings, reply load is fine | Stay put. Add seasonal emails (flow 7) |
| Many inquiries go unanswered for hours | Missed-call text-back that says "If your pet is hurt or ill, call a vet now", then consider an AI reply agent ([sms-ai-features.md](sms-ai-features.md)) |
| Software cannot do a flow you need | Bridge with a [no-code recipe](../../no-code-workflows/setup-and-tools.md) before buying a suite |
| 3+ locations with inconsistent follow-up | Evaluate a suite ([all-in-one-smb-crms.md](all-in-one-smb-crms.md)) |
| Book is now full | Raise prices with 30 to 60 days' notice, tighten the nudge to fill only cancellations |

## Testing protocol for any AI-written message

- [ ] Send to yourself on an iPhone and an Android if possible.
- [ ] Every merge field tested with a long pet name, a missing pet name, and a two-dog household.
- [ ] Link opens the right booking page on mobile.
- [ ] Text is under 160 characters after merge (about 240 if it invites a booking, so the health and bite question fits); marketing texts include business name and STOP line.
- [ ] Email shows your postal address and an unsubscribe link.
- [ ] No price or policy the AI invented.
- [ ] Booked-client suppression verified with a fake appointment.
- [ ] Any message with a time or booking link asks about health and bites first.
- [ ] A second person read it.

## Ongoing rhythm (45 minutes a month)

| When | Task |
|---|---|
| First Monday | Export flow results; run the monthly review prompt; change one thing |
| Mid-month | Write and send the newsletter ([email-ai-features.md](email-ai-features.md)) |
| Quarterly | Compare opt-outs across tools; refresh fact sheet for price changes; re-read every live message |
| After any price or policy change | Search all flows for the old number the same day |

## Expected results by day 30 (3-groomer salon, about $35,000 a month)

Assumptions: $78 average ticket, 650 active clients, 400 lapsed, 40 new clients a month. All unsourced estimates; full model in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).

| Source | Month-1 extra revenue |
|---|---|
| One-time win-back pass | 20-28 returning clients, 13-19 of them incremental, $1,010-$1,480 |
| Rebook nudge | 8-12 incremental grooms, $620-$940 |
| First-visit follow-up | 3-5 extra second visits, $230-$390 |
| Total | about $1,900-$2,800 of revenue, $800-$1,200 of it kept at a 43% margin, for 12 hours of work and under $40 of software |

These are bookings made in the month; many of the second visits happen, and are paid for, weeks later. The win-back number is a one-off; the run rate for months 2-3 is closer to $1,100-$1,500 a month of revenue ($470-$640 kept), growing as retained clients repeat. A full or nearly full shop will see less, because the constraint is chairs, not demand.

## How a groomer makes money with this

- **Start Monday with the baseline.** Without the "before" numbers you cannot tell whether any of this worked.
- **Do weeks 1 and 2 even if you never buy another tool.** Two flows and a clean list are most of the value.
- **Batch the win-back to match capacity.** Fifty messages a day with slots to offer beats 400 at once with none.
- **Hold the monthly 45 minutes.** Flows decay: prices change, a groomer leaves, a link breaks. The owner who re-reads live messages quarterly keeps the revenue; the one who "set and forgot" sends last year's prices.
