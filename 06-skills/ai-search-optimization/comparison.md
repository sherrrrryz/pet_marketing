---
title: AI search optimization skills — comparison
domain: skills
type: ai-search-optimization
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, garrettjsmith--ai-local-search.md, local-falcon--mcp-server.md, coreyhaines31--ai-seo.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# AI search optimization skills — comparison

**Before installing anything listed here,** have someone read its instructions and any scripts, and keep to the version they read. For official vendor plugins, check the permissions they ask for.

All facts below come from the skill texts and vendor docs read on 2026-12-24; details and sources are in each skill's file.

## Side by side

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Local-business fit (1–5) | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [ai-local-search](garrettjsmith--ai-local-search.md) | Garrett Smith | Claude skill in a plugin | Claude Code, Cowork, other skill-reading agents | Local businesses in AI answers | Medium (short, routes to siblings) | Medium; candid about uncertainty | None; Local Falcon for scans | Advice plus next-skill routing table | 5 | Free |
| [Local Falcon MCP](local-falcon--mcp-server.md) | Local Falcon | MCP server | Claude, ChatGPT, any MCP client | Geo-grid scans of maps and AI answers; GBP tools including posts and review replies | Deep (data), no method | Low | Paid account, credits | Report data, heatmap widget | 4 | MCP on every plan from Starter $24.99/month; 5x5 scan is 25 credits |
| [ai-seo](coreyhaines31--ai-seo.md) | Corey Haines | Claude skill | Any skill-reading agent | Full AI-search method for brands | Deep (16 references, evals, script) | High; explicit refusals and evidence ranking | None; optional Node, SEO tools | Audit tables, checklists | 3 | Free |
| [seo-geo](agricidaniel--seo-geo.md) | AgriciDaniel | Claude skill in a plugin | Claude Code and others | Site / URL readiness audit | Deep | Very high; defers to Google, bans invented scores | Web fetch; optional DataForSEO | `GEO-ANALYSIS.md` with query log | 3 | Free |
| [geo-seo-claude](zubair-trabzada--geo-seo-claude.md) | zubair-trabzada | Skill pack | Claude Code | Full audit, reports, sales pipeline | Deep in breadth | High; rubric scores for everything | Python, installer | Markdown and PDF reports, JSON-LD, llms.txt | 3 | Free |
| [digital-marketing-pro AEO/GEO](cluster--digital-marketing-pro-aeo-geo.md) | Indranil Banerjee | Plugin skills | Claude Code, Cowork | Strategy, audit, monitoring, entity audit | Deep | Very high; every recommendation needs a metric and date | Python; optional tracker or API keys | Scorecards, trend, tracked recommendations | 3 | Free (AGPL) |
| [n8n visibility tracker](incrementors--n8n-ai-brand-visibility-tracker.md) | Incrementors | Agent template | n8n | Weekly mention / citation log, two engines | Shallow | Low | OpenAI and Perplexity keys, Sheets, Gmail, Slack | Spreadsheet, email, Slack alert | 3 | Free template, API usage |
| [Tracker MCP servers](cluster--ai-visibility-tracker-mcp-servers.md) | Profound, Peec, Otterly, Scrunch, Ahrefs | MCP servers | Any MCP client | Query tracked prompt data | Deep (data), no method | Low | Paid subscription | Metrics tables, cited sources | 2 | €29–$495/month seen; Profound Enterprise only |
| [SE Ranking AI skills](cluster--seranking-ai-search-skills.md) | SE Ranking | Skill pack | Claude | Page-level AI Overview citations; brand share of voice | Medium | Medium; no estimating | SE Ranking MCP (mandatory) | Dated folder of markdown files | 2 | Paid subscription |
| [llms.txt generators](cluster--llms-txt-generators.md) | several | Claude skills | Claude Code and others | Write or audit one file | Shallow to medium | Varies; some oversell | File access | `llms.txt` | 2 | Free |
| [aeo](alirezarezvani--aeo.md) | Alireza Rezvani | Claude skill | Claude Code, Codex, Gemini CLI | Score, rewrite, manual citation ledger | Medium (3 scripts, 5 references) | Medium | Python | Markdown / JSON audit, rewritten file, CSV | 2 | Free |
| [optimize-for-ai](calm-north--optimize-for-ai.md) | SEOJuice | Claude skill | Any skill-reading agent | Rewrite content to be quotable | Medium | Medium | None | Score table, rewrites | 2 | Free |
| [generative-engine-optimization](kostja94--generative-engine-optimization.md) | kostja94 | Claude skill | Cursor, Claude Code | Strategy primer | Shallow on procedure | Medium | None | Strategy outline | 2 | Free |
| [aeo-geo-optimizer](thatrebeccarae--aeo-geo-optimizer.md) | Rebecca Rae Barton | Claude skill | Claude Code, Cursor | Hand-scored content audit | Shallow to medium | Low | None | Scorecard, pattern rewrites | 2 | Free |

