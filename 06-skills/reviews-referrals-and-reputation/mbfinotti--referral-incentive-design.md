---
title: referral-incentive-design (mbfinotti / partnerships-skills)
domain: skills
type: reviews-referrals-and-reputation
angle: mbfinotti--referral-incentive-design
skill_name: referral-incentive-design
publisher: Maya-Beth Finotti (mbfinotti/partnerships-skills)
source_url: https://github.com/mbfinotti/partnerships-skills/blob/main/skills/referral-incentive-design/SKILL.md
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent that reads SKILL.md]
requires: [none]
licence: MIT
cost: free
maintenance: "2 GitHub stars, last push 2026-10-26, skill version 1.0.10; skills.sh lists about 17,000 installs (observed 2026-12-24)"
verification: read-skill-text
jobs: [reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [comparison.md, coreyhaines31--referrals.md, alirezarezvani--referral-program.md, ../../03-pet-marketing/referral-programs/offer-structures.md, ../../03-pet-marketing/referral-programs/mistakes.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# referral-incentive-design (mbfinotti/partnerships-skills)

## What it is

A narrow skill for one decision: the reward structure of a customer refer-a-friend program ([skill text](https://github.com/mbfinotti/partnerships-skills/blob/main/skills/referral-incentive-design/SKILL.md)). It sits in a 30-skill partnerships pack whose other skills were not read. The main file, its four reference files and its test cases were all read in full.

## What it does

Works through four decisions in order (who is rewarded, with what, how much, and when it pays out, plus whether to tier) and writes a one-page reward spec. It also diagnoses a running program by symptom.

## Trigger conditions

Any mention of referral rewards, bonus amounts or give-X-get-Y offers. Affiliate commissions, fraud controls, loyalty points, review requests and referral-page copy are out of scope.

## Inputs and outputs

It interviews first, one question per message: margin, lifetime value, cost to win a client, price, how much word of mouth already exists, whether the referrer will buy again, deadline, and who will run it. Output is a fixed-format spec in which every line carries a reason.

## Tools and connectors required

None. Nothing is sent or configured.

## Method it encodes

- **Disqualify first.** A program captures existing word of mouth; it does not create it. Without any, or with too little lifetime value, the answer is "not yet".
- **Who.** Friend-only first, then both sides, then referrer-only. It cites a 2020 field study in which friend-only rewards matched two-sided ones at half the cost. The other two referral skills here default to two-sided.
- **What.** In-kind value when a unit is cheap to give, otherwise account credit. Cash only when the referrer will not buy again.
- **How much.** Stay under a gross-profit ceiling, start at 40–60% of what a new client costs you now, and never pay a token amount: a small reward can do worse than none. Vendor data puts the floor near $20 or 11%. Show percentages under $100, dollars above.
- **When.** On a verified first purchase, never on signup.
- **Tiers.** Flat unless volume is high; always cap.
- **Pass mark.** Assume half of rewarded friends would have come anyway, so double the cost per referral before comparing it with your current cost.
- **Fixing a weak program.** Change when and how you ask before raising the reward.

## Which references help a groomer

- **Useful:** `sizing-and-tiers` (the arithmetic) and `sidedness-and-triggers` (who, when, caps).
- **Partly useful:** `reward-types`; skip its business-to-business section.
- **Skim:** `examples`, which covers Dropbox, PayPal, Airbnb and a software plan.

## Advice to override

- **Disclosure.** The skill treats telling the friend about the referrer's reward as a question of what converts, and defaults to leaving it out of the friend's headline. In the US a reward for recommending is a connection to be open about. Print it on the card and in the terms; see [referral rules](../../03-pet-marketing/referral-programs/legal-and-compliance.md).
- **Reviews.** It never warns against tying rewards to reviews. Keep the two apart.
- **Other professionals.** Paying vets or their staff for referrals raises separate [rules](../../01-marketing/legal-compliance/vet-referral-fees-and-co-venture-rules.md) it does not cover.
- **Testing.** Its test groups need far more clients than a salon has. Use its fallback, pausing the offer, but compare the same season, since holidays distort the result.

## Quality and depth

Deep and unusually honest about uncertainty: it labels vendor figures as directional and says its evidence is mostly from consumers. The cited research was not checked here.

## Maintenance, licence and cost

MIT, free. Low star count, about 17,000 installs on skills.sh; last push 2026-10-26.

## Fit for a grooming business

Better than its packaging suggests, because grooming is repeat-purchase consumer business, where its evidence applies. An add-on such as a nail grind is cheap when you have spare minutes. If you are fully booked it is not, and credit toward the next groom is the better choice.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- If clients already send friends, test friend-only first: 20% off a first $85 groom costs $17. Doubled for friends who would have come anyway, that is $34 per extra client, under a $45 ad cost. The skill also wants it below your average cost across all channels, which is usually lower.
- Adding a $20 credit for the referrer brings it to $37, or $74 doubled, which fails the same test. Add it only if friend-only stalls.
- Skip $5 rewards; a sincere thank-you costs nothing and may work better.
- Pay only after the friend's first completed groom, and cap rewards per client per year.

Example prompt: "Use referral-incentive-design. B2C dog grooming, repeat every 6 weeks, average ticket $85, gross margin about 55%, a new client from ads costs me about $45, roughly 10% of new clients already come from a friend. I run it myself with no software. Recommend who gets rewarded, reward type and size, and when it is earned. Include disclosure wording, and a simple way to tell whether it is working after 90 days."
