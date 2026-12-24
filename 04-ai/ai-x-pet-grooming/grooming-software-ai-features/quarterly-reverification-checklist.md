---
title: Quarterly re-verification checklist — which pages to re-check, a refresh prompt, and the change log
domain: ai
type: grooming-software-ai-features
angle: quarterly-reverification-checklist
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, vendor-by-vendor-feature-matrix.md, pricing-and-ai-add-on-costs.md, api-zapier-and-reserve-with-google-matrix.md, ai-first-grooming-platforms.md, third-party-ai-agents-and-integrations.md, what-is-missing-product-gaps.md, moego-deep-dive.md, ../ai-booking-and-scheduling/booking-from-google-and-ai-assistants.md, ../ai-receptionist-and-phone/vendor-comparison.md, ../../foundations/limits-and-hallucination.md, ../../tools-landscape/grooming-software.md, ../../cost-and-roi/hidden-costs.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Quarterly re-verification checklist

Everything in this folder is a snapshot dated 24 Dec 2026. In 2026 alone the folder recorded a product going from free to $50 a month, two AI assistants becoming generally available, and a platform shipping two dozen updates in fourteen weeks. A snapshot that old is wrong somewhere within a quarter. This file is the routine for refreshing it: what to re-check, a prompt that makes an AI assistant do most of the reading, and a running log of what changed.

**Who this is for.** An owner who wants to know, four times a year, whether the software they pay for has shipped something worth switching on, raised a price, or been overtaken. It takes 60-90 minutes a quarter with the prompt, less if you only check your own vendor.

## When to run it

- **First week of January, April, July and October.** Avoid December and late spring, when you are too busy to act on what you find.
- **Off-cycle triggers:** your vendor emails about a "new plan" or "pricing update"; a renewal date is 45 days away; a salesperson claims a feature this folder marks waitlist, beta or not found.

## The pages to re-check

Check only your own vendor plus any you are considering, unless you maintain the whole matrix.

