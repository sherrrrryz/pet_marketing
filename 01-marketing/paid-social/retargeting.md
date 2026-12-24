---
title: Retargeting and Warm Audiences
domain: marketing
type: paid-social
angle: retargeting
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [audiences-and-geo-targeting.md, meta-ads-local-setup.md, scripts-and-templates.md, budget-and-testing.md, ../lapsed-customer-reactivation/win-back-sequences.md, ../lapsed-customer-reactivation/lapsed-segmentation.md, ../email-sms-marketing/core-automated-flows.md, ../upsell-cross-sell-average-ticket/frequency-upsell.md, ../retention-loyalty-memberships/membership-design.md, ../legal-compliance/privacy-laws-by-state.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Retargeting

Retargeting shows ads to people who already know you: site visitors, profile engagers, video viewers, form abandoners and your own client list. For a groomer these audiences are tiny, cheap to cover and the most likely to book.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The audiences

| Audience | How it is built | Window to set | Typical size, one shop (unsourced) |
|---|---|---|---|
| Website visitors | Pixel | Up to 180 days ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/website-custom-audiences)) | 300 to 3,000 |
| People who clicked your Book button but did not book | Pixel event on the public page | 30 days | 20 to 200 |
| Instagram and Facebook engagers | Platform | Up to 365 days | 500 to 5,000 |
| Video viewers (50%+ of an ad) | Platform | Up to 365 days per third-party guides | Depends on video spend |
| Lead-form openers who did not submit | Platform | Up to 90 days per third-party guides | 2 to 3 times your lead count |
| Lapsed clients | Customer list upload | Refresh monthly | 15% to 30% of the database |
| Active clients | Customer list upload | Refresh monthly | The database |

Windows not linked to Meta's documentation are from third-party guides and could not be verified against Meta's help center during research.

## Why sizes matter

