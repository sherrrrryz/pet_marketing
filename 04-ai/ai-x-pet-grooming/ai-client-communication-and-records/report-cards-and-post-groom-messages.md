---
title: Report cards and post-groom messages — AI-drafted, groomer-approved
domain: ai
type: ai-client-communication-and-records
angle: report-cards-and-post-groom-messages
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, voice-notes-to-records.md, tools-and-vendors.md, revenue-impact-and-metrics.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/message-templates.md, ../../ai-x-marketing/ai-review-management/review-request-automation.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md, ../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md, ../../../03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md, ../../../02-pet-grooming/health-findings-vet-referral/report-cards-and-referral-scripts.md, ../../../02-pet-grooming/customer-service-experience/pickup-and-report-card.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Report cards and post-groom messages

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What a report card is for

A report card is a short post-groom message, usually with a photo, that tells the owner how the visit went. It does four commercial jobs:

1. Shows the work (the photo) and the care (specific observations).
2. Explains anything unexpected before the owner discovers it at home.
3. Names the next visit.
4. Opens the door to a review or a referral.

There is no independent data on how much report cards lift rebooking. Vendors say it is one of the best rebooking moments but give no numbers ([MoeGo](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)). One salon in a MoeGo case study sends reports at the end of the day to prompt reviews and credits them for most of its 1,300+ reviews ([vendor case study](https://moego.pet/blog/sudsy-pup-paw-spa)). Treat both as vendor claims and run the test in [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md).

## Three messages, not one

| Message | When | Channel | Length | AI role |
|---|---|---|---|---|
| Ready-for-pickup | Dog is finished | Text | 1-2 lines | None. Fixed template with merge fields |
| Report card | At pickup or within 2 hours | Text with photo, or the software's report card link | 50-90 words | Drafts from the groom note |
| Follow-up | 2-3 days later, only if something was flagged | Text | 1-2 lines | Drafts; you send |

After an injury, illness or complaint, phone the owner and do not send the pickup text. Otherwise keep it a template. It needs speed, not personality:

> Hi {owner}, {pet} is all done and looking great. Ready for pickup any time before {time}. Total today is ${amount}. - {groomer} at {salon}

## Anatomy of a report card that earns its keep

| Part | Rule | Example |
|---|---|---|
| Opening | One specific thing about this dog today, not "did great" | "Bella fell asleep on the table during her blow-dry." |
| What we did | Plain words, no blade numbers | "About half an inch all over with a round face." |
| Anything unexpected | Before they find it. Fact, reason, what to do | "The hair behind her ears was matted to the skin so those spots are shorter." |
| Observation | What you saw, where, vet suggestion if needed. No diagnosis | "Her left ear had more wax than usual. Worth a look from your vet if she scratches at it." |
| Home care | One tip, tied to this dog | "A quick comb behind the ears twice a week helps keep mats away." |
| Next visit | A date and a specific slot, if the client opted in to marketing texts | "She's due the week of Feb 8. I have Tue the 9th at 10:00, shall I hold it? We'll check in about health before the day." |

Leave out: every dog's "was such a good girl", anything negative about the owner's care, and prices for services not done.

### When the card may offer a slot

A text about today's groom is informational. A line that invites the owner to book or buy makes the text a solicitation in most state laws ([state table](../../risks-and-compliance/appointment-texts-state-by-state.md)). So:

- **Client opted in to marketing texts and has not since replied STOP (check when you send):** include the slot. Send between 10am and 7pm, Monday to Saturday, not on a legal holiday, with your business name and "Reply STOP to opt out".
- **No recorded opt-in:** send the card without the slot or any add-on line, and offer the slot in person at pickup or on a call you dial yourself. If the owner texts back asking when to come in, answer with the slot.
- Collect the opt-in once, on the intake or booking form ([wording](../../risks-and-compliance/compliance-checklist.md)).

## The prompt

Save this in the same project as the note prompt from [voice-notes-to-records.md](voice-notes-to-records.md).

```
Write a post-groom report card message to the owner from the groom note below.

Voice: warm, plain, like a groomer who knows this dog. Contractions are fine.
No emojis unless I use them. No exclamation marks in a row. 50-90 words.

Hard rules:
- Use only facts in the note. Do not add services, behaviors or praise that
  are not there. If the note is thin, write a shorter message.
- No blade numbers or jargon. Convert with this table only: 10 = 1/16 inch,
  7F = 1/8, 5F = 1/4, 4F = 3/8, 3F = 1/2. Guard combs: use the inches in the
  note. Any other number: write [LENGTH?] and I will fill it in.
- Skin, ear, eye, tooth or lump observations: say what was seen and where,
  then "worth showing your vet if..." Never name a condition.
- If the note mentions an injured, squinting or bulging eye, trouble breathing,
  collapse, seizure, unable to stand, pale or blue gums, swollen belly, overheating, bleeding or
  sudden lameness, write no card. Reply only: "CALL A VET NOW, THEN THE OWNER".
- If anything is shorter, different or extra-charged versus what the owner
  asked for, say it in the second sentence with the reason. Do not apologize
  for it and do not blame the owner.
- If "Marketing opt-in" is yes, end with the next visit: the interval from
  NEXT TIME, the exact slot below, "We'll check in about health before the
  day.", then "Reply STOP to opt out". If it is no,
  leave out the slot and anything that suggests booking or buying.
- Sign off with my name and business.
- If FLAGS is not "none", put that item before everything else and tell me
  "CALL FIRST" above the draft. If the flag is about a hurt, sore or unwell
  pet, leave out the slot and any offer, even if opt-in is yes.

Owner first name: ...
My name and business: ...
Marketing opt-in (yes/no): ...
Slot to offer: ...
Groom note:
...
```

The last rule matters. A report card is the wrong place to break news of a cut or a bad reaction. Those get a phone call first; see [difficult-conversation-scripts.md](difficult-conversation-scripts.md).

## Four examples from thin to full

All four are for opted-in clients. Add your sign-off and opt-out line to each; for anyone else, delete the slot sentence.

**Routine, short-coat bath (note was two lines):**
> Duke was easy as always today. Bath, blow-out, nails and ears done. He's shedding heavily right now, so a brush-out once a week will keep it off the couch. He's due again in about 6 weeks; I have Sat March 6 at 9:00 if you want it. We'll check in about health before the day.

**Matted doodle, shorter than requested:**
> As we agreed by text this morning, Murphy is short all over today, because the coat on his legs and chest was matted tight to the skin. His face and tail are still full. It will grow back over the next couple of months, and coming at 5 weeks instead of 8 makes it easier to keep him longer. If his skin looks sore or swollen, please call your vet. I have Thu Jan 28 at 10:00, want me to hold it? We'll check in about health before the day.

**Senior with an observation:**
> Daisy took her time today and we let her, with two rest breaks. Same trim as last visit. I noticed a lump on her left side, about the size of a pea, just behind the ribs. I don't have it in my earlier notes, so please have your vet look at it. She does better with shorter visits now, so 4 weeks keeps each one quick. Tell me what your vet says and we'll pick a day.

**Puppy first groom:**
> Milo's first groom is in the books. We kept it short and happy: bath, face, feet and a tidy, lots of treats. He wasn't sure about the dryer, so we used a towel and a low setting. Touching his paws for a minute a day at home will make nails easy next time. Puppies do best coming every 4 weeks at first. I have Fri Jan 22 at 11:00, as long as his vet is happy with his vaccines. We'll check in about health before the day.

## The add-on line (use sparingly)

One recommendation, only when the note supports it and the client has opted in to marketing texts, phrased as something for the dog:

- Note says heavy shedding: "A de-shed treatment next time would take out a lot of this undercoat. It adds $20 and about 20 minutes. Want it on the booking?"
- Note says tartar seen: "His back teeth have some build-up. We can add a brushing ($10) each visit, and your vet can tell you if he needs a cleaning."

Do not let the AI add this automatically to every card. A recommendation on every message reads as a sales script, and owners stop reading. Attach-rate targets and scripts live in [check-in upsell scripts](../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md) and [ai-upsell-and-add-on-recommendations](../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md).

## The review ask

Send it as a separate text the next morning (after 10am; after a Saturday groom or before a legal holiday, wait for the next working day), not inside the report card, to every client who agreed to marketing texts and has not opted out:

> Hi {owner}, it's {groomer} at {salon}. If you have a minute, an honest Google review of {pet}'s visit helps a small shop like ours: {link} Reply STOP to opt out

Ask every client the same way. Asking only the happy ones is "review gating", which Google's policies and the FTC rule address; see [ftc-reviews-and-endorsements.md](../../risks-and-compliance/ftc-reviews-and-endorsements.md). If you are still resolving a complaint, delay that client's request; do not cancel it.

## Using your software's report card

- **MoeGo**: a Grooming Report opened from the appointment, with photos, feedback fields and pet condition notes, saved as draft and sent by SMS or email ([MoeGo wiki](https://wiki.moego.pet/grooming-report)). No AI text found; paste your AI draft into the comment field.
- **Gingr**: report cards on every account, custom fields (text, multi-line, tags), bulk photo upload, send by email or SMS ([Gingr blog](https://www.gingrapp.com/blog/engage-customers-with-gingrs-report-cards)).
- **RunLoyal**: "Generate with Scout AI" expands a short note into fuller text inside the report card, and a mass-fill option writes summaries for several pets ([RunLoyal help](https://support.runloyal.com/support/solutions/articles/154000244087-how-to-create-and-send-ai-enhanced-pet-report-cards)). Mass-fill is where invented detail creeps in. Read each one.
- **No software report card**: send a photo and the text from your business number.

Turn off any automatic rebook or offer line in the software's card for clients without a marketing opt-in ([rule above](#when-the-card-may-offer-a-slot); law in [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

## Batch workflow for a salon

For a 3-groomer salon doing about 20 dogs a day:

1. Each groomer dictates a note per dog (30 seconds).
2. At 12:30 and 4:00 the front desk pastes the morning's notes into the assistant in one go: "Using my saved report card rules, write a separate report card for each note below, numbered. First list any hurt or unwell pet, and write no card for it."
3. Front desk attaches photos, checks who has opted in to marketing texts and not replied STOP, and looks up one real open slot per dog.
4. Groomer skims their own dogs' cards (about 10 seconds each) and says go.
5. Sent at pickup. Anything marked CALL FIRST goes to the owner or manager.

Desk time: about 15 minutes twice a day for 20 cards (unsourced estimate).

Health wording should follow the [report card and referral scripts](../../../02-pet-grooming/health-findings-vet-referral/report-cards-and-referral-scripts.md); the handover itself is in [pickup and report card](../../../02-pet-grooming/customer-service-experience/pickup-and-report-card.md).

## How a groomer makes money with this

- Offer every client a specific date and time, in the card if they opted in, at pickup if not. "Due in 6 weeks" asks for nothing; "Tue the 9th at 10:00, shall I hold it?" asks for a yes or a counter-offer.
- Say the unexpected thing first, by phone if it involves skin, blood or a big change in look.
- Use the observation line with a vet suggestion. It costs nothing and shows you looked closely.
- Send the review ask the next working morning as its own text, to every opted-in client, happy or not.
- Limit add-on lines to cases the note supports. One accepted $20 de-shed a day across 240 working days is $4,800 a year in revenue, about $2,400 of it kept by a commission salon, and it needs 20 minutes of table or tub time each day.
