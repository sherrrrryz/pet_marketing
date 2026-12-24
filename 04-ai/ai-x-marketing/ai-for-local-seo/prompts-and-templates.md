---
title: Local SEO prompts and templates for groomers
domain: ai
type: ai-for-local-seo
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, gbp-optimization-with-ai.md, service-and-location-pages.md, keyword-and-competitor-research.md, schema-markup-generation.md, ../../prompt-library/_overview.md, ../generative-copywriting/_overview.md, ../ai-search-and-aeo/prompts-and-templates.md, ../../foundations/_overview.md, ../../../01-marketing/local-seo-google-business-profile/citations-and-nap.md, ../../../03-pet-marketing/google-business-profile-local-seo/gbp-setup-checklist.md, ../../../06-skills/seo-and-local-seo/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Local SEO prompts and templates

Prompts that are not already in the other files of this folder. Where a prompt lives elsewhere, the index below points to it. The master collection across all topics is [prompt-library](../../prompt-library/_overview.md); packaged agent skills are in [06-skills/seo-and-local-seo](../../../06-skills/seo-and-local-seo/).

These prompts work in ChatGPT, Claude or Gemini. They were written from practice, not benchmarked against each other (model knowledge). Paste real data; the output is only as true as the input.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Index

| Job | Prompt location |
|---|---|
| GBP description, services, posts, photo shot list | [gbp-optimization-with-ai.md](gbp-optimization-with-ai.md) |
| Location page and service page | [service-and-location-pages.md](service-and-location-pages.md) |
| Keyword seed list, export sorting, competitor teardown, enquiry mining | [keyword-and-competitor-research.md](keyword-and-competitor-research.md) |
| Schema generation and checking | [schema-markup-generation.md](schema-markup-generation.md) |
| Review replies | [response-prompts-by-scenario](../ai-review-management/response-prompts-by-scenario.md) |
| AI-answer visibility tests | [ai-search-and-aeo prompts](../ai-search-and-aeo/prompts-and-templates.md) |
| Facts block, GBP audit, citation check, technical audit, titles, internal links, holiday hours, monthly report, agency check | This file |

## Three rules that apply to every prompt

1. **Facts in, nothing invented.** Start with the facts block and the line "use only these facts; write [NEED: ...] where something is missing".
2. **Ask for a table or a numbered list.** It is faster to check than prose.
3. **You approve anything public.** Prices, hours, policies and health statements get a human read.

## 1. Business facts block (interview version)

Run once. Save the result and paste it at the top of every later prompt.

```
Interview me to build a BUSINESS FACTS block for my dog grooming business. Ask one
question at a time, 15 questions maximum, covering: legal and public name exactly as
on Google; storefront / mobile / home-based; address or service areas with towns and
ZIPs; phone, text line, booking URL; hours; every service with price by size and what
is included; species and breeds I accept or decline; policies (vaccines, deposits,
late/no-show, matting, aggressive dogs); what I do differently in the grooming itself;
years open, certifications, team names and roles; review count and rating; photos I
have; the tone I use with clients and words I never use.
When done, output the block as plain text under 350 words with labeled lines.
Do not add anything I did not say.
```

## 2. GBP audit against competitors

```
Act as a local SEO auditor. Below is my Google Business Profile copied field by field,
then the same for three competitors who outrank me for "[search]" from [location].
For each: name, primary category, secondary categories, description, services,
attributes, hours, review count, rating, date of newest review, photo count, date of
last post, booking link present or not.

1. Comparison table, one column per business.
2. Gaps where I am behind all three, ordered by likely impact on map ranking and
   on a customer choosing me. Label each: 5-minute fix / 1-hour fix / ongoing.
3. Anything in MY profile that could breach Google's guidelines (keywords in the
   name, categories I do not actually offer, an address shown though I am mobile).
4. Do not recommend adding keywords or towns to the business name.
[paste data]
```

## 3. Citation consistency check

Copy how your business appears on each site: Google, Apple Maps, Bing, Yelp, Facebook, Nextdoor, your website footer, your booking page, and any pet directories.

```
The CORRECT details are:
Name: ...  Address: ...  Phone: ...  Website: ...  Hours: ...  Category: ...

Below is how the business appears on each site. Build a table: site | name |
address | phone | URL | hours | category | match? Flag every difference from CORRECT,
including suite numbers, "St" vs "Street", old phone numbers, tracking numbers,
http vs https, and closed-day errors. Classify each: MUST FIX (wrong phone, address,
hours, or duplicate listing) or COSMETIC. Then give me a fix order starting with the
sites pet owners use most.
[paste listings]
```

Abbreviation differences are cosmetic; a wrong phone number or a duplicate listing is not. Background in [01 citations-and-nap](../../../01-marketing/local-seo-google-business-profile/citations-and-nap.md).

## 4. Technical audit, plain English

```
I run a small grooming website on [Wix / Squarespace / WordPress]. I am not technical.
Below are (1) PageSpeed Insights results for my home and booking pages on mobile,
(2) the Search Console "Pages" report listing why pages are not indexed,
(3) my list of page URLs with titles.
Tell me:
- The 5 problems most likely to cost me bookings or visibility, in order.
- For each: what it means in one sentence, exactly where to click on my platform to
  fix it, and how long it takes.
- What I can safely ignore.
Do not recommend plugins, paid tools or a redesign unless nothing else works.
[paste data]
```

