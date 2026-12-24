---
title: Illustrative AI models by business type - worked dollar examples (not real cases)
domain: ai
type: case-studies
angle: illustrative-models-by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, comparable-local-service-cases.md, independent-evidence-and-benchmarks.md, run-your-own-case-study.md, ../cost-and-roi/worked-examples-by-business-type.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../../02-pet-grooming/unit-economics/_overview.md, ../../02-pet-grooming/no-shows-deposits/_overview.md, ../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md, ../../05-lead-conversion/general/missed-calls-and-after-hours/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Illustrative AI models by business type

> **Every example in this file is an illustrative model, not a real case.** No business, owner, quote or result here exists. The examples are constructed from the shared unit-economics baselines and from the conservative planning ranges in [independent-evidence-and-benchmarks.md](independent-evidence-and-benchmarks.md), because no measured grooming AI case study was found ([groomer-and-pet-business-cases.md](groomer-and-pet-business-cases.md)). Replace every input with your own count before deciding anything.

The fuller ROI method, with cost inventories, lives in [cost-and-roi worked examples](../cost-and-roi/worked-examples-by-business-type.md). This file does something narrower: it shows what a documented pattern from another trade would look like at grooming scale, with low, middle and high outcomes, so an owner can see how sensitive the result is.

## Shared inputs

| Business type | Average ticket | Dogs per day | Contribution per dog | Source |
|---|---|---|---|---|
| Salon | $80 | 18 | about $34 | [unit economics](../../02-pet-grooming/unit-economics/_overview.md) shared baseline |
| Mobile van | $125 | 5 | about $109 | same |
| Home-based solo | $75 | 5 | about $70 | same |

Assumptions used throughout, all unsourced estimates unless linked:

- A new client who stays books 6 visits in the first year. Half of first-time clients stay.
- So one recovered new client is worth, in first-year contribution: `1 first visit + 0.5 x 5 further visits = 3.5 visits`. Salon $119, mobile $382, home-based $245. These are deliberately lower than the $156, $501 and $322 used in [ROI formulas](../cost-and-roi/roi-formulas.md); use those for the rest of the 04 folder.
- "Turned into a kept first groom" means a client who would not have called back or booked anyway. Discount your own count for those who would.
- Saved time is shown but counted as $0, because nothing here removes a paid hour or adds a dog.
- Tool prices are placeholders (unverified - check vendor site; current prices are kept in [tools-landscape](../tools-landscape/_overview.md)).
- Extra dogs only count if you have an open slot. If your book is full, see the "full book" note under each model.

## Model A (illustrative, not a real case): home-based solo groomer, missed-call text-back

Pattern borrowed from: the hair-salon text-back cases (Mermaid, Mosaic) in [comparable-local-service-cases.md](comparable-local-service-cases.md).

Setup: one groomer, hands busy six hours a day, no receptionist. 60 inbound calls a month. Tool: missed-call text-back with an AI that answers price-range and availability questions and sends a booking link, assumed $40 a month.

| Input | Low | Middle | High |
|---|---|---|---|
| Calls unanswered | 30% = 18 | 50% = 30 | 70% = 42 |
| Of those, new clients | 25% = 4.5 | 40% = 12 | 60% = 25 |
| Turned into a kept first groom | 5% = 0.2 | 15% = 1.8 | 30% = 7.6 |
| First-year contribution per month of recoveries (x $245) | $55 | $441 | $1,852 |
| Tool cost | $40 | $40 | $40 |
| Net per month | **$15** | **$401** | **$1,812** |

Reading it: at the low end the tool barely pays; at the middle it returns about ten times its cost. The high case needs 7 or 8 open first-groom slots a month, which a solo groomer at 5 dogs a day rarely has.

Full book note: if you are booked three weeks out, recovered callers go to a waitlist. The gain then comes from filling cancellations (each filled slot is $70) and from being able to raise prices with a queue behind you, which is covered in [waitlists and full book](../../05-lead-conversion/general/waitlists-and-full-book/_overview.md).

## Model B (illustrative, not a real case): mobile van, AI phone agent that screens by service area

Pattern borrowed from: the Woofie's of North Atlanta story (vendor-published, estimated result) in [groomer-and-pet-business-cases.md](groomer-and-pet-business-cases.md).

Setup: one van, owner-operator, 5 dogs a day, 22 days a month. 80 inbound calls a month, most arriving while driving or grooming. Tool: AI voice agent that asks for zip code, dog size and coat, then texts a booking link; assumed $80 a month plus 15 owner minutes a week reading transcripts.

| Input | Low | Middle | High |
|---|---|---|---|
| Calls unanswered today | 40% = 32 | 60% = 48 | 75% = 60 |
| New clients among them | 30% = 9.6 | 40% = 19 | 50% = 30 |
| Outside service area (screened out, saving a callback each) | 20% | 25% | 30% |
| In-area new callers | 7.7 | 14.4 | 21 |
| Turned into a kept first groom | 5% = 0.4 | 15% = 2.2 | 30% = 6.3 |
| First-year contribution (x $382) | $147 | $825 | $2,407 |
| Callback time saved: 4 minutes per new-client call the owner no longer returns | 40 min, $0 | 80 min, $0 | 2 hours, $0 |
| Tool cost | $80 | $80 | $80 |
| Net per month | **$67** | **$745** | **$2,327** |

Reading it: mobile has the strongest case because contribution per dog is high and the operator can never answer while working. The risk is specific to mobile too: a booking outside the route costs a slot worth $109 (see [failure-stories.md](failure-stories.md)), so the zip-code rule must be exact.

