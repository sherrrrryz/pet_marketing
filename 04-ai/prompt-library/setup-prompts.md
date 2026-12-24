---
title: Setup prompts - business profile, brand voice and guardrails (do these first)
domain: ai
type: prompt-library
angle: setup-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, fundamentals.md, marketing-prompts.md, client-communication-prompts.md, mistakes-and-failure-modes.md, ../foundations/_overview.md, ../risks-and-compliance/privacy-and-client-data.md, ../ai-x-marketing/generative-copywriting/_overview.md, ../../02-pet-grooming/service-menu/menu-architecture.md, ../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md, ../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/, ../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Setup prompts: business profile, brand voice and guardrails

Every other prompt in this library assumes the AI already knows your shop. Without that, you get generic "pamper your pooch" copy and invented prices. These 14 prompts build four reusable blocks once (about 60-90 minutes total), which you then save as the standing instructions of a ChatGPT Project, a Claude Project, or a Gemini skill (names as of Dec 2026; custom GPTs and Gems are being retired, see [context and memory](../foundations/context-and-memory.md); if your tool has no such feature, keep the blocks in a notes file and paste them at the top of each chat).

| Block | Built by | Used by |
|---|---|---|
| PROFILE (facts about the business) | SET-01, SET-03, SET-04, SET-10 | Every prompt |
| VOICE (how you sound) | SET-02 | Anything a client reads |
| GUARDRAILS (what never to say) | SET-07 | Anything a client reads |
| FAQ BANK | SET-08 | Client replies, website, AI receptionist |

Placeholders are in [BRACKETS]. Replace them before sending. Where a prompt says "PROFILE" or "VOICE", it means the saved blocks. Do not paste client phone numbers, addresses or card details into a general chat tool; see [privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md) and SET-14.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## SET-01 Business profile interview

**Feed in:** nothing; just answer the questions (voice dictation is fastest). **Good output:** a 300-450 word fact sheet with no adjectives you did not say and a visible "UNKNOWN" list.

```
I own a pet grooming business and I want you to build a fact sheet about it that I will reuse as context in future chats.

Interview me one question at a time, about 20 questions. Cover: business name and type (salon, mobile van, home-based, multi-location), city and service area, years open, team size and roles, species and sizes accepted, dogs or breeds I decline, top five services with prices, add-ons, average ticket, how clients book, hours, lead time for a new client, deposit and cancellation rules, vaccination rules, what regulars say they like about us, the three competitors clients compare us to, and my goal for the next 12 months.

If I answer "skip", move on. When we finish, write the fact sheet under the heading PROFILE using short labelled lines, not paragraphs. Use only what I told you. Put anything I skipped in a final list called UNKNOWN so that later prompts do not guess it.
```

## SET-02 Brand voice card from real samples

**Feed in:** 5-10 things you actually wrote: texts to clients, review replies, captions. **Good output:** a card you would recognise as you, with real before/after rewrites, not "friendly and professional".

```
Below are messages I really wrote to clients. Study them and write a VOICE card that lets another writer sound like me.

Include: three to five voice traits, each with a line from my samples that shows it; typical sentence length; how I greet and sign off; whether I use emojis, exclamation marks or pet puns and how often; words I use often; words I never use. Then rewrite these three generic lines in my voice so I can check the card: "We look forward to seeing you", "Unfortunately we have a cancellation policy", "Thank you for your review".

Describe what is in the samples. If the samples disagree with each other, say so and ask me which one is more me.

SAMPLES:
[PASTE 5-10 REAL MESSAGES, NAMES AND NUMBERS REMOVED]
```

## SET-03 Service menu and price digest

**Feed in:** your price list as text, photo or PDF. **Good output:** a table that matches your sheet line for line, with questions about gaps.

```
Here is my service menu and price list. Turn it into a clean table I can reuse as context: service, what is included, size or coat tiers, price or price range, typical time in minutes, and add-ons that pair with it.

Copy prices exactly. Where my list is ambiguous (for example "starting at", or no price for giant breeds), keep my wording and list the ambiguity under QUESTIONS FOR OWNER. Do not fill gaps with typical market prices.

MENU:
[PASTE OR ATTACH]
```

## SET-04 Policy digest

**Feed in:** your policies in whatever state they are in, even a rant. **Good output:** each policy in one plain sentence plus the reason, and a list of holes.

