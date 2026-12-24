---
title: Meta Ads Local Setup, Setting by Setting
domain: marketing
type: paid-social
angle: meta-ads-local-setup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [playbook.md, audiences-and-geo-targeting.md, lead-forms-vs-booking.md, creative.md, budget-and-testing.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../marketing-analytics-attribution/utm-conventions.md, ../paid-search/google-ads-account-structure.md, ../../03-pet-marketing/paid-ads-for-groomers/meta-ads.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Meta Ads Local Setup

A build sheet for Facebook and Instagram ads for one location. Meta renames and moves settings often; labels below describe the interface as generally known in late 2026 and are from platform knowledge unless a source is linked. Meta's help center pages load only a title for automated readers. The six objectives, and the lead options (instant form, Messenger, Instagram, calls, website), were checked against Meta's help extracts and [API reference](https://developers.facebook.com/docs/graph-api/reference/adcampaigngroup/) on December 24, 2026. Other labels were not, so confirm them on screen.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Part 1: accounts (once)

| Step | Detail |
|---|---|
| Facebook Page | Business category "Pet groomer", address or service area, hours, phone, booking link |
| Instagram professional account | Linked to the Page |
| Business portfolio (Meta Business Suite / Business Manager) | Created under the owner's personal login; the owner is admin |
| Ad account | Inside the portfolio; time zone and currency set correctly (cannot be changed later without a new account) |
| Payment method | Business card; set an account spending limit as a safety cap |
| People | Add staff or agency as partners with task-level access; never share a login |
| Security | Two-factor authentication on every admin |
| Pixel / dataset | Created in Events Manager and installed on the website ([tracking-stack-setup.md](../marketing-analytics-attribution/tracking-stack-setup.md)) |
| Customer list | Uploaded as a custom audience for exclusion and reactivation, without anyone who opted out ([rules](audiences-and-geo-targeting.md#client-list-rules)) |

## Part 2: campaign level

| Setting | Choose | Why |
|---|---|---|
| Buying type | Auction | Standard |
| Objective | Leads | Finds people likely to submit, call or message |
| Special ad category | None for client acquisition. **Employment** for any hiring ad | Meta's special categories are housing, employment, financial products and services, and social issues, elections or politics, with restricted targeting ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/special-ad-category)). Grooming services are not one of them |
| Campaign budget (Advantage+ campaign budget) | Off when there is one ad set; set budget at the ad set | Same effect, simpler |
| A/B test toggle | Off | Budgets are too small ([budget-and-testing.md](budget-and-testing.md)) |
| Name | `YYYY-MM_LEADS_cold_5mi` | Readable later |

## Part 3: ad set level

| Setting | Choose | Notes |
|---|---|---|
| Conversion location | Instant forms; or Messenger/Instagram; or Calls; or Website | Decision guide: [lead-forms-vs-booking.md](lead-forms-vs-booking.md) |
| Performance goal | Maximize number of leads (or conversion leads once CRM feedback is connected) | Start simple |
| Cost per result goal | Leave empty | Caps choke delivery at small budgets |
| Budget | Daily, $15 to $25 to start; lifetime for a [first capped test](first-small-test.md) | Meta may spend at least 25% above the daily amount on a given day (some guides say up to [75%](benchmarks.md)) and balances across the week ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md)) |
| Schedule | Start date; no end date, or an end date for a promotion | Ad scheduling by hour requires a lifetime budget (platform knowledge); usually unnecessary |
| Location | Drop a pin on the shop, set a radius, or enter ZIPs | Only "living in or recently in" is available; residents-only was removed in 2023 ([Jon Loomer](https://www.jonloomer.com/big-change-to-meta-ads-location-targeting/)). Sizing in [audiences-and-geo-targeting.md](audiences-and-geo-targeting.md) |
| Age | Minimum 25 (or 18), maximum 65+ | Age minimum and location remain hard limits even with automated audiences |
| Custom audience exclusions | Exclude the current-client list | Keeps the offer away from regulars |
| Advantage+ audience | On, with location and age as controls; add 2 or 3 suggestions (dog owners, pet grooming interests) | Interests act as hints, not limits. In a small radius the audience is already narrow |
| Languages | Leave blank unless you serve a specific language community | n/a |
| Placements | Advantage+ placements (automatic) | Lets the system find the cheapest inventory; supply both 4:5 and 9:16 creative |
| Attribution setting | Default | Reporting detail in [metrics.md](metrics.md) |

## Part 4: ad level

| Setting | Choose |
|---|---|
| Identity | Your Page and Instagram account |
| Format | Single image or video. One ad per concept; 4 to 6 ads total |
| Media | Upload vertical 9:16 for Stories and Reels and 4:5 for feeds; check each placement preview. Recommended pixel sizes differ between third-party guides ([Hootsuite](https://blog.hootsuite.com/facebook-ad-sizes/) lists 1080 × 1350 for 4:5 and 1080 × 1920 for 9:16), so rely on the preview |
| Primary text, headline | From [scripts-and-templates.md](scripts-and-templates.md); put the location and the hook in the first line |
| Call to action | Book now, Sign up, Get quote, Send message or Call now |
| Advantage+ creative enhancements | Review each toggle; turn off anything that alters photos of dogs or adds music you have not approved |
| Instant form | Build per [lead-forms-vs-booking.md](lead-forms-vs-booking.md) |
| Website URL (if used) | With UTM parameters ([utm-conventions.md](../marketing-analytics-attribution/utm-conventions.md)) |
| Tracking | Website events on, dataset selected |

## Part 5: before pressing Publish

- [ ] Estimated audience size shown is in the tens of thousands, not hundreds or millions.
- [ ] Client list excluded.
- [ ] Test lead submitted through Meta's lead ads testing tool and received on your phone.
- [ ] Every placement preview readable with sound off; no text hidden under buttons.
- [ ] Offer terms stated (new clients, expiry).
- [ ] Owner consent on file for every dog shown, and before photos pass the [image rules](creative.md#before-and-after-pet-images).
- [ ] Account spending limit set.
- [ ] Phone notifications on for leads and comments.

## Part 6: after launch

- Review takes minutes to a day (platform knowledge). A rejection names the policy; edit and resubmit, or request review.
- "Learning" or "Learning limited" in the delivery column is expected at local volumes ([budget-and-testing.md](budget-and-testing.md)).
- In the first week, use the breakdown by region or DMA and by placement to confirm delivery is inside your area. Location leakage has several causes and has been documented by practitioners ([Jon Loomer](https://www.jonloomer.com/meta-ads-reach-people-outside-of-the-targeted-location/)).
- Do not edit for seven days unless something is broken.

## Variations

| Need | Change |
|---|---|
| Mobile route zone | ZIP list for location; ZIP question in the form |
| Retargeting | Second ad set, custom audiences only, $3 to $5 a day ([retargeting.md](retargeting.md)) |
| Lapsed clients | Ad set targeting the lapsed customer list, 14-day run |
| Hiring | Separate campaign, Employment category declared, Leads objective |
| Several locations | One ad set per location only if each can afford it ([by-business-type.md](by-business-type.md)) |
| Awareness before opening | Awareness or video-views campaign to build a video-viewer audience ([by-stage.md](by-stage.md)) |

## How a groomer makes money with this

- Build in Ads Manager, not with the boost button; the Leads objective and the client-list exclusion are the two settings that most affect cost per booking.
- Keep the structure to one campaign, one ad set, 4 to 6 ads so the daily budget is not divided.
- Send a test lead before launch and time the reply; a broken notification wastes the first week's spend.
- Set an account spending limit so a typo cannot cost more than you planned.
