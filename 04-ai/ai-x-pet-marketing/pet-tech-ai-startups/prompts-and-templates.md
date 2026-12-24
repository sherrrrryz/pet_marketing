---
title: Prompts and templates for vetting pet tech startups, negotiating pilots and using their signals
domain: ai
type: pet-tech-ai-startups
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, mistakes-and-failure-modes.md, partnership-opportunities.md, vet-and-health-ai.md, wearables-and-devices.md, ../../prompt-library/_overview.md, ../../ai-x-marketing/ai-market-research/_overview.md, ../../tools-landscape/vendor-evaluation-checklist.md, ../../../03-pet-marketing/local-partnerships/outreach-scripts.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates, ../../../06-skills/research-and-competitive-intelligence]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates for dealing with pet tech startups

Eight copy-paste items. The prompts work in any general AI assistant that can search the web (ChatGPT, Claude, Gemini, Perplexity). Replace the text in [brackets]. The master prompt collection for the whole domain is in [prompt-library](../../prompt-library/_overview.md); the ones here are specific to judging and working with startups.

Two rules for every research prompt below:

1. Turn web search on. A model answering from memory will describe companies as they were a year or more ago, and will sometimes invent a funding round.
2. Open at least two of the links it gives you. If a number has no link, treat it as a guess.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Ten-minute startup vetting prompt

Use when a vendor emails you, or before any trial.

```
You are helping a small pet grooming business decide whether a software or
device vendor is safe to depend on. Search the web; do not answer from memory.

Vendor: [name and website]
What they want me to use it for: [e.g. online booking and client records]
My business: [solo mobile groomer / 4-groomer salon / 3 locations], US, [state]

Find and report, each with a source link and the date of the source:
1. Year founded, headquarters, approximate staff count.
2. Every funding round you can find: date, amount, lead investor. If sources
   disagree, show both figures. If you find none, say "none found".
3. Whether the amount was equity or debt.
4. Pricing as published by the vendor, and pricing shown on directories
   (Capterra, G2, GetApp). Flag any mismatch.
5. Number and recency of independent reviews. Quote nothing; summarize the
   top three complaints.
6. Any news of outages, shutdowns, acquisitions, layoffs or lawsuits.
7. What their terms of service say about data export and discontinuation
   notice. If you cannot read the terms, say so.

Then score the vendor against these ten yes/no questions and give a total:
[paste the ten questions from mistakes-and-failure-modes.md]

Mark every statement as CONFIRMED (linked source), VENDOR CLAIM, or NOT FOUND.
Do not fill gaps with assumptions. End with: safe as system of record /
safe as add-on only / experiment only.
```

What to check in the answer: the funding dates, and whether "CONFIRMED" items really link to something other than the vendor's own site.

## 2. Demo question sheet

Read these aloud on the sales call and write the answers down.

| # | Question | Answer you want |
|---|---|---|
| 1 | "Which features use AI, and what does each do in one sentence?" | Specific tasks, not "it's AI-powered" |
| 2 | "For a business my size, what did that feature produce last month? Bookings, calls answered, hours saved." | A number and a customer name |
| 3 | "May I call that customer?" | Yes |
| 4 | "Show me the export. All clients, pets, notes, vaccine dates, future appointments, text consents and opt-outs." | Done live on screen |
| 5 | "What is my card processing rate, all in?" | A percentage plus per-swipe fee, in writing |
| 6 | "If you are acquired or shut down, how much notice do I get?" | 60 days or more, in the terms |
| 7 | "What happens to my AI phone or chat agent if your service is down?" | Calls and messages fall through to my own phone |
| 8 | "When was your last funding round, and who led it?" | A date within 24 months, or evidence of profit |
| 9 | "Who else can see or train on my client data?" | Nobody outside the service; no selling of data |
| 10 | "Is the contract month-to-month?" | Yes |

More demo questions for booking platforms specifically: [mistakes-and-demo-questions.md](../../ai-x-pet-grooming/grooming-software-ai-features/mistakes-and-demo-questions.md).

## 3. Pilot-pricing email to an early-stage startup

```
Subject: Pilot customer in [city] - [salon name]

Hi [founder first name],

I run [salon name], a [4-groomer salon / mobile grooming van] in [city, state].
We groom about [90] dogs a week and have [600] active clients.

I'd like to trial [product] for [the one job, e.g. answering missed calls].
I'm willing to be a named pilot customer: a 20-minute feedback call each
month, a written quote once we have results, and my logo on your site.

In return I'm asking for:
- [50% off for 12 months / 6 months free]
- a setup call and free data import
- written confirmation that I can export all my data as CSV at any time
- 60 days' notice if the product is discontinued

We'd start on [date]. I will judge it on one number: [bookings created per
month / calls answered]. If it beats [X] by day 60 we continue at the pilot rate.

[Name, phone]
```

Set X at the break-even: tool cost divided by your contribution per dog ($34 salon, $109 mobile, $70 home-based). A $99 tool needs 3 extra salon dogs or 1 extra mobile stop a month.

## 4. Vet clinic outreach note

