---
title: Worked 90-Day Plan — Taking a Salon from 40 to 150 Google Reviews
domain: ai
type: ai-review-management
angle: worked-90-day-plan
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, review-request-automation.md, review-gating-audit-of-grooming-software.md, review-request-text-compliance.md, response-prompts-by-scenario.md, negative-review-handling.md, review-mining-for-insights.md, reviews-as-ai-search-input.md, numbers-and-benchmarks.md, mistakes-metrics-and-revenue-impact.md, ftc-safe-practices.md, by-business-type.md, ../ai-search-and-aeo/tracking-ai-visibility.md, ../../adoption-roadmap/, ../../no-code-workflows/review-request-and-reply.md, ../../../01-marketing/reviews-reputation/playbook.md, ../../../01-marketing/reviews-reputation/review-request-system.md, ../../../01-marketing/reviews-reputation/scripts-and-templates.md, ../../../03-pet-marketing/reviews-and-reputation/review-request-system.md, ../../../03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Worked 90-Day Plan — From 40 to 150 Google Reviews

A week-by-week plan for one example salon, with the scripts, the arithmetic behind every expected number, and the tracking sheet. The numbers are planning estimates built on a vendor-reported conversion range, not guarantees. Your own rate after four weeks replaces them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The example salon and the assumptions

| Item | Value | Basis |
|---|---|---|
| Groomers | 5 | Example |
| Grooms per week | 120 | Example |
| Active clients | about 800 (visit every 6-7 weeks) | Example |
| Starting Google reviews | 40, rating 4.6 | Example |
| Clients with a mobile number and text consent | 85% | Unsourced estimate; count yours |
| Text request to posted review, including one reminder | 16% | Middle of the 10-25% planning range in [numbers-and-benchmarks.md](numbers-and-benchmarks.md) (vendor data, grade C) |
| Printed card plus email, clients with no text consent | 5% | Unsourced estimate |
| One-time email to clients not seen during the 90 days | 4% | Middle of the 2-8% email range, same source |
| Average ticket; visits per year | $75; 7 | Folder-wide assumption |

**The arithmetic.**

- Week 1 is setup. Requests run weeks 2-13, twelve weeks: 12 x 120 = 1,440 appointments. Most clients come twice in that time, so about 700 different clients walk through the door (assumption).
- 85% have text consent: 595. Remove about 35 who already reviewed you: **560 text requests**, one per client, at their first visit in the window. 560 x 16% = **90 reviews**.
- The other 105 get a printed card at pickup and an email: 105 x 5% = **5 reviews**.
- One email to 400 clients on your list who did not visit in the window: 400 x 4% = **16 reviews**.
- Total new: 90 + 5 + 16 = **111**. 40 + 111 = **151**.

**If your salon is smaller or your rate is different.** Ending review count from a start of 40, same method:

| Grooms per week | 10% text rate | 16% text rate | 22% text rate |
|---|---|---|---|
| 60 (about 400 active clients) | 77 | 93 | 109 |
| 90 (about 600) | 97 | 122 | 146 |
| 120 (about 800) | 117 | 151 | 184 |

A two-groomer salon will not reach 150 in 90 days by honest means; it will reach about 90-110 and get to 150 in roughly eight to ten months as new clients arrive and non-reviewers are asked once more at six months. That is fine. Do not make up the gap with incentives, family reviews or bought reviews; all three risk the whole profile (see [ftc-safe-practices.md](ftc-safe-practices.md)).

**The shape of the curve.** Reviews arrive fastest in weeks 2-7, while every client is being asked for the first time, then drop to a trickle once the whole base has been asked. That drop is expected, not a failure.

## Rules for the whole 90 days

All from Google's Maps policy and the FTC rule, both re-read 2026-12-24 (see [platform-ai-features.md](platform-ai-features.md) and [ftc-safe-practices.md](ftc-safe-practices.md)):

