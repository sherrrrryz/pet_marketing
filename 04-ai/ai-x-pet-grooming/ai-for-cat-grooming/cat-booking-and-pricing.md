---
title: Cat Booking and Pricing With AI - Slots, Settings, Quotes and a Duration Log
domain: ai
type: ai-for-cat-grooming
angle: cat-booking-and-pricing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, cat-intake-and-risk-screening.md, revenue-impact.md, ../../../02-pet-grooming/cat-grooming/services-and-pricing.md, ../../../02-pet-grooming/cat-grooming/cat-only-vs-mixed-salon.md, ../ai-booking-and-scheduling/smart-online-booking.md, ../ai-booking-and-scheduling/appointment-duration-estimation.md, ../ai-dynamic-pricing-and-quoting/instant-quote-tools.md, ../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Cat booking and pricing with AI

Before changing prices, check whether a cat hour beats a dog hour in your shop: [the math](cat-hour-versus-dog-hour.md).

Dog booking rules break on cats in three ways: weight does not predict time, the slot must avoid dog traffic, and coat condition cannot be priced remotely. Set those three rules by hand first. Then let software and AI apply them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1: make "cat" its own thing in your software

| Setting | What to do | Why |
|---|---|---|
| Pet type | Turn cats on only if you accept them | If off, no bot or form should offer them |
| Services | Separate cat services with their own minutes and price | Stops the dog price-by-weight table applying |
| Staff | Attach only trained cat handlers | Prevents auto-assignment to anyone free |
| Availability | Cat services only in cat slots | Keeps cats away from check-in rush |
| Confirmation | Request, then human approval | See [intake](cat-intake-and-risk-screening.md) |
| Deposit | Required on cat slots | Slots are few and hard to refill |

