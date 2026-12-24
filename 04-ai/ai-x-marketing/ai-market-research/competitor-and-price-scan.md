---
title: AI competitor and price scan for a grooming business
domain: ai
type: ai-market-research
angle: competitor-and-price-scan
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, prompts-and-templates.md, mistakes-and-failure-modes.md, revenue-impact-and-metrics.md, ../../../01-marketing/competitive-analysis/price-benchmarking.md, ../../../01-marketing/competitive-analysis/mystery-shopping.md, ../../../02-pet-grooming/pricing/us-canada-price-benchmarks.md, ../../../02-pet-grooming/pricing/price-increase-playbook.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-price-ranges-that-convert/_overview.md, ../../../03-pet-marketing/competitor-teardowns/how-to-do-a-local-teardown.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI competitor and price scan

The goal is one table: 8-10 local competitors, their prices for four or five reference dogs, and where you sit. AI does the tabulating and the analysis. You do most of the collecting, because the assistant cannot be trusted to do it alone.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why you cannot just ask the AI for local prices

Three problems, in order of size:

1. **Many groomers do not publish prices.** Quotes depend on coat condition, so sites say "call for a quote". An assistant cannot find what is not on the web.
2. **Assistants get local business facts wrong.** An Insites audit of 10,000 US local businesses found only about 56% of ChatGPT's results fully matched Google Business Profile data, with wrong phone numbers in roughly 30% of ChatGPT results and 39% of Perplexity results ([Insites](https://insites.com/blog/does-chatgpt-hallucinate-local-businesses-the-data-on-ai-accuracy/)). That is a vendor report, and it measured contact details, not prices; prices are harder.
3. **National "average grooming price" pages contaminate answers.** Ask for prices in your town and you often get national ranges restated as if local.

