---
title: monetizing-innovation (wondelai/skills)
domain: skills
type: strategy-and-planning
angle: wondelai--monetizing-innovation
skill_name: monetizing-innovation
publisher: Wondel.ai (wondelai)
source_url: https://github.com/wondelai/skills/tree/main/monetizing-innovation
kind: skill-pack
runs_on: [claude-code, codex, cursor, windsurf, pi, other agentskills.io agents]
requires: [none]
licence: MIT
cost: free
maintenance: "3.8k stars, last push 2026-12-24, skill v1.3.1 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its five reference files"
jobs: [raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [comparison.md, coreyhaines31--pricing.md, cluster--alirezarezvani-pricing-skills.md, cluster--hormozi-offer-skills.md, ../../03-pet-marketing/price-increases-and-communication/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# monetizing-innovation (wondelai/skills)

## What it is

A pricing and packaging skill from Wondel.ai's book-framework pack, read at [github.com/wondelai/skills](https://github.com/wondelai/skills/tree/main/monetizing-innovation) (frontmatter, core principle, scoring, first framework section in full; the rest by outline). It distils *Monetizing Innovation* by Madhavan Ramanujam and Georg Tacke of Simon-Kucher.

## What it does

Helps decide what to charge and how to package before building or launching something: test willingness to pay early, avoid four classic monetization failures, segment customers by what they value, design tiers, pick a charging model, and communicate price using behavioural principles.

## Trigger conditions

Questions about how much to charge, which features go in which tier, free tier versus trial, whether to raise prices, or how to test a price early. Guarantees, bonuses and offer wording are routed to `hundred-million-offers`.

## Inputs and outputs

Input is a product or service concept, existing prices and whatever customer evidence exists. Output is advice plus, on request, a score out of 10 from an eight-row diagnostic with the failed rows named.

## Tools and connectors required

None.

## Method it encodes

Its central instruction is to "have the willingness-to-pay talk early": ask customers what price feels acceptable, expensive and prohibitive while the idea is still a concept, and let the answer shape what gets built. Customers cannot name a perfect price but reveal a range. When asking purchase likelihood on a five-point scale, count only the top answer and discount even that. Then: segment by value rather than demographics; build packages around features people will pay for and remove ones that put buyers off a bundle; choose a charging model deliberately instead of copying the industry; and monitor a launch against triggers agreed beforehand. The scoring bands describe the bottom of the scale as price set from costs or competitors, a one-size offer, and discounting from week one.

## Quality and depth

About 3,300 words, five reference files (four failures, monetization models, packaging tiers, willingness-to-pay conversations, case studies), worked examples and routing evals. The willingness-to-pay conversation guidance is its distinctive asset; no other pricing skill catalogued here tells the agent how to run that conversation. The statistic it leads with (72% of new products missing revenue targets) is quoted from the book without a link.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

Moderate. It is about new products, and most groomers price an existing service. It becomes useful at three moments: designing a membership or package, adding a new service (teeth cleaning, de-shed treatment, cat grooming, mobile visits), and segmenting clients. Segmenting by value is a real insight for groomers: convenience buyers (mobile, early drop-off, express), appearance buyers (breed trims, hand scissoring), and price buyers want different packages at different prices. The talk-to-ten-clients method is cheap and directly usable at checkout. Tier and model material aimed at software can be ignored. For raising the price of the existing menu, coreyhaines31's `pricing` rollout steps are more direct.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before launching a membership, ask ten regulars the three price questions and count only firm yeses.
- Split the menu by segment: an express or first-appointment premium for convenience buyers, a spa package for appearance buyers, a no-frills bath for price buyers.
- Remove add-ons from a bundle if they make the bundle look overpriced; sell them separately.

Example prompt: "I want to add a $25 teeth-brushing-and-breath add-on and a $119 'spa day' package. Write me a five-minute willingness-to-pay script to use with ten clients at pick-up, tell me how to read the answers, and which client segments each item is for."
