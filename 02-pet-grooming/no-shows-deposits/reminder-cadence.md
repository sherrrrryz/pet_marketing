---
title: Reminder cadence — timing, wording and measured effect
domain: pet-grooming
type: no-shows-deposits
angle: reminder-cadence
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./benchmarks.md, ./policy-design.md, ./software-implementation.md, ../capacity-scheduling/waitlists-and-fill-the-gaps.md, ../capacity-scheduling/rebooking-cadence-and-standing-appointments.md, ../software-booking-systems/, ../../03-pet-marketing/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Reminder cadence — timing, wording and measured effect

Reminders fix one cause of missed appointments — forgetting — and, when they ask for a reply, they convert would-be no-shows into early cancellations you can refill. In a December 2025 UK survey of 500 salon and wellness clients, 22% of those who missed appointments said they simply forgot ([Fresha, 2026](https://www.fresha.com/blog/cancellations-cost-study)). Grooming is more exposed than hair: appointments are booked 4 to 8 weeks ahead (unsourced estimate), so the booking is old by the time it arrives.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What the evidence says

| Finding | Detail | Source |
|---|---|---|
| Reminders stating the cost of a miss | Missed hospital appointments fell 4.3 percentage points (a 33.7% reduction); 5,447 messages, March-June 2019 vs the same months of 2018. A before/after study that did not test them against plain reminders | [NSW Behavioural Insights Unit](https://www.nsw.gov.au/departments-and-agencies/behavioural-insights-unit/blog/using-reminders-to-cut-missed-hospital-appointments) |
| SMS reminders at four clinics in São Paulo | Reported non-attendance reductions of 0.82% (not significant), 3.55%, 5.75% and 14.49%; 7,890 of more than 29,000 appointments got a text | [Abstract, 2010](https://pubmed.ncbi.nlm.nih.gov/19783204/) |
| SMS reminders at a London eye clinic | 11.2% missed with a text, 18.1% without: 38% less likely to miss. Observational, not randomised | [Abstract, 2008](https://pubmed.ncbi.nlm.nih.gov/18513438/) |
| Vendor claim | Notifications "can cut no-shows in half" — no method given | [Booksy](https://biz.booksy.com/en-us/features/no-show-protection) |
| Three reminders | Vendor guidance, no test shown: 48 hours, 24 hours and same day | [Gingr](https://www.gingrapp.com/blog/how-to-reduce-no-shows-cancellations-in-pet-grooming) |

All of the measured data is from healthcare, not grooming. A planning assumption: reminders alone remove up to about a third of misses, and possibly far less, as the São Paulo spread shows.

## The recommended cadence

| When | Channel | Purpose | Must contain |
|---|---|---|---|
| At booking | Text + email | Confirm, restate policy | Date, time, pet, "tell us about any change in health, or any bite", policy line, add-to-calendar link |
| 7 days before | Email (or text for 6-8 week prebooks) | Catch conflicts while refilling is easy | "Need to move it? Reply or use this link — free until [day/time]" |
| 72-48 hours before | Text | Ask for confirmation **before** the free-change window closes | "Any change in health, or any bite, since last time?" before "Reply C to confirm, R to reschedule" + deadline |
| 24 hours before | Text | Final reminder; prep instructions | Drop-off time, fee reminder, what to bring |
| Morning of (mobile: + "on my way") | Text | Arrival logistics | ETA window, parking, "have [pet] ready" |
| 15 minutes after a missed start | Text or call | Recover the slot or document the no-show | See `./enforcement-scripts.md` |

Why this shape:
- The week-ahead and one-day-ahead pair is the long-standing trade recommendation ([Groomer to Groomer, 2018](https://www.groomertogroomer.com/no-more-no-shows/)); MoeGo's default advice is 24 hours plus same day ([MoeGo, 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)); Gingr adds a 48-hour touch ([Gingr](https://www.gingrapp.com/blog/how-to-reduce-no-shows-cancellations-in-pet-grooming)).
- **The key design rule:** the confirmation request must land *before* your cancellation deadline. If your window is 24 hours, a 24-hour reminder arrives when it is already too late to cancel free, which feels like a trap and produces disputes. Send the reply-to-confirm message at 48 to 72 hours.
- An appointment that is still unconfirmed 24 hours out gets a phone call. No answer on a new client with no deposit: release the slot to the waitlist under a stated rule ("unconfirmed new-client appointments may be released").

## Word-for-word templates

Before loading these: put your shop's name in place of "Top Dog", and in Canada add "Reply STOP to opt out" to each. In Canada, each marketing message also needs your mailing address and a phone, email or web address ([CASL](../../01-marketing/legal-compliance/canada-casl.md)). Text only clients who agreed to reminder texts. Mention the 50% fee only to clients who agreed to it, and delete it in Quebec, where it is barred ([Quebec](../canada-specifics/quebec.md)). Keep the "costs her groomer" line only if it is true: an hourly groomer loses nothing.

**Booking confirmation**
> Hi Dana, Bella is booked with Maria at Top Dog on Tue Mar 10 at 9:00 am. If she's hurt or ill before then, call her vet first, then us: there's no fee. For any other change in her health, or any bite, call us. Changes are free until Mon 9:00 am; after that a 50% fee applies (first miss waived). Reply STOP to opt out of texts.

**7 days**
> Top Dog: Bella's groom is next Tuesday, Mar 10 at 9:00 am. Any change in her health, or any bite, since last time? Call us. If she is hurt or ill, call her vet first. Need a different day? Reply here or use [link] — no charge.

**48-72 hours (confirmation request)**
> Top Dog reminder: Bella's groom is Tue 9:00 am. Any change in her health, or any bite, since last time? Reply H and we'll call you. If she is hurt or ill, call her vet first. No change: reply C to confirm or R to reschedule. Changes are free until Mon 9:00 am. We hold this time just for Bella.

**24 hours**
> Top Dog: see you tomorrow at 9:00 am. Please give Bella a potty break before drop-off. Running late? Text us — we hold the table 15 minutes. If Bella is ill or hurt, please call her vet, not us first. There is no fee for illness.

**Mobile, morning of**
> Good morning — Sam from Suds on Wheels. I will arrive between 10:15 and 10:45. If Max's health has changed, or he has bitten anyone, since last time, call me now; if he is hurt or ill, call his vet first. Please have him inside, leashed, and the driveway clear. Reply OK to confirm someone is home and he is well.

The cost line in the 48-hour message borrows the idea from the NSW work above (telling people the dollar cost of a missed slot). Use a real number: your groomer's commission on an average ticket.

## Reply handling

- **Any reply that a pet is ill, hurt or has died comes first.** Have a person read replies through the day. Ill or hurt: phone, say "please call your vet now", charge nothing, and rebook only once the vet agrees. Died: use the script in `./enforcement-scripts.md` and stop all messages.
- **H, or any mention of a change in health or a bite:** a person phones the same day, before the visit is confirmed. A named person decides.
- **C / Yes:** mark confirmed. Stop further prompts except the 24-hour logistics text.
- **R / No:** ask "Any change in health, or any bite, since last time?" If all is well, send the reschedule link, and push the open slot to the waitlist, texting only clients who gave written marketing consent, with your business name and "Reply STOP to opt out" (`../capacity-scheduling/waitlists-and-fill-the-gaps.md`). MoeGo supports reply-N-to-cancel when the cancel variable is included in the reminder template; remove the variable if you do not want cancellation by text ([MoeGo help](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show)).
- **No reply:** call at 24 hours. Log the attempt.
- Decide whether a text cancellation inside the window triggers the fee (it should) and say so in the reply. Have a person read the client's message first, and send this by hand. Leave the fee out for illness, a free pass, a client who never agreed to the fee, or Quebec: "Got it, we've released the time. If she's hurt or ill, please call her vet; there's no fee. Otherwise, as this is inside 24 hours, the 50% fee in the policy you agreed to may apply. Your first miss is free, and a person checks before anything is charged. Reply CALL if something has happened."

## Higher-risk slots get an extra touch

Gingr flags early mornings, late afternoons, Mondays and Fridays as higher-risk ([Gingr](https://www.gingrapp.com/blog/how-to-reduce-no-shows-cancellations-in-pet-grooming)). Add from experience (unsourced): first-time clients, the first slot after a holiday, and anyone with a prior miss. For these, add a personal call or a deposit rather than a fourth automated text.

## Consent and compliance (short version)

- **US:** appointment reminders are informational messages; one advisory firm's summary is that, when sent with an autodialer, they need prior express consent. A client giving you their number at sign-up may count. Any promotional content raises that to written consent, and opt-outs must be honoured within 10 business days ([Wipfli](https://www.wipfli.com/insights/articles/tcpa-informational-text-messages-rules-and-requirements)). The rules keep changing, so check current guidance. Keep reminders free of offers.
- **Canada:** commercial texts need consent, your business name and a working opt-out ([ISED](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/node/35)). That page does not say whether a plain appointment reminder counts as commercial, so get consent for reminders too and keep promotions out of them. Identify the business in every message.
- Collect a "text me reminders" checkbox on the intake form, log it, and honour STOP immediately. Marketing by text belongs in `../../03-pet-marketing/`.

## Cost

Reminder texts are usually bundled in grooming software or charged in cents per message (unsourced estimate: $0.01-$0.04). Four texts per appointment on 1,440 appointments is under $250 a year against about $1,224 of sales (not profit) for every point of missed slots — see `./cost-of-no-shows-math.md`.

## How a groomer makes money with this

- Set up the five-touch cadence in your software today; the 48-72 hour reply-to-confirm message is the one that gives you time to refill.
- Move your confirmation request ahead of your cancellation deadline so every "can't make it" arrives while the slot can still be resold.
- Say in the reminder that the time is held just for that pet, and by when changes are free. Leave the cost of an empty table out: it can push an owner to bring a sick pet.
- Call every unconfirmed appointment at 24 hours and release unconfirmed, unsecured new-client slots to the waitlist.
- Track confirmation rate and no-show rate by segment for 60 days before and after, so you know what the cadence is worth in your shop.