Full book note: with 110 slots a month, 2 extra first grooms is under 2% of capacity. Use recovered demand to tighten route density (drop the far zip codes) before adding hours.

## Model C (illustrative, not a real case): three-groomer salon with a front desk, overflow and after-hours only

Pattern borrowed from: Air One's after-hours overflow setup and the salon text-back cases in [comparable-local-service-cases.md](comparable-local-service-cases.md).

Setup: 18 dogs a day, about 20 days a month, one receptionist who also does check-in and checkout. 600 inbound calls a month. The AI answers only when the desk does not pick up within four rings, and after closing. Tool: assumed $150 a month.

| Input | Low | Middle | High |
|---|---|---|---|
| Calls unanswered (desk busy or closed) | 15% = 90 | 25% = 150 | 37% = 222 |
| New clients among them | 25% = 22 | 35% = 52 | 45% = 100 |
| Turned into a kept first groom | 5% = 1.1 | 15% = 7.9 | 30% = 30 |
| First-year contribution (x $119) | $134 | $937 | $3,566 |
| Existing-client calls handled without the desk (reschedules, hours, "is Bella ready") | 68 | 98 | 122 |
| Desk time saved at 3 minutes each ($0 unless you cut paid hours, then about $18 an hour) | 3.4 hours | 4.9 hours | 6.1 hours |
| Tool cost | $150 | $150 | $150 |
| Net per month | **-$16** | **$787** | **$3,416** |

The 37% high figure for unanswered calls is the salon-and-spa platform figure published by a vendor ([Zenoti](https://zenoti.com/thecheckin/ai-receptionist-roi)). A salon with a dedicated receptionist should expect to be nearer the low column, which is why the low case loses money: **a well-run front desk leaves little for AI to recover.** In that salon the better use of AI is rebooking and win-back, Model D.

## Model D (illustrative, not a real case): any type, AI-drafted win-back texts to lapsed clients

Pattern borrowed from: the MoeGo texting stories (vendor-published, method unknown) and the Muddy Creek texting result in [groomer-and-pet-business-cases.md](groomer-and-pet-business-cases.md). The AI part is small: it drafts a personal message per client from the pet's name, last service and time since visit. Sending uses the texting feature already in your grooming software, so added cost is assumed to be $0 to $20 a month.

Consent matters: a win-back text is marketing and needs proper opt-in. On the day you send, take out anyone who has opted out, has an open complaint or whose pet has died; send 10am-7pm Monday to Saturday, no legal holidays, with your business name and "Reply STOP to opt out". Two-line summary and state detail are in [tcpa-and-ai-calls-texts](../risks-and-compliance/tcpa-and-ai-calls-texts.md).

| Input | Salon | Mobile | Home-based |
|---|---|---|---|
| Clients lapsed 10+ weeks with marketing consent | 300 | 60 | 50 |
| Rebook after a personal text: low 3% / middle 6% / high 10% | 9 / 18 / 30 | 2 / 4 / 6 | 1.5 / 3 / 5 |
| Contribution from the first return visit (middle case) | 18 x $34 = $612 | 4 x $109 = $436 | 3 x $70 = $210 |
| Owner time: 45 minutes to pull the list, review drafts and send | same | same | same |

Some of these clients would have come back without a text. If half would have, the extra money is half the middle row: about $306 for the salon, $218 for the van and $105 at home. That is a one-time gain per campaign, repeatable about quarterly, and only with open slots. Playbook: [ai-rebooking-and-winback](../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md).

## Model E (illustrative, not a real case): multi-location, four salons

Take Model C per location, then add two effects that only exist at scale:

| Effect | Math |
|---|---|
| One setup, four deployments | Fact sheet and call flow are written once. If setup is 6 owner hours, that is 1.5 hours per location |
| Central visibility | Transcripts show which location misses the most calls. Moving one part-time desk shift to the worst location may recover more than the AI does |
| Middle-case net, four locations | 4 x $787 = about $3,150 a month |
| Downside if one wrong price is honored at each location weekly | 4 x 4.3 x $85 = $1,462 a month ([failure-stories.md](failure-stories.md)) |

The downside line is the reason multi-location operators need one owner for the AI's fact sheet and a weekly transcript review per location.

## Sensitivity: which input matters most

Using Model A's middle case ($441 gross):

| Change one input | New monthly gross | Change |
|---|---|---|
| Conversion 15% to 5% | $147 | -67% |
| Stay rate 50% to 25% (3.5 visits becomes 2.25) | $284 | -36% |
| New-client share 40% to 25% | $276 | -37% |
| Unanswered share 50% to 30% | $265 | -40% |
| Tool price $40 to $120 | $441 gross, net falls from $401 to $321 | -20% of net |

Conversion is the input that swings the answer, and it is the one vendors exaggerate. It is also the one you can measure in 30 days.

## How a groomer makes money with this

1. **Pick the model that matches you and replace three numbers:** calls per month, share unanswered (from your phone log), and contribution per dog (from your own P&L).
2. **If you are mobile or solo, test missed-call handling first.** Those models pay even with conservative inputs.
3. **If you have a good front desk, test win-back first** (Model D, opted-in clients only) and use AI on calls only after hours.
4. **Check capacity before buying demand.** If you have no open slots this month, a tool that produces more first grooms produces a waitlist, not revenue.
5. **Measure conversion for 30 days** using [run-your-own-case-study.md](run-your-own-case-study.md), then rerun the table with your real figure. Keep the tool only if the low-to-middle case clears its cost.
