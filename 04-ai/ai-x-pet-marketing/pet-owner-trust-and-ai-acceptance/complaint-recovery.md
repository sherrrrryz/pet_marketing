---
title: Recovering a client after an AI mistake (complaint recovery scripts and policy)
domain: ai
type: pet-owner-trust-and-ai-acceptance
angle: complaint-recovery
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, where-ai-helps-vs-hurts.md, mistakes-and-failure-modes.md, metrics-and-revenue-impact.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/cost-of-getting-it-wrong.md, ../../ai-x-marketing/ai-review-management/negative-review-handling.md, ../../ai-x-pet-grooming/ai-receptionist-and-phone/mistakes-and-failure-modes.md, ../../../01-marketing/customer-experience-service-recovery/service-recovery.md, ../../../01-marketing/customer-experience-service-recovery/complaint-handling.md, ../../../03-pet-marketing/client-experience-as-marketing/complaint-recovery.md, ../../../02-pet-grooming/insurance-liability/, ../../../02-pet-grooming/customer-service-experience/complaint-handling-and-redo-policy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Recovering a client after an AI mistake

General complaint handling for groomers is covered in [03-pet-marketing complaint-recovery](../../../03-pet-marketing/client-experience-as-marketing/complaint-recovery.md) and the service-recovery theory in [01-marketing service-recovery](../../../01-marketing/customer-experience-service-recovery/service-recovery.md). This file covers only what is different when the thing that went wrong was an AI: a bot booked the wrong slot, quoted the wrong price, sent a rebooking text about a dog that died, or stonewalled an upset caller.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why AI complaints are different

