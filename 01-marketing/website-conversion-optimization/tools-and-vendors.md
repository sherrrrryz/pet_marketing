---
title: CRO Tools and Vendors (Measurement, Testing, Audits)
domain: marketing
type: website-conversion-optimization
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [website-platforms.md, metrics.md, mobile-and-speed.md, accessibility-ada.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-team-outsourcing-agencies/hiring-freelancers-and-agencies.md, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# CRO Tools and Vendors

Site builders and their prices are in [`website-platforms.md`](website-platforms.md). This file covers everything else you use to measure and improve a site. A single-location groomer needs about five tools, all free.

## The free core stack

| Job | Tool | Cost | What a groomer uses it for |
|---|---|---|---|
| Traffic and conversions | Google Analytics 4 | Free | Visitors, device split, landing pages, key events for book/call/text ([`metrics.md`](metrics.md)) |
| Search queries and indexing | Google Search Console | Free | Which searches bring visitors, which pages Google shows, Core Web Vitals field report |
| Session recordings and heatmaps | Microsoft Clarity | Free, no traffic limits, recordings + heatmaps + rage-click detection; data kept up to 30 days ([Clarity FAQ](https://learn.microsoft.com/en-us/clarity/faq), updated November 2026) | Watching where phone visitors stall or tap dead elements |
| Speed | PageSpeed Insights / Lighthouse (in Chrome) | Free | LCP, INP, CLS against Google's thresholds ([web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds)); a list of what to fix |
| Accessibility scan | WAVE (WebAIM) browser extension; axe DevTools free tier; Lighthouse accessibility score | Free | Contrast, alt text, labels, headings ([`accessibility-ada.md`](accessibility-ada.md)) |

Clarity caveats from Microsoft's own FAQ: it should not be used on sites aimed at under-18s, and cookie consent is required for full function in the EEA/UK/Switzerland ([Clarity FAQ](https://learn.microsoft.com/en-us/clarity/faq)). In the US, disclose it in your privacy policy and check your state's rules ([`../legal-compliance/privacy-laws-by-state.md`](../legal-compliance/privacy-laws-by-state.md)); session-replay tools have drawn wiretap lawsuits, notably in California: [what to switch off](../legal-compliance/website-privacy-cookies-and-session-replay.md) (not legal advice).

## Useful add-ons (optional)

| Job | Options | Typical cost | When it is worth it |
|---|---|---|---|
| Call tracking | CallRail, WhatConverts, CallTrackingMetrics | Roughly $40-$100+/month (unsourced estimate; check vendor pricing pages) | You spend on ads and need to know which source produces calls. Details in [`../marketing-analytics-attribution/call-and-booking-attribution.md`](../marketing-analytics-attribution/call-and-booking-attribution.md) |
| Image compression | Squoosh (free, browser), TinyPNG (free tier) | Free | Before uploading any photo; biggest speed win on small sites |
| Contrast checker | WebAIM Contrast Checker | Free | Checking button and text colors against the 4.5:1 AA ratio |
| Review display | Your builder's Google reviews block; Elfsight, EmbedSocial, Trustindex widgets | Free tiers to ~$10-$30/month (unsourced estimate) | When you want live reviews on-page. Test the speed impact; some widgets add seconds |
| Click-to-text / web chat | Your booking software's two-way texting; Podium, Birdeye webchat | Bundled, or hundreds per month for standalone suites (unsourced estimate) | Only if someone answers within minutes; an unanswered chat bubble hurts ([`../booking-funnel/missed-calls-and-speed-to-lead.md`](../booking-funnel/missed-calls-and-speed-to-lead.md)) |
| Simple user tests | Ask 3-5 non-customers in person; or a remote testing panel | Free, or roughly $30-$60 per tester on paid panels (unsourced estimate) | Before and after a hero rewrite |
| AI copy and audit help | General AI assistants for headline variants, FAQ drafts, alt text | Free to ~$20/month | See [`../../04-ai/`](../../04-ai/) for prompts and limits |

## A/B testing tools — mostly skip

Google Optimize was retired in 2023 (model knowledge). Paid testing platforms (VWO, Optimizely, Convert) are built for sites with tens of thousands of visitors. At 200-1,000 visitors a month you cannot reach a reliable result in a reasonable time; use sequential before/after comparisons instead ([`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md)). Multi-location groups with pooled traffic of 10,000+ visits/month can consider the built-in testing in their builder or landing-page tool.

## Accessibility vendors — buyer beware

"Install one line of code and be ADA compliant" overlays are the product to be careful with. In 2025 the FTC finalized an order requiring accessiBe to pay $1 million over claims that its AI widget could make any website WCAG-compliant ([FTC](https://ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million)). A widget does not fix missing alt text decisions, form structure or contrast in your design. Spend on fixing the template instead; a manual audit of a 6-page site by a freelancer is a few hundred dollars (unsourced estimate).

## Who to hire, if anyone

| Need | Who | Typical cost (unsourced estimates) | Watch for |
|---|---|---|---|
| One-time cleanup of an existing builder site | Freelancer who specializes in your platform | $300-$1,500 | Ask for before/after PageSpeed scores and that you keep admin ownership |
| New 5-8 page site | Local designer or small studio | $1,500-$6,000 | Domain and hosting registered in *your* name; no proprietary lock-in |
| "Website + SEO" monthly retainers | Agency | $300-$1,500/month | Long contracts; sites you lose if you cancel. See [`../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md`](../marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md) |

Non-negotiables in any contract: you own the domain, you have admin logins to the site, analytics and Google Business Profile, and the site is exportable or at least re-creatable.

## Selection rules

1. Free tools first; add paid tools only when a specific question cannot be answered.
2. Every script you add slows the site. After installing anything, re-run PageSpeed Insights.
3. One owner login, with two-factor authentication, for domain registrar, site builder, GA4 and Search Console. Lost access to a domain is the most expensive website problem a small business has (model-knowledge observation).

## How a groomer makes money with this

- Install GA4 and Search Console this week: $0, about an hour, and you will finally see your real conversion rate. Add Clarity only if you will use it monthly. Recording tools draw privacy claims in some states: read [the privacy page](../legal-compliance/website-privacy-cookies-and-session-replay.md) first, load it only after consent, keep it off booking and intake forms, and remove it when you finish.
- Compress every image on the homepage with Squoosh before re-uploading; retest speed.
- Decline overlay widgets and long agency retainers; put that money into one freelancer session to fix the items your audit flagged.
- If you run Google Ads, add call tracking so you can cut keywords that produce clicks but no calls ([`../paid-search/conversion-tracking.md`](../paid-search/conversion-tracking.md)).
