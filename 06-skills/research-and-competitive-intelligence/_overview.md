---
title: Research and competitive intelligence skills — overview
domain: skills
type: research-and-competitive-intelligence
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, ../_taxonomy.md, ../../03-pet-marketing/_taxonomy.md, ../../01-marketing/reviews-reputation/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Research and competitive intelligence skills

## What this category covers

Packaged agent capabilities for finding out what is true about a market before spending money in it: competitive briefs and competitor profiles, growth teardowns, customer research and review mining, survey planning and synthesis, market sizing, multi-source "deep research", and the web-data connectors that feed all of these (local business listings, reviews, price pages, traffic estimates, drive times, survey tools).

Comparison pages about competitors, review *response* and reputation monitoring, GBP optimization and SEO-tool connectors are owned by other categories in [the taxonomy](../_taxonomy.md).

## Why it matters for grooming revenue

A groomer's pricing, positioning and location decisions are usually made on feel. The research jobs that pay back fastest are small and local:

- **Local competitor teardown** — prices, service menu, reviews, Google Business Profile set-up, booking friction for the five nearest rivals. Feeds price increases and positioning.
- **Review mining** — what pet owners in this town praise and complain about, at your salon and at rivals. Feeds copy, offers and operational fixes.
- **Surveying your own clients** — why they chose you, why lapsed clients left, what they would pay for.
- **Choosing a location or mobile route** — competitor density, market size, drive times.

The skills below were almost all written for software companies. The files say plainly what transfers.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, method skills versus data connectors, the pairing that yields a local teardown, gaps |
| [anthropic-marketing--competitive-brief.md](anthropic-marketing--competitive-brief.md) | Installed. Messaging and positioning comparison with battlecard |
| [anthropic-product-management--competitive-brief.md](anthropic-product-management--competitive-brief.md) | Installed. Rated feature matrix, competitor rings, win/loss; best Anthropic brief for menu and pricing |
| [anthropic-product-management--synthesize-research.md](anthropic-product-management--synthesize-research.md) | Installed. Deep thematic synthesis of reviews, surveys and notes |
| [cluster--anthropic-design-user-research-and-research-synthesis.md](cluster--anthropic-design-user-research-and-research-synthesis.md) | Installed. Short study-planning card and synthesis template |
| [anthropic--deep-research.md](anthropic--deep-research.md) | Built-in. Multi-agent cited report; good for industry and location questions |
| [coreyhaines31--competitor-profiling.md](coreyhaines31--competitor-profiling.md) | Dated competitor profiles with strict observed/inferred labelling |
| [coreyhaines31--customer-research.md](coreyhaines31--customer-research.md) | Analyze, mine online, interview and survey; confidence rules; quote bank |
| [coreyhaines31--reverse-engineer-marketing.md](coreyhaines31--reverse-engineer-marketing.md) | Dated growth teardown with a local-services industry pack and a script |
| [alirezarezvani--market-research.md](alirezarezvani--market-research.md) | Market sizing two ways, survey sample size, segment scoring, in code |
| [cluster--alirezarezvani-competitive-teardown-and-competitive-intel.md](cluster--alirezarezvani-competitive-teardown-and-competitive-intel.md) | 12-dimension scorecard and a tracking cadence; SaaS-shaped |
| [cluster--digital-marketing-pro-competitor-skills.md](cluster--digital-marketing-pro-competitor-skills.md) | Channel-by-channel analysis, baselines, alert rules with fatigue control |
| [firecrawl--firecrawl-plugin.md](firecrawl--firecrawl-plugin.md) | Official marketplace. Local business search with reviews and rating trend; price-page reading |
| [nimble--local-places.md](nimble--local-places.md) | Official marketplace. Local business census with confidence scoring and a map |
| [apify--ultimate-scraper-and-mcp.md](apify--ultimate-scraper-and-mcp.md) | Google Maps and Yelp review pipelines, ad library; terms-of-service note |
| [outscraper--mcp.md](outscraper--mcp.md) | Hosted MCP for Maps listings and reviews with a date cutoff |
| [brightdata--brightdata-plugin.md](brightdata--brightdata-plugin.md) | Official marketplace. Scrapers, search results, answer-engine results |
| [cluster--search-api-connectors.md](cluster--search-api-connectors.md) | Exa, Tavily, You.com, Zyte: general search layers, marginal for groomers |
| [google--maps-experience-agent-tools-mcp.md](google--maps-experience-agent-tools-mcp.md) | Google's official Maps MCP: place lookups and drive times, strict terms |
| [similarweb--mcp.md](similarweb--mcp.md) | Traffic estimates; wrong tool for local salons, useful for chains |
| [typeform--mcp.md](typeform--mcp.md) | Build client surveys and read responses from the agent |
| [n8n--local-review-intelligence-digest.md](n8n--local-review-intelligence-digest.md) | Non-Claude equivalent: weekly emailed digest of rivals' complaint themes |

## The landscape