| Vendor | Page | What to look for |
|---|---|---|
| MoeGo | [pricing](https://www.moego.pet/pricing), [AI Receptionist page](https://www.moego.pet/ai-landing), [Calling help article](https://help.moego.pet/en/articles/11116721-moego-calling-overview-beta) | Has the AI Receptionist page changed from "Join waitlist" to a price or a plan? Is Calling still beta and Ultimate-only? Plan prices |
| Gingr | [pricing](https://www.gingrapp.com/pricing), [updates page](https://www.gingrapp.com/gingr-software-updates-faq) | Whether natural-language analytics and AI scheduling have moved from "coming" to shipped; add-on prices |
| DaySmart Pet | [pricing](https://www.daysmart.com/pet/pricing/) | Any feature labelled AI inside the Pet product; plan prices |
| Pawfinity | [pricing](https://www.pawfinity.com/pricing) | Whether the marketing module is still free in beta; any AI label |
| Groomer.io | [home page](https://www.groomer.io/) | Whether the $79 "limited time" price has ended ($99 regular); any AI or API mention |
| Groomify | [pricing](https://www.groomify.ai/pricing), [terms](https://www.groomify.ai/terms), [press facts](https://www.groomify.ai/press) | Receptionist tiers; whether "more AI agents coming soon" has changed; terms "last updated" date; export and retention clauses |
| Teddy | [pricing](https://tryteddy.com/pricing), [changelog](https://tryteddy.com/changelog) | Whether the receptionist books directly yet (Dec 2026: texts a link, Plus plan); new entries on export, API, Reserve with Google; whether a terms page and legal entity are now published |
| Talopet | [pricing](https://www.talopet.com/pricing) | AI minutes per plan; whether the overage rate is published |
| Square | [Appointments pricing](https://squareup.com/us/en/appointments/pricing), [AI connection docs](https://developer.squareup.com/docs/mcp) | Squaremates still at no extra cost; whether the AI connection is out of beta |
| Vagaro | [pricing](https://www.vagaro.com/pro/pricing), [Business AI](https://www.vagaro.com/pro/business-ai) | Whether Vera answers phone calls yet; add-on prices (check the page is the US version, not en-ca) |
| Fresha | [AI Concierge](https://www.fresha.com/for-business/features/ai-concierge) | Price per location; AI-assisted campaigns shipped or not |
| Acuity | [pricing](https://acuityscheduling.com/pricing) | Which plan holds the AI Booking Assistant and API |
| Booksy | [AI Receptionist](https://biz.booksy.com/en-us/features/ai-receptionist) | Still beta? Price? |
| GlossGenius | [pricing](https://glossgenius.com/pricing), [Reception](https://glossgenius.com/reception) | Reception price (was $50 with 100 minutes and 200 texts) and whether extra usage is now charged; whether Marketer is still free early access |
| Third-party agents | [AgentZap pricing](https://agentzap.ai/pricing), [Goodcall pricing](https://www.goodcall.com/pricing) | Setup fee, minute or caller allowances, which software is named |
| Google | [Reserve partner list](https://www.google.com/maps/reserve/partners) and your own Business Profile > Booking | Whether your software now appears; whether your Book button or link still works |

Three rules while reading:

1. **Vendor page beats review site.** Directories listed wrong prices for several vendors in this folder. Use them only to find things to check.
2. **A feature counts as shipped only if the page shows how to get it** (a plan, a price, a settings path). "Coming soon", "join the waitlist" and "early access" are not shipped.
3. **Write the date next to every change.** An undated fact cannot be trusted next quarter.

## The refresh prompt

Use an AI assistant with web search switched on (ChatGPT, Claude and Gemini all offer it on paid plans as of late 2026). Paste the current tables from [vendor-by-vendor-feature-matrix.md](vendor-by-vendor-feature-matrix.md), [pricing-and-ai-add-on-costs.md](pricing-and-ai-add-on-costs.md) or [api-zapier-and-reserve-with-google-matrix.md](api-zapier-and-reserve-with-google-matrix.md) where marked.

```
You are helping me re-verify a comparison of pet grooming software. Today is
[DATE]. Below is my current table, last verified on [LAST DATE].

[PASTE TABLE]

For each vendor in this list: [VENDORS, OR "every vendor in the table"]

1. Open the vendor's OWN pricing page, product/AI page, help center and
   changelog. Do not rely on review sites, directories or blog roundups;
   if that is all you can find, say so.
2. For each cell in my table, tell me: UNCHANGED, CHANGED (old value ->
   new value), or COULD NOT VERIFY.
3. For every CHANGED cell give the exact URL you read and the date shown
   on that page, if any. If you could not open a page, say "page did not
   load" and do not guess its contents.
4. Classify each AI feature as one of: shipped (the page shows a plan,
   price or settings path), beta, waitlist, roadmap, partner, or not found.
   "Coming soon" is roadmap, not shipped.
5. List any NEW AI feature, add-on or price that is not in my table.
6. Do not fill a cell from memory or from what similar products do.
   "Not found on the vendor's site" is an acceptable answer.

Output:
A. A change table: vendor | cell | old | new | source URL | page date.
B. A list of cells you could not verify and why.
C. Three sentences: what matters most for a [SALON / MOBILE / HOME-BASED /
   MULTI-LOCATION] groomer currently using [MY SOFTWARE].
```

**Then check the assistant's work.** AI search tools summarise confidently and sometimes describe a page they did not open ([limits and hallucination](../../foundations/limits-and-hallucination.md)). For every CHANGED row that would alter a decision, click the URL and find the number on the page yourself. In the research for this folder, search summaries repeated a claim about a MoeGo assistant named "Marvin" on a $59 plan that appears nowhere on MoeGo's own pages; a human click caught it.

A narrower prompt for the week before a renewal:

```
I pay [VENDOR] $[AMOUNT] per month on the [PLAN] plan for a [BUSINESS TYPE]
with [N] groomers. Open [VENDOR]'s own pricing page and changelog. Tell me:
(1) today's list price for my plan and the plan above and below it,
(2) any AI feature or add-on launched in the last 6 months, with its price,
(3) anything included in my plan that the page says is beta or "coming soon".
Give the URL for each answer. Say "not found" rather than guessing.
```

## Watch list: the cells most likely to change

| Item | Status on 24 Dec 2026 | Why it matters |
|---|---|---|
| MoeGo AI Receptionist | Waitlist, no price | If it ships at a reasonable price it removes the main reason MoeGo users buy third-party agents |
| MoeGo Calling with AI summaries | Closed beta, select Ultimate accounts | First AI notes feature inside a major grooming platform |
| Gingr natural-language analytics | Listed for Q2 2026; live status not confirmed | "Ask your data" inside pet software |
| Booksy AI Receptionist | Beta, on request | Price unknown |
| GlossGenius Marketer | Free early access | Reception went from free to $50; expect the same path |
| Fresha AI-assisted campaigns | Roadmap | |
| Groomify additional AI agents | "Coming soon" on the pricing page | Several matrix cells rest on the vendor's label only |
| Square AI connection (MCP) | Beta | Lets a general assistant read and act on your Square account |
| Pet platforms on Google's Reserve partner list | None found | Decides whether the Book button is native or a plain link |
| Any vendor shipping learned durations, no-show risk scores, or voice groom notes | None found | See [what-is-missing-product-gaps.md](what-is-missing-product-gaps.md) |

## Change log

Add a row whenever a re-check finds a change. Newest first. Entries below are the dated 2026 events already recorded in this folder and its neighbour files.

| Date | Vendor | What changed | Source | Action it suggested |
|---|---|---|---|---|
| 24 Dec 2026 | All | Baseline snapshot of this folder. MoeGo AI Receptionist still a waitlist; MoeGo Calling still closed beta | Vendor pages linked across the folder | — |
| 24 Dec 2026 | Several | Corrections to this folder, not vendor changes: Vagaro US base is $30, not the Canadian $35; MoeGo documents a self-serve client CSV export; Teddy's receptionist texts a link and does not book; DaySmart extra users are $9 each | [pricing](pricing-and-ai-add-on-costs.md), [export](switching-and-data-export.md) | — |
| 16 Dec 2026 | Teddy | Pets can carry saved prices and durations per service and add-on | [changelog](https://tryteddy.com/changelog) | Per-dog durations can be stored; still entered by hand |
| 7 Dec 2026 | Google | Business Profile booking controls split into "Featured book button" and "Links to your online booking tools", with per-provider switches | [PPC Land](https://ppc.land/google-hands-local-businesses-the-off-switch-for-their-booking-partners/), via [booking from Google](../ai-booking-and-scheduling/booking-from-google-and-ai-assistants.md) | Re-check that your button or link is on |
| 3-15 Dec 2026 | MoeGo | Ten changelog entries, mostly boarding, daycare, permissions and team app; none AI | [moego-deep-dive.md](moego-deep-dive.md) | None |
| 1 Dec 2026 | Teddy | Teddy Pay launched (card payments, set up through Stripe) | [changelog](https://tryteddy.com/changelog) | Compare processing rates before switching payments |
| 30 Nov 2026 | GlossGenius | Reception (AI calls and texts) moved from free to $50 a month | [pricing-and-ai-add-on-costs.md](pricing-and-ai-add-on-costs.md) | Budget for other "free early access" AI turning paid |
| 16 Nov 2026 | Google | Ask Maps can look up or phone pet care businesses for open slots | [booking from Google](../ai-booking-and-scheduling/booking-from-google-and-ai-assistants.md) | Give the front desk a script for automated availability calls |
| 12 Nov 2026 | Square | Squaremates generally available to US sellers at no extra cost | [Square press release](https://squareup.com/us/en/press/introducing-squaremates) | Square users: ask it for lapsed clients |
| 8 Nov 2026 | Groomify | Press page (last reviewed this date) states the AI receptionist is powered by AgentZap, built by the same team | [press facts](https://www.groomify.ai/press) | Read both sets of terms |
| 4 Nov 2026 | Groomify | Terms last updated: export in CSV and JSON, 30-day retention after cancellation, 99.9% uptime target that is not a commitment | [terms](https://www.groomify.ai/terms) | Export rights now in writing |
| 26 Oct 2026 | Teddy | Agreements and vaccine uploads added to online booking | [changelog](https://tryteddy.com/changelog) | — |
| 14 Sep 2026 | Teddy | Booking website launched | [changelog](https://tryteddy.com/changelog) | — |
| 24 Aug 2026 | Vagaro | Vera Receptionist released: AI chat and text replies, not voice | [Vagaro](https://www.vagaro.com/pro/updates/vera-receptionist) | — |
| Jun 2026 | Groomify | Trustpilot profile claimed; first reviews dated from about 1 Oct 2026 | [Trustpilot](https://uk.trustpilot.com/review/groomify.ai) | Review record is under three months old |
| Q2 2026 | Gingr | Natural-language AI analytics listed on the updates page with this date; live status not confirmed | [Gingr updates](https://www.gingrapp.com/gingr-software-updates-faq) | Ask your rep for a demo on your own data |
| 2026 | Groomify | Product launched (year only stated) | [press facts](https://www.groomify.ai/press) | — |

Template row to copy:

```
| [DATE] | [VENDOR] | [WHAT CHANGED: old -> new] | [URL] | [WHAT I DID ABOUT IT] |
```

## My own account: four lines to keep current

Fill these in once and update each quarter. They are the answers every other file in this folder asks for.

```
Software and plan: [NAME, PLAN]            Monthly cost: $[  ]  Renewal: [DATE]
Export: [MENU PATH]  Format: [CSV/XLSX/XML/JSON]  Last exported: [DATE]
Google booking: [FEATURED BUTTON / PLAIN LINK / NONE]  Last tested: [DATE]
AI features switched on: [LIST]   Paid AI add-ons: [LIST, $ EACH]
```

## How a groomer makes money with this

1. **Put four 90-minute blocks in the calendar now** (first week of January, April, July, October). The routine only pays if it happens.
2. **Each quarter, switch on one newly shipped feature you already pay for.** Included features are easy to overlook; a rebook-reminder toggle can be worth more than any add-on. Send rebook reminders only to clients who agreed to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name and STOP line). Turn on review requests only if every client gets the same public link whatever they rate; test by rating yourself low.
3. **Catch price changes before renewal.** A $50 a month add-on that used to be free is $600 a year. Run the renewal prompt 45 days ahead and decide on purpose.
4. **Use the watch list to avoid paying twice.** If your platform ships its own receptionist, re-price your third-party agent against it that quarter ([hidden costs](../../cost-and-roi/hidden-costs.md)).
5. **Keep the log.** After a year it shows which vendors ship and which only announce, which is the best predictor of whose roadmap to believe.
