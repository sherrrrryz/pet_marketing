---
title: llms.txt generator skills (cluster)
domain: skills
type: ai-search-optimization
angle: cluster--llms-txt-generators
skill_name: geo-llmstxt; llms-txt; llms-txt-creator; llms-txt-generator
publisher: zubair-trabzada; thatrebeccarae (dgtldept/claude-marketing); kubical-ai; marcelo-earth
source_url: https://github.com/zubair-trabzada/geo-seo-claude/blob/main/skills/geo-llmstxt/SKILL.md
kind: claude-skill
runs_on: [claude-code, cursor, codex, gemini-cli]
requires: [file access to the site or repo, or web fetch]
licence: MIT (geo-seo-claude, claude-marketing, kubical-ai); not stated (marcelo-earth)
cost: free
maintenance: "geo-seo-claude 12,456 stars, pushed 2026-12-24; claude-marketing 274 stars, pushed 2026-12-15; kubical-ai 1 star, pushed 2026-03-05; marcelo-earth 3 stars, pushed 2026-01-28 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "two of the generators are known by listing only"
jobs: [get-found]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [zubair-trabzada--geo-seo-claude.md, agricidaniel--seo-geo.md, coreyhaines31--ai-seo.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/llms-txt-and-crawler-access.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# llms.txt generator skills (cluster)

## What it is

Four skills that write or check an `llms.txt` file, a proposed convention (llmstxt.org) for a markdown file at the site root that lists the pages an AI system should read. Verification differs per skill:

| Skill | Publisher | Source | What I read |
|---|---|---|---|
| `geo-llmstxt` | zubair-trabzada | [SKILL.md](https://github.com/zubair-trabzada/geo-seo-claude/blob/main/skills/geo-llmstxt/SKILL.md) | First quarter of a 432-line skill text |
| `llms-txt` | thatrebeccarae (repo now points to dgtldept/claude-marketing) | [SKILL.md](https://github.com/thatrebeccarae/claude-marketing/blob/main/skills/llms-txt/SKILL.md) | Most of a 149-line skill text |
| `llms-txt-creator` | kubical-ai/aeo-geo-optimization | [repo](https://github.com/kubical-ai/aeo-geo-optimization) | Listing only: repo metadata and file tree |
| `llms-txt-generator` | marcelo-earth | [repo](https://github.com/marcelo-earth/llms-txt-generator) | Listing only: repo metadata and a search-result summary |

`claude-seo`'s `seo-geo` and Corey Haines's `ai-seo` also offer an llms.txt template inside larger skills; see their own files.

## What it does

- **`geo-llmstxt`** validates an existing file or crawls a website and generates one; it classifies the site by business type (local is one of the types) and uses sections such as Services, Products and About.
- **`llms-txt`** has three commands (generate, audit, update). It scans a *repository* for README, docs, API references and changelogs, ranks them P0–P2, writes one-line descriptions, optionally builds `llms-full.txt`, and asks the user to review before writing.
- The two listing-only skills are described by their repos as creating `llms.txt` and `llms-full.txt`; I did not read their instructions.

## Trigger conditions

Requests mentioning llms.txt, AI discoverability files, or (for `geo-llmstxt`) `/geo llmstxt <url>`.

## Inputs and outputs

Input: a URL or a repo path. Output: an `llms.txt` (title line, one-sentence description in a blockquote, H2 sections of links with short descriptions), sometimes `llms-full.txt`, and an audit list of missing or stale entries.

## Tools and connectors required

File read / write and web fetch. `geo-llmstxt` ships a Python generator script inside the geo-seo-claude install. No paid tools.

## Method it encodes

The format rules are the same everywhere. The skills differ on what they say the file is worth:

- `geo-llmstxt` presents it as an emerging standard with five benefits, including a controlled narrative and an early-adopter advantage.
- `llms-txt` says projects with the file are easier for AI to understand and cite, and frames it mainly for open-source projects and documentation sites.
- By contrast, `claude-seo` gives the file no weight in its score, citing statements from Google staff and third-party log studies, and notes that no major AI provider has confirmed using it; `marketingskills` says Google does not need it and offers it only for non-Google engines and agents.

The cautious reading is better supported. See [`04-ai` on llms.txt and crawler access](../../04-ai/ai-x-marketing/ai-search-and-aeo/llms-txt-and-crawler-access.md).

## Quality and depth

`geo-llmstxt` is long and detailed on format; `llms-txt` is tidy and includes a human review step, but is built for code repositories, not business websites. Neither tells the user how to check whether any AI system ever fetches the file (server logs would show it).

## Maintenance, licence and cost

All free. Activity as in the frontmatter. The two small repos have had no pushes since early 2026.

## Fit for a grooming business

**Nothing local in any of them.** None mentions Google Business Profile, reviews, Yelp, Bing Places or Apple Maps, because the file describes a website, and local AI answers are assembled mostly from listings and reviews. A five-page grooming site gains little from a site map for machines when the pages themselves are short and readable. It is harmless and takes minutes, so it belongs at the bottom of the list, after listings, reviews and a clear services-and-prices page. The repo-scanning `llms-txt` skill does not apply to a groomer at all unless the site lives in a repo. The one practical use: a short factual file (name, address, phone, hours, service area, services with prices, booking link) is a tidy single source of truth that can be reused for directory listings.

## How a groomer makes money with this

1. Do not pay anyone for llms.txt as a standalone service.
2. Before installing any of these, have someone technical read its instructions and scripts, and keep to that version. If the website builder allows root files, have an agent generate one from the live site in five minutes, check every fact, publish and move on. If you work from home or a van, list your service area, never your home address.
3. Spend the saved time on the inputs AI local answers demonstrably use: GBP, reviews, Bing Places, Yelp (see [local SEO overview](../../01-marketing/local-seo-google-business-profile/_overview.md)).

Example prompt: "Generate an llms.txt for my grooming salon website from these five pages. Keep it under 40 lines, facts only: name, salon address (leave it out if I work from home or a van), phone, hours, service area, services with starting prices, booking URL. Flag anything on the site that contradicts my Google Business Profile."
