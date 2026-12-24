---
title: What grooming software still does not do for leads, and workarounds
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-software-lead-capture
angle: gaps-and-workarounds
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [feature-comparison.md, lead-and-inquiry-handling.md, ../grooming-funnel-benchmarks/measuring-in-grooming-software.md, ../photo-based-quoting/_overview.md, ../../../04-ai/_taxonomy.md]
builds_on: [../../general/lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../../general/lead-tracking-crm-pipeline/lead-source-attribution.md, ../../general/missed-calls-and-after-hours/missed-call-text-back.md, ../../general/chat-dm-and-gbp-messaging/unified-inbox-tools.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Gaps and workarounds

Grooming software was designed around the appointment, not the inquiry. The [feature comparison](feature-comparison.md) (24 December 2026) shows where the holes are. Each gap below has a fix that costs little or nothing. The general tools are described in Layer 1: [minimum viable tracker](../../general/lead-tracking-crm-pipeline/minimum-viable-tracker.md), [lead source attribution](../../general/lead-tracking-crm-pipeline/lead-source-attribution.md), [missed-call text-back](../../general/missed-calls-and-after-hours/missed-call-text-back.md) and [unified inbox tools](../../general/chat-dm-and-gbp-messaging/unified-inbox-tools.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Gap 1: the lead who phones and does not book leaves no record

Every product creates a client when an appointment is made. Only MoeGo documents a place for people who have not booked ([leads management](https://help.moego.pet/en/articles/12086650-leads-management-overview)). Everywhere else, a caller who says "I'll think about it" disappears.

**Workaround A, inside the software.** Create the person as a client anyway with a tag or client type `LEAD` and a note in a fixed format: `LEAD 12/24 | GBP call | doodle 60 lb, 5 mo since groom | quoted $110–140 | wants Sat | OK to text: yes, 12/24 | follow up 12/26`. Once a week filter by the tag. Remove the tag when they book. Risk: it inflates your client count, so exclude the tag from marketing blasts and client totals.

**Workaround B, outside the software.** A paper pad by the phone with five columns (date, name and number, dog, source, outcome), typed into a sheet on Friday. Unglamorous, and enough to produce the numbers in the [scorecard](../grooming-funnel-benchmarks/scorecard.md).

## Gap 2: abandoned online bookings vanish

Outside MoeGo's Growth and Ultimate plans, nothing in the comparison saves a half-finished booking.

**Workarounds.**
- Put a short "Not ready to book? Text us a photo of your dog for a price range. Pet hurt or unwell? Call your vet now." line with your text number at the top of the booking page. People who would have abandoned now have a lower-commitment exit that leaves a phone number. See [photo-based quoting](../photo-based-quoting/_overview.md).
- Shorten the form so there is less to abandon ([setup guide](online-booking-setup.md)).
- If your booking page allows a tracking tag, count visits to the first step versus the confirmation page in Google Analytics. You will not know who left, but you will know how many, and whether a change helped.

## Gap 3: no missed-call text-back on your real phone number

MoeGo's reply text works on calls forwarded through a MoeGo number ([MoeGo blog](https://www.moego.pet/blog/voicemail-auto-reply-pet-service-businesses)). Most salons publish a landline or a personal mobile that the software never sees.

**Workarounds.**
- A business-phone app with auto-reply on missed calls (put "Pet hurt or unwell? Call your vet now" in the reply), published as your main number or set as the forward-on-no-answer destination. Options and prices are in the Layer 1 file linked above.
- On an iPhone or Android personal mobile, the free fallback is a voicemail greeting that says "text this number instead, we answer texts between dogs. If your pet is hurt or unwell, call your vet or [emergency clinic] now", because only about 15% of unanswered callers leave a message in general small-business data ([Quo study, 2026](https://www.quo.com/blog/business-call-answer-rate/)).
- For solo operators, the full routine is in [solo groomer hands-busy problem](../solo-groomer-hands-busy-problem/_overview.md).

## Gap 4: Instagram, Facebook and Google messages live somewhere else

None of the vendor pages reviewed describe pulling Instagram or Facebook DMs into the grooming inbox. A DM lead therefore has no client record and no reminder to follow up.

**Workaround.** Answer every DM with a move to text within two messages: "Happy to help. What's the best mobile number? I'll text you a few quick health questions from our booking line, then a price range and open times. If your pet is hurt or unwell, please call your vet now, don't wait for us." Then the conversation is in the software's two-way SMS with a number attached. Use Meta Business Suite as the one place for Instagram and Facebook, checked on the same schedule as the software inbox.

## Gap 5: lead source is not captured

Without source you cannot work out cost per kept client by channel ([by lead source](../grooming-funnel-benchmarks/by-lead-source.md)).

**Workarounds.**
- Add one required pick-list question to the new-client booking form: "How did you find us?" with Google, Instagram/Facebook, a friend (who?), my vet, drove past, Nextdoor, other.
- On the phone, ask it before the price: "So I can thank the right person, how did you hear about us?"
- MoeGo's Ultimate plan lists a Google Ads integration with a leads report (beta) in its [leads overview](https://help.moego.pet/en/articles/12086650-leads-management-overview); that covers one channel only.

## Gap 6: no report for first-visit-to-second-visit

Most products report total revenue, appointments and sometimes "rebook rate" across all clients. Few isolate new clients, which is the number this domain cares about. The export method is in [measuring in grooming software](../grooming-funnel-benchmarks/measuring-in-grooming-software.md).

## Gap 7: photo quotes and coat condition before booking

Booking forms take breed and weight; few take a photo, and none of the pages reviewed describe using the photo to set duration. Use the two-way text thread: the confirmation text asks for a photo, and the groomer adjusts the slot length by hand before the day. See [grooming intake before quoting](../grooming-intake-before-quoting/_overview.md).

## Gap 8: Reserve with Google that ignores your rules

On Square, Google bookings are accepted automatically, take one service only and cannot carry prepayment or no-show protection ([Square help](https://squareup.com/help/us/en/article/6567-reserve-with-google)). For a groomer that means a stranger can drop a matted giant breed into a 60-minute slot.

**Workaround.** Offer only one or two services through online booking for new clients ("New client consultation and groom, starting at $X", with a long duration), and send an immediate text asking for breed, weight, age, vaccines, any bite or health problem, and a photo. Say in it that the time is not confirmed until a person has read the answers, and "If your pet is hurt or unwell, call your vet now." If the answer changes the job, rebook by text the same day. A bite that broke skin: refer to a vet clinic that grooms. Illness, fainting, seizures, heart or breathing trouble: vet first.

## Gap 9: nothing answers the phone

No vendor page I could read describes a built-in AI that answers calls and books grooming appointments; Vagaro's Vera answers messages, not calls ([Vagaro](https://www.vagaro.com/en-au/pro/updates/vera-receptionist)). Third-party AI receptionists claim integrations with MoeGo, Square and Vagaro, but those claims come from the sellers. Before one goes live, make its first words say that it is an AI and the call is recorded, and set it to send a hurt or ill pet to a vet now and alert you at once. Evaluate with the Layer 1 checklist in [AI receptionist evaluation](../../general/conversion-automation-and-ai/ai-receptionist-evaluation.md) (taxonomy path; may still be in progress) and the [04-ai taxonomy](../../../04-ai/_taxonomy.md).

## Priority order

| Fix first | Cost | Why |
|---|---|---|
| Missed-call reply text ($15–$35 a month) or "text us" voicemail, with the vet line | $0–$35 a month | Largest leak for anyone without a front desk |
| Re-open online booking to new clients with card on file and the bite, health, age and vaccine questions | $0 | Captures after-hours demand |
| LEAD tag or paper log | $0 | Makes follow-up and measurement possible |
| "How did you find us?" field | $0 | Lets you stop paying for weak channels |
| Abandoned-booking capture (plan upgrade) | ~$50–$90 a month more | Worth it once online booking has volume |

## How a groomer makes money with this

- Do the three $0 fixes this week. In the [salon model](../groomer-dollar-math/model-salon.md), 14.7 new-client leads a month are lost to unanswered calls alone, worth about $6,170 a month in three-year revenue; recovering a third of them is roughly $2,000 a month in three-year revenue, or about $860 of margin, if you have open slots.
- Keep the LEAD log for four weeks, then fill in the [scorecard](../grooming-funnel-benchmarks/scorecard.md). The first month's numbers usually show one stage that is far worse than the rest.
