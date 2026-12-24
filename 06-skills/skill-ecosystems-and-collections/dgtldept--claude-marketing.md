---
title: claude-marketing (dgtldept, formerly thatrebeccarae)
domain: skills
type: skill-ecosystems-and-collections
angle: dgtldept--claude-marketing
skill_name: claude-marketing
publisher: dgtldept (skills authored by Rebecca Rae Barton; repo formerly thatrebeccarae/claude-marketing)
source_url: https://github.com/dgtldept/claude-marketing
kind: skill-pack
runs_on: [claude-code, cursor, aider, windsurf, github-copilot, gemini-cli, any-agent-skills-client]
requires: [account exports or API keys for Google Ads, Meta Ads, GA4, Klaviyo, Shopify, depending on the skill]
licence: MIT
cost: free
maintenance: "274 stars, 53 forks, last push 2026-12-15 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [run-ads, report-results, fill-the-book]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [agricidaniel--claude-seo-and-claude-ads.md, cluster--other-marketing-packs.md, comparison.md, ../paid-ads/, ../analytics-and-reporting/]
sourcing: web-researched
last_updated: 2026-12-24
---

# claude-marketing (dgtldept, formerly thatrebeccarae)

## What it is

A practitioner pack of scored account audits: [dgtldept/claude-marketing](https://github.com/dgtldept/claude-marketing). The brief listed it as `thatrebeccarae/claude-marketing`; that path now redirects to `dgtldept`, and skill frontmatter still credits the original author.

## What it does

57 skills (repo tree, 2026-12-24), split by the marketplace into twelve installable bundles: `marketing-all`, `paid-media` (9), `seo-ai-search` (6), `content` (6), `growth-conversion` (3), `strategy-research` (8), `email-lifecycle` (3), `analytics` (6), `creative-design` (3), `reporting`, `legal-procurement`, `repo-tools`. Platform skills include `google-ads`, `facebook-ads`, `microsoft-ads`, `linkedin-ads`, `tiktok-ads`, `google-analytics`, `google-tag-manager`, `looker-studio`, `klaviyo-analyst`, `klaviyo-developer`, `shopify`, `braze`. A handful are not marketing at all (`repo-health`, `safe-push`, `github-readme`, `dep-audit`).

## Trigger conditions

Descriptions name the platform and the audit type. Use is typically deliberate: point a skill at an account export.

## Inputs and outputs

Input: platform exports or API access. Output: a scored report. The README's sample shows an account health score out of 100 with a letter grade, quick wins fixable in 15 minutes or less, a category breakdown, detailed findings, a "not assessed" section and a prioritized action plan. Report-builder skills turn findings into HTML reports and decks.

## Tools and connectors required

41 script files in the tree; skill packs have a setup wizard that, per the README, installs dependencies and collects API keys. Without keys the audit skills work from pasted exports.

## Method it encodes

- **One scoring system.** A `shared/scoring-system.md` file standardizes the 0 to 100 score and grades across audit skills, so a Google Ads audit and a Klaviyo audit read alike.
- **Brand profile by extraction.** `brand-dna` (7.9 KB, read) fetches a website and extracts voice, colors, typography, imagery, values and audience into a `brand-profile.json` that content, email, design and deck skills consume. That is the pack's shared context: derived from the site rather than from an interview.
- **Audit before advice.** Skills such as `wasted-spend-finder`, `account-structure-review` and `cross-platform-audit` start from data and report what was not assessed.
- **Portability by conversion.** An `integrations/` folder provides versions for Cursor (one rule file per skill), Aider, Windsurf, GitHub Copilot and Gemini CLI.

## Quality and depth

Solid for paid-media and lifecycle analytics, with dated-and-tested metadata in frontmatter (the `brand-dna` skill records when and with which Claude Code version it was tested). The orientation is direct-to-consumer e-commerce: the pack has DTC starter guides and Shopify and Klaviyo depth. No local SEO, reviews, SMS or appointment logic.

## Maintenance, licence and cost

MIT, free, pushed nine days before review. Install by bundle, for example `/plugin install paid-media@claude-marketing`, or `npx skills add dgtldept/claude-marketing`.

## Fit for a grooming business

Narrow. A salon that spends on Google or Meta ads can use the ad audits and `wasted-spend-finder` to stop paying for irrelevant searches, and `utm-attribution-strategy` to tag links. `brand-dna` is a quick way to capture the salon's existing look and voice from its website. Everything Shopify, Klaviyo, Braze and LinkedIn is irrelevant to most groomers. The scored-report format is easy for an owner to read, which is worth copying.

## How a groomer makes money with this

1. Install only the `paid-media` bundle, after someone technical has read its instructions, scripts and setup wizard; keep that exact version. Use exports instead of giving it API keys.
2. Export 90 days of Google Ads search terms and run `wasted-spend-finder`; add the junk terms as negatives. Typical local accounts leak budget to job seekers, DIY and out-of-area searches (unsourced estimate from general practice).
3. `brand-dna` (in another bundle; read it first too) can capture your site's look once for flyers and emails.

Example prompt: "Here is my Google Ads search terms export for the last 90 days. Find wasted spend and give me a negative keyword list for a dog grooming salon in Tampa."