## 5. Title tags and meta descriptions in one batch

```
For each page below, write a title tag (50-60 characters) and a meta description
(140-155 characters). Title format: [service or page topic] in [town] | [business name].
Description: who it is for, one specific detail from the page, how to book.
No all-caps, no "best", no repeated town names. Every title must be unique.
Output a table: URL | title | characters | description | characters.
PAGES: [URL + one-line summary + the page's first paragraph, for each]
```

Count characters yourself for two rows; models miscount.

## 6. Internal links

```
Here are my pages with their URLs and a one-line summary each. Suggest internal
links: for each page, 2-3 other pages it should link to, the sentence where the link
fits, and natural anchor text (no exact-match stuffing). Make sure every page is
linked from at least two others and the booking page is linked from all.
[paste list]
```

## 7. Holiday and seasonal hours table

```
Build a table of US holidays and local events for [year] in [state]: date, holiday,
and blank columns for "open / closed / special hours" and "post needed? (y/n)".
Add the grooming demand peaks: two weeks before Thanksgiving, December 1-23,
the week before Easter, spring shedding (March-May), back-to-school week.
For each peak, suggest a booking-reminder post date three weeks earlier.
```

Check every date against a calendar first; AI gets moving holidays wrong. Enter special hours in GBP as you fill it in. Wrong holiday hours send clients to a locked door and produce one-star reviews.

## 8. Photo captions and alt text

Use only photos whose owner has said yes in writing to posting.

```
I will describe 10 photos. For each, write (a) alt text under 110 characters that
plainly describes the image including breed and service, (b) a file name in
lowercase-with-hyphens, (c) a one-line caption for a Google post.
Describe only what I tell you is in the photo. No keyword lists.
1. [e.g. cream goldendoodle after a teddy-bear trim on our table, Round Rock salon]
...
```

## 9. FAQ from real questions

```
Below are 40 real client questions from texts and calls (names removed).
Group duplicates, pick the 10 most common, and write an answer to each in 2-3
sentences using only my BUSINESS FACTS. Where the facts do not answer it,
write [NEED: ...]. If a question is about a hurt, ill or badly matted pet, answer only "Please
call your vet first." Keep my voice. Mark which page each FAQ belongs on
(pricing / new client / service / area).
[PASTE QUESTIONS]
```

## 10. Monthly local SEO report

```
You are my marketing analyst. Compare this month with last month and with the same
month last year where I give it.
GBP Performance: [views, searches, calls, website clicks, direction requests, bookings]
Reviews: [count, rating, new this month]
Search Console: [clicks, impressions, top 15 queries with position, top pages]
New clients this month and how they said they found us: [counts by source, no names]
Write: (1) 5 bullet summary in plain words; (2) what probably caused each change,
labelled "likely" or "guess"; (3) three actions for next month, each under 30
minutes; (4) one thing to stop doing. Use only my numbers. Show percent changes.
```

A fuller version with attribution is in [ai-marketing-analytics-and-reporting](../ai-marketing-analytics-and-reporting/_overview.md).

## 11. Checking an agency's or tool's proposal

```
An SEO agency sent this proposal for my single-location grooming salon. Read it as a
sceptical local SEO consultant. List: what is concrete and measurable; what is vague;
anything that risks a Google penalty or Business Profile suspension (mass location
pages, extra domains, fake addresses, review generation, business-name edits);
what I could do myself in under 2 hours with free tools; and five questions I should
ask before signing. Then say whether $[price]/month is reasonable for what is promised.
[paste proposal]
```

Risk background in [scaled-content-risks.md](scaled-content-risks.md).

## 12. Self-critique pass for any page

```
Critique the page below as (a) a pet owner in [town] choosing a groomer on their
phone and (b) a Google quality reviewer checking for thin or templated content.
List sentences that could appear on any groomer's website, claims with no proof,
missing information a client needs before booking, and anything that reads as
written for search engines. Then rewrite only the weakest three sentences.
[PASTE PAGE TEXT]
```

## Templates

**Local-proof table** for location pages: see [service-and-location-pages.md](service-and-location-pages.md).

**Monthly tracking sheet columns**: see [revenue-impact.md](revenue-impact.md).

**"How did you find us?" intake options** (add to your booking form so reports mean something):

```
Google search / Google Maps   |  Asked ChatGPT, Gemini or another AI assistant
Friend or neighbor            |  Facebook or Instagram
Nextdoor                      |  Saw the van / drove past
Vet or pet store referral     |  Other: ______
```

## How a groomer makes money with this

- Build the facts block once (20 minutes); it removes most invented claims and saves time on every later task.
- Run prompts 2 and 3 this month. The audit and the citation check usually surface a handful of fixes that cost nothing.
- Use prompt 10 monthly so effort follows what actually produced bookings.
- Use prompt 11 before paying any agency. Avoiding one bad $300/month retainer is worth $3,600 a year.
- Add the intake question to your booking form today. Without it you will not know whether Google, an AI assistant or the neighbor sent the client.
