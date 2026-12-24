---
title: FTC fake-review rule, Endorsement Guides and AI-written reviews
domain: ai
type: risks-and-compliance
angle: ftc-reviews-and-endorsements
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, compliance-checklist.md, cost-of-getting-it-wrong.md, ../ai-x-marketing/ai-review-management/_overview.md, ../ai-x-marketing/ai-review-management/review-request-automation.md, ../ai-x-marketing/ai-review-management/response-prompts-by-scenario.md, ../../01-marketing/reviews-reputation/fundamentals.md, ../../03-pet-marketing/referral-programs/offer-structures.md, ../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md, ../../03-pet-marketing/reviews-and-reputation/platform-rules-google-yelp-nextdoor-facebook.md]
sourcing: mixed
last_updated: 2026-12-24
---

# FTC fake-review rule, Endorsement Guides and AI-written reviews

General information, not legal advice.

Reviews drive local grooming demand, and AI makes it trivially easy to produce fake ones. Since October 21, 2024 that is no longer just against Google's terms; it is a federal rule violation with a per-violation fine. The rule is the Trade Regulation Rule on the Use of Consumer Reviews and Testimonials, 16 CFR Part 465. The FTC's own plain-language guide is the best single source: [Consumer Reviews and Testimonials Rule: Questions and Answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers).

## What the rule bans

Summarized from the FTC Q&A linked above:

| Section | Banned conduct | Grooming example |
|---|---|---|
| § 465.2 Fake or false reviews | Writing, creating, selling or buying reviews or testimonials from someone who does not exist, did not use the service, or misdescribes the experience | Asking ChatGPT for "10 five-star reviews from happy doodle owners" and posting them, or putting invented testimonials on your website |
| § 465.4 Buying sentiment | Giving anything of value on the express or implied condition that the review be positive (or negative) | "$10 off your next groom for a 5-star review" |
| § 465.5 Insider reviews | Reviews by owners, managers, staff or their immediate relatives without a clear disclosure of the relationship; asking staff or relatives to post them | Your bather and your sister leave glowing Google reviews with no mention of the connection |
| § 465.6 Company-controlled review sites | Passing off a site or "award" you control as independent | A "Best Groomers in [City]" site you built that ranks you first |
| § 465.7 Review suppression | Threats, intimidation or knowingly false accusations to get a review removed or changed | Telling a client you will sue over an honest one-star review |
| § 465.8 Fake social proof | Buying or selling fake followers, likes or views when you knew or should have known | Buying 5,000 Instagram followers for the salon account |

## Penalties and enforcement so far

