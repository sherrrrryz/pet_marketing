---
title: Win-Loss Tracking — Why Callers Did Not Book and Why Clients Left
domain: marketing
type: competitive-analysis
angle: win-loss-tracking
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [metrics.md, playbook.md, scripts-and-templates.md, competitive-response.md, new-competitor-opens-nearby.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/reason-codes-and-dispositions.md, ../../05-lead-conversion/general/pricing-disclosure-and-quotes/quote-follow-up.md, ../../03-pet-marketing/how-owners-choose-and-switch-groomers/switching-triggers.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Win-Loss Tracking

A competitor audit shows what rivals offer. A win-loss log shows what owners did about it. It records three groups on one page: people who asked and did not book, clients who left, and new clients who came from another groomer. Read together, they tell you which rival matters and whether price is the problem.

Two neighboring files own the detail, and this one uses their codes instead of inventing more:

- Callers: the L codes in [`reason-codes-and-dispositions.md`](../../05-lead-conversion/general/lead-tracking-crm-pipeline/reason-codes-and-dispositions.md).
- Clients who left: the A-J codes in [`churn-diagnosis.md`](../retention-loyalty-memberships/churn-diagnosis.md), which also covers how to find people who drifted away.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The one-page log

One line per person, about 20 seconds each. Paper by the phone works.

| Date | Type | Dog and service | Price quoted or last paid | First slot offered | Reason in their words | Code | Where they went or came from | Asked or guessed? |
|---|---|---|---|---|---|---|---|---|
| 3/4 | Lost call | Doodle, full groom | $125 | 19 days | "Need him done before the weekend" | L4 | Not said | Asked |
| 3/5 | Left | Lab, bath | $58 | n/a | "The new place is on my way home" | F | [Shop A] | Asked |
| 3/6 | Won | Shih Tzu, full groom | $72 | 4 days | "They never answer the phone" | Won | [Shop B] | Asked |
| 3/6 | Lost call | Cat groom | none given | n/a | Hung up on voicemail | L1 | Unknown | Guessed |

*(Invented rows.)*

Three columns do most of the work:

- **First slot offered.** Without it, a caller who could not wait gets logged as a price loss.
- **Where they went.** This is the only column that names a competitor.
- **Asked or guessed.** Count the two separately. A guess tells you what your staff believe, not what the owner decided.

Leave out anything you would not want the client to read, and do not record calls to fill the log without checking [consent rules](../sales-phone-scripts/call-recording-consent.md).

## The questions

**Caller who says no or "I'll think about it":**

> "Of course. So I can get better at this, was it the day, the price, or something else?"

**Caller who went quiet after a quote,** as the last message of your follow-up:

> "Hi [Name], I'll close out [Dog]'s request so I'm not pestering you. Was it timing, price, or did you find someone? One word is plenty."

**Client who tells you they are leaving,** or a new client who came from another shop: use Script 2 in [`scripts-and-templates.md`](scripts-and-templates.md).

Then one follow-up, once: "Who did you go with, if you don't mind my asking?" Accept any answer. Do not argue, offer a discount or comment on the other shop.

## Do not trust the word "price"

"Too expensive" is an easy thing to say to someone you will not see again. In business-to-business software sales, a win-loss research firm compared 1,000 lost deals with what buyers later said, and found the seller's recorded reason matched only 15% of the time ([Clozd](https://clozd.com/blog/5-lies-your-crm-is-telling-you-about-your-buyers)). That firm sells win-loss interviews, does not explain how it defined a match, and did not study groomers. The lesson that carries over is modest: write down what the person said and check it against the facts beside it.

Test each price loss with the other columns:

| Logged as price, and... | It was probably | Do this |
|---|---|---|
| You gave a number before asking about the dog | A quote with no reason behind it | Fix the call: [`price-shopper-handling.md`](../sales-phone-scripts/price-shopper-handling.md) |
| Your first slot was 2+ weeks out | Availability | Offer the waitlist; consider raising price, not cutting it |
| They went somewhere that charges the same | Trust, speed or location | Read that shop's reviews and booking page |
| They went to a chain for a bath-only dog | Really price | Usually let it go |
| They went to a cheaper independent for a haircut you do well | Price, or a value story nobody heard | Three of these in a quarter: rerun the [price benchmark](price-benchmarking.md) |

## How to read it: once a quarter, 20 minutes

1. **Set aside the unavoidable.** Moved, pet died, service you do not offer. They are not losses to a competitor.
2. **Add callers and clients together by cause.** The same cause often has two codes: "no suitable time" (L4) and "could not get an appointment" (A) are one problem.
3. **Rank the causes.** Work on the top one only.
4. **Count destinations and origins by name.** Compute net switching for each rival: clients won from them minus clients lost to them.
5. **Check the share marked "guessed".** Above about a third, fix the asking before you act on the answers (working threshold, unsourced estimate).

**Small numbers mislead.** If 10 of 40 losses share a cause, that is 25%, but the plausible range is roughly 12% to 38% (own arithmetic, simple 95% margin). The top cause is usable; a move from 3 to 5 is not. With fewer than about 20 lines, read the comments and skip the percentages.

**Named competitors need a lower bar,** because looking costs nothing. Two people naming the same destination in a month is enough to run a contact shop ([`mystery-shopping.md`](mystery-shopping.md)). It is not enough to change a price.

## Worked example (hypothetical)

A two-groomer salon has 120 qualified inquiries in a quarter. 66 book and 54 do not. In the same quarter 26 clients leave.

| Cause | Callers | Clients | Total |
|---|---|---|---|
| Never reached them (L1) | 17 | – | 17 |
| Quiet after quote (L2) | 12 | – | 12 |
| No slot that suited (L4 / A) | 10 | 5 | **15** |
| Price, as stated (L3 / B) | 6 | 3 | 9 |
| Booked elsewhere, no reason given (L5) | 4 | – | 4 |
| Drifted (J) | – | 8 | 8 |
| Groomer left (G) | – | 4 | 4 |
| Haircut (C) | – | 3 | 3 |
| Trust or safety worry (L10) | 2 | – | 2 |
| Unknown (L9) | 3 | – | 3 |
| Moved or pet died (I) | – | 3 | 3 |
| **Total** | **54** | **26** | **80** |

The owner had planned a discount. The page argues against it: stated price is 9 of the 77 avoidable losses (12%), while 17 people never got a live reply and 15 could not get a time.

**What fixing the top line is worth.** If faster call-backs win 5 kept clients from those 17 each quarter, that is 20 new clients a year. At the [standard first-year value](../customer-lifetime-value-unit-economics/standard-assumptions.md) of $365.50 in revenue and $146 in contribution, they are worth **$7,310 in revenue, about $2,900 in contribution**, over their own first 12 months. Arriving through the year, they bring about $4,500 and $1,800 of that by December 31. (The [teardown revenue model](../../03-pet-marketing/competitor-teardowns/revenue-impact.md) uses a more cautious $319.) The five wins are a target, not a forecast, and they count only if slots are open.

**What the discount would have cost.** 10% off for everyone on 800 grooms a quarter at $85 is $6,800 of revenue every quarter, aimed at 9 people. At 50% commission about $2,960 of that is the shop's and $3,400 is groomers' pay.

One conflict to notice: 15 people could not get a slot. If the book is full, winning more callers only lengthens the queue. Fix the schedule or raise the price first.

## Turning a pattern into a decision

| Pattern | Decision |
|---|---|
| One rival gains on speed or hours | Match that one thing for eight weeks and recount |
| One rival is losing clients to you | Put their clients' complaint, answered, in your headline. Do not name them |
| Losses to a new shop cluster in bath dogs | Expected; see [`new-competitor-opens-nearby.md`](new-competitor-opens-nearby.md) |
| Losses follow one departed groomer | A departure problem: [`competitive-response.md`](competitive-response.md), section 3 |
| Nobody names a rival, most drift | Your competitor is the calendar. Fix [rebooking](../retention-loyalty-memberships/rebooking-systems.md) |

## By business type

- **Salon:** whoever answers the phone fills the log; the owner reads it. Never use it to score staff, or the honest answers stop.
- **Mobile:** add a ZIP column. "Outside my area" repeated in one ZIP is a route decision.
- **Home-based:** volumes are small, so read every line twice a year and ignore percentages.
- **Multi-location:** same codes at every site, one log per site. A rival that appears at three sites is a brand problem; one that appears at a single site belongs to that manager.

## Mistakes

- Logging only the losses. Without wins you cannot compute net switching.
- Asking with an offer attached. People then say "price".
- Phoning a rival owner to compare notes. Lost clients and prices are not topics for competitors ([`price-benchmarking.md`](price-benchmarking.md)).
- Collecting for a year and never holding the 20-minute review.

## How a groomer makes money with this

- Put the log by the phone today and fill it for 30 days before changing any price.
- Add the "day, price, or something else?" question to the end of every call that does not book.
- At the first review, fix the single biggest cause. In the example, a year of faster call-backs is worth about $7,310 in first-year client revenue, about $2,900 of it contribution, if slots are open, and costs no discount.
- Before approving any price cut, count how many people on the page said price *and* had been offered a prompt slot *and* had been asked about their dog. That is the group a cut could win.
- Contact-shop any rival named twice in a month.
