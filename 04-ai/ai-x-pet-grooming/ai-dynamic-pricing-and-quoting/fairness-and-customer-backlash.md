---
title: Fairness and customer backlash — keeping AI-assisted pricing defensible
domain: ai
type: ai-dynamic-pricing-and-quoting
angle: fairness-and-customer-backlash
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, peak-and-off-peak-pricing.md, price-increase-modeling.md, mistakes-and-failure-modes.md, ../../risks-and-compliance/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/compliance-checklist.md, ../../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/_overview.md, ../../../03-pet-marketing/price-increases-and-communication/objection-scripts.md, ../../../03-pet-marketing/price-increases-and-communication/mistakes.md, ../../../01-marketing/offers-pricing-psychology/price-presentation.md, ../../../01-marketing/legal-compliance/]
sourcing: mixed
last_updated: 2026-12-24
---

# Fairness and customer backlash

This is general information, not legal advice. State pricing laws changed quickly in 2025-2026; check your state before relying on anything here.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What people accept and what they punish

Consumer surveys on "dynamic pricing" are mostly about restaurants and delivery apps, and their wording varies, so treat the percentages as direction only:

- 52% of surveyed US restaurant-goers equated dynamic pricing with price gouging (Capterra survey reported by [eMarketer](https://www.emarketer.com/content/consumers-view-dynamic-pricing-price-gouging), site refused our check).
- 52% of US respondents called dynamic pricing on food delivery apps unfair ([YouGov](https://yougov.com/articles/50029-fair-or-foul-unpacking-consumer-sentiment-towards-dynamic-pricing-in-food-delivery-apps)).
- When Wendy's mentioned dynamic pricing on a 2024 earnings call, the reaction was strong enough that the company said within days it would not raise prices at peak times ([Axios](https://www.axios.com/2024/02/28/wendys-pricing-plans-digital-boards), site refused our check).

I found no survey of pet owners on grooming price variation. The closest solid ground is the academic fairness literature. Kahneman, Knetsch and Thaler's 1986 paper found that many people consider it unfair to raise a price because demand jumped, and more acceptable to raise it because costs rose ([paper](https://eml.berkeley.edu/~saez/course131/Kahneman-FairnessConstraintProfit-1986.pdf)). Later studies repeat the pattern: supply-driven or cost-driven increases are judged more acceptable than demand-driven or unexplained ones ([arXiv 2403.07617](https://arxiv.org/pdf/2403.07617)).

Translated to grooming:

| Price difference | Client's likely reading | Verdict |
|---|---|---|
| Doodle costs more than a beagle | "It takes longer" | Accepted. Effort is visible |
| Matted coat costs more | "More work", if told in advance | Accepted with notice; resented as a surprise |
| Annual increase with a cost reason and 30 days' notice | "Everything costs more" | Accepted |
| Weekday is cheaper than Saturday | "A deal for being flexible" | Mostly accepted |
| Saturday costs extra | "They charge more because they can" | Mixed |
| My neighbour pays less for the same dog | "They are cheating me" | Punished |
| Price changed since I looked yesterday | "The computer is gouging me" | Punished |
| Price set from my address, car or spending history | "They sized me up" | Punished, and regulated in some states |

A grooming business has a structural advantage here: nearly all legitimate price variation maps to time and effort on the dog, which clients can see. Keep AI on that side of the line.

## Seven rules

1. **Price the dog, never the owner.** Inputs allowed: breed, weight, coat, condition, behavior, service, day and time, travel distance. Inputs never allowed: the client's neighbourhood wealth, home value, device, spending history or how urgently they wrote.
2. **Same dog, same slot, same price.** Any two clients comparing notes should be able to reconcile their bills from your published menu.
3. **Publish the rules.** Matrix, modifiers and time-based rates on the website. A rule a client can read in advance is a policy; one they discover at checkout is a trick.
4. **Frame downward.** Menu price is the top; weekday rates sit below it, and so can a small standing-schedule rate (at most 5% below menu if you pay commission, 10% if you groom yourself and have empty slots).
5. **Give the reason in effort or cost terms.** "Curly coats take our groomers about twice as long" works. "High demand" does not.
6. **No surprises at pickup.** Anything above the quoted range requires a call, and the owner's yes, before the work.
7. **A human sets and can explain every price.** "The system decided" is the worst sentence your front desk can say.

## Loyal clients and legacy prices

AI analysis will produce a list of long-standing clients paying below menu ([pricing-analysis-prompts.md](pricing-analysis-prompts.md), prompt 2). Correcting them is fair; how you do it decides whether they stay.

- Cap any one-step increase for a client on a 6-week-or-shorter schedule (for example at 8-10%) and close the rest next year.
- Tell them personally, before the general notice.
- If you offer a standing-schedule rate, publish it so it is a rule and not a favour, and keep it small: at most 5% below menu if you pay commission, 10% if you groom yourself and have empty slots. Clients already on schedule get perks (fixed slot, holiday priority) instead, because a discount to them is money lost ([math](../../../03-pet-marketing/memberships-and-subscriptions/pricing-math.md)). Structure: [../../../03-pet-marketing/price-increases-and-communication/grandfathering-and-tiers.md](../../../03-pet-marketing/price-increases-and-communication/grandfathering-and-tiers.md).

Dollar check: a client at 9 visits a year and $80 is worth $720 a year. Pushing a $14 increase instead of a $7 one gains $63 a year and risks $720. Across 40 such clients the larger step gains 40 x $63 = $2,520 a year. Losing three of them costs 3 x $720 = $2,160 and erases most of that; losing four ($2,880) erases all of it, before counting referrals.

## Laws to know (summaries; verify locally)

**Algorithmic and personalised pricing.**

- **New York.** The Algorithmic Pricing Disclosure Act (Gen. Bus. Law § 349-a) took effect November 10, 2025. A business that sets a price by algorithm using a consumer's personal data must display "THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA" near the price. Enforcement is by the state attorney general, with a cure period and penalties up to $1,000 per violation ([Kelley Drye](https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/new-yorks-algorithmic-pricing-disclosure-law-takes-effect); [Goodwin](https://www.goodwinlaw.com/en/insights/blogs/2025/12/new-york-enacts-legislation-requiring-the-disclosure-of-algorithmic-pricing)). I found no small-business exemption in the summaries, and did not read the statute text. My reading, not confirmed by a lawyer: a published matrix by breed, weight and coat applied identically to everyone is ordinary pricing, while a tool that sets an individual's price from their own history or profile is what the law targets. A New York groomer who uses any software that prices per client should ask a lawyer.
- **Other states in 2026.** Maryland (large food retailers and delivery, effective Oct 1, 2026), New Jersey (groceries, effective Aug 1, 2027) and Connecticut (effective July 1, 2027) passed restrictions on pricing from personal data; California's AB 2564 was still moving through the legislature at last report ([Sidley overview](https://datamatters.sidley.com/2026/10/27/from-disclosures-to-prohibitions-the-new-legal-landscape-on-the-use-of-consumer-data-for-personalized-pricing/); [Future of Privacy Forum on New Jersey](https://fpf.org/blog/clean-up-on-aisle-three-new-jersey-becomes-third-state-to-regulate-data-driven-pricing-this-year/); [LexisNexis tracker](https://www.lexisnexis.com/community/amp-insights/112/legislators-ramp-up-efforts-to-regulate-surveillance-pricing)). The enacted laws I saw target grocery and food retail, not groomers, but the direction is clear and the sources disagree on details. Rule 1 above should keep you well clear of them; check with a lawyer in your state if you use client data in pricing.

**Hidden and add-on fees.**

- **California.** SB 478 (effective July 1, 2024) requires the advertised price of most consumer goods and services to include all mandatory fees, and allows private lawsuits ([Bloomberg Law](https://news.bloomberglaw.com/legal-exchange-insights-and-commentary/californias-junk-fee-laws-create-overlapping-compliance-issues)). A "convenience fee", "fuel fee" or "salon fee" that every client pays must be inside the listed price. Condition-based charges that only some dogs incur (matting, special handling) are a different thing, but state them in advance. Minnesota has a similar law per the same source.
- **Federal.** The FTC's Rule on Unfair or Deceptive Fees covers only live-event tickets and short-term lodging ([Federal Register](https://www.federalregister.gov/documents/2025/01/10/2024-30293/trade-regulation-rule-on-unfair-or-deceptive-fees)). It does not reach grooming, though general FTC and state deceptive-practice law still does.

Wider legal coverage: [../../risks-and-compliance/_overview.md](../../risks-and-compliance/_overview.md).

## Questions to ask any vendor that offers "smart" or "AI" pricing

1. What inputs does it use to set or suggest a price? Any data about the client as a person?
2. Does every client see the same price for the same pet attributes and slot?
3. Can I see and export the rule that produced a given price?
4. Does anything change without my approval?
5. Has the vendor reviewed it against New York § 349-a?

If the answer to 3 is no, do not turn it on.

## Scripts

**"Why is my doodle more than my neighbour's lab?"**

```
Fair question. We price by the time a coat takes. A lab is a bath, blow-out
and tidy, about an hour of groomer time. A doodle's coat has to be fully
dried straight, combed to the skin and hand-clipped, which is closer to two.
The price list by coat type is on our website so it's the same for everyone.
```

**"You charged me more than you quoted."**

```
You're right to raise it. Your quote was $118-$138 and today was $138
because [we found matting behind the ears and in the armpits that took an
extra 10 minutes]. For more than 15 extra minutes, or anything above the
range, we call first, and we didn't need to today. Keeping to a 6-week schedule usually keeps her at the low end.
```

If the bill exceeded the range and nobody called: charge the top of the range, apologise, fix the process.

**"Is a computer setting my price?"** (use only if every word is true for you)

```
No. Our prices come from a published list by size and coat, set by [owner].
We use software to add it up and send quotes quickly, and a person checks
the dog at drop-off before the price is final.
```

**AI prompt for a complaint reply** (edit before sending):

```
Draft a reply to this client message about price. Facts: [paste quote,
final price, reason, our policy]. Tone: calm, specific, no defensiveness,
no discount offered unless I say so. Under 100 words. Give the reason in
terms of time and work on the dog. Do not apologise for the price itself;
apologise only for [the surprise / lack of a call] if that applies.
If the message says the pet is hurt, sore or unwell, write no reply: tell me
to phone the owner now and say "please call your vet" first.

[client message]
```

## Warning signs after a pricing change

| Signal | Threshold worth acting on (unsourced estimates) |
|---|---|
| Price complaints at checkout | More than 3 in 100 visits for two weeks running |
| Reviews mentioning price or "hidden" | Any single review using "bait", "hidden" or "surprise" |
| Lapse among clients with the largest increases | More than 1.5x the lapse of other clients at 90 days |
| Staff discounting at the desk to avoid arguments | Any pattern by one person |

## How a groomer makes money with this

- Fairness protects the gains from every other file in this folder. One "they charge whatever they want" review costs more than a Saturday premium earns.
- Publish the matrix and the modifiers. It ends most disputes before they start and makes the higher price for doodles and matted coats easy to defend.
- Cap increases for clients on a standing schedule and offer that schedule to everyone, with perks such as a fixed slot rather than a discount.
- Keep every mandatory fee inside the listed price, in every state.
- Before buying any tool with "AI pricing" on the label, get written answers to the five vendor questions.
