---
title: SEO and local SEO skills — overview
domain: skills
type: seo-and-local-seo
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md, ../../01-marketing/reviews-reputation/_overview.md, ../../01-marketing/website-conversion-optimization/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# SEO and local SEO skills — overview

## What this category covers

Packaged agent capabilities for being found in search: SEO audits, keyword research, schema, site architecture, programmatic pages, link building, citations and directories, **local SEO and Google Business Profile (GBP) skills**, and the MCP servers that supply SEO and local data. AI-answer visibility (GEO / AEO) belongs to `../ai-search-optimization/`; review generation and response belongs to `../reviews-referrals-and-reputation/`; both are only linked from here.

## Why it matters for grooming revenue

A groomer's new customers mostly arrive through "dog groomer near me" and its variants, answered by Google's local pack and Maps. Whether a salon appears there is decided by its Google Business Profile (category, services, hours, photos, reviews), its distance from the searcher, and a handful of website and listing signals. That work is free, mostly one-time, and compounding — which makes it the cheapest acquisition lever a groomer has and the first job a growth agent should do. The knowledge itself is in [01-marketing/local-seo-google-business-profile](../../01-marketing/local-seo-google-business-profile/_overview.md) and [03-pet-marketing/google-business-profile-local-seo](../../03-pet-marketing/google-business-profile-local-seo/_overview.md); this folder documents the skills that could apply it.

## Files in this folder

| File | What it covers |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, contradictions between skills, pick-by-job table, gaps |
| [anthropic-marketing--seo-audit.md](anthropic-marketing--seo-audit.md) | Anthropic's installed `seo-audit`: website audit in five modes, no local content |
| [anthropic-small-business--seo-ai-visibility.md](anthropic-small-business--seo-ai-visibility.md) | Owner-facing website audit for search and AI assistants, with paste-ready fixes; shallow on Maps |
| [coreyhaines31--seo-audit.md](coreyhaines31--seo-audit.md) | Audit skill with a careful three-file local SEO branch |
| [coreyhaines31--schema.md](coreyhaines31--schema.md) | JSON-LD skill that knows which Google rich results are retired |
| [cluster--coreyhaines31-site-structure-and-offsite.md](cluster--coreyhaines31-site-structure-and-offsite.md) | site-architecture, programmatic-seo, link-building, directory-submissions (SaaS-framed) |
| [garrettjsmith--local-seo-audit.md](garrettjsmith--local-seo-audit.md) | Seven-area local audit with a duplicate-listing workflow |
| [garrettjsmith--gbp-optimization.md](garrettjsmith--gbp-optimization.md) | The deepest Google profile skill; moves and rebrands table |
| [garrettjsmith--gbp-posts.md](garrettjsmith--gbp-posts.md) | Post types, cadence, templates |
| [garrettjsmith--local-citations.md](garrettjsmith--local-citations.md) | NAP rules, five directory tiers, cleanup order |
| [garrettjsmith--local-landing-pages.md](garrettjsmith--local-landing-pages.md) | Location, service-area and service-by-town pages |
| [garrettjsmith--service-area-seo.md](garrettjsmith--service-area-seo.md) | The only dedicated skill for businesses with no storefront (mobile groomers) |
| [garrettjsmith--multi-location-seo.md](garrettjsmith--multi-location-seo.md) | Multi-location framework plus the GBP API automation skill |
| [cluster--garrettjsmith-localseoskills-rest.md](cluster--garrettjsmith-localseoskills-rest.md) | Briefs, dispatcher, geogrid, schema, keywords, suspension, 12 tool skills, 15 scheduled tasks |
| [agricidaniel--seo-local-and-seo-maps.md](agricidaniel--seo-local-and-seo-maps.md) | claude-seo's scored website local audit and maps / geo-grid skill, and its audit orchestration |
| [alirezarezvani--local-seo-manager.md](alirezarezvani--local-seo-manager.md) | Four-mode skill for service-area trades, with scripts |
| [cluster--single-file-local-seo-skills.md](cluster--single-file-local-seo-skills.md) | OneWave `local-seo-optimizer`, kostja94 `local-seo`, SEOJuice `rank-local` |
| [seranking--seo-local-and-local-gmb-visibility.md](seranking--seo-local-and-local-gmb-visibility.md) | SE Ranking's vendor skills; city rank tracking chained to Planable posts |
| [mangollc--seo-local.md](mangollc--seo-local.md) | 30-day GBP post calendar generator, NAP and citation audit |
| [indranilbanerjee--local-seo.md](indranilbanerjee--local-seo.md) | Digital Marketing Pro's local module and scored audit (AGPL) |
| [local-falcon--mcp.md](local-falcon--mcp.md) | Official Local Falcon MCP: grid scans and approved writes to a live Google profile |
| [neatlisting--google-business-profile-mcp.md](neatlisting--google-business-profile-mcp.md) | Free third-party connector that reads and edits a live Google profile after a Google sign-in; new and unproven |
| [cluster--gbp-and-local-data-mcp-servers.md](cluster--gbp-and-local-data-mcp-servers.md) | Local SEO Data, BrightLocal, Ryze, community GBP servers; no official Google server |
| [cluster--seo-data-mcp-servers.md](cluster--seo-data-mcp-servers.md) | Ahrefs, Semrush, SE Ranking, DataForSEO, community Search Console server |
| [cluster--n8n-gbp-post-templates.md](cluster--n8n-gbp-post-templates.md) | Non-Claude equivalent: n8n workflows that draft and publish GBP posts |

