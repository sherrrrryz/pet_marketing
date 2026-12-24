---
title: Paid ads skills and connectors — overview
domain: skills
type: paid-ads
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../../01-marketing/paid-search/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../01-marketing/booking-funnel/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Paid ads skills and connectors — overview

## What this category covers

Packaged agent capabilities for paid advertising: strategy and audit skills for Google, Meta and Local Services Ads, ad copy skills, conversion tracking for ads, and the MCP servers that let an agent read or change an ad account. Organic channels, general analytics and landing pages belong to other categories (see [taxonomy](../_taxonomy.md)).

Every item was opened on 2026-12-24. Each file states how far verification went: skill text read, README or vendor documentation read, or listing only.

## Why it matters for grooming revenue

Paid search is the one channel a groomer can switch on this week and off when the book is full. It is also where small accounts lose money without noticing, through default settings, unreviewed search terms and uncounted phone calls. An agent with the right skill can do the weekly review an owner never gets to. An agent with write access to the account can also spend the month's budget by mistake. So this category is about two questions: which skill knows local advertising, and how much control to hand over. The underlying knowledge is in [paid search for groomers](../../01-marketing/paid-search/_overview.md).

## Files in this folder

| File | What it is |
|---|---|
| [comparison.md](comparison.md) | Side-by-side tables (advisory, read connectors, write connectors), write-access risk, job-to-skill picks, gaps |
| [coreyhaines31--ads.md](coreyhaines31--ads.md) | Deepest general strategy and diagnosis skill; B2B framing |
| [coreyhaines31--ad-creative.md](coreyhaines31--ad-creative.md) | Ad copy grounded in reviews and winning ads |
| [coreyhaines31--conversion-tracking.md](coreyhaines31--conversion-tracking.md) | Tracking set-up and audit; the only real call-conversion method |
| [anthropic-small-business--ad-manager.md](anthropic-small-business--ad-manager.md) | Owner-facing verdict per campaign from CSV exports, with each change priced and approved separately |
| [agricidaniel--paid-ads.md](agricidaniel--paid-ads.md) | 34-skill audit plugin with deterministic waste math; drafts only |
| [thatrebeccarae--google-ads.md](thatrebeccarae--google-ads.md) | 74-check scored Google audit; lighter to install |
| [indranilbanerjee--paid-advertising.md](indranilbanerjee--paid-advertising.md) | Agency-style plugin; best documented launch approval pattern |
| [kostja94--google-ads.md](kostja94--google-ads.md) | Compact platform skills with an explicit small-budget mode |
| [alirezarezvani--paid-ads.md](alirezarezvani--paid-ads.md) | Older derivative of the coreyhaines31 skill plus scoring scripts |
| [garrettjsmith--lsa-ads.md](garrettjsmith--lsa-ads.md) | Local Services Ads planning skill |
| [cluster--garrettjsmith-local-ppc-and-map-ads.md](cluster--garrettjsmith-local-ppc-and-map-ads.md) | Local Google Ads, map-pack ads and an LSA rank tracker wrapper |
| [insightfulpipe--local-services-ads-manager.md](insightfulpipe--local-services-ads-manager.md) | Local Services Ads audit by cost per booked job |
| [insightfulpipe--local-lead-ads-planner.md](insightfulpipe--local-lead-ads-planner.md) | Yelp, Nextdoor, Angi and Thumbtack spend judged by booked jobs |
| [mardab96--local-business-ads-skills.md](mardab96--local-business-ads-skills.md) | 20 read-only checks for small local accounts: cost per booked job, missed-call hours, out-of-area spend |
| [google--ads-mcp.md](google--ads-mcp.md) | Google's official server: read plus a narrow set of guarded writes |
| [meta--ads-mcp.md](meta--ads-mcp.md) | Meta's official hosted server: read and full campaign writes, open beta |
| [cluster--third-party-ads-mcp-servers.md](cluster--third-party-ads-mcp-servers.md) | Windsor.ai, Pipeboard, Markifact, Adspirer, Ryze, cohnen |
| [cluster--other-platform-ads-connectors.md](cluster--other-platform-ads-connectors.md) | Microsoft, TikTok, Spotify; Nextdoor and Yelp checked and absent |
| [n8n--google-ads-search-terms-template.md](n8n--google-ads-search-terms-template.md) | Non-Claude equivalent: a scheduled search-terms workflow |

## The landscape in a paragraph

The field is crowded at the top and thin where groomers need it. The folder holds about 27 distinct skills, packs and connectors across 19 files. The general-purpose packs come from five community publishers (coreyhaines31, AgriciDaniel, thatrebeccarae, indranilbanerjee, kostja94), with alirezarezvani's as a derivative. All are free, mostly MIT, and all are written for software or ecommerce advertisers. Anthropic's `small-business` plugin adds one owner-facing skill, `ad-manager`. Local paid advertising is served by two small packs: garrettjsmith's `localseoskills` (168 stars) and InsightfulPipe's `local-skills` (2 stars). On the connector side, Google and Meta now both publish official MCP servers, Microsoft and TikTok have followed, and at least five vendors sell hosted multi-platform servers. The official Anthropic marketing plugin installed on this machine has no ads skill: a search of its files for Google Ads, paid search, PPC and Local Services returned nothing. Nothing in the category is built for pet businesses.

