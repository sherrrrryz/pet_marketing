---
title: Total cost comparison - three-year cost of built-in, off-the-shelf, no-code, freelancer, agency and custom AI for a grooming business
domain: ai
type: build-vs-buy
angle: total-cost-comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, decision-framework.md, option-comparison.md, hiring-an-ai-agency-or-freelancer.md, by-business-type.md, ../cost-and-roi/hidden-costs.md, ../cost-and-roi/roi-formulas.md, ../tools-landscape/voice-and-chat-agents.md, ../tools-landscape/automation-platforms.md, ../tools-landscape/recommended-stacks-by-budget.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/missed-call-economics.md, ../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../01-marketing/marketing-budgeting-planning/roi-and-payback-rules.md, ../../05-lead-conversion/general/missed-calls-and-after-hours/revenue-impact.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Total cost comparison

The sticker price is the smallest part of the cost of most AI setups. This file prices the same job five ways over three years, including your own hours, and converts each into "grooms per month to break even". It also carries this folder's numbers and revenue-impact content, so there is no separate benchmarks file.

Method and the general list of hidden costs belong to [cost-and-roi](../cost-and-roi/hidden-costs.md); this file applies them to the build-vs-buy choice only.

## Assumptions (change them to yours)

| Item | Value | Basis |
|---|---|---|
| Salon | 3 groomers, $35,000 a month, about 440 grooms at $80 | Domain standard example |
| Contribution per extra groom | $34 salon ($80 ticket), $109 van ($125 stop), $70 home ($75 ticket) | Models in [unit economics](../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md); van and home are before paying yourself |
| First-year value of a new client | $156 salon, $501 van, $322 home | [cost-and-roi](../cost-and-roi/roi-formulas.md); includes the first visit |
| Owner's hour | $40 | Unsourced estimate; use what an hour of your grooming or admin time is worth |
| Horizon | 36 months | Long enough to include one rebuild and two renewals |
| Subscription price creep | 8% a year | Planning figure from [hidden costs](../cost-and-roi/hidden-costs.md), which cites a 7.8% median |
| Vendor prices | Ranges from [tools-landscape](../tools-landscape/_overview.md), as of Dec 2026 | Linked, not re-cited |

## Price anchors for the build options

Freelancer and agency prices, with sources, are in the [hiring guide](hiring-an-ai-agency-or-freelancer.md); developer prices for custom builds are in [custom development](custom-development-and-ai-built-apps.md). Nearly all come from sellers' own pages, so read them as asking prices. Voice platform usage is about $0.08-0.13 a minute all-in on Vapi and $0.07-0.44 on Retell ([voice-and-chat-agents.md](../tools-landscape/voice-and-chat-agents.md)).

No source gave a reliable "maintenance as a percent of build cost" figure. The 20% a year used for custom software is my own planning number (unsourced estimate).

## Worked example 1: answering missed calls at the salon

The job: 90 missed calls a month, 36 from new callers, average handled call 2.5 minutes.

| Option | Cash, 36 months | Your hours, 36 months | Three-year true cost | Per month | Grooms per month to break even ($34) |
|---|---|---|---|---|---|
| 1. Built-in missed-call text-back | $0 | 2 setup + 0.5 a month = 20 | $800 | $22 | 0.7 |
| 2. Off-the-shelf AI receptionist at $129 | $5,025 with 8% creep | 6 setup + 2 a month = 78 | $8,145 | $226 | 6.7 |
| 3. No-code build on a voice platform | $1,764 (usage $27 + number $2 + automation $20 = $49 a month) | 20 build + 3 a month = 128 | $6,884 | $191 | 5.6 |
| 4a. Freelancer build, you own it | $1,500 build + $1,764 usage + $3,600 upkeep (2 hours a month at $50) + $750 one rebuild = $7,614 | 1 a month = 36 | $9,054 | $252 | 7.4 |
| 4b. Agency, low retainer | $2,000 setup + $500 x 36 = $20,000 | 0.5 a month = 18 | $20,720 | $576 | 16.9 |
| 4c. Agency, the Upwork-listing price | $2,500 + $750 x 36 = $29,500 | 18 | $30,220 | $839 | 24.7 |
| 5. Custom voice agent | $50,000+ before the first call | large | $50,000+ | $1,400+ | 41+ |

Arithmetic for row 2: $129 x 12 = $1,548 in year one, $1,672 in year two, $1,806 in year three, total $5,025; plus 78 hours x $40 = $3,120. Row 3 usage: 90 calls x 2.5 minutes = 225 minutes x $0.12 = $27.

**What the recovered calls are worth.** At a one-in-eight recovery of 36 new callers (clients who would not have called back), 4.5 first bookings x $34 = $153 a month on first visits, or 4.5 x $156 = $702 counting each client's first year. All of it needs open slots; with a full book every row is a loss. The lifetime math is in [missed-call economics](../ai-x-pet-grooming/ai-receptionist-and-phone/missed-call-economics.md).

- Built-in text-back returns more than twice its true cost on first visits even if it recovers only a third of what a voice agent would ($51 against $22).
- Off-the-shelf, no-code and freelancer builds all lose money on first visits alone and return about three times their cost over the clients' first year ($702 against $191-252).
- An agency needs 17-25 recovered grooms a month on first visits, which is half to two-thirds of every new caller who was missed. Counting the first year, the $500 retainer clears by about $126 a month and the listing price loses $137. Neither passes the 3x test.

**The finding that surprises people:** building it yourself (row 3) saves only $35 a month against buying (row 2), and costs 50 more hours over three years. The sticker gap is $80 a month; your hours close most of it. Buy, unless you enjoy the work.

