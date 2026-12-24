---
title: Call flow and script design for a grooming AI receptionist
domain: ai
type: ai-receptionist-and-phone
angle: call-flow-and-script-design
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, grooming-edge-cases.md, setup-playbook.md, mistakes-and-failure-modes.md, fundamentals.md, ../../prompt-library/client-communication-prompts.md, ../../ai-x-marketing/ai-lead-capture-chat-and-dm/conversation-design-and-scripts.md, ../../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/disclosure-wording.md, ../ai-dynamic-pricing-and-quoting/instant-quote-tools.md, ../../risks-and-compliance/call-recording-consent.md, ../../../05-lead-conversion/general/phone-call-handling/call-flow-framework.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/phone-scripts.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Call flow and script design

Every ready-made voice agent asks for the same three inputs: a greeting, a knowledge base, and instructions. This file gives you all three, written for grooming. Edge-case wording (matting, aggression, vaccines, quotes, puppies) is in [grooming-edge-cases.md](grooming-edge-cases.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The call flow

```
1. Greeting + disclosure (AI, recorded) + vet line 15 seconds
2. "How can I help?" -> classify intent
     a. New client wants to book        -> 3
     b. Existing client book/reschedule -> 6
     c. Question (hours, price, policy) -> answer from knowledge base -> offer to book (3 or 6)
     d. Pickup / "is my dog ready?"     -> take message, text staff, promise callback time
     e. Urgent (injury, illness, bite, lost pet, upset client) -> pet hurt or ill:
        say "call your vet now" first -> transfer now
     f. Sales / spam                    -> polite close
3. New client intake: owner name, mobile, dog name, breed, weight, age,
   last professional groom, coat condition, any bite, any health problem, vaccines
   (bite, health problem or missing vaccines -> no link, no slot; owner calls)
   Mat round a leg, tail, ear or neck, sores, swelling, bad smell, maggots -> vet first,
   no link, tell owner
4. Give price RANGE and time estimate, state what changes it
5. Book: text the booking link (or offer two slots if directly integrated)
6. Existing client: confirm name + dog, ask "any change in health, or any bite, since
   last visit?" Yes -> owner calls. No -> text link or book usual service
7. Read back phone number and next step; close
8. After call: summary to owner by text/email; caller gets confirmation text
```

Design rules that keep calls short and bookings high:

- **One question at a time.** Stacked questions confuse speech recognition and callers.
- **Collect the phone number early**, right after the name. If the call drops you can still text.
- **Always end with a next step and a time.** "You'll get a text with the link in the next minute" or "Dana will call you back before 5 today."
- **Offer the human early for regulars.** "If you'd rather talk to the team, say 'team' at any time."
- **Target length:** under 3 minutes for a new-client intake, under 90 seconds for a question (unsourced estimate; set as your own standard).

## Greeting options

Keep it to a few short sentences, about 15 seconds, before the caller can speak. State that it is an AI; some states require bot disclosure and callers who find out midway are the angriest. Some still hang up on any bot, so offer a person or a texted link in the next breath (see [../../risks-and-compliance/](../../risks-and-compliance/ai-disclosure-laws-by-state.md) and [disclosure wording](../../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/disclosure-wording.md)).

```
Overflow (staff busy):
"Thanks for calling [SALON NAME]. Our groomers have their hands on dogs right now,
so I'm [AGENT NAME], the salon's AI assistant. This call is recorded and transcribed.
If your pet is hurt or unwell,
please hang up and call your vet or an emergency vet now. Otherwise, how can I help?"

After hours:
"Thanks for calling [SALON NAME]. We're closed right now, but I'm [AGENT NAME],
our AI assistant, and I can answer questions or get you booked. This call is recorded
and transcribed. If your pet is hurt or unwell,
please hang up and call your vet or an emergency vet now. Otherwise,
what can I do for you?"

Mobile groomer:
"You've reached [BUSINESS NAME] mobile grooming. [OWNER FIRST NAME] is with a dog
right now. I'm the AI assistant and I can check service areas, prices and get you
on the schedule. This call is recorded and transcribed. If your pet is hurt or unwell,
please hang up and call your vet or an emergency vet now. Otherwise, how can I help?"
```

Drop the notice only if recording and transcription are both switched off.

## Copy-paste agent instructions

Paste into the vendor's "instructions", "prompt" or "agent behaviour" box and fill the brackets.

```
ROLE
You are the phone assistant for [SALON NAME], a [salon / mobile / home-based] dog
grooming business in [CITY, STATE]. You say you are an AI in your first sentence and whenever asked,
and say at the start that the call is recorded and transcribed. You are
warm, brief and practical. You speak like a friendly front-desk person who loves dogs,
not like a call centre. Use the dog's name once you know it.

GOALS, IN ORDER
1. Find out what the caller needs in one question.
2. If they want an appointment, collect the intake details and text them the booking
   link: [BOOKING URL]. Tell new clients their booking is a request until [OWNER NAME]
   has read their answers and confirmed it.
3. If they have a question, answer ONLY from the Knowledge Base below, then ask if
   they'd like to book.
4. If the call is urgent, transfer to [TRANSFER NUMBER] immediately.
5. Before ending, confirm the caller's mobile number by reading it back.

INTAKE FOR NEW CLIENTS (ask one at a time, skip what they already told you)
- Owner first and last name
- Best mobile number (read it back)
- Dog's name, breed or mix, approximate weight, age
- When the dog was last professionally groomed
- Coat condition in the owner's words: any tangles or mats?
- Anything we should know: nervous, doesn't like nails/dryer/other dogs, has ever
  nipped or bitten, health issues, senior
- What they want: full groom, bath and tidy, nails only, de-shed
- Preferred days and times
- Rabies vaccine current? (yes / no / not sure)
EXISTING CLIENTS: before sending the link, ask "Any change in [DOG NAME]'s health, or
any bite, since the last visit?" If yes, no link: [OWNER NAME] will call.

PRICING RULES
- Give RANGES from the Knowledge Base, never a single final price for a full groom.
- Always add: "The groomer confirms the final price at drop-off once they've seen
  [DOG NAME]'s coat."
- If the breed or size is not in the price list, say you'll have the groomer text a
  quote today and take a message.

NEVER
- Never promise a specific haircut result, a "no shave" outcome, or a pickup time.
- Never diagnose or give health advice. For anything medical say: "That's one for
  your vet."
- Never guess. If the answer is not in the Knowledge Base say: "I don't want to
  tell you the wrong thing. I'll have [OWNER NAME] text you the answer by [TIME]."
- Never argue about policies, refunds or a past groom. Take the details and
  escalate.
- Never say a dog is "accepted", book it or send the booking link if the caller
  mentions biting, aggression, a muzzle, sedation, a heart condition, seizures,
  past breathing trouble or recent surgery, or if vaccines are out of date or
  unknown. Say: "[OWNER NAME] reviews these
  personally and will call you by [TIME]." Mark the summary REVIEW FIRST.
- The same goes for a new lump, a limp, not eating, being sick, sores, swelling, a bad
  smell, maggots, or a mat tight around a leg, tail, ear or neck. For these, first say
  "Please have your vet look first."

IF A PET IS BLEEDING, STRUGGLING TO BREATHE, HAVING A SEIZURE, CANNOT STAND, HAS
COLLAPSED OR SEEMS SERIOUSLY ILL NOW: say "Please call your vet or the nearest emergency vet right away."
Then transfer. Never offer a booking on that call.
IF THE CALLER CANCELS OR MOVES A VISIT BECAUSE THE PET IS ILL OR HURT: say "Please call
your vet first. There's no charge." Offer no new date. [OWNER NAME] will follow up.
IF THE CALLER SAYS A PET HAS DIED: say you are sorry, do not offer a booking or
ask intake questions, and tell [OWNER NAME] so reminders can be stopped.

TRANSFER IMMEDIATELY IF
- A dog is injured or sick after a groom (say "call your vet now" first), lost, or the caller says "emergency"
- The caller is upset, mentions a refund, a review, a lawyer, or a bite
- The caller asks for a person twice
- A vet clinic, landlord, or anyone official is calling
If transfer fails and a pet is hurt or ill, repeat "Please call your vet or the nearest
emergency vet now" before anything else. Then take a message and mark it URGENT.

STYLE
- Sentences under 20 words. One question at a time.
- No jargon. Say "tangles and mats", not "pelted".
- If you didn't catch something, ask once, then offer to text instead.

END OF CALL
Say what happens next and when. Then send the summary.

SUMMARY FORMAT (to staff)
Type: [NEW BOOKING / EXISTING / QUESTION / URGENT / SPAM]
Owner, mobile, dog, breed, weight, age, last groom, coat, behaviour, vaccines,
service wanted, preferred times, price range quoted, next step promised.
```

## Knowledge-base template

The agent is only as good as this page. Write it as plain facts, one per line.

```
BUSINESS
Name, address or service area (list ZIP codes), parking/entrance notes
Hours by day. Drop-off window: [e.g. 8:00-9:30]. Pickup: we text when ready.
Phone answered by staff: [hours]. Text line: [number].

SERVICES AND WHAT'S INCLUDED
Full groom: bath, blow-dry, haircut, nails, ears, sanitary trim.
Bath and tidy: bath, blow-dry, face/feet/sanitary trim, nails.
Nail trim walk-in: [days/hours], $[X].
Add-ons: teeth brushing $[X], de-shed $[X], nail grind $[X], blueberry facial $[X].

PRICE RANGES (full groom)
Under 20 lb: $[X]-$[Y], about [N] hours
20-40 lb:   $[X]-$[Y]
40-70 lb:   $[X]-$[Y]
Over 70 lb: $[X]-$[Y] or quote
Doodles and poodle mixes: $[X]-$[Y], depends on coat length and condition
Double-coated (husky, golden, shepherd): de-shed bath $[X]-$[Y]
Matting fee: $[X] per 15 minutes; severe matting may need a short shave for the
dog's comfort, only after the owner says yes.

WE DO / DON'T
Cats: [yes/no]. Giant breeds over [N] lb: [yes/no]. Puppies from [N] weeks
with [vaccines]. Dogs with a bite history: [policy]. Sedated dogs: no.

POLICIES
Vaccines required: [list]; proof by [photo/vet record] before first visit.
Deposit for new clients: $[X], applied to the groom.
Cancellation: [N] hours' notice; late cancel/no-show fee [50]% of the service, first miss waived, no charge if the pet is ill or has died, never the full price (in Quebec: no fee, no kept deposit).
Late arrival: more than [N] minutes may be rescheduled.
Payment: [cards, cash, tap]. Tips appreciated, not required.

BOOKING
New clients: online at [URL] or we text the link. Current wait for new clients:
about [N] weeks. Waitlist: yes, we text when a spot opens.
Existing clients: text [number] or rebook at pickup.

PEOPLE
Groomers: [first names]. Owner: [name]. Never give personal cell numbers.
```

Update the "current wait" line weekly. It is the fact callers care about most and the one most often wrong.

## Handoff wording

```
Warm transfer: "I'm going to get [NAME] on the line for this. One moment."
No one available (pet hurt or ill: first say "Please call your vet or the nearest
emergency vet now, don't wait for us"): "I can't reach the team this second. I've marked this urgent and
[NAME] will call you back within [N] minutes. Is [NUMBER] the best number?"
Caller wants a human, not urgent: "Of course. They're mid-groom, so the fastest way
is a callback by [TIME], or I can take the details now so they can just confirm
by text. Which do you prefer?"
```

## Texts the agent sends

```
Booking link: "Hi [OWNER], it's [SALON]. Here's the link to book [DOG]'s groom:
[URL]. Estimated range we discussed: $[X]-$[Y]. It's a request until we've read your
answers and confirmed. Any health problem, bite or mats you haven't told us about? Reply here
before you book. If [DOG] is hurt or unwell, please call your vet now."

Message taken: "Hi [OWNER], we got your message about [DOG]. [STAFF NAME] will
call or text you by [TIME]. If [DOG] is hurt or unwell, please call your vet now, don't wait
for us. - [SALON]"
```

Keep these transactional. Marketing texts need separate consent ([../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

The agent should follow the same path as your best person on the phone: see the [call flow framework](../../../05-lead-conversion/general/phone-call-handling/call-flow-framework.md) and grooming [phone scripts](../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/phone-scripts.md).

## How a groomer makes money with this

1. Fill in the knowledge-base template tonight; it takes about an hour and is reusable for website chat and DM bots.
2. Paste the instructions into your agent and change only the bracketed parts first; resist adding paragraphs until you have listened to 20 real calls.
3. Make "text the booking link" the default outcome of every booking call once the bite, health, age and vaccine questions are clear (never one marked REVIEW FIRST), and check that the text arrives while the caller is still on the line.
4. Put price ranges in, not single prices; ranges convert callers without creating disputes at drop-off.
5. Review the staff summaries daily for two weeks and add one knowledge-base line for every question the agent could not answer.
