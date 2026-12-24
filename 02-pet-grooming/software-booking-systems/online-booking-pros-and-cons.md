---
title: Online booking for grooming — pros, cons and a screening set-up that works
domain: pet-grooming
type: software-booking-systems
angle: online-booking-pros-and-cons
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./category-overview-and-must-have-features.md, ./scripts-and-templates.md, ./software-by-business-type.md, ../no-shows-deposits/deposits-and-card-on-file.md, ../capacity-scheduling/time-standards-by-breed.md, ../capacity-scheduling/waitlists-and-fill-the-gaps.md, ../pricing/quoting-scripts-and-estimates.md, ../pricing/surcharges-and-fees.md, ../client-policies-forms/matted-pet-release.md, ../customer-service-experience/intake-consultation.md, ../../03-pet-marketing/website-and-online-booking-conversion/]
sourcing: mixed
last_updated: 2026-12-24
---

# Online booking for grooming: pros, cons and screening

Online booking works differently for groomers than for hair salons because the "client" who books is not the one on the table. A human stylist's 45-minute cut is 45 minutes. A "full groom" is 75 minutes on a maintained Shih Tzu and three hours on a doodle that has not been brushed since July, and the owner booking online cannot tell you which one is coming. Most of the argument among groomers is really about that: time and price depend on a coat the software cannot see.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The case for it

