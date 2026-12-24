---
title: Smart online booking — rules by breed, size and coat, new-client intake, vaccine capture
domain: ai
type: ai-booking-and-scheduling
angle: smart-online-booking
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, fundamentals.md, appointment-duration-estimation.md, groomer-dog-matching.md, booking-from-google-and-ai-assistants.md, prompts-and-templates.md, tools-and-vendors.md, ../grooming-software-ai-features/_overview.md, ../no-show-prediction-and-prevention/deposit-and-policy-automation.md, ../ai-dynamic-pricing-and-quoting/instant-quote-tools.md, ../../ai-x-marketing/ai-website-and-conversion/booking-page-conversion.md, ../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md, ../../../01-marketing/booking-funnel/online-booking-ux.md, ../../../01-marketing/booking-funnel/new-client-intake.md, ../../../02-pet-grooming/service-menu/menu-architecture.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Smart online booking

Online booking pays in two ways: it captures clients who will not phone (evenings, weekends, people who dislike calling), and it removes front-desk minutes. It costs you when it lets the wrong dog into the wrong slot. "Smart" booking is simply a booking page with enough rules that you would have said yes to every appointment it accepts.

Menu names below are for MoeGo (built for grooming) and Square Appointments (a general system), verified against their help centers in December 2026. Other systems have equivalents; the full vendor matrix is in [../grooming-software-ai-features/](../grooming-software-ai-features/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The seven decisions a booking page must make

The conversion side of the booking page (layout, steps, wording) is in [online booking UX](../../../01-marketing/booking-funnel/online-booking-ux.md) and [new-client intake](../../../01-marketing/booking-funnel/new-client-intake.md); this file covers the rules behind it.

| # | Decision | Rule to set | Why |
|---|---|---|---|
| 1 | Can this client book online at all? | Existing only, new only, or both; block list | Chronic no-showers and banned clients should be phone-only or blocked |
| 2 | Can this pet book online? | Pet type, weight cap, breed list | A 130-lb Newfoundland should not land on a table rated for 100 lb |
| 3 | Which services may it see? | Service restricted by breed, weight range, coat type | Shows "Doodle full groom 150 min", hides "Small dog bath 45 min" |
| 4 | With whom? | Staff per service; let the system assign | See [groomer-dog-matching.md](groomer-dog-matching.md) |
| 5 | When? | Lead time, booking range, book by time vs slots, slot interval | Prevents same-day surprises and swiss-cheese days |
| 6 | With what information? | Required questions, vaccine record, photos | Replaces the phone interview |
| 7 | With what commitment? | Card on file, deposit, policy agreement | Covered in [no-show prevention](../no-show-prediction-and-prevention/_overview.md) |

## Setting the rules (MoeGo)

1. **Durations and eligibility per service.** Go to **Settings > Services > Grooming**, open a service, set **Price, tax, and duration**, then use **Pet details** to choose which pet types, breeds, sizes and coat types the service supports, and **Available staff** to choose who performs it ([MoeGo help: how to set up grooming services](http://help.moego.pet/en/articles/11116749-how-to-set-up-grooming-services)). MoeGo's docs describe the breed/size/coat setting as eligibility, so the practical way to vary duration is to create service variants (e.g. "Full groom — small drop coat", "Full groom — doodle/curly, medium") with different minutes and restrict each to its breeds and weights. Per-staff custom price and duration is also supported per the same article.
2. **Weight cap and required questions.** In the online booking questions settings you can set a weight limit that stops heavier pets booking online and applies to all services, and you can require a vaccine expiration date and/or document upload ([MoeGo help: online booking questions](https://help.moego.pet/en/articles/12642776-online-booking-setting-questions)). Pet type, name and breed are always mandatory.
3. **Availability.** **Online Booking > Settings > Availability > Grooming**. Choose **Book By Time** (sequential, driven by working hours and service duration; salon and mobile) or **Book By Slots** (capacity buckets; salon only), or **Disable Select time** so clients send a request you place yourself. Set **How soon can your client book** (same day to 5 days) and **How far can your client book** (1 month to 1 year). Under **Booking limits** restrict by pet size, breed or service type; with slots you can cap pets per day and per slot ([MoeGo help: grooming availability](https://help.moego.pet/en/articles/13603643-online-booking-grooming-availability-setting)).
4. **Display.** The same page offers **Exact Times**, **Arrival Windows**, **Date Only** and **Next Available Slot**. Next Available Slot shows only the earliest opening per staff per day, which packs the calendar from the front instead of letting clients scatter appointments. There is also a filter that hides roughly 25-50% of availability; use it only if you want to look busier, and know that it can cost bookings.
5. **Staff.** Turn **Staff Selection** off to let the system assign, or on if clients are loyal to a groomer. Turn on **Staff Shift Sync** so the booking page follows real shifts.

## Setting the rules (Square Appointments and other general schedulers)

General schedulers do not know what a breed is. The workaround is the service menu:

- Create one service per size x coat bucket with its own duration and "starting at" price (e.g. "Full groom — Small (under 20 lb) short coat — 60 min — from $65").
- Put the breed examples in the service description so clients self-select: "Yorkie, Shih Tzu, Maltese".
- Add a required intake form or booking question for breed, weight, last groom date and matting.
- Assign services to specific staff to enforce size limits.
- Turn on the waitlist, with automatic notices only for clients who agreed to marketing texts (**Appointments > Online Booking > Settings > Waitlist**; Plus and Premium plans) ([Square help: waitlist](https://squareup.com/help/us/en/article/7923)).

Clients will mis-select. Accept that you will re-size 10-20% of new-client bookings by hand (unsourced estimate) and say so in the confirmation text.

## New-client intake: ask what changes the time, nothing else

Every extra question loses some bookings, so each question must change a decision. The eight that do:

1. Breed or mix (drives service and duration)
2. Weight (drives table, tub, staff)
3. Date of last professional groom (the best single predictor of coat condition)
4. Coat state in the owner's words: "smooth / some tangles / matted to the skin / not sure" (drives time and matting fee conversation)
5. Photos of the dog today: one from the side, one behind an ear (optional; a cross-check on the answers above, not a replacement for them)
6. Age, and any health issue a groomer must know (senior, heart, seizures, hips)
7. Behavior: "Has your dog ever bitten or tried to bite a groomer or vet?" and "anxious with dryers / nails?"
8. Rabies vaccine expiry and upload

An LLM helps here in two ways. First, write the questions and the pet-parent-friendly explanations with one ([prompts-and-templates.md](prompts-and-templates.md)). Second, use it to triage answers: paste the day's new-client requests and ask which need a vet first (hurt, ill, sores, swelling, bad smell, or a mat tight round a leg, tail, ear or neck), listed at the top, and which need a call before confirmation. The form itself should say "If your pet is hurt or ill now, call your vet", so nobody waits for that batch. A photo of a matted coat plus "last groomed 9 months ago" should never auto-confirm into a 90-minute slot.

For first-time clients on a system that supports it, use request mode (MoeGo's **Disable Select time**, or "accept/decline" in general schedulers) for the first visit only, and instant booking for known pets. You keep control of the unknowns without making regulars wait.

## Vaccine capture

- **Collect at booking, not at drop-off.** Require expiry date plus a photo or PDF of the certificate. MoeGo supports both and stores records on the profile; clients can also upload through the app and portal ([moego.pet/llms.txt](https://moego.pet/llms.txt)).
- **Reading certificates.** General AI assistants can read a photo of a rabies certificate and extract the expiry date, but grooming software does not, as far as verified in Dec 2026, auto-read uploaded certificates; a person still checks. If you use an assistant for this, crop or cover the owner's address and phone, keep the pet's name and the dates, use an account with training turned off, and delete the image afterwards; see [privacy basics](../../risks-and-compliance/privacy-and-client-data.md).
- **Expiry reminders.** Set a reminder 30 days before expiry so a lapsed vaccine does not block a rebooking.
- **Law.** Rabies vaccination rules for dogs are state and sometimes county law, and whether a groomer must verify them differs from place to place. Check your state and county rules and your insurer's requirements; this is not legal advice.

## After-hours demand is the acquisition case

A booking page earns its keep on requests that arrive when nobody answers the phone. Measure it instead of assuming: most systems timestamp bookings. Pull 90 days of online bookings and count the share created outside opening hours. In general service businesses a large share of online bookings is typically made outside business hours (unsourced estimate: 30-45%); your own number is the one that matters. Pair the page with missed-call text-back ([../ai-receptionist-and-phone/](../ai-receptionist-and-phone/_overview.md)) so callers are sent to it.

Note one finding against over-investing in "instant availability": in a September 2026 Yummypets / PETS International survey of pet owners, only 5% named appointment availability as a factor in choosing a grooming service, far behind groomer friendliness and expertise (21%) and price (20%) ([GlobalPETS, Nov 27, 2026](https://globalpetindustry.com/article/brushing-up-on-grooming-data/)). Booking convenience captures demand you already created; it does not replace reputation.

## Booking-page checklist

- [ ] Services split by size and coat with real durations
- [ ] Weight cap and excluded breeds set, with a friendly "call us" message
- [ ] New clients: request mode or longer first-visit service ("New client full groom", +15-30 min)
- [ ] "If your pet is hurt or unwell, call your vet now" shown first, and no times shown to anyone who says yes
- [ ] Eight intake questions, photo upload invited; any worrying or missing answer goes to a person, with no time shown
- [ ] Vaccine expiry and upload required
- [ ] Lead time at least next day for new clients
- [ ] Next-available or limited start times to avoid holes
- [ ] Card on file or deposit for new clients ([deposit and policy automation](../no-show-prediction-and-prevention/deposit-and-policy-automation.md))
- [ ] Booking link in Google Business Profile, Instagram bio, website header, voicemail greeting and missed-call text (in the last two, first say "If your pet is hurt or unwell, please call your vet now, don't wait for us")
- [ ] Abandoned-booking follow-up: phone them the same day. Switch on automatic texts only if they go solely to people who ticked your texting-consent box and have not opted out, 10 am to 7 pm Monday to Saturday (MoeGo: Abandoned Booking Recovery; Growth plan and up per its [pricing page](https://www.moego.pet/pricing?companyType=1))

## How a groomer makes money with this

- **Split your service menu this week.** Replace one-size "full groom" with 6-10 variants. This single change stops online booking from selling 150-minute dogs as 90-minute appointments.
- **Turn on request mode for new clients only**, and reply within the hour with a confirmed time; you protect the calendar without losing the lead.
- **Count after-hours bookings for 90 days.** If 30 of 100 online bookings arrive after closing at an $80 ticket, that is $2,400 of bookings taken with nobody on the phone. Many of those owners would have called the next day, so treat it as a ceiling on what the page won, not a gain.
- **Chase abandoned bookings.** Someone who entered a breed and a phone number and stopped is a warm lead. Phone them the same day. Text only if the form had a texting-consent box they ticked, and then 10 am to 7 pm, Monday to Saturday, no legal holidays, with your business name and a STOP line.
- **Require vaccine upload at booking** to remove a five-minute drop-off conversation per new client and avoid turning dogs away at the door.
