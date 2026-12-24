---
title: seo-audit (Anthropic marketing plugin)
domain: skills
type: seo-and-local-seo
angle: anthropic-marketing--seo-audit
skill_name: seo-audit
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Ahrefs or Similarweb MCP, optional Amplitude]
licence: not stated in the skill file (plugin ships a LICENSE file, not opened)
cost: free; optional paid Ahrefs / Similarweb subscription
maintenance: installed v1.2.0 (read locally 2026-12-24)
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--seo-audit.md, cluster--seo-data-mcp-servers.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# seo-audit (Anthropic marketing plugin)

## What it is

The SEO skill inside Anthropic's own `marketing` knowledge-work plugin, version 1.2.0, installed on this machine and read from disk. It is a single `SKILL.md` with no reference files or scripts, invoked as `/seo-audit <url or topic> [audit type]`. The plugin's `.mcp.json` pre-wires Ahrefs (`https://api.ahrefs.com/mcp/mcp`) and Similarweb as the "SEO" connector category.

## What it does

Runs one of five audit modes: full site audit (default), keyword research, content-gap analysis, technical SEO check, or competitor SEO comparison. It ends with a prioritized action plan.

## Trigger conditions

Loads when the user runs the slash command or asks for an SEO audit, keyword research, a content-gap analysis, a technical check or a competitor SEO comparison.

## Inputs and outputs

Inputs: a URL or topic, the audit type, optional target keywords, optional competitor domains (it finds two or three by web search if none are given). Output is a fixed report: executive summary, a 15–25 row keyword opportunity table, an on-page issues table with four severity levels, content-gap recommendations with effort estimates, a pass/fail/warning technical checklist, a competitor comparison grid, and an action plan split into this-week quick wins and this-quarter investments. It closes by offering content briefs, rewritten titles and meta descriptions, or a content calendar.

## Tools and connectors required

None are required. With an SEO tool connected it pulls search volume, difficulty and rankings; with product analytics it cross-checks organic traffic. Without them it falls back to web search and tells the user the numbers are approximate. Search volume and difficulty are then expressed only as high / medium / low.

## Method it encodes

A textbook website audit in five passes:

1. Keyword research — primary, secondary, long-tail and question keywords, each tagged with intent.
2. On-page — title length (50–60 characters), meta description length (150–160), one H1, keyword in the first 100 words, internal links, alt text, URL shape.
3. Content gaps — competitor topics, stale pages (12+ months), thin pages (under 300 words), missing formats, funnel-stage gaps, topic clusters.
4. Technical — speed, mobile, structured data, crawlability, broken links, HTTPS, Core Web Vitals, indexation.
5. Competitor comparison — keyword overlap and gaps, authority, content depth, backlinks, SERP features.

Every finding is graded by severity and every action by impact and effort.

## Quality and depth

Medium-shallow. It is a clean, well-structured checklist with a predictable output, which makes it easy to run and easy to read. It has **no local SEO content at all**: no Google Business Profile, map pack, reviews, citations, NAP, service areas or location pages. The schema list names FAQ, HowTo, Product, Article, Organization and Breadcrumb, but not `LocalBusiness`, and it still recommends FAQ and HowTo markup that other skills in this folder flag as retired Google features (see [coreyhaines31--schema.md](coreyhaines31--schema.md)). There is no caution about fetched pages or about schema being invisible to a plain page fetch.

## Maintenance, licence and cost

Maintained by Anthropic as part of the knowledge-work plugins; free. Useful precision needs a paid Ahrefs or Similarweb account.

## Fit for a grooming business

Low as shipped. A groomer's search visibility is decided mostly in Google Maps, and this skill never looks there. Its framing is content marketing for a company with a blog, competitors with "pillar pages" and a "buyer journey". What transfers is the website hygiene pass: titles, headings, speed, broken links, thin pages. A multi-location chain with a real content site gets more from it than a solo groomer with a five-page site. Pair it with a local skill such as [garrettjsmith--gbp-optimization.md](garrettjsmith--gbp-optimization.md), or use [coreyhaines31--seo-audit.md](coreyhaines31--seo-audit.md), which does carry a local branch.

## How a groomer makes money with this

- Run the technical-check mode on the salon website before spending on ads or new pages: a slow, broken or unindexed booking page wastes every other dollar.
- Use keyword-research mode to list the service terms people type (`dog grooming [city]`, `cat grooming near me`, `mobile dog groomer [suburb]`, `nail trim walk in`) and make sure each has a page and a title that says it.
- Take the quick-wins list and fix titles and meta descriptions in one sitting; that is usually under two hours of work.
- Do not treat the result as a local SEO audit. The Maps side needs a different skill.

Example prompt: "/seo-audit pawsandbubbles.example technical — this is a two-groomer dog salon in Tempe, AZ. Ignore blog and content-cluster advice; tell me what is broken on the home, services, pricing and booking pages and give me rewritten titles that include the service and the city."