| Benefit | Evidence | Strength |
|---|---|---|
| Captures demand when you cannot answer the phone (hands in a tub, evenings, Sundays) | A scheduling vendor claims over 40% of service-business appointments are booked outside business hours ([Picktime](https://www.picktime.com/resources/?p=1976), page seen; vendor blog, no dataset, not grooming-specific) | Weak source, plausible direction |
| Fewer phone interruptions per groomer-hour | A grooming-software vendor puts admin time at 10 to 20 hours a week on manual systems ([MoeGo blog](https://www.moego.pet/blog/pet-grooming-scheduling-software), page seen; unsourced vendor figure) | Vendor claim |
| Collects card, deposit and signed policy before you speak | Platform settings verified in `../no-shows-deposits/software-implementation.md` | Strong: it is a feature, not a statistic |
| Existing clients rebook themselves | No grooming-specific data found | Plausible, unsourced |

No independent, grooming-specific study of online-booking conversion or no-show effect was found. Treat every percentage in vendor marketing as a hypothesis to test on your own book.

## The case against it

| Risk | What it looks like on a Saturday | Cost |
|---|---|---|
| **Wrong service booked** | "Bath & tidy" booked for a matted goldendoodle | A 60-minute slot holding a 180-minute dog: two later dogs run late or get bumped. A Texas salon's podcast tells owners they will be charged for the dog that arrives, not the one they booked ([Tail Talk Grooming Chronicles, Oct 2025](https://www.buzzsprout.com/2455080/episodes/18051564-humanity-over-vanity-honest-booking-do-s-don-ts), page seen) |
| **Wrong size or breed** | "Medium mixed breed" turns out to be 95 lb | Under-quoted price, wrong groomer, wrong table |
| **No behaviour screen** | Bite history, seizures, senior with heart disease | Safety and liability: see `../safety-animal-handling/bite-prevention-and-dog-body-language.md` |
| **New clients take the prime slots** | Unknown first-timers fill 9 a.m. Saturday before your regulars rebook | New clients carry the highest no-show risk (see `../no-shows-deposits/benchmarks.md`) |
| **Price anchoring** | Owner saw "from $65" and expects $65 | Dispute at pickup |
| **Bad routing (mobile)** | A stop 40 minutes outside today's zone | Lost stop: see `../capacity-scheduling/route-planning-for-mobile.md` |
| **You are already full** | Open calendar invites clients you cannot serve | Wasted admin, poor first impression |

One wrongly booked matted doodle on a five-dog day, worked: the slot was sold at $85 for 90 minutes; the dog needs 180. Either you rush or you bump one $80 dog. You collect $85 plus perhaps a $40 matting fee (if your policy and release are in place; see `../pricing/surcharges-and-fees.md`) instead of $165 from two dogs. Net loss about $40 and one annoyed regular (figures are illustrative, unsourced).

## The set-up that keeps the upside: screened booking

The recommendation here is neither "open calendar" nor "phone only" but **two lanes** (author's judgement, not survey data).

| Lane | Who | What they can do online | Payment rule |
|---|---|---|---|
| **A. Existing clients, known dogs** | Any pet groomed in the last 6 months without a matting, behaviour or health flag | Answer one question: any change in health, or any bite, since last time? If no, and vaccines are current, instant-book their usual service with their usual groomer. If yes, it becomes a request; the duration is already right because it comes from the pet record | Card on file |
| **B. New clients and flagged pets** | Everyone else | Submit a **request** with intake answers and photos; you approve, adjust duration and price range, then confirm | Deposit or card on file, captured when you accept |

Software support, using MoeGo as the documented example: it lets you choose whether existing clients, new visitors or both can book; offers three handling modes (auto-accept everything, auto-accept only requests with no profile changes, or manual review, with unattended requests moved to the waitlist after 48 hours); and has a blocked-client list that shows blocked clients a fully booked calendar (reported from a MoeGo help page that has since moved; unverified). It supports full prepayment or a fixed or percentage deposit that is held at booking, captured when you accept, and released if you do not accept within 7 days ([prepayment help](https://help.moego.pet/en/articles/11381543-online-booking-prepayment), page seen). Breed or weight restrictions were not confirmed for any vendor: ask in the demo. Square Appointments lists online booking on every plan, with cancellation-policy and no-show fees from Plus ([Square](https://squareup.com/us/en/appointments/pricing), page seen).

### The seven-question new-client request form

**Put this line at the top of the form:** "If your pet is hurt or unwell now, do not wait for our reply. Call a vet." A request can sit unread for hours. Each time you open the queue, scan every request for a hurt or ill pet first and phone those owners at once.

1. Breed (or best guess for mixes) and weight in pounds.
2. Date of the last professional groom. *(Over 12 weeks for a doodle, poodle mix or drop coat = assume de-matting or a short clip.)*
3. Can you run a comb from skin to tip everywhere, including behind the ears and the armpits? Yes / Not sure / No.
4. Two photos taken today: one side view standing, one of the face.
5. Has your dog ever bitten or tried to bite a person or another animal? Any seizures, heart, breathing or joint conditions, wounds, sores, recent illness or surgery, pregnancy, allergies or medicines?
6. Age, and is the rabies vaccine current? (Upload if you require proof; rules vary, check locally.)
7. What result do you want: length left on the body in inches, face style?

**Stop rule, in every booking mode:** no automatic confirmation when question 5 or 6 raises a flag. Bite history: call first. Seizures, heart or breathing trouble, illness, a wound, recent surgery, pregnancy or a young puppy: the vet's go-ahead before you confirm.

Then the consent line, shown before the submit button (full wording in `./scripts-and-templates.md`): the time and price are an estimate confirmed at check-in; a matted coat may need a short clip and a fee, and you ask for a clear yes in writing before clipping. A one-line text is enough. No reply is not a yes.

### Menu design for self-service

- **Name services by outcome and coat, not by jargon.** "Full haircut — curly or long coat (doodle, poodle, Shih Tzu)" beats "Full groom". Owners of double-coated dogs then self-select "Bath, blow-out & de-shed".
- **Split by size with weight ranges**, each with its own duration.
- **Create a "Doodle / poodle mix — first visit" service** with a long duration and a price range. Demote it to a normal slot once you have seen the coat.
- **Show "from" prices with the top of the range** ("$85 to $120 depending on coat condition"). Price-display tactics are a marketing topic: `../../03-pet-marketing/website-and-online-booking-conversion/pricing-display.md`.
- **Add-ons as checkboxes** (teeth, de-shed, nail grind): the one place online booking reliably raises ticket size, because the owner ticks boxes with no one watching. See `../add-ons-upsells/add-on-catalog-with-margins.md`.

### Calendar rules

- Release only specific slots to new clients (for example Tuesday to Thursday, first or last of the day). Keep Saturdays for regulars until 7 days out.
- Minimum notice 24 to 48 hours; maximum advance booking 8 to 12 weeks for new clients.
- Buffer after any first-visit slot: 15 to 30 minutes.
- Mobile: restrict online slots by zone day or postcode; otherwise use requests only.
- When the book is full, switch new clients to a waitlist form that asks the same bite, health, medicine, age and vaccine questions, with the "hurt or unwell now" line at the top: `../capacity-scheduling/waitlists-and-fill-the-gaps.md`.

## When to choose which mode

| Situation | Recommended mode |
|---|---|
| New business, under 60% booked | Open to requests for all services, deposit for new clients. New pets: a person reads the bite, health, age and vaccine answers before any time is confirmed. Known pets: instant only if no change in health and no bite |
| 60% to 90% booked | Two lanes: instant for existing, request for new |
| Over 90% booked, waitlist | Existing clients only; new clients join a waitlist |
| Cat grooming, giant breeds, hand-stripping, creative colour | Request or phone only |
| Solo groomer who quotes by seeing the dog | Request with photos; never instant for new |

## Measuring whether it is working

Track monthly: share of appointments booked online; new-client requests received, approved and shown; percentage of online bookings where duration or service had to be changed at check-in (target under 10%, unsourced); no-show rate online vs phone; average ticket online vs phone. If re-quoting exceeds the target, the menu wording is the problem, not the clients.

## How a groomer makes money with this

- Turn on instant rebooking for existing clients once the health-and-bite question is on the form and a "yes" stops the booking. It removes the biggest share of phone tag.
- Put new clients on request-with-photos plus a deposit. You keep after-hours demand without gambling a Saturday slot.
- Rename three services this week so a doodle owner cannot accidentally book a bath.
- Add add-on checkboxes to the booking flow and compare online vs phone ticket size after 60 days.
- If you are over 90% booked, close new-client booking and run a waitlist; scarcity supports the next price increase (`../pricing/price-increase-playbook.md`).
