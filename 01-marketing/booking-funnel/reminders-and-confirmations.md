---
title: Reminders and Confirmations
domain: marketing
type: booking-funnel
angle: reminders-and-confirmations
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./scripts-and-templates.md, ./waitlist-and-gap-filling.md, ./deposits-and-card-on-file.md, ./benchmarks.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/canada-casl.md, ../email-sms-marketing/core-automated-flows.md, ../email-sms-marketing/deliverability-and-10dlc.md, ../email-sms-marketing/list-building-and-consent.md, ../retention-loyalty-memberships/rebooking-systems.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Reminders and Confirmations

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What the research says

The strongest evidence comes from healthcare appointments, where it has been studied for two decades.

- A systematic review of 29 studies (33 estimates) found reminders reduced non-attendance by a weighted mean of 39% for manual phone calls and 29% for automated reminders (SMS or automated voice), relative to baseline; every study but one showed a benefit ([Hasvold & Wootton, 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3188816/)).
- The same review found no clear relationship between effect size and how far ahead the reminder was sent (median lead time 2.75 days).
- The Cochrane review pooled 7 randomized trials with 5,841 patients: attendance was 78.6% with text reminders and 67.8% without (RR 1.14, CI 1.03-1.26). Against phone calls, texts made no real difference (RR 0.99, CI 0.95-1.02; 3 trials, 2,509 patients) ([Cochrane, 2013](https://doi.org/10.1002/14651858.cd007458.pub3)).
- A BMJ Open review found no-shows of 15% with text notifications and 21% without, and that several notifications beat one ([BMJ Open, 2016](https://bmjopen.bmj.com/content/6/10/e012116.full), abstract). A third meta-analysis put the odds of attending 1.62 times higher ([Springer, 2016](https://link.springer.com/10.1007/s10916-016-0452-2)).
- In a trial of 54,066 patients, 4.4% missed after reminders three days and one day ahead, against 5.8% and 5.3% with only one of them ([Kaiser Permanente, 2018](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial)).
- Wording matters. At 14 hospitals in Israel (161,587 patients), no-shows were 14.2% with a text that stressed the cost to others and 21.1% with the standard text ([Berliner Senderey et al., 2020](https://doi.org/10.1371/journal.pone.0234817)). The grooming version: "If you can't make it, reply R and we'll offer the time to a dog on the waitlist."
- For grooming there is only vendor advice: a reminder 24 hours before and again the same day ([MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). The no-show rates on that page are the vendor's estimate, no data shown.

Takeaways: reminders work; automated ones capture most of the benefit; whether personal calls beat texts is disputed, so keep them for high-risk appointments ([who to call](./outbound-confirmation-and-waitlist-calls.md)); exact timing matters less than doing it reliably; more than one touch helps.

## The recommended cadence

| When | Message | Channel | Purpose |
|---|---|---|---|
| Instantly at booking | **Confirmation**: date, time, groomer, address or arrival window, policy in one line, add-to-calendar, intake link | SMS + email | Creates the record; starts commitment |
| 7 days before (only if booked 3+ weeks ahead) | **Heads-up**: "Milo's groom is next Tuesday" + reschedule link + the health and bite question | SMS or email | Catches conflicts while the slot is easy to refill |
| 48 hours before | **Two-way confirm**: "Reply C to confirm or R to reschedule. Any change in Milo's health, or any bite, since last time?" A named person acts on a yes before the visit; a hurt or ill pet goes to a vet | SMS | Forces an active choice before your cancellation window closes |
| 24 hours before, unconfirmed only | **Nudge**: second request; then a personal call for new clients | SMS, then phone | Escalation for the at-risk few |
| Morning of (or 2 hours before) | **Day-of**: time, parking, "potty break before drop-off", what to bring, "if Milo is unwell, call your vet and tell us; no charge" | SMS | Reduces lateness |
| Mobile: en route | **ETA**: "On my way, about 20 minutes" | SMS | Someone is home, dog is ready |
| When done | **Ready for pickup** + pay link | SMS | Clears the lobby |
| At checkout / 2 hours after | **Rebook prompt** | In person; then SMS only with written marketing consent, 10am to 7pm Monday to Saturday, with a STOP line | See [rebooking-systems](../retention-loyalty-memberships/rebooking-systems.md) |

Align the two-way confirm with your policy: if the cancellation window is 24 hours, the confirm request must go out at 48, so a client who answers "R" is still outside the window and you have a day to refill.

## Why two-way beats one-way

A one-way reminder tells you nothing. A requested reply:

1. **Converts intention into a small commitment** ([commitment ladder](./frameworks.md)).
2. **Surfaces cancellations 48 hours out** instead of at the appointment time.
3. **Produces an at-risk list** every morning: the unconfirmed. Those get a call; the confirmed do not.

## The unconfirmed-appointment rule

Decide it once and publish it in the confirmation text:

- **Soft rule (most shops):** unconfirmed by 24 hours → one personal call or text. Still no answer → appointment stands, but the client is flagged; a no-show triggers the fee and a deposit requirement next time, but only after you check the pet was not ill or hurt and has not died.
- **Hard rule (peak days, repeat offenders):** "Appointments not confirmed by 6 pm the day before may be released to our waitlist." Only use this if you say so at booking and your reminders are reliable.

## Writing reminders that work

- **Business name first** — many clients will not have your number saved.
- **Pet's name** — it is what makes the message feel personal.
- **Day and date and time** — "Tue 3/14 at 9:00 am".
- **One clear action** with single-letter replies.
- **Policy in one clause, neutral tone**: "Changes need 24 hrs' notice to avoid a fee; no fee for a sick pet."
- **A way out**: reschedule link or "reply R". Making cancellation easy is what gets you notice instead of a no-show.
- **Under 160 characters** where possible so it sends as one SMS segment, but never cut the health question or the vet line to fit.
- No promotion inside a reminder (see consent below).

Full templates: [scripts-and-templates.md](./scripts-and-templates.md).

## Channel choice

- **SMS first.** In a vendor-sponsored survey of 1,000 US patients, 90% said they prefer healthcare communication by text, ahead of email (59%) and phone calls (34%) ([Sinch, 2026 report](https://sinch.com/engage/resources/business-messaging/patient-communication-in-healthcare-2026/)). Healthcare, not grooming, and vendor-funded, but in line with practice.
- **Email as the receipt**: long details, calendar invite, forms.
- **Phone for exceptions**: new clients unconfirmed at 24 hours, long/high-ticket appointments, elderly clients who asked for calls.
- **Ask each client's preference** at intake and store it.

## Consent and compliance (US; not legal advice)

- **Informational vs promotional.** Under federal TCPA rules as commonly summarized, appointment reminders are informational messages needing the client's prior express consent, which is generally satisfied when the client gives their mobile number for that purpose; promotional texts need prior express *written* consent ([Wipfli overview](https://www.wipfli.com/insights/articles/tcpa-informational-text-messages-rules-and-requirements)). Keep reminders free of offers so they stay informational.
- **Capture consent explicitly anyway.** One checkbox line at booking: "I agree to receive appointment texts from [Business]. Msg & data rates may apply. Reply STOP to opt out." A separate, optional checkbox for marketing texts.
- **Opt-outs.** The FCC revised its consent-revocation rules in 2026: a business may designate specific opt-out methods (such as replying STOP) if clearly disclosed, otherwise it must honour revocation by any reasonable means; and for informational messages an opt-out can apply to the category opted out of rather than to every message ([Federal Register, Oct 26 2026](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls); [Troutman Pepper summary](https://www.troutman.com/insights/fcc-revises-tcpa-revocation-of-consent-rules-that-were-set-to-go-into-effect-in-january/)). The rules have been in force since November 25, 2026. A STOP sent in reply to a *marketing* text ends all marketing texts and calls from you, within 10 business days at most. Practically: a client who texts STOP gets phone or email reminders instead — flag them so they do not silently lose reminders and then no-show.
- **State laws** can be stricter than federal (quiet hours, definitions of autodialer); **Canada** uses CASL. See [tcpa-sms-and-calls](../legal-compliance/tcpa-sms-and-calls.md) and [canada-casl](../legal-compliance/canada-casl.md).
- **Send times.** Keep automated texts between 9 am and 8 pm in the client's time zone (conservative working rule). Marketing texts need a tighter window: 10 am to 7 pm, Monday to Saturday, no legal holidays ([why](../legal-compliance/tcpa-sms-and-calls.md)).
- **Registration.** US carriers filter texts from unregistered business numbers; see [deliverability-and-10dlc](../email-sms-marketing/deliverability-and-10dlc.md). A reminder that never arrives is the worst kind of failure because nobody notices.

## Failure modes to test for

- Reminders going to a landline or an old number (check delivery reports monthly).
- The dog's name or time merging incorrectly after a reschedule.
- Duplicate reminders for multi-pet households (merge into one message).
- Replies landing in an inbox nobody reads.
- Daylight-saving and time-zone errors.

## How a groomer makes money with this

- Turn on the four core messages today: instant confirmation, 48-hour two-way confirm, 24-hour nudge for the unconfirmed, day-of reminder.
- Each morning, pull the unconfirmed list for tomorrow and call it — five minutes that protects the most at-risk revenue.
- Hypothetical: 280 appointments a month at a 6% lost-slot rate is about 17 empty slots. If you send no reminders today, a 25% cut saves about 4 slots, or $357 in revenue. The owner keeps about $150 of that with commission groomers, or about $336 if the slot was already paid for ([full model](./revenue-impact.md)). Use your own rate.
- Route every "R" reply straight to the waitlist workflow ([waitlist-and-gap-filling.md](./waitlist-and-gap-filling.md)) so early warnings become refilled slots.
- Audit delivery reports monthly and fix bad numbers at check-in.