## The four questions asked for groomers

- **Local Services Ads:** covered by two skills only, [lsa-ads](garrettjsmith--lsa-ads.md) and [local-services-ads-manager](insightfulpipe--local-services-ads-manager.md). No general pack covers it. Neither mentions pet grooming or the 2026 migration into Performance Max pay-per-lead campaigns.
- **Performance Max for local or store goals:** not covered in working depth by any skill.
- **Call tracking:** one deep treatment, inside [conversion-tracking](coreyhaines31--conversion-tracking.md). Elsewhere it is a checklist line.
- **Small local budgets ($300 to $1,500 a month):** no skill is written for exactly this range. The nearest is [mardab96's local ads pack](mardab96--local-business-ads-skills.md), with a small-account mode. Other useful rules are in [kostja94's google-ads](kostja94--google-ads.md) for set-up and [ad-manager](anthropic-small-business--ad-manager.md) for how much evidence to wait for.

Detail and evidence are in [comparison.md](comparison.md).

## Choices made

- garrettjsmith's four paid skills are filed here, not under `seo-and-local-seo/`, because their job is paid placement. The rest of that pack belongs to the SEO category.
- Windsor.ai is owned by `analytics-and-reporting/` in the taxonomy. It appears here only inside the third-party cluster, for its ad-account write actions.
- Official Microsoft and TikTok servers are recorded as listing-only because only a marketing or help page could be read.

## Checked and dropped

- `google-marketing-solutions/google_ads_mcp`: repository not found (404).
- `doddlehq/local-ads` (seen on a skills directory): repository not found; not opened elsewhere.
- `mikefilsaime-groove/clickcampaigns-for-claude-code-in-cursor` `local-ads` skill: repository is archived (last push 2026-03-21), no licence, 6 stars; skill text not read.
- Custom GPTs for Google Ads (several seen in search results via third-party GPT directories, plus an Adspirer GPT): none opened on the GPT Store, so none catalogued.
- Nextdoor Ads MCP: no official server found; third-party wrappers seen in search, not opened.
- Yelp Ads MCP: none found.
- Amazon Ads MCP: cited by two skill packs as a partner open beta; not relevant to groomers and not opened.
- Synter, GoMarble, Flyweel, Funnel and Supermetrics ads servers: seen on a vendor comparison page or as repository metadata only; not opened. Supermetrics belongs to `analytics-and-reporting/`.
- Other n8n Google Ads templates (10718, 14449, 16310, 12288): seen in search, not opened; mentioned in the n8n file.
- Per-platform skills for LinkedIn, Reddit, Pinterest, Snapchat, X, Apple, Amazon, connected TV and app installs inside the packs above: exist in the repository trees, not relevant to groomers, not read.

## Could not verify

- Whether Meta's server creates objects paused or asks before activating; only a competitor's README says so.
- Meta's and TikTok's connector pricing, and TikTok's safeguards.
- Microsoft's endpoint, sign-in and exact tool list.
- Pipeboard's and Ryze's prices on their own sites.
- Whether Google's official server can read Local Services lead data in practice. It passes queries through, so it looks possible, but this was not tested.

## Related knowledge in other domains

- [Paid search for groomers](../../01-marketing/paid-search/_overview.md): the method these skills should apply, including Local Services Ads eligibility, budgets, negatives and tracking.
- [Local SEO and Google Business Profile](../../01-marketing/local-seo-google-business-profile/_overview.md): the profile that location assets and Local Services Ads depend on.
- [Booking funnel](../../01-marketing/booking-funnel/_overview.md) and [website conversion](../../01-marketing/website-conversion-optimization/_overview.md): where ad clicks land.
- [Unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md): the ceiling on what a new client may cost.
- [Reviews and reputation](../../01-marketing/reviews-reputation/_overview.md): reviews drive Local Services Ads rank and map-pack ad click-through.
- `../../05-lead-conversion/_taxonomy.md`: answering the calls ads generate.
- [AI risks and compliance](../../04-ai/risks-and-compliance/_overview.md): agent permissions and oversight.
- `../../03-pet-marketing/_taxonomy.md` and `../../02-pet-grooming/_taxonomy.md`: grooming-specific context no ads skill carries.

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

Before spending, write down a total test budget, an end date and the cost per booked client at which you stop.

1. Start with advice-only skills and exports. A local planning skill plus the tracking skill costs nothing and cannot spend a dollar by mistake.
2. Make the weekly search-terms review the one habit: ten minutes, approve negatives, done.
3. Once a month, use [ad-manager](anthropic-small-business--ad-manager.md) on your exports to work out cost per booked new client and compare it with what a first-year client leaves after groomer pay.
4. If you connect a live account, grant read access first. Allow writes only for negatives and pauses, each confirmed. Keep budgets and launches manual and set a spending cap in the ad platform.
5. If Local Services Ads are open to your address and category, use the two LSA skills in order: plan, then audit by booked client and missed calls.
