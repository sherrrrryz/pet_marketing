---
title: CRO and landing pages — skill comparison
domain: skills
type: cro-and-landing-pages
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, ../_taxonomy.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/booking-funnel/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# CRO and landing pages — skill comparison

**Before installing anything listed here,** have someone read its instructions and any scripts, and keep to the version they read. For official vendor plugins, check the permissions they ask for and set every change to need your approval.

## Side by side

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [cro](coreyhaines31--cro.md) | coreyhaines31 | skill-pack | any Agent Skills host | Page and form audit, simplification, test ideas | deep | high (ranked dimensions, phone-first check) | none | Markdown: quick wins / high-impact / tests / copy options | 4 | free |
| [popups](coreyhaines31--popups.md) | coreyhaines31 | skill-pack | any Agent Skills host | Popups, sticky bars, banners | medium | high (timing, frequency, no guilt copy) | none | Popup spec and copy | 3 | free |
| [ab-testing](coreyhaines31--ab-testing.md) | coreyhaines31 | skill-pack | any Agent Skills host | Test plan, reading results, programme | deep | high (no peeking, pre-set sample) | none | Test plan, playbook entry | 2 | free |
| [signup / onboarding / paywalls](cluster--coreyhaines31-saas-funnel-skills.md) | coreyhaines31 | skill-pack | any Agent Skills host | SaaS account funnel | medium–deep | high | none | Audit table, redesigned form | 2 | free |
| [CRO suite](cluster--alirezarezvani-cro-suite.md) | alirezarezvani | skill-pack | Claude Code, Codex, Gemini CLI, Cursor | Same as above, plus scripts | medium | medium (thresholds in form-cro) | Python (optional) | Script score + Markdown audit | 3 | free |
| [landing / landing-page-generator](cluster--alirezarezvani-landing-page-generators.md) | alirezarezvani | skill-pack | Claude Code, claude.ai | Generate a page (HTML or Next.js) | medium | very high (fixed look, fixed sections) | none / Next.js | Single HTML file or TSX | 2 | free |
| [cro + landing-page-audit + ab-test-plan](digital-marketing-pro--cro.md) | indranilbanerjee | claude-plugin | Claude Code, Cowork, Codex, Cursor | Scored audit, forms, pricing, checkout, test maths | deep | high (weights, refuses untracked recommendations) | Python 3.10+ | Scored report, ICE table, check-by table | 3 | free (AGPL) |
| [page-builder (Pagina)](kostja94--pagina-page-builder.md) | kostja94 | skill-pack | coding agents | Build one page in an existing codebase | deep | very high (no filler, truthfulness gates) | a code repo | Implemented page code | 2 | free |
| [frontend-design](anthropic--frontend-design.md) | Anthropic | claude-skill | Claude Code, claude.ai, Cowork | Visual direction for a page build | medium | very high (anti-template) | none | Design plan, then code | 4 | free |
| [design-critique](anthropic-design--design-critique.md) | Anthropic | claude-plugin | Cowork, Claude Code | Critique a screenshot or mockup | shallow | low–medium | none (Figma optional) | Markdown tables + top 3 fixes | 4 | free |
| [accessibility-review](anthropic-design--accessibility-review.md) | Anthropic | claude-plugin | Cowork, Claude Code | WCAG 2.1 AA audit | shallow–medium | medium (standard-driven) | none (Figma optional) | Findings by WCAG principle | 3 | free |
| [web-design-guidelines](vercel--web-design-guidelines.md) | Vercel | skill-pack | coding agents | Lint UI source against rules | deep (narrow) | high (rule list) | source files | `file:line` findings | 2 | free |
| [Wix plugin](wix--wix-plugin.md) | Wix | claude-plugin + MCP | Claude Code, Codex, Cursor, Gemini CLI | Build, publish and run a Wix site incl. bookings | deep | high (recipes, approval before public changes) | Wix account | Live site changes, reports | 4 | free + Wix plan |
| [build-with-wordpress](automattic--build-with-wordpress.md) | Automattic | claude-plugin | Claude Code | Description to block theme | deep | medium (three directions, owner picks) | WordPress Studio, Node | Deployed local theme | 3 | free + hosting |
| [Hostinger plugin](hostinger--hostinger-plugin.md) | Hostinger | claude-plugin + MCP | Claude Code | Hosting, domains, DNS, WP upkeep, prompt-to-site | deep (ops) | medium | Hostinger account | Live infrastructure changes, audits | 3 | free + hosting |
| [Lovable plugin](lovable--lovable-plugin.md) | Lovable | claude-plugin + MCP | Claude, Claude Code, Cowork | Prompt-to-app, launch page | medium | high (credit and publish safety) | Lovable account, credits | Hosted app or page | 3 | credits |
| [experiments](growthbook--experiments.md) | GrowthBook | claude-plugin | Claude Code, Cursor | Run real A/B tests in GrowthBook | deep (narrow) | high (vendor methodology) | GrowthBook + SDK + data source | Experiments, results, Learnings | 1 | free + platform |
| [Core Web Vitals cluster](cluster--core-web-vitals-and-pagespeed.md) | Chrome DevTools, Cloudflare, community | mcp-server + skills | any MCP client (desktop) | Measure and diagnose page speed | deep | medium–high | Node, Chrome | Metrics, causes, fixes | 3 | free |
| [Landing Page Creator GPT](hubspot--landing-page-creator-gpt.md) | HubSpot | custom-gpt | ChatGPT | Draft landing-page copy | unknown (hidden) | unknown | ChatGPT account | Copy in chat | 3 | free |
| [Developer platform plugins](cluster--developer-platform-plugins.md) | Shopify, Base44, Netlify, Vercel | claude-plugin | coding agents | Platform APIs and deploys | deep (narrow) | n/a | accounts, Node, code | Code and deployments | 1 | free + platform |