I cataloged 21 files covering about 35 individual skills, servers and templates. Three groups publish them.

**Anthropic** ships five installed research skills across the marketing, product-management and design plugins plus the built-in `deep-research`; they need only web search and are the easiest starting point. Anthropic's `small-business` plugin in the same repository has no competitor-research skill (its `review-reputation` skill belongs to the reviews category).

**Community packs** supply the depth. `coreyhaines31/marketingskills` (68.2k stars, MIT) has the most rigorous research skills and the only local-services teardown material. `alirezarezvani/claude-skills` (31.6k stars, MIT) has the only skill that computes market size and sample size. `indranilbanerjee/digital-marketing-pro` (1.0k stars, AGPL-3.0) has the only monitoring-and-alerts set.

**Data vendors** have moved fast into the official Claude plugin marketplace: Firecrawl, Bright Data, Exa, Tavily, Zyte, Nimble and You.com are all listed, and Apify, Outscraper, Similarweb, Typeform and Google run their own MCP servers. Firecrawl and Nimble now ship ready local-business skills, which is new and directly useful to groomers.

Nothing in the category is pet-specific, and no method skill targets a local consumer service.

## Checked and dropped

- `coreyhaines31/marketingskills` **`competitors`** — exists (read; v2.3.4), but it writes public "X vs Y" and alternatives pages. Filed under content/SEO by the ownership rule; low relevance to a salon.
- `alirezarezvani` **`marketing-skill/competitor-alternatives`** — same reason; seen in the file tree, not read.
- Anthropic **`enterprise-search`** plugin (search, knowledge-synthesis, digest and others) — searches a company's internal tools; file tree seen, not relevant to a groomer's external research.
- Anthropic **`sales/competitive-intelligence`** — opening read; built around CRM deals and win/loss across a sales book. Belongs to lead-handling-and-sales if anywhere.
- Anthropic **`customer-support/customer-research`** — seen in the file tree only; a support-desk skill, not market research.
- **`jayozer/outscraper-mcp`** — community two-tool wrapper, 3 stars, last push October 2025; superseded by Outscraper's hosted server.
- **Community Google Places MCP servers** — reported in directories; none opened, so none cataloged. Google's official server is documented instead.
- **Other n8n review templates** (SerpAPI + GPT-4 + Sheets; Apify + Slack + Sheets; Pinecone sentiment monitor; Gemini market-research report) — appeared in search results, not opened.
- **Google Forms connector** — no dedicated connector verified.
- **Custom GPTs for market research** — none opened or verified; the GPT Store was not searchable from this session. Consensus was out of scope (academic).
- **Review-mining skills as a standalone category** — I found no dedicated review-mining skill; the job is covered by `customer-research`, `synthesize-research` and the Apify review workflow.
- **`browser-use` plugin** (official marketplace) — a general browser driver; could walk a booking flow but has no research method; left to other categories.

## Choices made

- Tight clusters were used where skills are near-identical in purpose (Anthropic design pair, alirezarezvani competitor pair, digital-marketing-pro trio, four search vendors).
- Similarweb is recorded with a fit of 1 because it is wired into the installed Anthropic plugins and owners will see its name.
- Prices are stated only where a vendor page showed them on 2026-12-24; elsewhere "not verified".
- Statements about small local sites lacking traffic-panel data are model knowledge, marked as unsourced estimates.

## Related knowledge in other domains

- [03-pet-marketing taxonomy](../../03-pet-marketing/_taxonomy.md) — see `competitor-teardowns` (including how to do a local teardown) and `how-owners-choose-and-switch-groomers`; both were still listed as to-do when this was written, so link targets are the taxonomy itself.
- [01-marketing reviews and reputation](../../01-marketing/reviews-reputation/_overview.md) — what to do with review findings.
- [01-marketing local SEO and Google Business Profile](../../01-marketing/local-seo-google-business-profile/_overview.md) and [03-pet-marketing GBP](../../03-pet-marketing/google-business-profile-local-seo/_overview.md) — the profile fields a competitor audit should compare.
- [02-pet-grooming taxonomy](../../02-pet-grooming/_taxonomy.md) — pricing and service menu structure, for like-for-like price comparison.
- [04-ai taxonomy](../../04-ai/_taxonomy.md) — risks and compliance for scraping and AI-handled customer data.

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Start with what is installed: `/synthesize-research` on your own and two rivals' reviews, then `/competitive-brief` for positioning. Cost: an hour.
2. Add one data connector (Firecrawl or Outscraper are the easiest to connect) to get dated rival prices and review text, and set your next price increase from evidence. Use published prices only; never discuss prices with a rival.
3. Survey lapsed clients before paying for win-back campaigns. Ask only people you may contact: no STOP replies or unsubscribes, and consent first for texts and for email in Canada.
4. Before a lease or a new mobile zone, do the census, the sizing and the drive times.
5. See [comparison.md](comparison.md) for which skill to pair with which connector, and for the gaps a purpose-built groomer agent would need to fill.
