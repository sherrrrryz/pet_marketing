---
title: Trust-safe AI rollout playbook (audit, 30-day plan, client announcement, prompts)
domain: ai
type: pet-owner-trust-and-ai-acceptance
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, where-ai-helps-vs-hurts.md, disclosure-wording.md, humanizing-ai-touchpoints.md, complaint-recovery.md, metrics-and-revenue-impact.md, ../../adoption-roadmap/ai-policy-template.md, ../../adoption-roadmap/team-change-management.md, ../../risks-and-compliance/compliance-checklist.md, ../../ai-x-pet-grooming/ai-receptionist-and-phone/setup-playbook.md, ../../no-code-workflows/_overview.md, ../../../03-pet-marketing/price-increases-and-communication/, ../../../05-lead-conversion/general/front-desk-training-and-accountability/]
sourcing: mixed
last_updated: 2026-12-24
---

# Trust-safe AI rollout playbook

This is the step-by-step file. It assumes you have picked, or are about to pick, tools from elsewhere in the domain ([ai-receptionist-and-phone](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md), [ai-lead-capture-chat-and-dm](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md), [tools-landscape](../../tools-landscape/_overview.md)) and covers only the trust layer: what to check, what to tell clients, and in what order to switch things on.

Time required: about 6 hours over 30 days, then 20-30 minutes a week.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 0: the one-hour trust audit

List every place a client meets something automated today. Most shops find 8 to 15. Score each row.

| Touchpoint | Automated or AI? | Says so? (Y/N) | Human reachable in 1 step? (Y/N) | Zone (green / yellow / red per [where-ai-helps-vs-hurts](where-ai-helps-vs-hurts.md)) | Suppression list applied? | Fix |
|---|---|---|---|---|---|---|
| Phone after hours | | | | | | |
| Phone overflow | | | | | | |
| Missed-call text | | | | | | |
| Website chat | | | | | | |
| Instagram / Facebook DM | | | | | | |
| Booking confirmations and reminders | | | | | | |
| Rebooking nudges | | | | | | |
| Winback campaign | | | | | | |
| Review requests | | | | | | |
| Review replies | | | | | | |
| Report cards | | | | | | |
| Newsletter and social captions | | | | | | |
| Website and social images | | | | | | |
| Quotes | | | | | | |

Pass marks: every AI row says so; every row has a one-step human route; nothing sits in red; every outbound row respects the suppression list. Fix reds first, then missing exits, then missing disclosures.

Audit prompt, if you would rather have an assistant interview you:

```
Act as a client-trust auditor for a small dog grooming business. Interview
me one question at a time about every way a client can contact us or hear
from us (phone, text, chat, DMs, email, reviews, report cards, images).
For each, ask: is it automated or AI, does it say so, can the client reach
a person in one step, and could it reach a client whose pet was injured or
has died. Then give me a table of touchpoints with a risk rating
(low/medium/high) and the single most important fix for each. Do not
suggest new tools; only fix what I have.
```

## Step 1 (days 1-3): data hygiene before any bot

1. Create three tags in your grooming software: `human-only` and `incident-open` on the client, `pet-deceased` on the pet, so other pets in the home still get reminders.
2. Go through the last 12 months of notes and tag accordingly. For a 400-client salon this is about an hour.
3. Exclude all three tags from every automated send and, if your phone agent supports number-based routing, send `human-only` numbers straight to a person or voicemail.
4. Write down who is the named human in every script (usually the owner) and the callback windows the AI may promise.
5. Staff rule: any time a client mentions a pet's death, an injury or "don't have that thing call me", the tag is added before the end of the day.

## Step 2 (days 4-7): scripts and tests

1. Paste the disclosure and complaint rule blocks from [disclosure-wording.md](disclosure-wording.md) and [complaint-recovery.md](complaint-recovery.md) into each agent.
2. Run the 8-line test table in disclosure-wording.md against each agent. Have someone outside the business run it too: a friend will say things you would not.
3. Fix and retest until every line passes twice.
4. Run the compliance items (consent for texts, recording notices) in [compliance-checklist.md](../../risks-and-compliance/compliance-checklist.md).

## Step 3 (days 8-14): soft launch on the lowest-risk slice

Switch on only: after-hours calls and missed-call text-back. These callers previously got nothing, so there is no one to disappoint. Both must say "If your pet is hurt or ill, go to a vet now" before anything else.

Daily for the first week, 10 minutes:
- Read or listen to every conversation.
- Note hang-ups in the first 10 seconds, "human" requests, and anything the bot said that was untrue.
- Call back every handoff the same day; anything about a hurt or ill pet at once.

Go / no-go to proceed, measured at day 14:

| Check | Go | Stop and fix |
|---|---|---|
| Early hang-ups (under 10 sec) on bot-answered calls | Under 25% | Over 35% |
| Handoff requests fulfilled with a same-day callback | 100% | Any missed |
| Untrue statements (prices, services, health) | 0 | Any |
| Complaints about the bot | 0-1, recovered | 2 or more |

