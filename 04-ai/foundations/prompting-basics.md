---
title: Prompting basics - how a groomer gets usable answers from an AI assistant
domain: ai
type: foundations
angle: prompting-basics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, context-and-memory.md, limits-and-hallucination.md, playbook.md, ../prompt-library/_overview.md, ../ai-x-marketing/generative-copywriting/_overview.md, ../ai-x-marketing/ai-review-management/_overview.md, ../../02-pet-grooming/pricing/price-increase-playbook.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../06-skills/strategy-and-planning/anthropic-small-business--marketing-monday.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompting basics

A prompt is the instruction you give an assistant. Current models are good enough that clever wording matters little. What matters is whether you told it the things a stranger would need to know to do the job. This file gives one framework, the five habits that carry most of the benefit, and ten starter prompts written for a grooming business. The full collection is in [../prompt-library/_overview.md](../prompt-library/_overview.md); this file teaches the method so you can write your own.

Everything here is from practice, not from a study. Treat ratios and time figures as unsourced estimates.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The brief-a-new-hire test

Before sending a prompt, ask: if I handed this note to a smart temp who started today, could they do it without asking me anything? If not, the assistant will guess, and its guesses are generic.

## The framework: GROOM

| Letter | Put in the prompt | Example |
|---|---|---|
| **G - Goal** | What this is for and what success looks like | "I want lapsed clients to rebook before Easter" |
| **R - Reader** | Who will read the output | "Existing clients who agreed to our marketing texts and have not been in for 10+ weeks" |
| **O - Our facts** | Prices, policies, names, dates, constraints. The part it cannot know | "Full groom small dog $68. Openings Tue-Thu next two weeks. No discounts" |
| **O - Output** | Format, length, number of options, tone | "3 text messages under 300 characters each, warm, no emojis, sign off 'Dana at Wag & Wash'" |
| **M - Must-not** | What to avoid, and what to do when it lacks a fact | "Do not invent prices or offers. If something is missing, ask me before writing" |

You do not need all five every time. "O - Our facts" and "M - Must-not" are the two that prevent expensive mistakes.

### Before and after

Weak: `write a text to get old customers back`

Strong:

```text
Goal: get clients who have not visited in 10+ weeks to rebook in the next 14 days.
Reader: existing clients of a small-dog salon who agreed to marketing texts; they
know us and like us.
Facts: we are Wag & Wash in Mesa AZ. I'm Dana, the owner. Openings Tue-Thu
for the next two weeks. Full groom small dog $68. No discount; instead we will
add a free teeth-brushing ($10 value) for bookings made by Friday.
Output: 3 different texts, each under 300 characters, first-name and dog-name
placeholders as {first} and {dog}. Warm, plain, no exclamation marks, no emojis.
Name the business. Ask "Any health change or bite since last time?" and say
"Reply with that and I'll text you times."
Must not: no guilt-tripping, no health claims about overdue grooming, do not
invent any other offer. Marketing texts need consent, so add "Reply STOP to opt
out" to each.
```

