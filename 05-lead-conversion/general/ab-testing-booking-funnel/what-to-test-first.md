---
title: What to test first in a booking funnel
domain: lead-conversion
layer: general
type: ab-testing-booking-funnel
angle: what-to-test-first
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, test-backlog.md, small-sample-methods.md, ../funnel-leak-diagnosis/prioritizing-fixes.md, ../funnel-leak-diagnosis/diagnostic-framework.md, ../first-time-offers-and-risk-reversal/offer-math.md]
sourcing: mixed
last_updated: 2026-12-24
---

# What to test first in a booking funnel

A shop with 60 leads a month gets perhaps eight readable tests a year. Each slot spent on a test that could never have shown a result is wasted. This file gives the rules for choosing; the ranked list itself is in [test-backlog.md](test-backlog.md). The rules are the author's synthesis of the sample-size arithmetic in [fundamentals.md](fundamentals.md) and published low-traffic testing guidance; they are not an industry standard.

## Rule 1 — Test where the diagnosis says the money is

Do the stage count first ([diagnostic-framework.md](../funnel-leak-diagnosis/diagnostic-framework.md)). The stage with the largest dollar gap gets the first test. Testing the booking page when 38% of calls go unanswered is tuning the wrong instrument.

## Rule 2 — Test only changes that could move the measure 15 points or more

At 30–40 leads per version, differences under about 15 points are indistinguishable from chance ([lookup table](small-sample-methods.md)). So ask of every idea: is it plausible that this changes what a large share of leads do?

| Likely big (worth testing) | Likely small (do not test; just decide) |
|---|---|
| Offering two specific slots versus waiting to be asked | Greeting wording |
| Texting missed callers within a minute versus calling back hours later | Emoji or no emoji in a text |
| Three follow-ups versus none | Follow-up on day 2 versus day 3 |
| Replying in 5 minutes versus 3 hours | Email subject lines at 20 sends a month |
| Deposit versus no deposit for first-timers | Deposit of $20 versus $25 |
| Booking link opening a time picker versus a homepage | Button color, font, hero photo |
| Removing forced account creation | Reordering two form fields |
| Publishing price ranges versus "call for pricing" | "$75" versus "$74.99" |

Optimizely's advice for low-traffic sites is the same: bold, high-impact changes reach a readable result sooner, and a test that needs a 5% uplift proven requires far more visitors than one producing 50% ([Optimizely documentation](https://docs.optimizely.com/experimentation-strategy/docs/test-tips-for-low-traffic-sites)).

A squint test: if a lead would not notice the difference between A and B, your numbers will not either.

For the right-hand column, choose by established practice or preference and move on. Not everything needs a test.

## Rule 3 — Prefer changes to things every lead passes through

A test on the offer sentence touches every reached lead. A test on the web-form thank-you page touches the 10 people a month who use the form. Count how many leads a month pass the point you are changing; under 20, it is not testable this quarter.

| Point in the funnel | Share of leads passing through (model salon) | Leads a month out of 80 |
|---|---|---|
| First response (any channel) | 100% | 80 |
| Phone answer or missed-call handling | 63% | 50 |
| Price and slot conversation | 66% (the reached) | 53 |
| Follow-up after no booking | 33% (reached, not booked) | 26 |
| Confirmation and reminders | 34% (the booked) | 27 |
| First-visit checkout | 29% (the shown) | 23 |
| Website form | 13% | 10 |

(Counts from Example 1 in [worked-examples.md](../funnel-leak-diagnosis/worked-examples.md); the website-form figure is an assumed split of that example's 30 message and form leads.) Later stages have fewer people, so tests there take longer, although each person is worth more.

## Rule 4 — Prefer measures with a mid-range baseline

Baselines near 40–60% produce the largest absolute swings and are common in the conversation stages (offer rate, close rate, reply rate, rebook rate). Baselines of 2–5%, typical of website visitor-to-booking, need thousands of visitors ([sample table](fundamentals.md)). This is a second reason phone, text and checkout tests come before website tests for a small shop.

## Rule 5 — Free and reversible before costly and sticky

Free, reversible tests can be adopted at an 80% chance of better; ones with a monthly cost need 90%; hard-to-undo ones need 95% and a repeat ([decision thresholds](small-sample-methods.md)). So a wording test resolves in one cycle and a deposit test takes two or three. Run the cheap ones first; they also improve the funnel the expensive tests will later run in.

## Do not test: just fix

Some things are broken, not uncertain. Testing them wastes a month of leads.

- A form or message inbox nobody checks
- A full voicemail box or no voicemail greeting
- A greeting, auto-reply or AI tool that does not tell the owner of a hurt or unwell pet to call a vet now
- Online booking that skips the bite, health, age and vaccine questions
- Wrong hours or phone number on the Google profile
- A booking link that errors on a phone
- No confirmation message after booking
- No one assigned to the phone

These are the stop-the-bleeding items in [prioritizing-fixes.md](../funnel-leak-diagnosis/prioritizing-fixes.md).

## Do not test: check the math first

Offers and discounts can raise bookings and lose money. Before testing a first-visit offer, work out the break-even lift in [offer-math.md](../first-time-offers-and-risk-reversal/offer-math.md). If the offer needs a 25-point lift in close rate to pay for itself, and you would be pleased with 10, there is nothing to test.

## A scoring shortcut

For each candidate, answer four yes-or-no questions.

1. Is it at or next to the stage with the biggest dollar gap?
2. Could it plausibly move its measure by 15 points?
3. Do at least 30 leads a month pass through that point?
4. Is it free and reversible?

Four yeses: test now. Three: test next. Two or fewer: either just decide, or park it.

Worked on the model salon:

| Idea | Q1 | Q2 | Q3 | Q4 | Verdict |
|---|---|---|---|---|---|
| Two-slot offer sentence | Y | Y | Y (53) | Y | Test now |
| Missed-call text-back | Y | Y | N (19 missed calls) | N (monthly fee) | Just do it: the evidence from elsewhere is strong and the cost is low; measure before and after over two months |
| Rebook date spoken at pickup | Y | Y | N (23) | Y | Test next, over two months |
| Day 1/3/7 follow-up | N | Y | N (26) | Y | Test next quarter, pooled |
| New homepage headline | N | N | N | Y | Decide by judgment; do not test |
| $25 deposit for new clients | N | Y | N (27) | N | Park until show rate is the biggest gap |

Note the second row. When a change is cheap, low-risk and well supported by outside evidence, the right move at small volume is often to adopt it and monitor, not to spend two months of leads on a control group.

## How a groomer makes money with this

- Run the four questions on your current list of ideas. Most lists shrink to two or three testable items, which is the right number for a quarter.
- Start with a conversation-stage test (offer sentence, first reply, rebook ask). These have mid-range baselines, touch most leads, cost nothing and can be read in four to eight weeks.
- Leave website cosmetics alone. Fix what is broken on the site, copy proven layouts, and put the testing effort where your volume can produce an answer.
