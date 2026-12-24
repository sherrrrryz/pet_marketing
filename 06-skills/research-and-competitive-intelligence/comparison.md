---
title: Research and competitive intelligence skills compared
domain: skills
type: research-and-competitive-intelligence
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, ../_taxonomy.md, ../../03-pet-marketing/_taxonomy.md, ../../01-marketing/reviews-reputation/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Research and competitive intelligence skills compared

**Before installing anything listed here,** have someone read its instructions and any scripts, and keep to the version they read. For official vendor plugins, check the permissions they ask for. Remove client names and contact details from anything you paste in.

The 21 skill files in this folder split into two kinds that do different work and are useless alone for a local teardown:

- **Method skills** tell the agent how to think: what to collect, how to label evidence, what template to fill. They collect little or nothing themselves.
- **Data connectors** fetch facts (listings, reviews, prices, routes, traffic estimates, survey responses). They carry almost no method.

## Side by side

### Method skills

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [competitive-brief (marketing)](anthropic-marketing--competitive-brief.md) | Anthropic | claude-skill | Cowork, Claude Code | Messaging and positioning comparison, battlecard | medium | low (templates) | web search | markdown brief | 3 | free |
| [competitive-brief (product-management)](anthropic-product-management--competitive-brief.md) | Anthropic | claude-skill | Cowork, Claude Code | Rated feature matrix, competitor rings, win/loss, trends | medium | medium | web search | markdown brief with tables | 3 | free |
| [synthesize-research](anthropic-product-management--synthesize-research.md) | Anthropic | claude-skill | Cowork, Claude Code | Thematic synthesis of feedback | deep | medium | none | findings report | 4 | free |
| [user-research + research-synthesis](cluster--anthropic-design-user-research-and-research-synthesis.md) | Anthropic | claude-skill | Cowork, Claude Code | Study planning; synthesis template | shallow | low | none | plan, guide, template report | 3 | free |
| [deep-research](anthropic--deep-research.md) | Anthropic | claude-skill | Cowork, Claude Code | Multi-agent cited report on any topic | deep (orchestration) | high on sourcing | subagents, web search | notes + report files | 3 | free (usage) |
| [competitor-profiling](coreyhaines31--competitor-profiling.md) | coreyhaines31 | skill-pack | any SKILL.md agent | Dated per-competitor profiles | deep | high (observed / inferred / implication) | Firecrawl + DataForSEO, or WebFetch | profile files + raw data folders | 3 | free + data |
| [customer-research](coreyhaines31--customer-research.md) | coreyhaines31 | skill-pack | any SKILL.md agent | Analyze, mine online, interview and survey | deep | high (confidence rules) | none | quote bank, personas, synthesis | 4 | free |
| [reverse-engineer-marketing](coreyhaines31--reverse-engineer-marketing.md) | coreyhaines31 | skill-pack | agents with Node | Dated growth teardown, 31 industry packs | very deep | very high | script; optional paid data | playbook + CSVs | 3 | free to ~$5 a run |
| [market-research](alirezarezvani--market-research.md) | alirezarezvani | skill-pack | six coding agents | Market sizing, sample size, segment scoring | medium | high (never one number) | Python | calculated results + brief | 3 | free |
| [competitive-teardown + competitive-intel](cluster--alirezarezvani-competitive-teardown-and-competitive-intel.md) | alirezarezvani | skill-pack | coding agents | 12-dimension scorecard; tracking system | medium | medium | web | scorecard, SWOT, battlecards | 2 | free |
| [competitor-analysis / monitor / alerts](cluster--digital-marketing-pro-competitor-skills.md) | digital-marketing-pro | claude-plugin | Claude Code, Cowork | Channel-by-channel analysis; baselines; alert rules | medium | medium | brand profile, Python, Slack/email | report, baselines, alert config | 3 | free (AGPL) |