```
These are my salon policies, some written down and some just how I do things. Rewrite them as a POLICIES block: one plain sentence per policy, followed by the reason in a second sentence a client would accept.

Cover: deposits, cancellation and no-show fees, late arrival, late pickup, vaccinations, matted coats and shave-downs, aggressive or fearful dogs, senior or medically fragile pets, fleas and ticks, payment methods, tipping, and satisfaction or redo policy.

Where I have no policy for one of these, write "NO POLICY YET" rather than inventing one, and tell me the two most common ways groomers handle it so I can decide. Whatever is common, my limits are: waive the first no-show, then at most 50%, only if the client agreed in writing, never for a pet that was ill or has died, and no fixed or percentage fee in Quebec; no clipping a matted coat without the owner's written yes (a text is enough), and vet first if a mat circles a leg, tail, ear or neck or there are open sores; muzzles only with the owner's written yes at intake, or a phoned yes noted with the time if the need comes up mid-visit; no yes, stop the groom. List any new fee separately: clients need 30 to 60 days' notice and must agree in writing.

MY POLICIES:
[PASTE OR DICTATE]
```

## SET-05 Ideal client profiles

**Feed in:** PROFILE plus an anonymised description of your 10 best and 5 worst clients. **Good output:** two or three profiles defined by behaviour (rebooks every 6 weeks, buys add-ons), plus a "decline politely" profile.

```
Using PROFILE and the notes below, describe the two or three kinds of client that are most valuable to my business and the one kind I should stop taking.

For each: the pet (breed type, coat, size), the owner's situation, how often they book, average spend per visit and per year, what they care about most, what makes them leave, and where I would find more of them locally. Base this on my notes. Show the yearly value math for each.

BEST CLIENTS (no names): [DESCRIBE 10]
WORST CLIENTS (no names): [DESCRIBE 5]
```

## SET-06 Assemble the standing instructions

**Feed in:** PROFILE, VOICE, POLICIES, menu table. **Good output:** one block under about 1,200 words that you paste into your Project instructions or Gemini skill.

```
Combine the four blocks below into one set of standing instructions for an AI assistant that helps me run and market my grooming business.

Open with two sentences on who I am and what I use the assistant for. Then include the facts, the voice card, the policies and the menu, removing repetition. End with working rules: write for pet owners at about an 8th-grade reading level; use only prices and policies listed here and ask me when something is missing; never give veterinary diagnoses, judge whether a pet is fit to groom, or advise on sedation, medicine or doses; if a message suggests a pet is hurt or ill, tell me to get it to a vet now and then call the owner; for a new client or new pet, ask about bites, health, age and vaccines and offer no time until I have read the answers; for a regular, ask about any change in health, or any bite, before confirming; send a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots to a vet first; never promise payment, a refund or a waived bill after an injury unless I say my insurer agreed; keep my business name, terms, opt-out line and any health or vet line when shortening a message; mark any statistic or legal statement as something I should verify; give me drafts I approve before anything is sent to a client.

Keep it under 1,200 words.

[PASTE PROFILE] [PASTE VOICE] [PASTE POLICIES] [PASTE MENU TABLE]
```

## SET-07 Guardrails: the never-say list

**Feed in:** PROFILE and POLICIES. **Good output:** 12-20 specific rules with a safe alternative phrase for each.

```
Write a GUARDRAILS list for anything written to my clients. For each rule give the thing to avoid, why, and what to say instead.

Include at least: no diagnosing skin, ear, eye, dental or lump findings (say what was seen and suggest a vet visit); no advice on sedation, medicine or doses; no "we will get back to you" when a pet may be hurt or ill (say to call a vet now); no promise to pay, refund or waive a bill after an injury (say I will call them); no time offered to a new pet before I have read answers about bites, health, age and vaccines, or to a regular before asking about any change in health or any bite; no grooming offer for a mat circling a leg, tail, ear or neck, or for sores, swelling, a bad smell or maggots (say vet first); no pet, service or visit details in a public reply that the reviewer did not mention; no promises about shedding, allergies or behaviour results; no guaranteed finish times; no prices outside my menu; no claims of certifications I did not list; no blaming the owner for matting; no comments about a competitor; no statements about a specific pet's past visits unless I supply them; no fake urgency or invented scarcity.

Add any rule you think a grooming business needs that I missed, marked SUGGESTED.
```

## SET-08 FAQ bank

**Feed in:** PROFILE, POLICIES, menu. **Good output:** 30 answers of 1-3 sentences each, every price traceable to your menu, unknowns flagged.

```
Write the 30 questions new and existing clients most often ask a business like mine, with answers in my VOICE, each one to three sentences.

Group them: price and what is included, booking and availability, first visit, policies, puppies, senior dogs, matting, anxious or reactive dogs, cats (if I take them), and mobile or drop-off logistics. Answer only from PROFILE, POLICIES and my menu. Where I have not given you the answer, write OWNER TO ANSWER and leave it for me. Any answer about a hurt, ill or tightly matted pet says to call a vet first, and any answer about booking says we ask about bites, health, age and vaccines before giving a time.
```

## SET-09 Positioning statement

