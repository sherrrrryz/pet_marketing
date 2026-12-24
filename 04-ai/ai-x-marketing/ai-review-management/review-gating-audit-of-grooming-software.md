---
title: Review-Gating Audit of Grooming Software — Which Built-In Review Requests Filter by Star Rating
domain: ai
type: ai-review-management
angle: review-gating-audit-of-grooming-software
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, tools-and-vendors.md, ftc-safe-practices.md, review-request-automation.md, review-request-text-compliance.md, platform-ai-features.md, worked-90-day-plan.md, ../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md, ../../ai-x-pet-grooming/grooming-software-ai-features/moego-deep-dive.md, ../../ai-x-pet-grooming/grooming-software-ai-features/gingr-daysmart-pawfinity.md, ../../ai-x-pet-grooming/grooming-software-ai-features/general-booking-platforms.md, ../../ai-x-pet-grooming/grooming-software-ai-features/mistakes-and-demo-questions.md, ../../no-code-workflows/review-request-and-reply.md, ../../risks-and-compliance/ftc-reviews-and-endorsements.md, ../../../01-marketing/reviews-reputation/review-request-system.md, ../../../01-marketing/reviews-reputation/review-platform-policies.md, ../../../03-pet-marketing/reviews-and-reputation/review-request-system.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Review-Gating Audit of Grooming Software

**What this file is.** A platform-by-platform check of how each grooming system's built-in review request behaves: does it ask for a star rating first, and does the public Google link go to everyone or only to clients who rate high. Where a vendor's own help article was opened and read, the entry says "verified first-hand 2026-12-24". Where nothing could be confirmed, it says so. Nothing here was tested inside a live account, so treat the workarounds as things to try, not guaranteed menu paths.

Not legal advice.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why this matters in one minute

"Review gating" means asking how the visit went first and then showing the public review link only to people who answer positively.

