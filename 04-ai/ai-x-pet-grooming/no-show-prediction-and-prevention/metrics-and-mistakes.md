---
title: Metrics and mistakes — what to track and what undoes the gains
domain: ai
type: no-show-prediction-and-prevention
angle: metrics-and-mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./no-show-economics.md, ./numbers-and-benchmarks.md, ./risk-scoring-methods.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./backfill-workflow.md, ./playbook.md, ./prompts-and-templates.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/, ../../cost-and-roi/, ../../risks-and-compliance/, ../../../01-marketing/booking-funnel/frameworks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics and mistakes

Two halves: the small set of numbers that tell you whether the system is working, and the ways it typically goes wrong.

## Part 1 — The seven numbers

| # | Metric | Formula | Target (planning suggestion) | What it tells you |
|---|---|---|---|---|
| 1 | Failed-slot rate | (no-shows + late cancels not refilled) / booked appointments | Under 5% salon, under 3% mobile | The headline. Dollars lost = this x appointments x ticket |
| 2 | Pure no-show rate | no-shows / booked | Under 2% | Whether reminders and commitment work |
| 3 | Early-cancel share | cancellations before the window / all cancellations | Above 70% | Whether reminders pull bad news forward. Rising is good |
| 4 | Confirmation rate | appointments confirmed by reply / reminders sent | Above 60% | Whether the reminder wording and timing work |
| 5 | Backfill rate | opened slots refilled and completed / opened slots | 30-40% salon, 10-25% mobile | Whether the short-notice routine runs |
| 6 | New-client failure rate | same as #1, first visits only | Within 2 points of returning clients | Whether the deposit rule is doing its job |
| 7 | Fee outcomes | fees charged, collected, waived, disputed (counts and dollars) | Disputes near zero; waivers deliberate | Whether enforcement is consistent and tolerable |

Targets for 1 follow a vendor's estimate, no data shown, of under 5% with systems ([MoeGo, Apr 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)); the rest are unsourced planning suggestions to replace with your own trend after three months.

**Two guardrail metrics** so prevention does not cost you bookings:
- **Online booking completion**: bookings finished / booking flows started, before and after adding the card or deposit step. If your software does not report it, compare the count of new-client online bookings per month. See [`../../../01-marketing/booking-funnel/frameworks.md`](../../../01-marketing/booking-funnel/frameworks.md).
- **Client loss after a fee**: of clients charged a fee, how many rebooked within 90 days.

### Getting the data

- **Statuses must be recorded properly.** No-show, late cancel and early cancel need to be distinguishable, and a refilled slot needs a tag or note. Most of these metrics come from the appointment export; MoeGo, Square, Vagaro, Gingr and DaySmart all have appointment or cancellation reports, though I did not verify a dedicated no-show-rate report in each.
- **Metric 3** needs the cancel timestamp. If your export lacks it, record late vs early by hand at the time of cancellation.
- **Metric 5** is rarely built in. Keep a one-line log: date, slot, cause, refilled Y/N, how.
- **An LLM can assemble the table** from the monthly export in a couple of minutes (prompt 8 in [prompts-and-templates.md](./prompts-and-templates.md)).

### Reading the numbers at small volume

A solo groomer sees perhaps five to eight failed slots a month. Month-to-month changes of two or three are noise. Use a rolling three-month figure for metrics 1, 2 and 6, and read the faster-moving ones (3, 4, 5) monthly. Do not conclude that a reminder wording "worked" from a single month unless you have several hundred appointments in it.

### Monthly review in 30 minutes

1. Fill the seven numbers for the month and the rolling quarter.
2. Convert #1 to dollars. Compare with the baseline from Day 1 of the [playbook](./playbook.md).
3. List the month's failed slots by client. Any client appearing twice moves to deposit or prepay.
4. List fees waived, and why. Look for staff waiving by default.
5. Check the guardrails.
6. Pick one change for next month.

### Calculating return

```
Monthly gain = (baseline failed-slot rate - current rate) x booked appointments x ticket
             + refilled slots x ticket   (only if your rate is counted before backfill)
             + fees collected
             - bookings lost to friction x ticket
             - added software and text costs
```

This is revenue. In a commission salon, multiply the ticket lines by about 43% to get what the shop keeps.

Example: 396 appointments, $80 ticket, baseline 10% and now 5% with no backfill counted in the rate: 19.8 slots x $80 = $1,584. Plus 5 refills x $80 = $400. Plus $160 in fees. Minus 2 lost bookings ($160) and $20 of extra texts. **Gain about $1,960 a month of revenue, about $850 kept in a commission salon that splits its fees.** Cross-domain ROI method: [`../../cost-and-roi/`](../../cost-and-roi/).

## Part 2 — Mistakes and failure modes

### Measurement mistakes

