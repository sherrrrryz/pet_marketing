---
title: AI growth agent for groomers - pricing and unit economics
domain: ai
type: ai-growth-agent-opportunity
angle: pricing-and-unit-economics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, revenue-impact.md, market-size-and-segments.md, go-to-market.md, ../cost-and-roi/_overview.md, ../tools-landscape/_overview.md, ../../02-pet-grooming/unit-economics/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Pricing and unit economics

What to charge, what a shop costs to serve, and whether the business works. Vendor input prices are from Dec 2026 search results; volumes, support time, churn and acquisition cost are unsourced estimates to be replaced by pilot data.

## Proposed price list

| Plan | Price a month | Includes | Value case ([revenue impact](revenue-impact.md)) |
|---|---|---|---|
| Home solo | $39 | Weekly brief, rebooking, cancellation fill, self-serve | $399 with open capacity; $186 full book |
| Mobile | $99 | Above plus text reply to new enquiries, per van | $1,277 with open slots |
| Salon | $149 | Above plus add-on offers, up to five groomers | $650; the rebooking-and-cancellation core alone is $259 |
| Multi-location | $199 per unit | Salon plus roll-up reporting | About $650 per location, or 3.3 times the fee; price is hard to defend |

Rules: month to month; no setup fee at launch; a stated message cap that stops instead of billing overage; 30-day pilot judged on named bookings. For a salon that only wants the core, even $99 is hard to justify, because $259 of value is 2.6 times that fee. Discount the pilot or guarantee it. The full salon plan returns 4.4 times $149 in the base case but only 1.6 times in the cautious one ($233), so expect churn and test a lower price.

**Pay per booking?** It matches the promise, but invites disputes over who would have booked anyway and makes revenue lumpy. Keep the flat fee and offer a guarantee: if attributed contribution in a month is below the fee, that month is free. Attribution follows the rule in [the MVP](product-concept-and-mvp.md).

## Input prices

| Input | Price | Source |
|---|---|---|
| US SMS | $0.0083 per segment plus carrier fees (about $0.0035 to $0.0045 on AT&T, T-Mobile and Verizon) | [Twilio](https://www.twilio.com/en-us/sms/pricing/us); [Bandwidth](https://www.bandwidth.com/support/en/articles/12823178) for carrier fees |
| 10DLC registration | One-time brand fee ($4.50 for sole-proprietor and low-volume brands) and $15 campaign vetting; campaigns about $1.50 to $10 a month | [Twilio help](https://help.twilio.com/articles/1260803965530-What-pricing-and-fees-are-associated-with-the-A2P-10DLC-service-), per search summary; confirm in the Twilio Console |
| Language model | $2 input and $10 output per million tokens (Claude Sonnet 5) | [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing), per search summary; cheaper small models exist |
| Voice, if added later | Plan on $0.09 to $0.13 a minute; all-in quotes run higher, to about $0.31 | [Telnyx](https://telnyx.com/pricing/voice-ai-agents), [CloudTalk on Retell](https://www.cloudtalk.io/blog/retell-ai-pricing/); third-party and competitor figures |

## Cost to serve one shop a month

Assumes about $0.0125 per text segment all-in and about $0.013 per model action (4,000 input and 500 output tokens).

| Cost | Salon | Mobile | Home |
|---|---|---|---|
| Texts (800 / 250 / 120 segments) | $10 | $3 | $1.50 |
| Model (600 / 200 / 100 actions) | $8 | $3 | $1.50 |
| Number and campaign fees | $8 | $8 | $8 |
| Hosting and monitoring | $3 | $3 | $2 |
| Human support (60 / 45 / 15 minutes at $30 an hour) | $30 | $22.50 | $7.50 |
| Card processing, about 3% | $4.50 | $3 | $1.20 |
| **Total** | **$63.50** | **$42.50** | **$21.70** |
| **Gross margin at list** | **57%** | **57%** | **44%** |

Support is the largest line, not the model. Cutting it in half lifts salon margin to 67%. Onboarding is extra: at three hours a shop, $90 once.

## Lifetime value against acquisition cost

| | Salon | Mobile | Home |
|---|---|---|---|
| Monthly gross profit | $85.50 | $56.50 | $17.30 |
| Monthly churn assumed | 4% | 4% | 7% |
| Expected lifetime | 25 months | 25 months | 14 months |
| Lifetime gross profit | about $2,100 | about $1,400 | about $250 |
| Maximum acquisition cost at 3:1 | $700 | $470 | $80 |

A salon acquired for $600 pays back in about seven months. A home groomer cannot bear any sales effort. At 5% monthly churn instead of 4%, salon lifetime profit falls to $1,710.

## Scale check

The three-year obtainable target in [market size](market-size-and-segments.md) is 1,200 shops, about $1.4m of annual recurring revenue at a $100 blend. At a 55% margin that is about $0.79m of gross profit a year, which supports a team of perhaps three to five after marketing (unsourced estimate). It is a bootstrapped or small-seed business. Outside capital needs adjacent trades or payments revenue.

## What would break the model

- Support time above two hours per salon a month: margin falls to about 37%.
- Churn of 8%: salon lifetime profit halves.
- A booking vendor bundling the same feature free: price falls toward the cost of a $20 assistant.
- Selling to full books: no value, fast churn.

## How a groomer makes money with this

1. **Pay no more than a third of the contribution you can name,** the same pass mark as the pilot. At $34 a dog, a $149 fee needs about 14 extra dogs a month; at $109 a van needs 3 for $99.
2. **Know your break-even dogs:** $149 / $34 = 4.4 salon; $99 / $109 = 0.9 van; $39 / $70 = 0.6 home. Break-even is the floor, not the reason to buy.
3. **Ask what happens at the message cap** and refuse open-ended overage.
4. **Refuse annual prepayment** until three months of ledger show named bookings.
