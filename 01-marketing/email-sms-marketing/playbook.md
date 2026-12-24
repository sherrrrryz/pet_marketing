---
title: Email and SMS Playbook — 30 Days from Zero to a Working System
domain: marketing
type: email-sms-marketing
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, list-building-and-consent.md, deliverability-and-10dlc.md, core-automated-flows.md, sms-strategy.md, email-newsletter.md, segmentation.md, scripts-and-templates.md, metrics.md, tools-and-vendors.md, ../marketing-automation-crm/automation-map.md, ../marketing-budgeting-planning/ninety-day-plan.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Playbook: 30 Days from Zero to a Working System

Total effort: about 10-15 hours across four weeks, then 2-3 hours a month (unsourced estimate). Each step names the file with the detail. Start registration tasks first because approval can take one to three weeks.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Before you start: 20-minute audit

Export your client list and answer:

1. Active clients (visited in last 12 months): ____
2. With mobile number: ____ %  With email: ____ %
3. With recorded SMS **marketing** consent: ____ %
4. Clients leaving without a next appointment: ____ %
5. Cancellations/no-shows per week: ____
6. Automations currently on in booking software: ____
7. Email From address is on your own domain? Y / N
8. Texting number registered for 10DLC? Y / N / don't know

## Week 1: Foundations (compliance and plumbing)

**Day 1: Registration and identity**
- [ ] Ask your booking/SMS vendor for 10DLC status. If unregistered, gather: legal business name exactly as on the EIN letter, EIN, address, website URL, and submit. No EIN: use the Sole Proprietor path or obtain a free EIN from the IRS ([deliverability-and-10dlc.md](deliverability-and-10dlc.md)).
- [ ] Buy a domain if you have none; create `hello@yourshop.com`.

**Day 2: Website pages reviewers and regulators look for**
- [ ] Privacy policy including the "no sharing of mobile opt-in data" line.
- [ ] SMS terms page: program description, frequency, rates, STOP/HELP.
- [ ] Postal address for email footers (PO box for home-based).
Copy: [scripts-and-templates.md](scripts-and-templates.md).

**Day 3: Consent capture**
- [ ] Add the two unticked checkboxes to intake and online booking forms.
- [ ] Add consent fields (flag, date, source) to the client record.
- [ ] Screenshot the form; you need it for 10DLC and for your records.
Detail: [list-building-and-consent.md](list-building-and-consent.md).

**Day 4: Email authentication**
- [ ] Choose an email tool ([tools-and-vendors.md](tools-and-vendors.md)); add SPF, DKIM, DMARC records; verify; send a test to Gmail and confirm all pass.

**Day 5: Staff**
- [ ] Teach the 15-second desk script; put a tally sheet by the register; set a 6-week goal to ask every active client.
- [ ] Rule: all client texting happens from the business number.

**Checkpoint:** registration submitted, forms live, email authenticated, staff asking.

## Week 2: Data and the money flows

**Day 6-7: Data**
- [ ] Set a target interval (weeks) for every pet seen this week; make it a checkout habit.
- [ ] Add tags: size class, coat group, preferred groomer, zone (mobile), flexible/short-notice, deceased flag.
- [ ] Build the six starter segments ([segmentation.md](segmentation.md)).

**Day 8: Transactional templates**
- [ ] Review confirmation, reminder and pickup templates; remove any promotional lines; make the reminder ask "Any change in health, or any bite, since last time?" ([../booking-funnel/reminders-and-confirmations.md](../booking-funnel/reminders-and-confirmations.md)).

**Day 9: Rebook prompt**
- [ ] Build the three-step flow with a 10-day lead and an exit on "future appointment exists". Set the text steps to send only to clients with written marketing consent; the rest get email.
- [ ] Deep link to booking, with a form that asks about health and bites before it shows times. Test with a dummy client.
Detail: [core-automated-flows.md](core-automated-flows.md).

**Day 10: New-client welcome**
- [ ] Same-day thank-you text, day-1 email, day-14 schedule email.
- [ ] Review request to every client 30 to 120 minutes after pickup, one reminder at day 3: by text with written marketing consent, by email for the rest ([../reviews-reputation/review-request-system.md](../reviews-reputation/review-request-system.md)).

**Checkpoint:** two flows live and tested; intervals being recorded.

## Week 3: SMS programs

**Day 11: Openings list**
- [ ] Print the counter sign / van decal with keyword and disclosure.
- [ ] Add "short-notice OK" to intake. Tag by size and groomer.
- [ ] Save the three openings templates as quick replies.

**Day 12: Inbox ownership**
- [ ] Name the person who answers texts; set a 15-minute target in open hours; configure the after-hours auto-reply, with "If your pet is hurt or unwell, call a vet now"; load quick replies.

**Day 13: Overdue nudge**
- [ ] Build the two-step flow at 1.25x and 1.5x cycle, with the same consent rule. Leave out pets that are ill or have died, and open complaints.

**Day 14: Send window and caps**
- [ ] Set automated marketing sends to 10am-7pm, Monday-Saturday, and block legal holidays; set a frequency cap of 4 marketing texts per client per month if the tool supports it.

