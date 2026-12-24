---
title: Monthly chat and DM transcript review with AI
domain: ai
type: ai-lead-capture-chat-and-dm
angle: chat-transcript-mining
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - metrics-and-benchmarks.md
  - knowledge-base-and-prompts.md
  - demand-capture-when-fully-booked.md
  - ../../risks-and-compliance/privacy-and-client-data.md
  - ../ai-marketing-analytics-and-reporting/call-tracking-and-conversation-intelligence.md
  - ../ai-market-research/customer-interview-and-survey-analysis.md
  - ../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/price-increase-modeling.md
  - ../../../05-lead-conversion/general/lead-tracking-crm-pipeline/reason-codes-and-dispositions.md
sourcing: mixed
last_updated: 2026-12-24
---

# Monthly chat and DM transcript review with AI

Every inquiry tells you what people want, what they will pay and what your website failed to say. The weekly check in [metrics-and-benchmarks.md](metrics-and-benchmarks.md) looks for bot errors. This monthly review looks for money: price signals, missing answers, reasons leads disappear, and things to post. It takes about an hour (unsourced estimate).

You need roughly 30 conversations for a pattern to mean anything (unsourced rule of thumb). With fewer, combine two or three months.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1: collect (15 minutes)

Pull new-client conversations from the month: texts, Instagram and Facebook DMs, web chat, email inquiries. Many chat tools have an export; check yours. If there is none, copy and paste each thread into one document. Skip threads from existing clients about pickup times.

Give each conversation an ID and one line of facts you already know:

```
[C014] channel: Instagram | new client | after hours: yes | first reply: 6 h
outcome: booked / not booked / waitlisted / declined / unknown
CUSTOMER: ...
US: ...
```

Fill in the outcome yourself from your calendar. The AI cannot know who booked, and it will guess if you let it.

## Step 2: remove personal data (10 minutes)

Do this **before** anything is pasted into an AI tool. Asking a chatbot to remove names means it has already received them.

| Remove | Replace with |
|---|---|
| Customer names, handles, emails, phone numbers | CUSTOMER |
| Street addresses, gate and door codes | ADDRESS (keep the ZIP code if you are mobile) |
| Dog's name | DOG |
| Staff names | GROOMER A, GROOMER B |
| Card details, photos, vaccine records | Delete |
| Health details about the owner | Delete |

Keep breed, weight, coat, last groom, service, price quoted and wording. That is where the value is.

Practical method in Google Docs, which can match patterns when **Use regular expressions** is ticked in Find and replace (menu wording from model knowledge):

```
Phone numbers:  \(?\d{3}\)?[-. ]?\d{3}[-. ]?\d{4}
Emails:         [\w.+-]+@[\w-]+\.[\w.]+
Handles:        @[\w.]+
```

Run emails before handles. Then read through once by eye, because patterns miss names, addresses and "it's the blue house, code 4471". Keep the ID-to-client key in a separate file that never leaves your computer.

Use an account with model training switched off, and do not rate the answers with thumbs up or down on that chat. Settings for each tool are in [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).

## Step 3: code each conversation

Start with a table, not a summary. A summary sounds convincing and cannot be checked.

```
You are analyzing inquiries to a dog grooming business. Each conversation
has an ID like [C014]. Use only what is written. Do not guess.

Make a table with one row per conversation and these columns:
ID | breed and size | service asked for | first question asked |
price quoted (exact words) | reaction to price (accepted / objected /
went quiet / no price given) | question we did not answer well |
last thing said and by whom | outcome (copy from the header) |
likely reason not booked, using ONE code from the list |
short quote that supports the code

Codes: L1 no two-way exchange; L2 went quiet after a price; L3 said price
too high; L4 no suitable time; L5 said they booked elsewhere; L9 unknown;
L10 trust or safety worry; N1 not now; N2 joined waitlist;
F not a fit (service, area, size, policy); B booked.

Above the table, list the ID of any conversation about a hurt, ill or dead pet or
a bite, so I can check it was handled. If there is no supporting quote, use L9. At the end, state how many
conversations you received and how many rows you made.

[PASTE CLEANED CONVERSATIONS]
```

The codes match the shared list in [reason-codes-and-dispositions](../../../05-lead-conversion/general/lead-tracking-crm-pipeline/reason-codes-and-dispositions.md), so your chat, phone and booking records can be compared.

**Check it.** Row count must equal conversation count. Then read six conversations yourself and compare. If two or more codes are wrong, fix the instructions and run it again. Paste 15 to 20 conversations at a time if the tool starts skipping some.

Paste the table into a spreadsheet and do the counting there, or ask the assistant to compute with code and show the row IDs behind each number.

## Step 4: ask four questions of the table

