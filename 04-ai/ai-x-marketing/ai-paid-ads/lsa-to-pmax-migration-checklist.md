---
title: LSA to Pay-Per-Lead Performance Max — Dated Tracker and Migration Checklist for Groomers
domain: ai
type: ai-paid-ads
angle: lsa-to-pmax-migration-checklist
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, local-services-ads-and-ai.md, reserve-with-google-and-booking-partners.md, conversion-tracking-for-ai-bidding.md, budget-and-bidding-guardrails.md, mistakes-and-failure-modes.md, ad-account-audit-prompts.md, ../ai-review-management/, ../../ai-x-pet-grooming/ai-receptionist-and-phone/, ../../../01-marketing/paid-search/local-services-ads.md, ../../../03-pet-marketing/paid-ads-for-groomers/google-local-services-ads.md, ../../../01-marketing/local-seo-google-business-profile/_overview.md, ../../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# LSA to pay-per-lead Performance Max: tracker and checklist

Google is moving Local Services Ads (LSA) accounts into Google Ads as "Performance Max campaigns with pay-per-lead goals". What the product is and how leads are charged is in [local-services-ads-and-ai.md](local-services-ads-and-ai.md). This file is the working document: where the rollout stands, and what a groomer does before, during and after their account moves.

Everything marked "Google" below was read directly on Google's help pages on December 24, 2026. Those pages carry no last-updated date, so re-check them when your own notice arrives.

## Dated tracker

