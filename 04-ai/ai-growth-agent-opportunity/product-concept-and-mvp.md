---
title: AI growth agent for groomers - product concept and MVP
domain: ai
type: ai-growth-agent-opportunity
angle: product-concept-and-mvp
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, problem-and-jobs-to-be-done.md, integrations-and-distribution.md, prompts-and-templates.md, revenue-impact.md, risks-and-moats.md, ../ai-x-marketing/agentic-marketing-workflows/what-agents-can-do-today.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../no-code-workflows/_overview.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../build-vs-buy/_overview.md, ../../06-skills/crm-and-automation/anthropic-small-business--reactivate.md, ../../02-pet-grooming/capacity-scheduling/_overview.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Product concept and MVP

This is a design proposal, not a description of an existing product. Everything here is my own judgment (model knowledge) unless a link says otherwise. The facts it relies on, such as which booking systems have an API, are sourced in [integrations-and-distribution.md](integrations-and-distribution.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Concept in one sentence

An agent that connects to the groomer's existing booking software, works out each morning which appointments could be recovered or added, drafts the message for each, sends the owner one approval text, handles the client replies, and keeps a ledger of every booking it caused.

Working name used in this folder: the "book-filler". The promise to the owner is not "AI"; it is "more dogs on the book this month, and proof of which ones".

## Design principles

1. **Sit on top; never replace.** Owners will not migrate software for a feature. The agent reads MoeGo, Gingr, Square or a weekly export.
2. **Approval by default, autonomy earned.** Start at level 2 (draft, owner approves). Offer level 3 (send inside narrow rules) per message type after four clean weeks, following the ladder in [what agents can do today](../ai-x-marketing/agentic-marketing-workflows/what-agents-can-do-today.md).
3. **The interface is a text message.** One morning text with a count and a link to a single approval screen. No dashboard to learn.
4. **Capacity first.** The agent reads open slots before doing anything. No open slots means no outreach; it switches to the price-rise and waitlist advice instead.
5. **Every action is attributed.** Message sent, reply, booking, revenue, each tied to a named client. The ledger is the product's proof and its pricing basis.
6. **Short chains.** A ten-step task where each step works 95% of the time finishes cleanly about 60% of the time (0.95^10). Each agent task is three to five steps and ends in a human-readable result.

## Modules and build order

| Order | Module | Job (see [problem file](problem-and-jobs-to-be-done.md)) | Needs | Autonomy at launch |
|---|---|---|---|---|
| 1 | Weekly brief | 6 | Read access or CSV | Level 1 |
| 2 | Overdue-client rebooking | 1 | Read access, SMS, consent flags | Level 2 |
| 3 | Reply handling | 1, 2 | Two-way SMS, booking link or calendar write | Level 2, then 3 for simple replies |
| 4 | Cancellation fill | 2 | Webhook or polling of cancellations, waitlist | Level 2, then 3 |
| 5 | Result ledger and monthly statement | all | Booking read-back | Automatic |
| 6 | Add-on offer in confirmations | 5 | Service menu, pet history, marketing consent (an offer makes the confirmation marketing) | Level 3 with fixed offers |
| 7 | New-enquiry reply (text first) | 3 | Phone number events, web form | Level 3 for first reply |
| 8 | Price-rise assistant | 7 | Revenue history | Level 2, on request |
| Later | Voice, via a partner | 3 | Integration, not a build | n/a |

The MVP is modules 1, 2, 3 and 5. Module 4 is added the moment a booking system with cancellation events is connected.

## MVP specification

**Target user:** owner of a 2 to 5 groomer salon or a 1 to 3 van mobile business on Square Appointments, MoeGo or Gingr, with at least five open slots a week.

**Daily loop:**

1. 06:00 Pull appointments, clients, pets and last-visit dates.
2. Compute, per pet, days since last groom against an expected interval. Default interval from coat type (for example 4 to 6 weeks for doodles and other continuously growing coats, 8 to 12 for short coats; see [cadence by coat type](../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md)), overridden by the pet's own history when three or more visits exist.
3. Read open slots for the next 14 days.
4. Select candidates: overdue by more than 20% of the interval, no future booking, marketing-text consent on file, not on a suppression list, not contacted in the last 21 days. Cap at the number of open slots times three.
5. Draft one message per client using pet name, usual groomer, usual day and two concrete slot offers.
6. 07:00 Text the owner: "6 clients are overdue and you have 9 open slots this week. Review the texts: [link]".
7. Owner approves all, edits or skips individually.
8. Just before each send, check again: consent, STOP, deceased pet, open complaint, slot still open. Send within permitted hours for the client's state, and never outside 10am-7pm Monday to Saturday or on a legal holiday. Handle replies: a yes to an offered slot becomes a booking (written through the API, or passed to the owner as a one-tap confirm when write access is missing); a question the agent cannot answer from the service menu goes to the owner; STOP is honoured and logged.
9. Record outcome in the ledger.

**Weekly loop:** Monday brief with dogs groomed, rebook rate at checkout, clients who crossed 1.5 times their interval, open slots next week, bookings the agent caused, and three suggested actions.

**Hard rules (not prompts; enforced in code):**

- No marketing text without recorded written consent; rebooking nudges to clients who have not opted in are skipped and listed for the owner to call. Summary only: detail and state differences in [TCPA and AI calls and texts](../risks-and-compliance/tcpa-and-ai-calls-texts.md).
- Quiet hours by client area code and state.
- Suppression: deceased pets, clients with an open complaint, anyone the owner has blocked, anyone who replied STOP (this covers every pet on that number). Checked at selection and again at the moment of sending.
- A reply that mentions a sick or injured pet gets a fixed message to call a vet or emergency vet now, and alerts the owner at once.
- Never quote a price that is not in the service menu. Matted, aggressive, senior and giant-breed cases are handed to the owner.
- Never discount unless the owner has set an offer.
- Daily send cap and monthly spend cap that stop, not bill.
- The agent identifies itself as the shop's assistant if asked, and where state law requires disclosure ([AI disclosure laws by state](../risks-and-compliance/ai-disclosure-laws-by-state.md)).

**Out of scope for the MVP:** voice calls, payments and deposits, social posting, ad management, booking by clicking through the vendor's screens (not dependable yet), and any message to a full list.

## The attribution rule

A booking counts as caused by the agent only if all three hold:

1. The agent sent that client a message in the previous 7 days.
2. The client had no future appointment when the message was sent.
3. The booking was made by reply, by the link in the message, or by a call logged to that client within 7 days.

Then apply a holdout: one in five eligible clients is not contacted, chosen at random. The agent's true effect is the booking rate of contacted clients minus the rate of the holdout. With 60 eligible clients a month the holdout is 12 people, which is too few for one shop to prove anything, so report shop-level numbers as "observed" and publish the pooled holdout result across all customers. Measurement method: [cost-and-roi measurement plan](../cost-and-roi/measurement-plan.md).

## Eight-week build plan

| Week | Deliverable | Exit test |
|---|---|---|
| 1 | CSV importer; Square connector (OAuth, read customers and bookings) | Five design partners' data loaded with pets, last visit, consent |
| 2 | Interval model and candidate selection; weekly brief | Owners agree with at least 8 of the 10 "most overdue" names shown |
| 3 | Message drafting with shop voice; approval screen | 80% of drafts approved without edits |
| 4 | SMS sending, registration, opt-out handling, quiet hours | Zero sends outside rules in a 500-message test |
| 5 | Reply handling with handoff | Fewer than 1 in 20 replies mishandled, judged by owners |
| 6 | Ledger, holdout, monthly statement | Every claimed booking traceable to a client and a message |
| 7 | MoeGo or Gingr connector (whichever partners use) | Same tests on the second system |
| 8 | Cancellation fill for connected calendars | Median time from cancellation to first outreach under 10 minutes |

A registration caveat for week 4: US carriers require business texting to be registered (A2P 10DLC), and approval can take days to weeks (unsourced estimate; timing varies). Start it in week 1.

## Success metrics for the pilot

| Metric | Target after 60 days | Why |
|---|---|---|
| Approval rate of drafts | 80%+ | Below this the owner stops opening the morning text |
| Days the owner acted on the morning text | 4 of 5 | The habit is the product |
| Reply rate to rebooking texts | 25%+ (unsourced estimate; rebooking texts to known clients do far better than promotions) | Message quality |
| Bookings per 100 messages, net of holdout | 8+ | Core effect |
| Attributed contribution per shop per month | At least 3 times the subscription price | Retention of the customer |
| Opt-outs per 100 messages | Under 2 | Harm check |
| Messages needing owner rescue | Under 5% | Trust |

Kill or change direction if net bookings per 100 messages stay under 4 after 60 days across ten shops, or if fewer than half the owners still open the morning text in week 8.

## What the owner sees (example)

Morning text, Tuesday 07:02:

> Paws & Co: 5 regulars are overdue and Thursday has 3 open slots. I drafted a text for each. Review: [link]. Last week I brought back 4 dogs ($320).

Approval screen, one card per client:

> **Bella (goldendoodle), Maria R.** Last groom 9 weeks ago; usually every 6. Usually sees Jen on Thursdays.
> Draft: "Hi Maria, it's Paws & Co. Bella's about three weeks past her usual groom and Jen has Thursday at 10 or 1:30 open. Want me to hold one? Any change in her health, or any bite, since last time? Reply STOP to opt out."
> [Send] [Edit] [Skip] [Never contact]

Dollar figures shown to the owner use ticket revenue; the internal value model uses contribution per dog. Both are in [revenue-impact.md](revenue-impact.md).

## How a groomer makes money with this

The MVP daily loop is a recipe an owner can run by hand or with a general assistant today.

1. **Monday, 15 minutes:** export client IDs, visit dates and next bookings (no names, phones or addresses); ask a $20 assistant to list everyone more than 20% past their usual interval with no future booking (prompt in [prompts-and-templates.md](prompts-and-templates.md)).
2. **Count open slots** for the next two weeks. Contact at most three overdue clients per open slot.
3. **Send personal texts with two specific times,** only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name "Any change in health, or any bite, since last time?" and "Reply STOP to opt out". Confirm only after the answer. Offer times, not discounts.
4. **Keep a tally** on paper: texted, replied, booked. After a month, bookings times your contribution per dog ($34 salon, $109 van, $70 home) is what the habit is worth. Ten recovered grooms a month is $340, $1,090 or $700.
5. **Automate the trigger** when the habit has proved itself: [rebooking reminder workflow](../no-code-workflows/rebooking-reminder.md).