**Feed in:** PROFILE and what you know about three competitors (prices, wait time, reviews). **Good output:** one sentence you could say at a dog park, and three proof points that are true.

```
Help me say clearly why a pet owner should choose my business over the three alternatives below. First list what each of us offers that the others do not, based only on what I provide. Then write three candidate positioning sentences of under 25 words, each with three proof points I can actually show (a number, a policy, a photo). Tell me which one you would pick and what evidence I should collect to strengthen it.

COMPETITORS: [NAME, PRICE RANGE, WAIT TIME, WHAT REVIEWS PRAISE AND COMPLAIN ABOUT]
```

## SET-10 Local context sheet

**Feed in:** your city, neighbourhoods or ZIP codes served, and anything seasonal. **Good output:** a 12-month calendar of local grooming demand you have corrected yourself.

```
I serve [CITY, STATE/PROVINCE] and these neighbourhoods or ZIP codes: [LIST]. Draft a local context sheet: a month-by-month calendar of what drives grooming demand here (shedding seasons, mud, heat, burrs or foxtails, holidays, school calendar, snowbird or tourist seasons), and the local landmarks, parks and events I could mention in posts.

You may be wrong about my area, so mark each line LIKELY or CHECK and ask me five questions that would correct the sheet.
```

## SET-11 Draft checker

**Feed in:** any draft before it goes out. **Good output:** a short list of specific fixes, not praise.

```
Check the draft below against my PROFILE, VOICE, POLICIES and GUARDRAILS. List, in order of seriousness: any fact, price or policy that does not match; any guardrail broken; a missing call-your-vet line, health and bite question, or opt-out line where the draft needs one; any line that does not sound like me; anything a pet owner could misread. Quote the exact words and give the replacement. If it is fine, say so in one line.

DRAFT:
[PASTE]
```

## SET-12 Prompt builder

**Feed in:** a task you do repeatedly. **Good output:** a reusable prompt with brackets where the details change.

```
I do this task regularly: [DESCRIBE TASK AND WHO READS THE RESULT]. Write me a reusable prompt for it. The prompt should explain the situation and the purpose, say what a good result looks like, list what I need to paste in using [BRACKETS], and say what to do when information is missing. If clients will read the result, build in my GUARDRAILS, including vet first for a hurt or ill pet. Then run it once using this example so I can judge it: [EXAMPLE DETAILS].
```

## SET-13 Quarterly refresh

**Feed in:** the saved blocks plus what changed. **Good output:** an updated block with changes listed at the top.

```
Here are my saved PROFILE, POLICIES and menu, followed by what changed this quarter. Update the blocks, list every change you made at the top, and point out anything in the FAQ BANK or GUARDRAILS that the changes make out of date.

SAVED BLOCKS: [PASTE]
CHANGES: [NEW PRICES, HOURS, STAFF, SERVICES, POLICIES]
```

## SET-14 Anonymise a client export

**Feed in:** nothing sensitive; this writes instructions you follow in a spreadsheet. **Good output:** steps that leave pet name, breed, dates and spend, and remove contact details.

```
I want to analyse my client list with an AI tool without sharing personal data. My export has these columns: [LIST COLUMN NAMES ONLY]. Tell me which columns to delete or replace before uploading (including free-text notes, gate codes and health notes), how to swap owner names for a client ID in [EXCEL / GOOGLE SHEETS], and which columns are worth keeping for analysing rebooking, spend and lapsed clients.
```

## Order of work

| Sitting | Prompts | Minutes |
|---|---|---|
| 1 | SET-01, SET-03, SET-04 | 40 |
| 2 | SET-02, SET-07, SET-06 (save the result) | 30 |
| 3 | SET-08, SET-05, SET-09, SET-10 | 45 |
| Every quarter | SET-13 | 10 |

Fill the coat section of your shop profile from the [coat type system](../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md) so the assistant uses the same terms your groomers do.

## How a groomer makes money with this

- Setup is the step that makes the other 100 prompts usable without editing every output. At 5 outputs a week and 6 minutes of fixing saved on each, that is 26 hours a year (unsourced estimate); at a solo groomer's ~$55 per grooming hour that is worth about $1,400 only if you groom in those hours; otherwise it is time off, not cash.
- SET-08 doubles as website FAQ content and as the knowledge base an AI receptionist or chat widget needs; see [ai-receptionist-and-phone](../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md). Write it once and reuse it for both.
- SET-04 usually exposes a missing policy (late pickup, matting fee). A $15 late-pickup fee charged twice a week is about $1,500 a year (unsourced estimate), once clients have had notice and agreed in writing; pricing detail is in [surcharges-and-fees.md](../../02-pet-grooming/pricing/surcharges-and-fees.md).
- SET-05 tells you which clients to aim ads and referral asks at, which is where the [marketing prompts](marketing-prompts.md) start.