**Pricing signals**

```
From the table only: group conversations by size and coat type. For each
group give the number quoted, booked, objected to price, and went quiet
after the price, with IDs. Mark any group with fewer than 8 quotes "too
few to judge". Do not recommend prices.
```

How to read the result:

| Pattern | Likely meaning | Test |
|---|---|---|
| Nearly everyone quoted books, and you are booked weeks out | Price is probably low | Quote new clients 10% more for six weeks |
| One group goes quiet, others do not | That range is too wide, too high or badly explained | Explain what is included before cutting the price |
| Quiet after price across all groups | Presentation, slow replies or no times offered | Ask about bites, health, age and vaccines, then put two times next to the price once a person has read the answers |
| People say "too much" and then book | Normal | Nothing |

Going quiet is not proof of a price problem. People also message three groomers and stop when one replies.

**FAQ gaps**

```
List every customer question we answered late, vaguely or not at all. Merge
duplicates. For each: count, IDs, and one line I should add to my fact
sheet, with [OWNER TO FILL IN] where you do not know the answer.
```

**Lost-lead reasons**

```
Count the reason codes for conversations not booked. Give the three largest
with IDs and two short quotes each. Separate reasons we control (slow
reply, no time offered, unanswered question) from reasons we do not.
```

**Content ideas**

```
Pick the 8 questions asked most often. Skip any about a hurt or ill pet, a rash, a smell
or a tight mat: those go to a vet. For each, write: a Reel hook under
10 words, a two-sentence caption that answers the question using only the
fact sheet below, and a heading for my website FAQ. Do not quote or
describe any real customer or dog.
[PASTE FACT SHEET]
```

## Step 5: turn it into three decisions

Limit yourself to one fact-sheet fix, one offer or price test, and one piece of content. Write them down with a date.

```
INQUIRY REVIEW: [MONTH]
New-client conversations: __   Booked: __ ( __ %)
Median first reply: __   After hours: __ %
Top 3 reasons not booked: 1. ____ ( __ ) 2. ____ ( __ ) 3. ____ ( __ )
Turned away, no time available: __
Price: quoted __  accepted __  objected __  quiet __
Added to fact sheet: ______
Testing this month: ______   Check on: [DATE]
Posting: ______
Last month's test: worked / did not / too early
```

The "turned away" line feeds the price-increase case in [demand-capture-when-fully-booked.md](demand-capture-when-fully-booked.md).

## Worked example (hypothetical numbers)

A two-groomer salon reviews 60 new-client conversations. 20 booked, 40 did not.

| Reason not booked | Count |
|---|---|
| Went quiet after a price | 14 |
| No suitable time | 9 |
| No two-way exchange | 6 |
| Not a fit | 5 |
| Said price too high | 3 |
| Unknown | 3 |

The owner expected price to be the main problem. Only three people said so. Reading the 14 quiet threads, she finds that in 10 of them the reply was a price with no date. She changes the script to a range, the safety questions (bites, health, age, vaccines), then two openings once she has read the answers.

If 3 of those 14 book next month instead, that is 3 × $80 = $240 in first visits. Using the $368 12-month figure from [revenue-impact.md](revenue-impact.md), it is about $1,104 in revenue over the following year, about $460 of it kept at a 42% margin, from one sentence. If nothing changes after two months, the cause was something else, and she tests again.

## Mistakes to avoid

- **Letting the AI count from memory.** Ask for IDs, or count in a spreadsheet.
- **Acting on three conversations.** Loud is not the same as common.
- **Mixing in existing clients.** They ask different questions and hide the new-lead pattern.
- **Asking "what should I charge?"** The transcripts show reactions to prices you quoted, not demand at prices you never tried. Use [price-increase-modeling](../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/price-increase-modeling.md).
- **Posting a customer's words** without permission, even with the name removed. A dog and a neighborhood can identify someone.
- **Keeping cleaned files forever.** Delete them once the scorecard is written.

For recorded calls, use the same coding prompt on the call transcript; tools and recording rules are in [call-tracking-and-conversation-intelligence](../ai-marketing-analytics-and-reporting/call-tracking-and-conversation-intelligence.md).

## How a groomer makes money with this

1. Book one hour on the first Monday of the month and run steps 1 to 5 on last month's inquiries.
2. Fix the largest reason you control first. "Price given, no time offered" can be fixed the same day; ask about bites, health, age and vaccines before the time.
3. Add every unanswered question to the fact sheet and the website, so the next person does not have to ask.
4. Track acceptance of quotes by dog type. A group that nearly always says yes, while you are booked weeks out, is your first price increase.
5. Compare the scorecards after three months. If the booking rate has not moved, look at reply speed and open slots before changing the wording again.
