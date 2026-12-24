---
title: Prompts and templates for multi-location grooming chains
domain: ai
type: ai-multi-location-and-franchise-ops
angle: prompts-and-templates
applies_to: [multi-location]
revenue_lever: other
related: [_overview.md, location-benchmarking.md, brand-governance.md, local-pages-at-scale.md, centralized-ai-contact-center.md, ../../prompt-library/_overview.md, ../../ai-x-marketing/generative-copywriting/_overview.md, ../../ai-x-marketing/ai-review-management/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/mystery-shopping-program.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../../02-pet-grooming/unit-economics/kpi-dashboard.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates for multi-location grooming chains

Eight prompts that only make sense when you have more than one location. Single-shop prompts (review replies, posts, win-back texts) are in the master collection at [../../prompt-library/_overview.md](../../prompt-library/_overview.md). Each prompt works in ChatGPT, Claude or Gemini as of Dec 2026. Replace anything in [brackets]. Remove client names and phone numbers before pasting data; rules in [../../risks-and-compliance/privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

Two habits make all of them work better:

- Attach the brand file from [brand-governance.md](brand-governance.md) or keep it in the project's standing instructions.
- For anything with numbers, upload the CSV and tell the assistant to compute with its analysis tool, then spot-check one figure by hand.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Weekly location review

Use with the export described in [location-benchmarking.md](location-benchmarking.md).

```
You are the operations analyst for a [5]-location dog grooming chain.
Attached: one row per location per week for the last 4 weeks, with columns
[location, week, revenue, dogs, groomer_shifts, tickets_with_addon, checkouts,
checkouts_with_rebook, booked, no_shows, late_cancels, new_clients, discounts,
calls_in, calls_answered, new_reviews, avg_stars].

Use your code/analysis tool for all arithmetic. Do not estimate.

1. Build a table of 4-week rolling ratios per location: revenue per groomer
   shift, dogs per groomer shift, average ticket, add-on attach rate, rebook
   rate, no-show + late-cancel rate, new clients per week, call answer rate,
   discount rate.
2. For each ratio, show the group median and each location's distance from it.
3. Flag a gap only if it is larger than week-to-week swings in that location's
   own 4 weeks. Say "within normal variation" otherwise.
4. Name the single largest gap in annual contribution dollars. Assume
   [5,400] visits per location per year, [$34] contribution per visit and
   [$7.50] contribution per add-on. Show the calculation.
5. For that gap, list 3 possible causes: one data/ring-up cause, one
   software-setting cause, one behaviour cause. Say what I should check first.
6. Do not rank or name individual employees.
Output: the table, then at most 150 words of findings.
```

## 2. Manager coaching note

Run after you have verified the finding from prompt 1.

```
Write a note from me ([owner first name]) to [manager first name], who runs
our [location] salon. Facts, verified by me:
- Their [metric] is [value]; the chain median is [value]; [best location] is
  at [value].
- What [best location] does differently: [describe the practice in one or two
  sentences, including exact wording staff use if relevant].
Ask them to try that practice for [2 weeks] and tell them we will look at the
number together on [date].
Tone: direct, respectful, peer to peer. No praise sandwich, no corporate
language, no exclamation marks. Under 120 words. One ask only.
```

Send it yourself, edited. Do not automate delivery.

## 3. Location data interview

For managers who will not fill in the data sheet in [local-pages-at-scale.md](local-pages-at-scale.md). Give them this prompt to use by voice on their phone.

```
Interview me to collect facts about the grooming salon I manage. Ask one
question at a time and wait for my answer. Cover, in this order: address and
how to find the entrance; parking; hours; who the groomers are, how long each
has groomed and what each is best at; which animals and sizes we take and what
we don't do; starting prices for our 5 most common grooms; how far ahead we are
booked; which neighborhoods most clients come from; the breeds we see most; the
3 questions people ask most at the desk; anything nearby worth mentioning; any
local groups we support.
If I am vague, ask one follow-up. Do not suggest answers.
When done, output a two-column table: field, my answer in my words. Mark
anything I skipped as MISSING.
```

## 4. Location page draft

```
Write the web page for our [location name] salon using ONLY the facts in the
table below and the attached brand file. If a fact you need is not in the
table, write [CHECK] in its place. Do not invent staff, prices, awards,
neighborhoods or reviews.

Structure:
- H1: [Brand] Dog Grooming in [neighborhood/city]
- Address, hours, phone as given, then one "Book at [location]" line
- About this salon (120-160 words): who runs it, who grooms here, what they
  are especially good at
- Getting here and drop-off (60-90 words)
- Services and starting prices at this location (table)
- Questions we hear at this salon (3 Q&As from the table)
- Leave a placeholder line: [POLICY BLOCK - inserted centrally]

Write plainly, second person, grade 7 reading level. No superlatives we cannot
prove. No "nestled", "furry friends" or "pamper".

[paste the location's data row]
```

## 5. Cross-page sameness check

```
Below are [3] location pages from the same grooming chain, separated by ===.
Ignore the block marked POLICY BLOCK.
1. List every sentence or near-sentence that appears on more than one page.
2. For each page, estimate the share of words that are unique to it.
3. For each duplicated sentence, propose a replacement for each page that uses
   a fact from that page's own content. If no local fact is available, say
   "needs local fact" rather than rephrasing.
```

Rephrasing a shared sentence three ways does not make it unique in any useful sense. The fix is a different fact.

## 6. Monthly brand check

```
Attached: (a) our brand file; (b) the last 30 days of Google posts, social
captions and review replies from [location], each with its date.
Compare every item to the brand file. Report ONLY problems, in this order:
1. Any price, discount, guarantee or policy statement that is not in the brand
   file or contradicts it. Quote the item.
2. Any health, medical or behaviour claim.
3. Any review reply, at any star rating, that argues, blames, names an employee or
   reveals details about the client or pet.
4. Tone problems, at most 3, each with a suggested rewrite.
If a category has no problems, write "none". End with the 3 corrections most
worth sending to the manager, one sentence each.
```

## 7. Call transcript scoring

Take names, phone numbers, emails and addresses out of each transcript before you upload it. For recorded and transcribed calls, where every caller was told at the start and consent rules allow recording ([../../risks-and-compliance/call-recording-consent.md](../../risks-and-compliance/call-recording-consent.md)). Works on human-answered and AI-answered calls alike.

```
First list every call about a hurt or sick pet, or a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots, and say whether the caller was
told to call a vet at once. Do not score those calls.
Score each other attached call transcript for a dog grooming salon against
this rubric. 1 point each:
1. Answered with brand and location name.
2. Asked the dog's name and breed or size before quoting.
3. Gave a price or range, or a clear reason why not, without being asked twice.
4. Asked first (new pet: bites, health, age, vaccines; regular: any change in
   health, or any bite, since last time), then offered a specific time. If an
   answer was worrying, give points 4 and 5 for offering NO time and passing
   it to the manager.
5. If the first offer did not work, offered a second time or another location.
6. Explained deposit / cancellation policy correctly per the brand file.
7. Confirmed the caller's phone number for a text confirmation.
8. Call ended with a booking, a scheduled callback or a stated reason for
   neither.
Output a table: call id, location, score out of 8, booked (y/n), one-line
note. Then per location: average score, booking rate, and the rubric item
missed most often. Do not name staff. Say if fewer than 15 calls for a
location make its average unreliable.
```

Human mystery-shopping design is in [mystery-shopping-program.md](../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/mystery-shopping-program.md).

## 8. Review themes by location

```
Attached: Google reviews for [5] locations of one grooming chain, tagged by
location, last 12 months.
1. List themes that appear in complaints at one location but not the others.
   Give counts and one short paraphrased example each. Do not quote full
   reviews or include reviewer names.
2. List themes praised at one location but not the others.
3. For each location-specific complaint, say whether it is likely about
   people, process, facility or price.
4. Name one practice from the best-reviewed location that the others could
   copy, based only on what reviewers describe.
```

## Templates

### Knowledge-sheet update request (text to managers, monthly)

> Hi [name], monthly check. Reply with anything that changed at [location] since [date]: hours, holiday closures, groomers joined or left, price changes, services stopped or started, current lead time. "No changes" is a fine answer. Needed by Friday so the phone agent and website stay right.

### Overflow offer (for staff or agent; shops with one owner, or where the franchise agreement allows it)

> First ask. New pet: bites, health, age and vaccines. Regular: "Any change in health, or any bite, since last time?" Hurt or ill now: "Please call your vet or an emergency vet now." Any other yes goes to the manager, with no time offered. Then: "[Location A] is booked until the [date]. Our [Location B] salon on [street], about [N] minutes from you, has [day] at [time]. [Only if true: Same prices, same policies, and your dog's notes come with you.] Would you like that, or shall I hold the [date] at [Location A]?"

### Central agent identity and scope (first lines of the system prompt)

```
You answer phones for [Brand], a dog grooming company with [N] salons:
[list]. You are an AI assistant and you say so at the start of each call,
and that the call is recorded [delete if it is not].
You may: give hours, directions and policies from the knowledge sheet; quote
"from" prices from the sheet for the caller's location; book, move or cancel
appointments; offer another location of ours if the caller's is full.
New client or new pet: before offering any time, ask about bites, health, age and
vaccines. Take the booking as a request; [manager name] reads the answers and
confirms it. If there is a bite, a health problem or missing vaccines, offer no time.
Existing client: before you book or move, ask "any change in health, or any bite, since
last time?" If yes, offer no time; [manager name] calls back.
If a pet has died, say you are sorry, offer nothing, and tell the salon so messages stop.
You may not: quote prices not on the sheet; diagnose skin, health or behaviour
issues; promise a specific groomer who is not on that day's calendar; discuss
refunds, injuries or complaints. Transfer those to the location's back line
with a one-sentence summary.
If a pet is hurt, unwell, struggling to breathe, having a seizure, cannot stand or has collapsed, say first:
"Please call your vet or an emergency vet now." Then connect the caller to
[on-call manager mobile], day or night. Never just take a message.
If the caller mentions a mat circling a leg, tail, ear or neck, or sores, swelling, a bad
smell or maggots, say "Please have a vet see this first; we can't clip it." Offer no time
and alert [manager name].
If you do not know, say "I'll have the salon confirm that by text" and log it.
```

Whether and how the agent must disclose that it is an AI depends on the state: [../../risks-and-compliance/ai-disclosure-laws-by-state.md](../../risks-and-compliance/ai-disclosure-laws-by-state.md). Disclosing on every call is the simple, safe default. Full call-flow design: [../ai-receptionist-and-phone/call-flow-and-script-design.md](../ai-receptionist-and-phone/call-flow-and-script-design.md).

### Franchisee AI results one-pager (franchisor pilot)

| Field | Pilot unit | Before (4 wks) | After (4 wks) |
|---|---|---|---|
| Call answer rate | | | |
| Bookings from after-hours / overflow | | | |
| New clients | | | |
| Contribution from recovered bookings ($34 x visits) | | | |
| Tool cost for the period | | | |
| Net | | | |
| Wrong-location or wrong-price incidents | | | |
| Franchisee comment (their words) | | | |

## How a groomer makes money with this

- Save prompts 1 and 2 in a shared project and run them every Monday. That pair is the scorecard routine and the most valuable 30 minutes in this folder.
- Use prompt 3 to get location facts out of busy managers by voice, then prompts 4 and 5 to publish pages that are different because the facts are.
- Run prompt 6 monthly and send three corrections per location.
- Score 20 calls per location per month with prompt 7. The item missed most often, usually "offered a second time or another location," is your next training topic.
- Keep the whole overflow script, questions first, taped at every front desk even if you never buy a phone agent.
