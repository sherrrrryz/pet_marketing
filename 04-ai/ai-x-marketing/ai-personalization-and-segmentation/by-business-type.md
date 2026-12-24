---
title: Segmentation by business type — salon, mobile, home-based, multi-location
domain: ai
type: ai-personalization-and-segmentation
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, small-list-limits.md, offer-matching.md, playbook.md, ../../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../../../03-pet-marketing/mobile-route-density-marketing/, ../../../02-pet-grooming/home-based-grooming/, ../../../02-pet-grooming/capacity-scheduling/, ../../../03-pet-marketing/price-increases-and-communication/, ../../../01-marketing/email-sms-marketing/by-business-type.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Segmentation by business type

The method is the same everywhere: score clients against their own cycle, sort them into a few groups, match an offer. What changes is which segments hold the money, how many you can support, and whether the goal is more grooms or better grooms. All business figures below are planning assumptions (unsourced estimate); replace them with your own.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The first question: do you have open capacity?

| Calendar state | What segmentation is for | Segments that matter |
|---|---|---|
| Open slots most weeks | Fill them with clients who already know you | Stretchers, New-not-returned, Lapsing, `flexible_day` |
| Full, with a waitlist | Improve the mix and protect the best clients | High-ticket regulars, `discount_only`, `no_show_risk`, low-ticket Occasional |
| Full on some days, empty on others | Move demand | `flexible_day`, Regulars on peak days who could move |

A fully booked groomer who runs a win-back campaign creates a problem, not revenue.

## Independent salon (3 groomers, about $35,000 a month)

Assumptions: $75 average ticket, 467 grooms a month, 650 active clients, about 85% of capacity used.

**Where the money is**

| Segment | Size | Lever | Monthly revenue at realistic response (the salon keeps about 43% of grooms, half of add-ons) |
|---|---|---|---|
| New-not-returned | ~70 | Second-visit sequence | 2 extra returns a month x $75 = $150 now, plus about $750 over the next year from those two |
| Stretchers | ~85 | Cycle-timed nudge with a real slot | 6 extra grooms = $450 |
| Lapsing | ~80 | Two-step win-back | 3 extra grooms = $225 |
| Regulars | ~205 | No discounts; add-on matched to coat | 8 extra $15 add-ons = $120, plus discounts not given |

**Salon-specific segments**

- **By groomer.** Clients attached to one groomer behave differently from clients who take anyone. Flag `preferred_groomer`. When a groomer leaves or cuts days, that flag is your at-risk list for that week, and a personal message from the owner goes out before the client hears it elsewhere.
- **By slot type.** Saturday-only clients are the most capacity-constrained. Offer them standing appointments first; offer weekday-flexible clients the fill slots.
- **By size and coat work.** Large double-coated dogs tie up a tub and dryer. If those slots are scarce, do not run de-shed promotions to Occasional large-dog owners in peak weeks.

**Staffing the reply.** Segmented sends produce replies in bursts. With a front desk, schedule sends for a staffed weekday morning. The routine is in [playbook.md](playbook.md).

## Solo mobile groomer (about $110 a groom, 6 dogs a day)

Assumptions: 5 days a week, about 129 grooms and $14,200 a month, 160 active clients, service area split into 4 zones by ZIP.

For a van, geography is a segment dimension that outranks RFM. Two dogs in the same street are worth more than two dogs 25 minutes apart, because drive time is unpaid.

**Zone-day segmentation**

1. Add a `zone` column (group ZIPs or neighborhoods into 3 to 5 zones).
2. Assign each zone a home day or two.
3. When a rebook nudge goes out (to clients opted in to marketing texts), offer only that zone's days: "It's Dana at [BUSINESS]. I'm in Oak Ridge on Tuesdays. I have the 17th at 9:00 or 1:00. Want one? Any health change or bite since last visit? We'll confirm once you reply. Reply STOP to opt out."
4. When a cancellation opens a slot, text `flexible_day` clients in that day's zone only, and only those opted in to marketing texts. Ask the same health and bite question.

**The value of one saved drive.** If tighter zoning saves 30 minutes of driving a day, that is 2.5 hours a week. One extra $110 groom a week from that time is about $473 a month, or $5,700 a year of revenue (about $4,800 after fuel and supplies). That exceeds anything a win-back campaign on 160 clients will produce.

**Mobile-specific segments**

