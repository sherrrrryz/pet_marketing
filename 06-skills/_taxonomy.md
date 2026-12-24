---
title: 06-skills taxonomy — AI agent skills for grooming growth
domain: skills
type: taxonomy
angle: taxonomy
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_comparison-matrix.md, _gaps-and-opportunities.md, _spec-worked-examples.md, _progress.md, ../CONVENTIONS.md]
sourcing: mixed
last_updated: 2026-12-24
---

# 06-skills taxonomy

**Scope.** A catalog and comparison of AI agent *skills* — installable instruction packages and packaged capabilities (Claude Skills / `SKILL.md` folders, Claude Code and Cowork plugins, cross-agent skill packs, custom GPTs, Cursor rules, agent templates, MCP servers and connectors) — that are relevant to marketing, growth, local small-business operations, lead conversion and the pet / grooming industry. The knowledge those skills would *apply* lives in `01-marketing/` … `05-lead-conversion/`; this domain documents the packaged capabilities themselves and how they differ.

**Structure.** One folder per category: `_overview.md`, one file per skill (or `cluster--*.md` for near-identical skills), and `comparison.md`. Root: `_comparison-matrix.md` (starts with a one-page "Start here"; then all skills × grooming-owner jobs), `_gaps-and-opportunities.md` (skills worth building, five full specs), `_spec-worked-examples.md` (each spec run by hand on one invented shop), `_agent-brief.md` (writer brief and skill-file format).

**Ownership rule.** A skill is filed once, in the category of its *primary* job; other categories link to it. Multi-skill packs are split across categories by skill, and compared as whole packs in `skill-ecosystems-and-collections/`.

**Exceptions to the ownership rule.** Four items are deliberately filed in two categories, each file assessing the skill for that category's job: `anthropic-design--design-critique` (design-and-brand; cro-and-landing-pages), `coreyhaines31--image` (social-and-video; design-and-brand), `twilio--twilio-developer-kit` (email-and-sms; lead-handling-and-sales) and `square--mcp-server` (pet-specific; ops-and-bookkeeping). Local Falcon's MCP server likewise appears in both `seo-and-local-seo/` and `ai-search-optimization/`. The root matrix lists each file once per category.

