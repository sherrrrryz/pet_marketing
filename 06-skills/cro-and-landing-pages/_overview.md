---
title: CRO and landing pages — skills overview
domain: skills
type: cro-and-landing-pages
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../../01-marketing/website-conversion-optimization/_overview.md, ../../01-marketing/booking-funnel/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# CRO and landing pages — skills overview

## What this category covers

Packaged agent capabilities for making a web page convert and for building or publishing the page in the first place: page, form, popup and signup conversion audits; A/B testing; landing-page and website builders (design skills, site-builder plugins); page-review skills (design critique, accessibility); and page-speed tooling. Analytics set-up belongs to `../analytics-and-reporting/`; local-SEO landing pages to `../seo-and-local-seo/`; ad landing-page audits to `../paid-ads/`; general design and brand to `../design-and-brand/`.

## Why it matters for grooming revenue

A groomer's site has one job: get the visitor to book or call. Most visitors arrive on a phone from Google Maps or a search, decide in seconds, and either tap Book, tap Call, or leave. Every skill here was therefore judged on four things: does it help a booking page or service page, does it think phone-first, does it understand click-to-call, and can it work with an online-booking widget the groomer does not control. Almost all of the field was written for software companies chasing free-trial signups, so the gap between "prominent" and "useful to a groomer" is wide. The knowledge these skills should be applying is in `../../01-marketing/website-conversion-optimization/_overview.md` and `../../01-marketing/booking-funnel/_overview.md`; what happens after the click is in `../../05-lead-conversion/_taxonomy.md`.

## Files in this folder

| File | What it is | Fit |
|---|---|---|
| [comparison.md](comparison.md) | Side-by-side table, how they differ, which to choose, gaps | — |
| [coreyhaines31--cro.md](coreyhaines31--cro.md) | Page and form conversion audit; has a phone-first first-screen check | 4 |
| [coreyhaines31--popups.md](coreyhaines31--popups.md) | Popups, sticky bars, banners: triggers, frequency, copy | 3 |
| [coreyhaines31--ab-testing.md](coreyhaines31--ab-testing.md) | Rigorous test planning; its sample-size table shows why groomers cannot A/B test | 2 |
| [cluster--coreyhaines31-saas-funnel-skills.md](cluster--coreyhaines31-saas-funnel-skills.md) | `signup`, `onboarding`, `paywalls`: SaaS funnel skills; only `signup` maps to new-client intake | 2 |
| [cluster--alirezarezvani-cro-suite.md](cluster--alirezarezvani-cro-suite.md) | Fork-like CRO suite with Python scoring scripts | 3 |
| [cluster--alirezarezvani-landing-page-generators.md](cluster--alirezarezvani-landing-page-generators.md) | Single-file animated HTML page and Next.js page generators | 2 |
| [digital-marketing-pro--cro.md](digital-marketing-pro--cro.md) | Scored landing-page audit, test maths, low-traffic rule, check-by dates | 3 |
| [kostja94--pagina-page-builder.md](kostja94--pagina-page-builder.md) | Page "contracts" for coding agents; replaces the deprecated kostja94 page generators | 2 |
| [anthropic--frontend-design.md](anthropic--frontend-design.md) | Anthropic's design-direction skill for building pages; note on `web-artifacts-builder` | 4 |
| [anthropic-design--design-critique.md](anthropic-design--design-critique.md) | Structured critique from a screenshot | 4 |
| [anthropic-design--accessibility-review.md](anthropic-design--accessibility-review.md) | WCAG 2.1 AA audit: contrast, tap targets, form labels | 3 |
| [vercel--web-design-guidelines.md](vercel--web-design-guidelines.md) | Source-code review against Vercel's interface rules | 2 |
| [wix--wix-plugin.md](wix--wix-plugin.md) | Wix MCP and skills: bookings services, forms, domains, GBP, site speed, publishing | 4 |
| [automattic--build-with-wordpress.md](automattic--build-with-wordpress.md) | Describe a site, pick one of three designs, get a WordPress block theme | 3 |
| [hostinger--hostinger-plugin.md](hostinger--hostinger-plugin.md) | Hosting, domains, DNS, WordPress upkeep and a prompt-to-site build | 3 |
| [lovable--lovable-plugin.md](lovable--lovable-plugin.md) | Prompt-to-app builder plugin; pet-sitter and barbershop booking templates | 3 |
| [growthbook--experiments.md](growthbook--experiments.md) | Experimentation platform skills; chains with custom sites only | 1 |
| [cluster--core-web-vitals-and-pagespeed.md](cluster--core-web-vitals-and-pagespeed.md) | Chrome DevTools MCP, Cloudflare `web-perf`, PageSpeed and Lighthouse MCP servers | 3 |
| [hubspot--landing-page-creator-gpt.md](hubspot--landing-page-creator-gpt.md) | Custom GPT that drafts landing-page copy (non-Claude equivalent; listing-only) | 3 |
| [cluster--developer-platform-plugins.md](cluster--developer-platform-plugins.md) | Shopify, Base44, Netlify, Vercel: developer tools, not owner tools | 1 |

