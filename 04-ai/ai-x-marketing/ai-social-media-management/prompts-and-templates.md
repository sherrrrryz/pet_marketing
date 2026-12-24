---
title: Prompts and templates for AI social media management
domain: ai
type: ai-social-media-management
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, content-calendar-system.md, batch-production-workflow.md, community-management.md, local-facebook-groups-and-nextdoor.md, ../../prompt-library/marketing-prompts.md, ../../prompt-library/fundamentals.md, ../generative-copywriting/_overview.md, ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/prompts-and-templates.md, ../../../03-pet-marketing/social-media-content/content-pillars-and-calendar.md, ../../../03-pet-marketing/social-media-content/before-after-content.md, ../../../06-skills/social-and-video/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Nine prompts that run the system in this folder. They work in any current general assistant (see [tools-landscape: general assistants](../../tools-landscape/general-assistants.md)). Text in [brackets] is yours to fill. The master collection for all marketing tasks is [prompt-library: marketing prompts](../../prompt-library/marketing-prompts.md); image and video prompts are in [ai-pet-photo-and-video-content](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/prompts-and-templates.md).

Set-up tip: put Prompt 1's output and your fact sheet into a saved project or custom assistant once. Every later prompt then starts with "Using the voice card and fact sheet".

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Build the brand voice card (once, 20 minutes)

```
I own [business name], a [salon / mobile / home-based] dog grooming business in [town, state].
Below are 8 captions and 5 client text messages I wrote myself and like (client names and numbers removed).

Write a VOICE CARD of no more than 200 words that another writer could follow:
- 5 traits of how I write, each with a short example from my samples
- sentence length and punctuation habits
- words and phrases I use; words I never use
- how I talk about dogs vs. how I talk about owners
- emoji: which ones, how many per post, where
- 3 "do not" rules based on what is absent from my samples

Then write one test caption about a matted doodle in my voice so I can check it.

MY SAMPLES:
[paste]
```

If you have no samples you like, record yourself describing three dogs you groomed today as if telling a friend, transcribe it, and use that. Spoken samples produce a more natural voice than written ones.

## 2. Monthly calendar fill

```
Using the voice card and fact sheet.

Here is my weekly slot grid, my 4-week Trust rotation, and the log of what I posted
in the last 8 weeks (date, slot, angle, first line).
[paste all three]

Plan [month year]. Output a table with one row per post:
Date | Slot | Platforms | Angle | First line | Call to action

Rules:
- Fill only the Trust, Openings and one Offer row. Leave Transformation and Spotlight
  rows with Angle = "from this week's photos".
- No angle or first line that repeats or closely resembles anything in the log.
- Every Trust angle must include one detail specific to my shop or my town.
  If you cannot make it specific from the fact sheet, write "NEEDS DETAIL: <question>".
- Work in these dates: [holidays, closures, events, price change date].
- Rotate three calls to action: book link, text number, "send us a photo for a quote".
- No tips lists. No "Did you know".
```

## 3. Weekly caption batch

Use only dogs whose owner said yes in writing to posting.

```
Using the voice card and fact sheet. Write this week's posts.

For each row below I give: slot, dog's name, breed, three facts, and any photo notes.
[paste rows; attach photos if supported]

For each post return:
1. First line (under 12 words, no "Meet ...", no question)
2. Instagram caption, 40-90 words, then 3-5 hashtags: one or two town, one breed, one service
3. Facebook version: same without hashtags, with our phone number written out
4. Google Business Profile version: 2-3 sentences naming the service and neighbourhood once
5. Alt text for the image, one sentence, describing what is visible
6. One call to action

Rules:
- Use only the facts I gave and the fact sheet. Do not guess age, breed mix, health or temperament.
- Never comment on how the owner looked after the dog.
- No health claims. Describe what we did, not a medical result.
- No more than one exclamation mark per caption.
- If a fact seems missing, write [CHECK: ...] rather than inventing it.
```

Then: `Give me two more first lines for post 1. Make one of them a number.`

## 4. One post, five formats (repurposing)

```
Here is a caption that did well for us (reach [x], [y] saves, [z] DMs):
[paste]

Turn it into:
a) a 7-word on-screen hook and a 15-second Reel shot list using only footage a groomer
   can film on a phone during a normal groom
b) 3 story frames with text under 12 words each, the last with a "DM us" prompt
c) a Nextdoor business post in plain neighbour language, no hashtags, no emoji
d) a 60-word paragraph for our monthly client email
e) a saved reply for when someone asks this question in DMs, ending "If your pet is hurt
   or unwell, please call your vet now, don't wait for us."
Keep every fact identical to the original.
```

## 5. Openings post (Monday, 3 minutes)

```
Using the voice card and fact sheet. Write a same-week openings post.

Open slots: [Wed 10:00 with Dana, small dogs under 25 lb; Fri 1:30 with Luis, any size]
How to claim: [text 555-0100]

Return: a story text (under 20 words), a Facebook post (under 50 words), and a Google
Business Profile post (under 40 words). State the slots exactly as given. No discount.
No "hurry". Say they are first come, first served, and that new clients answer a few
questions (bites, health, age, vaccines) before we confirm a time.
```

