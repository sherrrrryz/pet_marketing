---
title: Brand voice setup — the voice card and facts sheet that make AI copy usable
domain: ai
type: generative-copywriting
angle: brand-voice-setup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, channel-by-channel-prompts.md, editing-ai-copy-to-sound-human.md, model-comparison-for-copy.md, ../../prompt-library/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../02-pet-grooming/service-menu/menu-architecture.md, ../../../03-pet-marketing/grooming-offers/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/text-and-dm-templates.md, ../../../03-pet-marketing/brand-identity-and-naming/brand-voice.md, ../../../06-skills/content-and-copy/tribe-ai--brand-voice.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Brand voice setup

An LLM with no instructions writes for the average business on the internet. That is why untouched AI copy for a groomer comes out as "pamper your furry friend with our premium spa experience". The fix is two short documents that you write once and attach to every request:

- **Voice card**: how you sound. One page.
- **Facts sheet**: what is true about your business. One page. The model is not allowed to state anything that is not on it.

Total setup is about 30-45 minutes. Everything else in this folder assumes both exist.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1: gather raw material (10 minutes)

Collect 5-10 real samples of how you already talk to clients. Real is the point; do not polish them.

- 5 texts you sent clients that got a warm reply (remove phone numbers and surnames)
- 2-3 of your own review replies or Facebook posts that you wrote yourself
- Your current price list or menu
- 5 Google reviews where clients describe you in their own words. Their words tell you what they value, and those words belong in your copy.

Privacy: strip client surnames, phone numbers, addresses and anything medical about a pet's owner before pasting into a consumer AI tool. Detail in [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## Step 2: let the model interview you (10 minutes)

Paste this into ChatGPT, Claude or Gemini. Answer by voice dictation if you hate typing; rambling answers work fine.

```text
You are helping me build a brand voice card for my pet grooming business.
Interview me one question at a time. Ask 12 questions total, wait for each answer.
Cover: who my best clients are, what they thank me for, what I refuse to do,
what makes me different from the shop down the road, how I talk at drop-off
and pick-up, words I use for dogs and owners, words I hate, how I handle bad
news (matting, a nick, a late van), my humor level, and one story that shows
how I work.
Do not suggest answers. Do not summarize until I say "done".
```

## Step 3: generate the voice card (5 minutes)

```text
Here are real samples of my writing and 5 client reviews:
[PASTE SAMPLES]

Using my interview answers and these samples, write a one-page voice card with
exactly these sections:
1. Who we are in 2 sentences (plain, no slogans)
2. Who we write to (one specific client, described like a person)
3. Voice in 4 traits, each as "We are X, not Y" with a one-line example
4. Words and phrases we use (15, taken from my samples and the reviews)
5. Words and phrases we never use (15)
6. Sentence rules (length, contractions, emoji, exclamation marks, how we name pets)
7. How we deliver bad news (one worked example)
8. Three sample lines: a text, a headline, a sign-off

Base every item on my samples. If the samples do not support something, leave
it out instead of guessing.
```

### What a finished voice card looks like

Example for a fictional 3-groomer salon, "Maple Street Grooming" in Columbus, Ohio.

| Section | Content |
|---|---|
| Who we are | A 3-groomer salon on Maple Street. We groom about 110 dogs a week and most of them have been coming for years. |
| Who we write to | Dana, 38, has a 4-year-old goldendoodle named Biscuit, works full time, feels guilty when he gets matted, wants someone to just tell her what schedule to keep. |
| Voice traits | Straight, not salesy ("He needs to come every 6 weeks, not 10"). Warm, not gushy (no "fur baby"). Practical, not fancy (prices and times in plain numbers). Calm about problems, not defensive. |
| Words we use | groom, haircut, bath, coat, mats, comfortable, schedule, on the books, drop-off, pick-up, "your dog" or the dog's name, "our groomers" by first name |
| Words we never use | pamper, pawsome, fur baby, furry friend, luxury, premium, spa-like, elevate, tailored, unleash, transform, "we understand that", "look no further", "in today's busy world", "your pet deserves" |
| Sentence rules | Mostly under 15 words. Contractions always. One emoji maximum in texts, none in emails or on the website. No exclamation marks in anything about money or policy. Always use the dog's name when we know it. |
| Bad news | Say what we found, what we did, what it costs, what prevents it next time. "Biscuit had tight mats behind both ears. As you agreed by text, we clipped them short so they would not pull. No extra charge today. Brushing behind the ears twice a week will keep them from coming back." |
| Sample lines | Text: "Hi Dana, it's Jen at Maple Street Grooming. Biscuit is due for his 6-week groom. Thu 2:30 or Sat 11:00? Any health change or bite since? Reply STOP to opt out" Headline: "Grooming on Maple Street. Same groomer every visit." (only if always true) Sign-off: "See you at drop-off, Jen" |

The "never use" list does more work than any other section. Models reach for the same pet-industry clichés every time, and a banned list is the cheapest way to stop them.

## Step 4: write the facts sheet (10 minutes)

The facts sheet stops invented details. Type it yourself; do not let the model draft it.

