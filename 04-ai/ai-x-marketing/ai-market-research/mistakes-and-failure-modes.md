---
title: Mistakes and failure modes in AI market research
domain: ai
type: ai-market-research
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, deep-research-tools.md, synthetic-personas-limits.md, competitor-and-price-scan.md, prompts-and-templates.md, ../../foundations/limits-and-hallucination.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../tools-landscape/mistakes-and-failure-modes.md, ../../../01-marketing/competitive-analysis/fundamentals.md, ../../../02-pet-grooming/pricing/pricing-mistakes.md, ../../../02-pet-grooming/unit-economics/unit-economics-mistakes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

AI research fails in two ways: the tool produces something false, or the owner uses a true result badly. The second is more common and more expensive. Each entry below has the symptom, what it costs, and the check that catches it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Tool failures

### 1. Invented or unsupported citations

**Symptom.** A report with twenty footnotes, some of which lead nowhere or to pages that do not contain the claim. A 2026 study found 3-13% of URLs hallucinated across models, worst in deep-research agents ([arXiv 2604.03173](https://arxiv.org/abs/2604.03173)); Microsoft's DeepTRACE audit found citation accuracy of roughly 40-80% in deep-research setups ([Microsoft Research](https://microsoft.com/en-us/research/publication/deeptrace-auditing-deep-research-ai-systems-for-tracking-reliability-across-citations-and-evidence)).

**Cost.** You quote a "statistic" to a landlord, lender or client that does not exist.

**Check.** Open the five links the decision rests on and find the number on the page. Fifteen minutes. Procedure in [deep-research-tools.md](deep-research-tools.md).

### 2. Wrong local facts

**Symptom.** The assistant lists a competitor that closed in 2023, gives last year's hours, or invents a price list. A vendor audit of 10,000 US local businesses found only about 56% of ChatGPT's results fully matched Google Business Profile data ([Insites](https://insites.com/blog/does-chatgpt-hallucinate-local-businesses-the-data-on-ai-accuracy/)). Search Engine Journal has reported that AI answers about business locations are often wrong and that businesses get no alert when they are ([SEJ](https://searchenginejournal.com/ai-answers-about-your-locations-are-often-wrong-check-before-customers-do/582205)).

**Cost.** A price position built on prices nobody charges.

**Check.** Collect local prices yourself. Every cell in the price sheet has a source and date column.

### 3. National numbers presented as local

**Symptom.** "The average groom in Tulsa is $85-$160", which is a national marketplace range with a city name attached.

**Check.** Ask: "Which of these figures is specific to my city, and what is the source for each?" Anything national is a sanity check only.

### 4. False precision

**Symptom.** "Your addressable market is $1,412,880." Five uncertain inputs multiplied to seven significant figures.

**Check.** Demand estimates always get a low and a high case. If the high is more than twice the low, say so and look for local evidence (wait times) to narrow it. See [location-and-demand-analysis.md](location-and-demand-analysis.md).

### 5. Arithmetic and table errors

**Symptom.** A median that is not the median; a percentage computed on the wrong base; a row silently dropped from a pasted table.

**Check.** Ask for arithmetic to be shown. Recompute two figures by hand. Confirm the row count: "How many competitors are in the table you analyzed?"

### 6. Over-finding themes

**Symptom.** Eight tidy themes from 40 survey answers, two of them supported by a single comment. Research on AI coding of open-ended answers finds models tend to assign more categories than human coders and overestimate how well themes fit ([arXiv 2501.08167](https://arxiv.org/html/2501.08167v2)).

**Check.** Require counts per theme and quotes with answer numbers. Ignore themes with fewer than three mentions unless they concern safety.

### 7. Agreeable answers

**Symptom.** You ask "should I raise prices?" and get yes. You ask "should I hold prices?" and get a well-argued yes to that as well.

**Check.** Ask for the case against, and ask what evidence would change the recommendation. Phrase prompts as "what does this data show" rather than "should I".

### 8. Stale knowledge

**Symptom.** A tool recommendation for a product that was renamed or discontinued, or plan limits from two versions ago. While researching this folder, sources disagreed on nearly every assistant's research limits.

**Check.** For anything about tools, prices or regulations, require a dated source from the last 12 months and confirm on the vendor or agency page.

## Owner failures

### 9. Research with no decision attached

**Symptom.** A 30-page competitor report in a folder. Nothing changed.

**Cost.** The hours, plus the false sense of having done something about pricing.

**Check.** Write the decision before starting ([playbook.md](playbook.md), rule zero). End every research session with a line in the `decisions` tab.

### 10. Using competitor prices as the price

**Symptom.** "The median is $70, so I charge $70." Or worse: "The corporate salon charges $55, so I can't go above $60."

**Cost.** Your costs, speed and quality are not your competitors'. Matching the median when you are booked three weeks out leaves money on the table; matching a loss-leading chain can put you below your own cost per hour.

**Check.** Price floor from your own cost per groomer-hour, ceiling from demand signals, competitor median as context. See [pricing-mistakes.md](../../../02-pet-grooming/pricing/pricing-mistakes.md).

### 11. Comparing unlike things

**Symptom.** Your $85 full groom including nails, ears and teeth against a competitor's $70 "starting at" haircut with nails extra.

**Check.** The "included extras" column in the scan sheet, and reference dogs specific enough (weight, coat length, weeks since last groom) that quotes are comparable.

### 12. Believing synthetic customers

**Symptom.** Inventory ordered or a price set because simulated pet owners liked it.

**Check.** Real test on the next 50 clients. Full argument in [synthetic-personas-limits.md](synthetic-personas-limits.md).

### 13. Treating the loudest voice as the market

**Symptom.** One two-star review about price triggers a discount. Or the survey's 76 respondents, who are your happiest clients, are read as "everyone".

**Check.** Count before reacting. Remember who did not answer: survey respondents skew loyal, lapsed clients skew unhappy, reviewers skew extreme. Use all three and look for agreement.

### 14. Pasting client data carelessly

**Symptom.** A full client export with names, phones, addresses and card notes pasted into a free consumer chatbot.

**Cost.** A privacy exposure you would have to explain to clients, and possibly a breach of your booking software's terms.

**Check.** Strip identifiers first; ZIP, breed, visit dates and spend are enough for every analysis in this folder. Rules and settings: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

### 15. Scraping at scale without reading the terms

**Symptom.** A single-location owner running a scraper against Google Maps weekly. Google's Maps terms prohibit extracting its content for use outside its services, and commentary treats the realistic consequences as blocks, bans and civil claims ([Thunderbit summary](https://thunderbit.com/blog/is-scraping-google-maps-legal); vendor blog, not legal advice).

**Check.** For nine competitors, copy and paste. For dozens of markets, use official APIs or a provider whose terms you have read, and get advice before republishing anyone's review text.

### 16. Deceptive mystery shopping

**Symptom.** Booking fake appointments at competitors to learn their process, or posting reviews about them.

**Cost.** It takes a slot from a real dog, it is a bad look in a small trade community, and fake reviews are an FTC matter ([ftc-safe-practices.md](../ai-review-management/ftc-safe-practices.md)).

**Check.** Ask for a quote as any owner would. Do not book what you will not keep. Never review a competitor.

### 17. Researching instead of raising prices

**Symptom.** A third scan "to be sure" when the first two said the same thing.

**Check.** If two independent signals agree (scan says under median; wait time is two weeks or more), act. Raise for new clients tomorrow; that step is reversible.

### 18. Never looking back

**Symptom.** No record of what the research predicted against what happened.

**Check.** The 60-day review line in every brief. If the price increase lost 1% of clients where you feared 10%, that is the most valuable finding of the year, and it only exists if you wrote the prediction down.

## A pre-flight checklist

Before acting on any AI research output:

- [ ] I wrote down the decision this informs.
- [ ] Every local price came from a page, call or text I can point to, with a date.
- [ ] I opened the links behind the five most important numbers.
- [ ] Demand figures have a low and a high case.
- [ ] I recomputed at least two calculations.
- [ ] Themes have counts and quotes; I spot-checked 20 answers.
- [ ] No client names, phones or addresses went into the assistant.
- [ ] Nothing here rests on simulated customers.
- [ ] I asked the assistant for the case against.
- [ ] There is a date in 60 days to compare prediction with result.

## How a groomer makes money with this

- The checklist takes about 20 minutes and guards decisions worth thousands. Use it before every price change, lease, van purchase or new service.
- Most money is lost to owner failures, especially 9, 10 and 17: research that changes nothing, copying the median, and delaying an increase the evidence already supports.
- Keep source and date columns in every sheet. Next year's research reuses them and takes half the time.
- When the assistant and the wait list disagree, trust the wait list.