## How they actually differ

**Three families, not twenty tools.** The folder splits into (1) *advisers* that read a page and say what to change (`cro`, the alirezarezvani suite, digital-marketing-pro, `design-critique`, `accessibility-review`, `web-design-guidelines`, the speed tools); (2) *makers* that produce a page (`frontend-design`, the alirezarezvani generators, Pagina, the HubSpot GPT for copy only); and (3) *operators* that change a live site (Wix, WordPress, Hostinger, Lovable, GrowthBook, the developer platforms). A groomer needs one from each family at most.

**Near-duplicates.** alirezarezvani `page-cro` reproduces an earlier coreyhaines31 page skill almost line for line (same seven dimensions, same output blocks, same context-file convention) and adds a Python scan; its popup, signup, onboarding and paywall skills mirror the same ancestry by name. coreyhaines31 has since merged page and form into `cro` and added a phone-width first-screen rule and a count-based simplification test that the fork lacks. digital-marketing-pro covers the same ground independently and more heavily. Installing more than one of these three gains nothing. The alirezarezvani `landing` and `landing-page-generator` overlap each other by the author's own admission and differ only in output format.

**Depth versus usability.** digital-marketing-pro is the deepest (a weighted 100-point rubric, a 55-item checklist, real sample-size and significance scripts) but drags in brand profiles, agents and trackers. coreyhaines31 is the best balance. `design-critique` is the shallowest and, for an owner holding only a phone screenshot, the most immediately usable.

**Opinionatedness.** `frontend-design` and Pagina are the most opinionated makers, in opposite directions: the first about taste (avoid generated-looking defaults), the second about truth (no filler copy, no fake urgency, no unverified badges). The alirezarezvani `landing` skill is opinionated about a look (dark navy, teal, parallax) that is wrong for a pet salon and allows invented copy. Among advisers, only digital-marketing-pro forces every recommendation to carry a metric and a check date, and only it states that low-traffic sites should not A/B test; coreyhaines31 `ab-testing` gives the table from which the same conclusion follows.

**Required tools.** Advisers need nothing. Speed tools need a desktop agent with Chrome. Operators need a vendor account and, for WordPress, a local Studio install. `web-design-guidelines`, Pagina and the developer plugins need source code, which rules them out for anyone on a hosted builder.

**Output.** Advisers return Markdown reports; makers return code; operators return live changes. Only the Wix plugin spans all three (build, publish, manage bookings, report speed).

