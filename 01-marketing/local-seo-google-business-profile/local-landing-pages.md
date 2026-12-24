---
title: Local Landing Pages — Service Pages, City Pages and Schema
domain: marketing
type: local-seo-google-business-profile
angle: local-landing-pages
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [local-ranking-factors.md, service-area-business-rules.md, scripts-and-templates.md, ../website-conversion-optimization/service-and-pricing-pages.md, ../website-conversion-optimization/mobile-and-speed.md, ../website-conversion-optimization/trust-signals.md, ../content-marketing/local-seo-content.md, ../content-marketing/topic-and-keyword-research.md, ../paid-search/landing-pages.md, ../franchise-multi-location-marketing/multi-location-local-seo.md, ../copywriting-persuasion/voice-of-customer-copy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Local Landing Pages

The map pack is won mostly on the profile. The blue links underneath, and increasingly AI answers, are won on your website. This file covers the pages a groomer needs for local search. Page design for conversion is in [../website-conversion-optimization/service-and-pricing-pages.md](../website-conversion-optimization/service-and-pricing-pages.md); blogs and guides are in [../content-marketing/local-seo-content.md](../content-marketing/local-seo-content.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Why pages matter

In the 2026 expert survey (opinion, not Google data) the top local organic factors were: a dedicated page for each service (#1), geographic keyword relevance of content (#2), keywords in the GBP landing page title tag (#4), internal linking (#6) and keywords in landing page headings (#8) ([Whitespark](https://whitespark.ca/local-search-ranking-factors/)). Sterling Sky's 2025 study also found a slight positive correlation between substantive landing-page content and pack rankings ([Sterling Sky](https://www.sterlingsky.ca/what-gets-you-ranking-for-near-me-2025/)).

## The page set

| Page | Needed by | Targets |
|---|---|---|
| Homepage (or location page) — the page your GBP links to | Everyone | "dog groomer [town]", brand |
| One page per core service | Everyone | "cat grooming [town]", "de-shedding", "puppy first groom", "nail trim walk-in" |
| One page per priority town or neighborhood | Mobile, home-based, salons drawing from several towns | "mobile dog grooming [town]" |
| One page per location | Multi-location | "[brand] [neighborhood]" |
| Pricing page | Everyone | "dog grooming prices [town]" |
| FAQ page | Everyone | Question searches and AI answers ([gbp-posts-photos-qa.md](gbp-posts-photos-qa.md)) |
| About / team | Everyone | Trust, and name searches for individual groomers |

A realistic first build for a single salon: homepage + 5 service pages + pricing + FAQ + about = 9 pages. A mobile groomer adds 3-6 town pages.

## Anatomy of the GBP landing page

- **Title tag**: `Dog Grooming in Springfield, IL | Wag & Wash Grooming` (service + town first, brand last, under about 60 characters).
- **H1**: "Dog and Cat Grooming in Springfield".
- Above the fold: one-line promise, star rating and review count, Book button, phone as a tap-to-call link.
- NAP and hours in text (not an image), identical to the profile.
- Embedded Google map of your profile (storefronts).
- Service list linking to each service page.
- Neighborhoods and towns you draw from, named in a sentence.
- 3-5 reviews quoted with first names ([../reviews-reputation/using-reviews-as-marketing.md](../reviews-reputation/using-reviews-as-marketing.md)).
- LocalBusiness schema (below).

Storefront single location: link the profile to the homepage. Multi-location: link each profile to its own location page, never all to the homepage.

## Anatomy of a service page (400-800 words)

1. H1: "Cat Grooming in Springfield".
2. Who it is for and the problem it solves (matting, shedding, nails, a nervous cat).
3. Exactly what is included, step by step.
4. Price or "from" price, and what changes it (size, coat condition, behavior).
5. How long it takes; how often to rebook.
6. 2-3 real before/after photos, each with the owner's written yes first, with descriptive alt text.
7. 3-4 FAQs specific to the service.
8. A real review from a client who had this service, chosen from the ones you already have (do not ask for one that names it).
9. Book button; links to related services and add-ons.

## Anatomy of a city page that deserves to rank

The failure mode is the "doorway page": the same text with the town name swapped. Google's spam policies call this doorway abuse, naming pages for specific regions or cities that funnel people to one place ([Google](https://developers.google.com/search/docs/essentials/spam-policies)). Each town page should carry things that are **true only of that town**:

- Which days your van is in that town; your typical arrival windows.
- Neighborhoods, subdivisions and landmarks you serve there; where you park (driveway, street, apartment complex rules).
- Photos of dogs groomed in that town (with permission) and 2-3 reviews from clients there.
- Local specifics: the dog park where burrs are a problem, lake season, the local leash or licensing rule, HOA parking restrictions for a van.
- Travel fee or minimum for that town, if any.
- Internal links to service pages; a Book button with the town pre-selected if your scheduler supports it.

Rule of thumb: if you cannot write 150 words that are unique to the town, you do not need a page for it yet (unsourced heuristic). Start with the 3-6 towns that matter.

URL pattern: `/mobile-dog-grooming-oakwood/` or `/locations/oakwood/`. Link every town page from a "Service areas" page and the footer.

## LocalBusiness schema

Google's documentation requires only `name` and `address`, and recommends `telephone`, `url`, `openingHoursSpecification`, `geo` (latitude/longitude to at least 5 decimal places) and `priceRange` (under 100 characters). It says to use the most specific LocalBusiness subtype available. Note that Google says `aggregateRating`/`review` markup here is for sites that collect reviews about *other* businesses, so do not mark up your own testimonials expecting stars ([Google Search Central](https://developers.google.com/search/docs/appearance/structured-data/local-business)).

A paste-ready JSON-LD block is in [scripts-and-templates.md](scripts-and-templates.md). Mobile and home-based groomers who hide their address should confirm with their web person how to represent a service area (`areaServed`) without publishing a street address; city, state and ZIP alone is a common approach (unsourced).

Most website builders (Squarespace, Wix, WordPress with an SEO plugin) add basic schema for you; check with Google's Rich Results Test. Platform choice: [../website-conversion-optimization/website-platforms.md](../website-conversion-optimization/website-platforms.md).

## Finding which pages to build

1. In Google Search Console (free), open Performance → Queries. Any query with impressions but no dedicated page is a candidate.
2. In the profile's Performance section, look at the search terms list ([metrics.md](metrics.md)).
3. Type "dog grooming" + your town into Google and read the autocomplete and "People also ask" entries.
4. List what clients ask on the phone. More in [../content-marketing/topic-and-keyword-research.md](../content-marketing/topic-and-keyword-research.md).

Typical high-value grooming queries (unsourced, based on common search behavior): "[town] dog groomer", "mobile dog grooming [town]", "cat groomer near me", "dog nail trim walk in", "doodle groomer", "puppy grooming", "dog grooming prices", "groomer for anxious/senior/aggressive dogs", "de-shedding treatment", "flea bath".

## Technical minimums

- Loads fast on a phone; tap-to-call and Book are visible without scrolling ([../website-conversion-optimization/mobile-and-speed.md](../website-conversion-optimization/mobile-and-speed.md)).
- HTTPS, one canonical domain.
- Each page has a unique title tag and one H1.
- Text is text, not an image of a price list.
- Pages are linked from the menu or footer, not orphaned.

## Hypothetical worked example

A mobile groomer based in Riverton serves five towns. The map pack shows her only in Riverton. She builds pages for Oakwood, Lakeside and Mill Creek with route days, local photos and three local reviews each. Over six months the three pages bring 140 organic visits a month; 5% book (7 bookings, of which about 4 are new clients). A year of that is 48 new clients. With the example van's assumptions ($107 ticket, 70% become regulars, 8 visits) that is about $30,300 of first-year revenue and $25,800 of contribution before paying the owner, and it needs about 6 open slots a week. All figures hypothetical; see [revenue-impact.md](revenue-impact.md).

## How a groomer makes money with this

- Build one page per service you want more of, starting with the highest margin (cat grooming, de-shed packages, hand stripping). Searchers for specific services convert better and haggle less than "cheap dog groomer" searchers (unsourced estimate).
- Put prices or "from" prices on every service page. It is the most-asked question, and it feeds AI answers.
- Mobile groomers: write three honest town pages this month for the towns outside your map-pack radius. This is the main free way to be found there.
- Check that your GBP website link points to the right page with a UTM tag so you can see the traffic and bookings it produces ([../marketing-analytics-attribution/utm-conventions.md](../marketing-analytics-attribution/utm-conventions.md)).
- Do not publish 40 swapped-name city pages. Ten minutes of unique detail per page beats volume.