- Maximum civil penalty: $53,088 per violation, the figure cited in the FTC's December 2025 warning letters ([Arnold & Porter summary](https://www.arnoldporter.com/en/perspectives/blogs/consumer-products-and-retail-navigator/2026/01/ftc-warning-letters-over-consumer-review-rule)). The usual annual inflation increase was cancelled for 2026, so the 2025 amount still applies ([FTC notice, Federal Register, Sept 15, 2026](https://www.federalregister.gov/documents/2026/09/15/2026-18853/civil-penalty-inflation-adjustments)). Each fake review can count separately.
- December 22, 2025: first public action. Ten warning letters went to six property managers, three personal-injury law firms and one accounting firm, mostly for offering gift cards or discounts for positive reviews or directing staff to post them ([DLA Piper](https://www.dlapiper.com/en/insights/publications/2026/07/ftcs-2026-enforcement-approach-to-fake-reviews-takes-shape-takeaways-for-companies)). These are ordinary local service businesses, not tech giants.
- April-July 2026: TruHeight, a supplement seller, settled a case that included employee-written reviews and free product in exchange for five-star reviews. The order carried a $4 million judgment, mostly suspended after a $750,000 payment (same DLA Piper source).
- May 2026: the FTC and the Illinois Attorney General sued Premium Home Service, a home-repair business, over fake listings and fake five-star reviews written by employees, relatives and SEO firms. Still pending as of the July 2026 source.

The lesson for a groomer: enforcement has reached small local services, and "my marketing agency did it" is not a defense when the SEO firm posts the fakes.

## Things the rule does not ban, but that are still risky

- **Review gating** (sending happy clients to Google and unhappy ones to a private form). The rule has no specific ban, but the FTC says it can still be deceptive under the FTC Act and the Endorsement Guides (FTC Q&A above). Google's own policy also prohibits selectively soliciting positive reviews ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en)). Many "AI reputation" tools still ship a gating feature, sometimes called "smart routing" or "feedback first". Turn it off.
- **Incentives with no sentiment condition.** "Leave us an honest review and get a free nail grind" is not banned by the rule. Under the Endorsement Guides the reviewer should disclose the incentive, and Google does not allow incentivized reviews at all (same Google page). The cleanest approach is no incentive for public reviews; put the reward on referrals instead (see [referral offer structures](../../03-pet-marketing/referral-programs/offer-structures.md)).
- **"No bad reviews" clauses.** A different federal law, the Consumer Review Fairness Act, makes it illegal to use standard contract terms that restrict or penalize customer reviews ([FTC](https://www.ftc.gov/business-guidance/resources/consumer-review-fairness-act-what-businesses-need-know)). If an AI-drafted service agreement contains one, delete it.
- **Hiding negative reviews on your own site.** Showing only the five-star ones in a website widget can be deceptive if it implies those are all your reviews (FTC Q&A).

## Where AI fits

| AI use | Status |
|---|---|
| AI drafts your reply to a real review, you check and post it | Fine. See [response prompts](../ai-x-marketing/ai-review-management/response-prompts-by-scenario.md) |
| AI sends a review request to every client after pickup | Fine, if it goes to everyone and not only to clients predicted to be happy |
| AI summarizes your real reviews for a website blurb | Fine if accurate. Do not let it invent quotes or names |
| AI offers the client a pre-written review to paste | Risky. A review must be the client's own opinion of a real visit. A tool that generates the text and star rating for the client produces something close to a false review. If you use such a feature, the client must write or substantially edit it and it must never default to five stars |
| AI generates reviews, testimonials or "client stories" for people who do not exist | Banned by § 465.2. The FTC named AI-generated fake reviews when it announced the rule (model knowledge of the Aug 2024 announcement) |
| AI avatar or stock-style person reading a testimonial | Allowed only if the underlying testimonial is real; a look-alike of a celebrity is not (FTC Q&A). In ads that reach New York, the AI person must also be disclosed ([§ 396-b](ai-disclosure-laws-by-state.md)) |
| AI-generated before/after photos | Not a "review", but a fabricated result is plain deception under the FTC Act. See [copyright-and-ai-content.md](copyright-and-ai-content.md) |

## A compliant review-request setup

1. Trigger: appointment marked complete, for every client, the same day. Check opt-out and deceased-pet flags at the moment of sending. Hold the request while an injury or complaint is open, then send that client the same link once it is settled.
2. Channel: text only to clients who agreed to marketing texts and have not opted out (see [tcpa-and-ai-calls-texts.md](tcpa-and-ai-calls-texts.md)); otherwise email.
3. Message goes straight to the Google review link. No star-rating pre-screen.
4. No reward tied to the review.
5. No suggested wording. Google bars asking for specific content, such as a service or a groomer's name (same Google page).
6. Staff rule in writing: employees and family do not review the business. Past insider reviews get removed.
7. Vendor check: ask your reputation tool in writing whether it gates, filters or generates reviews.

Copy-paste request text:

```
Hi [OWNER FIRST NAME], thanks for bringing [PET NAME] in today. If you have a minute, an honest review helps other pet parents find us: [GOOGLE REVIEW LINK]. Good or bad, we read every one. - [GROOMER NAME], [BUSINESS NAME]. Reply STOP to opt out.
```

Prompt to audit your current practices:

```
You are a compliance-minded marketing assistant. Below are my review request messages, my reputation software settings, and any offers I make to clients. Check them against the FTC Consumer Reviews and Testimonials Rule (16 CFR Part 465) and the FTC Endorsement Guides. List: (1) anything that conditions a reward on a positive review, (2) any review gating or filtering by sentiment, (3) any insider reviews, (4) any AI-generated or invented testimonials. For each, say what to change. Do not give legal conclusions; flag items for a lawyer.

[PASTE MESSAGES, SETTINGS AND OFFERS, with client names and numbers removed]
```

The non-AI rules are in [FTC reviews and endorsements](../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md), and each site's own limits are in [platform rules](../../03-pet-marketing/reviews-and-reputation/platform-rules-google-yelp-nextdoor-facebook.md).

## How a groomer makes money with this

- Ask every client, every visit. A salon doing 300 grooms a month that gets a 10% response rate adds about 30 real reviews a month (assumption stated), which is what moves local ranking and conversion, with zero rule exposure.
- Drop the "discount for 5 stars" offer today. At $53,088 maximum per violation, one promotion is not worth a single fine.
- Use AI where it is safe and saves time: drafting replies to every review within 24 hours.
- Remove staff and family reviews before a competitor or an unhappy ex-employee reports them.
- Tell prospects on your site that reviews are unfiltered. In a market where AI fakes are common, that is a selling point.
