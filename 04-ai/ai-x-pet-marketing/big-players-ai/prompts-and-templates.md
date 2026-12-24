---
title: Prompts and templates for copying big-player AI moves at shop scale
domain: ai
type: big-players-ai
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, lessons-for-independents.md, chewy.md, petsmart-and-petco.md, mars-and-purina.md, marketplaces-and-franchises.md, ../../prompt-library/_overview.md, ../personalized-pet-owner-messaging/prompts-and-templates.md, ../ai-rebooking-and-winback/message-templates.md, ../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../../01-marketing/competitive-analysis/scripts-and-templates.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Copy-paste prompts for the eight moves in [lessons-for-independents.md](lessons-for-independents.md). They work in any general chat assistant (ChatGPT, Claude, Gemini) as of Dec 2026. Replace text in [brackets]. The prompts are written from model knowledge and have not been benchmarked; read every output before a client sees it. The master collection lives in [prompt-library](../../prompt-library/_overview.md); only prompts specific to this type are here.

Privacy rule for all of them: paste first names, pet names and visit dates only when needed. Leave out phone numbers, addresses and card details. See [risks-and-compliance](../../risks-and-compliance/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Standing appointment (Chewy Autoship)

Checkout script, no AI needed:

> "[Pet] is on a [6]-week coat. I have [Thursday the 14th at 10] with [groomer]. Shall I hold that as your regular spot? You can move it any time with 48 hours' notice, and we'll check in about health and any bites before each visit."

Prompt to find who has not been asked:

```
Below is an export of my grooming clients: owner first name, pet name, breed,
dates of the last 6 visits, whether a future appointment exists, and whether
the client agreed to marketing texts (blank means no).
1. For each pet, work out the typical gap between visits in weeks.
2. List pets with 3 or more visits in the last 12 months and no future
   appointment. These are standing-appointment candidates.
3. Sort by visits per year, highest first.
4. For the top 20 who agreed to marketing texts, draft a 2-sentence text offering a regular slot at their
   usual interval. Use the pet's name and [BUSINESS], ask "Any health change or
   bite since last time?", and end with "Reply
   STOP to opt out". No discount. Friendly, plain, no emojis.
Do not invent any visit that is not in the data. If a row is unclear, list it
separately under "check by hand".
[paste export]
```

Check each row against your calendar. The text is marketing: send it only to clients who agreed to marketing texts, 10am-7pm Monday to Saturday, no legal holidays. Just before sending, take out anyone who opted out and any pet that has died. Ask the others at their next checkout.

## 2. Mini decisioning: one list, one offer, one holdout (PetSmart)

```
I run a dog grooming [salon / mobile van / home studio] in [town].
Attached is a list of contact IDs (no names or phone numbers), tagged
NEVER_GROOMED (bought retail, self-wash or nail trim only) or LAPSED (no groom
in 10+ weeks). I have already removed people without marketing consent.
1. Randomly assign 20% of each tag to HOLDOUT and 80% to SEND. Show me the
   method so I can check it is random, not sorted.
2. Write ONE text (under 300 characters, includes my business name and
   "Reply STOP to opt out") and ONE email (under 120 words, ends with
   [POSTAL ADDRESS] and [UNSUBSCRIBE LINK]) for each tag. For NEVER_GROOMED,
   offer no time: ask them to reply, and say we will first ask about bites,
   health, age and vaccines. For LAPSED, ask "Any health change or bite since
   last time?"
   Goal for NEVER_GROOMED: first full groom. Goal for LAPSED: rebook.
   Offer: [free tooth brushing with a full groom]. Never offer money off.
3. Give me a results table to fill in after 30 days: group, contacts, bookings,
   booking rate, and the formula for incremental bookings
   (SEND bookings minus SEND contacts x HOLDOUT rate).
4. Tell me honestly whether my list is large enough for the result to mean
   anything, and how many quarters I would need to add up.
[paste list]
```

Guardrail card to fill in before sending anything (PetSmart sets goals and limits per campaign; so should you):

| Campaign | One goal | Offer cap | Max messages | Stop rule |
|---|---|---|---|---|
| Never groomed | First full groom | Add-on worth $12 or less | 1 text + 1 email | Any reply, any booking, any opt-out |
| Lapsed 10+ weeks | Rebook | No offer first; add-on on second touch | 2 | Same |

Only text people who agreed to marketing texts. Just before sending, take out anyone who opted out, any pet that has died and anyone with an open complaint. A person reads the answers about bites, health, age and vaccines before a new pet gets a time. Summary and state detail: [tcpa-and-ai-calls-texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## 3. The routine third (Chewy Cai)

Step one, find your routine questions:

```
Here are my last 50 inbound texts, DMs and voicemail transcripts with names
removed. First list any about a hurt or ill pet or a pet that has died, for me to
phone now. Then group the rest into question types. For each type give: the count, a
typical wording, and whether a fixed answer could fully resolve it (yes / no /
needs a person). List the 10 most common "yes" types.
[paste messages]
```

Step two, the assistant's instructions (paste into the system or "instructions" box of whichever chat tool or grooming-software assistant you use):

```
You answer messages for [Business], a dog grooming [salon] in [town].
Only use the facts below. If the answer is not in the facts, say:
"Good question. [Owner name] will text you back by [time]. For anything
urgent call [number]."
Always hand off to a person when the message mentions: an injury, illness,
a complaint, a refund, a pet that has died, aggression, or the words "speak
to someone". Say only: "I'm passing this to [Owner name], who will contact
you personally." If a pet may be hurt or ill, first say: "Please call your
vet or the nearest emergency clinic now." If they mention a mat circling a
leg, tail, ear or neck, or sores, swelling, a bad smell or maggots, first
say: "Please have a vet see this first", and hand off. If they ask us to stop messaging,
send nothing more and flag it to [Owner name].
For a new client or new pet, ask about bites, health problems, age and
vaccines, then hand off. Do not offer a time or the booking link.
For an existing client, ask about any change in health, or any bite, since
last time before giving the link. If either, hand off.
Never give a firm price. Give the range and say the groomer confirms at
drop-off. Never give health advice. Never say a dog can be seen without
vaccine proof. Keep replies under 60 words. Say in your first message
that you are [Business]'s AI assistant, and again whenever asked.
FACTS:
Hours: [ ]
Price ranges by size and coat: [ ]
Vaccines required: [ ]
Typical time in the shop: [ ]
Matting policy: [ ]
Late and no-show policy: [ ]
How to book (existing clients): [link]
Breeds or cases we do not take: [ ]
```

Some states require telling people they are talking to a bot in certain situations; see [ai-disclosure-laws-by-state](../../risks-and-compliance/ai-disclosure-laws-by-state.md). Channel setup is in [ai-lead-capture-chat-and-dm](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md).

## 4. Photo-backed health note (Mars dental check)

Pickup text template. Fill by hand or have an assistant fill it from the groomer's notes:

> "[Pet] did great today. One thing I noticed: [some brown build-up on the back teeth / red skin under the collar / wax in the left ear]. Photo attached. This is a groomer's observation, not a diagnosis. Please show your vet."

Do not add an offer to this message. Red skin, ear wax, a sore mouth or a lump is a reason to see the vet, not to sell a shampoo or a brushing. If you nicked the pet, or it looks painful, is bleeding or seems unwell, do not text: get care or a vet first, then phone the owner before pickup.

Prompt to turn shorthand into that note:

```
Turn my grooming shorthand into a 3-sentence pickup text.
Rules: describe only what I wrote; do not name any disease or condition; do
not say anything is fine or healthy; do not guess a cause; include the
sentences "This is a groomer's observation, not a diagnosis. Please show your
vet."; do not offer any product or service. If I mention a nick, cut,
bleeding, pain, an accident, limping, a hurt eye, overheating, trouble
breathing, collapse or a pet that seems ill, write only: "CARE OR A VET FIRST,
THEN PHONE THE OWNER. NO TEXT."
Shorthand: [e.g. "Bella doodle, brown build-up upper back teeth L+R, good on table, matting
behind ears again"]
```

Do not upload the photo and ask the assistant what is wrong with the dog. See [groomer-scope-of-practice](../../ai-x-pet-grooming/pet-health-and-skin-detection/groomer-scope-of-practice.md).

## 5. AI-answer check against the chains (Chewy, Purina, Banfield)

Ask each assistant, in a fresh chat with no history:

1. "Who are the best dog groomers in [town, state]?"
2. "Where should I take a [nervous / matted / senior] [breed] for grooming in [town]?"
3. "Is [your business] or PetSmart better for grooming a [breed] in [town]?"
4. "How much does a [breed] groom cost in [town]?"

Then paste the answers into one chat:

```
These are answers from AI assistants about groomers in my town. My business is
[name]. For each answer tell me: was I named; which businesses were; what facts
about me were wrong or missing; what the named businesses have published that
I have not (prices, breeds, policies, review themes). Finish with a to-do list
of at most 5 changes to my Google Business Profile and website, most important
first.
[paste answers]
```

Full method: [ai-search-and-aeo](../../ai-x-marketing/ai-search-and-aeo/_overview.md).

## 6. Staff answer assistant (Tractor Supply Hey GURA)

Create a project or custom assistant, attach the price sheet, policies and product notes, and use these instructions:

```
You help staff at [Business] answer client questions quickly and consistently.
Answer only from the attached documents. Quote the document section you used.
If the documents do not cover it, say "Not in our documents. Ask [owner]."
Never estimate a price outside the price sheet. For any question about a
dog's health, reply: "We don't advise on health. Tell the client to call
their vet now, or an emergency clinic if it is urgent. Offer no time." Say the
same for a mat circling a leg, tail, ear or neck, or sores, swelling, a bad
smell or maggots. Keep answers to 3 lines so they can be read at the front desk.
```

Test set before staff use it (the assistant should get all five right or say it does not know):

1. Price range for a 60 lb doodle, 12 weeks since last groom.
2. Which vaccines we need and how recent.
3. What we charge for a no-show.
4. Whether we express anal glands.
5. What to say if a client asks whether a lump is serious.

## 7. Scheduled human gestures (Chewy cards)

Write the card by hand. Use the assistant only to get past a blank page:

```
A long-time client's [breed], [name], died this week. I groomed [him/her] for
[N] years. Things I remember: [2 or 3 true details]. Give me three short
options for a handwritten sympathy card, 3 sentences each, plain and warm, no
poems, no religious language, no mention of future business.
```

Never send an AI-written condolence by text or email without rewriting it in your own words.

## 8. Shelter bio (Pedigree Adoptable, Petfinder Magic Bio)

```
Write an adoption listing for a shelter dog. Use only the facts below. Do not
guess breed, age, or behavior with children or other pets. 90 to 120 words,
first line is a hook, then personality, then practical facts, then how to
apply. Warm, specific, not cute. Give me two versions.
Facts from shelter staff: [paste]
What I saw during the bath: [e.g. calm in the tub, loved the towel, nervous of
the dryer]
```

The shelter approves the text. Photos: real dog, cleaned up for lighting and crop only.

## Quarterly big-player check

```
Search for news from the last 3 months on AI features at PetSmart, Petco,
Chewy, Rover, Scenthound, Woof Gang Bakery and any grooming chain operating in
[state]. For each item give: what launched (not what was announced as
planned), the source link and date, and whether it changes anything for a
local independent groomer: booking, pricing, phone answering or reviews.
Label anything you cannot source as unverified.
```

## How a groomer makes money with this

1. Run prompt 1 on a client export today and offer the top 20 candidates a standing slot: by text if they agreed to marketing texts, otherwise at checkout.
2. Fill in the guardrail card, then run prompt 2 once a quarter. Keep the results table; four quarters of small tests add up to a result you can trust.
3. Install the routine-answer instructions with the hand-off list unchanged. The hand-off list is what protects the relationship.
4. Use prompt 4 whenever you notice something. Offer add-ons separately, at checkout, and only when nothing looks sore.
5. Run the four AI-answer questions every quarter and do the top fix each time.