| Date | What happened or is scheduled | Source | Status for a groomer |
|---|---|---|---|
| 2023 | Pet care categories added to LSA in the US | [Google blog](https://blog.google/outreach-initiatives/small-business/local-services-ads-expands/) | Pet grooming, boarding, training and adoption are on the US category list ([Google](https://support.google.com/localservices/answer/6224841?hl=en&co=GENIE.CountryCode%3DUS)) |
| August 2026 | Phase 1: "select" US home and storefront service advertisers | [Google transition page](https://support.google.com/google-ads/answer/17213585) | The supported-verticals page lists Pet Care (Animal Shelter, Pet Adoption, Pet Boarding, Pet Grooming, Pet Trainer) under Phase 1 ([Google](https://support.google.com/google-ads/answer/17326460)). The transition page's Phase 1 examples are all home services and do not mention pets. Storefront salons could be moved from this point; not every one was |
| October 2026 | Booking leads become an optional lead type in pay-per-lead campaigns | [Google](https://support.google.com/google-ads/answer/17325249) | Needs an active booking integration, US and Canada ([Google](https://support.google.com/google-ads/answer/18550592)). See [reserve-with-google-and-booking-partners.md](reserve-with-google-and-booking-partners.md) |
| Late 2026 | Phase 2: service-area businesses without storefronts, professional services, accounts with custom bidding or booking configurations | Google transition and verticals pages | This is where mobile and home-based groomers with a hidden address fit, and any salon that had a manual max-per-lead bid or a booking setup. Whether these migrations had begun by Dec 24, 2026 could not be confirmed |
| 2027 | Phase 3: non-US accounts and all remaining categories, including healthcare and advanced-verification categories | Google verticals page | Canadian groomers: the Canadian LSA category list read on Dec 24, 2026 showed no pet categories, so this mostly does not apply |
| Per account | Email to the account administrator 14 days before, reminder 7 days before, banner in the LSA dashboard, email after completion | Google transition page | The only reliable signal of your own date |

**How to read the conflict between the two Google pages.** Pet grooming is a supported vertical from Phase 1. Supported does not mean scheduled. Google picks accounts, not categories, and tells each one two weeks ahead. Plan as if your notice could arrive any week.

**How to tell whether you have already moved.** Sign in at ads.google.com with the same Google login you use for LSA. If you see a campaign of type Performance Max with a pay-per-lead goal and your leads under Goals > Conversions > Leads, you have moved. If the LSA dashboard still opens normally with no banner, you have not.

## What you lose, keep and gain

| Lose | Keep | Gain |
|---|---|---|
| Manual max cost per lead | Pay per valid lead | One login with your Search campaigns |
| Manual lead disputes | Search and Maps placements only | Leads visible beside other conversions |
| Impression, click and ad-level performance history | Lead history, including messages and call recordings | Automatic 30-day quality review and credits |
| BBB callout | Google Verified badge and verification status | Optional booking lead type |
| Weekly budget (becomes weekly ÷ 7 as a daily average) | Service types, areas, hours (re-check them) | Campaign-level Target CPA, if you ever reach 15+ leads a month |

All rows from [Google's transition page](https://support.google.com/google-ads/answer/17213585) and [how leads work](https://support.google.com/google-ads/answer/18550592).

## Before: do these now, notice or no notice

Time needed: about 90 minutes.

1. **Confirm who gets the email.** In the LSA dashboard, check which user is the account administrator and that the address is one you read. If a former employee or an agency set up the account, fix that first.
2. **Save your history.** Google says past performance reports do not carry over. Download reports from the redirection page when it appears. Today, screenshot or export the last 12 months, month by month: spend, leads, charged leads, cost per lead, lead type split (calls, messages, bookings).
3. **Write down current settings** in one note:
   - Weekly budget, and that number divided by 7.
   - Bidding mode and, if set, your max per lead.
   - Every service type ticked.
   - Every ZIP code or city in the service area.
   - Ad schedule and business hours.
   - The phone number leads ring to.
   - Which lead types are on.
   - All callouts and whether one is the BBB callout.
4. **Clean the Google Business Profile.** Name, address and hours will sync one way from the profile and cannot be edited in Google Ads. Fix them now: primary category "Pet groomer", exact legal or trading name (no keywords stuffed in), hours that match when the phone is answered. Do not plan a name or address change near your date: Google says a significant change triggers a 24 to 48 hour verification review during which the campaign may pause.
5. **Record your real numbers.** From your appointment book, not the dashboard: of the last 20 LSA leads, how many booked, and how many showed. That is the baseline you will compare against in January or February.
6. **Fix missed calls before the rules get stricter in practice.** After migration there is no dispute button. A missed call in business hours where the caller waits more than 20 seconds is charged, and that includes sitting through a voicemail greeting. Options: narrow the ad schedule to answered hours, forward to a second phone, or add an AI receptionist that says it is an AI and that the call is recorded, sends hurt or unwell pets to a vet, and asks the safety questions before any time ([../../ai-x-pet-grooming/ai-receptionist-and-phone/](../../ai-x-pet-grooming/ai-receptionist-and-phone/)).
7. **Decide on booking leads.** If your software is on Google's partner list, decide whether you want strangers booking a first groom without a conversation. See the trade-offs in [reserve-with-google-and-booking-partners.md](reserve-with-google-and-booking-partners.md).
8. **Pick six callouts** to replace the BBB callout and anything weak. For grooming: Certified groomer, Fear-free handling, Cat grooming, Online booking, Open Saturdays, Locally owned. Use only ones that are true.

## During: the 14 days after the notice, and the first 14 days after the move

- Do not change budget, service types or areas in the two weeks before the date. You want the before and after to be comparable.
- On the day the "completed" email arrives, sign in to Google Ads and run the "after" list below the same day.
- Google says to allow up to two weeks for the migration to complete and performance to stabilize. During those two weeks, look daily but change nothing except errors.
- Keep the phone covered more carefully than usual. Volume can swing, and the first weeks set the lead-quality picture the system learns from.
- If something is wrong that you cannot fix (wrong profile linked, campaign paused, leads not arriving), call Google's migration line: +1-844-205-0011, Monday to Friday, 9:00 AM to 8:00 PM Eastern (Google transition page).

## After: same-day verification list

| Check | Where in Google Ads | Correct value |
|---|---|---|
| Budget | Campaigns > Settings | Daily average = your old weekly ÷ 7. Monthly spend will not exceed daily × 30.4 |
| Bidding | Campaigns > Settings | Maximize Conversions, no Target CPA (unless you get more than 15 leads a month and cost is too high, per [Google](https://support.google.com/google-ads/answer/17326561)) |
| Service types | Campaign settings | Exactly the list from your note. Untick anything added |
| Service area | Campaign settings | Your ZIP list. Nothing more than you will drive to |
| Ad schedule | Campaign settings | Answered hours |
| Lead phone number | Campaign settings | The line that is answered. This one is editable in Google Ads |
| Lead types | Goals / campaign settings | Calls (required). Messages and bookings only if you chose them |
| Lead emails | Notification settings | At least one current user opted in |
| Callouts | Assets | Six structured callouts, no BBB |
| Automated assets | Assets / campaign settings | If a website URL is attached, AI-generated callouts are on by default. Turn off "Asset optimization" if you do not want them, or read what was generated |
| Direct Business Search | Profile and Budget | Off, unless you deliberately want to pay for brand-name searches |
| Billing | Billing > Summary | One payment method; any LSA credit balance shown |

Then, weekly for the first month: open Goals > Conversions > Leads, check the Charge Status column (Charged, Not charged, In review, Credited), and rate each lead in the feedback survey. The rating is not an appeal, but Google says it feeds the quality models.

## A prompt to compare before and after

Use this 30 days after the move, with your saved history and the new lead export.

```
You are helping a pet grooming business compare Google Local Services Ads
results before and after the account moved into Google Ads as a pay-per-lead
Performance Max campaign.

BEFORE (last 3 full months in LSA): [PASTE MONTHLY SPEND, LEADS, CHARGED LEADS, COST PER LEAD, CALL/MESSAGE SPLIT]
AFTER (first 30 days in Google Ads): [PASTE LEADS EXPORT WITH DATE, LEAD TYPE, CHARGE STATUS, COST]
MY BOOKING LOG: [PASTE FOR EACH LEAD: BOOKED Y/N, SHOWED Y/N, FIRST TICKET $]
SETTINGS BEFORE: [PASTE NOTE]
SETTINGS AFTER: [PASTE NOTE]

Do the following:
1. Table: leads, charged leads, cost per charged lead, cost per booked new
   client, before vs after. Use my booking log, not Google's lead count.
2. List every setting that differs between before and after.
3. Count missed-call charges and credited leads after the move.
4. Say whether the change in cost per booked client is larger than normal
   month-to-month variation at this lead volume. If the sample is under 20
   leads, say clearly that it is too small to conclude anything.
5. Give at most three actions, each tied to a specific number above.
Do not recommend a Target CPA if I have 15 or fewer leads a month.
```

## Worked example: what a quiet mistake costs

A two-groomer salon spent $140 a week in LSA with a manual $22 max per lead. After migration the budget shows as $20 a day and bidding is Maximize Conversions with no cap.

- Budget ceiling is unchanged: $20 × 30.4 = $608 a month, against about $607 before.
- Cost per lead is now set by the system. Say it rises from $21 to $27 (illustrative; unsourced estimate). The same $608 buys about 22 leads instead of 29.
- At a 50% booking rate (unsourced estimate) that is 11 new clients instead of 14 or 15, and cost per new client goes from about $42 to $55.
- At an $80 ticket the salon keeps about $34 a groom after commission, supplies and card fee. At about 4 visits a year, a new client who stays is worth roughly $136 in the first year, still more than twice $55, so this is not a reason to quit. It is a reason to (a) trim service types and ZIPs to the ones that book, (b) stop paying for missed calls, and (c) keep the budget flat until 30 days of data exist.

The expensive version of this story is different: the salon does not notice the move, the old cell number of a former manager is still the lead phone, and three weeks of calls at $25 each ring out. Eight missed leads a week is $200 a week for nothing.

## How a groomer makes money with this

- Spend 90 minutes on the "before" list this week. It protects 12 months of history you cannot get back and removes the most common post-move failure, which is leads going to the wrong phone or inbox.
- After the move, your only levers are budget, service types, service area, schedule and how fast you answer. Use them: untick low-value services, cut ZIPs that never book.
- Treat missed calls as the main cost control. With disputes gone, each one is paid for.
- Compare on cost per booked new client from your own book, 30 days before against 30 days after, and change nothing in the first two weeks.
- Mobile and home-based groomers: assume your date is still ahead. Do the "before" list now and you lose nothing when the email arrives.