```
Subject: Groomer notes for your patients - [salon name]

Hi [practice manager name],

I'm [name], owner of [salon name], [0.8] miles from your clinic. Several of
our clients are your patients.

When we find something during a groom (a new lump, an ear that smells off,
a skin change) we write it in a short report, tell the owner we can't
diagnose it, and ask them to see their vet. I've attached a sample (names removed).

Two questions:
1. Would it help your doctors if owners brought that report to the visit?
2. Do you keep a list of local groomers for new clients or in your app?
   We'd be glad to be on it[, and we already recommend you: ONLY IF TRUE].

I can drop off sample reports and cards any [weekday] morning.

[Name, phone]
```

No payment either way. See the reasoning in [partnership-opportunities.md](partnership-opportunities.md).

## 5. Groom report card prompt (the groomer's "scribe")

Dictate notes into your phone, then paste:

```
Turn my grooming notes into a short report for the pet's owner.

Rules:
- Under 110 words, friendly and plain.
- Sections: Today's service / Coat and skin / Ears, nails, teeth / Anything
  to show your vet / Next visit.
- Describe only what I observed: location, size, color, smell, behavior.
- Never name a disease, never suggest a cause, never recommend medication
  or treatment. If I noted anything unusual, describe it, then write "We
  can't diagnose this. Please show your vet," and leave out the rebooking
  line and any offer.
- If I mention a nick, cut, bleeding, pain or an accident, write no report,
  only: "PHONE THE OWNER BEFORE PICKUP."
- If nothing unusual, say so in one line.
- Otherwise end with the rebooking line exactly as I give it, if I give one.

Pet: [name, breed, age]
My notes: [dictated notes]
Rebooking line: "[Name] is due again the week of [date]. Reply YES and
we'll hold [day, time]. We'll check in about health before the day."
```

Read every report before sending. The model will sometimes soften or add a guess; delete it. If something looks urgent, get the pet to a vet at once, then phone the owner; do not leave it to a report. The rebooking line makes a text marketing: include it only for clients who agreed to marketing texts, with your business name and "Reply STOP to opt out", 10am-7pm Monday to Saturday.

## 6. Smart-collar intake line and reply text

Intake form line:

```
Does your dog wear a GPS or activity collar (Fi, Tractive or similar)?  Y / N
If the app has flagged more scratching, licking or less activity lately,
please call your vet, and tell us what it showed: ______________
```

Text after the groom when the owner flagged scratching:

```
Hi [owner], it's [name] at [business]. You mentioned the collar app showed
[dog] scratching more. What we saw today: [loose coat along the back / flaky
skin on the belly / nothing we could see]. We can't tell you why [he/she] is
scratching, so please call your vet and show them this photo.
```

Handling rules are in [wearables-and-devices.md](wearables-and-devices.md).

## 7. Affiliate disclosure line

Put this next to any link or QR code that pays you (keep the second sentence only if it is true):

```
We earn a small commission if you buy through this link. We only list
products our own clients use.
```

Never use a paid link for pet insurance until you have checked your state's licensing rule ([partnership-opportunities.md](partnership-opportunities.md)).

## 8. Twice-a-year watchlist prompt

Run in January and July. It takes 15 minutes and replaces reading trade news.

```
Search the web for news from the last six months only. Topic: AI and
technology startups that affect US pet grooming businesses.

Report, with a source link and date for each item:
1. Any funding round of $5M or more for grooming, boarding/daycare or
   pet-services software.
2. Any acquisition, shutdown or major outage of: [my booking software],
   [my phone/AI agent], [my payment processor], [my text/email tool].
3. New AI features announced by [my booking software] and its two closest
   competitors. Say whether each is live or "coming soon".
4. New consumer pet devices or apps that report coat, skin, scratching or
   grooming-related data to owners.
5. Any new state or federal rule on AI phone agents, texting or AI
   disclosure that applies in [state].

For each item add one line: does this change anything for a
[salon / mobile / home-based] groomer? Answer adopt, partner, watch or
ignore. If you find nothing for a section, say "nothing found". Do not
invent companies or rounds.
```

Save the answer in a dated note. Compare with the tables in [funding-and-market-map.md](funding-and-market-map.md) and act only on items marked adopt or partner.

## What these prompts cannot do

- They cannot read a private contract. Paste the terms in yourself and ask for the export, notice and cancellation clauses to be listed.
- They cannot verify a vendor's customer numbers.
- They cannot tell you whether an insurance referral fee is legal in your state. Phone the state insurance department.
- On small startups with little coverage they will return "none found" a lot. That is a real finding: it means you carry the risk.

## How a groomer makes money with this

1. **Run prompt 1 on every vendor you pay more than $50 a month.** One avoided forced migration saves a salon about $612 in contribution for the lost day alone, a mobile groomer $545.
2. **Send email 3 before starting any trial.** A 50% pilot discount on a $99 tool is $594 a year for one email.
3. **Start sending report cards (prompt 5).** Add the rebooking line only for clients who agreed to marketing texts, and never on a report that sends the owner to a vet. One extra rebooked dog a week is $1,700 a year for a salon, $5,450 for a mobile van, $3,500 for a home-based groomer ($70 x 50).
4. **Send note 4 to two clinics.** One referring clinic at one client a month is about $7,680 in annual sales at full retention, about $3,300 kept; plan on half.
5. **Schedule prompt 8 for January and July.** Fifteen minutes, twice a year, is the whole cost of staying current on this subject.

Verdict: **adopt** all eight; they cost nothing but time.