1. **Not counting late cancels.** The shop believes its rate is 3% because only pure no-shows are marked. The real figure, with unfilled late cancels, is often double (unsourced estimate).
2. **Sloppy statuses.** Appointments deleted instead of cancelled, or everything marked "cancelled". The export then shows nothing and the score has no history to learn from.
3. **Judging by one month.** See the small-volume note above.
4. **Believing vendor percentages.** "Cuts no-shows by 90%" has no baseline. The best randomized evidence for reminders is about a 25% reduction against no reminder at all ([Robotham et al., 2016](https://pubmed.ncbi.nlm.nih.gov/27798006/)).

### Reminder mistakes

5. **Reminder lands after the window has closed.** A 24-hour reminder with a 48-hour policy gives the client no free exit, so they stay silent. Send the confirm request a day before the window closes.
6. **No way to cancel by text.** If the only route is a phone call during business hours, people ghost.
7. **Free-text replies ignored.** MoeGo, for one, only recognizes a standalone y/yes/confirm or n/no/cancel ([MoeGo help](https://help.moego.pet/en/articles/11394911-communication-set-up-auto-messages-reminders-and-replies)). "Yes, thanks!" leaves the appointment unconfirmed, and "sorry, we can't make it" is missed unless someone reads the inbox.
8. **Too many messages.** Five texts for one bath irritates regulars and burns the SMS allowance. Send the extra steps only to the unconfirmed and the higher-risk.
9. **Promotions inside reminders.** Changes the legal category of the text ([`../../risks-and-compliance/`](../../risks-and-compliance/)).
10. **Texting at 7 am or 9:30 pm**, or continuing after someone wrote "stop texting me" in ordinary words.

### Policy and deposit mistakes

11. **A policy nobody agreed to.** A sign at the counter is not acceptance. Without a recorded agreement, a disputed fee is usually lost.
12. **A policy that is never enforced.** After the third waived fee, clients learn it is decorative. Use the one-waiver-per-year rule so waiving is a choice, not a habit.
13. **Enforcing it on the wrong people.** Charging a six-year regular for their first miss, with no heads-up, to recover $40 and lose $700 a year of visits. Check history before every charge.
14. **Deposits for everyone on day one.** A launching shop that needs bookings adds friction where it has no scarcity. Start with card on file; add deposits for new clients and peaks.
15. **Fees larger than the loss**, or charging when the slot was refilled. Unfair, and legally weaker ([deposit-and-policy-automation.md](./deposit-and-policy-automation.md)).
16. **Penalizing sick pets.** If cancelling for kennel cough costs $40, the dog comes in coughing.
17. **House keeps the fee, groomer eats the hour.** Share it.
18. **No evidence file.** A chargeback arrives and the signed policy cannot be found.

### Scoring mistakes

19. **Overfitting small data.** Tuning weights on 15 failures, or adding breed, zip code and a dozen other columns. Keep to behavior signals and whole-number points.
20. **Using unfair inputs.** Neighborhood, name or anything tracking a protected class. Do not include them, even if an AI assistant suggests they "improve accuracy".
21. **Letting the LLM guess.** An assistant that summarizes a CSV without running calculations will produce plausible, wrong percentages. Require counts, and spot-check one.
22. **Uploading client contact details** to a chat tool when an ID column would do.
23. **Never re-fitting.** Once new clients pay deposits, "new client" stops predicting. Re-run the backtest quarterly.
24. **Overbooking on the score.** A dog cannot be bumped. Use the score to pick who gets a call and a deposit, not to double-book ([`../ai-booking-and-scheduling/`](../ai-booking-and-scheduling/)).
25. **Telling a client they were "flagged as high risk".** Apply a published rule instead.

### Backfill mistakes

26. **No list until the day it is needed.** Build it when things are calm.
27. **One mass text to everyone.** Five people say yes, four are disappointed, and an unsolicited blast to the whole client base is marketing under texting law. Send in small waves to people who asked.
28. **Discounting the open slot.** Teaches clients to wait for cancellations.
29. **Mobile fills that wreck the route.** A fill 25 minutes away can cost more than it earns.
30. **Trusting automatic waitlist notifications blindly.** Square's own help page lists conditions under which no notification goes out (a six-hour cooldown; same-day openings when advance booking is required) ([Square help](https://squareup.com/help/us/en/article/7923-waitlist-with-square-appointments)). Test yours.

### Early-warning signs

| Sign | Likely cause | Fix |
|---|---|---|
| Confirmation rate under 40% | Wording, timing, or replies not being matched | Rewrite, re-time, check keyword rules |
| Early-cancel share falling | Reminder arriving too late | Move it a day earlier |
| New-client rate still above 12% after deposits | Deposit not actually required on some booking paths (phone, DM) | Close the gap: send a payment link for phone bookings |
| Backfill under 15% in a salon | List too small or routine not run | Rebuild the list; assign an owner |
| Fees waived above 70% | Staff uncomfortable enforcing | Script it; a person sends the heads-up message and decides on any waiver, then the software processes the fee |
| Online bookings down after adding a deposit | Too much friction for your stage | Drop to card on file for regulars; keep deposit for new clients only |

## How a groomer makes money with this

1. Set up the seven-number table once and fill it on the first Monday of each month; convert the headline rate into dollars every time.
2. Fix status recording before anything else; every other metric depends on it.
3. Walk the list of 30 mistakes with your team and tick the ones you are making today. The top three for most shops are numbers 1, 5 and 12.
4. Watch the two guardrails for 60 days after any policy change, and loosen the policy for regulars if bookings fall.
5. Change one thing a month and keep the change only if the rolling quarter improves.