## Worked example 2: lead form to instant text reply

The job: 60 web and Facebook leads a month; reply within a minute with a booking link; log to a sheet; alert the owner.

| Option | Cash, 36 months | Your hours | Three-year true cost | Per month |
|---|---|---|---|---|
| 1. Built-in (online booking form auto-reply, if your software has it) | $0 | 1 | $40 | $1 |
| 3. No-code build | $720 (automation plan at $20) | 3 build + 0.5 a month = 21 | $1,560 | $43 |
| 4a. Fixed-price freelancer | $300 build + $720 platform + $600 upkeep (1 hour a quarter at $50) | 0.25 a month = 9 | $1,980 | $55 |
| 4b. Agency retainer at $500 | $18,000+ | 18 | $18,720+ | $520+ |

Value: if an instant reply lifts lead-to-booking by 5 percentage points (unsourced estimate), that is 3 bookings x $34 = $102 a month of first-visit contribution, 2.4 times the no-code cost and 1.9 times the freelancer cost, and 3 x $156 = $468 over the clients' first year. This is the classic good build: small, specific, no product does exactly it, and the cost is trivial. Recipe: [lead-form-to-booking](../no-code-workflows/lead-form-to-booking.md).

## Worked example 3: mobile van, DIY vs product for DMs

15 Instagram DMs a week; the owner replies four hours late while driving.

| Option | Per month, true cost | Break-even at $109 a stop |
|---|---|---|
| Platform saved replies and FAQ (built-in) | About $1 (1 hour setup, spread over 36 months) | 0.01 |
| DM bot at $29-39 (not verified), 4 setup hours, 1 hour a month | About $73-83 | 0.7-0.8 |
| Freelancer-built bot in your own account, $400 build, same subscription, 0.5 hours a month | About $60-70 | 0.6 |

One extra booked van stop a month pays for either paid route. The freelancer saves you 4 hours once; whether that is worth $400 depends only on what else you would do with a half-day.

## The same numbers as a share of revenue

| Option (missed-call job) | Per month | Home solo $7,500 | Mobile $12,500 | Salon $35,000 | 4 locations $140,000 |
|---|---|---|---|---|---|
| Built-in | $22 | 0.3% | 0.2% | 0.1% | under 0.1% |
| Off-the-shelf | $226 | 3.0% | 1.8% | 0.6% | 0.6% (x4 = $904) |
| No-code | $191 | 2.5% | 1.5% | 0.5% | 0.5% |
| Freelancer build | $252 | 3.4% | 2.0% | 0.7% | 0.2% if one build serves all four |
| Agency | $576-839 | 7.7-11.2% | 4.6-6.7% | 1.6-2.4% | 0.4-0.6% |

Against the 0.5-1.5% tool budget in [recommended stacks](../tools-landscape/recommended-stacks-by-budget.md): a home-based solo cannot afford anything above built-in for this one job; a single salon can afford any option except an agency; an agency or custom build only fits inside the budget at group scale. That one table is most of the build-vs-buy answer.

## Costs that differ by option (beyond the general list)

| Cost | Hits hardest | Size |
|---|---|---|
| Rebuild when an app changes its connector or your grooming software changes its emails | No-code, freelancer | 2-10 hours, about once every 12-24 months (unsourced estimate) |
| Finding a second freelancer when the first disappears | Freelancer | Often a full rebuild: budget 50% of the original price |
| Usage spikes (a spam-call day, a viral post) | Voice platforms, agencies that pass usage through | Set a spend cap on day one |
| Text-messaging registration and carrier fees when you send from your own number | No-code, freelancer, custom | Small monthly fees plus a registration step; amounts unverified - check your texting provider |
| Retainer inertia | Agency | The retainer continues after the build is done; $500 x 24 unneeded months = $12,000 |
| Maintenance of code | Custom | Plan 20% of build cost a year (unsourced estimate) |
| Paying twice | Built-in upgrade plus an off-the-shelf tool for the same job | The lower of the two prices, every month |

## A 10-minute calculator

For any option, fill in:

1. Monthly subscription + average usage = ___
2. One-time cash (build, setup fee) / 36 = ___
3. Your hours: (setup hours / 36 + monthly hours) x your hourly value = ___
4. Rebuild allowance: 10% of lines 1-3 for no-code and freelancer builds = ___
5. True monthly cost = sum of 1-4
6. Break-even grooms = line 5 / your contribution per groom (ticket minus groomer pay, supplies and card fee: about 43% of the ticket in a commission salon, 87% in a van, 94% at home)
7. Pass if measured value is at least 3 x line 5.

A prompt that runs this for you is in [prompts-and-templates.md](prompts-and-templates.md).

## How a groomer makes money with this

- **Price your own hours.** Most "cheap" builds stop being cheap at $40 an hour. If you groom, your hour is worth at least the contribution of the dog you did not groom.
- **Run the calculator on the one job you are considering,** for the two most plausible options, before you call a vendor or a freelancer.
- **Expect built-in to win on cost every time it exists.** A $22 true cost against $190-250 is not close; test the built-in version for 30 days first.
- **Treat buy vs self-build as a preference, not a saving.** The three-year gap is about $35 a month on the phone example. Choose by who you want fixing it on a Saturday.
- **Refuse retainers at single-location scale.** At 90 missed calls a month no agency price in the Dec 2026 search breaks even on first visits, and none returns three times its cost over a year.
- **Small glue builds are the exception that pays:** $43-55 a month true cost against about $102 of first-visit contribution in the lead-form example.