- **Google forbids it.** Its Maps policy says merchants may not discourage or prohibit negative reviews or "selectively solicit positive reviews from customers" ([Google policy](https://support.google.com/contributionpolicy/answer/7400114?hl=en), verified first-hand 2026-12-24). Consequences run from review removal to account restrictions.
- **The FTC rule does not list it as a violation, but the FTC does not approve of it either.** The agency's Q&A says the rule has no specific prohibition on asking only customers you expect to be happy, and that the practice could still violate the FTC Act ([FTC Q&A](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers), verified first-hand 2026-12-24). Detail in [ftc-safe-practices.md](ftc-safe-practices.md).
- **The business risk is losing reviews, not a federal lawsuit.** If Google removes a block of reviews or restricts the profile, months of asking are wasted.
- **Private feedback is fine.** Offering an unhappy client a direct line to you is good service. The problem is withholding the public link from them.

The finding of this audit: three grooming platforms document a gated flow as the standard behavior, and none of the three documents a "send the link to everyone" switch.

## Summary table

| Platform | Built-in review request? | Rating asked first? | Who gets the public link | Setting to send it to everyone | Evidence |
|---|---|---|---|---|---|
| MoeGo (Review Booster) | Yes; Ultimate plan on the mobile price list | Yes, 1-5 by text reply | Clients at or above a threshold you choose: 5, 4+, or 3+ | Not documented | Help article and pricing page, verified first-hand 2026-12-24 |
| DaySmart Pet cloud (Reputation Management) | Yes; included from Deluxe Growth up, $49/month add-on below | Yes, internal rating page | 4-5 stars are prompted to post on Google; 1-3 get no public prompt | Not documented | Help article and pricing page, verified first-hand 2026-12-24 |
| Groomer.io (Request Reviews) | Yes; $9.99/month add-on | Yes, stars per pet | 4-5 stars only | Not documented | Help article, verified first-hand 2026-12-24 |
| Square Appointments | Reported: a marketing automation that sends a Google review request after an appointment | Unknown | Unknown | Unknown | Square community forum posts only; not confirmed in Square's help center |
| Gingr | No native Google review request found | - | - | - | Absence of evidence; third parties advertise integrations |
| Pawfinity (Review Booster) | Yes; on every plan | No rating step described | Everyone you do not flag; a "Troublesome" client flag skips people | Leave clients unflagged | [Feature page](https://www.pawfinity.com/features/review-booster/) and pricing page, read 2026-12-24 |
| Teddy (Review Assistant) | Yes; Plus plan, $199 | Yes, a quick rating by text | Not clear; the page says it shares your Google link and can prompt happy clients | Not documented | [Features page](https://tryteddy.com/features), read 2026-12-24 |
| PetLinx, PetExec | None found | - | - | - | Searches returned nothing from the vendors |
| Vagaro | In-platform reviews; Vagaro's guidance points to your own Google link or QR code | - | - | - | [Vagaro article](https://mysite.vagaro.com/vagaroukio/blog-post/how-to-get-more-google-reviews-for-your-salon-or-wellness-business) (read Dec 2026) |

## MoeGo — Review Booster

**Documented** ([MoeGo Help](https://help.moego.pet/en/articles/11369533-moego-marketing-review-booster); [MoeGo pricing](https://www.moego.pet/pricing); both verified first-hand 2026-12-24):

- After checkout MoeGo sends a text asking the client to reply with a rating from 1 to 5. The message template must contain MoeGo's rating tag.
- Automatic sending is a toggle in Review Booster settings. Timing options: immediately after checkout, 30 minutes, 1 hour or 2 hours. With auto-send off, staff can send it from the appointment's three-dot menu.
- The client must reply within 24 hours for the follow-up to fire, and other messages sent in the same conversation in between can stop MoeGo from detecting the rating.
- The follow-up depends on the rating. You pick the threshold for sending review links: 5 only, 4 and above, or 3 and above. Ratings below the threshold get a different message meant to let you address the problem.
- The rating message and the follow-up messages are edited separately. Review links for Google, Yelp and Facebook are entered once and inserted through tags.
- Review Booster can also be embedded in the Grooming Report (SMS only), where you choose which review site link appears.
- On the mobile price list, Review Booster is listed only under Ultimate ($159 per van per month) and Enterprise. Basic ($49) and Growth ($99) do not list it. The salon price list is the same: Ultimate ($239 per location) and Enterprise ([salon pricing](https://www.moego.pet/pricing?companyType=1), read 2026-12-24).

**Unknown:**

- Whether a review-link tag or a plain URL can be placed in the first (rating) message or in the below-threshold message.
- Whether the Grooming Report version applies the same threshold. MoeGo's [template article](https://help.moego.pet/en/articles/17094383-set-up-grooming-report-templates) says review-site links appear as small icons at the end of the report and mentions no rating condition, so this may be the ask-everyone route; send yourself a report and rate it low to check.
- Whether there is an undocumented "all ratings" option.

**How to make it ask everyone (things to try, in order):**

1. Ask MoeGo support in writing: "Can Review Booster send my Google link to every client regardless of rating?" If yes, use that.
2. Edit the below-threshold follow-up message so it contains your Google review link as well as the invitation to contact you. Send yourself a test with a rating of 2 and check the link arrives and is clickable.
3. Do not settle for the lowest threshold (3 and above). That still breaks Google's rule, because clients who answer 1 or 2 get no link.
4. If step 1 or 2 did not work, turn Review Booster's automatic send off and use an ordinary post-appointment auto message or a manual text containing the Google link, with no rating step. You lose MoeGo's internal score tracking and keep a compliant ask.
5. Remove Yelp from the links either way; Yelp does not want businesses to ask for reviews (see [platform-ai-features.md](platform-ai-features.md)).

## DaySmart Pet (cloud) — Reputation Management

**Documented** ([DaySmart Pet help](https://help.daysmartpet.com/en/articles/13215786-reputation-management-cloud); [DaySmart Pet pricing](https://www.daysmart.com/pet/pricing/); both verified first-hand 2026-12-24):

- Two versions exist: the new one under More > Reputation and a legacy one under More > Reviews.
- After an appointment the client gets an email or text asking them to rate the experience. Ratings are collected inside DaySmart first.
- Clients who rate 4 or 5 stars are prompted to post publicly on Google (legacy also mentions Facebook and Yelp). Clients who rate 1 to 3 get no posting prompt and their feedback stays private. Nothing is published automatically; the client still has to post.
- Default send time is one month after the visit unless you change the Interval setting. Legacy has an immediate or delayed option and a frequency limit.
- Templates for the email and the text are editable. Both must contain the Review Link Button; the email must also contain an Unsubscribe placeholder.
- An "AI Powered Reviews" toggle helps the client write the review.
- Automated requests can be disabled. Reputation messages do not count against your reminder allotment.
- Pricing: included in Deluxe Growth ($149/month with DaySmart payments, $169 without), Premium ($199 / $219) and Premium Growth (quote). On Basic ($29 / $39) and Deluxe ($69 / $89) it is a $49/month add-on.

**Unknown:**

- Whether the 4-5 star routing can be changed.
- Whether a second, direct Google link can sit in the template next to the required Review Link Button.
- What exactly the AI writes for the client and how much the client edits before posting.

**How to make it ask everyone (things to try, in order):**

1. Change the Interval first. One month after a groom is too late; the dog already needs the next one. Pick the shortest available option. Request conversion is reported to fall sharply after the first day (vendor data; see [numbers-and-benchmarks.md](numbers-and-benchmarks.md)).
2. Ask support in writing whether the star routing can be switched off so every rater sees the Google prompt.
3. If not, edit the text and email templates to add your direct Google review link in the body, so every client has it whatever they do with the rating page. Send yourself a test. If the link does not arrive, turn the automated requests off and send a plain text or email instead.
4. Turn the AI Powered Reviews toggle off. A review should be the client's own words; AI-drafted client reviews are an untested area under the FTC rule and tend to read alike (judgment, see [ftc-safe-practices.md](ftc-safe-practices.md)).
5. If you are on Basic or Deluxe, think twice before paying $49 a month for a gated flow. A text with your Google link from the reminder system you already have does the compliant version for nothing.

## Groomer.io — Request Reviews

**Documented** ([Groomer.io Help](https://help.groomer.io/request-reviews), verified first-hand 2026-12-24):

- Paid add-on, $9.99 a month. Enabled in the web login under Manage Facilities > select facility > Reviews.
- At checkout you toggle text and/or email under Request Reviews; the request goes out when you tap Done. There is no delay or reminder schedule described.
- Clients rate each pet with stars. Those giving 4 or 5 stars are directed to one of your linked platforms (Google, Facebook or Yelp) and can add a comment or photo. Those giving fewer than 4 are not asked to post; the feedback comes back to you in the app.
- The help article presents this routing as a benefit to the business.

**Unknown:** any setting that changes the threshold.

**How to make it ask everyone:**

1. The per-checkout toggle is under staff control, which invites a second kind of gating: staff switching it on only for happy-looking clients. If you use it, the rule is every checkout, every time.
2. Because the routing itself cannot be changed as far as the documentation shows, the compliant option is a separate text with your Google link to every client. Ask Groomer.io support whether the 4-star threshold can be removed before paying for the add-on.

## Square Appointments, Vagaro and other general platforms

- **Square.** Posts on Square's seller community describe a marketing automation that sends a Google review request within about 24 hours of an appointment, found under Customers > Marketing > Automations, on paid plans; posters disagree about cost ([Square community thread](https://community.squareup.com/t5/Beauty-Wellness/Post-Appointment-Reviews-of-Service-Providers/m-p/831799)). Not confirmed in Square's help center and not verified first-hand. Whether it gates is unknown. Separately, Square's receipt feedback prompt is private feedback to you, not a Google review.
- **Vagaro.** Its review flow feeds the Vagaro listing; for Google reviews [Vagaro's own article](https://mysite.vagaro.com/vagaroukio/blog-post/how-to-get-more-google-reviews-for-your-salon-or-wellness-business) (read Dec 2026) tells businesses to send a direct Google link through its messages after visits or put a QR code at reception. It does not mention screening out unhappy clients.
- More on these: [../../ai-x-pet-grooming/grooming-software-ai-features/general-booking-platforms.md](../../ai-x-pet-grooming/grooming-software-ai-features/general-booking-platforms.md).

## Gingr, Pawfinity, PetLinx, PetExec

**Pawfinity** does have one: Review Booster sends a free-form text or email, automatically or by hand, with links to the review sites you choose. No star-rating step is described. It lets you flag clients as "Troublesome" so they are never asked; skipping clients you expect to be unhappy is also selective asking, so do not use the flag for that ([Pawfinity](https://www.pawfinity.com/features/review-booster/), read 2026-12-24).

For Gingr, PetLinx and PetExec, no vendor documentation of a native Google review request was found as of 2026-12-24. That is absence of evidence, not proof. Third-party review tools advertise integrations (Birdeye and Broadly for Gingr; Birdeye and ReviewFlowz for 123Pet and PetExec). Two things to check on any such add-on, because the marketing copy in search results hints at gating:

- Broadly's Gingr page is summarized as sending requests either at checkout or only after a positive post-checkout survey. The second option is gating. Choose the first.
- A ReviewFlowz sequence for another pet platform is summarized as repeating by SMS, email and WhatsApp until a 5-star Google review appears. Ask what happens when a client leaves a 3-star review: if the sequence keeps going, it is pressure toward a rating.

Neither was verified beyond search summaries.

## The compliant pattern, whatever the software

```
Hi [CLIENT FIRST NAME], thanks for bringing [PET NAME] to [BUSINESS] today.
If you have a minute, an honest Google review helps other pet owners find us: [GOOGLE REVIEW LINK]
Anything we should fix? Just reply here and [OWNER FIRST NAME] will read it.
Reply STOP to opt out.
```

- Same message to every client who agreed to texts and has not opted out; the same words by email or card to the rest.
- After an injury or complaint, call first, then send it.
- Public link and private channel offered together.
- No rating step, no "5 stars", no suggested wording, no reward.
- Sent within two hours of pickup, between 10 am and 7 pm Monday to Saturday; later pickups wait for the next sending day.

## Seven-step audit of your own system (15 minutes)

1. Add yourself as a test client with your own mobile number.
2. Check out a test appointment and wait for the request.
3. Respond with the lowest rating. Write down exactly what you receive.
4. Repeat with the highest rating.
5. If the two paths differ in whether the Google link appears, your system gates.
6. Apply the workaround for your platform above, then repeat steps 2-4.
7. Save screenshots of the final messages with the date. That is your evidence of an ask-everyone practice if a platform or regulator ever asks.

## Questions to send your vendor

```
1. Does your review request show the public review link to every client, or only to clients above a rating threshold?
2. Can I turn the threshold off? If so, where is the setting?
3. Can I put my own Google review link in the first message?
4. Does any AI feature write or suggest review text for my clients? Can I turn it off?
5. Which plan or add-on includes review requests, and what does it cost per month?
6. Who registers the sending number for 10DLC, and is STOP handled automatically?
```

Keep the written answer. More demo questions: [../../ai-x-pet-grooming/grooming-software-ai-features/mistakes-and-demo-questions.md](../../ai-x-pet-grooming/grooming-software-ai-features/mistakes-and-demo-questions.md).

## See also in other domains

Non-AI treatment of the same ground: [01-marketing/reviews-reputation/review-request-system.md](../../../01-marketing/reviews-reputation/review-request-system.md); [01-marketing/reviews-reputation/review-platform-policies.md](../../../01-marketing/reviews-reputation/review-platform-policies.md); [03-pet-marketing/reviews-and-reputation/review-request-system.md](../../../03-pet-marketing/reviews-and-reputation/review-request-system.md).

## How a groomer makes money with this

1. Run the seven-step audit this week. It costs nothing and tells you whether the reviews you are collecting are at risk of removal.
2. If your system gates and cannot be changed, switch to a plain message with the Google link sent to every client: by text if they agreed to texts and have not opted out, otherwise by email or card. Expect the average rating to move very little: most grooming clients are satisfied, and an occasional 3-star among recent 5-stars makes a profile more believable, not less.
3. Do not pay for a review add-on until the vendor confirms in writing that it can ask everyone. At $49 a month that is $588 a year; at $9.99 it is about $120. The free version (a text with your link) is the compliant one.
4. Fix timing at the same sitting. Moving a request from one month after the visit to within two hours is likely the largest single gain available to a DaySmart Pet user, with no change in spend.
5. Use the private replies you get. A client who texts back a complaint the same afternoon can be called, re-groomed and kept. At roughly $525 a year of revenue per regular, about $225 of it kept (assumption: $75 ticket, 7 visits, 43% margin), one saved client a quarter is worth more than the add-on fee.