24 skill files covering roughly 66 individual skills and a dozen MCP servers.

## The landscape in a paragraph

Local SEO is one of the better-served areas of the skill ecosystem. As of 2026-12-24 at least a dozen public repositories ship a local SEO skill. The field is led by one specialist pack — `garrettjsmith/localseoskills` (40 skills, MIT, with its own paid read-only data server) — and by local modules inside large general packs: `AgriciDaniel/claude-seo` (36.7k stars), `coreyhaines31/marketingskills` (68k stars, local guidance inside `seo-audit`), `alirezarezvani/claude-skills` (31.6k stars), `indranilbanerjee/digital-marketing-pro`, plus vendor packs from SE Ranking and Local Falcon and several single-file skills. Anthropic's own installed `marketing` plugin has an SEO audit with no local content; its `small-business` plugin has a website and AI-readability audit that touches the Google profile only in passing. The official Claude Code marketplace cache on this machine (316 plugins) contains no SEO or local SEO plugin. On the connector side, SEO data vendors (Ahrefs, Semrush, SE Ranking, DataForSEO) all have official MCP servers; local vendors Local Falcon and BrightLocal do; Whitespark does not; and no official Google Business Profile server was found. Almost everything advises; two hosted servers, Local Falcon and NeatListing, can write to a live profile. Nothing is grooming-specific.

## Choices made

- garrettjsmith's pack is split into seven individual files plus one cluster, as instructed; its `review-management` and `ai-local-search` skills are left to their owning categories.
- Skills read only in part say so in their own file. MCP servers are `read-readme` (vendor page or README), and the n8n templates are `listing-only`.
- Star counts, push dates and prices are as observed on 2026-12-24.
- Statistics quoted inside skills (ranking-factor weights, review thresholds) are reported as the skills' claims and were not independently checked.

## Checked and dropped

