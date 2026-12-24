---
title: Win-back campaigns for lapsed grooming clients
domain: pet-marketing
type: reminders-email-sms-winback
angle: win-back-campaigns
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, rebook-nudge-templates.md, benchmarks.md, revenue-impact.md, ../rebooking-and-retention/_overview.md, ../grooming-offers/_overview.md, ../how-owners-choose-and-switch-groomers/_overview.md, ../price-increases-and-communication/_overview.md, ../customer-segments-and-high-value-clients/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Win-back campaigns for lapsed grooming clients

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Define "lapsed" by interval, not by a fixed number of days

A 90-day rule misclassifies both ways: a 4-week doodle is long gone at 90 days, a 12-week lab is on time. Use the dog's own interval.

| Status | Definition | Action |
|---|---|---|
| Due / slightly overdue | Up to 25% past interval | [Rebook nudges](rebook-nudge-templates.md) |
| **Lapsing** | 25% to 100% past interval (6-week dog at 7.5 to 12 weeks) | Win-back stage 1 and 2 |
| **Lapsed** | 2x interval up to about 6 months | Win-back stage 3 |
| **Lost / dormant** | 6 to 18 months | One "last call", then at most two broadcasts a year |
| Archive | 18 to 24+ months | Stop messaging; in Canada implied consent expires two years after the last purchase ([CRTC guidance](https://crtc.gc.ca/eng/com500/guide.htm)) |

These statuses decide which message to send. The monthly lapsed KPI in [rebooking metrics](../rebooking-and-retention/metrics.md) counts from 1.5x interval with nothing booked, so it includes the later part of "Lapsing".

The 25% trigger comes from the [Franpos grooming campaign guide](https://franpos.com/pet-grooming-marketing-campaigns). Human-salon software generally flags clients at 90 to 180 days, and Zenoti says a 90-day no-visit filter typically surfaces 20 to 40% of a salon's database ([Zenoti](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients), no source given for that range). MoeGo's own campaign examples filter at 45+ days for gap-filling texts and 60+ days for re-engagement email ([MoeGo, Dec 2025](https://www.moego.pet/blog/5-email-sms-templates)). If your software only supports a day count, use 60 days for 4 to 6 week dogs and 120 days for everyone else.

## What results to expect

| Source | Result | Caveat |
|---|---|---|
| [Franpos](https://franpos.com/pet-grooming-marketing-campaigns) | 5 to 12% of lapsed clients return from a two-touch sequence; results take 60 to 90 days to show | Vendor estimate, grooming-specific |
| [Zenoti case study, QQ Nails and Spa](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients) | 18% of an inactive list returned over a three-month campaign (1,139 guests); 31% of those came back a second time | Nail salon, vendor case study |
| [MoeGo, Dec 2025](https://www.moego.pet/blog/5-email-sms-templates) | A gap-filling text to lapsed clients reported a 50% reply rate and 25% instant bookings | Single anecdote, small targeted list |

Planning numbers: **conservative 5%, base 10%, strong 18%** of the lapsing-and-lapsed list returning within 90 days. Some of them were coming back anyway. The [revenue model](revenue-impact.md) takes off 5 points for that (unsourced estimate), so plan on 0%, 5% and 13% **extra**. To find your own figure, leave one lapsed client in ten unmessaged and compare. Note the Zenoti detail that under a third of recovered clients came back a second time: a win-back is only worth it if the returning visit ends with a rebook.

## Before you send: clean the list

1. Remove deceased pets, clients who moved, clients you fired, and anyone with an unresolved complaint (handle those by phone; see `../client-experience-as-marketing/_overview.md`).
2. Remove anyone without marketing consent for the channel ([compliance-pointer.md](compliance-pointer.md)).
3. Tag the likely reason if you know it: price increase, groomer left, bad experience, moved to mobile, seasonal-only owner, no reason known.
4. Take out any pet last known to be ill or hurt. Phone and ask how it is, with no offer.
5. Sort by past annual spend. The top 20% get a personal text or call from the groomer, not automation.

## The sequence

Adapted from Franpos (email, then text on day 5, then stop) and Zenoti's staged offers (no offer first, soft offer next, meaningful offer at 90+ days, strongest or removal at 180+).

| Stage | When | Channel | Offer | Goal |
|---|---|---|---|---|
| 1. Soft nudge | 25% past interval | Email (with the dog's last photo) | None | Remind and make booking easy |
| 2. Personal text | 5 days later | SMS, signed by the groomer | None, or two held times | Get a reply |
| 3. Value-add | 2x interval (or about 90 days) | Email + SMS | Free add-on (not a discount) | Remove the last bit of friction |
| 4. Last call | About 6 months | Email, then one SMS | Strongest offer, or a plain "should we keep your file?" | Recover or cleanly close |
| Then | | | | Stop. Move to dormant |

Stop after two touches per stage. Zenoti and Franpos both advise against blanket percentage discounts because they teach clients to wait; Zenoti suggests a complimentary add-on costing $5 to $15 in product with a perceived value of $20 to $35 ([Zenoti](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients)), and Franpos says to attach any discount to an add-on rather than the groom price ([Franpos](https://franpos.com/pet-grooming-marketing-campaigns)).

Good grooming add-on offers: free nail grind upgrade, free blueberry facial, free teeth brushing, free de-shed treatment for double coats, "matted-coat amnesty" (no dematting surcharge this visit). The last two take real groomer time you still pay for, so cap how many you give each month. Offer structures in general: `../grooming-offers/_overview.md`.

## Templates

**If a reply says the pet is ill or hurt:** phone, say vet first, and offer no slot or add-on until it is well. If it mentions a bite, the owner phones before any time is given. If it began soon after a visit to you, follow the [incident steps](../crisis-and-incident-communication/incident-response-playbook.md).

End every email with a footer: business name, postal address, phone and an unsubscribe link ([footer](../marketing-compliance-and-legal/email-can-spam-casl.md#footer-template)).

**Stage 1 email**
> Subject: We miss [Pet Name]
>
> Hi [Owner Name],
>
> It's been [X] weeks since we saw [Pet Name] (that's [him/her] on [Last Visit Date]; photo below). No pressure at all; just making sure [he/she] hasn't slipped off the calendar. If [he/she] is ill or hurt, please see your vet first and let me know.
>
> Openings with [Groomer Name] this week and next: [Booking Link]
>
> If something about the last visit wasn't right, hit reply and tell me. I read every one.
>
> [Owner/Groomer Name], [Salon Name]
>
> [Business Name], [postal address] · [Unsubscribe link]

**Stage 2 SMS**
> Hi [Owner Name], it's [Groomer Name] from [Salon Name]. Was thinking about [Pet Name], it's been [X] weeks! Any change in [his/her] health, or any bite, since then? If not, I have [Day] [Time] or [Day] [Time]. Reply 1 or 2. If [he/she] is ill or hurt, please see your vet first. Reply STOP to opt out.

**Stage 3 SMS (value-add)**
> [Salon Name]: [Pet Name]'s overdue for some pampering. Book any groom by [Date] and the [nail grind + teeth brushing] is on us. [Booking Link] If you see sores, swelling or a mat right round a leg, tail, ear or neck, or notice a bad smell, please see your vet first. Reply STOP to opt out.

**Stage 3 email, matted-coat amnesty (doodles and long coats)**
> Subject: No judgment, no dematting fee
>
> Hi [Owner Name],
>
> Life gets busy and coats get away from people. If [Pet Name] has gone a bit long, bring [him/her] in before [Date] and we will waive the dematting surcharge. If you see sores, swelling or a mat right round a leg, tail, ear or neck, or notice a bad smell, please see your vet first. If the coat needs to come short for comfort, we will ask for your OK before we cut.
>
> [Book [Pet Name]] (button)
>
> [Business Name], [postal address] · [Unsubscribe link]

**Stage 4 "keep your file?" email**
> Subject: Should we keep [Pet Name]'s file open?
>
> Hi [Owner Name],
>
> We haven't seen [Pet Name] since [Last Visit Date], so I'm tidying our client list. If you'd like to stay with us, book here by [Date] and your next visit includes a free [Add-On]: [Booking Link].
>
> If you've found another groomer or things have changed, no hard feelings. A one-line reply telling me why would genuinely help.
>
> [Signature]
>
> [Business Name], [postal address] · [Unsubscribe link]

**Reason-specific versions**

| Reason | Angle | Line to use |
|---|---|---|
| Left after a price increase | Offer a cheaper service, not a cheaper price | "If full grooms every 6 weeks is a stretch, a bath-and-tidy between full grooms keeps [Pet Name] comfortable for $[Price]." |
| Their groomer left | Introduce the new groomer (never to a former booth renter's clients) | "[New Groomer] has [X] years with [breed type] and has [Pet Name]'s notes and clip card." |
| Bad experience | Phone, not automation | "I'd like to make it right. Can I call you?" |
| Seasonal-only owner | Accept the pattern, book it early | "You usually bring [Pet Name] in before summer. Want me to pencil in [Month]?" |
| Went to a mobile groomer or big box | Compete on what you do differently | See `../how-owners-choose-and-switch-groomers/_overview.md` |

## The win-back call (top 20% by spend)

> "Hi [Owner Name], it's [Groomer Name] from [Salon Name]. I was going through my book and realized I haven't seen [Pet Name] since [Month]. I wanted to check in. Is everything okay with [him/her]? Any change in health, or any bite, since then?"
>
> (Listen. If the pet is ill or hurt, suggest the vet and offer no slot. If there was a bite, take the details and give no time until the owner decides. If it has died, say sorry and stop all messages. If there was another problem, apologize and fix it. If not:) "I'd love to get [him/her] back on the schedule. I have [Day] at [Time]. Should I put you down?"

Ten calls take about 30 minutes. At a $90 ticket and 8 visits a year, each recovered regular is worth about $720 a year in sales.

## Monthly routine

1. First Monday: export clients newly past 25% of interval last month. Clean the list.
2. Send stage 1. Calendar stage 2 for five days later.
3. Same day: send stage 3 to anyone who hit 2x interval, stage 4 to anyone who hit 6 months.
4. Call the top-spend lapsed clients.
5. Log returns for 90 days. Record the reason for every reply.

## How a groomer makes money with this

- Run the cleaned two-touch sequence monthly. A 300-name lapsed list at a 10% return, 2.5 visits each in the following year and a $90 ticket is 30 x 2.5 x $90 = $6,750 of sales. If half of those clients would have come back anyway, the campaign earned $3,375 of it, before groomer pay.
- Make sure each returning client leaves with the next appointment booked; without that, expect two-thirds to lapse again.
- Use add-on offers that cost you $5 to $15 rather than 20% off a $90 groom ($18).
- Read the replies. The reasons people give are free churn research; feed them into `../rebooking-and-retention/_overview.md`.