Why no discount: a gap-fill post that always carries a discount teaches clients to wait for one. Discount rules are in [03-pet-marketing grooming offers](../../../03-pet-marketing/grooming-offers/).

## 6. Trust post from a real question

```
A client asked: "[paste the real question or complaint, names removed]"

Using the voice card and fact sheet, write a post that answers it for everyone.
Structure: the question in the client's words; our honest answer in 3-4 short sentences;
what it means for their dog; what we do about it at our shop.
60-110 words. No blame, no jargon. If the honest answer includes a price or fee,
state it from the fact sheet. If the fact sheet does not cover it, or the question is
about a hurt or ill pet or an open complaint, stop and ask me.
```

Good inputs: "Why did you shave my doodle?", "Why is the price more than you quoted on the phone?", "Why do I need to book six weeks out?"

## 7. Comment and DM triage (weekly)

```
Below are this week's comments and DMs, copied from our inbox, with names replaced by initials.
[paste]

1. Sort each into: booking / logistics / compliment / care question / complaint /
   emergency / spam.
2. List any that appear to have had no reply.
3. For booking and care-question items with no reply, draft a reply under 60 words using
   only the fact sheet, ending with one next step. For a new client or new pet, that step
   is to ask about bites, health, age and vaccines, not to offer a slot. For a regular, ask
   about any change in health, or any bite, since last time. Treat any mention of a hurt or
   sick pet, or of a mat around a leg, tail, ear or neck, as an emergency, not a care question.
4. For complaint or emergency items, do not draft a reply. List them first, for a phone call now
   (hurt or sick pet: tell the owner to call a vet).
5. List questions asked two or more times. Suggest which should become a saved reply
   and which a Trust post.
```

This weekly pass only catches what was missed. It must never be the only thing watching for a hurt pet: keep an instant auto-reply on that says "If your pet is hurt or ill, go to a vet now", and check the inbox through the day.

Remove names and phone numbers before pasting; see [privacy and client data](../../risks-and-compliance/privacy-and-client-data.md).

## 8. Local group reply and rules check

```
Here are the rules of a local Facebook group: [paste]
Here is a post in it: [paste]

a) In five lines, tell me what a local business owner may and may not do in this group.
b) If a reply from me is allowed, draft two versions under 50 words. Each must say I am the
   owner of [business], include one specific and true detail from the fact sheet, be
   generous about other groomers, and contain no link unless the rules allow it. If the post
   is about a hurt or ill pet, do not promote me: say only to call a vet now.
c) If a reply is not allowed, draft a short, no-pressure text I could send to a client
   who is in the group and has agreed to texts from me. Say it is [my name] from
   [business]. Offer nothing in return. End with "Reply STOP to opt out".
```

You post the reply by hand. Context and limits in [local-facebook-groups-and-nextdoor.md](local-facebook-groups-and-nextdoor.md).

## 9. Monthly review

```
Here is last month's calendar with results (reach, saves, comments, DMs, bookings) per post,
plus our six monthly numbers.
[paste sheet rows]

1. Rank the slots by DMs + bookings per post, not by likes.
2. What do the three best first lines have in common? The three worst?
3. Which slot should I cut or halve next month, and what should replace it?
4. Is there anything here I cannot conclude because the numbers are too small? Say so.
5. Give me three specific experiments for next month, one variable each.
```

Point 4 matters. With four posts a week, one post going well is noise. Ask the model to say when the data cannot support a conclusion; see [numbers-and-benchmarks.md](numbers-and-benchmarks.md).

## Templates

**Weekly photo note (text it to yourself or the shared album):**
```
[Dog name], [breed], [weeks since last groom]. Hard part: [...]. What we did: [...]. Owner said: [...]. Consent: Y/N
```

**Caption skeletons the AI should vary, not repeat:**

| Slot | Skeleton |
|---|---|
| Transformation | What walked in, in one honest line. What we did and why. How the dog handled it. What the owner should do at home. CTA |
| Spotlight | Name and one quirk. How long they have been coming. One thing the groomer loves about them. No CTA, or a soft one |
| Trust | The question. The straight answer. What we do. CTA |
| Openings | Slots. How to claim. Nothing else |
| Offer | Who it is for. What they get. The price. The deadline. How to book |

**Hashtag set (build once, reuse):** 2 town or neighbourhood tags, 1 per breed posted, 1 service tag. More than five adds nothing for a local account (unsourced estimate).

**Bio line template:** `[Service] in [town] | [one differentiator] | New clients: [lead time] | Book: [link or text number]`

## How a groomer makes money with this

- Do Prompt 1 this week and save the voice card where your assistant can always see it. It cuts editing on every later caption.
- Run Prompt 3 every week inside the 75-minute batch ([batch-production-workflow.md](batch-production-workflow.md)) and Prompt 5 every Monday. Prompt 5 is the one tied most directly to revenue: each filled gap is a $75-$110 ticket (a commission salon keeps about $34 of it, a van about $94).
- Feed real client questions into Prompt 6 once a month. Posts that pre-answer price and policy questions reduce disputes at pickup.
- Run Prompt 7 weekly to catch unanswered booking questions; each is a client who may have booked elsewhere.
- Use Prompt 9 monthly and act on one finding. Stop producing the slot that earns nothing.
