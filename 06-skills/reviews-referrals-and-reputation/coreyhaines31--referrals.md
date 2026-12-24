---
title: referrals (coreyhaines31 / marketingskills)
domain: skills
type: reviews-referrals-and-reputation
angle: coreyhaines31--referrals
skill_name: referrals
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/referrals/SKILL.md
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, any agent that reads SKILL.md]
requires: [none; optional product-marketing context file; tool guides point to Rewardful, Tolt, Mention Me, Dub.co, Stripe, PartnerStack]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill version 2.2.8 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its seven reference files"
jobs: [reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [comparison.md, alirezarezvani--referral-program.md, mbfinotti--referral-incentive-design.md, ../../03-pet-marketing/referral-programs/_overview.md, ../../03-pet-marketing/referral-programs/legal-and-compliance.md, ../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# referrals (coreyhaines31/marketingskills)

## What it is

The referral, affiliate and review-program skill in the most-installed marketing skill pack ([skill text](https://github.com/coreyhaines31/marketingskills/blob/main/skills/referrals/SKILL.md)). skills.sh lists it at about 105,000 installs, and still lists an older `referral-program` name from the same repository; the current repository tree has only `referrals`. It ships seven reference files, three of them about reviews.

## What it does

Designs and tunes customer referral programs and affiliate programs, and, through its review references, designs a review-request program, drafts a reply to a single review, runs a reputation triage queue, and manages permission to reuse testimonials.

## Trigger conditions

Requests about referral or affiliate programs, word of mouth, what reward to offer, how much to pay, "made with" badges, or review campaigns. Launch virality and creator deals are routed to other skills in the pack.

## Inputs and outputs

Asks for program type, B2B or B2C, lifetime value, current acquisition cost, existing referral rate, past incentives, shareability and budget. Produces a program design (trigger moment, share mechanism, incentive structure), a launch checklist, email copy, tests to run and metrics. In review mode it produces one of four deliverables: a request program on one page, an evidence-noted reply draft with a private follow-up, an issue queue, or a quote permission ledger.

## Tools and connectors required

None. It reads `.agents/product-marketing.md` if present. The tool table is entirely SaaS affiliate software; none is a local-business referral tool. It does not send anything: the review reference says a draft must not silently become an automated send.

## Method it encodes

Referral side:

- First ask whether virality can be built into the product; do not force it where it does not fit.
- The loop: trigger moment, share action, referred customer converts, reward, repeat. Ask at high-intent moments, never at signup.
- Share mechanisms ranked, with a referral code noted as the one that works offline.
- Single-sided, double-sided or tiered rewards; present the reward as the larger-feeling number (dollars off for a low-priced service, percent for a high-priced one).
- Diagnose by symptom: low awareness, low share rate, low conversion, fraud, one-time referrers.
- Stated "typical findings" on referred-customer value and churn carry no sources in the skill.

Review side (the three review references):

- Pick an experience milestone the customer can evaluate; apply the same eligibility rule to happy, neutral and unhappy customers. NPS or satisfaction scores must not decide who gets the public invitation.
- **Default to no incentive.** Google Maps and Trustpilot prohibit them; disclosure does not make a prohibited incentive acceptable. Never tie a refund or fix to changing a review.
- Replies: keep the review URL and exact text, separate assertion from confirmed fact, never invent an investigation or refund, move account details to a private channel.
- A US section points to the FTC review-rule Q&A and says the reference is not legal approval.
- Refuse requests to fabricate reviews or coordinate false reports.
- Deduplicate invitations, cap reminders, honor opt-outs.

## Quality and depth

Referral side: medium depth, clean structure, SaaS-shaped (in-product sharing, in-app prompts, affiliate commissions). Review side: the most careful compliance writing of any pack read, with links to each platform's official policy. The review material covers G2 and Capterra as heavily as Google; Yelp, Facebook and Nextdoor are absent.

## Maintenance, licence and cost

MIT, free, pushed two days before observation, with an evals file for the skill.

## Fit for a grooming business

The loop and incentive logic transfer; the mechanics do not. A groomer has no product to embed a share button in, so the "share mechanism" becomes a printed card, a text with a code, or the booking software's referral field. The affiliate half maps loosely onto partner referrals from trainers and pet stores. Do not pay or reward vets, clinics or their staff; offer a discount to the clinic's clients instead ([rules](../../01-marketing/legal-compliance/vet-referral-fees-and-co-venture-rules.md)). Pair it with [referral offer structures](../../03-pet-marketing/referral-programs/offer-structures.md). Keep referral rewards and review requests separate: a reward for bringing a new client is a referral; a reward for posting a review is prohibited on Google.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Design a double-sided offer with the dollar framing the skill recommends, for example "$15 off for you and $15 off for your friend", and ask at pickup after a groom the owner is visibly happy with.
- Use the launch checklist to announce it once to clients with a recorded opt-in for that channel, with an opt-out line, leaving out open complaints and pets that have died. Keep it out of appointment reminders: adding an offer makes them marketing. Say in the message that the referrer gets a reward.
- Use the review-program reference to write a neutral request and a reminder cap before any automation is switched on.

Example prompt: "Use the referrals skill for a dog grooming salon: average client is worth about $600 a year, I pay roughly $40 to get a new client from Google Ads, and about 1 in 10 new clients say a friend sent them. Design a double-sided referral offer redeemable through a code at booking, the pickup script, and one text for opted-in clients with an opt-out line that tells the friend I am rewarded. Vets and their staff are excluded. Separately, write a neutral Google review request with no incentive, sent to every client who agreed to texts."
