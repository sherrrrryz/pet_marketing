---
title: Waitlist and gap-filling automation — refilling cancelled and empty slots
domain: ai
type: ai-booking-and-scheduling
angle: waitlist-and-gap-filling
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, overbooking-and-buffers.md, capacity-math.md, prompts-and-templates.md, tools-and-vendors.md, metrics.md, ../no-show-prediction-and-prevention/backfill-workflow.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../../no-code-workflows/rebooking-reminder.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../mobile-route-optimization/_overview.md, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../../01-marketing/booking-funnel/waitlist-and-gap-filling.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Waitlist and gap-filling automation

A cancelled 9:30 doodle is $130 of table time that expires at 9:30. Gap filling is the process of selling that time again before it expires. This file covers the scheduling mechanics; why people cancel, deposits and risk scoring are in the sibling type [no-show-prediction-and-prevention](../no-show-prediction-and-prevention/_overview.md), including its [backfill workflow](../no-show-prediction-and-prevention/backfill-workflow.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Three kinds of empty time

See also the trade-side guide to [waitlists and filling gaps](../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md) and the funnel view in [booking-funnel/waitlist-and-gap-filling](../../../01-marketing/booking-funnel/waitlist-and-gap-filling.md).

| Kind | Cause | Notice | Best fill |
|---|---|---|---|
| **Cancellation gap** | Client cancels or reschedules | Hours to days | Waitlist match, then standby blast |
| **Structural hole** | Booking pattern leaves 30-45 unusable minutes | Visible days ahead | Small add-on services; prevent with booking display rules |
| **Soft day** | A whole day under-booked (weather, school holidays, a groomer's slow Tuesday) | 3-10 days | Rebooking pull-forward and targeted offers |

Each needs a different tool. Most software "waitlist" features only address the first.

## What the software actually does (checked December 2026)

The word "automatic" hides three levels. Know which your system does.

- **Level 1 — list only.** Staff keep a list and message people by hand. Mangomint's documentation says clients are not automatically notified when an opening appears ([Mangomint docs](https://www.mangomint.com/learn/intelligent-waitlist-notifications-and-automated-messages)).
- **Level 2 — staff alert.** A cancellation triggers an alert to your team that a waitlisted client fits. Gingr describes its waitlist this way, with staff confirming the booking ([Gingr blog](https://www.gingrapp.com/blog/how-gingrs-waitlist-feature-keeps-you-fully-booked); vendor description, page not re-fetched).
- **Level 3 — client notified automatically.** Square Appointments lets clients join from the booking page ("Don't see your preferred date or time? Join Waitlist"), and with **Send my clients a notification when an opening occurs** switched on it notifies them; it will not notify the same client twice within six hours. Plus and Premium plans only ([Square help](https://squareup.com/help/us/en/article/7923)). Acuity texts a booking link to waitlisted clients whose preferred time matches a cancelled slot ([Acuity help](https://help.acuityscheduling.com/hc/articles/45351314004109)). Fresha can offer the slot to one client at a time and move to the next if they do not book within a set window ([Fresha help](https://www.fresha.com/help-center/knowledge-base/calendar/169-send-waitlist-updates)).
- **MoeGo** lists an "Intelligent waitlist" on Growth plans and above ([MoeGo pricing](https://www.moego.pet/pricing?companyType=1)) and markets "automated gap filling" using waitlists and booking recovery ([MoeGo fill-slots page](https://www.moego.pet/grooming-software-fill-slots)). The public pages do not explain the matching logic or whether clients are messaged without staff action — not verified; ask for a demo of exactly what happens when a 9:30 cancels.

None of these check whether the waitlisted dog *fits* the freed time in the way a groomer would (a 150-minute doodle does not fit a 60-minute Yorkie cancellation). General schedulers match on service and time preference; fit by dog is your job, or your duration table's ([appointment-duration-estimation.md](appointment-duration-estimation.md)).

## The standby list: the tool most shops are missing

A waitlist is people who wanted a *specific* time. A standby list is people who will take *any* opening at short notice. For grooming, the standby list fills more gaps, because cancellations are random and standby clients are flexible.

Build it deliberately:

1. Add a tag or custom field **Standby** to client profiles, with sub-tags for flexibility: **Standby-AM**, **Standby-PM**, **Standby-anyday**, and for mobile, the client's zone.
2. Ask at every checkout and on the booking page: "Want an earlier appointment if one opens up? We'll text you — the first reply that's clear to book gets it." Record a written yes to marketing texts (a ticked box or a reply); no yes on file means you phone instead.
3. Record each standby pet's duration bucket (S/M/L and minutes) and its vaccine expiry date so you can filter. Offer times only if vaccines are current. When a client says yes, ask "Any change in health, or any bite, since last time?"; a person reviews any yes before you confirm.
4. Good standby candidates: retirees and remote workers, clients within 10 minutes of the shop, short-coat bath dogs (they fit any hole), and anyone due or overdue for rebooking.

Target size: about 10 standby clients per groomer (unsourced estimate). Fewer and you run out; many more and people stop responding because they never win.

## The 15-minute fill routine

When a cancellation comes in:

1. **Size the hole.** Minutes freed, groomer, time of day.
2. **Filter** standby and waitlist clients to dogs whose booked minutes are less than or equal to the hole and who are matched to that groomer. Drop anyone without texting consent and anyone on the [suppression list](../../risks-and-compliance/deceased-pet-and-suppression-list.md).
3. **Offer in waves.** Text the best three matches first (most overdue, highest ticket). Wait 10 minutes. Check for new STOPs, then widen to the rest. "First to reply" messages sent to 30 people annoy 29 of them.
4. **If it will not fill with a full groom, split it.** A 120-minute hole takes two bath-and-tidy dogs or one bath plus add-ons for dogs already in the building (teeth, deshed, paw treatment).
5. **Log it:** gap minutes, filled yes/no, source, time to fill ([metrics.md](metrics.md)).

Message template, only for clients with a written yes and no opt-out, 10 am to 7 pm Monday to Saturday, no legal holidays (adjust tone; more in [prompts-and-templates.md](prompts-and-templates.md)):

```
Hi [OWNER], it's [SALON]. A spot just opened for [PET] [DAY] at [TIME]
with [GROOMER]. Want it? Reply with any change in health, or any bite, since last time. First reply that's clear to book gets it. If unwell, call your vet instead.
Reply STOP to opt out.
```

Texting rules apply. Standby offers are sent to people who asked for them, which is the safest footing, but an offer of a slot is still marketing: keep written consent on file, honour opt-outs, and text only 10 am to 7 pm, Monday to Saturday. For a cancellation earlier in the morning, phone the best matches; see [TCPA and AI calls/texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Not legal advice.

## Where an LLM helps

- **Ranking candidates.** Paste the hole and an anonymized standby list; ask for the best five with reasons.

```
A [MINUTES]-minute opening just appeared [DAY] at [TIME] with groomer
[NAME] (handles up to [WEIGHT LIMIT] lb, not cats).
Below is my standby list: pet ID, size, coat, usual minutes, usual
groomer, days since last groom, usual ticket, availability tag.
Rank the 5 best candidates. Prefer: fits within the minutes, most
overdue, same groomer, higher ticket. If no single dog fits well,
suggest a combination of two shorter appointments. Explain each pick
in one line.
[PASTE LIST]
```

- **Finding soft days a week ahead.** Export next week's calendar, delete names, phones, emails, addresses and notes (keep client IDs), and ask which days are under 80% booked and which overdue clients fit them. Then pull those clients forward with a rebooking message rather than discounting; cadence logic is in [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md).
- **Automating the trigger.** If your software exposes cancellations through Zapier, a webhook or an API, a no-code workflow can post "gap opened" to a staff channel with the filtered candidates attached. Which grooming systems expose this is covered in [data and integrations](../../data-and-integrations/grooming-software-apis-and-integrations.md); the build pattern is in [no-code workflows](../../no-code-workflows/_overview.md). Keep a human pressing send until you trust the filter.

## Preventing structural holes

Refilling is second best to not creating holes.

- **Show fewer start times.** MoeGo's **Next Available Slot** display shows only the earliest opening per staff per day; **slot interval** controls spacing ([MoeGo help](https://help.moego.pet/en/articles/13603643-online-booking-grooming-availability-setting)). MoeGo also describes Smart Schedule as fetching the best availability and filling gaps ([MoeGo scheduling](https://moego.pet/scheduling)).
- **Anchor long dogs first.** Offer big and curly dogs only the first slot of the morning or the first after lunch; fill around them with short appointments.
- **Rebook at checkout** into the pattern you want ("Same time in six weeks?"), which stacks regulars into a stable template.
- **Mobile:** a filled gap in the wrong zone can cost more in driving than it earns. Offer gaps only to standby clients in that day's zone ([mobile-route-optimization](../mobile-route-optimization/_overview.md)).

## How much is refilling worth

Vendor claim, for context only: MoeGo's marketing page says 20-30% of appointments are lost to no-shows and cancellations and that filling one or two more slots a day adds 10-20% revenue; the page gives no source for either figure ([MoeGo](https://www.moego.pet/grooming-software-fill-slots)). Use your own numbers:

- Two-groomer salon, 12 appointments a day, 8% cancelled inside 48 hours = about 1 gap a day, 250 a year.
- Average ticket $80. Unfilled, that is $20,000 a year of expired table time.
- A standby routine that refills 50% recovers $10,000 of revenue; at 70%, $14,000. A salon on 50% commission keeps about $34 of each $80, so $4,300 to $6,000.
- Some gaps would refill without any routine. Count only the improvement on your current fill rate, and count a standby client only if the visit is extra rather than moved from next week.
- Cost: about 10 minutes a day of front-desk time plus texts. Waitlist features are included in plans many shops already pay for (Square Plus at $49/month per location, [pricing file](../grooming-software-ai-features/pricing-and-ai-add-on-costs.md); MoeGo Growth at $149/month per salon location).

## How a groomer makes money with this

- **Start a standby list today** with a tag and a checkout question. Aim for 10 clients per groomer within a month.
- **Turn on your software's waitlist, for opted-in clients only, and find out which level it is.** Before any client is on the list, add yourself, cancel a test appointment and watch what happens. If clients are not notified automatically, use the 15-minute routine.
- **Offer in waves of three**, most overdue first; it fills faster and protects goodwill.
- **Split holes you cannot fill** into baths and add-ons rather than leaving them empty; $45 beats $0.
- **Review soft days every Thursday for the following week** with an AI assistant and pull overdue regulars forward (text opted-in clients, phone the rest) at full price before considering any discount.
- **Track fill rate** ([metrics.md](metrics.md)). Moving from 20% to 60% of cancellation gaps refilled is 100 more dogs a year in the example above: roughly $8,000 of revenue, $3,400 kept by the shop.
