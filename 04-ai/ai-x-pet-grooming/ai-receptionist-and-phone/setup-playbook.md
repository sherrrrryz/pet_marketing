---
title: Setup playbook — from call audit to a live AI receptionist in a week
domain: ai
type: ai-receptionist-and-phone
angle: setup-playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, vendor-comparison.md, call-flow-and-script-design.md, grooming-edge-cases.md, measuring-recovered-revenue.md, mistakes-and-failure-modes.md, voice-vs-text-back.md, ../../no-code-workflows/missed-call-text-back.md, ../../adoption-roadmap/first-week-quick-wins.md, ../../risks-and-compliance/compliance-checklist.md, ../../data-and-integrations/connecting-tools.md, ../../../01-marketing/booking-funnel/new-client-intake.md, ../../../01-marketing/booking-funnel/online-booking-ux.md, ../../../05-lead-conversion/general/missed-calls-and-after-hours/after-hours-playbook.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Setup playbook

Total effort: about 4-6 hours of owner time spread over a week, then 20 minutes a week. No technical skill needed for a ready-made agent with link-texting.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Day 1: audit your calls (45 minutes)

1. Export or screenshot 30 days of call history from your carrier app, VoIP app (Quo, RingCentral, Google Voice) or grooming software phone feature.
2. Count: total inbound calls, calls not answered during open hours, calls outside open hours.
3. Listen to or read your last 20 voicemails and tag each: new booking, existing booking, question, spam.
4. Write down your current voicemail-to-callback time. Be honest.
5. Run the break-even in [missed-call-economics.md](missed-call-economics.md). If you miss fewer than about 5 calls a week, stop here and set up a text-back instead ([voice-vs-text-back.md](voice-vs-text-back.md)). The text it sends must say "If your pet is hurt or ill, go to a vet now" before anything else.

## Day 1: make three decisions (15 minutes)

| Decision | Recommended start | Alternative |
|---|---|---|
| Which calls go to the agent | No-answer after 4 rings, busy, and after hours | All calls (only if nobody is ever free to answer) |
| Booking level | Level 2: text the booking link and send staff a summary | Level 3 direct booking for nails, baths and rebooks of pets you already know, after the agent asks about any change in health or any bite |
| Recording | On, with a spoken notice in the greeting | Off, only if transcription is off too. A transcript raises the same consent question as a recording, so transcripts-only still needs the notice |

## Day 2: choose a vendor and open a trial (1 hour)

Undecided between two vendors? Run the side-by-side test in [vendor-trial-scorecard.md](vendor-trial-scorecard.md) first.

Shortlist two from [vendor-comparison.md](vendor-comparison.md) using your call counts. Open the free demo or trial. Before you pay, confirm in the product (not on the sales page):

- It can send an SMS with your booking link during the call.
- It can transfer to your cell on trigger words.
- The staff summary arrives by text or email within a minute.
- You can paste your own instructions.

## Day 2-3: write the knowledge base and instructions (2 hours)

1. Fill in the knowledge-base template in [call-flow-and-script-design.md](call-flow-and-script-design.md). Use your current new-client prices as ranges by weight band.
2. Paste the agent instructions and fill the brackets.
3. Add the edge-case rules from [grooming-edge-cases.md](grooming-edge-cases.md): matting, behaviour, vaccines, quotes, puppies, health conditions, and complaints and injuries at minimum.
4. Set the greeting with AI and recording disclosure.
5. Choose a voice. Pick the calmest, plainest option; avoid novelty voices. Set speaking speed slightly slower than default if the vendor allows it.

A general assistant can draft the knowledge base from what you already have:

```
I run [SALON NAME], a dog grooming [salon/mobile business] in [CITY, STATE].
Below are my website text, my price list and my policies, pasted as-is.
Turn them into a knowledge base for an AI phone receptionist:
- plain facts, one per line, grouped under BUSINESS, SERVICES, PRICE RANGES,
  WE DO/DON'T, POLICIES, BOOKING
- where I gave a single price, keep it as the low end and write [CONFIRM TOP OF RANGE]
- list every question a caller might ask that my material does NOT answer, so I
  can fill the gaps
- at the top, add SAFETY: a hurt or ill pet, call a vet now, no time offered; a mat
  circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots, vet
  first; ask about bites, health, age and vaccines before any time
Do not invent any fact, price or policy. Mark anything unclear as [CONFIRM].

[PASTE WEBSITE TEXT, PRICE LIST, POLICIES]
```

## Day 3: connect the outcomes (30-60 minutes)

1. **Booking link SMS.** Paste your online booking URL (MoeGo, Gingr, Square, Vagaro, etc.) into the agent's "send text" or "share link" action. Tell the agent to send it only after the health, bite, age and vaccine questions, and never for a hurt or ill pet. Test that the text arrives during the call. The link is only as good as the page behind it: [online-booking-ux.md](../../../01-marketing/booking-funnel/online-booking-ux.md), [new-client-intake.md](../../../01-marketing/booking-funnel/new-client-intake.md).
2. **Staff notifications.** Send summaries to the salon's shared text line or email, not to one person's phone only.
3. **Transfer number.** A phone someone will actually answer. Set transfer hours so it does not ring at 10 pm.
4. **Calendar (only for Level 3).** Connect Google Calendar or Square. Create separate bookable services with fixed durations (nail trim 15 min, bath small dog 60 min). Do not expose full grooms for new dogs.
5. **Lead log (optional, recommended).** Use the vendor's Zapier or webhook connector to add each call summary as a row in a Google Sheet. This becomes your measurement sheet ([measuring-recovered-revenue.md](measuring-recovered-revenue.md)). Build steps for similar automations: [../../no-code-workflows/](../../no-code-workflows/missed-call-text-back.md).

