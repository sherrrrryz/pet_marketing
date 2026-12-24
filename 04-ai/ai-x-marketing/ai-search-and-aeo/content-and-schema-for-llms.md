---
title: Content and schema that AI assistants can read, match and quote
domain: ai
type: ai-search-and-aeo
angle: content-and-schema-for-llms
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, ranking-signals-and-citations.md, aeo-audit-checklist.md, llms-txt-and-crawler-access.md, prompts-and-templates.md, grooming-query-examples.md, ../ai-for-local-seo/_overview.md, ../generative-copywriting/_overview.md, ../ai-website-and-conversion/_overview.md, ../../../01-marketing/website-conversion-optimization/service-and-pricing-pages.md, ../../../01-marketing/content-marketing/ai-search-and-informational-content.md, ../../../03-pet-marketing/website-and-online-booking-conversion/seo-content-for-groomers.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Content and schema for LLMs

An assistant recommends a groomer for "anxious senior poodle, cage-free" only if it can find text that says you do that. This file covers what to write, how to structure it, and what structured data (schema) is and is not worth. Keyword research, local landing page SEO and schema generation with AI tools belong to [../ai-for-local-seo/](../ai-for-local-seo/_overview.md); this file only covers the parts specific to being quoted by AI.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What the evidence supports

- **Specific pages win specific questions.** Yext's Q1 2026 study of 1,800 US locations found that when a query names a particular intent, the page dedicated to that intent becomes the main cited page ([Yext](https://www.yext.com/research/ai-page-citations-specific-intents-need-specific-pages)).
- **Your own site is a top source.** 44% of 6.8 million AI citations were first-party websites ([Yext](https://www.yext.com/blog/ai-citations-86-percent-of-sources-are-brand-managed)).
- **Local SEO experts rank it second.** "Dedicated page for each service" is the number two AI visibility factor in Whitespark's 2026 expert survey ([Whitespark](https://whitespark.ca/local-search-ranking-factors/)).
- **Google wants ordinary good pages, not AI formatting.** Its guide says AI features use the normal index and ranking systems, that structured data is not required, that content does not need to be chunked or written differently for AI, and that page length should suit the reader. It also warns that making a separate page for every query variation mainly to manipulate rankings falls under its scaled content abuse policy ([Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).
- **Schema alone does not raise citations.** Ahrefs compared 1,885 pages that added JSON-LD with 4,000 that did not and found no meaningful lift ([Ahrefs](https://ahrefs.com/blog/schema-ai-citations/)).

So: write pages a worried pet owner would find complete, and treat schema as a way to keep facts consistent.

## The page set for a groomer

| Page | Question it answers | Must contain |
|---|---|---|
| Home | "Who are you, where, for whom?" | One-sentence description, town, species, booking button, phone as text |
| Prices | "How much?" | Table by size and coat, add-ons, what changes the price (layout advice: [service and pricing pages](../../../01-marketing/website-conversion-optimization/service-and-pricing-pages.md)) |
| One page per specialty | "Best groomer for [X]?" | See template below |
| Service area (mobile, house-call) | "Do you come to [town]?" | Every town and ZIP, travel fee rules, parking / power needs |
| FAQ | The 15 phone questions | Short question headings, direct answers |
| About | "Can I trust you?" | Names, years, certifications, insurance, safety practices |
| Policies | "What if...?" | Vaccines, matting, aggression, late and no-show, deposits |

Pick specialties from what you want more of and can prove with photos and reviews: doodles and poodle mixes, double-coated breeds (de-shed, no shave), cats, giant breeds, seniors, puppies, anxious or reactive dogs, hand scissoring or breed-standard trims, de-matting, medicated baths.

## Specialty page template

Lead with the answer. An assistant quoting your page usually lifts the first clear statement it finds (inference from how retrieval summaries work; no vendor documents this).

```
H1: Doodle grooming in [City], [State]

[Business] grooms goldendoodles, labradoodles, bernedoodles and other poodle
mixes in [City] and [nearby towns]. A full doodle groom takes [3-4] hours and
costs $[X]-$[Y] depending on size and coat condition. [Groomer name] has
groomed doodles since [year] and books [N] weeks out.

## What is included
[bath, blow-dry, brush-out, haircut, nails, ears, sanitary trim]

## Prices
| Size | Weight | Price |
| Mini | under 25 lb | $[ ] |
| Medium | 25-45 lb | $[ ] |
| Standard | 45-70 lb | $[ ] |
Matting: $[ ] per 15 minutes of de-matting, or a short reset cut. We ask first and go short only after your written yes; a text is fine.

## How often
Every [4-6] weeks for a longer style; [6-8] for a short clip. Brush to the skin
[3] times a week between visits.

## Our matting policy
[Plain statement. When you suggest a shave, why, and that you wait for the owner's yes before cutting short. Add: "If a mat circles a leg, tail, ear or neck, or you see sores, swelling, a bad smell or maggots, please see your vet first."]

## Questions doodle owners ask
### Can you keep the coat long?
### Do you offer puppy introductions?
### My doodle is nervous. What do you do differently?

## Reviews from doodle owners
[2-3 real reviews, quoted with permission, first name + dog's name and breed]

[Book button]  [Phone]
```

Rules that make the page usable by both people and machines:

1. **Real numbers.** Price ranges, duration, weight bands, lead time. "Call for a quote" gives an assistant nothing to say.
2. **Name the place in text**, not only on a map embed: city, state, neighborhoods, landmarks ("two blocks from the dog park on Elm").
3. **Use the words owners use.** "Doodle", "shedding", "matted", "scared of the dryer", not only trade terms.
4. **State limits honestly.** "We do not groom cats" or "dogs up to 90 lb" prevents wrong-fit leads, and an assistant asked for a cat groomer will not send someone you must turn away.
5. **One topic per page, 400 to 900 words.** No need for artificial "chunks".
6. **Text as text.** Prices and hours in HTML, never only inside an image or PDF menu.
7. **Date it.** "Prices as of January 2027" at the foot of the prices page helps a reader and lets you spot stale pages.

Prompts to draft these pages with an AI assistant from your own facts are in [prompts-and-templates.md](prompts-and-templates.md). Mass-producing near-identical town pages is a known risk; see `scaled-content-risks` in [../ai-for-local-seo/](../ai-for-local-seo/_overview.md).

## FAQ content that gets reused

Write each answer so it stands alone if quoted without the question. Weak: "Yes, we do." Strong: "Yes. [Business] grooms cats on Tuesdays and Thursdays, without sedation, in a dog-free room."

Starter list of questions for a grooming FAQ:

- How much does a full groom cost for a [size] dog?
- How long does a groom take? Can I wait?
- What vaccines do you require? (Name them; note that rabies rules vary by state and county, check locally.)
- Do you groom matted dogs? Will you have to shave?
- Do you cage-dry? Are dogs crated?
- Do you groom cats / giant breeds / aggressive dogs / seniors?
- Do you express anal glands? Brush teeth?
- How far ahead should I book? Do you take walk-ins for nails?
- What is your cancellation and no-show policy?
- Mobile: where do you park, do you need water or power, how many pets per stop?

## Structured data (schema): the 30-minute version

Schema is a block of code in a page that states facts in a fixed vocabulary. Google documents LocalBusiness structured data for Search; evidence that it raises AI citations is absent (above). Do it once for accuracy.

Notes specific to groomers:

- Schema.org has no dedicated "pet groomer" type. Use `LocalBusiness`.
- Storefront salons include a full `address`. Mobile and home-based groomers who do not receive clients at an address should use `areaServed` and leave the street address out, matching how the Google Business Profile is set up.
- Everything in the block must also be visible on the page and match the fact sheet from [aeo-audit-checklist.md](aeo-audit-checklist.md).

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "[BUSINESS NAME]",
  "description": "[One sentence: what, for which animals, where]",
  "url": "https://[YOURSITE].com/",
  "telephone": "+1-[AREA]-[NUMBER]",
  "priceRange": "$[LOW]-$[HIGH]",
  "image": "https://[YOURSITE].com/[PHOTO].jpg",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[STREET]",
    "addressLocality": "[CITY]",
    "addressRegion": "[ST]",
    "postalCode": "[ZIP]",
    "addressCountry": "US"
  },
  "areaServed": ["[CITY]", "[TOWN 2]", "[TOWN 3]"],
  "openingHoursSpecification": [{
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Tuesday","Wednesday","Thursday","Friday","Saturday"],
    "opens": "08:00",
    "closes": "17:00"
  }],
  "sameAs": [
    "[GOOGLE MAPS PROFILE URL]",
    "https://www.yelp.com/biz/[YOUR-PAGE]",
    "https://www.instagram.com/[HANDLE]/"
  ],
  "hasOfferCatalog": {
    "@type": "OfferCatalog",
    "name": "Grooming services",
    "itemListElement": [
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Full groom, doodle 45-70 lb"}, "priceSpecification": {"@type": "PriceSpecification", "minPrice": "[110]", "maxPrice": "[150]", "priceCurrency": "USD"}},
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Cat bath and brush-out"}, "priceSpecification": {"@type": "PriceSpecification", "minPrice": "[70]", "maxPrice": "[95]", "priceCurrency": "USD"}}
    ]
  }
}
```

How to install without a developer:

1. Fill in the brackets (an AI assistant can do this from your fact sheet; prompt in [prompts-and-templates.md](prompts-and-templates.md)).
2. Wrap it in `<script type="application/ld+json">` ... `</script>`.
3. Paste into the home page's header code area. Wix, Squarespace and WordPress SEO plugins each have a field for custom code or structured data; the menu names change, so search your builder's help for "structured data" (not verified per builder).
4. Test with Google's Rich Results Test and fix errors.

Do not mark up reviews you copied from Google or Yelp as your own review schema, and do not invent an aggregate rating. Google's structured data policies restrict self-serving review markup.

## Off-site content you can influence

Your site is one voice. Engines also read what others say (see [ranking-signals-and-citations.md](ranking-signals-and-citations.md)).

- **Listing descriptions:** paste the same specialty sentences into Google, Yelp, Bing and Apple.
- **Review replies:** repeat a service or pet's name only if the reviewer wrote it. Never add a detail that shows who a client is.
- **Partner pages:** give the rescue, vet or trainer a two-sentence blurb that names your specialty and town, so their page says more than a logo.
- **Photo captions on Google and Instagram** (with the owner's written yes to post): "Bernedoodle teddy-bear trim, 6-week maintenance, [City]".

For topics, see [AI search and informational content](../../../01-marketing/content-marketing/ai-search-and-informational-content.md) and [SEO content for groomers](../../../03-pet-marketing/website-and-online-booking-conversion/seo-content-for-groomers.md).

## How a groomer makes money with this

- **Write the prices page first.** It answers the most common pre-booking question for people, assistants and Google's AI caller.
- **Then one specialty page a month**, starting with the service that has the best margin or the emptiest days. A doodle page for a salon whose doodle grooms run $120 to $160 targets its highest ticket.
- **State limits to cut wasted calls.** "No cats, dogs to 80 lb, no walk-ins" saves front-desk minutes every day.
- **Reuse each page three ways:** site page, Google Business Profile service description, and a pinned Instagram post. One writing session, three machine-readable sources.
- **Spend 30 minutes on schema, not $500.** Add the block above, test it, move on.
