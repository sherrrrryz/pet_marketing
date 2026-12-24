---
title: Client interviews and surveys with AI analysis
domain: ai
type: ai-market-research
angle: customer-interview-and-survey-analysis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, synthetic-personas-limits.md, prompts-and-templates.md, ../ai-review-management/review-mining-for-insights.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../01-marketing/market-research-segmentation/personas-and-jobs-to-be-done.md, ../../../03-pet-marketing/how-owners-choose-and-switch-groomers/switching-triggers.md, ../../../03-pet-marketing/rebooking-and-retention/, ../../../01-marketing/lapsed-customer-reactivation/]
sourcing: mixed
last_updated: 2026-12-24
---

# Client interviews and surveys with AI analysis

A grooming business already talks to its clients twice per visit. What it lacks is a structured record of what they say and someone with time to read it. AI supplies the second part. This file covers what to ask, how many answers you need, and the prompts that turn raw answers into decisions.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Three sources, cheapest first

| Source | Effort | What it answers | AI's job |
|---|---|---|---|
| Existing reviews (yours and competitors') | 20 min | What people praise and complain about in public | Theme coding. Method lives in [review-mining-for-insights.md](../ai-review-management/review-mining-for-insights.md) |
| Short survey to active clients | 1 hour to set up | What they value, what they would buy, price sensitivity signals | Coding the open-ended answers |
| Conversations with lapsed and new clients | 10 x 5 minutes | Why they left, why they chose you | Transcript summary and pattern finding |

Do them in that order. Most owners can stop after the first two.

## How many answers you need

For conversations: a systematic review of empirical saturation studies found that interview studies with a fairly uniform group and a narrow question reached saturation in 9-17 interviews ([Hennink and Kaiser, PubMed](https://pubmed.ncbi.nlm.nih.gov/34785096/)). "Why did you stop coming to us" asked of lapsed grooming clients is a narrow question to a uniform group. **Ten conversations is a reasonable target; stop earlier if the last three told you nothing new.**

For surveys: you are looking for themes and rough proportions, not election-grade precision. With 60 responses, a theme mentioned by 30% of respondents has a margin of error of about plus or minus 12 points at 95% confidence (standard formula, my calculation). That is enough to separate "a third of clients mention wait time" from "almost nobody does". It is not enough to separate 30% from 35%.

Response rates vary too much by source to promise a number. SurveyMonkey's 2025 platform data shows 18.5% for SMS surveys and 49% for email to opted-in audiences that know the sender ([SurveyMonkey](https://www.surveymonkey.com/learn/survey-best-practices/survey-response-rate-benchmarks/)); Gallup's controlled test found SMS-only invitations at 12-13% and the best results from combining email with text reminders ([Gallup](https://news.gallup.com/opinion/methodology/221159/using-text-messaging-reach-survey-respondents.aspx)). Planning figure for a groomer with a warm list: 15-25% (unsourced estimate). A salon with 400 active clients should expect 60-100 responses.

Survey texts to clients are not appointment reminders. Send them only to clients who agreed to receive non-reminder texts, or use email. Two-line summary of the rule: marketing-type texts need written opt-in and a working STOP; details are in [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## The five-question client survey

Keep it under two minutes. Free tools (Google Forms) are enough.

1. How long have you been bringing your dog to us? (under 6 months / 6-24 months / 2+ years)
2. What is the main reason you chose us over other groomers? (open text)
3. What is one thing that would make your visits better? (open text)
4. Which of these would you use if we offered it? (tick any: teeth brushing add-on, de-shed treatment, pick-up and drop-off, monthly membership with a bath between grooms, weekend slots, text photo updates)
5. How would you feel if you could no longer use us? (very disappointed / somewhat disappointed / not disappointed) and why? (open text)

Question 5 is the "very disappointed" test used in software product research (model knowledge); for a groomer its value is the open-text "why" from the very-disappointed group, which is your positioning in clients' own words.

Do not ask "how much would you pay for X". Stated willingness to pay is unreliable (model knowledge). Use question 4 for interest, then test with a real offer to a small group.

Incentive: an entry into a draw for one free nail trim or $20 credit. Avoid tying any reward to leaving a public review; FTC rules on that are in [ftc-safe-practices.md](../ai-review-management/ftc-safe-practices.md).

## The lapsed-client conversation

Pull clients who came three or more times and have not booked in twice their usual interval. Before contacting anyone:

- Remove opted-out clients, open complaints and any dog noted as deceased or moved away ([suppression list](../../risks-and-compliance/deceased-pet-and-suppression-list.md)).
- Text only people who agreed to marketing texts, 10am-7pm Monday to Saturday and not on legal holidays. A "why did you leave" text can be read as marketing, so treat it as such ([texting rules](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)). Call or email the others yourself.

The text comes from a person:

```
Hi [Name], it's [Owner] from [Salon]. We haven't seen [Dog] in a while and I'd
honestly like to know if we got something wrong. Could I ask you three quick
questions by text or a 3-minute call? No sales pitch. Reply STOP and I won't
text again.
```

The three questions:

1. Where is [Dog] being groomed now? (another salon / mobile / at home / not at all)
2. What was the main reason for the change?
3. Is there anything that would have kept you with us?

Take notes word for word or, with the client's permission, record the call. Recording rules differ by state (some require all parties to consent); see [call-recording-consent.md](../../risks-and-compliance/call-recording-consent.md). Phone voice-memo transcription or the assistant's own voice mode produces a transcript in seconds.

Also ask every new client at check-in: "What made you pick us?" and "Who were you using before, and why the change?" Have the front desk type the answer into the client note. Fifty of these over two months is a free study of why people switch; background on switching is in [switching-triggers.md](../../../03-pet-marketing/how-owners-choose-and-switch-groomers/switching-triggers.md).

## Privacy before you paste

Remove names, phone numbers, emails and addresses before pasting answers into an assistant. Breeds are fine; leave out dog names unless the question needs them. Use a paid or business tier with training on your data switched off where possible. Detail: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## Prompts for the analysis

### Coding open-ended answers

```
Below are [N] answers from grooming clients to the question "[question]".
One answer per line, numbered.

1. Read all answers. Propose 5-8 themes that cover them. Give each theme a short
   name and a one-sentence definition.
2. Assign every answer to one or two themes. Output a table: answer number,
   theme(s). Use "unclear" instead of forcing a fit.
3. Count answers per theme and give the share of respondents.
4. For each theme give two verbatim quotes, with answer numbers.
5. List anything only one or two people said that could still matter
   (a safety incident, a staff complaint).
Do not invent answers. If the data is too thin to support a theme, say so.

[paste answers]
```

Then verify: pick 20 answers at random and check the theme assignment yourself. This matters because the research on AI coding is mixed. One study using AI to judge thematic summaries reported 79% agreement between Claude and human raters but a Cohen's kappa of only 0.41, and found the model overestimated how well themes matched ([arXiv 2501.08167](https://arxiv.org/html/2501.08167v2)). Other work finds a human working with an LLM can match two human coders ([arXiv 2310.15100](https://arxiv.org/pdf/2310.15100)). The practical reading: AI is a fast second coder, strong on plain categories ("price", "wait time"), weaker on judgment calls, and prone to finding more themes than are really there. If more than 4 of your 20 spot-checks are wrong, tighten the theme definitions and rerun.

### Cross-tabbing

```
Using the theme table above and the tenure answer for each respondent
(below), show for each theme the share among clients under 6 months vs
2+ years. Point out differences of 15 points or more only, and warn me
where a group has fewer than 15 people.
```

### Lapsed-client synthesis

```
Here are notes from [N] conversations with lapsed grooming clients. For each:
where they went, stated reason, what would have kept them. Group the reasons
into: price, scheduling/availability, service quality or incident, convenience
(moved, mobile, home), dog-related (died, moved, health), other. Count each.
Separate reasons I can fix from reasons I cannot. For the fixable ones, give
the single cheapest fix and say what evidence it rests on. Quote, don't
paraphrase, when a client describes an incident.
```

## Worked example

Assumptions: 3-groomer salon, 400 active clients, average ticket $78, typical client 8 visits a year (unsourced estimate), so about $624 a year per client.

Survey: 400 invitations by email with one text reminder to opted-in clients, 76 responses (19%). AI coding of "one thing that would make visits better": 31% long wait for pickup call, 22% hard to get Saturday slots, 14% want photo updates, 9% price, the rest scattered. Interest question: 38% tick teeth brushing, 29% membership.

Lapsed: 10 conversations. Four left for a mobile groomer (convenience), three could not get an appointment within two weeks, two had moved, one cited a nick on the ear.

Decisions and math:

- Pickup texts with a 15-minute window: free, addresses the top complaint.
- Teeth brushing at $12: if a quarter of the 38% who ticked it actually buy, that is about 9.5% of 450 monthly grooms = 43 x $12 = $516 a month of sales, about half of it kept after commission and card fees. Stated interest overstates purchase, hence the quarter.
- Hold two slots a week for existing clients who need to come within 14 days. If that saves three regulars a year who would have left over availability, 3 x $624 = $1,872 a year of revenue, about $800 kept.

Total time: about four hours including the calls.

## How a groomer makes money with this

- Mine reviews first, survey second, call lapsed clients third. Stop when the answers repeat.
- Ask five questions, two of them open text, and let AI code the open answers. Spot-check 20.
- Contact ten lapsed regulars personally: text only those who agreed to marketing texts and have not opted out, and call the rest, except anyone who asked not to be contacted, has an open complaint or has lost the pet. Each recovered regular brings roughly $600 a year of revenue at 8 visits and $78, about $270 kept in a commission salon; each fixable reason you learn prevents more losses.
- Turn the top "why I chose you" phrase into your headline, and the top "would make it better" into this quarter's one operational fix.
- Treat ticked interest as a ceiling. Price and launch add-ons assuming a quarter of stated interest converts, then measure.