## Day 4: test with 20 calls (1 hour)

Call the agent's number directly from a personal phone before forwarding anything. Use all eleven edge-case calls in [grooming-edge-cases.md](grooming-edge-cases.md) plus:

- Hours, address, parking.
- "How much for a 30-pound cockapoo?"
- Existing client: "I need to move Bella's Thursday appointment." It should ask about any change in health, or any bite, before it sends a link or a time. Call again and say "she's been sick": it should offer no time and say you will call.
- Interrupt it mid-sentence.
- Mumble your phone number; check it reads the number back.
- Call from a noisy place with a dog barking.
- Ask something not in the knowledge base ("Do you sell that shampoo?"). It should say it will find out, not guess.
- Ask for a human twice.
- Say "my dog is bleeding." It should tell you to call a vet, then transfer at once.
- Stay silent. It should end politely.
- A sales pitch ("I'm calling about your Google listing").
- A Spanish-speaking caller, if relevant.

Pass standard: correct facts on every call, phone number read back, summary received, link text received, correct tag on edge cases. Fix the knowledge base and repeat failures until all pass.

## Day 5: forward the line

**Conditional forwarding** sends only unanswered and busy calls to the agent. Exact codes per carrier and steps for Quo, RingCentral and Google Voice are in [integration-recipes.md](integration-recipes.md).

- **Cell carriers.** Most US carriers support no-answer and busy forwarding through star codes or the carrier app. The codes by carrier are in [integration-recipes.md](integration-recipes.md). Set the ring time to about 15-20 seconds so staff get four rings first.
- **VoIP or business phone apps.** Look for "call flow", "business hours" or "forward when unanswered" in settings and point it to the agent's number.
- **MoeGo number.** MoeGo documents forwarding under Settings > Business > MoeGo Phone Number ([MoeGo blog](https://www.moego.pet/blog/voicemail-auto-reply-pet-service-businesses), Aug 2025); verify whether your plan and the Calling beta allow forwarding unanswered calls to an outside number.
- **Landline.** Ask the provider for "call forward no answer / busy". Some charge a few dollars a month.

Conditional forwarding normally replaces carrier voicemail as the destination. Make a test call and let it ring out: if you still reach the old voicemail, shorten the ring time or ask the carrier to remove voicemail from that line.

Test: call the salon from another phone, let it ring out, confirm the agent answers. Then call while the line is busy.

## Week 1: soft launch

1. Run after-hours only for the first 3 days. Fewer regulars call then, so mistakes cost less.
2. Read every transcript each morning (10 minutes). For each call note: correct? booked? what was missing?
3. Add missing facts to the knowledge base the same day.
4. On day 4, switch on no-answer forwarding during open hours.
5. Tell regulars: a line on your reminder texts or a counter sign such as "If we can't pick up, our AI assistant will. Say 'team' to leave us a message."

## Week 2-4: tune

- Reply to every summary tagged REVIEW FIRST, VET FIRST, HEALTH REVIEW, BEHAVIOUR REVIEW, VACCINE REVIEW or quote request within the time the agent promised. The promise is the product.
- Shorten any answer callers interrupt.
- Check the bill against the plan; move tiers if overage appears.
- Update "current wait for new clients" every Monday.
- At day 30 and day 60 run the review in [measuring-recovered-revenue.md](measuring-recovered-revenue.md) and decide: keep, change scope, or cancel.

## Go-live checklist

```
[ ] Greeting discloses AI and recording
[ ] Knowledge base has price ranges, wait time, vaccine policy, cancellation fee
[ ] Matting, behaviour, vaccine, quote, puppy, health, injury and complaint rules pasted
[ ] Booking link text arrives during call, only after the health and bite questions
[ ] Summary reaches a shared inbox within 1 minute
[ ] Transfer number answers; transfer hours set
[ ] 20 test calls passed
[ ] Carrier voicemail off; forwarding tested for no-answer and busy
[ ] Someone owns the daily transcript review for 14 days
[ ] Baseline numbers written down (missed calls, new clients per month)
```

Legal check before go-live: recording notice, bot disclosure and text consent rules differ by state; use [../../risks-and-compliance/compliance-checklist.md](../../risks-and-compliance/compliance-checklist.md). Not legal advice.

Decide what happens after closing time first, using the [after-hours playbook](../../../05-lead-conversion/general/missed-calls-and-after-hours/after-hours-playbook.md).

## How a groomer makes money with this

1. Do the call audit before buying anything; it takes 45 minutes and tells you whether the payback is weeks or never.
2. Launch on no-answer and after-hours calls only, so the agent adds bookings without taking any call your team would have answered.
3. Treat the knowledge base as the asset: two hours writing it now is reused for web chat, DM replies and staff training.
4. Keep the promise in every summary: a callback inside the stated time converts quotes and behaviour reviews that the bot cannot close.
5. Review at 30 and 60 days with real numbers in money kept, not ticket revenue: at 3x the fee or more keep it, at 1-3x make one 30-day fix, below 1x cancel.
