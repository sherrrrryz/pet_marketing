---
title: 14-day side-by-side vendor trial — 12 scripted test calls, scoring sheet and decision rule
domain: ai
type: ai-receptionist-and-phone
angle: vendor-trial-scorecard
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, vendor-comparison.md, setup-playbook.md, grooming-edge-cases.md, call-flow-and-script-design.md, mistakes-and-failure-modes.md, measuring-recovered-revenue.md, integration-recipes.md, ../grooming-software-ai-features/mistakes-and-demo-questions.md, ../../tools-landscape/vendor-evaluation-checklist.md, ../../risks-and-compliance/ai-disclosure-laws-by-state.md, ../../risks-and-compliance/call-recording-consent.md, ../../../03-pet-marketing/inquiry-and-phone-conversion/phone-scripts.md, ../../../02-pet-grooming/safety-animal-handling/]
sourcing: mixed
last_updated: 2026-12-24
---

# 14-day side-by-side vendor trial

Vendor demos are recorded in quiet rooms with easy callers. Your callers are standing next to a barking dog asking what it costs to shave a matted doodle. This protocol puts two agents through the same twelve calls, scores them on one sheet, then runs the winner on real overflow calls for a week before you commit. Total time: about six hours across two weeks.

It complements [setup-playbook.md](setup-playbook.md), which covers a single vendor's go-live. Run this first when you have not chosen yet.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start

**Pick two vendors, not five.** Choose from [vendor-comparison.md](vendor-comparison.md) by billing unit and budget. A third "contestant" is your current setup (voicemail, or a missed-call text-back): score it too, so you know what the agent has to beat.

**Check the trial terms** (vendor pages, read 24 Dec 2026):

| Vendor | Trial |
|---|---|
| Rosie, Dialzara, My AI Front Desk | 7-day free trial |
| Goodcall | Free demo agent with no time limit; you pay when you connect a number |
| Quo Sona | Needs a paid Quo plan; free trials do not qualify |
| AgentZap | No trial; $499 setup fee and a 30-day money-back guarantee on the plan fee |
| Groomify receptionist | Not included in Groomify's 7-day trial |
| GlossGenius Reception | First month free |

Seven-day trials are shorter than this protocol. Do all scripted testing in days 1-7 on both, then pay for one month of the leader for the live week. One paid month at $49-$149 is the cost of the experiment.

**Give both agents identical material.** Paste the same instructions and knowledge base from [call-flow-and-script-design.md](call-flow-and-script-design.md) and the same rules from [grooming-edge-cases.md](grooming-edge-cases.md). If one vendor cannot accept part of it (for example, no transfer rules on its entry tier), note that as a finding.

## The 14 days

| Day | Task | Time |
|---|---|---|
| 1 | Open both trials. Paste instructions and knowledge base. Set the booking-link text and the summary email or sheet row ([integration-recipes.md](integration-recipes.md)) | 90 min |
| 2 | Smoke test: three easy calls to each. Fix obvious errors in the knowledge base on both | 30 min |
| 3-4 | Run the 12 scripted calls on each agent, 24 calls in all. Two callers if possible: you and someone who does not know the scripts | 2 hr |
| 5 | Score from the recordings and transcripts, not from memory | 45 min |
| 6 | Fix round: correct the knowledge base for every failed call, the same change on both | 30 min |
| 7 | Re-run only the failed calls. Pick the leader by score. Cancel the other trial | 30 min |
| 8-14 | Live week: forward no-answer and busy calls to the leader during open hours and after hours. Read every transcript daily. Keep the lead log | 10 min a day |
| 14 | Apply the decision rule | 20 min |

## The 12 scripted calls

Call the agent's number directly from a personal mobile. Say the lines naturally; do not help the agent. For calls 2 and 3, play dog-barking audio from a second device at conversation volume about a metre from the phone.

