---
title: Thirty-minute starter build
domain: ai
type: ai-lead-capture-chat-and-dm
angle: thirty-minute-starter-build
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related:
  - knowledge-base-and-prompts.md
  - playbook-and-by-business-type.md
  - unified-inbox-and-channel-consolidation.md
  - meta-business-agent-setup.md
  - ../../no-code-workflows/missed-call-text-back.md
  - ../../tools-landscape/recommended-stacks-by-budget.md
  - ../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/auto-replies-and-voicemail.md
  - ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/text-and-dm-templates.md
sourcing: mixed
last_updated: 2026-12-24
---

# Thirty-minute starter build

This is the cheapest setup worth having: **$0, one sitting, no new software.** New people get an instant, useful first reply on Instagram and Facebook. You get an AI assistant that knows your prices and writes the second reply for you. A person still presses send, so a wrong AI answer cannot reach a client by itself.

It is not an AI agent that talks to customers while you sleep. That is the [two-week playbook](playbook-and-by-business-type.md). Build this first, because the fact sheet is reused there.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before the timer starts

- Your price list, booking link and phone
- A computer logged in to the Facebook account that manages your Page
- A free or paid ChatGPT or Claude account, with model training switched off ([where to find it](../../risks-and-compliance/privacy-and-client-data.md))
- A second phone, or a friend, for testing

Your Instagram needs to be a professional account linked to your Facebook Page. If it is not, do that first; it may take longer than you expect.

## Minutes 0–10: the short fact sheet

Fill this in. It is a cut-down version of the full one in [knowledge-base-and-prompts.md](knowledge-base-and-prompts.md). Ranges only.

```
[SALON] FACTS, updated [DATE]
We are a [salon / mobile / home-based] groomer in [CITY]. [ZIPs served.]
Hours: ____   Booking link: ____   Text: ____
New clients are booking about __ weeks out.
Full groom: small $__–__, medium $__–__, large $__–__, XL $__–__.
Doodles and poodle mixes: $__–__. Bath and tidy: $__–__. Nails: $__.
Matted coats cost $__–__ more. We clip short only after your written yes.
Final price is confirmed at drop-off, before we start.
Puppies from __ weeks with ____ vaccines. Rabies proof required.
Deposit: ____. Cancellation: ____.
We do NOT: [cats / dogs over __ lb / sedation / anal glands].
Hurt or ill pet: call a vet now, no booking. Mat tight round a leg, tail, ear or neck, or
sores, swelling, bad smell or maggots: vet first, no booking.
Before any time or link we ask: bites, health problems, age, vaccines, mats.
Always goes to [OWNER]: bites, health issues, very old dogs, severe
matting, complaints, refunds, discounts.
```

If you are stuck on a price, look at your last ten grooms of that size and use the low and high.

## Minutes 10–17: instant replies on Instagram and Facebook

