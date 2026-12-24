---
title: Search Campaigns for Groomers — AI Max, Broad Match, Smart Bidding and Ads in AI Answers
domain: ai
type: ai-paid-ads
angle: ai-max-and-search-smart-bidding
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, pmax-for-local-services.md, budget-and-bidding-guardrails.md, conversion-tracking-for-ai-bidding.md, ad-account-audit-prompts.md, numbers-and-benchmarks.md, ../ai-search-and-aeo/, ../generative-copywriting/, ../../../01-marketing/paid-search/, ../../../01-marketing/paid-search/keywords-and-negatives.md, ../../../01-marketing/paid-search/google-ads-account-structure.md, ../../../03-pet-marketing/paid-ads-for-groomers/google-search-ads.md, ../../../01-marketing/paid-search/landing-pages.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Search campaigns for groomers: AI Max, broad match, Smart Bidding

A Google Search campaign is the second thing to buy after Local Services Ads. It shows a text ad when someone searches a phrase you chose. In 2026 Google layers three kinds of automation on top: Smart Bidding, broad match, and AI Max.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The three layers

### Smart Bidding

Google sets the bid in each auction to hit a goal ([Google Ads Help](https://support.google.com/google-ads/answer/7065882)). Two strategies matter here:

- **Maximize conversions**: spend the budget to get as many conversions as possible. No target. Google recommends it for budget-constrained campaigns and says to prefer it over a standalone target where available ([Google Ads Help](https://support.google.com/google-ads/answer/6268632)).
- **Target CPA**: aim for an average cost per conversion you name. Google says it can start with no conversion history; the common practitioner rule is to wait for about 30 conversions in 30 days at the strategy level ([Search Engine Journal](https://www.searchenginejournal.com/the-lead-gen-smart-bidding-spectrum-how-to-balance-data-density-and-lead-quality/599337/)). A target set too low makes the campaign stop serving.

For evaluation, Google suggests judging performance over periods with at least 30 conversions ([Google Ads Help](https://support.google.com/google-ads/answer/7065882)). For a groomer that can be two to three months. Do not judge a week.

### Broad match

A broad match keyword such as `dog groomer` can match any search Google's models think is related: "poodle haircut near me", "puppy first bath", and also "dog grooming school". It only makes sense paired with Smart Bidding and a negative keyword list.

### AI Max for Search

AI Max is a one-click bundle added to an existing Search campaign. It left beta and Google describes three parts ([Google Ads Help](https://support.google.com/google-ads/answer/15910187); [Google announcement](https://business.google.com/us/accelerate/announcements/ai-max-for-search-campaigns/)):

| Part | What it does | Control |
|---|---|---|
| Search term matching | Finds searches beyond your keywords using broad match and keywordless matching from your pages and ads | Can be switched off per ad group; negatives still apply |
| Text customization (formerly automatically created assets) | Writes headlines and descriptions from your site and existing ads | On/off at campaign level |
| Final URL expansion | Sends the click to whichever page on your site it judges most relevant | URL exclusions; requires text customization on |

Plus brand settings, "locations of interest" at ad-group level, and an "AI Max" label in the search terms report so you can see what it matched.

**Does it work?** Google's claim: advertisers who turn it on typically see 14% more conversions at similar CPA (Google internal data, 2025, non-retail). Independent results are mixed. One practitioner's four-month test found AI Max conversions cost about 90% more than phrase match in the same account, and a retail study of about 250 campaigns found lower return than traditional match types ([PPC Land](https://ppc.land/independent-tests-show-ai-max-underperforms-traditional-match-types/); [Search Engine Journal](https://www.searchenginejournal.com/what-smecs-data-reveals-about-ai-max-performance/568866/)). None of these studies is about local services.

**Recommendation for a groomer.** Leave AI Max off until the campaign is producing 20+ real conversions a month on phrase and exact match. A small account has a short list of searches that mean "I need a groomer near me". Expansion mostly finds the long tail of weaker intent. If you test it, do it as a campaign experiment (50/50 split) for six weeks, with final URL expansion off or every non-booking page excluded.

## Ads inside AI Overviews and AI Mode

Google shows ads in and around its AI answers. Per Google's help page, AI Max for Search, broad match Search, Shopping and Performance Max are eligible ([Google Ads Help](https://support.google.com/google-ads/answer/18826097)). Google's Ads Liaison had said only broad match or keywordless targeting could trigger ads within AI Overviews, and that AI Max was not required ([Search Engine Land](https://searchengineland.com/ginny-marvin-clarifies-ai-max-ai-search-ads-and-what-advertisers-should-prioritize-after-gml-479838)). In December 2026 the documentation was updated to say exact and phrase match keywords are also eligible when the query shows direct commercial intent ([Search Engine Roundtable, Dec 4, 2026](https://www.seroundtable.com/google-ads-exact-phrase-match-ai-42680.html)).

So a plain phrase-match campaign is no longer locked out of AI answers for "book a dog groomer in [city]" style queries. You do not need AI Max just to stay visible. Organic visibility in AI answers is covered in [../ai-search-and-aeo/](../ai-search-and-aeo/).

## The Search campaign to build

**Structure: one campaign, two or three ad groups.**

| Ad group | Phrase / exact keywords (examples) | Landing page |
|---|---|---|
| Core | "dog groomer near me", "dog grooming [city]", "pet groomer [city]", "dog groomers [neighborhood]" | Booking page |
| Mobile (if you are mobile) | "mobile dog grooming [city]", "mobile groomer near me", "in home dog grooming" | Mobile service page with ZIP list |
| Specialty (only what you want more of) | "cat grooming [city]", "doodle groomer [city]", "puppy grooming [city]", "dog nail trim near me" | Matching service page |

**Settings**

1. Networks: untick Display Network and Search Partners.
2. Locations: your ZIPs or a radius. Location options: "Presence: people in or regularly in your included locations".
3. Bidding: Maximize conversions, no target, with a real conversion (see [conversion-tracking-for-ai-bidding.md](conversion-tracking-for-ai-bidding.md)). If you have no conversion tracking yet, use Maximize clicks with a maximum CPC bid limit of about $5 for the first two weeks while you install tracking. Grooming keywords are reported at roughly $3 to $7 a click in competitive metros ([Graphed](https://www.graphed.com/blog/google-ads-for-pet-grooming), vendor blog).
4. Ad schedule: hours when someone can answer, or all hours if online booking works without a call.
5. Negatives on day one: school, course, class, training, certification, jobs, hiring, salary, career, how to, diy, at home (unless you offer in-home), clippers, scissors, table, tub, supplies, wholesale, kit, shampoo, free, petsmart, petco (decide deliberately), youtube, video, game. "Free" as a phrase also blocks "fear free groomer" and "cage free grooming". If you want those searches, block "free grooming" and "for free" instead.
6. Assets: call asset with call reporting on, location asset (linked Business Profile), 4+ sitelinks (Book Online, Prices, Cat Grooming, Reviews), callouts, structured snippets (Services).
7. One responsive search ad per ad group: 10 to 15 headlines, 4 descriptions. Pin the city name and "Book Online" style headline into positions 1 and 2 if text customization is off. Note that when final URL expansion picks a different page, pinned assets may not be used ([Google Ads Help](https://support.google.com/google-ads/answer/15910187)).
8. Decline auto-applied recommendations: Recommendations > Auto-apply > untick everything, especially "Add broad match keywords" and "Add new keywords".

**Weekly 10-minute routine**

- Insights and reports > Search terms. Add irrelevant terms as negatives. Add good new terms as phrase keywords.
- Check calls and bookings against the appointment book.
- Change nothing else. Each significant change restarts learning.

## When to graduate

| Stage | Trigger | Move |
|---|---|---|
| 1 | No tracking | Maximize clicks with bid cap, phrase/exact |
| 2 | Tracking verified | Maximize conversions, phrase/exact |
| 3 | 30+ conversions in 30 days | Add Target CPA at 10 to 20% above your trailing 30-day CPA, then lower slowly |
| 4 | Impression share above 80% on core terms and budget unspent | Test broad match in one ad group, or AI Max as an experiment |

Smart Bidding Exploration, Google's newer opt-in that loosens the target to reach more queries, requires Target ROAS bidding and a campaign not limited by budget ([Google Ads Help](https://support.google.com/google-ads/answer/18743168)), so it is not relevant to a lead-gen groomer account.

## How a groomer makes money with this

- At the 2026 Animals & Pets benchmark of $4.06 a click and 16.22% conversion ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)), $450 a month buys about 110 clicks and about 18 leads. A small new account should plan for half that conversion rate until proven.
- Keep keywords to the 10 to 20 phrases that mean "I want to book". Every dollar on "how to groom a doodle at home" is lost.
- Send clicks to a page with a Book Now button and a tap-to-call number above the fold. See [../../../01-marketing/website-conversion-optimization/_overview.md](../../../01-marketing/website-conversion-optimization/_overview.md).
- Use specialty ad groups to steer mix toward higher tickets (large doodles, cats, de-shed packages) when the book is nearly full.
- Hold AI Max and broad match back as growth levers for later. Turn them on one at a time, as experiments, with booked appointments as the scoreboard.
