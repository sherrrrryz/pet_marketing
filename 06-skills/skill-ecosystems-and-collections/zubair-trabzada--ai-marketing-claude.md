---
title: ai-marketing-claude (Zubair Trabzada)
domain: skills
type: skill-ecosystems-and-collections
angle: zubair-trabzada--ai-marketing-claude
skill_name: AI Marketing Suite for Claude Code (/market)
publisher: Zubair Trabzada (zubair-trabzada)
source_url: https://github.com/zubair-trabzada/ai-marketing-claude
kind: skill-pack
runs_on: [claude-code]
requires: [terminal install script; optional Python package for PDF reports]
licence: MIT
cost: free
maintenance: "3.1k stars, 752 forks, last push 2026-03-02 (gh api, 2026-12-24): no commits in nearly ten months"
verification: read-skill-text-partial
unread: "every sub-skill except the opening of market-audit"
jobs: [get-found, fill-the-book, run-ads]
grooming_fit: 2
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [agricidaniel--claude-seo-and-claude-ads.md, comparison.md, ../strategy-and-planning/, ../cro-and-landing-pages/]
sourcing: web-researched
last_updated: 2026-12-24
---

# ai-marketing-claude (Zubair Trabzada)

## What it is

A small command-driven suite for auditing a website's marketing: [zubair-trabzada/ai-marketing-claude](https://github.com/zubair-trabzada/ai-marketing-claude). The same author's `geo-seo-claude` (12.5k stars, pushed 2026-12-24) is the actively maintained sibling and belongs to the AI-search category.

## What it does

15 `SKILL.md` files: one orchestrator (`market`) and fourteen sub-skills: `market-audit`, `market-copy`, `market-emails`, `market-social`, `market-ads`, `market-funnel`, `market-competitors`, `market-landing`, `market-launch`, `market-proposal`, `market-report`, `market-report-pdf`, `market-seo`, `market-brand`. The description says it audits any site with parallel sub-agents and generates copy, email sequences and ad campaigns.

## Trigger conditions

Slash commands. The orchestrator's headings show two entry points, a full audit (`/market audit <url>`) and a quick snapshot (`/market quick <url>`), plus individual commands routed to the sub-skills.

## Inputs and outputs

Input: a URL. Output: scored markdown reports written to files, and optionally a PDF report. The README has a scoring-methodology section.

## Tools and connectors required

None beyond web access. Six script files. Install is `curl ... | bash` from the repo, or a manual clone; there is no plugin manifest and no `npx skills` documentation in the README headings read. PDF output needs an extra Python dependency.

## Method it encodes

The orchestrator and the opening of `market-audit` were read; the other sub-skills were not:

- **Orchestrator plus sub-agents.** One routing skill decides between full audit and single commands; the full audit launches five parallel sub-agents and merges their results into one scored `MARKETING-AUDIT.md`; the quick snapshot prints to the terminal.
- **Business context by detection.** The orchestrator has a "business context detection" step: it infers the type of business from the site rather than keeping a profile file. There is no persistent shared context.
- **Sales-ready outputs.** A `market-proposal` skill and README use cases for "agency builders" show the intended user: someone auditing other people's sites to win clients.

## Quality and depth

Compact (56 paths in the whole repo) and easy to understand, which is its appeal. It is also the least maintained pack in this comparison: the last push was 2026-03-02. Neither skill file opened has YAML frontmatter (both start directly with a heading), so they do not conform to the Agent Skills spec's required `name` and `description`; they work as commands in Claude Code but will not auto-trigger by description or validate in other clients.

## Maintenance, licence and cost

MIT, free. The stale commit date and pipe-to-shell installer are the two cautions. The `claude-seo` README makes the general point that piping a remote script straight into a shell is a supply-chain risk and recommends cloning and inspecting first; the same applies here.

## Fit for a grooming business

Limited. The whole-site audit gives a quick outside view of a salon website (messaging clarity, calls to action, basic SEO, competitor comparison) and the sub-skills can draft emails, social posts and ad copy from that audit. It has nothing local: no GBP, reviews or maps. It is more useful to a freelancer who sells marketing to groomers than to a groomer. For the same job with current maintenance, the `seo-local` skill in `AgriciDaniel/claude-seo` or `local-seo-audit` in `garrettjsmith/localseoskills` is the better pick.

## How a groomer makes money with this

1. Do not use the `curl ... | bash` installer. If someone technical has cloned the repo and read its instructions and scripts, run the quick snapshot once on your own site and your two nearest competitors; fix the homepage headline and booking button first.
2. Reuse the audit to brief a contractor instead of paying for a discovery phase.
3. Do not make it a foundation for anything ongoing.

Example prompt: "/market quick https://example-grooming.com"