## The landscape in a paragraph

Twenty files cover roughly forty individual skills, servers and templates. Conversion-audit skills come from three community packs: coreyhaines31/marketingskills (68k stars, the reference implementation, and the only one that mentions a phone number on the first screen), alirezarezvani/claude-skills (a near-fork with scripts) and indranilbanerjee/digital-marketing-pro (the deepest, with scoring and arithmetic). Anthropic contributes design skills, not conversion skills: `frontend-design`, and `design-critique` and `accessibility-review` in the design plugin; the Anthropic marketing plugin has no CRO skill. Site-builder vendors (Wix, Automattic, Hostinger, Lovable) have shipped official plugins in the Claude Code marketplace during 2026, and Wix's is the only item anywhere in the category that can create a bookable service. Page-speed tooling is mature and free. Experimentation tooling (GrowthBook) exists but presumes traffic and engineering a groomer does not have. Nothing found is built for local service businesses, and nothing knows what a grooming booking flow is.

## Checked and dropped

- **kostja94/marketing-skills page and component generators** (`landing-page`, `services`, `contact`, `cta`, `home`, `pricing`, `hero`, `popup`, `testimonials`, `trust-badges`): all ten opened are deprecated "moved" stubs of under 1k characters. Catalogued instead as the successor, Pagina.
- **coreyhaines31 `page-cro`, `form-cro`, `popup-cro`, `signup-flow-cro`** as separate skills: no longer exist under those names; now `cro`, `popups`, `signup`.
- **alirezarezvani `cro-advisor` and `cro-review`**: Chief Revenue Officer personas, not conversion optimization.
- **digital-marketing-pro `funnel-audit`, `funnel-architect`**: exist in the file list; not opened; nearer to strategy and analytics.
- **`superdesign`, `noibu`, `fullstory`, `posthog`, `playwright`, `browser-use`** (official marketplace): design canvas, e-commerce session analytics, analytics and generic browser automation; out of scope here and not opened beyond the marketplace entry.
- **Squarespace, GoDaddy, Webflow, Framer, Duda, Unbounce, Optimizely, VWO, Statsig, LaunchDarkly, Hotjar, Square, Calendly**: no plugin whose name contains any of these in the cached official marketplace (316 plugins) on 2026-12-24.
- **v0 templates**: a search found no v0 community template for a local booking business; the closest result was a Vercel template built on Wix bookings, seen in search results only.
- **Other landing-page custom GPTs** ("Roast My Landing Page", Copyhackers' pricing-page GPT, a Shopify storefront audit GPT): seen in search results, not opened.
- **Other PageSpeed MCP servers** (NicolasET, phialsbasement, devleader): search results only.
- **garrettjsmith/localseoskills `local-landing-pages`** and **AgriciDaniel/claude-ads `ads-landing`**: both exist (openings read) and are relevant, but belong to `../seo-and-local-seo/` and `../paid-ads/`.

## Choices made

- `design-critique` and `accessibility-review` are filed here as page-review skills, as assigned, although category 15 owns design critique generally.
- `web-artifacts-builder` is a note inside the `frontend-design` file rather than its own file.
- Star counts and push dates are as returned by the GitHub API on 2026-12-24.
- Platform prices (Wix, Hostinger, WordPress.com, Lovable, GrowthBook) were not checked and are not stated.

## Related knowledge

- `../../01-marketing/website-conversion-optimization/_overview.md` (and its `playbook.md`, `benchmarks.md`, `website-platforms.md`)
- `../../01-marketing/booking-funnel/_overview.md` (and `online-booking-ux.md`, `new-client-intake.md`, `waitlist-and-gap-filling.md`)
- `../../05-lead-conversion/_taxonomy.md`
- `../../01-marketing/local-seo-google-business-profile/` for where the traffic comes from

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Screenshot your homepage and booking flow on a phone and run `design-critique`, then `cro`, on them. Fix the quick wins the same day. Cost: nothing but an hour.
2. Measure mobile load time with one of the page-speed tools and shrink the top image.
3. Cut the new-client booking form to what is needed to hold a slot. Keep the questions that protect pets and staff (health, bites, puppy age and vaccines), the policy agreement and the separate text opt-in, and send a hurt or ill pet to a vet instead of the calendar.
4. If the site needs rebuilding, use `frontend-design` for the look plus a site-builder plugin for the platform you are on; point every button at your real booking system.
5. Do not A/B test. Change, then compare bookings for 30 to 60 days before and after.

Worked example (unsourced estimate): a salon with 1,000 site visits a month, a 4% booking rate and a $70 average ticket gets 40 online bookings. Raising the rate to 5% adds 10 bookings a month, about $700 in first-visit sales before groomer pay, and more once some of those clients rebook on a six-week cycle.