Platforms need a minimum matched audience to deliver, and very small audiences deliver erratically (platform knowledge; Meta's exact floor was not verified). Practical consequences:

- **Combine** all warm sources into one ad set: site visitors + engagers + video viewers + form openers, with current clients excluded.
- **Use the longest windows.** A 14-day window that suits an online store leaves a groomer with 40 people. Grooming is bought every 4 to 8 weeks, so someone who looked 4 months ago is still a prospect.
- **Budget small.** 2,000 people at a CPM of $15 cost $30 to reach once. $3 to $5 a day covers the pool several times a month.

Budget rule (author's, unsourced): daily retargeting budget ≈ audience size × target frequency of 2 per week × CPM ÷ 1,000 ÷ 7. For 2,000 people at $15 CPM: 2,000 × 2 × 15 ÷ 1,000 ÷ 7 ≈ $8.60 a day as a ceiling; half that is usually plenty.

## Four plays

### 1. Warm prospects: "still looking?"

- Audience: combined warm pool, excluding all clients.
- Creative: proof first (review, star rating, meet the groomer), then availability.
- Offer: the same first-visit offer as cold; no extra discount for hesitating.
- Destination: booking page or instant form.
- Runs: always on at $3 to $5 a day.

### 2. Abandoners: booking page or form started, not finished

- Audience: Book-button clicks without a booking event, form openers, 30 days.
- Creative: remove the likely obstacle. "Not sure what to book? Message us your dog's breed and we will send a price range and a few quick safety questions."
- Destination: message.
- Too small to run alone in most shops; fold into play 1 unless volume is high.

### 3. Lapsed clients: win-back

- Audience: customer list filtered to no visit in 10+ weeks, without pets that have died or are ill, or open complaints (tiers in [../lapsed-customer-reactivation/lapsed-segmentation.md](../lapsed-customer-reactivation/lapsed-segmentation.md)).
- Creative: staff faces, "we miss [your pup]", two named openings, and "We ask about health and bites before we confirm."
- Timing: two weeks, in step with the text and email sequence ([../lapsed-customer-reactivation/win-back-sequences.md](../lapsed-customer-reactivation/win-back-sequences.md)). The ad makes the text feel familiar; the text does the converting (unsourced).
- Reach beyond the inbox: an ad can reach clients who never signed up for texts. Leave out anyone who opted out of ads, texts or email. Rules and a safe routine: [client list rules](audiences-and-geo-targeting.md#client-list-rules).

### 4. Active clients: frequency, membership, add-ons

- Audience: active client list.
- Creative: the membership or 4-to-6-week plan; a seasonal add-on; holiday booking reminder ("December fills by Thanksgiving, book now").
- Cost: $2 to $3 a day reaches a 1,000-client list repeatedly.
- This is retention spend, measured by rebooking rate and membership sign-ups, not by new clients ([../retention-loyalty-memberships/membership-design.md](../retention-loyalty-memberships/membership-design.md), [../upsell-cross-sell-average-ticket/frequency-upsell.md](../upsell-cross-sell-average-ticket/frequency-upsell.md)).

## Exclusions

| Campaign | Exclude |
|---|---|
| Cold | All clients; optionally the warm pool if retargeting runs separately |
| Warm prospects | All clients; people who became leads in the last 14 days (they are in follow-up) |
| Lapsed | Active clients |
| Active clients | Nobody |

Refresh the client list monthly or automate the sync, or new clients keep seeing new-client offers.

## Frequency and tone

- Small pools saturate fast. Cap by budget: if 7-day frequency passes about 6, cut spend or rotate the ad (unsourced threshold).
- Rotate two or three creatives; refresh every 4 to 6 weeks.
- Do not signal surveillance. "We saw you on our booking page" unsettles people; "Openings this week" does the same job.

## Measuring

Warm audiences convert well partly because they were going to book anyway. Platform reports will credit the ad for those bookings.

- Count bookings from the retargeting ad's UTM and form, and treat the result as an upper bound.
- For lapsed lists, hold out a random 20% to 50% from the ad and compare return rates after 30 days. With a few hundred people the result is directional only ([../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md)).
- Keep spend low enough that even a pessimistic reading pays: at $100 a month, two extra bookings that rebook cover it.

## Other platforms

- **TikTok** supports custom audiences from site visitors, engagement and customer files (platform knowledge), but an audience needs 1,000 matched users before it can run ([TikTok help](https://ads.tiktok.com/help/article/custom-audiences), updated November 2025), and an ad group needs over $20 a day ([budget help](https://ads.tiktok.com/help/article/budget?lang=en)). Skip.
- **Nextdoor** small-business ads are geography-based; no retargeting in the simple flow as far as its reviewed help pages show ([CO Consulting](https://christopholivierconsulting.com/nextdoor-ads-cost/)). The separate Ads Manager accepts customer lists, to exclude clients or find similar neighbors ([Nextdoor, 2026](https://business.nextdoor.com/en-us/advertise-with-nam-2026)).
- **Google** remarketing lists and customer match are covered in [../paid-search/](../paid-search/).

## Setup checklist

- [ ] Pixel on public pages only, loading after consent, and kept off booking-form, intake and login pages. Count bookings on a confirmation page that shows no form contents ([why](../legal-compliance/website-privacy-cookies-and-session-replay.md)).
- [ ] Custom audiences created: site 180 days, engagers 365 days, video viewers, form openers.
- [ ] Privacy notice below is live and opt-outs are deleted; then client list uploaded in three segments: active, lapsed, all.
- [ ] One "warm" ad set at $3 to $5 a day with exclusions.
- [ ] Monthly reminder to refresh lists and creative.
- [ ] Privacy notice on the website mentions advertising cookies and list matching.

## How a groomer makes money with this

- Create the audiences today even if you will not advertise for months; they only start filling once created.
- Run the lapsed-client ad for two weeks next to your win-back texts (texts only to clients with written marketing consent; leave everyone who opted out of the ad list too); at about $50 it is the cheapest campaign in this folder.
- Keep an always-on warm ad at $3 a day so that people who checked your site see you again before their next groom is due.
- When the book is full, keep only the active-client ad and use it to sell memberships and pre-book the holidays.
