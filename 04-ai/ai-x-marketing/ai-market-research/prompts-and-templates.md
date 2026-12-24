---
title: Market research prompts and templates for groomers
domain: ai
type: ai-market-research
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, playbook.md, competitor-and-price-scan.md, customer-interview-and-survey-analysis.md, deep-research-tools.md, ../../prompt-library/marketing-prompts.md, ../../prompt-library/finance-and-pricing-prompts.md, ../../foundations/prompting-basics.md, ../ai-review-management/review-mining-for-insights.md, ../../../01-marketing/competitive-analysis/competitor-audit.md, ../../../01-marketing/competitive-analysis/frameworks.md, ../../../03-pet-marketing/positioning-and-niches/niche-selection-framework.md, ../../../06-skills/research-and-competitive-intelligence/anthropic-marketing--competitive-brief.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Prompts already given elsewhere in this folder are not repeated here:

| Prompt | Where |
|---|---|
| Price table ranking and median | [competitor-and-price-scan.md](competitor-and-price-scan.md) |
| Website positioning scan | [competitor-and-price-scan.md](competitor-and-price-scan.md) |
| Open-ended answer coding, cross-tab, lapsed-client synthesis | [customer-interview-and-survey-analysis.md](customer-interview-and-survey-analysis.md) |
| Demand model from your inputs | [location-and-demand-analysis.md](location-and-demand-analysis.md) |
| Deep-research brief | [deep-research-tools.md](deep-research-tools.md) |
| Standing context note, closing synthesis | [playbook.md](playbook.md) |
| Role-play and page-reading personas | [synthetic-personas-limits.md](synthetic-personas-limits.md) |

The master collection for all domains is [prompt-library](../../prompt-library/marketing-prompts.md). Everything below is written by me, tested only in the sense of being reasoned through, and should be adapted to your business. Replace bracketed text.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Three rules that make research prompts work

1. **Fence the data.** Say "use only what I paste" or "every number needs a link". Without a fence the model fills gaps from memory.
2. **Ask for the arithmetic and the uncertainty.** "Show your working" and "list what you cannot conclude" catch most errors.
3. **Ask for a table with a source column.** Tables are checkable; paragraphs hide things.

## 1. Review comparison: you against three competitors

Use after collecting review text by hand (copy from Google Maps, sorted by newest, last 12 months).

```
Below are customer reviews for four dog grooming businesses, in four labelled
blocks. Block ME is my business.

For each business:
- Count of reviews pasted and the date range.
- Top 5 praise themes and top 5 complaint themes, with count and one short
  verbatim quote each.
- Named staff mentioned positively (first names only).
- Any mention of injury, illness, rough handling or a dog being lost. Quote these.

Then a comparison table: theme | ME | Comp A | Comp B | Comp C, showing the
share of each business's reviews that mention it.

Then answer:
1. What do clients praise at a competitor that nobody says about me?
2. What complaint about a competitor could I truthfully address in my marketing?
3. What complaint appears in MY reviews more than in theirs?
Use only the pasted text. If a block has fewer than 20 reviews, say the
comparison for it is weak.
```

Deeper method and the single-business version: [review-mining-for-insights.md](../ai-review-management/review-mining-for-insights.md).

## 2. One-page competitor profile

For the two or three competitors that matter most. Paste their website text, Google Business Profile description, services list, a screenshot of their booking flow and your price-scan row.

```
From the material below, write a one-page profile of this grooming competitor:
- What they offer and to whom (species, sizes, specialties, mobile/salon)
- Price position from my scan data (do not estimate missing prices)
- Booking: how, deposit or card on file, cancellation terms, next opening
- Proof: years, certifications, review count and rating as I recorded them
- Promises and guarantees
- Hiring signals (job ads I pasted) and what they suggest about capacity
- Three things they do better than a typical independent groomer
- Three weaknesses a client could notice
Mark each line FROM MATERIAL or INFERENCE. Leave blank what the material
doesn't cover.
```

Framework behind the fields: [competitor-audit.md](../../../01-marketing/competitive-analysis/competitor-audit.md).

## 3. Mystery-shop log and analysis

Log template for each call, text or web inquiry you make as a customer:

```
Competitor | Channel (phone/text/web form/DM) | Day & time | Answered by
(person/voicemail/AI/no reply) | Time to reply | Quoted range for ref dog B |
Questions they asked me | Did they offer a slot? When? | Deposit mentioned? |
Tone (1-5) | Would a nervous first-timer book? (Y/N) | Notes
```

Analysis prompt:

