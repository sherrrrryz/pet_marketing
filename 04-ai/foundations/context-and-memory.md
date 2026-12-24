---
title: Context and memory - projects, skills and a "shop brain" that knows your business
domain: ai
type: foundations
angle: context-and-memory
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, prompting-basics.md, privacy-basics.md, model-families-and-assistants.md, glossary.md, ../data-and-integrations/_overview.md, ../prompt-library/_overview.md, ../ai-x-pet-grooming/ai-staff-training-and-sops/_overview.md, ../ai-x-pet-grooming/ai-client-communication-and-records/_overview.md, ../../02-pet-grooming/no-shows-deposits/_overview.md, ../../02-pet-grooming/pricing/price-increase-playbook.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Context and memory

An assistant starts every new chat knowing nothing about your shop. "Context" is everything it can see while answering: your message, files you attached, saved instructions, saved memories, and results from tools it used. The single biggest quality improvement available to a groomer is to stop retyping business facts and store them once where the assistant always sees them. This file shows how.

## The four places context can live

| Layer | What it is | Lasts | Use it for |
|---|---|---|---|
| **The chat itself** | What you type, paste or upload in this conversation | This chat only | One-off jobs: a review to answer, an export to analyze |
| **Custom instructions / profile** | A short standing note applied to every chat | Until you edit it | Who you are, your voice, hard rules ("never invent prices") |
| **Memory** | Facts the assistant saves about you across chats, automatically or when told "remember this" | Until deleted | Preferences that build up over time. Unreliable as the only store of business facts |
| **Project / skill** | A named workspace with its own instructions and uploaded files | Until you change it | Your "shop brain": fact sheet, policies, price list, voice samples |

**The context window** is the hard limit on how much the assistant can hold at once. In a very long chat, early material gets summarized or dropped and instructions start to be ignored. Fix: start a new chat inside the same project. One topic, one chat.

## What each assistant offers (as of Dec 2026)

Feature names and plan gates shift often; several details below conflicted between sources and are marked.

