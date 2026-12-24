---
title: claude-skills (Alireza Rezvani)
domain: skills
type: skill-ecosystems-and-collections
angle: alirezarezvani--claude-skills
skill_name: claude-skills (marketplace name claude-code-skills)
publisher: Alireza Rezvani (alirezarezvani) and contributors
source_url: https://github.com/alirezarezvani/claude-skills
kind: skill-pack
runs_on: [claude-code, codex, gemini-cli, cursor, openclaw, any-agent-skills-client]
requires: [Python for the bundled scripts; none for the instructions]
licence: MIT
cost: free
maintenance: "31.6k stars, 4.3k forks, last push 2026-12-05 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [get-found, fill-the-book, raise-prices-and-upsell, reviews-and-referrals, run-ads, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--marketingskills.md, comparison.md, ../strategy-and-planning/, ../seo-and-local-seo/, ../ops-and-bookkeeping/]
sourcing: web-researched
last_updated: 2026-12-24
---

# claude-skills (Alireza Rezvani)

## What it is

A very large multi-domain library: [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills). Engineering dominates; marketing, C-level advisory, business growth, operations, finance and commercial folders are the parts relevant here.

## What it does

The count depends on who is counting. The GitHub description says 410, the README says 435 across 21 domains, and the repo tree holds 502 `SKILL.md` files, of which 67 sit in a `.gemini/` mirror. By folder (tree, 2026-12-24):

- `marketing-skill/` 51, including `marketing-context`, `local-seo-manager`, `pricing-strategy`, `referral-program`, `email-sequence`, `paid-ads`, `social-content`, `social-media-manager`, `schema-markup`, `seo-audit`, `aeo`, `copywriting`, `churn-prevention`, `page-cro`, `form-cro`, `popup-cro`, `brand-guidelines`, `campaign-analytics`.
- `c-level-advisor/` 34 plus single-role advisor plugins (CEO, CFO, CMO, COO and others).
- `business-growth/` 6, `business-operations/` 7 (`capacity-planner`, `process-mapper`), `finance/` 6, `commercial/` 8 (`pricing-strategist`, `channel-economics`).

## Trigger conditions

Descriptions are short imperative lines ("Use for any local business's Google Business Profile..."). The pack also ships personas, 104 agent files and 159 command files, so much of it is invoked deliberately by slash command.

## Inputs and outputs

Markdown deliverables, plus outputs of bundled Python scripts. `local-seo-manager` names a NAP checker script and generators for `LocalBusiness` schema and service-area pages.

## Tools and connectors required

Instructions need nothing. Scripts need Python; the tree contains 963 script files. A root `.mcp.json` exists. The README notes Windows needs symlink support for the mirror trees.

## Method it encodes

- **Shared context.** `marketing-context` (7.5 KB) writes a context file other marketing skills read, in three modes: auto-draft from a codebase, guided interview, or update. Its fourteen sections closely track the product-marketing context in `coreyhaines31/marketingskills` (overview, audience, personas, pains, competitors, differentiation, objections, switching forces, customer language, voice, style, proof, SEO context, goals), and it adds a validator script.
- **Instructions plus scripts.** The house style is a `SKILL.md` with `scripts/` and `references/`, favouring deterministic helpers over prose.
- **Role personas.** The C-level set frames advice as a named executive reviewing a decision, which is a different mechanism from task playbooks.
- **Local SEO exists.** `local-seo-manager` (12.8 KB, contributed by a second author) runs four modes: GBP audit, service-area content, NAP consistency, schema and technical. It includes review-response templates.
- **Self-audit.** A skill security auditor script scans a skill for command injection, exfiltration and prompt-injection patterns before install.

## Quality and depth

Broad and uneven. Many marketing skill names are identical to the pre-v2.0 names listed in the coreyhaines31 README's rename map (`page-cro`, `signup-flow-cro`, `popup-cro`, `paywall-upgrade-cro`, `free-tool-strategy`, `launch-strategy`, `pricing-strategy`, `referral-program`), so the two overlap heavily in scope. The volume is a cost: installing a whole domain plugin adds dozens of descriptions.

## Maintenance, licence and cost

MIT, free, last push 19 days before review. Install by domain plugin (`/plugin install marketing-skills@claude-code-skills`), `npx skills`, or per-tool scripts.

## Fit for a grooming business

Pick single skills, never the pack. Genuinely useful: `local-seo-manager`, `pricing-strategy`, `referral-program`, `capacity-planner`, `social-media-manager`. The C-level advisors assume a company with departments; a solo groomer gets little from a simulated board. SaaS framing is pervasive (`saas-metrics-coach`, paywalls, signup flows). The scripts mean someone should read what runs.

## How a groomer makes money with this

1. Before installing any single skill, have someone technical read its instructions and any scripts, and install that exact version. The pack's own security auditor is a help, not a replacement.
2. `local-seo-manager` in GBP-audit mode, then NAP check across your listings.
3. `pricing-strategy` for an increase, checked against your own table hours.

Example prompt: "Run a GBP audit for my salon from these screenshots and list the five fixes most likely to move me into the map pack."