```
Here is my mystery-shop log for [n] local groomers plus one row for my own
business, filled in by a friend. Rank them on speed of response, whether a
booking was offered, and clarity of price. Where do I rank? Which single
behaviour of the top-ranked competitor should I copy first, and what would it
take (script, tool, staffing)? Base this only on the log.
```

Have a friend shop your own business the same week. Owners are usually surprised by their own row. Ethics and method: [mystery-shopping.md](../../../01-marketing/competitive-analysis/mystery-shopping.md). Fixing slow responses: [05-lead-conversion speed-to-lead](../../../05-lead-conversion/general/speed-to-lead/).

## 4. Evidence-based SWOT

A SWOT written from memory is a list of opinions. This version requires a source for every line.

```
Build a SWOT for my grooming business using only the four inputs below:
(1) price-scan summary, (2) review comparison, (3) client survey themes,
(4) lapsed-client reasons. Each bullet must end with the input number it
comes from in brackets. Maximum four bullets per quadrant. Then give two
moves that use a strength against an opportunity, and one that covers a
weakness exposed to a threat. If a quadrant has no evidence, leave it empty.
```

## 5. Niche check

Before repositioning as a doodle specialist, cat groomer, fear-free salon or similar.

```
I am considering positioning my grooming business as [niche] in [city, state].
From my data below (client list by breed with visit counts and revenue, with
names removed; price scan; review comparison), tell me:
1. What share of my current revenue already comes from this niche?
2. Average ticket and visit frequency for niche vs non-niche clients.
3. Which competitors already claim this niche, per my scan.
4. What I would have to stop doing or turn away.
5. Revenue at risk if 20% of non-niche clients leave, against revenue gained
   if niche clients grow 30%, then what is left of each after groomer pay and
   other per-dog costs ([43]% in a commission salon). Show the arithmetic.
Finish with the three facts I'd need from real clients before committing.
```

Niche choice framework: [niche-selection-framework.md](../../../03-pet-marketing/positioning-and-niches/niche-selection-framework.md).

## 6. Verification prompt (run in a second assistant)

Paste any AI research report into a different assistant, or a fresh chat.

```
You are a sceptical fact-checker. Below is an AI-written research report I am
about to use for a business decision: [state decision].

1. List every factual claim with a number, in a table: claim | cited source |
   publication date | geography | does the claim plausibly match the kind of
   source cited? (yes/doubtful/no).
2. Flag claims with no source, sources that are vendor marketing, figures
   older than two years, and national figures used as if local.
3. Identify the three claims the decision depends on most and tell me exactly
   what to look for when I open each link.
4. Point out any arithmetic you can recompute and recompute it.
Do not add new facts of your own.
```

This does not replace opening the links. It tells you which links to open first.

## 7. One-page research brief (to keep and to share)

Template for the output of any research task. Paste your findings and ask the assistant to fill it, then edit.

```
RESEARCH BRIEF — [topic] — [date]
Decision this informs:
What we did: [sources, n of competitors/responses/calls, dates]
Three findings (each with the number and where it came from):
1.
2.
3.
What we do not know:
Decision taken:
Expected effect ($/month) and assumptions:
Check on [date + 60 days] by looking at: [metric]
```

Multi-location owners: one brief per location in the same format makes comparison possible. See [by-business-type.md](by-business-type.md).

## 8. Search-demand reading

Paste an export from Google Keyword Planner or Google Trends, or your Google Business Profile performance report (searches, calls, direction requests by month).

```
Here is [export]. Describe the seasonal pattern month by month. Which service
terms (e.g. "mobile dog grooming", "cat grooming", "de-shedding", "puppy first
groom") show the most search interest relative to how prominently my website
mentions them (site text pasted below)? List up to five gaps. Do not estimate
search volumes that are not in the export.
```

Follow-through belongs to [ai-for-local-seo](../ai-for-local-seo/_overview.md).

## 9. Quarterly "what changed" check

```
Here is my price-scan sheet from [last date] and from today, plus new reviews
for me and three competitors since then. List only what changed: price moves
(who, which dog class, how much), new services, rating changes of 0.1 or more,
new complaint or praise themes, changes in next-available appointment. Then
say whether any change calls for action from me this quarter, and if none
does, say "no action".
```

Allowing "no action" as an answer matters. Assistants asked for recommendations will always produce some.

## How a groomer makes money with this

- Run prompt 1 (review comparison) today: it needs only copy-paste and produces the claim to put in your marketing and the complaint to fix.
- Mystery-shop yourself with prompt 3. If a competitor replies in five minutes and you reply in five hours, that gap may cost you more bookings than your prices do.
- Use prompt 6 on every AI report before money moves.
- File each result as a one-page brief (prompt 7) with a 60-day check date, so next year's price decision starts from evidence, not memory.