**Generic versus local.** Nothing here is local-first. The closest signals: coreyhaines31 `cro` names the phone number as a first-screen element; digital-marketing-pro lists "call" as a valid conversion; Wix has bookings, Google Business Profile and a "get booked from Google" recipe; Automattic's site-type patterns include restaurant (hours, location, reservation) but no salon; Lovable's gallery has barbershop and pet-sitter booking templates of uncertain completeness. Everything else assumes a software product, a sign-up and thousands of visitors.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| "Why isn't my site getting bookings?" (audit) | [coreyhaines31 cro](coreyhaines31--cro.md) | [digital-marketing-pro landing-page-audit](digital-marketing-pro--cro.md) | Ranked, phone-first, no set-up; runner-up if you want a score to track |
| Quick review from phone screenshots | [design-critique](anthropic-design--design-critique.md) | [coreyhaines31 cro](coreyhaines31--cro.md) | Works on images, asks what the eye hits first |
| Shorten the new-client booking or contact form | [coreyhaines31 cro (form reference)](coreyhaines31--cro.md) | [signup](cluster--coreyhaines31-saas-funnel-skills.md) | Field-by-field rules; override its advice to drop the phone field |
| Sticky Book/Call bar, waitlist or announcement banner | [popups](coreyhaines31--popups.md) | — | Only skill with trigger and frequency rules |
| Is the site fast enough on phones? | [Core Web Vitals cluster](cluster--core-web-vitals-and-pagespeed.md) | [Wix plugin (site-speed recipe)](wix--wix-plugin.md) | Measures and explains; Wix reports real-visitor data on Wix sites |
| Small buttons, pale text, unlabeled fields | [accessibility-review](anthropic-design--accessibility-review.md) | [web-design-guidelines](vercel--web-design-guidelines.md) | Works from a URL; runner-up only with source code |
| Build a new site with online booking, no developer | [Wix plugin](wix--wix-plugin.md) | [build-with-wordpress](automattic--build-with-wordpress.md) | Only one that creates bookable services; WordPress needs an external booking embed |
| Redesign an old WordPress site | [build-with-wordpress](automattic--build-with-wordpress.md) | [Hostinger plugin](hostinger--hostinger-plugin.md) | Redesign-from-URL flow; Hostinger for hosting and upkeep |
| One campaign or offer page | [frontend-design](anthropic--frontend-design.md) + a host | [Lovable plugin](lovable--lovable-plugin.md) | Best-looking output; Lovable builds and hosts in one step for a few credits |
| Draft offer-page copy with no install | [HubSpot GPT](hubspot--landing-page-creator-gpt.md) | — | Runs in ChatGPT on a phone |
| Domain, SSL, slow or broken hosting | [Hostinger plugin](hostinger--hostinger-plugin.md) | [Wix plugin](wix--wix-plugin.md) | Operational recipes for the platform you are on |
| Should I A/B test this? | [coreyhaines31 ab-testing](coreyhaines31--ab-testing.md) | [digital-marketing-pro cro](digital-marketing-pro--cro.md) | The answer is usually no; both explain why and what to do instead |
| Real experiments across many locations | [GrowthBook experiments](growthbook--experiments.md) | — | Chains with a custom site and a developer only |

## What is missing

1. **No booking-flow audit skill.** Nothing walks from landing page to confirmed appointment on a phone, counts taps, fields and screens, and judges the result against grooming needs (breed, size, coat, vaccination, deposit). No skill knows any grooming booking widget (MoeGo, Gingr, DaySmart Pet, Square Appointments) or can tell an owner which settings to change in it.
2. **No local-service page standard.** No skill checks for tap-to-call in the header, hours, address and map, service menu with prices by size, review count and rating beside the button, real before/after photos, service area for mobile groomers, or LocalBusiness consistency with the Google Business Profile. Every audit rubric rewards customer logos and plan tables instead.
3. **No measurement method for low traffic and phone calls.** No skill sets up call tracking, counts tap-to-call and booking-widget completions as conversions, or runs a disciplined before/after comparison for a site with a thousand visits a month. digital-marketing-pro states the principle in one paragraph; nobody packages it.
4. **No site-builder plugin for where groomers actually are.** The official marketplace has Wix, WordPress, Hostinger and Lovable, but nothing for Squarespace, GoDaddy or the mini-sites bundled with grooming software, and no builder ships a salon or groomer page pattern (Automattic's nearest is restaurant).
5. **No "fixes you can make yourself" filter.** Speed, accessibility and code-review tools report causes a hosted-builder owner cannot change. No skill sorts findings into "change in your builder today", "ask your booking vendor", "needs a developer".
6. **No page maker that refuses to invent for a local business and also designs well.** Pagina has the truthfulness rules but needs a codebase; `frontend-design` has the taste but no conversion structure; the generators have structure for SaaS and permit invented copy. A groomer page builder would combine the three and take real photos, prices and reviews as required inputs.
7. **Inspectable non-Claude equivalents are thin.** The one custom GPT found is a vendor lead magnet with hidden instructions; Cursor rules and n8n / Zapier templates for landing-page or booking-page optimization were not searched in depth in this session, so their absence here is not evidence that none exist.

## How a groomer makes money with this

- **This week, free:** run `design-critique` and `cro` on phone screenshots of the homepage and each booking step; make the quick wins (header phone link, one clear Book button, review count beside it, fewer fields). Never cut questions about health, bites, puppy age or vaccines, or your policy and text-consent boxes. Measure mobile speed once and shrink the top image.
- **This month:** add a sticky Book/Call bar and a waitlist banner using the `popups` rules; run `accessibility-review` and fix contrast and button sizes; write down the date of every change.
- **This quarter:** if the site is beyond repair, rebuild with a site-builder plugin on the platform you already pay for, using `frontend-design` for the look and your grooming software as the booking engine.
- **Always:** judge changes by completed bookings and calls over 30 to 60 days before and after, not by A/B tests.

Illustrative maths (unsourced estimate): 1,000 monthly visits at a 4% booking rate is 40 bookings. Moving to 5.5% through a clearer first screen, a shorter form and a faster page is 15 more bookings a month; at a $70 ticket that is about $1,050 a month in sales, not profit: groomer pay and supplies come out of it, and it needs 15 open slots.