**Day 15: First live openings text** the next time someone cancels. Log the result.

**Checkpoint:** registration approved (if not, keep marketing texts paused and use email); openings list has its first members.

## Week 4: Email and measurement

**Day 16-17: Preferences email to existing clients**
- [ ] Send "How should we reach you?" to all emailable clients with the SMS opt-in form link ([scripts-and-templates.md](scripts-and-templates.md)).

**Day 18-19: First newsletter**
- [ ] 1-1-1 structure; send to engaged contacts; one booking button ([email-newsletter.md](email-newsletter.md)).
- [ ] Put the next 3 send dates on the calendar ([message-calendar-and-frequency.md](message-calendar-and-frequency.md)).

**Day 20: Milestones**
- [ ] Birthday email on, if birthdays are collected and pets that have died are marked and left out; start collecting if not.

**Day 21: Scorecard**
- [ ] Create the monthly scorecard and per-send log; fill in the baseline ([metrics.md](metrics.md)).

**Day 22-30: Run and observe**
- [ ] Reply to every text reply; note common questions for quick replies.
- [ ] End of month: review opt-outs, delivery rate, bookings from flows, slots refilled.

## Day-30 definition of done

- [ ] 10DLC (or toll-free) approved; delivery rate known.
- [ ] SPF/DKIM/DMARC passing on own domain.
- [ ] Two consent checkboxes on every intake path; consent stored with date/source.
- [ ] SMS marketing consent above 30% of active clients and rising weekly.
- [ ] Rebook prompt, welcome flow, overdue nudge live with exits.
- [ ] Openings list has 30+ members; at least one slot refilled.
- [ ] First newsletter sent; next three scheduled.
- [ ] Scorecard has one month of data.
- [ ] One named owner for the text inbox.

## Days 31-90: Optimize

| Week | Action |
|---|---|
| 5-6 | Finish the "ask everyone" consent sprint. Fix data gaps (missing intervals). |
| 7 | Compare rebooking and on-cycle rates before vs after. Adjust lead time. |
| 8 | Add the pre-visit add-on text for marketing-consented clients. |
| 9 | Run the lapsed-client reactivation campaign ([../lapsed-customer-reactivation/database-reactivation-campaign.md](../lapsed-customer-reactivation/database-reactivation-campaign.md)). |
| 10 | Test one variable in the rebook text (named slots vs link only; keep the health and bite question in both). |
| 11 | Plan the next seasonal event email ([../seasonal-promotional-calendar/holiday-and-event-calendar.md](../seasonal-promotional-calendar/holiday-and-event-calendar.md)). |
| 12 | Document flows in an automation map ([../marketing-automation-crm/automation-map.md](../marketing-automation-crm/automation-map.md)); quarterly review. |

## Ongoing rhythm

| Cadence | Task | Time |
|---|---|---|
| Daily | Look for a hurt or unwell pet first (vet now, then phone); answer other text replies; send openings texts on cancellations; action any informal opt-outs | 10-15 min |
| Weekly (Monday) | Check calendar state; decide whether to send "this week's openings" to due/overdue clients with written marketing consent | 10 min |
| Monthly | Newsletter; scorecard; review opt-outs and delivery | 90 min |
| Quarterly | Test every flow on your own phone; clean list; check authentication and registration; re-read state rule changes in [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md) | 60 min |
| Annually | Re-price tools; refresh templates; review consent wording | 2 hrs |

## Shortened version by business type

- **Home-based solo (5 hours total):** Day 1-4 foundations, rebook prompt, personal openings texts, two emails a year.
- **Mobile:** add zone tags in Week 2 and the route-density template in Week 3; skip the newsletter until Week 8.
- **Multi-location:** run Weeks 1-2 centrally, pilot Weeks 3-4 in one location with a holdout, then roll out ([by-business-type.md](by-business-type.md)).

## If you only have one hour

1. Add the two checkboxes to intake (15 min).
2. Turn on the rebook reminder with two conditions: no future appointment, and text only to clients with written marketing consent. Everyone else gets it by email; in Canada email needs consent too (20 min).
3. Ask the vendor about 10DLC status (5 min).
4. When the next slot cancels, text it by hand to clients who asked for openings texts and gave written marketing consent, 10am-7pm Monday to Saturday, asking "Any change in health, or any bite, since last time?" before you confirm and ending "Reply STOP to opt out". Phone other flexible clients instead (5 min).
5. Put the holiday-booking messages on the calendar: regulars in the week of August 30, all clients October 1 (5 min).

## How a groomer makes money with this

- Do the 20-minute audit now; the answers to questions 3-5 size the prize using [revenue-impact.md](revenue-impact.md).
- Follow Weeks 1-2 before anything else: consent capture and the rebook prompt are where most of the modeled gain comes from. All four levers together add about $17,700 of revenue, or $7,000 after groomer pay, supplies and card fees, if you have free slots.
- By day 15, if your number's registration is approved, send the first openings text to clients who joined that list in writing; two truly extra grooms a month (about $34 each after groomer pay, supplies and card fee) roughly cover a $60 tool bill.
- Hold the monthly 90-minute block; systems decay without it and the gains disappear quietly.
