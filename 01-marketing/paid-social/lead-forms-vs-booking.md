---
title: Lead Forms vs Messages vs Calls vs Booking Page
domain: marketing
type: paid-social
angle: lead-forms-vs-booking
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [meta-ads-local-setup.md, scripts-and-templates.md, metrics.md, ../booking-funnel/online-booking-ux.md, ../booking-funnel/missed-calls-and-speed-to-lead.md, ../booking-funnel/new-client-intake.md, ../booking-funnel/deposits-and-card-on-file.md, ../website-conversion-optimization/service-and-pricing-pages.md, ../sales-phone-scripts/text-and-dm-sales.md, ../legal-compliance/tcpa-sms-and-calls.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Where Should the Ad Send People?

The destination decides more of the result than the ad does. Four options.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Comparison

Ratings are the author's judgment (unsourced) unless a source is linked.

| | Instant form | Message (Messenger / IG DM / WhatsApp) | Call | Website booking page |
|---|---|---|---|---|
| Friction for the prospect | Lowest: two taps, prefilled | Low | Medium | Highest |
| Lead volume | Highest | High | Low | Lowest |
| Lead intent | Lowest | Medium | High | Highest |
| Work for you | Fast outbound follow-up | Live chat during the day | Answer the phone | None if booking is self-serve |
| Needs website tracking | No | No | No | Yes |
| Speed requirement | Minutes | Minutes | Seconds | None |
| Good fit | Salon with a front desk; mobile screening by ZIP | Home-based solo; shops already strong in DMs | Shops that answer every call | Shops with tracked online booking that accepts new clients |

## Decision rules

1. **Does your online booking accept new clients without a call, and can it fire a tracking event?** If yes to both, test the booking page against an instant form. If either is no, do not send cold traffic there.
2. **Can someone text back within 5 minutes during open hours?** If yes, use instant forms. If no, use messages with an automated first reply that says "If your pet is hurt or unwell, call a vet now", or fix staffing first.
3. **Are you a solo groomer with hands in a tub?** Use messages with an instant reply that asks the screening questions and says "If your pet is hurt or unwell, call a vet now"; answer between dogs.
4. **Do most of your bookings already happen by phone and is the phone always answered?** A call ad during staffed hours can work; pair it with missed-call text-back that says "If your pet is hurt or unwell, call a vet now" ([../booking-funnel/missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md)).

Why booking pages often disappoint for grooming: new clients need breed, size, coat condition and vaccination details before a price or duration can be set, and many booking tools gate new clients behind approval. A cold click meets a wall. Fixes are in [../booking-funnel/online-booking-ux.md](../booking-funnel/online-booking-ux.md) and [../booking-funnel/new-client-intake.md](../booking-funnel/new-client-intake.md).

## Instant forms: quality controls

The low friction that makes forms cheap also lets in people who tapped by accident. Controls, in order of effect (ordering is judgment):

| Control | What it does |
|---|---|
| Higher-intent form type | Adds a review screen where the person confirms details before submitting; lead volume drops somewhat and quality rises ([Jon Loomer's guide to instant forms](https://www.jonloomer.com/instant-forms/); a third-party estimate of 20% to 40% fewer leads is not a Meta figure) |
| One typed question | A short-answer field (breed and weight) cannot be auto-filled, so it filters accidental submits |
| Multiple-choice qualifier with conditional logic | Both form types support conditional logic ([Social Media Examiner](https://www.socialmediaexaminer.com/how-to-capture-more-qualified-leads-with-facebook-ads/)); route out-of-area ZIPs or services you do not offer to a polite end screen |
| Set expectations in the intro | "We will text you within minutes from [number]" raises reply rates (unsourced). Add "If your pet is hurt or unwell, call a vet now" |
| Completion screen with a call or booking button | Lets the keen ones act immediately |
| Phone number confirmation | Prefilled numbers can be old; asking the person to confirm helps |

Keep the form to three custom questions at most. A template is in [scripts-and-templates.md](scripts-and-templates.md).

### Consent for follow-up texts

Put two optional, unticked boxes on the form: one for texts about this request and appointments, one for offers. Wording is in [scripts-and-templates.md](scripts-and-templates.md#4-instant-form-template). Neither box may be required to submit.

| Message to a form lead | What you need |
|---|---|
| First reply answering the request | They gave the number and asked. The request box is your record. If it is not ticked, call or email |
| Second and third texts about the same request | Request box ticked. **Pennsylvania:** a new inquiry alone is not enough; get the person's OK to keep following up. **Washington:** any commercial text needs clear consent in advance, even one typed by hand |
| "$15 off this week", monthly openings, any later promotion | Offers box ticked (prior express written consent under the federal rule) |
| Leads from before you added the boxes | Do not add them to a text campaign. Call within three months of the inquiry, or email |

- Send follow-ups 10am to 7pm in the lead's local time, Monday to Saturday, never on legal holidays. An immediate answer to someone who just wrote is a reply, but save any offer for those hours.
- Texas may require registration before a business texts people who have never bought.
- STOP ends all marketing texts and calls. Treat "no thanks" the same way.
- Keep the date, form version and exact wording for each lead. Export it, because platforms delete form data (below).

Sources and state detail: [texts and calls](../legal-compliance/tcpa-sms-and-calls.md). Not legal advice.


**Delivery.** Turn on notifications and connect a sync so leads reach a phone within seconds ([tools-and-vendors.md](tools-and-vendors.md)). Platforms keep form data for a limited time; TikTok states 90 days ([TikTok help](https://ads.tiktok.com/help/article/access-leads-data-on-instant-forms?lang=en)), and Meta also gives 90 days from submission ([Meta help](https://www.facebook.com/business/help/977482022303376), read as a search extract). Export weekly.

## Messages

- Set an instant reply with three questions (breed and size, age and vaccines, bites or health problems) and "If your pet is hurt or unwell, call a vet now" (script in [scripts-and-templates.md](scripts-and-templates.md)).
- Answer inside 15 minutes in open hours; state hours in the auto-reply, and "If your pet is hurt or unwell, call a vet now."
- Move to a booking as soon as you have breed, size, age, vaccines, any health problems or bites, and a day: offer two specific times. A worrying answer goes to a named person first.
- Save replies for price ranges, vaccination requirements and directions.
- Record each conversation that started from an ad in the lead log; message leads are easy to lose.

DM handling in depth: [../organic-social-short-video/dm-to-booking.md](../organic-social-short-video/dm-to-booking.md) and [../sales-phone-scripts/text-and-dm-sales.md](../sales-phone-scripts/text-and-dm-sales.md).

## Calls

- Run only in hours when a person answers.
- Use a tracking number so calls from ads are counted ([../marketing-analytics-attribution/call-and-booking-attribution.md](../marketing-analytics-attribution/call-and-booking-attribution.md)).
- Expect few, good leads. Most feed users will not call a business they met ten seconds ago (unsourced).

## Website booking page

If you use it:

- Land on a page with one job: headline matching the ad, price range, three reviews, "Book" button above the fold ([../website-conversion-optimization/service-and-pricing-pages.md](../website-conversion-optimization/service-and-pricing-pages.md)).
- The page asks bites, health, age and vaccines before it shows any time, and a worrying answer goes to a person.
- Page must load fast on mobile data; feed clicks are impatient ([../website-conversion-optimization/mobile-and-speed.md](../website-conversion-optimization/mobile-and-speed.md)).
- Optimize the campaign for the booking event only if it fires reliably and often; with a handful of bookings a week the system has little to learn from, so optimizing for a more frequent step (form start, button click) may deliver better (judgment, unsourced).
- A card on file or small deposit for new clients may cut no-shows from cold leads, though no controlled grooming study shows it ([../booking-funnel/deposits-and-card-on-file.md](../booking-funnel/deposits-and-card-on-file.md)).

## Worked comparison (hypothetical)

$600 a month, same ads.

| | Instant form (higher intent) | Booking page |
|---|---|---|
| Link clicks | 800 | 800 |
| Conversion | 3.5% submit | 1% book |
| Leads or bookings | 28 leads | 8 bookings |
| Lead-to-kept-visit | 28% | 85% show |
| Kept first appointments | 7.8 | 6.8 |
| Staff time | About 3 hours of follow-up | None |

Roughly equal outcomes by different routes. The form wins when follow-up is fast; the booking page wins when it is not. Run each for three to four weeks and compare kept appointments, not leads.

## TikTok and Nextdoor equivalents

TikTok's Lead Generation objective offers an in-app instant form, messaging, or a website form ([TikTok help](https://ads.tiktok.com/help/article/lead-generation-objective)). Nextdoor small-business ads offer buttons to the Business Page, a custom URL, "Message Me" or "Call Now" per a 2026 review of its help pages ([CO Consulting](https://christopholivierconsulting.com/nextdoor-ads-cost/)). The same decision rules apply.

## How a groomer makes money with this

- Choose the destination by your reply capacity, not by which produces the cheapest lead.
- Switch the form to higher intent and add one typed question; expect fewer, better leads and less time wasted chasing.
- Time a test lead today. If nobody sees it for an hour, fix notifications before buying another click.
- If the booking page is your destination, make sure a new client can finish booking on a phone in under two minutes without calling.
