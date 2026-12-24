---
title: Workflow 12 - Groom notes by voice, to a structured record and a report-card message
domain: ai
type: no-code-workflows
angle: groom-notes-by-voice
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [setup-and-tools.md, rebooking-reminder.md, review-request-and-reply.md, assistant-only-versions.md, ../ai-x-pet-grooming/ai-client-communication-and-records/voice-notes-to-records.md, ../ai-x-pet-grooming/ai-client-communication-and-records/report-cards-and-post-groom-messages.md, ../ai-x-pet-grooming/ai-booking-and-scheduling/, ../risks-and-compliance/privacy-and-client-data.md, ../risks-and-compliance/hallucination-and-brand-risk.md, ../tools-landscape/general-assistants.md, ../../03-pet-marketing/client-experience-as-marketing/report-cards-and-photo-updates.md, ../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 12 - Groom notes by voice, to a structured record and a report-card message

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

After each dog you talk to your phone for 30 seconds. The spoken note becomes two things: a structured record (style, coat on arrival, observations, behavior, services, time and price, next time) stored in a sheet or pasted into your grooming software, and a short client-ready report-card message that you approve before it goes out.

The seven-field note, the dictation tips for a loud salon, the vocabulary list and the rules for incident notes are in [../ai-x-pet-grooming/ai-client-communication-and-records/voice-notes-to-records.md](../ai-x-pet-grooming/ai-client-communication-and-records/voice-notes-to-records.md); report-card wording is in [report-cards-and-post-groom-messages.md](../ai-x-pet-grooming/ai-client-communication-and-records/report-cards-and-post-groom-messages.md). This file covers three ways to wire it up, from zero cost to fully logged.

## Pick a level

| Level | How it works | Cost | Best for |
|---|---|---|---|
| 1. Assistant voice, copy and paste | Speak into ChatGPT, Claude or Gemini; a saved prompt returns the record and the message; you paste both | $0-$20/mo | Solo and mobile groomers |
| 2. Dictated Google Form to a sheet, AI structures it, you approve the message | A home-screen form; Zapier does the rest | Zapier plan, about 4 tasks a dog | Salons that want every note logged in one place |
| 3. Record now, process at lunch | Voice memos per dog, transcribed and processed in one batch | $0-$20/mo | Busy floors where nobody can look at a screen between dogs |

## What the voice features are, as of Dec 2026

| Tool | What exists | Source |
|---|---|---|
| Claude mobile, desktop, web | **Dictation** (speech to typed prompt) on every plan including Free. **Voice mode** (two-way spoken conversation) on every plan; the transcript is saved in the chat history, audio is not kept by default; voice counts toward normal usage limits | [Claude help: voice mode](https://support.claude.com/en/articles/11101966-use-voice-mode), [Claude help: dictation](https://support.claude.com/en/articles/10065434-use-dictation-on-claude-mobile) (second page read via search summary) |
| ChatGPT | Voice conversations on Free (limited allowance, not published) and paid plans (Plus listed at about 3 hours); exact limits were changing in Dec 2026 | [OpenAI help: ChatGPT Voice](https://help.openai.com/en/articles/20001274-chatgpt-voice-mode-faq), read via search summary; not verified first-hand |
| Gemini | Voice input and Gemini Live in the mobile app | Model knowledge; plan limits not verified |
| iPhone Voice Memos | Built-in transcription of recordings on recent iPhones and iOS versions; a third-party guide gives iPhone 12 or later | [Apple Voice Memos guide](https://support.apple.com/guide/voice-memos/toc) (device list not verified), [Tom's Guide](https://www.tomsguide.com/phones/iphones/ios-18-finally-adds-transcription-to-voice-memos-heres-how-to-use-it) |
| Phone keyboard microphone | Speech to text in any text box, free, no AI cleanup | Built into iOS and Android |
| Dedicated dictation apps (Wispr Flow, Superwhisper) | Mainly desktop tools; prices in the sibling file | [voice-notes-to-records.md](../ai-x-pet-grooming/ai-client-communication-and-records/voice-notes-to-records.md) |

For this job, dictation (your speech becomes text, the AI replies in text) is better than a spoken conversation. You want a record on screen, not a voice talking back over the dryer.

## The combined prompt

**Urgent signs come first.** If a pet has trouble breathing, collapse, a seizure, pale or blue gums, a swollen belly, overheating, bleeding, an injured or squinting eye or sudden lameness, get care and a vet now, then phone the owner. Dictate the note afterwards.

Save this once as a Claude Project instruction, a ChatGPT project or custom instruction, or a Gemini skill. It merges the record prompt from the sibling file with a report-card step.

```
You turn a dog groomer's spoken notes into (1) an internal record and
(2) a short message for the owner. I will dictate rough notes for one pet.

Business: [SALON], groomer first names: [NAMES].

Rules for both outputs:
- Use ONLY what I said. If a field was not mentioned write "not noted".
  Never guess a blade length, a service, a price or a behavior.
- Repeat blade and guard numbers exactly. If a number seems unusual, add
  "CHECK:" and why.
- Skin, ears, eyes, teeth, lumps: describe what was seen and where. Never
  name a condition or cause.
- Vocabulary: happy hoodie, sanitary trim, teddy head, pelted, dremel,
  de-shed, CC = conditioning. Blades 3F 4F 5F 7F 10 15 30.

OUTPUT 1 - RECORD
PET: name, breed
STYLE:
COAT ON ARRIVAL: (0 none / 1 light tangles / 2 matted areas / 3 pelted) + where
OBSERVATIONS:
BEHAVIOR:
SERVICES DONE / DECLINED:
TIME AND PRICE:
NEXT TIME: (interval in weeks, minutes to book, anything to offer)
FLAGS: anything the owner must be told today, or "none"

OUTPUT 2 - OWNER MESSAGE
Under 350 characters, warm and plain, first person, no emojis. Say how
the pet did, one specific positive detail I mentioned, anything from
FLAGS in neutral words with "worth mentioning to your vet" if it is a
skin, ear, eye, tooth or lump observation, and the recommended next
visit in weeks. No price. No blade numbers. If my notes mention a nick,
injury, bite, eye injury or squinting, trouble breathing, collapse,
seizure, cannot stand, pale or blue gums, swollen belly, overheating, bleeding, sudden
lameness, a death, open sores, a mat circling a leg, tail, ear or neck, or anything I called urgent or an incident, write only:
"OWNER MUST CALL - do not send a template."
```

## Level 1: assistant voice, copy and paste (15 minutes to set up)

1. Install one assistant app on the grooming-room phone or tablet and sign in.
2. Create the saved context: in Claude, **Projects > New project**, paste the prompt into the project instructions; in ChatGPT, a project or **Customize ChatGPT**; in Gemini, a **skill**. Skills replaced Gems, which left personal accounts on 17 December 2026; Workspace accounts keep Gems until at least March 2027 ([Google help](https://support.google.com/gemini/answer/18560919?hl=en)). Menu names shift between app versions.
3. Add a home-screen shortcut to that project, or to the Gemini app, so it is one tap away.
4. After each dog, with the dryer off: open it, tap the microphone on the message box (dictation), say the pet's name and breed first, then the note in any order. Send.
5. Read both outputs. Fix anything marked `CHECK:`.
6. Copy OUTPUT 1 into the pet's notes field in your grooming software. If OUTPUT 2 says `OWNER MUST CALL`, phone. Otherwise check that the client agreed to texts and has not opted out, copy OUTPUT 2 into your texting app, add the after photo if you have photo consent, and send it yourself.
7. At the end of the day, type or dictate "List every NEXT TIME line from today as a table: pet, weeks, minutes to book." Use it to fix cadence and slot lengths in the booking system.

One chat per day keeps the day's dogs together. Start a new chat each morning so yesterday's dogs do not leak into today's notes.

## Level 2: Google Form to sheet to approved message

1. **Sheet:** add a tab `Groom notes` to `Salon Automation` with headers:
   `Timestamp | Pet name | Client mobile | Groomer | Raw note | Send report card | Style | Coat score | Observations | Behavior | Services | Minutes | Extra charge | Next weeks | Next minutes | Flags | Owner message | Sent`
2. **Form:** create a Google Form `Groom note` with: **Pet name** (short answer), **Client mobile** (short answer, required, as `+15551234567`: two clients can both have a Bella), **Groomer** (multiple choice), **Note** (paragraph), **Send report card?** (multiple choice: Yes / No). Link responses to a new tab; it will hold the first six columns. Add the form to the home screen. In the **Note** box, tap the keyboard microphone and talk.
3. **Zap:**
   1. **Trigger:** **Google Forms**, **New Form Response** ([Zapier Google Forms page](https://zapier.com/apps/google-forms/integrations)).
   2. **Action:** **AI by Zapier**, **Analyze and Return Data** ([Zapier AI page](https://zapier.com/apps/ai/integrations)). Paste the combined prompt, ending with `Notes: [Note field]`. Define the output fields to match the sheet: `style`, `coat_score`, `observations`, `behavior`, `services`, `minutes`, `extra_charge`, `next_weeks`, `next_minutes`, `flags`, `owner_message`. Standard model tier.
   3. **Action:** **Google Sheets**, **Create Spreadsheet Row** in `Groom notes`, mapping the form answers and the AI fields. (Writing to a separate tab is more reliable than updating the form's own response row.)
   4. **Action:** **Filter by Zapier**: `Send report card?` **Exactly matches** `Yes` AND `owner_message` **Does not contain** `OWNER MUST CALL`.
   5. **Action:** **Human in the Loop by Zapier**, **Request Approval**: show the pet name, raw note and owner message; send the request to the groomer's email. The step lets the approver change the text before the Zap continues ([Zapier Human in the Loop page](https://zapier.com/apps/human-in-the-loop/integrations)). Which plans include it and whether it uses a task were not stated on that page. The text goes out as soon as it is approved, so approve between 9am and 7pm.
   6. **Action:** **Google Sheets**, **Lookup Spreadsheet Row** in `Clients` by `Mobile`, supporting lookup `Pet name`. Then **Filter by Zapier**: `OK appt texts` **Exactly matches** `YES` and `Text block` **Does not exist**. It comes after the approval on purpose, so a STOP that arrives while the request is waiting still blocks the text. If the Zap stops here, nothing is sent; give the report card in person.
   7. **Action:** **Quo**, **Send a Message** to the client's mobile with the approved text. No step fills the `Sent` column; tick it by hand if you want it.
   8. **Publish.** Then build a small second Zap: **Google Sheets**, **New Spreadsheet Row** in `Groom notes`; **Filter**: `Owner message` **Contains** `OWNER MUST CALL`; **Gmail**, **Send Email** to yourself. Without it, an incident note is filed and nobody is told.

If Human in the Loop is not on your plan, keep the lookup and filter, replace steps 5 and 7 with one **Gmail**, **Send Email** to yourself containing the owner message, and send the text by hand after checking `Text block` for that client again.

A report card after a paid visit is a service message about that visit. Keep it free of offers. The recommended next visit in weeks is fine. A booking link or a promotion makes it marketing, so add one only for clients with `OK to text` ([TCPA file](../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

**Feeding the other workflows.** `Next weeks` is the groomer's own recommended interval. Once a week, copy any changed values into `Cadence weeks` in `Clients` so the [rebooking reminder](rebooking-reminder.md) uses them. `Minutes` against the booked length tells you which dogs are under-booked.

## Level 3: record now, process later

1. Record one voice memo per dog, starting with "Murphy, goldendoodle, Tuesday". Record only yourself, never while a client is talking nearby.
2. At lunch or closing, open each memo's transcript (iPhone: open the recording and choose the transcript view; wording varies by iOS version) and copy it. If your phone does not transcribe, upload the audio files to an assistant that accepts audio, or play them next to a phone running dictation.
3. Paste all transcripts into one assistant chat that has the combined prompt, with "Process each pet separately."
4. Paste records and messages as in Level 1.

Report cards sent three hours late are worth less than ones sent at pickup; use Level 3 for the record and say the report card in person.

## Test plan

1. Dictate a note for a fake dog that includes a blade number, a matting location, "redness in the right ear", a time and a next-visit interval. Check every field against what you said.
2. Dictate a note with no next-visit interval. `NEXT TIME` must read "not noted", not a guess.
3. Dictate "nicked the left ear, small, styptic, owner told at pickup". The owner message must be `OWNER MUST CALL`, and in Level 2 no approval request may be sent.
4. Say "7F" and "5F" in the same note with the dryer running, then with it off. Compare. Decide your rule for when to dictate.
5. Level 2: submit the form with `Send report card?` = No. Expect a sheet row and no approval email.
6. Level 2: approve a request after editing one word. The client text must contain the edit.

## Cost per month

| | Level 1 or 3 | Level 2 |
|---|---|---|
| Assistant | $0 on a free tier for a few dogs a day; about $20 for Claude Pro, ChatGPT Plus or Google AI Pro ([tools file](../tools-landscape/general-assistants.md)) | not needed |
| Zapier | - | AI 1 + row 1 + lookup 1 + send 1 = 4 tasks a dog with a report card, 2 without |
| 100 dogs a month | - | 300-400 tasks: about half of the 750-task plan ($29.99/mo) |
| 440 dogs a month (3 groomers) | - | about 1,300-1,760 tasks: the 2,000-task tier or above; check [Zapier pricing](https://zapier.com/pricing) |
| Texts | sent from your phone | 1 cent per segment, 3 segments each |

At salon volume Level 2 is the most task-hungry workflow in this folder. Make or n8n is noticeably cheaper for it; see [make-and-n8n-builds.md](make-and-n8n-builds.md). Many salons should stay on Level 1.

## Worked revenue example

Assumptions (unsourced estimates): solo groomer, 100 dogs a month, $75 average ticket.

- **Time.** Typing a note and a client text by thumb: about 3 minutes a dog. Dictating and approving: about 1 minute. Saved: 200 minutes a month, a little over 3 hours, in scattered minutes. Count it as $0 unless you turn it into a groomed dog; two extra grooms would keep about $140.
- **Slot accuracy.** The `Minutes` field shows 6 dogs a month running 30 minutes over their booked slot. Re-booking those at the right length, with a $15 price adjustment on four of them, is $60 a month and fewer late pickups.
- **Rebooking.** A report card that states "see you in 5 weeks" at pickup, sent to every client, moves a few more to book on the spot. If 3 more clients a month prebook than before: most would have booked later anyway; if one would not, that is about $70 kept.
- **Upsell record.** "Teeth declined" and "offer de-shed next time" in the record means the offer is made next visit. Two accepted add-ons a month at $12 is $24.

Total in the region of $150 a month for a solo groomer, or $130-$150 after the assistant, most of it from rebooking and correctly priced slots. The record also protects you: a dated note that matting was scored 2 and the owner agreed by text to a $20 charge before the work helps in a price dispute.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Note filed against the wrong dog | Name not said first, or two dogs in one message | One dog per message; name and breed first |
| "5F" recorded as "7F" | Dryer noise | Dictate with dryers off; the `CHECK:` rule catches only odd values, not plausible wrong ones. Read the numbers every time |
| AI adds a service you did not do | Prompt edited, or a free-tier model drifting | Keep "use ONLY what I said"; spot-check five records a week |
| Owner message mentions a "skin infection" | Diagnosis language | The prompt forbids naming conditions; never remove that line |
| Incident written up as a cheerful report card | Incident said casually | The `OWNER MUST CALL` rule; and follow the [incident protocol](../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md), keeping the raw transcript |
| Client names and health observations in a personal AI account | Privacy | Use first name and pet name only, turn off model training or use a business plan: [privacy file](../risks-and-compliance/privacy-and-client-data.md) |
| Records live only in a chat history | Nothing pasted | Level 1 is not done until OUTPUT 1 is in the pet's record |
| Zapier bill jumps | Level 2 at salon volume | Watch task usage in week one; drop to Level 1 or move this workflow to Make |

## The no-automation manual version

Open the pet's note field in your grooming app, tap the keyboard microphone, and speak the seven fields in order: style, coat, observations, behavior, services, time and price, next time. No AI, no cleanup, nothing to pay for. Say the report card to the owner's face at pickup. This captures most of the record value; what it misses is the written message.

## How a groomer makes money with this

- Start with Level 1 tomorrow morning: one saved prompt, one microphone tap per dog.
- Always say time taken and next interval. Those two fields are the ones that change revenue, through correct slot lengths and correct cadence.
- Send the report card before the owner has driven home, with the next-visit week in it. Then ask for the booking.
- Review a week of `declined` lines every Friday and turn them into next-visit offers. Read the `FLAGS` lines too, but never sell on them: check that the owner was told and pointed to a vet.
- Never let AI write the incident message or report. Facts, same day, in your own words, with your original dictated note kept.
