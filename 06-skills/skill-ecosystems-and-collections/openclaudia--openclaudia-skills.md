---
title: openclaudia-skills (OpenClaudia)
domain: skills
type: skill-ecosystems-and-collections
angle: openclaudia--openclaudia-skills
skill_name: openclaudia-skills
publisher: OpenClaudia
source_url: https://github.com/OpenClaudia/openclaudia-skills
kind: skill-pack
runs_on: [claude-code, codex, any-agent-skills-client]
requires: [optional API keys: Semrush, Ahrefs, SerpAPI, DataForSEO, Google OAuth, OpenAI, others]
licence: MIT
cost: free; API-powered skills need paid third-party keys
maintenance: "779 stars, 71 forks, last push 2026-12-01 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [get-found, fill-the-book, run-ads, report-results, reviews-and-referrals]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--marketingskills.md, alirezarezvani--claude-skills.md, comparison.md, ../seo-and-local-seo/, ../content-and-copy/]
sourcing: web-researched
last_updated: 2026-12-24
---

# openclaudia-skills (OpenClaudia)

## What it is

A flat library of marketing skills with its own installer: [OpenClaudia/openclaudia-skills](https://github.com/OpenClaudia/openclaudia-skills). The README positions it against marketing SaaS tools: one command instead of sign-up and onboarding.

## What it does

78 skills (repo tree, 2026-12-24), grouped in the README as SEO and site audit, content writing, email marketing, social media, ads and conversion, analytics and research (API-powered), strategy and planning, messaging and notifications, content assets, growth and automation, CRM and outreach (API-powered). Examples: `seo-audit`, `keyword-research`, `serp-analyzer`, `write-blog`, `write-landing`, `email-sequence`, `email-subject-lines`, `social-content`, `content-calendar`, `google-ads`, `facebook-ads`, `page-cro`, `pricing-strategy`, `referral-program`, `google-reviews`, `search-console`, `google-analytics`, `hubspot`, `geo-analysis`, `ai-citations-report`.

## Trigger conditions

Descriptions list quoted trigger phrases ("positioning", "go-to-market", "battlecard"). No router skill.

## Inputs and outputs

Input: a request, plus API keys for data skills. Output: markdown documents, or JSON from the bundled tools. `google-reviews` (3.3 KB, read) is a thin wrapper: it calls a bundled tool that fetches rating and review count for one business or a batch through the DataForSEO API.

## Tools and connectors required

The README's API configuration section lists environment variables for email, Semrush, Ahrefs, SerpAPI, DataForSEO, Serping, Brand.dev, Google OAuth, OpenAI, Stability AI, Unsplash and Reddit. Twelve script files plus a `cli/` and `tools/` folder. Strategy and writing skills need nothing.

## Method it encodes

- **No shared context file.** `product-marketing` here (7.9 KB, read) is a framework skill, not a context builder: a five-step positioning method attributed to April Dunford (competitive alternatives, unique attributes, value, target customer, market category), a messaging hierarchy, and battlecard and win/loss templates. Each skill stands alone, so brand facts must be restated or kept in the agent's own memory file.
- **Two kinds of skill.** Framework skills (templates and steps) and API skills (a command to run and how to read its output). The second kind is closer to a tool manual.
- **Naming lineage.** Many names match the pre-v2.0 names in the coreyhaines31 rename map (`page-cro`, `signup-flow-cro`, `onboarding-cro`, `pricing-strategy`, `referral-program`, `launch-strategy`, `schema-markup`, `ab-test-setup`), indicating the same origin of scope. It adds its own material around GEO, Reddit, podcasts, messaging bots and two Chinese-platform skills.

## Quality and depth

Medium to shallow per skill, wide in surface. The API skills are the differentiator for someone who already pays for SEO data. A few skills are oddities for this audience (`github-stars`, `stripe-dispute`, `telegram-bot`, `wechat-moments`, `feishu-lark`).

## Maintenance, licence and cost

MIT, free, last push 23 days before review. Install: `npx openclaudia install --all` or named skills, or `npx skills add OpenClaudia/openclaudia-skills --skill <name>`. No Claude plugin manifest in the tree, so terminal only.

## Fit for a grooming business

Low to moderate. The one locally relevant data skill is `google-reviews` in batch mode: rating and review count for your salon and competitors in one run, if a DataForSEO key is available. `content-calendar`, `social-content` and `email-subject-lines` transfer with a supplied business description. The absence of a shared context file means more repetition than with the coreyhaines31 or Anthropic packs, and there is no GBP, SMS or rebooking skill.

## How a groomer makes money with this

1. First have someone technical read the three or four skills you want, plus their scripts, and install only those at that exact version. Skip the installer's `--all`.
2. Competitor review snapshot: batch `google-reviews` on the ten nearest groomers, then set a review-count target that puts you in the top three. Ask every client the same way, with no reward.
3. `content-calendar` for a month of posts built around your open slots.

Example prompt: "Check Google ratings and review counts for these eight groomers in Boise and tell me how many reviews I need to pass the third-ranked one."