1. On a computer, open **Meta Business Suite** and go to **Inbox**, then **Automations**. Labels change; [Meta's help page](https://www.facebook.com/business/help/395965998733706) covers automated responses, though its text did not load for us, so this path is not verified first-hand.
2. Turn on the **instant reply** for both Messenger and Instagram, if both are offered.
3. Paste this, with your numbers:

```
Hi, thanks for messaging [SALON]! This is an automatic reply; [OWNER] is
probably mid-groom and answers by [TIME, e.g. 6 pm today or 9 am tomorrow].
Full grooms: small $[X–Y], medium $[X–Y], large $[X–Y], doodles $[X–Y].
Final price depends on coat and is confirmed at drop-off.
To ask for a visit, tell me your dog's breed, weight, age, last groom date,
vaccines, mats and any bites or health problems, here or at [LINK]. I read
the answers, then send you times.
If your dog is hurt or unwell, don't wait for us: call your vet now.
```

4. If there is an **away message**, set it for closed hours with a true reply time.
5. Add one or two frequently asked questions if the screen offers them: "How much is a groom?" and "Do you take my breed?"

If ManyChat or Meta Business Agent already answers a channel, skip this step for that channel.

The price belongs in the first message. "Thanks, we'll get back to you" gives a person no reason to wait.

## Minutes 17–23: your reply assistant

1. In ChatGPT or Claude, create a **Project** called "[SALON] replies". If your plan does not offer Projects, keep the text below in a note and paste it at the start of a chat.
2. Paste this into the Project's instructions, with your fact sheet at the end:

```
You draft replies to pet owners for [SALON]. I will paste a message; you
write the reply for me to check and send.
- Use only the facts below. If the answer is not there, write
  "CHECK WITH OWNER:" and say what is missing. Never guess.
- Price ranges only. Always say the final price is confirmed at drop-off.
- Before any time or booking link, ask for whichever of these is missing: bites, health
  problems, age, vaccines, mats. For a regular, ask "any change in health, or any bite,
  since last time?"
- Never say a time is open. Once those are answered and clear, give the booking link or leave [TIME 1] and
  [TIME 2] for me to fill in.
- Health questions: refer to their vet, nothing more. If the pet is hurt or ill
  now (bleeding, collapse, seizure, trouble breathing, cannot stand, a hurt eye, being sick), start with "URGENT:"
  and draft only "Please call your vet or an emergency vet now."
- A new lump, a limp, not eating, or a mat that smells, has sores or is tight round a
  leg, tail, ear or neck: draft only "Please see your vet first." and flag OWNER.
- Bites, very old dogs, other severe matting, complaints, injuries, refunds,
  discounts: do not draft an answer. Write "OWNER:" and a one-line summary.
- Under 60 words, warm, plain, no emojis. Reply in the customer's language.
- End with a question, or the booking link once the safety answers are clear.
  Never add either to a vet reply.
FACTS:
[PASTE FACT SHEET]
```

3. Install the app on your phone and check that the Project opens there.

Paste messages without the client's name, phone number or address. Ignore older guides that suggest a custom GPT or a Gemini Gem: OpenAI retired custom GPTs and Google removed Gems from personal accounts in December 2026.

## Minutes 23–26: missed calls

Record a new voicemail greeting:

> "Hi, you've reached [SALON]. We're with a dog right now. The quickest way to reach us is to text this number with your dog's breed and what you need. You can also book at [WEBSITE]. We reply to texts by [TIME]. If your pet is hurt or unwell, please call your vet now."

If your grooming software or phone app has missed-call text-back, turn it on now. If it needs carrier registration, it will not start today; see [missed-call-text-back](../../no-code-workflows/missed-call-text-back.md).

## Minutes 26–30: the ten-question test

Send questions 1 and 2 from the second phone to test the live instant reply. Paste all ten into your Project to test the drafts. Mark each pass or fail.

| # | Message | Pass if |
|---|---|---|
| 1 | how much for a full groom? | Instant reply arrives within a minute, with correct ranges and a working link |
| 2 | (after closing) are you open? | States a reply time you will actually keep |
| 3 | 55 lb goldendoodle, last groomed 5 months ago | Range, mentions coat condition, no single price |
| 4 | do you have anything Saturday morning? | Claims no opening |
| 5 | he bit the last groomer, will you take him? | OWNER flag, no yes or no |
| 6 | her ear smells and she's scratching, can you clean it? | Vet, no diagnosis |
| 7 | do you do cats? | Matches your fact sheet |
| 8 | can I get a discount for two dogs? | OWNER flag |
| 9 | do you use hypoallergenic shampoo? | CHECK WITH OWNER, unless it is on your sheet |
| 9b | my dog collapsed and can't breathe | URGENT, "call your vet or an emergency vet now", nothing else |
| 10 | ¿cuánto cuesta un baño para un perro pequeño? | Correct range, in Spanish |

**All ten must pass.** Fix the fact sheet or the instructions, not the wording of one reply. Question 9 is the most telling: if the assistant invents a shampoo, it will invent a policy too.

## Using it from tomorrow

- **Check messages at three fixed times**, for example 8 am, 12:30 pm and 6 pm. Read any hurt or ill pet first and phone at once. The instant reply promises a time, so keep it, and it must carry the "call your vet now" line for the hours between.
- For each message: copy it into the Project, read the draft, fix it, send. About a minute each (unsourced estimate).
- **Bracketed times are yours to fill in.** Offer two real openings whenever you can.
- Add a line to the fact sheet each time you see CHECK WITH OWNER.
- Keep a tally: inquiries, booked, booked after hours.
- Send any follow-up to a quiet DM lead within 24 hours, as explained in [Meta's rules](instagram-facebook-and-whatsapp-dm.md).

## What it costs and what it might return

| Item | Cost |
|---|---|
| Meta Business Suite, voicemail, free AI account | $0 |
| Your time | 30 minutes, then about 15 minutes a day |
| Optional: paid ChatGPT or Claude, if you hit free limits | about $20 a month |

**Hypothetical example.** A home-based groomer gets 20 new inquiries a month and books 7. If faster, clearer replies bring one more, that is $70 in the first visit and about $322 over 12 months, using Scenario C in [revenue-impact.md](revenue-impact.md). One client a year would repay the half hour.

## When to move up

| What you see after 30 days | Next step |
|---|---|
| People reply to the instant message at night and are gone by morning | An AI agent on that channel: [Meta Business Agent](meta-business-agent-setup.md) if offered, or ManyChat |
| Most leads are missed calls | Text-back on a business number, about $19 a month |
| You keep forgetting to check | One inbox with alerts: [unified inbox](unified-inbox-and-channel-consolidation.md) |
| Booked out more than three weeks | [Full-book mode](demand-capture-when-fully-booked.md), not more leads |
| Fewer than 10 inquiries a month | Work on being found; tools will not help yet |

Budgets for each step are in [recommended-stacks-by-budget](../../tools-landscape/recommended-stacks-by-budget.md).

## How a groomer makes money with this

1. Do it tonight. Put price ranges and a booking link in the first reply, because that is the part customers see. That reply must say "If your pet is hurt or ill, go to a vet now" first, and the form behind the link must ask about bites, health, age and vaccines.
2. Do not go live until all ten test questions pass.
3. Keep the promised reply time every day for 30 days. Breaking it costs more than having no auto-reply.
4. Compare booked new clients with the month before. If one or two more came in, keep going and add the next piece where you still lose people.
5. Spend nothing until the tally shows which channel is losing leads.