The second prompt takes 90 seconds to write and produces something you can send after one read, to clients who agreed to marketing texts and have not opted out. Texting consent rules are summarized in [../risks-and-compliance/tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## Five habits that carry most of the benefit

1. **Paste the source, do not describe it.** Paste the actual review, the actual email, the actual price list, with client names, phone numbers and addresses removed. "A client complained about a nick" gets a template; the pasted complaint gets a reply that answers what she said.
2. **Show one example of your voice.** Paste two texts or one newsletter you wrote and say "match this voice". This beats any adjective such as "friendly".
3. **Ask for options, then edit.** "Give me 5 subject lines" then "more like number 3, shorter". Iterating twice is normal. If the third round is still off, start a fresh chat with a better brief instead of arguing.
4. **Make it ask you questions first.** Add: "Before you write, ask me up to 5 questions about anything you need." This is the fastest way to a good price-increase letter or policy.
5. **Make it check itself.** After a draft: "List every factual claim in this draft and mark which ones came from me and which you assumed." Anything it assumed, you verify or delete. More in [limits-and-hallucination.md](limits-and-hallucination.md).

Things that no longer matter much: saying "you are an expert", typing in capitals, promising a tip, long role-play preambles. A plain role line is fine when it sets the audience ("you are helping the owner of a mobile grooming business"), but facts beat flattery.

## Talk instead of typing

With wet hands, use voice. Every major assistant app has dictation or a voice mode. Speak for 60 seconds between dogs:

> "Draft a text to a client. Bailey, the cocker, was matted behind both ears and in the armpits today so, after she said yes by text, we clipped those areas shorter than usual. No skin irritation that we saw. Suggest she books every five weeks instead of eight and brushes behind the ears twice a week. Kind, not preachy, under 500 characters."

A rambling spoken brief with real facts beats a tidy typed one without them.

## Ten starter prompts

Replace the bracketed parts. Each assumes you have pasted or saved the fact sheet from [context-and-memory.md](context-and-memory.md).

**1. Review reply (positive or negative)**
```text
Here is a Google review of my grooming business: [paste].
Write a reply under 80 words in my voice (see fact sheet). Thank them by first
name, mention the dog if named, do not offer discounts, do not confirm any
detail of the visit that is not in the review. If the review alleges an injury
or illness, do not draft a reply: say "OWNER MUST WRITE THIS ONE".
```

**2. Rebooking nudge**
```text
Write 3 versions of a rebooking text for a client who agreed to marketing
texts, whose [breed] is due in [n] weeks. Under 250 characters, includes {first}, {dog} and my business name
[name], asks "Any health change or bite since last time?", and ends
"Reply STOP to opt out."
```
This is a marketing text: send it only to clients who agreed to them, 10am to 7pm Monday to Saturday, never on a legal holiday.

**3. Price increase notice**
```text
I am raising prices on [date]. Old and new prices: [list]. Last increase: [date].
Reasons I am willing to state: [costs / wages / none].
Clients get 30 to 60 days' notice, and the visit date decides the price. If
[date] is less than 30 days away, tell me and stop. State only reasons I gave
you. Ask me up to 5 questions, then write (a) a 120-word email, (b) a 300-character
text with my business name and no offer or booking invitation, (c) a 2-sentence script for the front desk. Confident, grateful, no apology.
```
Written quotes from the last 30 days, prepaid packages and written price locks keep the old price; auto-renewing memberships follow [state notice rules](../../03-pet-marketing/memberships-and-subscriptions/legal-and-cancellation.md). Strategy for the increase itself: [../../02-pet-grooming/pricing/price-increase-playbook.md](../../02-pet-grooming/pricing/price-increase-playbook.md).

**4. Report card / pickup note**
```text
From these notes: [dictated notes], write a 4-sentence pickup note for the
owner: what we did, one thing we noticed, one home-care tip, when to rebook.
Do not diagnose anything; if I mentioned skin, ears, lumps or teeth, say
"we recommend mentioning this to your vet". If I mentioned a cut, any injury or
a pet in trouble, write no note: tell me to phone a vet if needed, then the owner, now.
```
Not for anything urgent (bleeding, collapse, a seizure, cannot stand, trouble breathing, a hurt or squinting eye): phone a vet, then the owner, at once. A nick or injury in your care, even a small one, is a phone call before pickup, not a note.

**5. Policy rewrite**
```text
Here is my no-show and late-cancel policy: [paste]. Rewrite it in plain
English at a 6th-grade reading level, under 120 words, firm but polite.
Then list any loophole a client could argue. Flag it if the policy does not
waive the first miss, charges more than 50%, charges when the pet was ill or
has died, or lacks a line where the client agrees in writing.
```

**6. Weekly numbers**
```text
Attached is this week's appointment export, with names, phones, emails and
addresses removed. Calculate: revenue, number of
grooms, average ticket, no-shows, rebooking rate (clients who left with a next
appointment), revenue per groomer. Show the arithmetic. Then tell me the one
number that changed most versus last week's file and a likely reason.
```

**7. Social batch**
```text
Here are 6 photos I took this week with a one-line note on each: [notes].
Write a caption for each: under 40 words, one specific detail about the dog,
one soft call to action a week, no hashtag walls (max 3 local hashtags).
```
Use only photos whose owners gave a written yes to posting; paid ads need a separate yes.

**8. Job ad**
```text
Write a job ad for a [bather / groomer] at my shop. Pay: [range and structure].
Hours: [x]. What is good about working here: [3 true things]. What is hard:
[1 true thing]. 200 words, honest, no "rockstar" language.
```

**9. Difficult conversation rehearsal**
```text
Play a client who is upset that I charged a $25 dematting fee she did not
expect. Stay in character and push back twice. After I respond three times,
step out of character and tell me what I did well and what to change.
```

**10. Decision helper**
```text
I am deciding whether to [add a bather at $17/hour, 25 hours a week]. Current
numbers: [paste]. Ask me what you need, then lay out the break-even in dogs per
week, the best case, the worst case, and what you would want to know that I
have not told you. Do not make the decision for me.
```

## When the answer is bad: a 60-second diagnosis

| Symptom | Likely cause | Fix |
|---|---|---|
| Generic, could be any business | Missing facts | Add the fact sheet or paste the source |
| Too long, too polished, "delighted to" | No voice example, no length limit | Paste two of your own messages; set a character limit |
| Confidently wrong fact | Answered from memory | "Search the web and cite sources", or supply the fact yourself |
| Ignored an instruction | Buried in a long prompt, or a long chat has drifted | Put the rule last and repeat it; or start a new chat |
| Invented a detail (an offer, a time, a policy) | No must-not line | Add "do not invent; ask me" and re-run |
| Shallow analysis | Fast model | Switch to the top model or thinking mode ([model-families-and-assistants.md](model-families-and-assistants.md)) |

## Save what works

A prompt that produced a good result is an asset. Keep a note called "Prompts that work" with the prompt, the date and a sample output. After a month you will have 8-12 that cover most weekly writing. Then promote them into a project or skill so staff use the same ones: see [context-and-memory.md](context-and-memory.md) and, for packaged versions, [../../06-skills/strategy-and-planning/anthropic-small-business--marketing-monday.md](../../06-skills/strategy-and-planning/anthropic-small-business--marketing-monday.md).

## How a groomer makes money with this

1. **Write the rebooking prompt (number 2) today and send the result to clients 8+ weeks out who agreed to marketing texts; email or call the rest, except anyone who opted out, has a complaint open or has lost the pet.** Worked example, 3-groomer salon: 60 lapsed clients texted, 8 rebook (13%, an optimistic unsourced estimate; plan on 3-8% if most have been gone for months) at a $72 average ticket = $576 in sales from about 30 minutes of work. If half of them return to a six-week cycle, that is roughly 4 clients x 8 visits x $72 = about $2,300 a year. The salon keeps about 43% of both: roughly $250 and $1,000.
2. **Use prompt 3 before your next price increase, 30 to 60 days ahead.** A clear, unapologetic notice is what lets a $5 increase stick. On 480 grooms a month that is $2,400 a month in sales, about $1,100 after commission, payroll cost and card fees if nobody leaves, and the letter is the cheapest part of it.
3. **Reply to every review within 24 hours using prompt 1.** Ten replies take about ten minutes instead of an hour.
4. **Run prompt 6 every Monday.** Owners who look at average ticket and rebooking rate weekly catch a slipping number in one week instead of one quarter.
5. **Standardize.** Once a prompt works, every staff member uses the saved version. Consistency in what clients are told about fees and policies prevents refunds and arguments.
