---
title: seo-geo (AgriciDaniel / claude-seo)
domain: skills
type: ai-search-optimization
angle: agricidaniel--seo-geo
skill_name: seo-geo
publisher: AgriciDaniel (claude-seo)
source_url: https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo-geo/SKILL.md
kind: claude-skill
runs_on: [claude-code, cowork, codex, cursor, gemini-cli]
requires: [WebFetch / WebSearch; optional DataForSEO extension for live assistant data]
licence: MIT
cost: free (optional DataForSEO usage is paid)
maintenance: "36,731 stars, last push 2026-12-23 (observed 2026-12-24); skill version 3.0.0 when read, 3.0.1 since"
verification: read-skill-text-partial
unread: "no record of reading its three reference files"
jobs: [get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ai-seo.md, zubair-trabzada--geo-seo-claude.md, garrettjsmith--ai-local-search.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/llms-txt-and-crawler-access.md, ../../01-marketing/local-seo-google-business-profile/citations-and-nap.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# seo-geo (AgriciDaniel / claude-seo)

## What it is

The AI-search sub-skill of `claude-seo`, a large SEO plugin (about 30 sub-skills and 20 sub-agents per the repo description; [repo](https://github.com/AgriciDaniel/claude-seo)). Invoked as `/seo geo <url>` or loaded automatically. 423 lines plus three reference files (Google's AI optimization guidance, a live-visibility and entity protocol, and llms.txt evidence). A sibling skill, `seo-agentic`, covers agent readiness (not cataloged separately here).

## What it does

Audits one site or URL for AI-answer readiness and writes `GEO-ANALYSIS.md`: a readiness score, a per-platform view, a small live query check, crawler access per bot, llms.txt status, off-site entity consistency, passage-level citability, a server-side rendering check, and ranked fixes.

## Trigger conditions

When the user asks about AI Overviews, AI Mode, ChatGPT, Perplexity or Gemini citations, GEO, or AI search visibility.

## Inputs and outputs

Input is a URL. Output is the markdown report above, with the visibility check logged query by query (whether the brand appeared, whether its own domain was cited, which sources were cited, any factual errors quoted verbatim) and a re-check date 30 days out.

## Tools and connectors required

Web fetch and search. If the pack's DataForSEO extension is connected, it uses that for real ChatGPT search results and LLM mention data. Without it the check runs through ordinary web search and must be labeled as a proxy, not a live assistant snapshot.

## Method it encodes

- **GEO is SEO.** It adopts Google's published position that optimizing for generative search is still SEO, and tells the agent to defer to Google when community advice conflicts.
- **A five-part heuristic score** (citability 25, structure 20, multi-modal 15, authority and brand 20, technical access 20). The skill says outright that the weights are its own and the score must never be presented as a predicted citation rate.
- **Crawler precision.** A long table separates training bots from search bots and insists each claim be supported only by the right one: `OAI-SearchBot` decides ChatGPT Search citability, not `GPTBot`; `Googlebot` governs AI Overviews, not `Google-Extended`.
- **llms.txt gets zero weight.** Presence is reported, a template is offered for non-Google systems, and it is never recommended as a Google lever.
- **Honesty rules.** No invented per-platform scores without a measuring tool; mandatory point-in-time disclaimer; same five or six queries re-run after 30 days.
- **Entity consistency.** Inspect every `sameAs` target and top brand-search profile for mismatched names, facts and links; GBP and directories are on that list.
- **Anti-gaming.** Refuses hidden text, cloaking and AI-directed instructions in HTML, schema or llms.txt, and reports them as integrity findings if found on an audited site.
- Third-party statistics are flagged in the file as not re-verified and to be quoted only with source and date.

## Quality and depth

Unusually self-critical: it marks its own unverified numbers and separates measured from inferred. The output spec is concrete. It is a website-and-content audit, so it is strongest where a business has pages worth citing.

## Maintenance, licence and cost

MIT, free. Pushed 2026-12-23, 36,731 stars (observed 2026-12-24).

## Fit for a grooming business

**`seo-geo` itself is not local.** GBP appears once, as a profile to check for consistency. The local AI material lives in the sibling `seo-local` skill (owned by category 3), which states that ChatGPT does not read GBP directly and draws on the Bing index, Yelp, TripAdvisor, BBB and Reddit; recommends claiming Bing Places and Apple listings; cites BrightLocal and Whitespark figures on AI use for local recommendations; and then sends the user to `/seo geo`. So the pack as a whole covers the grooming case if both skills are used. From `seo-geo` a groomer gets real value from three things: the crawler check (site builders and security plugins do block bots), the rendering check (booking widgets and JavaScript-only pages hide prices and services), and the entity-consistency check, which is NAP consistency under another name (see [citations and NAP](../../01-marketing/local-seo-google-business-profile/citations-and-nap.md)). Wikipedia, Wikidata, original research and YouTube-channel advice do not apply to a single salon.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Run `/seo geo` on the homepage and the services page. Act only on crawler access, rendering and entity mismatches first.
2. Make the business name, address, phone, hours and service list identical on the site, GBP, Yelp, Facebook, Nextdoor, Bing and Apple. If you work from home or a van, show your service area, not your home address.
3. Use the 5–6 query log as the monthly scoreboard, with a city in every category query.
4. Run `/seo local` next for the listings the AI engines read.

Example prompt: "/seo geo https://mygroomingsalon.example — skip Wikipedia and research advice; I am a single-location dog groomer. Use '[service] in [my city]' queries for the visibility check and list every profile where my hours or phone differ."