### Data connectors and templates

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [Firecrawl plugin](firecrawl--firecrawl-plugin.md) | Firecrawl | claude-plugin | Claude Code, MCP clients | Local business search, reviews, rating trend, price pages, research | medium | medium (source rules) | Firecrawl MCP | ranked lists, price tables | 4 | credits |
| [Nimble local-places](nimble--local-places.md) | Nimble | claude-plugin | Claude Code, Cowork, claude.ai, or agents with a shell | Local business census with enrichment and map | deep | high (confidence scoring) | Nimble connector (free sign-in) or CLI | table, cards, HTML map | 4 | account |
| [Apify skill + MCP](apify--ultimate-scraper-and-mcp.md) | Apify | mcp-server | most clients | Maps listings, Maps and Yelp reviews, ad library, page changes | medium | low | Apify account | CSV / JSON datasets | 4 | per run |
| [Outscraper MCP](outscraper--mcp.md) | Outscraper | mcp-server | most clients | Maps search and reviews, Yelp, date cutoff | shallow | none | account | records | 4 | 500 businesses and 500 reviews free per 30 days, then $3 per 1,000 |
| [Bright Data plugin](brightdata--brightdata-plugin.md) | Bright Data | claude-plugin | coding agents, MCP | Scrapers, search results, answer engines | medium (routing) | high on product choice | CLI or MCP | JSON | 3 | per use |
| [Exa / Tavily / You.com / Zyte](cluster--search-api-connectors.md) | vendors | claude-plugin | coding agents, MCP | General search, research, monitor | shallow | low | vendor key | results, reports | 2 | per use |
| [Google Maps agent tools MCP](google--maps-experience-agent-tools-mcp.md) | Google | mcp-server | MCP clients | Place search (five per query), routes, weather | shallow | none (terms only) | Google Cloud project | summaries, IDs, drive times | 3 | free tier then per request |
| [Similarweb MCP](similarweb--mcp.md) | Similarweb | mcp-server | Claude, Cursor, others | Traffic and keyword estimates | shallow | none | paid API plan | metrics | 1 | subscription |
| [Typeform MCP](typeform--mcp.md) | Typeform | mcp-server | Claude, ChatGPT, MCP | Build surveys, read responses | shallow | none | Typeform account | forms, responses | 4 | Free: 10 responses a month; $39 for 100 |
| [n8n review digest](n8n--local-review-intelligence-digest.md) | n8n community | agent-template | n8n | Weekly competitor complaint digest | shallow | fixed pipeline | n8n, MintAPI, OpenAI | email | 4 | APIs |

## How they actually differ

**Scope.** Four method skills write a competitor brief and overlap heavily: the two Anthropic `competitive-brief` skills, alirezarezvani's teardown/intel pair, and digital-marketing-pro's analysis. They differ in which lens they take. Anthropic marketing reads messaging; Anthropic product-management rates a feature matrix; alirezarezvani scores twelve fixed dimensions; digital-marketing-pro walks marketing channels including AI visibility. coreyhaines31 splits the job three ways instead: `competitor-profiling` (what they are today), `reverse-engineer-marketing` (how they got there, in date order), and `competitors` (public comparison pages, filed outside this category).

**Depth.** Largest by far is `reverse-engineer-marketing` (29 KB plus 31 industry packs and a script). The thinnest are the Anthropic design pair (under 5 KB combined) and the search connectors.

**Opinionatedness and evidence discipline.** This is the real dividing line. Only the coreyhaines31 skills and Anthropic's `deep-research` force a separation between what was observed and what was inferred, forbid filling gaps, and date every fact. The Anthropic briefs, alirezarezvani and digital-marketing-pro ask for honesty but give the agent a template to fill, which invites confident guesses about a salon that publishes no prices. `market-research` is opinionated in a different way: it does arithmetic in code and refuses a single unsourced number.

**Near-duplicates.** Anthropic's `synthesize-research` and design `research-synthesis` do the same job; use the first. alirezarezvani's `competitive-intel` is close to Anthropic product-management's brief plus a cadence. Tavily's research skill reproduces the decomposition pattern of Anthropic's `deep-research`. Apify, Outscraper, Bright Data and Firecrawl's maps provider all return Google Maps listings and reviews; they differ in packaging, not in the underlying facts.

**Required tools.** Method skills from Anthropic need only web search. coreyhaines31's profiling expects Firecrawl and DataForSEO but degrades to built-in fetch. Bright Data, Tavily and the Apify skill assume a command line; Nimble, Outscraper, Typeform, Similarweb, Firecrawl and the Apify MCP connect as remote servers, which is the only route realistic for a non-technical owner.

**Output.** Briefs and reports (Anthropic), dated files with raw data kept for diffing (coreyhaines31), calculated numbers (market-research), datasets (scrapers), an email (n8n).

**Generic versus local.** No method skill here was written for a local consumer service. The nearest are the local-services pack inside `reverse-engineer-marketing` (built around home trades) and digital-marketing-pro's channel analysis. Local awareness lives in the connectors: Firecrawl's `local-businesses`, Nimble's `local-places`, the Apify review pipelines, Outscraper, and Google's own server.

## The pairing that produces a usable local competitor teardown

A teardown for a groomer has five parts: who the rivals are, what they charge and offer, what their reviews say, how their Google profile is set up, and how hard it is to book. No single item covers more than three.

**Recommended pairing:** `competitor-profiling` (method, evidence rules, dated files) **+ Firecrawl plugin** (rival list with ratings and trend via `local-businesses`; price pages via `prices-and-plans`) **+ `customer-research` or `synthesize-research`** for the review themes. Firecrawl is the stack `competitor-profiling` already expects, so the two fit without glue. The owner supplies a grooming field list in the prompt (services, size tiers, add-ons, policies, booking method).

**When review volume matters** (several hundred reviews per rival), swap the review step to Apify or Outscraper and hand the CSV to `synthesize-research`.

**Lowest-effort version** for an owner with only the installed Anthropic plugins: `/competitive-brief` from product-management with a pasted list of rivals and copied reviews, then `/synthesize-research`. It works, but expect gaps and unlabelled guesses where web search cannot see prices or reviews.