- **AbsolutelySkilled `local-seo`** — still listed on skills.sh (49 installs; the listing shows only the intro and an instruction to begin replies with an emoji; one of three listed security audits failed), but the source repository (`dhruvjainin/absolute`, redirected from AbsolutelySkilled) no longer contains the skill. Could not read the text; dropped.
- **Whitespark MCP** — no official server; the garrettjsmith `whitespark-tool` skill says so. One zero-star community repo (`RosenAdvertising/whitespark-mcp`) seen in search, not opened.
- **Official Google Business Profile MCP** — searched; none found. Google's managed MCP list as surfaced in search did not include Business Profile.
- **`seranking/seo-data-api-mcp-server`, `semrush/semrush-mcp`, `brightlocal/mcp` (GitHub)** — guessed repo names, all 404; the vendors' servers are hosted and documented on their own sites instead.
- **`ahrefs/ahrefs-mcp-server`** — archived; its README says it is unmaintained and replaced by the remote server.
- **BrightLocal help-centre article** — returned 403; BrightLocal details rest on the vendor's launch post and a search snippet.
- **Pipedream's hosted Google Business Profile MCP page** — returned 503; not catalogued.
- **Community GBP MCP repos** — `waseemnasir2k26`, `sprites-ai` and `Insightful-Pipe` are read in [the reviews category](../reviews-referrals-and-reputation/cluster--google-business-profile-mcp-servers.md); `T31K` and `lemon-squared` were seen in search only.
- **Other `local-seo` skills seen in directory search** (`every-app/open-seo`, `scayver/marketing-skills`, `soborbo/claudeskills`, `autom8minds/seo-skills`, `nowork-studio/NotFair`) — not opened; the category already had three near-identical single-file skills.
- **alirezarezvani `seo-audit` and `programmatic-seo`, OneWave `seo-keyword-cluster-builder`, kostja94's ~35 on-page and technical SEO micro-skills, the rest of SE Ranking's and claude-seo's non-local skills** — exist (seen in file listings), not read; general website SEO is already covered by two audit skills here and is low priority for groomers.
- **Custom GPTs for local SEO** — not searched; the GPT Store cannot be read without a session.
- **Zapier GBP + ChatGPT templates** — seen in search results, not opened.

## Related knowledge in the other domains

- [01-marketing/local-seo-google-business-profile](../../01-marketing/local-seo-google-business-profile/_overview.md) — ranking factors, set-up checklist, citations, service-area rules, suspensions, tools.
- [03-pet-marketing/google-business-profile-local-seo](../../03-pet-marketing/google-business-profile-local-seo/_overview.md) — the grooming-specific layer these skills lack: categories, services and attributes, pet directories, photos and posts.
- [01-marketing/reviews-reputation](../../01-marketing/reviews-reputation/_overview.md) — review requests and responses, the other half of local prominence.
- [01-marketing/website-conversion-optimization](../../01-marketing/website-conversion-optimization/_overview.md) — what happens after the click.
- `../../02-pet-grooming/_taxonomy.md`, `../../04-ai/_taxonomy.md`, `../../05-lead-conversion/_taxonomy.md` — services and pricing facts a profile must state, AI tooling context, and converting the calls that local visibility produces.

## How a groomer makes money with this

Use a client's pet photo only with the client's written permission. If you work from home, check that it is legal at your address and hide the address if clients do not come to you. Have someone read any community skill, scripts included, before installing it.

1. Run a profile-first audit ([garrettjsmith--local-seo-audit.md](garrettjsmith--local-seo-audit.md)) and fix the profile ([garrettjsmith--gbp-optimization.md](garrettjsmith--gbp-optimization.md)): right primary category, every service with a price, real hours, ten or more real photos, duplicates closed. Free.
2. Mobile and home-based groomers apply [garrettjsmith--service-area-seo.md](garrettjsmith--service-area-seo.md) so the profile and site say clearly where they work.
3. Post once a week with a real photo and a booking link, using a posts skill; point offers at slow days and add-ons.
4. Run [seo-ai-visibility](anthropic-small-business--seo-ai-visibility.md) once on the website and apply its top five fixes.
5. Spend under a dollar on local-pack and grid data to see where you are invisible; if you want the agent to publish approved changes for you, the choices are Local Falcon (about $25 a month) or NeatListing (free, new, unproven).
6. Measure new clients from the profile link each month. See [comparison.md](comparison.md) for which skill to use for each job and for the gaps a grooming-specific skill would need to fill.