1. Every client gets the same request and the same public link. No rating step first. Do not build a list of clients to skip because they seemed unhappy.
2. Nothing of value for a review.
3. No suggested wording, names or keywords.
4. No staff quotas or contests for review counts. Measure whether the system sent the request, not how many reviews each groomer "got".
5. No pressure at the desk. Hand over the card; do not wait while they type.
6. No reviews from staff, family or friends.
7. Google only in the request. No Yelp link.
8. Text only clients with a consent record; every text ends with an opt-out (see [review-request-text-compliance.md](review-request-text-compliance.md)).

Suppressing a request for a non-sentiment reason is fine: the client already reviewed you, has opted out, or the pet has died. After an injury or complaint, pause the request until the owner has called, then send the same one; do not drop it.

## Week by week

| Week | Do this | AI's job | Expected new reviews | Running total |
|---|---|---|---|---|
| 1 | Setup (checklist below). Record baseline. No automated sends yet | Draft messages, card text, review policy | 0 | 40 |
| 2 | Automation live Monday. Card handed at every pickup. Reply to all 40 old reviews that have no reply | Reply drafts | 13 | 53 |
| 3 | Check delivery and opt-outs. First reply session rhythm: Tuesday and Friday | Reply drafts | 14 | 67 |
| 4 | First rate check: reviews / requests. If under 10%, fix timing, link or delivery before anything else | Rewrite message if needed | 13 | 80 |
| 5 | Email batch 1 of 4 to clients not seen recently (100 emails) | Draft email | 18 | 98 |
| 6 | Email batch 2. Mid-point staff huddle: read three good reviews aloud | Reply drafts | 17 | 115 |
| 7 | Email batch 3. Add QR code to window, van or invoice footer | Reply drafts | 18 | 133 |
| 8 | Email batch 4. First cycle complete: most active clients have now been asked once | Reply drafts | 6 | 139 |
| 9 | First review-mining pass on the new reviews; pick one fix | Mining prompt | 3 | 142 |
| 10 | Implement the fix. Add three permissioned quotes to the website | Draft web copy | 2 | 144 |
| 11 | Check what Gemini and ChatGPT say about the salon | Tracking prompts | 3 | 147 |
| 12 | Audit: any client asked twice? any STOP ignored? any review missing a reply? | Checklist | 2 | 149 |
| 13 | Day-90 review. Set the steady-state routine | Summary of the sheet | 2 | 151 |

Weekly detail for the text channel: about 80 first-time requests a week in weeks 2-7 (80 x 16% = 13), about 13 a week in weeks 8-13 (2 a week). Email batches add 4 each in weeks 5-8. Cards add about one every other week.

### Week 1 setup checklist (about 4 hours)