In MoeGo, help pages describe choosing accepted pet types under Online Booking > Settings > Availability, and say the same choice controls intake forms ([MoeGo wiki](https://wiki.moego.pet/pet-types-breed-behavior-vaccines), [booking preferences](https://wiki.moego.pet/online-booking-preferences/); search summary, and the pages differ on menu names). Whether availability can be limited by pet type as well as by service was not confirmed. If your software cannot do it, publish the cat services only on a separate staff calendar called "Cat room" that is open just for those hours. The general matching method is in [groomer-dog matching](../ai-booking-and-scheduling/groomer-dog-matching.md).

## Step 2: choose the slots

Start with two fixed quiet slots a week, back to back in [one block](quiet-cat-block.md), and move up only when they stay full ([models](../../../02-pet-grooming/cat-grooming/cat-only-vs-mixed-salon.md)). To find them, export three months of appointments and ask:

```
Here are 3 months of appointments: date, start, end, service, price, status.
Find the two weekly 2-hour windows with (a) the least revenue and (b) the
fewest dog arrivals and pickups within 30 minutes either side.
Show the numbers for the top 5 windows in a table. Do not recommend a
window with fewer than 8 weeks of data. List any rows you could not read.
```

Check the winner against what you know: a quiet Tuesday on paper may be when the dryer repair visits happen.

## Step 3: write the price wording the bot may use

The bot quotes a starting price and nothing about mats. The menu below copies the [02 starter menu](../../../02-pet-grooming/cat-grooming/services-and-pricing.md); replace it with yours.

```
FIRST ask if the cat is hurt or unwell, or has a mat round a leg, tail, ear or
neck, or sores, swelling, a bad smell or maggots. If yes, give no price or time.
Say "Please call your vet first" and alert [NAME].

CAT PRICES YOU MAY GIVE
Short-hair bath, dry, comb-out, nails: from $95, about 1 hour
Long-hair bath, blow-dry, comb-out, nails: from $135, about 1.5 hours
Lion cut with bath: from $165, about 1 hour 40 minutes
Nail trim: $25, about 10 minutes

Always say "from". After any price add: "The groomer checks her coat with
you before starting and you approve the final price."
Never estimate mats, pelting, extra handling or a second person.
Never give a cat the price of a small dog.
Never discount. If asked, say: "I can pass that to [NAME]."
If a service is not listed, say you will check.
```

**Example.** Owner: "How much to shave a really matted Persian?" Bot: "First, is any mat tight round a leg, the tail, an ear or the neck, or are there any sores, swelling, bad smell or maggots? If so, please see your vet first. If not, a lion cut with bath starts at $165. Matting is priced by the groomer after she's checked the coat with you, and nothing starts until you approve it. Shall I take a few details?"

This is also your protection. A business can be held to what its bot says ([hallucination and brand risk](../../risks-and-compliance/hallucination-and-brand-risk.md)).

## Step 4: hold the right amount of time

Use the published minutes as a starting point, then replace them with yours. Log each cat for two months:

| Date | Cat | Coat | Service | Mats 0-3 (groomer's score) | Second person min | Planned min | Actual min | Price | Stopped? |
|---|---|---|---|---|---|---|---|---|---|

Dictating the row after each cat is enough; see [voice notes to records](../ai-client-communication-and-records/voice-notes-to-records.md). At about 30 cats, run:

```
From this log, for each service and coat type give: count, median actual
minutes, 80th percentile minutes, average price, and price per actual hour.
Only report a group with 5 or more rows; mark the others "too few".
Flag services under $90 per hour. Do not use the log to predict whether
any individual cat can be groomed.
```

**Worked example (made-up log).** Long-hair baths: 9 cats, median 105 minutes, planned 90, price $135. That is $77 an hour against a $90 target. Two fixes: price at $158 (105 / 60 x $90, so list $160), or split out the blow-dry as a paid line. At 100 long-hair baths a year, $25 more each is $2,500 in sales. A shop paying 50% commission keeps about $1,025 of it after commission, payroll cost and card fee.

Thirty rows is a small sample. Treat it as a reason to look, and change one price at a time.

## Step 5: phone and chat routing

| Caller says | Agent does |
|---|---|
| "Do you do cats?" | Yes, days, starting price, offers to take details |
| Asks for a time | Asks the [intake questions](cat-intake-and-risk-screening.md) first. If no stop applies, offers two cat slots as *requested*, says a person confirms by [time] |
| Two or more cats | Takes details for each; person decides whether to book together |
| Matted or never groomed | Asks about mats round a leg, tail, ear or neck, sores, swelling, bad smell or maggots. Any yes: vet first, no slot, alerts a person. Otherwise takes details; person calls; holds the last slot of the block |
| Anything wrong with the cat now | [Stop A](cat-call-and-chat-flow.md): call a vet now; alerts a person at once |
| Any other question about health, medicine or safety | Hands to a person ([intake rules](cat-intake-and-risk-screening.md)) |
| No slot within 3 weeks | Offers the cat waitlist |

If you do not take cats, set the opposite rule and a named referral ([edge cases](../ai-receptionist-and-phone/grooming-edge-cases.md)).

## Waitlist and backfill

A cancelled cat slot cannot be filled by just any client. Keep a separate list with coat, service, minutes, notice needed and "reviewed by a person: yes". Only offer openings to cats already reviewed. Sensible fillers are regulars due soon and nail trims, which bill well when booked back to back. Text up to three clients who agreed to these texts, say "first clear YES gets it", ask "any change in health, or any bite, since last time?", and include your business name and "Reply STOP to opt out". Have a person confirm one and tell the others it has gone; the mechanics are in [waitlist and gap filling](../ai-booking-and-scheduling/waitlist-and-gap-filling.md).

## Mobile and home-based notes

- **Mobile:** a 90-minute cat plus 30 minutes of driving at $135 is $67.50 an hour. Tell the routing tool the true service time and add a trip fee before the bot quotes (existing clients: 30 to 60 days' notice and their written agreement).
- **Home-based:** with no dogs in the house, any slot can be a cat slot. State "one cat at a time, no dogs in the room" in the bot's facts only if it is always true.
- **Multi-location:** the bot must know which site takes cats. Chain-wide facts are a known failure ([mistakes](../ai-multi-location-and-franchise-ops/mistakes-and-failure-modes.md)).

## Where AI does not help

Surge pricing on cats is not worth it at two to ten cats a week. Photo-based matting quotes invite disputes. With fewer than about 30 logged cats, a notebook and your own memory beat any analysis.

## How a groomer makes money with this

- Move cats off weight-based pricing: today for new clients, after 30 to 60 days' notice for existing ones. A cat priced like a small dog earns less per hour than the dog it replaces.
- Hold the time cats really take, then reprice anything under your hourly target.
- Take a deposit on every cat slot and keep a reviewed waitlist.
- Offer the cat waitlist automatically. A wait longer than three weeks is your evidence for a third slot or a higher price.