| # | Category folder | Owns (examples of what is filed here) | Does not own | Status |
|---|---|---|---|---|
| 1 | `skill-ecosystems-and-collections/` | The formats and where they run (Claude Skills, plugins, `npx skills`, custom GPTs, Cursor rules, MCP); marketplaces and directories; whole packs compared as packs (Anthropic knowledge-work plugins, coreyhaines31/marketingskills, alirezarezvani/claude-skills, digital-marketing-pro, etc.); skill-building tools (skill-creator, plugin customizer) | Individual skills | verified (28 files) |
| 2 | `strategy-and-planning/` | Marketing plans, campaign planning, positioning / product-marketing context, offers, pricing and packaging, launch, marketing ideas, psychology, "council" and loop skills, business-growth / C-level advisor skills | Channel execution | verified (23 files) |
| 3 | `seo-and-local-seo/` | SEO audits, keyword research, schema, site architecture, programmatic SEO, link building, citations and directories, **local SEO and Google Business Profile skills**, SEO-tool MCP servers (Ahrefs, Semrush, Search Console, SE Ranking) | AI-answer visibility (→4) | verified (24 files) |
| 4 | `ai-search-optimization/` | GEO / AEO / "AI SEO" skills: getting cited by ChatGPT, Perplexity, AI Overviews, Gemini; llms.txt; AI-visibility trackers and their MCP servers | Classic SEO | verified (14 files) |
| 5 | `content-and-copy/` | Copywriting, copy-editing, content strategy, blog / long-form drafting, brand-voice review, humanizer / anti-AI-slop writing skills, lead magnets, PR | Social-native and video (→6), email copy (→7), ad copy (→8) | verified (22 files) |
| 6 | `social-and-video/` | Organic social content, scheduling / publishing (Postiz, Buffer, Ayrshare MCP), short-form video and reels, image generation for posts, influencer and community marketing | Paid social (→8) | verified (21 files) |
| 7 | `email-and-sms/` | Email sequences, newsletters, SMS / WhatsApp marketing, deliverability; ESP connectors (Klaviyo, Mailchimp, ActiveCampaign, Resend, Twilio) | CRM pipelines (→12) | verified (19 files) |
| 8 | `paid-ads/` | Google / Meta / Local Services ads strategy and audit skills, ad creative, conversion tracking for ads, official and third-party ads MCP servers | Organic | verified (19 files) |
| 9 | `cro-and-landing-pages/` | Page / form / signup / popup CRO, A/B testing, landing-page and website building skills (frontend-design, Wix, WordPress), booking-flow optimization | Analytics set-up (→13) | verified (20 files) |
| 10 | `reviews-referrals-and-reputation/` | Review generation and response, reputation monitoring, referral / affiliate program skills, Google Business Profile review connectors, Yelp / Birdeye / Podium-type integrations | GBP optimization (→3) | verified (18 files) |
| 11 | `lead-handling-and-sales/` | Lead response, qualification, sales scripts / enablement, prospecting and outbound, AI receptionist / voice-agent and chat-agent templates (Synthflow, Twilio, Vapi, Retell), call prep and follow-up | CRM data plumbing (→12) | verified (24 files) |
| 12 | `crm-and-automation/` | CRM connectors and skills (HubSpot, monday CRM, Airtable, Notion), workflow automation (Zapier, Make, n8n), retention / churn-prevention / win-back skills, memory and task skills, booking and calendar connectors | Lead conversations (→11) | verified (20 files) |
| 13 | `analytics-and-reporting/` | Performance reports, attribution, analytics set-up and tracking plans, dashboards, data analysis skills, GA4 / Supermetrics / Windsor.ai / Amplitude / PostHog connectors | Ads-only tracking (→8) | verified (26 files) |
| 14 | `research-and-competitive-intelligence/` | Competitive briefs, competitor profiling, customer research and review mining, market research, deep-research skills, web-data connectors (Firecrawl, Bright Data, Exa, Tavily, Similarweb) | — | verified (21 files) |
| 15 | `design-and-brand/` | Brand identity and guidelines skills, Canva / Figma / Adobe connectors and skills, image generation, flyers / print / signage, design critique, document and deck builders (pptx, docx, pdf) | Website building (→9) | verified (22 files) |
| 16 | `ops-and-bookkeeping/` | Bookkeeping and finance skills, QuickBooks / Stripe / Square / PayPal connectors, receipts, payroll and HR, SOP / policy writing, legal (LegalZoom), scheduling and capacity, small-business operations plugins | Marketing | verified (27 files) |
| 17 | `pet-specific/` | Anything built for pet businesses, groomers, vets, boarding, dog trainers or pet e-commerce; grooming-software AI features, APIs and MCP servers (MoeGo, Gingr, DaySmart, Pawfinity …); local-service-vertical skills (salon, spa, home services) that are the nearest substitutes | Generic skills | verified (28 files) |

## Grooming-owner jobs to be done (used in every skill file's `jobs:` field and in the root matrix)

| Job slug | Meaning | Main knowledge to draw on |
|---|---|---|
| `get-found` | Be visible in Maps, search, AI answers, directories, the neighborhood | `../01-marketing/local-seo-google-business-profile/`, `../03-pet-marketing/` |
| `convert-leads` | Turn calls, texts, DMs and form fills into booked first appointments | `../05-lead-conversion/`, `../01-marketing/booking-funnel/` |
| `fill-the-book` | Fill open slots: campaigns, offers, social, email / SMS blasts, waitlists | `../01-marketing/email-sms-marketing/`, `../01-marketing/offers-pricing-psychology/` |
| `rebook-and-retain` | Rebooking cadence, reminders, win-back, memberships | `../01-marketing/retention-loyalty-memberships/`, `../02-pet-grooming/no-shows-deposits/` |
| `raise-prices-and-upsell` | Pricing, price-increase communication, add-ons, retail | `../03-pet-marketing/price-increases-and-communication/`, `../02-pet-grooming/retail-and-product-sales/` |
| `reviews-and-referrals` | Earn and answer reviews; run referral programs | `../01-marketing/reviews-reputation/`, `../03-pet-marketing/referral-programs/` |
| `run-ads` | Google, LSA, Meta and neighborhood ads | `../01-marketing/paid-search/` |
| `report-results` | Know what worked: tracking, attribution, monthly reporting, unit economics | `../01-marketing/customer-lifetime-value-unit-economics/` |

## Status key

`pending` → `in progress` → `cataloged` (per-skill files + overview) → `compared` (comparison.md written) → `verified` (links re-checked, thin spots deepened).

`verified` does not mean every skill was read in full or tested. Reading status is in each file's `verification` field:

| Value | Meaning |
|---|---|
| `read-skill-text` | The main text and every reference file and script were read, or the skill has none |
| `read-skill-text-partial` | Some of it was not read; the `unread:` line says what |
| `read-readme` | Only the readme or vendor documentation was read |
| `listing-only` | Only a directory or marketplace page was seen |