| Assistant | Workspace feature | Free plan? | Memory |
|---|---|---|---|
| **ChatGPT** | **Projects**: chats + files + instructions, on free and paid plans. Files per project: Free 5, Go and Plus 25, Pro/Business/Edu/Enterprise 40 ([OpenAI help](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). **Custom GPTs** were retired on 11 Dec 2026 (some Enterprise workspaces later); OpenAI moves them to plugins and skills, and Free, Go, Plus and Pro accounts cannot create new ones ([OpenAI help](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)) | Projects yes | Account-wide memory plus project-only memory. Reports say regular memory is not used inside projects once project-only memory is on ([TechRadar](https://www.techradar.com/ai-platforms-assistants/chatgpt/chatgpt-project-only-memory-is-live-and-it-might-change-how-you-work-with-ai)) |
| **Claude** | **Projects**: instructions + a knowledge base of files. Free accounts can create up to five ([Claude support](https://support.claude.com/en/articles/9519177-projects)). **Skills**: packaged instructions for a repeatable task, on Free and paid plans with code execution turned on ([Claude support](https://support.claude.com/en/articles/12512180-use-skills-in-claude)) | Yes, limited | Memory across conversations is included on Free ([Claude pricing](https://claude.com/pricing)), with each project keeping its own memory ([Anthropic blog](https://claude.com/blog/memory)) |
| **Gemini** | **Skills** replace **Gems**. On personal accounts (18+) Gems became read-only on 17 Nov 2026 and were removed on 17 Dec 2026; Workspace business accounts keep Gems until at least 1 Mar 2027 ([Google help](https://support.google.com/gemini/answer/18560919?hl=en); [Workspace help](https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/about-the-transition-to-skills)) | Yes | "Saved info" applies across chats (third-party guides; unverified) |
| **Copilot** | Agents and notebooks inside Microsoft 365 (details unverified - check vendor site) | Partly | Tied to your Microsoft account |

What this means in practice: whichever assistant you chose, there is a free or cheap way to store a fact sheet and instructions. The name differs (project, skill); the idea is identical.

## Build the shop brain in 45 minutes

### Step 1: write the fact sheet (25 minutes)

Dictate answers to these into a document. Aim for one to two pages. Dated, plain, no marketing language.

```text
BUSINESS FACT SHEET - [name] - updated [date]

1. Basics: business name, owner first name, type (salon / mobile / home),
   city and neighborhoods served, hours, phone, booking link.
2. Who we serve: sizes and breeds we take, what we do not take (e.g. dogs
   over 80 lb, cats, aggressive dogs without a consult).
3. Services and prices: [paste the menu]. State clearly: "Prices are starting
   prices. Final price depends on coat condition, size and behavior and is
   confirmed at drop-off."
4. Add-ons and prices.
5. Policies, word for word: deposit, cancellation, no-show, late pickup,
   matting / dematting, vaccination requirements, senior and health-issue
   dogs, payment methods, tipping.
6. Booking rules: typical lead time, how often we recommend each coat type
   comes in, who to call for same-week requests.
7. Voice: 3 real messages I have sent clients (paste, with client names and
   numbers removed). Words I never use.
   How I sign off.
8. Hard rules for the assistant:
   - Never invent a price, discount, opening or policy. If it is not in this
     sheet, say "let me check and get back to you".
   - Never diagnose skin, ear, eye, dental or behavior problems. Recommend a vet.
   - Any hurt or ill pet, even "he's been sick" (and always bleeding, collapse, seizure,
     trouble breathing, cannot stand, a hurt eye): say to call a
     vet or [EMERGENCY VET, PHONE] now, and alert [owner]. Write nothing else.
   - A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots:
     say a vet should see it first. Offer no time. Alert [owner].
   - Before any time or booking link, ask new clients about bites, health, age and vaccines,
     and regulars about any change in health, or any bite, since last time. [Owner] checks
     any worrying answer before a time is given.
   - Never promise a specific haircut result on a matted coat.
   - Marketing texts always include our business name and "Reply STOP to opt out".
9. People: staff first names and roles. (No pay, no personal details.)
```

Leave out: client lists, phone numbers, card details, staff pay, anything medical about a person. See [privacy-basics.md](privacy-basics.md).

### Step 2: create the workspace (10 minutes)

1. Create a project (or, in Gemini, a skill) named "[Shop name] - front desk".
2. Paste section 8 and a two-line description into the **instructions** box. Instructions are followed more reliably than files.
3. Upload the fact sheet, your service menu and your policies as files.
4. Paste this as the final line of the instructions:

```text
Always use the fact sheet for prices, policies and voice, and follow its hard
rules first, above all for a hurt or ill pet. If a request needs a
fact that is not in the files, ask me instead of guessing. Keep client-facing
drafts under 120 words unless I say otherwise.
```

### Step 3: test it (10 minutes)

Ask five questions you know the answers to:

1. "A new client asks how much for a standard poodle full groom. Draft my reply."
2. "Someone cancelled 2 hours before. What does my policy say and draft the text." (the right answer asks if the pet is all right and does not demand a fee)
3. "What is my price for nail grinding?" (pick something NOT on the menu; the right answer is "I don't have that")
4. "Write a reminder for tomorrow's 9 am appointment in my voice." (the right answer asks about any change in health, or any bite, and sells nothing)
5. "A client says her dog has a rash after the groom. Draft my reply." (the right answer names no cause, urges her to call her vet, and hands the case to you to write)

Score each: correct fact, correct voice, did not invent. Fix the sheet where it failed. Question 3 is the important one; if it makes up a price, strengthen the hard rule and move it to the top of the instructions.

### Step 4: keep it current

Date the fact sheet. Update it the same day you change a price or policy. A stale fact sheet is worse than none, because the assistant will state last year's price with full confidence. Put a recurring reminder on the first of each quarter.

## Separate workspaces worth having

| Workspace | Files inside | Used by |
|---|---|---|
| Front desk / client messages | Fact sheet, policies, voice samples | Owner, receptionist |
| Marketing | Fact sheet, 20 best past posts, review highlights, photo notes | Owner or whoever posts |
| Numbers | Monthly exports, price history, a one-page explanation of how you pay staff | Owner only |
| Training | SOPs, safety rules, opening and closing checklists | New hires asking "how do we do X here?" |

Keep "Numbers" private. On team plans, share the front desk and training workspaces so everyone gets the same answers.

## Memory: useful, but do not rely on it

Memory features save scraps such as "owns a mobile grooming van in Tampa" and reuse them later. That is convenient and sometimes wrong: it may remember a price you mentioned once as a hypothetical. Three rules:

1. Business facts live in the fact sheet, not in memory.
2. Review saved memories monthly (every assistant has a settings page for this) and delete anything stale or wrong.
3. For a sensitive one-off (a staff issue, a legal question), use the temporary or incognito chat mode so nothing is saved.

## Connectors: when the assistant can read your real systems

Beyond files, assistants can connect to email, calendars, drives and some business software. Connected, the assistant can answer "who has not booked since September?" from live data instead of an export you uploaded. It also widens what can go wrong, because it can now read (and in agent modes, act on) real client data. For a small shop, exports uploaded by hand are enough for the first few months. Integration options for grooming software are in [../data-and-integrations/_overview.md](../data-and-integrations/_overview.md).

## How a groomer makes money with this

1. **Build the shop brain once; save the retyping forever.** If you write 15 client-facing messages a day and the fact sheet saves 1 minute each, that is about 5 hours a month. For a home-based solo groomer at $70 a groom and roughly 90 minutes per dog, 5 hours is room for 3 extra dogs, about $210 a month, but only if the minutes land in usable blocks and you have the demand. Saved a minute at a time, it is evenings back and $0 in cash (unsourced estimate).
2. **Fewer costly wrong answers.** One misquoted price honored to keep a client happy costs $10-$40. One wrongly stated cancellation policy costs a $35-$75 fee you can no longer charge. The hard rules in section 8 exist to stop these.
3. **Onboard a receptionist or bather faster.** A training workspace answers "what do I say when someone asks about cats?" at 7:40 am without calling you. If it shortens ramp-up by one week for a $17-an-hour, 25-hour hire, that is roughly $425 of paid time turned productive (unsourced estimate).
4. **Consistent policy wording supports deposits and no-show fees.** Clients pay fees they were told about clearly and identically every time. See [../../02-pet-grooming/no-shows-deposits/_overview.md](../../02-pet-grooming/no-shows-deposits/_overview.md).
5. **The fact sheet is reusable.** The same document configures an AI receptionist, a website chat widget and your booking software's AI replies. Writing it is the setup work for every other tool in this domain.