National ranges are still useful as a sanity check. Thumbtack puts the national average at about $95-$160 ([Thumbtack](https://thumbtack.com/p/dog-grooming-prices)). Bark's price guide gives an $85 national average, with small breeds averaging $62, medium $77, large $95 and giant $120 ([Bark](https://www.bark.com/en/us/pet-grooming/dog-grooming-price-guide-us)). These are marketplace quotes, the two sources disagree, and neither is your town. Grooming-trade benchmarks are in [us-canada-price-benchmarks.md](../../../02-pet-grooming/pricing/us-canada-price-benchmarks.md).

## The 90-minute scan

| Step | Time | Who |
|---|---|---|
| 1. List competitors | 10 min | AI drafts, you correct |
| 2. Collect prices for reference dogs | 50 min | You (web, then phone or text) |
| 3. Tabulate and position | 10 min | AI |
| 4. Read what they promise (positioning scan) | 10 min | AI from pasted text |
| 5. Decide | 10 min | You |

### Step 1: list competitors

Open Google Maps, search "dog grooming" centered on your shop (or the middle of your route), and copy the names within your real catchment: about a 10-15 minute drive for a salon (unsourced estimate), your service ZIPs for mobile. Include one corporate (PetSmart or Petco salon), any mobile operators, and any home-based groomers who show up. Aim for 8-10. More adds time without changing the answer.

You can ask an assistant with web or Maps access to draft the list. Gemini's Maps grounding draws on Google's place data for addresses, hours and ratings ([Google developer blog](https://developers.googleblog.com/your-ai-is-now-a-local-expert-grounding-with-google-maps-is-now-ga/)), though Google's own documentation warns grounded results may differ from actual conditions ([Gemini API docs](https://ai.google.dev/gemini-api/docs/maps-grounding)). Whether the consumer Gemini app uses the same grounding for your query is something I could not confirm (unverified). Check every name against the map.

### Step 2: collect prices for reference dogs

Pick reference dogs that cover your revenue. A workable set:

| Ref | Dog | Service |
|---|---|---|
| A | 12 lb Shih Tzu, 6-week coat | Full groom |
| B | 45 lb Goldendoodle, 8-week coat, no matting | Full groom |
| C | 70 lb Labrador | Bath, blow-out, nails |
| D | 85 lb Golden Retriever | Bath and de-shed |
| E | Nail trim walk-in | Nails only |

For each competitor, record: price or range, source (website, booking page, phone, text), date, and what is included (teeth, anal glands, nail grind). Where the site has no price, call or text as a customer would and ask for the range for dogs A-D. Ethics and scripts for this are in [mystery-shopping.md](../../../01-marketing/competitive-analysis/mystery-shopping.md). Do not book appointments you will not keep.

Use AI to speed this up in two safe ways:

- Paste the text of a competitor's price page and ask the assistant to fill the row. It reads; it does not guess.
- Screenshot a price board or PDF menu and upload it. Check the transcription.

Collection sheet (copy into a spreadsheet):

```
Competitor | Type (salon/mobile/home/corporate) | Drive min | Google rating | # reviews | A price | B price | C price | D price | E price | Included extras | Next opening | Source | Date
```

"Next opening" matters as much as price. A competitor booked three weeks out is telling you demand exceeds supply.

### Step 3: tabulate and position

Paste the sheet and run this prompt:

```
You are a pricing analyst for a small dog grooming business. Below is a table of
local competitor prices that I collected myself, plus my own prices in the row
marked ME. Do not add any price that is not in the table. Where a cell is a range,
use its midpoint and say so.

For each reference dog (A-E):
1. List competitors from lowest to highest, with ME in position.
2. Give the median, the 25th and 75th percentile, and my gap to the median in
   dollars and percent.
3. Flag any competitor whose price is not comparable (different inclusions).

Then: (a) say in one paragraph where I am under, at or over the local middle;
(b) compare my Google rating and review count with those priced above me;
(c) list what you cannot conclude from this data.
Show your arithmetic so I can check it.

[paste table]
```

Check the medians by hand for at least two columns. Assistants make arithmetic slips on small tables more often than you would expect (unsourced observation).

### Step 4: positioning scan

Copy the home page and "about" text of your three nearest competitors and your own, then:

```
Here is website copy from four grooming businesses, labelled 1-4. Mine is #1.
For each: who they say they serve, the main promise, proof offered (years,
certifications, reviews), policies stated (deposits, vaccination, late fees),
and what they do NOT mention. Then tell me which claims all four make (so they
differentiate nobody) and two claims I could truthfully make that none of the
others do. Use only the pasted text.
```

Pair this with the review comparison prompt in [prompts-and-templates.md](prompts-and-templates.md).

### Step 5: decide

Reading the result:

| What the scan shows | Likely move |
|---|---|
| You are 10%+ under median on a size class, with an equal or better rating and a 2+ week wait | Raise that class to the median or just above |
| You are at median, competitors above you are booked out | Raise 3-5% and watch rebooking |
| You are above median with a lower rating | Hold price, fix reviews first |
| Corporate salons are the only ones below you | Ignore them as a price anchor; compete on handling and consistency |
| Nobody publishes doodle prices | Publish a clear range yourself: see [grooming price ranges that convert](../../../05-lead-conversion/pet-industry-specifics/grooming-price-ranges-that-convert/_overview.md) |

Competitor prices are one input. Your own price floor comes from your cost per groomer-hour, covered in [02-pet-grooming/pricing](../../../02-pet-grooming/pricing/price-per-hour-method.md). A scan that says you could charge less is not a reason to.

## Worked example

Assumptions: 3-groomer salon, $35,100 a month from 450 grooms at a $78 average ticket. The scan of nine competitors returns:

| Ref dog | Local median | Salon's price | Gap |
|---|---|---|---|
| A small full groom | $70 | $68 | -$2 (-3%) |
| B doodle full groom | $115 | $98 | -$17 (-15%) |
| C large bath | $65 | $62 | -$3 (-5%) |
| D large de-shed | $95 | $85 | -$10 (-11%) |

The salon's rating is 4.8 from 310 reviews, and the two competitors priced above it are booked 2-3 weeks out. Move: doodles to $112, de-shed to $94, small full groom to $72, leave bath. If doodles are 25% of volume (112 grooms), de-shed 10% (45) and small full grooms 35% (158): 112 x $14 + 45 x $9 + 158 x $4 = $1,568 + $405 + $632 = $2,605 a month before any client loss. If 3% of affected clients leave, the net is still about $1,760 a month of revenue, about $830 of it kept after commission (the full calculation is in [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md)). How to announce the increase: [price-increase-playbook.md](../../../02-pet-grooming/pricing/price-increase-playbook.md).

## Automating the collection

Places data and review text can be pulled with tools. Outscraper lists its Google Maps reviews product as free for the first 500 reviews, then $3 per 1,000 ([Outscraper pricing](https://outscraper.com/google-maps-scraper/pricing), as of Dec 2026). Google's own Places API Text Search Pro has a 5,000-request monthly free cap, then $32 per 1,000 ([Google Maps Platform pricing](https://developers.google.com/maps/billing-and-pricing/pricing)).

Two cautions. Google's Maps terms prohibit scraping its content for use outside its services, and legal commentary treats that as a civil contract risk and account-ban risk, not a crime ([Thunderbit summary](https://thunderbit.com/blog/is-scraping-google-maps-legal); vendor blog, not legal advice). And for nine competitors, copying reviews by hand takes 20 minutes. Automation pays only for multi-location operators scanning dozens of markets; packaged options are compared in [06-skills](../../../06-skills/research-and-competitive-intelligence/comparison.md).

## How often

- Full scan: once a year, 6-8 weeks before your price increase.
- Mini scan (three nearest competitors, dogs A and B): when a new competitor opens, or when your new-client inquiries drop for two months.

The manual method, including what to check in person, is in [how to do a local teardown](../../../03-pet-marketing/competitor-teardowns/how-to-do-a-local-teardown.md).

## How a groomer makes money with this

- Collect prices for five reference dogs from 8-10 competitors and let AI rank you. Raise any class where you are 10% or more under the median with a rating at least as good, with 30 to 60 days' notice. Set your prices alone; never agree them with another groomer.
- Record competitors' next opening. If the shops above you are booked weeks out, price is not what is limiting them, and it is unlikely to limit you.
- Use the positioning scan to find one true claim nobody else makes, and put it in your Google Business Profile description and first website headline.
- Publish price ranges where competitors hide theirs. It can filter out price shoppers and helps the owner who is tired of calling around.
- Repeat yearly. Keep the sheet; year-over-year movement in local prices is the best evidence for your own next increase.
