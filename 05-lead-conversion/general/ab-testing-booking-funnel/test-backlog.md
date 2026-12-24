---
title: Prioritized test backlog for a booking funnel
domain: lead-conversion
layer: general
type: ab-testing-booking-funnel
angle: test-backlog
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [what-to-test-first.md, small-sample-methods.md, test-log-template.md, ../funnel-leak-diagnosis/leak-symptoms-and-fixes.md, ../phone-call-handling/asking-for-the-booking.md, ../text-and-sms-conversion/templates.md, ../follow-up-cadences/cadence-playbook.md, ../booked-to-show-conversion/confirmation-and-reminder-sequence.md, ../first-time-offers-and-risk-reversal/offer-math.md, ../pricing-disclosure-and-quotes/publish-or-hide-prices.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prioritized test backlog for a booking funnel

Sixteen tests, ranked for a typical local appointment business with 40–100 leads a month, using the rules in [what-to-test-first.md](what-to-test-first.md): big plausible effect, many leads passing through, mid-range baseline, free and reversible first. The ranking is the author's judgment. Reorder it so the tests at your biggest leak ([diagnostic-framework.md](../funnel-leak-diagnosis/diagnostic-framework.md)) come first.

"Min. per version" is the planned sample on the primary metric from [small-sample-methods.md](small-sample-methods.md). "Weeks" assumes the model salon's 80 leads a month and alternating weeks. Expected effects are not given, because honest ones are not known in advance; each test exists to find out.

**Never vary these, in any version:** ask about bites, health, age and vaccines before you offer or confirm a time, online booking included. Every greeting, auto-text and AI tool tells the owner of a hurt or unwell pet to call a vet now. An AI says that it is one and that the call is recorded.

## Tier 1 — free, reversible, most leads pass through

| # | Test | Version A | Version B | Primary metric | Guardrail | Design | Min. per version | Weeks | Adopt at |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Two-slot offer** | "When were you thinking?" or no offer | (After the safety questions) "I have Thursday at 9 or Friday at 1. Which is better for Bella?" | Booked ÷ reached | Show rate | Alternating weeks | 40 reached | 6–7 | 80% |
| 2 | **First reply ends with a question and slots** | Informational reply ("Yes, we groom doodles! Prices start at $85.") | Same, plus "What's his name and how long since his last groom? How old is he, any health problems or bites, and are vaccines current? If that's all clear, I'll send you two times. If he's hurt or unwell, please call your vet now, don't wait for us." | Leads who reply back ÷ leads messaged | Booked ÷ messaged | Per-lead alternation | 30 messaged | 8 | 80% |
| 3 | **Question before price** | Price given immediately | Two questions, then range with what is included, then slots | Booked ÷ price-question leads | Call length | Alternating weeks | 30 price-question leads | 8–10 | 80% |
| 4 | **Spoken rebook date at first-visit pickup** | "Want to book your next one?" | "For his coat I'd see him again in six weeks. That's the week of the 14th; Tuesday or Thursday? We'll check in about his health before the day." | Rebooked ÷ showed (first-timers) | None needed | Alternating weeks | 30 first-timers | 10–11 | 80% |
| 5 | **Follow-up cadence** | No follow-up, or one text | Follow-up on days 1, 3 and 7, then once at day 35–45, only to leads who agreed to follow-up | Unbooked leads who book within 14 days ÷ unbooked leads | Opt-outs and complaints | Alternating weeks | 30 unbooked | 10 | 80% |

Scripts for these live in [asking-for-the-booking.md](../phone-call-handling/asking-for-the-booking.md), [templates.md](../text-and-sms-conversion/templates.md), [how-much-call-playbook.md](../pricing-disclosure-and-quotes/how-much-call-playbook.md), [checkout-rebook-playbook.md](../../pet-industry-specifics/first-visit-to-standing-appointment/checkout-rebook-playbook.md) and [cadence-playbook.md](../follow-up-cadences/cadence-playbook.md).

## Tier 2 — small cost or one-way, strong outside evidence

| # | Test | Version A | Version B | Primary metric | Guardrail | Design | Min. per version | Weeks | Adopt at |
|---|---|---|---|---|---|---|---|---|---|
| 6 | **Missed-call text-back** | Callback when someone gets to it | Automatic text within one minute, then callback | Missed callers reached ÷ missed callers | Booked ÷ missed callers | Before / after | 30 missed callers | 8 each side | 90% |
| 7 | **Reply-time standard** | Current practice | Alerts on, named owner, 5-minute standard in open hours for a front desk (never a groomer with a dog on the table) | Reached ÷ message leads | Median minutes to first reply (to confirm the change happened) | Before / after | 30 message leads | 4–6 each side | 90% |
| 8 | **Voicemail greeting** | Generic greeting | Greeting naming callback times and inviting a text | Voicemails or texts left ÷ calls reaching voicemail | Reached ÷ missed | Alternating weeks | 30 voicemail calls | 10+ | 80% |
| 9 | **Confirmation and reminder sequence for first-timers** | One reminder the day before | Instant confirmation, 48-hour reminder with reply-to-confirm, morning-of text | Showed ÷ booked (first-timers) | Cancellations rebooked | Before / after | 40 booked | 6 each side | 90% |
| 10 | **Booking link destination** | Link to homepage | Link straight to the new-client time picker | Completed bookings ÷ link clicks | None | Alternating weeks | 40 clicks | Depends on clicks | 80% |

Tests 6 and 7 can reasonably be adopted without a control period when the leak is confirmed, with the before/after count kept as monitoring; see the note in [what-to-test-first.md](what-to-test-first.md).

## Tier 3 — costly, sticky or low-volume: test with care

| # | Test | Version A | Version B | Primary metric | Guardrail | Design | Min. per version | Adopt at |
|---|---|---|---|---|---|---|---|---|
| 11 | **Deposit or card on file for new clients** | None | $25 deposit applied to the service, on terms accepted in writing (not in Quebec) | Kept first appointments ÷ offered leads (not show rate alone) | Complaints; booked ÷ offered | Alternating weeks, then repeat | 40 offered | 95% plus repeat |
| 12 | **First-visit offer** | No offer | One offer chosen after [offer-math.md](../first-time-offers-and-risk-reversal/offer-math.md) (for example a free add-on) | Booked ÷ offered | Margin per first visit; rebook rate of offer clients | Alternating weeks | 40 offered | 95% |
| 13 | **Published price ranges** | "Call for pricing" | Ranges by size on the site and profile | Qualified leads per week and booked ÷ leads | Share of bad-fit leads | Before / after, 6+ weeks each | 40 leads | 95% |
| 14 | **Remove forced account creation or cut form fields** | Current booking flow | Guest booking; fields cut to the minimum | Completed ÷ started | Missing-information problems at check-in | Before / after | 40 starts | 90% |
| 15 | **Trust line in first reply** | No proof | One line of true proof ("4.9 stars from 212 local owners, and you can watch through the window") | Booked ÷ messaged | None | Per-lead alternation | 40 messaged | 80% |
| 16 | **After-hours handling** | Voicemail only | Auto-text with booking link, or answering service or AI receptionist | After-hours leads booked ÷ after-hours leads | Booking errors, complaints | Before / after | 30 after-hours leads | 90% (monthly cost) |

Owners of the underlying methods: [deposits-and-policies-for-new-clients.md](../booked-to-show-conversion/deposits-and-policies-for-new-clients.md), [publish-or-hide-prices.md](../pricing-disclosure-and-quotes/publish-or-hide-prices.md), [account-creation-and-guest-checkout.md](../online-booking-flow/account-creation-and-guest-checkout.md), [placement-playbook.md](../trust-signals-at-decision-point/placement-playbook.md), [after-hours-playbook.md](../missed-calls-and-after-hours/after-hours-playbook.md).

Why test 11 uses kept appointments per offered lead: a deposit can lift the show rate from 85% to 95% while cutting the close rate from 71% to 60%. Kept appointments per 100 offered leads would then go from 71 × 0.85 = 60 to 60 × 0.95 = 57. Show rate alone would call that a win.

## Deliberately not on the list

- Button colors, fonts, hero images, headline variants, email subject lines. Baselines and volumes are too low for a small shop to read ([fundamentals.md](fundamentals.md)).
- Price levels. Raising prices is a capacity and positioning decision with its own evidence base; see [capacity-signals-to-raise-price.md](../waitlists-and-full-book/capacity-signals-to-raise-price.md).
- Anything touching consent or compliance wording. Follow the rules; do not A/B test them. See [calling-texting-compliance](../calling-texting-compliance/_overview.md).

## Scheduling a year

Only one test per stage at a time; tests at different stages can overlap if their metrics do not share a denominator.

| Quarter | Conversation stage | Other stage |
|---|---|---|
| Q1 | #1 Two-slot offer | #6 Missed-call text-back (adopt and monitor) |
| Q2 | #3 Question before price | #4 Rebook date at pickup |
| Q3 | #2 First reply with question and slots | #5 Follow-up cadence |
| Q4 | #15 Trust line, or repeat a borderline result | #9 Reminder sequence, or #11 deposit if show rate is now the biggest gap |

Re-run the stage count each quarter and reorder. A test whose stage is no longer the leak drops down the list.

## How a groomer makes money with this

- Pick the highest-ranked test that sits at your biggest leak and start it next Monday as version A week.
- Write it into the [test log](test-log-template.md) before the first lead arrives, including the planned sample and the adopt threshold.
- Keep the backlog as a living list: add ideas as staff suggest them, score them with the four questions in [what-to-test-first.md](what-to-test-first.md), and resist starting more than two at once.
