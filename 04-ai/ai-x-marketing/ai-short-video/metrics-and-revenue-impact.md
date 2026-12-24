---
title: Short video metrics, benchmarks and revenue impact for groomers
domain: ai
type: ai-short-video
angle: metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, playbook.md, by-business-type.md, hook-and-script-prompts.md, ../ai-marketing-analytics-and-reporting/_overview.md, ../../cost-and-roi/roi-formulas.md, ../../cost-and-roi/payback-ranking-of-use-cases.md, ../../../01-marketing/organic-social-short-video/benchmarks.md, ../../../01-marketing/marketing-analytics-attribution/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/_overview.md, ../../../02-pet-grooming/unit-economics/_overview.md, ../../../05-lead-conversion/general/lead-sources-and-intent/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics, benchmarks and revenue impact

Views are the number the apps show first and the one that matters least to a grooming business. This file gives the benchmarks worth knowing, the five numbers to track, and dollar math for three business models.

## Benchmarks (dated, with caveats)

| Metric | Figure | Source and caveat |
|---|---|---|
| Reel reach rate, accounts with 1,000-5,000 followers | 9.78% of followers per Reel; carousels 8.80%, images 7% | [Socialinsider](https://socialinsider.io/blog/instagram-reels-statistics/), 140,000 business Reels, Jan-June 2026. The Reel advantage reverses above about 50,000 followers |
| Reels engagement rate (by followers) | 0.48% in Q3 2026 | [Socialinsider](https://www.socialinsider.io/blog/instagram-reels-benchmarks/). Mostly larger brand accounts; small local accounts typically run higher |
| TikTok engagement rate | 2.60% in 2026, down from 3.70% in 2025 | [Colorlib](https://colorlib.com/wp/instagram-engagement-rate/), citing Socialinsider; secondhand |
| TikTok median views per post | About 500 regardless of posting frequency | [Buffer](https://buffer.com/resources/how-often-should-you-post-on-tiktok/), 11.4M posts. More posts raise the odds of an outlier, not the typical result |
| Posting frequency effect, TikTok | 2-5 posts/week: +17% views per post vs one a week; 6-10: +29%; 11+: +34% | Same Buffer study; correlational, vendor data |
| Posting frequency effect, Instagram | 3-5 posts/week: about 12% more reach per post than 1-2 | [Buffer](https://buffer.com/resources/how-often-post-social-media/); correlational |
| Average watch time per YouTube Short | 14.3 seconds | [Kapwing roundup](https://www.kapwing.com/resources/short-form-video-statistics-tiktok-reels-and-shorts-by-the-numbers-in-2026/); secondary compilation |
| Consumers who say AI video lowers brand trust | 36% | [Animoto via Business Wire](https://www.businesswire.com/news/home/20260121875037/en), 460 consumers, vendor survey |

What these mean for a groomer with 800 followers: a typical Reel reaches roughly 80-250 people, a typical TikTok gets a few hundred views, and that is normal. The business case rests on who those people are (local owners, existing clients and their friends), not on how many.

I found no credible published benchmark for bookings per grooming video. Vendor blogs profile groomers with large followings but the excerpts I saw gave no booking numbers ([MoeGo's Bark Avenue profile](https://www.moego.pet/blog/bark-avenue) is one such profile). Your own tracking is the only reliable source.

## The five numbers to track weekly

| # | Number | Where to find it | Why it matters | Healthy sign (unsourced rules of thumb) |
|---|---|---|---|---|
| 1 | Posts published | Count | The input you control | 3-5 a week, every week |
| 2 | Shares and sends per post | App insights | Local spread; owners sending the clip to family | Rising; any post above 2x your median is a format to repeat |
| 3 | Profile visits and link taps | Instagram / TikTok insights; booking-page analytics by referrer | Intent | Link taps rising month over month |
| 4 | Inbound DMs and comments asking to book or price | Manual tally | Leads | Each answered within one business hour, or between dogs if solo |
| 5 | New clients who say social or video | "How did you hear about us?" field in booking software or intake | The outcome | At least 1 a month by month 3 for a solo; 3+ for a salon |

Two diagnostic numbers to check monthly, not weekly: average watch time or retention on your top and bottom three videos (hook quality), and non-follower reach share (discovery).

**Setting up attribution in 15 minutes**

1. Add a required "How did you hear about us?" dropdown at booking: Google, Instagram, TikTok, Facebook, YouTube, referral from a client, drove by, vet/pet store, other.
2. Use a distinct booking link in each bio (a UTM-tagged link or a per-platform link from your link-in-bio tool) so the booking page's analytics show source.
3. Use a single DM keyword ("GROOM") in video calls to action and count how often it arrives.
4. Ask at first check-in if the field is blank. Verbal answers catch what forms miss.

Owners often see a video, then search your name on Google and book there. Expect video's contribution to be under-counted; the dropdown plus the verbal ask is the best correction available. Attribution methods are covered in [01 marketing analytics and attribution](../../../01-marketing/marketing-analytics-attribution/_overview.md).

## Monthly AI review prompt

```
Here is this month's table: date, platform, format, hook text, views, avg watch time, shares, saves,
profile visits, link taps, DMs. Below it: new clients this month by "how did you hear" answer.
1) Which 3 videos drove the most shares and profile visits relative to my median?
2) What do they have in common (format, hook style, breed, length)?
3) Which format should I stop?
4) Estimate new clients attributable to social and state how uncertain that is.
5) Give 5 video ideas for next month based on the winners.
Do not judge by views alone.
```

Reporting automation is covered in [AI marketing analytics and reporting](../ai-marketing-analytics-and-reporting/_overview.md).

## Revenue math

All inputs below are unsourced estimates chosen to be conservative. Replace them with your own. Lead-value method is in [05 groomer dollar math](../../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/_overview.md).

**Shared assumptions**

- 60% of new clients become regulars at 6 visits a year; 40% come once.
- Expected first-year revenue per new client = 0.6 x (6 x ticket) + 0.4 x ticket = 4 x ticket.
- Contribution margin on an added groom in an otherwise empty slot: 43% for a commission salon (45% commission plus payroll tax, supplies, card fee), 85% for a van (fuel, supplies, card fee), 93% for a home groomer. Owner-operator figures are before paying yourself. An add-on keeps about 50% in the salon.

| | 3-groomer salon | Solo mobile van | Home-based solo |
|---|---|---|---|
| Revenue now | $25,000/month, one groomer under-booked | 6 dogs/day x $110 x 21.7 days = about $14,300/month | 5 dogs/day x $70 x 21.7 days = about $7,600/month |
| Average ticket | $75 | $110 | $70 |
| Expected first-year revenue per new client (4 x ticket) | $300 | $440 | $280 |
| Videos per month | 20 | 12 | 12 |
| Time, AI-assisted (12 min each) | 4 h | 2.4 h | 2.4 h |
| Time cost | $100 (receptionist at $25/h) | Owner's evening time; $0 cash | Owner's evening time; $0 cash |
| Tools | $20 | $0 | $0 |

**Scenario table: new clients from video per month**

| Scenario | Salon | Mobile | Home |
|---|---|---|---|
| Low | 1 new client = $300 | 0.5 = $220 | 0.5 = $140 |
| Base | 3 = $900 | 2 = $880 | 1.5 = $420 |
| High | 6 = $1,800 | 4 = $1,760 | 3 = $840 |

These are first-year revenue created by one month of posting. Twelve months at the base case: salon $10,800, mobile $10,560, home $5,040 in first-year revenue from clients acquired that year. Kept after per-dog costs: about $4,600, $9,000 and $4,700, and only if there are open slots.

**Two smaller effects that do not need the algorithm**

- *Rebooking nudge.* The salon texts 20 featured owners who agreed to marketing texts (and have not opted out, and whose pet was not hurt or unwell) their clip with a rebook link. If that secures 2 rebooks a month that would otherwise have lapsed: 2 x $75 = $150 a month.
- *Add-on demonstration.* One de-shed or teeth-brushing video a month, also shown at the counter on a tablet. If add-on attach rises by 2 points on 333 monthly grooms at a $20 add-on: 333 x 0.02 x $20 = about $133 a month. Add-on strategy is in [02 add-ons and upsells](../../../02-pet-grooming/add-ons-upsells/_overview.md).

**Salon base case, monthly**

| Line | Amount |
|---|---|
| New-client first-year revenue | $900 |
| Rebooking nudge | $150 |
| Add-on lift | $133 |
| Total revenue effect | $1,183 |
| Kept: 43% of grooms, 50% of add-ons | about $520 |
| Cost (time $100 + tools $20) | $120 |
| Net contribution | about $400/month of posting, collected over the following year |

Break-even for the salon: $120 of cost divided by ($300 x 43%) = 0.9 new clients a month. If, after three months of steady posting, video is not producing one new client a month and no visible rebooking effect, cut it back to one post a week and put the time elsewhere. ROI method is in [cost and ROI: formulas](../../cost-and-roi/roi-formulas.md).

## The capacity check

New clients are worth this only if there is a slot to put them in.

- **Mobile van at 6 dogs a day with a waitlist**: extra demand adds no revenue by itself. Use video to (a) support a price increase, where $5 more on 130 monthly grooms is $650 a month, (b) attract clients in the neighborhoods you already drive to, replacing far-flung stops, and (c) hire. See [mobile route density marketing](../../../03-pet-marketing/mobile-route-density-marketing/_overview.md).
- **Home-based solo at 5 a day**: similar. The value is replacing low-ticket or difficult clients with better-fit ones and filling cancellations fast via stories.
- **Salon with an under-booked third groomer**: this is where acquisition math applies in full. An empty groomer-day is roughly 6 x $75 = $450 of lost revenue: about $195 to the salon and most of the rest to the groomer.

Capacity planning is in [02 capacity and scheduling](../../../02-pet-grooming/capacity-scheduling/_overview.md).

## What AI changes in this math

AI does not raise the revenue per video. It lowers the cost per video and makes consistency possible:

| | Without AI assistance | With AI assistance |
|---|---|---|
| Minutes per video | 35 | 12 |
| Salon monthly time for 20 videos | 11.7 h = $292 | 4 h = $100 |
| Realistic sustained cadence (unsourced judgment) | 1 a week, lapsing | 3-5 a week |
| Break-even new clients per month (time plus $20 of tools) | 2.4 | 0.9 |

## Red flags in your numbers

| Symptom | Likely cause | Fix |
|---|---|---|
| High views, no profile visits | Non-local or entertainment-only reach | Town name in hook and caption; local hashtags and geotag; stronger call to action |
| Profile visits, no link taps | Weak bio, no pinned "how to book" video | Fix bio; pin the three FAQ videos |
| Link taps, no bookings | Booking page friction or no availability shown | See [05 online booking flow](../../../05-lead-conversion/general/online-booking-flow/_overview.md) |
| DMs unanswered for a day | Hands busy | DM automation: [AI lead capture, chat and DM](../ai-lead-capture-chat-and-dm/_overview.md) |
| Reach suddenly drops on Instagram | Possible AI-label flag or recycled-content signal | Check account status; see [platform-ai-labels.md](platform-ai-labels.md) |

## How a groomer makes money with this

1. Add the "How did you hear about us?" dropdown and per-platform booking links today. Without them none of this can be measured.
2. Track five numbers in a note every Monday; run the monthly AI review prompt.
3. Compute your own break-even: monthly cost divided by (4 x your ticket x your margin). For most small groomers it is about one new client a month.
4. If you are at capacity, point video at price support and route density, not volume.
5. Give it 90 days of 3-5 posts a week before judging, then keep it, cut it to maintenance, or scale the winners with a small ad budget.
