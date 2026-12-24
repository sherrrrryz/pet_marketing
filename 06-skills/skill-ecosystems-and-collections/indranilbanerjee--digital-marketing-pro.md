---
title: digital-marketing-pro (Indranil Banerjee)
domain: skills
type: skill-ecosystems-and-collections
angle: indranilbanerjee--digital-marketing-pro
skill_name: digital-marketing-pro (v3.48.0)
publisher: Indranil Banerjee (indranilbanerjee)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro
kind: skill-pack
runs_on: [claude-code, cowork, codex, cursor, gemini-cli, grok, openclaw, any-agent-skills-client]
requires: [Python for scripts; your own API keys for any ad, email, CRM or SEO data service]
licence: AGPL-3.0
cost: free; model usage and connected services billed separately
maintenance: "1.0k stars, 174 forks, last push 2026-12-22 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [get-found, fill-the-book, run-ads, report-results, rebook-and-retain]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [coreyhaines31--marketingskills.md, garrettjsmith--localseoskills.md, comparison.md, ../strategy-and-planning/, ../analytics-and-reporting/]
sourcing: web-researched
last_updated: 2026-12-24
---

# digital-marketing-pro (Indranil Banerjee)

## What it is

A single large plugin that calls itself a marketing operating system: [indranilbanerjee/digital-marketing-pro](https://github.com/indranilbanerjee/digital-marketing-pro). Installed through the author's own marketplace repo (`indranilbanerjee/neels-plugins`).

## What it does

164 skills in one plugin (repo tree, 2026-12-24). Coverage spans brand setup, a twelve-part engagement methodology, SEO and AEO/GEO audits, keyword work, content engine and calendars, paid media planning and launch, CRM sync, lead import, email sequences, attribution, dashboards, client reports and proposals, competitor monitoring, crisis response, localization and multilingual scoring, and compliance checks. Local entries: `local-seo` and `local-seo-audit`.

## Trigger conditions

Descriptions are terse, each ending with one example phrase in quotes. Skills also declare an argument hint and an effort level, and are exposed as `/digital-marketing-pro:<skill>`.

## Inputs and outputs

Input: a brand profile plus the request. Output: documents under a per-brand folder; live actions only after typed approval.

## Tools and connectors required

No MCP server ships enabled; the repo provides `.mcp.json.example` and a connectors reference. Keys are read from environment variables, not chat. 213 script files in the tree, so Python is part of normal use.

## Method it encodes

- **Brand profile as shared context.** `brand-setup` (8.7 KB, read) offers a five-question quick setup or a seventeen-question full setup across identity, business model, industry and compliance, voice, channels and goals, and competitors, then saves an isolated profile per brand. `context-engine` (13 KB, read) loads that profile plus benchmarks, compliance rules and platform specs for every other skill, with brand switching for agencies.
- **One fixed engagement order.** Every brand runs the same twelve parts; the client validates at one defined stop before channel work fans out.
- **Approval record for writes.** The README says it will never send, publish or spend without a typed yes, never ask for an API key in chat, and never install a package on its own.
- **Compliance as a first-class module.** Both skills read carry an "Untrusted content" section, and the pack advertises EU AI Act disclosure and C2PA provenance for AI-made assets.

## Quality and depth

The most process-heavy pack compared. Strengths: brand isolation, explicit safety contract, broad manifests (Claude, Codex, Cursor, Grok, OpenClaw, Gemini). Weaknesses for this audience: a 91 KB README, 164 descriptions loaded at once, agency and in-house-team framing throughout (its own "who this is for" table names agencies managing 50 to 200 brands and B2B SaaS, e-commerce, fintech and healthtech teams). The README states a full engagement is a heavy user of model allowance.

## Maintenance, licence and cost

Pushed two days before review. **AGPL-3.0** is the notable difference from every other pack here (all MIT or Apache-2.0): anyone who modifies it and offers it as a network service has to publish their changes under the same licence. That matters if a grooming growth agent were built on top of it as a hosted product; it does not matter for a salon using it privately.

## Fit for a grooming business

Low for a single shop. The machinery assumes a marketing team, a client-validation step and multiple paid data sources. A regional chain with a marketing manager could use the brand profile, content calendar and reporting skills. The good ideas to borrow rather than install: the quick five-question brand setup, the per-brand isolation, and the typed-approval rule.

## How a groomer makes money with this

1. Multi-location groups: have someone technical read the skills and scripts you will use and install that exact version. Then one brand profile per location group, then the monthly performance report and content calendar skills.
2. Everyone else: copy the pattern, not the plugin. Answer five brand questions once and store them where every skill can read them.
3. Do not build a commercial product on it without legal advice on AGPL.

Example prompt: "Set up a new brand with the quick setup: three-location dog grooming salon in Phoenix, friendly and plain-spoken, goal is weekday bookings."