## How they actually differ

**Scope.** Three kinds of thing share this category. *Method skills* tell an agent what to do (`ai-seo`, `seo-geo`, `ai-local-search`, `generative-engine-optimization`, `aeo-geo`). *Content scorers* grade and rewrite a page (`optimize-for-ai`, `aeo-geo-optimizer`, `aeo`, parts of `geo-seo-claude`). *Measurement tools* report what assistants say (the tracker MCP servers, Local Falcon, SE Ranking's skills, the n8n template, `geo-monitor`). Only `digital-marketing-pro` and `geo-seo-claude` try to be all three.

**Near-duplicates.** `optimize-for-ai`, `aeo-geo-optimizer` and the audit half of `aeo` are the same idea with different rubrics (five dimensions, eight dimensions, four E-E-A-T dimensions): answer first, numbers, sources, structure, freshness, author. `seo-geo` and `geo-seo-claude` overlap heavily (I found no evidence either is a fork of the other): both score citability, crawler access, brand mentions and platform readiness, quote the same Ahrefs brand-mention correlations and the same "11% of domains" overlap figure, and weight their top category at 25%. They have diverged in attitude: `seo-geo` now labels those numbers unverified and refuses to present its score as a prediction, while `geo-seo-claude` presents them as selling points. SE Ranking's pack reuses several `claude-seo` skill names (`seo-geo`, `seo-local`, `seo-schema` and others) but its `seo-geo` is a different, data-driven procedure. The four llms.txt skills produce the same file.

**Depth and currency.** `ai-seo`, `seo-geo` and the `digital-marketing-pro` cluster are revised continuously and carry dated sources into late 2026 (AI Mode as its own surface, Search Console and Bing AI reporting, format volatility). `optimize-for-ai`, `aeo-geo-optimizer` and `ai-local-search` are effectively early-2026 snapshots. That matters: the older ones still recommend FAQ and HowTo schema without caveat and lump training crawlers with search crawlers.

**Opinionatedness and honesty.** The sharpest line in the category is between skills that manufacture a score and skills that police their own claims. `seo-geo` forbids per-platform numbers unless a tool measured them. `digital-marketing-pro` keeps probe scores and platform-reported data in separate columns and rejects recommendations with no metric and date. `ai-seo` ranks evidence types and requires rates with sample sizes. At the other end, `geo-seo-claude` and `aeo` output confident 0–100 composites from checklists and scripts. For a groomer buying or commissioning an audit, that difference decides whether the result can be trusted.

**Points of disagreement.** (1) *llms.txt:* `geo-llmstxt` calls it an early-adopter advantage; `seo-geo` gives it zero weight; `ai-seo` and `digital-marketing-pro` repeat Google's position that it is not needed; SE Ranking's `seo-geo` says a permissive file correlates with more citations. (2) *Which bots matter:* `seo-geo`, `ai-seo` and kostja94 separate search bots from training bots; `optimize-for-ai` and `aeo` treat GPTBot and ClaudeBot as the gatekeepers. (3) *Are engines alike?* `aeo` says citation patterns are highly correlated across assistants; `seo-geo` and `geo-seo-claude` say only about a tenth of domains are cited by both ChatGPT and AI Overviews.

**Required tools.** Most method and scoring skills need nothing. `geo-seo-claude`, `aeo` and `digital-marketing-pro` need Python. SE Ranking's skills, every tracker server and Local Falcon need a paid account. The n8n template needs two API keys and someone to maintain a workflow.

**Output format.** `seo-geo`, SE Ranking and `geo-seo-claude` write files with fixed names; `geo-seo-claude` alone makes a client PDF. The rest answer in chat.

**Generic versus local.** This is the finding that matters most here:

| Skill | What it says about local-business AI visibility |
|---|---|
| ai-local-search | Everything: GBP, reviews, citations, Yelp, schema with `areaServed`, Bing Places for ChatGPT, per-platform sourcing, local measurement |
| Local Falcon MCP | Measures AI answers and map rank by location; connected GBP and review tools; no advice |
| claude-seo | `seo-geo` itself: only GBP as a consistency check. Sibling `seo-local`: ChatGPT sources from the Bing index, Yelp, TripAdvisor, BBB and Reddit, not GBP; claim Bing Places and Apple |
| geo-seo-claude | Detects "Local Service" sites; rubric points for GBP (Gemini) and Bing Places (Copilot); LocalBusiness template. No reviews or citations as AI inputs in the parts read |
| ai-seo | Five bullets in one reference: GBP, reviews, service-area schema, Google's Business Agent. No Yelp, Bing Places or Apple |
| digital-marketing-pro | Incidental: Yelp / TripAdvisor as directories, Bing "Local" intent class |
| optimize-for-ai | GBP named once, for brand-name consistency |
| aeo, generative-engine-optimization, aeo-geo-optimizer, llms.txt skills, SE Ranking skills, tracker servers, n8n template | Nothing |

Even the two best general packs split the topic across skills, so an agent asked "why doesn't Gemini recommend my salon?" will load the GEO skill and get content advice, unless something routes it to the local skill.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Understand why assistants recommend other groomers, and what to fix | `ai-local-search` | `claude-seo` (`seo-local` + `seo-geo` together) | Names the local inputs a groomer controls and routes to GBP, review and schema skills |
| Build and run a trustworthy monthly prompt test | `ai-seo` (prompt portfolio, rates with sample size) | `digital-marketing-pro` rubric (10 / 7 / 3 / 0 / −5) | Both treat one run as an anecdote; the rubric is easy to do by hand |
| Automate that log cheaply | n8n template | Otterly or Peec via MCP | Free plus API cents; write prompts with the city in them |
| See where in the trade area AI answers include you | Local Falcon MCP | none found | Only tool here that scans by location |
| Check the website is not blocking AI search crawlers or hiding content in JavaScript | `seo-geo` | `ai-seo` crawler script | Most precise on which bot governs what |
| Make the services, prices and FAQ pages quotable | `aeo-geo-optimizer` scorecard | `optimize-for-ai` | Simple, no tools, works on five pages |
| Correct an assistant stating wrong hours, prices or services | `ai-seo` (answer-accuracy and fact-consistency references) | `digital-marketing-pro` (`misrepresented` score, entity audit) | Both trace the error to a source to fix |
| Multi-location brand tracking across metros | Peec or Otterly MCP | SE Ranking share-of-voice skill | Prompt sets by metro; needs someone to act on it |
| Evaluate an agency's "GEO audit" | Read `geo-seo-claude` and `seo-geo` | — | Know what is checklist-scored versus measured |
| llms.txt | Any generator, five minutes | — | Low priority; do not pay for it |

## What is missing

1. **No skill audits a grooming (or any local) business's AI visibility end to end.** Nothing takes a business name and city, generates local-intent prompts, runs them per engine, reads the cited sources, and maps each gap to the specific listing, review or page to fix. `ai-local-search` gives the plan without the procedure; the audit skills have the procedure without the local inputs.
2. **No skill checks the listings assistants actually read as a set.** There is no cross-check of Google Business Profile, Bing Places, Apple Business Connect, Yelp, Facebook, Nextdoor and the website for matching name, address, phone, hours, services and prices, framed as an AI-answer problem. The entity-consistency checks that exist look at Wikidata, LinkedIn and GitHub.
3. **Reviews are not analyzed as AI input.** No skill reads a business's reviews to see whether they contain the words assistants match on (breed, service, temperament, neighborhood) and then shows which services the website should describe better. (Do not tell clients what to write in a review.) Local Falcon exposes review analysis data; no method skill uses it for this.
4. **Location-aware testing is nearly absent.** Brand trackers and the n8n template query without a user location; only Local Falcon scans by place, and it is priced and designed for agencies. There is no low-cost "ask from five ZIP codes" routine.
5. **Nothing is pet- or grooming-specific.** No prompt library for pet-owner questions (anxious dogs, doodles, cats, mobile, senior pets, price), no guidance on pet directories and platforms as cited sources, no service-area handling for mobile groomers in an AI context.
6. **No routing between GEO and local skills.** In every multi-skill pack the AI-search skill and the local skill are separate and only loosely linked; SE Ranking's local skill explicitly disclaims AI and its AI skills ignore local.
7. **No attribution for local AI referrals.** `ai-seo` and `digital-marketing-pro` cover AI referral measurement for websites; nothing addresses a business whose conversions are phone calls, texts and booking-app appointments.
8. **No verified custom GPT** for AEO or local AI visibility was found, and no official connector for Google Business Profile data aimed at this use.

## How a groomer makes money with this

1. **Week 1, free.** Ten local prompts, three assistants, logged by hand with the 10 / 7 / 3 / 0 / −5 rubric. Note every source cited for competitors.
2. **Weeks 2–4.** Work the inputs: complete GBP services (skip profile Q&A, which Google has been withdrawing), claim Bing Places and Apple, fix Yelp, ask every client for an honest review in the same neutral words, without suggesting what to say, and rewrite the services page into plain priced statements using the eight-dimension scorecard.
3. **Month 2.** Re-test the same prompts. Keep what moved the log; drop what did not.
4. **Only then spend.** A grid tool if the trade area is wide or mobile; a brand tracker if there are several locations; never a standalone llms.txt or "GEO score" package.
5. One extra recommendation from an assistant per week that turns into a recurring client is worth far more than any of these tools cost; see [`01-marketing` unit economics](../../01-marketing/customer-lifetime-value-unit-economics/_overview.md) for the lifetime-value arithmetic.