1. Get the review link and QR code: Business Profile > Read reviews > Get more reviews ([Google Help](https://support.google.com/business/answer/16816815?hl=en)).
2. Open your grooming software's review feature and run the gating test in [review-gating-audit-of-grooming-software.md](review-gating-audit-of-grooming-software.md). If it gates and cannot be changed, use a plain post-appointment text with the link instead.
3. Set the trigger: 1-2 hours after checkout, between 10 am and 7 pm, Monday to Saturday (later pickups go out on the next sending day). One reminder at 3 days if the link was not clicked, or if your tool cannot tell, one reminder to everyone; never to anyone who has opted out or complained since. No third message.
4. Confirm 10DLC registration and STOP handling with the vendor.
5. Add the consent line to the intake form.
6. Export the client list. Mark: has text consent; opted out of texts or email; already reviewed (match names on your Google profile as best you can); deceased pet; last visit date.
7. Print 200 cards (about $25-$40 at a local printer, unsourced estimate) with the QR code.
8. Set up a saved AI project with your business facts and the master reply prompt from [response-prompts-by-scenario.md](response-prompts-by-scenario.md).
9. Generate and sign the one-page review policy from [ftc-safe-practices.md](ftc-safe-practices.md). Hold a 15-minute staff meeting on the eight rules above.
10. Create the tracking sheet (columns below) and enter the baseline: 40 reviews, 4.6, reviews in the last 90 days, new clients last month and how many said "Google".

## Scripts

**Pickup, spoken (every client, about 8 seconds; if they have not agreed to texts, say "there's a link on this card" instead):**

```
"Here's [PET NAME]'s report card. We'll text you a link later today in case you'd like to leave an honest review. It really helps other pet owners find us."
```

**Text, 1-2 hours after checkout:**

```
[BUSINESS]: Thanks for bringing [PET NAME] in today, [CLIENT FIRST NAME]. If you have a minute, an honest Google review helps other pet owners find us: [GOOGLE REVIEW LINK]. Anything we should fix? Reply here. Reply STOP to opt out.
```

**Reminder, day 3, once:**

```
[BUSINESS]: Hi [CLIENT FIRST NAME], one quick nudge in case you meant to: [GOOGLE REVIEW LINK]. No worries if not, and we won't ask again. Reply STOP to opt out.
```

**Card text (for every pickup; the main ask for clients without text consent):**

```
How did we do with [blank line for pet name]?
An honest Google review helps other pet owners choose a groomer.
[QR CODE]
Something not right? Call or text [OWNER FIRST NAME] directly: [PHONE]
```

**Email to clients not seen in the 90-day window (send to all of them, in four weekly batches):**

```
Subject: A small favor from [BUSINESS]

Hi [CLIENT FIRST NAME],

We're asking everyone who has brought a pet to [BUSINESS] for an honest Google review. It takes about a minute and helps other pet owners decide: [GOOGLE REVIEW LINK]

If something about your last visit wasn't right, reply to this email. It comes straight to me.

[OWNER NAME]
[BUSINESS], [STREET ADDRESS]
Unsubscribe: [LINK]
```

Send this to the whole not-seen-recently list, not a hand-picked part of it. Leave out only people who unsubscribed, have already reviewed you or whose pet has died, and in Canada anyone without email consent. Some of those clients left for a reason and may say so. That is the cost of asking honestly, and the private-reply line catches some of it. Batching by alphabet keeps the review flow from arriving in one lump; a sudden pile of reviews is widely believed among local SEO practitioners to trip Google's filters (unsourced; not documented by Google).

**Prompt to tailor all of the above to your voice:**

```
Rewrite these four review-request messages for [BUSINESS], a pet grooming salon in [CITY]. Our tone is [e.g. warm, a bit playful, never pushy]. Keep every rule: same message for all clients, the word "honest", no star rating, no reward, no suggested wording, public link present, private-reply option present, "Reply STOP to opt out" at the end of each text, texts under 320 characters. Keep the [BRACKET] placeholders.
[PASTE THE FOUR MESSAGES]
```

## Replying during the 90 days

- Two sessions a week, about 20 minutes each at peak (13-18 new reviews a week).
- Paste each review into the saved project, edit the draft, post. Vary the wording; name the breed or service only if the reviewer did (see [reviews-as-ai-search-input.md](reviews-as-ai-search-input.md)).
- Any review of 3 stars or below, or any mention of injury: owner only, same day, using [negative-review-handling.md](negative-review-handling.md). Expect a few. At an honest 4.6 average, 111 new reviews will include some 3s and a 1 or two (illustration, not a forecast).
- Private replies to the text ("he came home itchy") get a phone call the same day. If the pet may be hurt or unwell, reply at once: "Please call your vet now, don't wait for our call." Log them.

## Tracking sheet

**Tab 1, request log (one row per request; export from your software if it has the data):**

| Column | Notes |
|---|---|
| Date sent | |
| Client ID | Not the full name if the sheet is shared |
| Pet | |
| Groomer | For coaching, never for quotas |
| Channel | Text / email / card only |
| Delivered? | From the tool's delivery report |
| Reminder sent? | Y / N |
| Opted out? | Y / N; date |
| Private reply received? | Y / N; one-line summary |
| Follow-up call made? | Y / N; outcome |
| Review posted? | Y / N / unknown; match by name where you can |
| Stars | |
| Replied on (date) | |

**Tab 2, weekly summary (one row per week):**

| Column | How to get it | Week-4 target |
|---|---|---|
| Checkouts | Software | - |
| Requests sent | Software | At least 80% of checkouts not already asked |
| Requests delivered | Tool report | Over 95% of sent |
| New Google reviews | Count on the profile | See plan table |
| Request-to-review rate | New reviews / requests sent, lagged one week | 10-25% |
| Total reviews; average rating | Profile | - |
| Reviews of 3 stars or below | Profile | Note each cause |
| Reviews with a reply; median days to reply | Count | 100%; under 2 business days |
| Opt-outs | Tool | Under 2% of sends (unsourced target) |
| Private complaints received / resolved | Log | All called same day |
| New clients; of which said "Google" or "reviews" | Intake question | Trend, monthly |
| Hours spent | Estimate | - |

**Reading it.**

- Rate under 10% in week 4: check, in order, delivery (10DLC), send time (within 2 hours?), whether the link opens the review box directly, then wording.
- Sent far below checkouts: the trigger is missing appointments, or consent is missing. Fix the intake form.
- More than one low review a week naming the same thing: stop and fix the operation before adding more volume.

## Day 90 and after

1. Compare actual to plan and write down your real text rate. That number runs every future estimate.
2. Steady state: the request stays on for every checkout by a client who has not been asked in the last six months. Expect roughly new clients per month x your rate, plus second-ask reviews. At 25 new clients a month and 16%, that is about 4 a month plus a few from re-asks (illustration), which keeps the profile recent.
3. Quarterly: mining pass ([review-mining-for-insights.md](review-mining-for-insights.md)) and AI-answer check ([../ai-search-and-aeo/tracking-ai-visibility.md](../ai-search-and-aeo/tracking-ai-visibility.md)).
4. Do not switch the system off because the target was hit. Recent reviews are what readers look for.

## Variations by business type

- **Mobile (one van, about 25 grooms a week, 170 active clients):** same method gives roughly 30 new reviews in 90 days at a 22% rate (about 130 text requests plus a few from email), which mobile groomers can plausibly reach because the ask happens face to face at the client's door (unsourced estimate). Send the text 30-60 minutes after you leave, not while standing with the client; Google bars pressing for a review on the spot. Add Nextdoor recommendations as a second goal.
- **Home-based solo (about 15 a week):** about 15-20 new reviews in 90 days. Skip the software; use a phone text shortcut and the card.
- **Multi-location:** run the plan per location with one sheet tab each. Review counts are per profile; a location with 40 reviews does not benefit from a sister shop with 400. See [by-business-type.md](by-business-type.md).

## See also in other domains

Non-AI treatment of the same ground: [01-marketing/reviews-reputation/playbook.md](../../../01-marketing/reviews-reputation/playbook.md); [01-marketing/reviews-reputation/scripts-and-templates.md](../../../01-marketing/reviews-reputation/scripts-and-templates.md); [03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md](../../../03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md).

## How a groomer makes money with this

1. Cost of the plan for the example salon: about 4 hours of setup, about 45 minutes a week for 12 weeks (13 hours in total), $25-$40 in cards, and $0-$20 a month for an AI assistant. At an owner's time valued at $40 an hour (assumption), roughly $600 all in.
2. Return, as an illustration using the folder's method in [mistakes-metrics-and-revenue-impact.md](mistakes-metrics-and-revenue-impact.md): suppose the salon gets 20 new clients a month from Google before the plan, and the move from 40 to 150 reviews lifts that by 4 a month (a 20% lift; an assumption, not a benchmark). At 60% becoming regulars and $525 a year each, every month adds about 2.4 regulars, or $1,260 in annual recurring revenue. After 12 months that is about $15,000 in added yearly run-rate, plus about $1,400 in one-time visits. The salon keeps about 43% of it, roughly $6,500 of the run-rate. Counting $32 kept per visit, the $600 is earned back about four months after the lift appears; only $25-$100 of that $600 is cash.
3. The saved-client side: 560 text requests with a private-reply line will surface complaints you would never otherwise hear. If five clients reply with a problem and a same-day call keeps three of them, that is about $1,575 a year of revenue retained, about $680 kept.
4. Start Monday with week 1. The only step that cannot wait is the consent line on the intake form, because every week without it is 120 clients you can only ask on paper.
5. If new clients from Google have not moved 60 days after reaching 100+ reviews, stop adding effort here and look at photos, pricing display, booking friction and availability instead.