The 25% line is set from a 2025 Answering Service Care report, which measured about 4% abandonment for humans and projected, without showing how, nearly 25% for disclosed AI ([source](https://answeringservicecare.com/insights/robots-reveal-yourself-the-ai-call-report/)); it is a vendor figure, so treat it as a rough ceiling and aim lower.

## Step 4 (days 15-21): tell your clients

Announce it yourself before regulars discover it. Being found out costs more trust than disclosing ([Schilke and Reimann, 2025](https://news.arizona.edu/news/disclosing-ai-use-can-backfire-research-shows)), and an announcement lets you frame the reason: the groomers stay with the dogs.

**Email to existing clients** (too long for a text):

```
Subject: A small change to how we answer the phone

Hi [First name],

Quick note from me. When Sam, Priya and I are grooming, the phone goes to
voicemail, and too many of you have told me you couldn't get through.

Starting Monday, if none of us can pick up, an AI assistant will answer.
It will tell you it's an AI [and that the call is recorded]. It can book, move or cancel [Pet]'s
appointment on the spot. It can't and won't give opinions about your dog's
health or coat. That stays with us. If [Pet] is ever hurt or unwell, please
call your vet first, don't wait for us.

Three promises:
1. If we're free, a person answers. The assistant is the backup.
2. Say "Dana" or "a person" at any time and I'll call you back the same day.
3. If you'd rather never get the assistant, reply NO AI and your number
   will always come through to us or to voicemail.

I also answer the phone myself every day from 12 to 1.

Thanks for trusting us with [Pet].
Dana, [SALON]
[POSTAL ADDRESS] | [UNSUBSCRIBE LINK]
```

**Counter sign / Google Business Profile post (short):**

```
Hands on dogs, not on the phone. When we can't pick up, our AI assistant
can book you in, and it'll always offer you a real person. Dana answers
personally 12-1 daily.
```

**Website line near the chat widget and gallery:**

```
Our chat assistant is AI and says so. Every dog photo on this site is a
real dog we groomed.
```

Expect a few "NO AI" replies. In a 400-client base, 10 to 30 would be unsurprising (unsourced estimate). Tag them and move on: they have told you how to keep them.

## Step 5 (days 22-30): widen carefully

Add one touchpoint at a time, a week apart, in this order:

1. Daytime overflow calls (after 4 rings).
2. Website chat.
3. DM auto-reply.
4. Rebooking nudges using pet name and interval, to clients who agreed to marketing texts and have not opted out ([ai-rebooking-and-winback](../ai-rebooking-and-winback/_overview.md)).
5. AI-drafted, owner-posted review replies.
6. Dictated report cards.

Do not add: AI replies to complaints, AI-generated groom photos, bot health answers, auto-posted replies to low-star reviews.

## Step 6: weekly and quarterly routine

**Weekly (20-30 min):**
- Transcript sweep for silent failures ([complaint-recovery.md](complaint-recovery.md)).
- Clear and verify the callback list.
- Update tags.
- Record the five numbers in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).

**Quarterly (1 hour):**
- Rerun the trust audit table and the disclosure test table.
- Ask 10 clients at pickup: "Have you had our AI assistant on the phone? How was it?" Write down the exact words.
- Check [ai-disclosure-laws-by-state.md](../../risks-and-compliance/ai-disclosure-laws-by-state.md) for changes in your state.

Transcript-sweep prompt (remove phone numbers and surnames before pasting transcripts into a general assistant; see [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md)):

```
Below are this week's transcripts from a grooming salon's AI phone/chat
assistant. For each conversation give one line: outcome (booked / info
only / handed off / abandoned), whether the AI disclosed itself in its
first message, whether the client asked for a person and what happened
next, and any statement by the AI about price, policy, or a pet's health
that I should verify. At the very top, list any hurt, ill or dead pet or bite, and
whether the AI said to call a vet now before anything else. Then list the 3 conversations I should personally
follow up on first, with the reason. Do not summarize conversations that
went fine.

TRANSCRIPTS:
[paste]
```

## One-page staff policy

Post it by the phone. A fuller AI policy template is in [adoption-roadmap/ai-policy-template](../../adoption-roadmap/ai-policy-template.md).

```
HOW WE USE AI WITH CLIENTS
1. A person answers when a person can. The assistant is the backup.
2. Our AI always says it is AI. We never pretend it's one of us.
3. Any client can ask for a person and gets a same-day callback.
4. AI never talks about a pet's health, an injury, a death or a complaint.
   Those go to [OWNER] immediately.
5. Photos of our work are real. No generated or altered grooms.
6. We read what goes out under our name: review replies, report cards,
   newsletters.
7. Client says "no AI"? Tag them human-only today.
8. Pet hurt or unwell? Vet care first, then call [OWNER] at once. Say
   nothing about fault or money. Tag the client incident-open today.
   Pet died? Tag that pet pet-deceased today.
9. If the AI gets something wrong, [OWNER] phones the client that day.
```

Staff will be asked "is that a robot on your phone?". The answer to teach:

```
"Yes, when we've all got dogs on the table. It can book you in, and if you'd
rather have one of us, just say so and Dana calls you back."
```

## What this costs and returns

For the 3-groomer, $35,000-a-month salon: 6 setup hours and about 25 minutes a week of owner time, roughly $400 in the first month and $75 a month after at $40 an hour (unsourced estimate). Daily approvals and callbacks come on top; [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md) counts them. The return is not new revenue; it is keeping the revenue the AI tools generate without eroding the base. The comparison in [where-ai-helps-vs-hurts.md](where-ai-helps-vs-hurts.md) puts a 2% annual loss of regulars at about $5,200 a year in sales, about $2,240 kept, for this salon.

## How a groomer makes money with this

- **Do the audit before buying anything.** Many shops already have automated touchpoints (reminders, review requests) that fail the exit or suppression test. Fixing those is free.
- **Soft-launch on after-hours only.** It is the lowest-risk start: those callers were getting voicemail. Missed-call economics are in [missed-call-economics](../../ai-x-pet-grooming/ai-receptionist-and-phone/missed-call-economics.md).
- **Send the announcement.** Framed as "groomers stay with the dogs", it doubles as a reminder to book, and the NO AI replies hand you a list of your most relationship-sensitive clients to treat personally.
- **Hold the go / no-go line.** Widening a bot that fails 35% of calls multiplies the damage. A week of fixing scripts is cheaper.
- **Keep the quarterly 10-client question.** It costs nothing, and the wording clients use tells you what to change in the greeting.
