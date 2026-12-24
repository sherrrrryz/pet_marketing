---
title: Worked example — testing a last-groom question and price range with 30 leads a month
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-tests
angle: worked-example
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [test-backlog.md, how-to-run-with-30-leads-a-month.md, ../grooming-price-ranges-that-convert/how-much-scripts.md, ../grooming-price-ranges-that-convert/groom-time-log.md, ../groomer-dollar-math/model-home-based.md]
builds_on: [../../general/ab-testing-booking-funnel/test-log-template.md, ../../general/ab-testing-booking-funnel/small-sample-methods.md, ../../general/ab-testing-booking-funnel/mistakes.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Worked example: does asking about the last groom book more price callers?

**The groomer, the leads and the results below are invented** to show the method on realistic numbers. Nothing here is evidence that the script works. The Layer 1 [test log](../../general/ab-testing-booking-funnel/test-log-template.md) has a simpler filled example with 80 leads a month; this one adds the grooming complications: few leads, an uneven dog mix and a price that is confirmed at the door.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The situation

Rosa grooms alone from a converted garage. She is in her second year, with 90 regular dogs.

- **Open slots?** Yes. 90 regulars at 7 visits a year use 52.5 of her 86.7 monthly slots. With about 14 first visits a month, the book is 77% full. A better booking rate is real money.
- **Leads:** 30 a month; 24 reached; 18 of those open with "how much?"
- **Weak stage:** about half the price askers book. Reading her last ten lost threads, seven ended on her own message: "Starts at $70, depends on the coat."

## Section 1–3 of the log, written before starting

```
ID: G-01   Name: Last-groom question, then a range   Owner: Rosa   Written: Jan 9

WHY    If I ask when the dog was last groomed and give a range for that answer,
       booked ÷ price askers will rise from about 50% to about 70%, because the
       owner gets a real number and a reason for it.

A      "Full grooms start at $70, it depends on size and coat. Want to come in?"
B      "How many weeks since his last groom, and what does he weigh? ... For a
       dog that size at ten weeks it's $80 to $95, and I'll confirm it with you
       at drop-off. How old is he, any health problems or bites, and are
       his vaccines current? ... Great. I have Tuesday at 10 or Thursday at 1.
       Which is better?"

DESIGN     Alternating weeks, A first. Calls and texts.
PRIMARY    Booked ÷ price askers reached
GUARDRAILS Kept ÷ booked; new dogs finishing inside the quoted range (B)
PLAN       25 per version, about 12 weeks. No early look.
RULE       Free and reversible: adopt at 80%, which on the count card is
           3 or more extra bookings.
ALSO LOG   Dog type, days offered
FIXED      Prices, hours, card policy, ads. In both versions, bites, health, age
           and vaccines are asked before any time is offered
```

She knows the weakness from the [count card](how-to-run-with-30-leads-a-month.md): with 25 per version, a useless script passes 24% of the time and a true 20-point gain is caught 77% of the time. She accepts that because the change is free.

One design flaw she wrote down: B changes three things at once (question, range, two slots). If B wins she will not know which part did it. With 18 leads a month she cannot afford three tests, so she tests the package.

## Running notes

| Weeks | Version | Price askers | Booked | Notes |
|---|---|---|---|---|
| 1 | A | 4 | 2 | |
| 2 | B | 4 | 3 | |
| 3 | A | 5 | 2 | |
| 4 | B | 4 | 2 | Forgot the card on Monday; one lead got A wording, still counted as B |
| 5 | A | 4 | 2 | |
| 6 | B | 5 | 4 | |
| 7 | A | 4 | 2 | |
| 8 | B | 3 | 2 | Snow, quiet |
| 9 | A | 3 | 1 | |
| 10 | B | 5 | 3 | |
| 11 | A | 5 | 3 | |
| 12 | B | 4 | 3 | |
| **Total** | **A** | **25** | **12** | |
| | **B** | **25** | **17** | |

The mis-scripted lead stays in B's count. Moving leads after the event to the version they "really" got is how people fool themselves (more in Layer 1 [mistakes](../../general/ab-testing-booking-funnel/mistakes.md)).

## The result

| | A | B |
|---|---|---|
| Booked ÷ price askers | 12 ÷ 25 = 48% | 17 ÷ 25 = 68% |
| Likely range for the true rate | 30–67% | 48–83% |
| Lead | | +5 bookings, +20 points |
| Chance B is better ([Layer 1 formula](../../general/ab-testing-booking-funnel/small-sample-methods.md)) | | 93% |

Five extra bookings clear the bar of three. She does not adopt yet.

## Check 1: did B get easier dogs?

| Dog type | A: booked ÷ leads | B: booked ÷ leads |
|---|---|---|
| Doodles and long coats | 3 ÷ 9 = 33% | 3 ÷ 6 = 50% |
| Everything else | 9 ÷ 16 = 56% | 14 ÷ 19 = 74% |

A had nine of the hard-to-book dogs and B had six. So part of B's lead is luck. To correct, give both versions the same mix, the overall 15 in 50 (30%):

- A: 0.30 × 33.3% + 0.70 × 56.3% = **49%**
- B: 0.30 × 50.0% + 0.70 × 73.7% = **67%**

The gap shrinks from 20 points to 17, and the chance that B is better from 93% to 90%. B is ahead in both groups, which is reassuring, though 3 of 6 is far too few to say anything about doodles alone.

## Check 2: did the calendar help?

Median days offered: 5 in A weeks, 5 in B weeks. No issue. If it had been 4 against 11, she would have extended by two pairs of weeks instead of deciding.

## Check 3: guardrails

| | A | B |
|---|---|---|
| Kept ÷ booked | 11 ÷ 12 | 15 ÷ 17 |
| Kept ÷ price askers | 11 ÷ 25 = 44% | 15 ÷ 25 = 60% |
| Finished inside the quoted range | No range given | 13 ÷ 15 |

Two B dogs came in above the range; both had been "about two months" by phone and nearer four by coat. She had the owner's agreement at drop-off each time. Fix: add "roughly what month was that?" to the script. Show rate looks slightly lower in B (88% against 92%), which is one dog and means nothing.

## The decision

**Adopt B.** It cleared the bar set in advance, survived the dog-mix check and did no harm.

**What it is worth.** Observed winners shrink, so she plans on half the adjusted gap: 8.6 points.

```
18 price askers a month x 0.086      = 1.55 more booked
1.55 x 0.90 show rate                = 1.39 more kept a month
1.39 x $343 year-one revenue         = about $478 per month of leads
x 12                                 = about $5,700 a year of revenue, before costs
```

First tickets alone are 1.39 × $70 = $97 a month. The rest depends on those clients staying, and on slots being free: at that pace, with normal turnover, her book will eventually fill, and the next move is a price rise.

## Ninety days later

She kept the log going with B only: 33 booked of 54 price askers, **61%**. That is lower than the 68% in the test and higher than A's 48%, which is what a real but smaller effect looks like. If it had been 50%, she would have reread ten threads to see whether she was still asking the question.

## What would have changed her mind

| If the result had been | She would have |
|---|---|
| B ahead by 1 or 2 | Kept whichever was easier to say; started the next test |
| B ahead by 5, but all of it from an easier dog mix | Extended once by four weeks |
| B ahead by 5, but five dogs finishing above the range | Fixed the ranges with a [groom time log](../grooming-price-ranges-that-convert/groom-time-log.md), then retested |
| B behind | Gone back to A and logged it as a finding |

## How a groomer makes money with this

1. Copy Rosa's log entry, change the prices and wording to yours, keep the bite, health, age and vaccine questions ahead of any time, and start next Monday.
2. Add the dog-type column. It takes two seconds a lead and saved her from overstating the result.
3. Decide by the rule you wrote down, then halve the gain before you spend it.
4. Keep counting for 90 days after adopting. A script that is no longer being used earns nothing.
