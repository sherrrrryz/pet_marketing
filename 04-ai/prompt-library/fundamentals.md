---
title: How to use the prompt library - anatomy of a good prompt, where to save it, how to fix a bad answer
domain: ai
type: prompt-library
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, setup-prompts.md, mistakes-and-failure-modes.md, by-business-type.md, ../foundations/_overview.md, ../tools-landscape/_overview.md, ../no-code-workflows/setup-and-tools.md, ../risks-and-compliance/privacy-and-client-data.md, ../adoption-roadmap/_overview.md, ../../06-skills/content-and-copy/, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# How to use the prompt library

A prompt is a written briefing to someone capable who knows nothing about your shop. The quality of the answer follows the quality of the briefing. This file explains how the prompts in this library are built, so you can fix one that is not working and write your own.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What you need

| Item | Detail |
|---|---|
| A chat tool | ChatGPT, Claude, Gemini or Microsoft Copilot all work with these prompts. Paid consumer plans were about $20 a month each as of Dec 2026; current prices, read on the vendor pages, are in [general assistants](../tools-landscape/general-assistants.md). Free tiers work for most text prompts with lower limits |
| A place to save context | A Project (ChatGPT, Claude) or a skill (Gemini) that stores your standing instructions, so you paste the business profile once. If your tool lacks this, keep a notes file |
| The phone app with voice | Dictating between dogs is how solo groomers actually use this |
| 90 minutes once | For [setup-prompts.md](setup-prompts.md) |

One paid tool is enough. Which one matters far less than whether your profile is saved in it.

## The five parts of every prompt here

| Part | What it does | Example from the library |
|---|---|---|
| Situation | Who is reading the result and why | "The reader is a pet owner searching on a phone for a groomer near..." |
| Task | The one thing to produce | "Write a three-message win-back sequence" |
| Material | Your facts, pasted in [BRACKETS] | The review, the schedule, the notes |
| Shape | Length, format, tone | "Under 320 characters", "a table", "in my VOICE" |
| When unsure | What to do about gaps | "Where I have not given you the answer, write OWNER TO ANSWER" |

The last part is the one people leave out, and it is what stops invented prices and policies. A model fills silence with something plausible. Telling it to ask, or to mark the gap, costs one sentence.

Things that do not help: typing in capitals, "you are a world-class marketing expert", threats or tips, and long lists of "do not". Plain explanation of the situation and the reason behind each request works better with current models. A reason lets the model handle cases you did not list: "under 300 characters because it is a text message" gets better results than "KEEP IT SHORT".

## Bad prompt, good prompt

Bad: `Write a text to get old clients back.`

What you get: "Hi [Name]! We miss your furry friend! Book now for 20% off!" Generic, a discount you did not want, no opt-out.

Good (MKT-09, shortened): says who the clients are (lapsed X weeks, opted in), what each of three messages does, that the first has no discount, the merge fields, the character limit and the opt-out line. The model has no decisions left to guess.

The difference is about 90 extra words typed once.

## Follow-up lines that fix most answers

Do not start over when the first answer is off. Reply in the same chat:

| Problem | Say this |
|---|---|
| Too long | "Cut this to [N] words. Keep the price, the two times, any health, bite or call-your-vet line, my business name, any terms, and any opt-out line, postal address or unsubscribe link." |
| Too salesy | "Less sales, more neighbour. Remove every exclamation mark but one." |
| Does not sound like me | "Compare this with my VOICE card and rewrite the lines that do not match. Show which ones you changed." |
| Generic | "Replace every sentence that could apply to any groomer with something specific from PROFILE, or delete it. Keep prices, terms, the opt-out line and any health, bite or call-your-vet line." |
| Might be wrong | "List every fact, price and number in this draft and where each came from. Mark any you inferred." |
| I do not know what I want | "Give me three different versions and say who each one suits." |
| Good, want it again | "Turn what we just did into a reusable prompt with [BRACKETS] for the parts that change." |
| Math | "Show each calculation step. Then check the total a second way." |