1. **The client blames the decision, not the error.** A person who misbooks made a mistake. A bot that misbooks raises "why am I talking to a machine at all?". The apology has to cover both.
2. **There is rarely a second chance.** Gartner found only 27% of customers would try a chatbot again after one negative experience ([Gartner, survey Feb-Mar 2026](https://www.gartner.com/en/newsroom/press-releases/2026-09-02-gartner-finds-only-27-percent-of-customers-would-try-a-chatbot-again-after-a-negative-experience); not verified: seen in a search result only). After a bot failure, assume that client is a human-only client from now on.
3. **Few complain.** In Answering Service Care's 2026 survey only 40% said they would ask for a transfer when AI could not resolve something serious, and 5% said they would complain ([source](https://answeringservicecare.com/insights/should-this-call-be-ai-or-human/)). You have to go looking for failures in the transcripts.
4. **Screenshots travel.** A bot's text is a ready-made post for the neighbourhood group. Speed matters more than with a verbal slip.
5. **You are responsible for what the bot said.** Do not tell a client "the AI isn't us". Whether a bot's quoted price or promise legally binds you depends on the facts and your state; the safe business posture is to honor small errors and ask a lawyer about large ones. See [hallucination-and-brand-risk](../../risks-and-compliance/hallucination-and-brand-risk.md).

## The seven AI failures you will actually see

| # | Failure | Typical cost if handled well | Severity |
|---|---|---|---|
| 1 | Wrong slot, double booking, or booking a service you do not offer | A reshuffle and a small credit | Low |
| 2 | Wrong price quoted (usually too low: matted coat, giant breed) | The price difference | Low-medium |
| 3 | Bot could not understand; caller gave up | A lost lead unless you call back | Medium |
| 4 | Bot refused or failed to hand off to a person | An angry regular | Medium-high |
| 5 | Automated message to the wrong person or at the wrong time (rebook nudge after a complaint, 6 am text) | Embarrassment | Medium |
| 6 | **Automated message about a deceased pet** | Possibly the client's other pets and a public post | High |
| 7 | **Bot gave a health opinion or mishandled an injury report** | Client, reputation, possible claim | High |

## Recovery protocol: OWN-IT

A person does every step. No part of the recovery is automated.

**If a pet may be hurt or ill, this order comes first:** tell the client to go to a vet or emergency clinic now, then call your insurer the same day. Offer no money, credit or view on fault until the insurer agrees.

| Step | Action | Time limit |
|---|---|---|
| **O**wner contact | The owner or manager phones the client. Not a text, not the bot, not the staff member the client has never met | Same business day; within 1 hour for severity High |
| **W**hat happened, plainly | Say that it was the automated system, and that using it was your decision | First 20 seconds |
| **N**o excuses | No "the AI is still learning", no vendor blame, no "technically you said Thursday" | Whole call |
| **I**mmediate fix | Ask first if the pet is hurt or unwell (if so, vet now). Then fix the practical problem on the call: honor the quote, find the slot, cancel the messages | On the call |
| **T**oken that fits | A make-good scaled to severity (table below) | On the call |
| **+ Tag** | Mark the client "human only": no bot calls, no automated marketing, personal confirmations. Log the failure and change the prompt or rule that caused it | Same day |

### Make-good scale

Amounts are suggestions (unsourced estimates). Compare each to a client worth roughly $650 a year at a $75 ticket every six weeks.

| Severity | Make-good | Approx. cost |
|---|---|---|
| Low (misbooking, short wait) | Sincere call; free add-on (teeth, nail grind, blueberry facial) | $5-15 |
| Low-medium (wrong price) | Honor the bot's quote this visit; explain the usual price for next time | The difference, often $15-40 |
| Medium (lost caller, failed handoff, mistimed message) | Owner call; priority slot; $10-20 credit | $10-20 |
| High (deceased pet message) | Owner call; handwritten card; nothing promotional; all automation off for that household | $5 and ten minutes |
| High (health or injury mishandled) | Owner call at once, vet first; no token or refund yet; follow your incident procedure; contact your insurer before discussing fault or vet bills ([insurance-liability](../../../02-pet-grooming/insurance-liability/)) | Varies |

## Scripts

**1. Wrong price quoted by the bot**

```
Hi Jen, it's Dana, the owner at Paws & Bubbles. I'm calling because our
automated assistant quoted you $65 for Milo, and for a doodle his size the
price is normally $95. That's our system's mistake, not yours, so today is
$65 as quoted. I wanted you to hear the regular price from me rather than
at the till next time. Does that work for you?
```

**2. Bot would not transfer an upset regular**

```
Hi Mark, it's Dana. I listened to your call from this morning and I'm sorry.
You asked for a person three times and our automated assistant kept you in
a loop. I put that system in so calls don't go to voicemail while we're
grooming, and today it did the opposite of help. I've set your number to
come straight to me from now on. What were you calling about? Let's sort
it out now.
```

**3. Rebooking text sent after the pet died**

Phone first. If no answer, voicemail plus a handwritten card posted the same day.

```
Hi Susan, it's Dana from Paws & Bubbles. I've just seen that our automated
reminder went out about Bella yesterday. I am so sorry. That should never
have reached you, and I've switched off every automatic message to you.
We loved having Bella here. Sam still talks about how she'd lean on the
table for ear rubs. I'm thinking of you. There's no need to call back.
```

Do not mention other pets, offers or rebooking. Use a real memory or none.

**4. Bot gave a health opinion**

```
Hi Jen, it's Dana. I read the chat where our automated assistant told you
Milo's rash was "probably just dry skin". It should never have said that.
It can't see him and it isn't a vet, and neither am I. Please call your vet
today, or an emergency clinic if he seems unwell or it is spreading. I'll
text you Sam's notes from his last groom now so you can show them.
```

**5. Public review that names the bot** ("Got a robot, hung up, went elsewhere")

Owner-written, posted within a day:

```
Hi [Name], Dana here, the owner. You're right, and I'm sorry. I use an
automated assistant so calls don't go to voicemail while our groomers have
dogs on the table, but it should have offered you a person straight away
and it didn't. I've changed that today. I'd like to make it right: my
direct line is [number] and I answer it myself between 12 and 1.
```

No defensiveness, no feature list, no "we value your feedback". AI may draft; the owner edits and posts. See [negative-review-handling](../../ai-x-marketing/ai-review-management/negative-review-handling.md).

**6. Client simply says "I hate talking to that thing"**

```
Fair enough, plenty of people do. I'll mark your number so it rings through
to us, and if we can't pick up you'll get voicemail and a call back from me,
not the assistant.
```

Then do it. A "human only" flag is the cheapest retention tool in this folder.

## What the bot itself may say when things go wrong

The agent's only jobs in a complaint are: acknowledge, collect, promise a human, stop.

```
COMPLAINT AND INCIDENT RULES
If the client reports a problem with a past visit, an injury, an illness,
a death, a billing dispute, or says they are unhappy:
1. Say: "I'm sorry to hear that. I'm an AI assistant, so I'm going to get
   this straight to [OWNER] rather than try to handle it myself."
   If the pet may be hurt or ill now, say next: "Please call your vet or the
   nearest emergency clinic now. Don't wait for our call."
2. Ask only: name, best phone number, pet's name, one sentence on what
   happened.
3. Say: "[OWNER] will call you [WINDOW]." Use only the approved windows.
4. Do not apologize for specific facts, explain policy, offer refunds or
   credits, speculate about causes, suggest treatments, or try to rebook.
5. Send the summary to [OWNER] marked URGENT.
```

A bot that says "I'm so sorry we cut Milo" has made an admission you have not investigated; one that says "our policy is no refunds" has started an argument. Neither is its job.

## Finding the complaints nobody made

Weekly, 20 minutes:

1. Pull every bot call under 15 seconds and every chat with one client message and no booking. These are the silent hang-ups.
2. Search transcripts for: person, human, real, robot, ridiculous, forget it, never mind, hello?, cut, hurt, vet, died, passed, refund.
3. Hurt, cut, vet, died: these should have alerted you the same minute, so if you find one here, phone now (vet care first) and do not send the text below. For anyone else in the list who has not opted out, the owner sends one text:

```
Hi, it's Dana, the owner at Paws & Bubbles. I saw you tried to reach us
on Tuesday and I don't think our automated assistant helped. If your pet is
hurt or unwell, please call your vet now, don't wait for us. Otherwise, can
I call you, or is there something I can sort out by text?
```

4. Log each case in a simple sheet: date, failure type (1-7 above), fix made to the prompt or rules. Three of the same type means a setting is wrong, not that clients are difficult.

A prompt to speed up step 2 is in [prompts in the playbook](playbook.md).

## When to switch the AI off

- Two severity-High failures in 90 days from the same touchpoint: turn that touchpoint off until the cause is fixed and tested.
- More than about 1 in 10 bot conversations ending in a failed handoff or a "human" keyword with no resolution: narrow the bot to after-hours only.
- A vendor that will not give you transcripts or recordings: you cannot run this file's process; change vendor. See [vendor-evaluation-checklist](../../tools-landscape/vendor-evaluation-checklist.md).

## Worked example

A solo mobile groomer ($110 a groom, 6 dogs a day) runs an AI text assistant. In one quarter it produces 4 failures: two misquotes, one failed handoff, one deceased-pet nudge.

- Without recovery: assume all four households leave (the Gartner 27% figure suggests most would at least avoid the bot). At about 8 visits a year each, that is 4 x 8 x $110 = $3,520 a year in lost sales, about $3,000 after van costs, plus one angry local post.
- With OWN-IT: two misquotes honored ($30 each, $60), one $20 credit, one card. Cost about $85 and an hour of calls. If three of four stay, sales kept are 3 x $880 = $2,640 a year, about $2,250 after van costs.
- Return on the hour of calls: roughly $2,150 a year, before paying yourself. Retention assumptions are unsourced; the asymmetry is the point.

Decide the remedy with the [complaint handling and redo policy](../../../02-pet-grooming/customer-service-experience/complaint-handling-and-redo-policy.md).

## How a groomer makes money with this

- **Add a "human only" and an "incident" tag to client records, and a "deceased" tag to the pet's record, today** and exclude all three from every automation. Preventing failure 6 is worth more than recovering from it.
- **Do the weekly 20-minute transcript sweep.** Every silent hang-up you call back is a lead a competitor would otherwise get; rescuing two new clients a month at about $650 a year each is $1,300 in annual sales, about $560 kept in a commission salon, per month of sweeping (unsourced estimate).
- **Honor small bot misquotes without argument.** $30 once is cheap against a multi-year client and a review that says "they made it right".
- **Phone, do not text, after any AI failure.** The complaint is about not reaching a person; the fix is reaching a person.
- **Feed every failure back into the prompt the same day.** The failures are free testing; unfixed, they repeat weekly.