**What still has to be done by hand in every pairing:** reading GBP primary and secondary categories and services, and walking each rival's booking flow as a customer (count the steps, note deposit and first-available date). The coreyhaines31 teardown skill's rule applies: only do this as a genuine prospective customer, never with a fake booking.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| List every groomer in my area with ratings and hours | Nimble local-places | Firecrawl local-businesses | Nimble de-duplicates across sources, scores how complete the data is, and maps; Firecrawl is easier to connect |
| Compare rivals' prices and service menus | competitor-profiling + Firecrawl prices-and-plans | Anthropic product-management competitive-brief | Fetches the price from the rival's own page, dates it, records "not published" instead of guessing |
| Mine my own and rivals' reviews for what owners value and complain about | Apify or Outscraper + customer-research | Firecrawl reviews + synthesize-research | Volume of review text plus confidence rules and a quote bank |
| Find the positioning nobody local owns | Anthropic marketing competitive-brief | customer-research (competitive summary deliverable) | Only skill that analyses messaging itself |
| Survey my clients | customer-research + Typeform MCP | Anthropic design user-research | Method for what to ask plus a tool that builds the form and reads replies |
| How many replies do I need | alirezarezvani market-research | Anthropic design user-research table | Computes sample size with small-population correction |
| Choose a second location | Nimble local-places + market-research | Anthropic deep-research | Competitor census plus two-method market sizing; deep-research for rents, zoning and demographics |
| Plan a mobile route or service area | Google Maps agent tools MCP | Nimble local-places map | Drive times from the official source; map shows underserved pockets |
| Watch rivals monthly | n8n review digest | digital-marketing-pro competitor-monitor; Tavily monitor | Runs unattended; the others need a session or a scheduler |
| Study how a chain or franchise grew | reverse-engineer-marketing | Anthropic deep-research | Dated moves, pricing history, review velocity; Similarweb only if already licensed |
| Industry-level questions (price ranges, regulations) | Anthropic deep-research | Tavily or You.com research | Cited report with gaps stated |

## What is missing

1. **No local-service teardown skill.** Nothing combines the five parts above for a consumer local business. Every method skill's template has to be re-labelled from software fields (integrations, changelog, G2) to grooming fields (size tiers, add-ons, matting and no-show policy, cage-free or one-on-one claims, breeds refused).
2. **No competitor GBP audit.** No skill compares primary and secondary categories, listed services, attributes, photo count and recency, post cadence, Q&A and booking-link presence across rivals. Apify's Maps scraper returns a category field; nothing interprets it.
3. **No booking-friction audit.** No skill counts steps to book, checks whether prices appear before commitment, records deposit rules or first-available appointment. This is where local rivals differ most.
4. **No pet-owner review taxonomy.** Review synthesis skills find themes from scratch each time. A fixed grooming code list (handling and safety, haircut accuracy, wait and pickup time, communication and photos, price surprises, matting fees, anxious or senior dogs, cleanliness, rebooking ease) would make results comparable across rivals and over time.
5. **No price normalization.** Grooming prices vary by breed, size, coat and condition, and are often "starting at". No skill builds a like-for-like comparison (for example a 25 lb doodle full groom) or handles unpublished prices beyond flagging them.
6. **No trade-area or route skill.** Market sizing and drive-time tools exist separately; nothing turns households, dog-ownership rates, competitor density and drive time into a location or mobile-zone recommendation.
7. **No survey kit for groomers.** Typeform builds forms; no skill supplies tested question sets (post-visit, lapsed-client, price-change, membership interest) or handles distribution by text through grooming software.
8. **No terms-of-service guidance for review scraping.** The scraper skills cover cost and credentials, not what may be stored or republished. Only Google's own server states its restrictions.
9. **Monitoring needs a scheduler.** Skills describe cadences but only the n8n template runs unattended; none keeps a dated local competitor record (prices, review counts, rating) month over month except coreyhaines31's raw-folder convention.
10. **Nothing for Nextdoor and local Facebook groups**, where owners ask for groomer recommendations; no connector or method covers them.

## How a groomer makes money with this

1. **This week, with no new tools:** paste your last 100 reviews and 100 from your two nearest rivals into `/synthesize-research`. Put the top praise theme in your GBP description and homepage headline; turn the rivals' top complaint into one sentence of your offer.
2. **This month:** build a dated price sheet of five rivals for one reference dog (say a 25 lb doodle full groom) using the recommended pairing. If you are below the median with a higher rating, raise that price $5–$10; on 60 such grooms a month, $5 is $3,600 a year in extra sales if nobody leaves, before any groomer commission (worked example, not a benchmark).
3. **This quarter:** survey active clients with one pulse question and lapsed clients with three. Text or email only those with a recorded opt-in for that channel, with an opt-out line; leave out anyone who opted out, has an open complaint or whose pet has died. Ask every client for a review in the same neutral words, not just the happy ones. Then fix the most-cited reason for leaving.
4. **Before any lease or new mobile zone:** run the competitor census and two-method sizing, and compute drive times, before committing.
5. **Keep it honest and legal:** label every competitor fact with a source and date, never publish scraped review text or name reviewers, and never make fake bookings to study a rival.