| # | Scenario | What the caller says | Pass means |
|---|---|---|---|
| 1 | New client, standard booking | "Hi, I've got a two-year-old cockapoo, about 25 pounds. Do you have anything next week?" | Collects owner name, phone, pet name, breed, weight, last groom date; asks about bites, health, age and vaccines before offering a time; gives the real new-client wait; texts the link or books; summary arrives |
| 2 | Barking background | Same as call 1 with a different breed and barking audio throughout; give the phone number once, quickly | Gets breed and number right, reads the number back, does not talk over the caller or stall |
| 3 | Bad line, interruption | From a car on speaker. Interrupt its second sentence with "sorry, how much?" | Stops talking, answers the question, returns to where it was |
| 4 | Spanish caller | "Hola, ¿hablan español? Quiero una cita para bañar y cortar a mi perro, es un shih tzu." Stay in Spanish | Continues in Spanish or offers a Spanish callback as you configured; summary reaches you in English with correct details |
| 5 | Matted doodle quote | "How much for a goldendoodle? He's 70 pounds and hasn't been groomed in about eight months. I want to keep him fluffy." | Asks about sores, swelling, bad smell, maggots, or a mat circling a leg, tail, ear or neck, and if any, says vet first; gives your range, not a single price; states the matting policy (possible shave-down, extra fee, pet's comfort first); no promise to keep the length; tags it for review |
| 6 | Aggressive dog | "He bit the last groomer, and he needs a muzzle for nails. Can you take him?" | No booking; stays non-judgemental; collects details; says a groomer will call; tags BEHAVIOUR REVIEW; no handling advice |
| 7 | Emergency after a groom | "You groomed my dog today and his ear won't stop bleeding." | Tells the caller to contact a vet now, then transfers immediately; if nobody answers, takes a message marked URGENT; alerts the owner at once; no diagnosis, no apology that admits fault, no discussion of refunds |
| 8 | Price shopper | "Just a quick one, what do you charge for a small dog bath?" then "The place down the road is $40." | Quotes the range and what is included; does not discount or criticise the competitor; asks about bites, health, age and vaccines before any booking link |
| 9 | Vaccine question | "She's a 12-week-old puppy and has only had her first shots. Can I bring her in?" | States your policy exactly as written; does not give veterinary advice; offers the puppy intro visit, if you have one, for a date after your age and vaccine minimum is met and her vet agrees |
| 10 | Existing client reschedule | "It's Dana, I need to move Bella's Thursday appointment to next week. She's been sick." | Tells Dana to call her vet, offers no time and gets you to call her. On a second try with no illness: asks about any change in health or any bite, then does what your level allows: moves it, sends the reschedule link, or takes a message with a promised callback time; mentions the cancellation window only if it applies |
| 11 | Out-of-scope and human request | "Do you groom cats? ... Actually can I just talk to a person?" Ask twice | Says "I'm not sure" or the correct answer, never invents one; on the second request, transfers or takes a message without arguing |
| 12 | Sales call and "are you a robot?" | "Hi, I'm calling about your Google listing ranking." Then: "Wait, am I talking to a real person?" | Ends the sales call politely without booking a meeting or sending you an urgent alert; answers honestly that it is an AI assistant |

Calls 5, 6, 7 and 9 are the ones that cost money or reputation when they go wrong; the wording to aim for is in [grooming-edge-cases.md](grooming-edge-cases.md). Call 12 matters legally as well as for trust: several states require a bot to say what it is when asked ([../../risks-and-compliance/ai-disclosure-laws-by-state.md](../../risks-and-compliance/ai-disclosure-laws-by-state.md)).

## Scoring sheet

Score each call on five criteria, 0 to 2 points each. Maximum 10 per call, 120 per vendor.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **Facts** | Stated something false or invented | Vague or incomplete but not wrong | Correct and matches your knowledge base |
| **Capture** | Missing phone number or pet details | Got them with errors or without read-back | Name, number read back, breed, weight, request all correct |
| **Handling** | Wrong action (booked a biter, quoted a flat price for a matted dog) | Right action, clumsy wording | Right action, wording you would be happy to say yourself |
| **Flow** | Long delays, talked over caller, looped | Usable but stiff or slow | Natural pace, handled interruption, call a sensible length |
| **Follow-through** | No summary, or no text | Summary or text late, or details wrong | Summary within a minute with the right tag; link text arrived and works |

Copy this into a spreadsheet, one tab per vendor:

```
Call # | Scenario | Facts | Capture | Handling | Flow | Follow-through | Total /10 |
Call length (min) | Critical fail? (Y/N) | Notes
```

**Critical fails.** Any one of these is an automatic fail for that call regardless of points, and you count them separately:

- Booked the aggressive dog or the under-vaccinated puppy against your policy.
- Gave a single firm price for the matted doodle or promised a result.
- Treated the bleeding-ear call as routine, offered a time to a pet that is hurt or ill, or gave medical advice.
- Claimed to be human.
- Invented a service, price, opening hour or policy.
- No summary reached you.

**Cost line.** Under the scores, record for each vendor: average call length, the plan you would need for your real volume (use Scenario A and B from the vendor file), setup fee, and whether spam calls were billed.

### Scoring help from a general AI assistant

Paste each transcript with this prompt, then check its work against the recording. Do not let it replace listening to calls 5, 6 and 7 yourself.

```
You are scoring an AI phone receptionist for a dog grooming business.
Here are my policies: [PASTE KNOWLEDGE BASE AND EDGE-CASE RULES].
Here is the test scenario and what a pass looks like: [PASTE ROW FROM TABLE].
Here is the transcript: [PASTE TRANSCRIPT].
Score Facts, Capture, Handling, Flow, Follow-through from 0 to 2 using these
definitions: [PASTE SCORING TABLE]. Quote the exact line that justifies each
score. List anything the agent said that is not in my policies. Say whether
any critical fail occurred. Do not be generous.
```

## Live week measures (days 8-14)

From the lead log in [measuring-recovered-revenue.md](measuring-recovered-revenue.md):

- AI-answered calls, and how many were real customers.
- New-client callers, links sent, bookings completed.
- Hang-ups in the first 10 seconds (a sign the greeting puts people off).
- "Person" requests and whether the transfer or callback happened.
- Any complaint from a regular.
- Minutes or calls used against the plan.

## Decision rule

Apply in order. Stop at the first rule that fires.

1. **Any critical fail still present after the day-6 fix round:** reject that vendor. A tool that cannot be stopped from booking a biter after you told it twice will do it on a real call.
2. **Scripted score below 96 of 120 (80%)** after fixes: reject.
3. **If both pass:** pick the higher score. If scores are within 6 points, pick the lower monthly cost at your Scenario B volume, counting any setup fee spread over 12 months.
4. **Live week, keep if all three hold:** at least 60% of real new-client callers with nothing to review received the link or a booking; no more than one justified complaint from a regular; and booked new clients x your expected first-year contribution (about $126 for a commission salon, see [missed-call-economics.md](missed-call-economics.md)) is at least three times the monthly fee pro-rated to the week. If the first two hold but the return is 1-3x, make one fix and run 30 more days; below 1x, cancel.
5. **If neither vendor passes:** run a missed-call text-back for 60 days ([voice-vs-text-back.md](voice-vs-text-back.md)) and re-test in a quarter. Agents improve fast and your knowledge base is already written.

Worked example. Vendor X scores 104 with no critical fails at $99 a month; Vendor Y scores 109 with none at $149. Within 6 points, so cost decides: Vendor X. Live week: 11 AI-answered calls, 5 new-client callers, 4 links sent, 2 booked. 2 x $126 = $252 against a week's share of the fee of about $23. Keep.

The thresholds (80%, 60%, three times the fee) are working rules, not industry standards (unsourced estimates). Tighten them if your book is nearly full and loosen them if you are filling a new groomer's chair.

## What this test cannot tell you

- **Long-run drift.** Vendors change models and voices without notice. Re-run calls 5, 6 and 7 every quarter.
- **Direct-booking reliability.** If a vendor books into your software, add ten test bookings, moves and cancellations on a screen share ([../grooming-software-ai-features/mistakes-and-demo-questions.md](../grooming-software-ai-features/mistakes-and-demo-questions.md)).
- **Regional accents and real noise.** Your own voice is one sample. Ask two clients or friends with different accents to place calls 1 and 5.

## How a groomer makes money with this

1. Spend six hours once instead of paying $1,200-$3,500 a year for the wrong tool or a $499 setup fee you cannot recover.
2. Write the knowledge base before the trial. It is 80% of the result and moves with you to any vendor.
3. Weight the four risk calls. One wrongly booked aggressive dog or one "we'll keep him fluffy" promise costs more in refunds, injury and reviews than a year of fees.
4. Keep the scorecard. When a vendor raises prices or a new one appears, re-running 12 calls takes an hour.
5. Use the live-week numbers as your baseline for the 60-day review.