| Segment | Rule | Action |
|---|---|---|
| Outliers | Clients outside all zones, or more than 20 minutes from the nearest other client | Travel fee (30 to 60 days' notice and written agreement for current clients), or move them to one fixed day a month, or refer out |
| Neighbors of regulars | Not a client segment, but each Regular in a dense zone is a referral source for that street | Leave-behind card and a "neighbor" referral credit |
| Multi-pet stops | 2+ pets | Highest revenue per stop; first pick of slots |
| Standing-appointment holders | Booked 6+ months ahead | Protect; never bump for a fill |

A solo operator has about 160 clients. Per [small-list-limits.md](small-list-limits.md), run three segments plus zones, and refresh quarterly. Route tooling is covered in [mobile-route-optimization](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md) and demand-side tactics in [mobile-route-density-marketing](../../../03-pet-marketing/mobile-route-density-marketing/).

## Home-based solo groomer (5 dogs a day)

Assumptions: $70 average ticket, about 105 grooms and $7,350 a month, 120 active clients, usually full.

At 120 clients, formal segmentation is mostly unnecessary. You know who is late. What is worth doing once or twice a year is a **ranking**, because a full home groomer grows income by changing who fills the five daily slots, not by adding slots.

**The once-a-year ranking**

Export 12 months of appointments and ask a chat assistant (prompt pattern in [llm-segmentation-from-a-csv.md](llm-segmentation-from-a-csv.md)):

```
Rank my clients by revenue per hour of my time over the last 12
months, using service duration where present and [90] minutes where
missing. Show for each: visits, average ticket, add-ons, no-shows
and late cancels, and whether they keep a standing appointment.
Then list the bottom 15 and the top 15.
```

What to do with it:

| Group | Action |
|---|---|
| Top 15 | Standing appointments, first pick of holiday dates, a hand-written note |
| Middle | Normal price increase, pre-book at pickup |
| Bottom 15 (low ticket, long time, no-shows) | Larger price increase (30 to 60 days' notice), deposit requirement (agreed in writing), or a stricter schedule. Some will leave and free slots for the waitlist |

**Dollar math.** If the bottom 15 clients average $55 for a 2-hour job and are replaced over a year by waitlist clients at $80, each of their roughly 6 visits a year gains $25: 15 x 6 x $25 = $2,250 a year with no extra hours. How to word the increase is in [price-increases-and-communication](../../../03-pet-marketing/price-increases-and-communication/).

AI cost for this business type: zero. A free-tier assistant once or twice a year is enough.

## Multi-location and franchise (3+ sites, 3,000+ clients)

Scale removes the small-list problem and creates three new ones: inconsistent data between sites, brand control over generated copy, and deciding what is set centrally.

**What becomes possible**

- Segments of several hundred, so testing big differences gives usable answers within one or two months.
- Vendor predictive features may clear their data minimums (see [small-list-limits.md](small-list-limits.md)).
- Per-location comparison: the same segment rules applied to every site show which location has a second-visit problem and which has a stretch problem.

**A location scorecard**

| Metric | Site A | Site B | Site C | Read |
|---|---|---|---|---|
| New clients returning within 1.3 cycles | 58% | 41% | 55% | B has a first-visit experience or checkout rebooking problem |
| Share of active clients who are Stretchers | 12% | 14% | 24% | C's reminders are mistimed or its calendar is too full to offer slots |
| Regulars' share of revenue | 61% | 57% | 44% | C depends on occasional traffic |
| `discount_only` share | 4% | 15% | 5% | B is over-promoting |

Numbers are illustrative. The value is in the comparison; a single salon has nothing to compare against.

**Central vs local**

| Set centrally | Left to the location |
|---|---|
| Segment definitions and the offer matrix | Which open slots to offer |
| Template library and brand voice | Personal messages to top clients and early warnings |
| Holdout rule and reporting | Replying to inbound texts |
| Consent handling, suppression lists | Setting `deceased` and do-not-contact flags |

**Cross-location rules.** A client who visits two sites is one client; deduplicate by phone number before scoring. If any copy of the record has an opt-out, the merged record keeps it, for every site. Franchisees may own their client lists under the franchise agreement, which limits what the franchisor can send; check the agreement. Operations detail is in [ai-multi-location-and-franchise-ops](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).

## Summary

| | Home-based | Mobile | Salon | Multi-location |
|---|---|---|---|---|
| Active clients | ~120 | ~160 | ~650 | 3,000+ |
| Segments to run | Ranking only | 3 plus zones | 4 to 6 | Full matrix |
| Refresh | Yearly | Quarterly | Monthly | Weekly or live |
| Main gain | Client mix at price increase | Drive time and density | Second visits, shorter cycles, fewer discounts | Finding the weak location |
| AI spend | $0 | $0 to $20 | $20 | Platform budget |

## How a groomer makes money with this

1. Answer the capacity question first. Open slots: go after Stretchers and second visits. Full book: rank clients and change the mix.
2. Salon: add a `preferred_groomer` flag and use it the day a groomer's schedule changes.
3. Mobile: add a `zone` column and offer each client only their zone's days. Price or reschedule outliers.
4. Home-based: run the revenue-per-hour ranking once a year and tie it to your price increase.
5. Multi-location: apply identical segment rules everywhere and read the scorecard monthly; fix the worst location's specific problem instead of launching a chain-wide promotion.
