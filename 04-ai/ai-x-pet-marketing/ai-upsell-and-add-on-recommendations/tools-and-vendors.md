---
title: Tools and vendors for add-on recommendations (as of Dec 2026)
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, playbook.md, checkout-and-booking-upsells.md, membership-and-package-design.md, ../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md, ../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md, ../../tools-landscape/_overview.md, ../../no-code-workflows/_overview.md, ../../build-vs-buy/_overview.md, ../../cost-and-roi/_overview.md, ../../../01-marketing/upsell-cross-sell-average-ticket/tools-and-vendors.md, ../../../03-pet-marketing/add-ons-and-upsells/online-booking-upsells.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Tools and vendors for add-on recommendations

The plain finding first: as of Dec 2026 I could not find a grooming-specific product that documents AI choosing an add-on per pet from breed, coat and history. What exists is (a) grooming software that shows add-ons you configure, by service, at booking or check-in; (b) beauty-industry software with real recommendation engines that groomers do not use; and (c) general AI assistants that can do the matching if you give them an export. A groomer builds this from (a) and (c).

Everything below was read from search results on 24 Dec 2026, not from logged-in product testing. Vendor statements are vendor claims. Authoritative feature and price detail for grooming software lives in [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md); for everything else in [tools-landscape](../../tools-landscape/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Layer 1: delivery (your grooming or booking software)

| Product | Add-ons at online booking | Add-ons later | Memberships / packages | AI picks the add-on per pet? | Source |
|---|---|---|---|---|---|
| MoeGo | Yes; add-ons can be limited to matching services so clients see only relevant ones | Clients can add to an existing appointment through the portal | Packages; memberships documented as Ultimate+ and invitation-only beta (confirm current status) | Not documented. MoeGo's AI receptionist, which its landing page says attaches add-ons, was waitlist-only when a sibling file checked it: see [moego-deep-dive.md](../../ai-x-pet-grooming/grooming-software-ai-features/moego-deep-dive.md) | [MoeGo blog](https://www.moego.pet/blog/upsell-with-add-ons); [changelog](https://www.moego.pet/changelog/moego-for-boarding-daycare-july-2025); [membership help](https://help.moego.pet/en/articles/13526611-membership-overview) |
| Gingr | Yes, in self-service booking | Vendor blog describes offering upsell services at check-in (unverified detail) | Memberships buyable in the pet-parent portal and app (launched 2025); multi-component packages shareable across locations | Not documented | [Gingr](https://www.gingrapp.com/solutions/maximize-revenue); [2025 recap](https://www.gingrapp.com/blog/year-in-review-a-2025-gingr-product-recap-for-pet-care-businesses); [updates FAQ](https://www.gingrapp.com/gingr-software-updates-faq) |
| Square Appointments | Yes since Aug 2026, as item modifiers with price and duration, optional or required | Shown at checkout and in the confirmation | Packages and subscriptions exist in Square (unverified for your plan; check vendor site) | No. Square Assistant handles confirm / reschedule / cancel messages | [Square release notes](https://squareup.com/us/en/release-notes/release-notes-august-13th); [Square help](https://squareup.com/help/us/en/article/8677-set-up-booking-add-ons-for-square-appointments) |
| Pawfinity | Third-party listings say add-ons, packages, gift cards and products can be sold at booking | Not confirmed | Subscription management advertised | Not documented | Directory listings via [Capterra](https://www.capterra.com/pet-grooming-software/) (unverified; check vendor site) |
| DaySmart Pet | Online booking confirmed; add-on step not confirmed in my results | Not confirmed | Not confirmed | Not documented | [Capterra](https://www.capterra.com/pet-grooming-software/) (unverified) |
| RunLoyal | A search excerpt says it shows recommended add-ons during booking and has automated upsells | Not confirmed | Not confirmed | Unclear whether "recommended" means configured or learned (unverified; ask in a demo) | [RunLoyal](https://www.runloyal.com/?p=7949) |
| Groomify, Teddy (AI-first grooming platforms) | Not confirmed | Not confirmed | Not confirmed | Groomify's AI receptionist books appointments and Teddy's texts a booking link; I found nothing saying they recommend add-ons | [Groomify on Capterra](https://www.capterra.com/p/10049563/Groomify/) (site refused our check) |

Prices for these platforms are in [pricing-and-ai-add-on-costs.md](../../ai-x-pet-grooming/grooming-software-ai-features/pricing-and-ai-add-on-costs.md). Third-party review sites disagreed with each other on MoeGo's entry price in my searches, which is a reminder to read the vendor's own page.

### Demo questions that expose the truth

1. "Can add-ons shown at booking differ by breed, weight or coat, or only by service?"
2. "Can an add-on carry its own duration, and does the calendar block it?"
3. "Can a client accept an add-on by replying to a text, and does it land on the ticket automatically?"
4. "Can I report attach rate by add-on and by groomer?"
5. "Can I export invoices with line items to CSV?"
6. "When you say 'recommended add-ons', who decides: my settings or your model? What data does it use?"
7. "Are memberships live on my plan today, and can clients pause or cancel themselves?"

If the answer to question 5 is no, the history rules in this type are out of reach, and that alone is a reason to weigh a switch.

## Layer 2: what real recommendation engines look like (reference only)

Zenoti, built for beauty salons, spas and medspas, markets automated upsells that suggest add-ons based on selected services and guest history ([Zenoti](https://www.zenoti.com/platform/automated-upsells)). Its published numbers: about 25% acceptance of AI-suggested add-ons across 3,500+ locations ([Zenoti blog](https://www.zenoti.com/blog/the-add-on-your-guest-would-have-said-yes-to)), an average of $872 a month per location from online add-ons ([Zenoti](https://www.zenoti.com/thecheckin/salon-upselling-strategies)), and a customer case where 30% of guests book add-ons ([Zenoti case study](https://www.zenoti.com/blog/edgeless-beauty-group-drives-add-ons-with-zenoti)). All are vendor-reported with no method given. Booksy added add-ons to its consumer app in 2022 ([Salon Today](https://www.salontoday.com/1082194/booksy-introduces-new-add-ons-feature-to-their-app)).

Why this matters to a groomer: it shows the ceiling for automated add-on offers in a neighbouring trade, and it shows what to ask grooming vendors for. It is not a reason to run a dog salon on spa software.

## Layer 3: the brain (general AI assistants)

| Tool | Price (as of late 2026) | Use here |
|---|---|---|
| ChatGPT Plus | $20 a month | Coat tagging, applying rules to a CSV, writing texts, membership math with data-analysis mode |
| Claude Pro | $20 a month, about $17 on annual billing | Same; strong at following long rule tables and keeping a voice |
| Google AI Pro (Gemini) | $19.99 a month | Same; convenient if your export lives in Google Sheets |

Prices from [general-assistants.md](../../tools-landscape/general-assistants.md), read on vendor pages, and [Notebookcheck](https://www.notebookcheck.net/ChatGPT-vs-Gemini-What-AI-subscriptions-cost-now.1439605.0.html); confirm on each vendor's page. One subscription is enough. Free tiers work for writing templates but hit limits on file uploads (unverified; limits change often). For client data, use a setting or plan that does not train on your uploads; see [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

A spreadsheet (Google Sheets or Excel) holds the menu, the coat tags, the declined-twice list and the tallies. That is the whole "database".

## Layer 4: glue (optional)

| Tool | Entry price | Use |
|---|---|---|
| Zapier | Professional about $19.99 a month billed annually, about $29.99 monthly, 750 tasks ([Zapier blog](https://zapier.com/blog/zapier-pricing/); third-party figures for the monthly price) | New-appointment trigger, AI step to pick and draft the offer, draft into a sheet or text tool for approval |
| Make | Core $11 a month for 10,000 credits, probably the annual rate (about $16 month to month, my calculation) ([Make pricing](https://www.make.com/pricing)) | Same, cheaper at volume, steeper to learn |

Whether your grooming software exposes appointments to Zapier or Make is the deciding question; many do not, or only on top plans (check the vendor). Without that, the weekly manual export in [playbook.md](playbook.md) is the realistic route. Recipes: [no-code-workflows](../../no-code-workflows/_overview.md).

## Monthly cost by setup

| Setup | Who it suits | Added monthly cost | Labor |
|---|---|---|---|
| Manual: existing software + one AI subscription + a spreadsheet | Home-based, solo mobile, most single salons | About $20 | 30-45 minutes a week |
| Semi-automated: add Zapier or Make with human approval | Salon with 400+ appointments a month and software that integrates | About $31-$50 | 10-15 minutes a week |
| Platform feature (if your vendor ships real per-pet recommendations) | Multi-location | Whatever the plan tier costs | Low, but verify what the feature actually does |
| Custom build on an API | Franchise or 5+ locations with a developer | Hundreds to low thousands a month all-in (unsourced estimate) | See [build-vs-buy](../../build-vs-buy/_overview.md) |

Payback check for the manual setup: at an average $13 add-on, two extra add-ons a month cover the $20 subscription. The real cost is the owner's 30 minutes a week.

## What not to buy

- A separate "AI upsell" app that does not write accepted add-ons back to your grooming software. Double entry kills it within a month.
- Any tool that sends offers without showing you the message and the reason first.
- Spa or salon software for its recommendation engine. It lacks pet profiles, vaccination tracking and multi-pet households.
- A platform switch for add-on features alone. Switching costs weeks; see [switching-and-data-export.md](../../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md).

## How a groomer makes money with this

- Check what you already pay for. Service-linked add-ons with durations at online booking are in most platforms above and are often switched off or unconfigured.
- Ask your vendor the seven demo questions by email. The answers tell you which rules you can run.
- Spend $20 a month on one AI assistant and nothing else until the manual loop has run for a month and shown a lift.
- Add automation only if your software integrates and you pass 400 appointments a month.
- Re-check this page's "not documented" cells every six months. This is the feature grooming platforms are most likely to ship next, and when one does, the rule table you built is what you will load into it.