```text
FACTS SHEET — the only facts you may state about this business
Name / address / service area:
Phone / booking link:
Hours:
Team: first names, years grooming, real certifications only
Services and prices (or "from $X"): 
Add-ons and prices:
Policies: deposit, cancellation window, late fee, vaccination requirement, matting
Current offer and its end date:
What we do NOT do (e.g. no cats, no dogs over 90 lb, no sedation, no anal glands):
Typical wait for a new client:
Before any time is given: new pets, ask about bites, health, age, vaccines, mats;
  regulars, ask about any change in health, or any bite, since last time
Hurt or ill pet, or a mat around a leg, tail, ear or neck: vet now, no booking
Proof we can cite: review count and rating as of [date], years open
Claims we must never make: medical or health claims, "anesthesia-free dental
cleaning", "hypoallergenic", "guaranteed", "best in [city]", "certified" unless listed above
```

The last line matters legally. A groomer who advertises teeth cleaning with instruments can run into the state veterinary practice act: California's Veterinary Medical Board has treated cleaning teeth with dental instruments as the practice of veterinary medicine and cited groomers for it ([Capitol Weekly](https://capitolweekly.net/veterinary-board-to-groomers-drop-the-dental-scaler/)). "Teeth brushing" is the safe wording in most states; check your own state's board. More in [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).

## Step 5: load both into your tool

| Tool | Where it goes | Free plan? (as of Dec 2026) |
|---|---|---|
| ChatGPT | Create a Project, paste both documents into the project instructions or upload as files | Yes. Projects are on the free plan with a 5-file cap per project ([OpenAI help](https://help.openai.com/en/articles/10169521-how-to-use-projects-in-chatgpt)) |
| Claude | Create a Project, add both as project knowledge and a short instruction | Yes. Free accounts can create up to five projects ([Claude support](https://support.claude.com/en/articles/9517075-what-are-projects.md)) |
| Gemini | Skills, which replaced Gems on personal accounts; Gems were removed on 17 Dec 2026 ([Google help](https://support.google.com/gemini/answer/18560919?hl=en); [9to5Google](https://9to5google.com/2026/09/30/gemini-skills-free/)) | Yes, reported as free |
| Email or grooming software AI writer | Most have no place to store a voice card. Paste the short version below into each prompt | Varies |

Standing instruction to save with the documents:

```text
Write all copy for [BUSINESS] using the attached voice card.
State only facts found in the attached facts sheet. If a fact you need is
missing, write [NEED: what is missing] instead of inventing it.
Never use a word from the "never use" list. No em dashes. No rhetorical
questions as openers. Give me 3 options for anything under 50 words.
Tell me the character count for texts, ad headlines and GBP posts.
Every marketing text names the business and ends "Reply STOP to opt out".
Every marketing email keeps our postal address and the unsubscribe link.
Any message that offers a regular a time asks "Any health change or bite since?"
New pets get questions on bites, health, age and vaccines before any time.
Any reply about a hurt or ill pet says to call a vet now and offers no time.
Never cut these to save space.
```

Short version for tools with no memory (keep the last line even if you must cut):

```text
Voice: plain, warm, direct. Short sentences, contractions, dog's name when known.
Never say: pamper, fur baby, furry friend, premium, luxury, pawsome, elevate.
Facts: [name], [area], [hours], [booking link], [offer + end date].
Do not invent prices, credentials or claims. Mark gaps as [NEED: ...].
Always: texts name the business, end "Reply STOP to opt out", and ask about health changes and bites before any time. Hurt or ill pet: call a vet now, no time.
```

## Step 6: test it

Ask for the same piece twice: once in a blank chat, once inside the project. Read both aloud. If you cannot tell which is which, the voice card is too vague; add more banned words and more real samples. Then ask a staff member which one "sounds like us". Fix the card, not the output.

## Maintenance

- Update the facts sheet whenever prices, hours or the current offer change. A stale facts sheet is how an expired promo ends up in next month's email.
- Add to the banned list every time you delete the same word twice.
- Multi-location: one voice card for the brand, one facts sheet per location. See [by-business-type.md](by-business-type.md).

Decide the voice first with the grooming [brand voice](../../../03-pet-marketing/brand-identity-and-naming/brand-voice.md) page, then encode it here or with a packaged [brand voice skill](../../../06-skills/content-and-copy/tribe-ai--brand-voice.md).

## How a groomer makes money with this

- Spend 30-45 minutes once. After that, a rebooking text or GBP post needs about a 2-minute edit instead of a 15-minute rewrite. At 8 pieces a week that is roughly 1.5-2 hours saved weekly (unsourced estimate); that is six to nine hours a month, worth cash only if you book dogs into them; otherwise it is time off.
- Put the client's own review words into your headline. If six reviews say "same groomer every time", that phrase is your differentiator and it costs nothing to use, as long as it is always true.
- Use the facts sheet's "claims we never make" line to keep AI drafts away from health and dental claims that invite a state board complaint.
- Hand the voice card to front-desk staff as well. It doubles as a texting style guide for humans.