For anything a client will see, finish with SET-11 (the draft checker in [setup-prompts.md](setup-prompts.md)).

## Where finished outputs should live

The prompt is the factory; the edited output is the product. A reply you will send 200 times should not be regenerated 200 times.

| Output | Save it in | Why |
|---|---|---|
| Inquiry, reminder, no-show, rebook texts | Canned replies or message templates in your grooming software; text replacement on your phone | One tap, consistent, and software merges the pet's name |
| Review request, win-back sequence | Automation in your grooming software or a workflow tool ([no-code-workflows](../no-code-workflows/setup-and-tools.md)) | Sends without you remembering. Review request: the same public link to every client. Win-back: only clients who agreed to marketing texts, 10am-7pm Monday to Saturday, no legal holidays, with opt-outs checked right before each message |
| SOPs, checklists | Printed and laminated at the station, plus a shared folder | Staff do not open a chat tool with wet hands |
| FAQ bank, service pages | Website and Google Business Profile | Works while you groom |
| Weekly review, pricing analysis | Run fresh each time | The inputs change |

Rough guide: if the inputs are the same every time, make a template. If the inputs change (this review, this schedule, this month's numbers), keep the prompt.

## What to paste and what never to paste

| Okay to paste | Strip first | Never |
|---|---|---|
| Your menu, policies, your own messages | Client lists: replace names with IDs, remove phone, email, address (SET-14) | Card numbers, bank statements with account numbers |
| Public reviews | Staff issues: first name only | Passwords, logins |
| Pet first name, breed, service notes | Applicant resumes: remove contact details | Anything a client told you in confidence |

Check your tool's data settings once: consumer plans may use chats for model training unless you turn that off. Settings for each tool are in [privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md).

## Chat prompt, automation or agent?

| You have | Use | Where to read |
|---|---|---|
| A task you do by hand a few times a week | A prompt from this library | This folder |
| The same message triggered by the same event every time | A template inside an automation | [no-code-workflows](../no-code-workflows/setup-and-tools.md) |
| Calls and chats to answer while your hands are busy | A purpose-built receptionist or chat product, fed by SET-08 and OPS-13 | [ai-receptionist-and-phone](../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md) |
| Multi-step jobs you want packaged and repeatable | Agent skills | [06-skills](../../06-skills/) |

Most single-location groomers get the bulk of the value from the first two rows.

## Where prompts do not help

- **Anything needing live facts about your business** (today's openings, whether Bella is vaccinated) unless you paste them or the tool is connected to your software.
- **Legal, tax and veterinary questions.** Use prompts to prepare questions, not to get answers you act on.
- **Tone-critical one-offs** like an injury call. Care for the pet first, then phone; use the prompt only for the written follow-up.
- **Replacing judgment about a dog.** No prompt knows that this particular schnauzer bites at the dryer.

## A 20-minute first session

1. Open your chat tool on your phone. Start a Project called "My salon".
2. Run SET-01 by voice (15 minutes). Paste the result into the Project instructions.
3. Run COM-01 on the last inquiry you received. Compare it with what you actually sent.
4. Save the better version as a canned reply.

That is one template that will be reused several times a week, and the profile that makes the next hundred prompts work.

## How a groomer makes money with this

- The money is in three places: faster replies to inquiries (more first bookings), consistent follow-up (more rebooks and win-backs), and pricing math you finally run (higher ticket). The prompts for each are mapped by business type in [by-business-type.md](by-business-type.md) and valued in [revenue-impact.md](revenue-impact.md).
- Save outputs as templates. A groomer who regenerates the same reminder text every day is spending time, not saving it.
- Add the "when unsure" line to every prompt you write. One invented price honoured at the counter costs more than a year of subscription.
- Keep to one tool and one saved profile for the first 90 days. Tool-hopping is the most common way owners spend $60 a month and get nothing; see [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).
