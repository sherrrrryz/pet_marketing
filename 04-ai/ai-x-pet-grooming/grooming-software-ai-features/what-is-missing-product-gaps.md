---
title: What no grooming platform ships yet — eight product gaps and the workaround for each (Dec 2026)
domain: ai
type: grooming-software-ai-features
angle: what-is-missing-product-gaps
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, vendor-by-vendor-feature-matrix.md, api-zapier-and-reserve-with-google-matrix.md, ai-first-grooming-platforms.md, quarterly-reverification-checklist.md, switching-and-data-export.md, ../ai-booking-and-scheduling/appointment-duration-estimation.md, ../ai-booking-and-scheduling/duration-analysis-worked-example.md, ../ai-booking-and-scheduling/new-client-intake-and-vaccine-capture.md, ../no-show-prediction-and-prevention/risk-scoring-methods.md, ../ai-client-communication-and-records/voice-notes-to-records.md, ../ai-dynamic-pricing-and-quoting/instant-quote-tools.md, ../computer-vision-coat-breed-style/, ../../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/ai-timed-triggers.md, ../../no-code-workflows/grooming-software-integration-access.md, ../../build-vs-buy/, ../../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/gaps-and-workarounds.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# What is missing: product gaps and workarounds

The AI that grooming platforms sell today sits at the front door: answering calls, replying to texts, drafting marketing. The AI that would change a groomer's day sits at the table and in the calendar, and almost none of it has shipped. This file lists eight capabilities that were **not found on any grooming-first platform's own pages on 24 Dec 2026**, says what the nearest shipped thing is, and gives the workaround you can run this month with a general AI assistant and an export.

"Not found" is a statement about public vendor pages, not a guarantee. Where a third party claims a vendor has the feature, that is noted. If a salesperson tells you their product does one of these, ask to see it working on your own data.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The eight gaps at a glance

| # | Capability | Nearest thing that ships | Workaround lives in |
|---|---|---|---|
| 1 | Appointment lengths learned from your history | Stored durations per service, per staff (MoeGo) and per pet (MoeGo, Teddy) that you type in | [appointment-duration-estimation](../ai-booking-and-scheduling/appointment-duration-estimation.md) |
| 2 | No-show risk score per booking | No-show history on the client profile; deposits and reminders | [risk-scoring-methods](../no-show-prediction-and-prevention/risk-scoring-methods.md) |
| 3 | Groom notes by voice at the table | Call summaries (MoeGo Calling beta), report-card forms | [voice-notes-to-records](../ai-client-communication-and-records/voice-notes-to-records.md) |
| 4 | Win-back that predicts each client's own rhythm | Fixed-interval rebook and comeback reminders | [winback-sequences](../../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md) |
| 5 | Reading uploaded vaccine certificates | Upload and expiry-date fields a person fills in | [new-client-intake-and-vaccine-capture](../ai-booking-and-scheduling/new-client-intake-and-vaccine-capture.md) |
| 6 | Coat-condition assessment from an intake photo | Photo upload; breed suggestion from a photo (Groomify, vendor label) | [instant-quote-tools](../ai-dynamic-pricing-and-quoting/instant-quote-tools.md) |
| 7 | "Ask your data" inside pet-specific software | Dashboards; exports | [switching-and-data-export](switching-and-data-export.md) |
| 8 | Booking conversions sent to Google Ads and Meta | A GA4 ID field (MoeGo); nothing on most | [connection matrix](api-zapier-and-reserve-with-google-matrix.md) |

## 1. Learned appointment durations

**What it would do.** Look at how long each dog actually took, and set the next booking's length for that dog, breed, coat condition and groomer without anyone maintaining a table.

**What exists.** Places to store a number: MoeGo keeps a duration per service, a custom duration per staff member, and a saved price and duration per pet ([help article](https://help.moego.pet/en/articles/14133446-how-to-save-a-custom-price-and-duration-for-a-pet)); Teddy added saved prices and durations per pet on 16 Dec 2026 ([changelog](https://tryteddy.com/changelog)). In both, a person enters the number. No vendor page read for this folder describes a model that learns it. One booking product, Anolla, markets predicted durations from dog profiles; that is a vendor claim seen in a search summary, not verified.

**Workaround.** A three-week time log, a spreadsheet and an assistant that can run code. Full method in [appointment-duration-estimation](../ai-booking-and-scheduling/appointment-duration-estimation.md); a complete 60-row example with formulas, results and dollar math in [duration-analysis-worked-example](../ai-booking-and-scheduling/duration-analysis-worked-example.md). Repeat every six months.

**Worth.** In the worked example the table was worth about $21,000 a year of revenue in corrected prices for a two-groomer shop (about $10,000 kept after commission), plus the end of most late pickups (illustrative data).

## 2. No-show risk scores

**What it would do.** Flag a booking as high risk before the day, from the client's history, booking channel, lead time and day of week, and ask for a deposit or a second confirmation only from those clients.

**What exists.** A check of five platforms in the neighbouring folder found none publishing a prediction or risk flag; profiles show past no-shows and that is all ([tools and vendors](../no-show-prediction-and-prevention/tools-and-vendors.md)). A software-agency blog asserts that MoeGo and Gingr have no-show prediction models; nothing on either vendor's own pages supported that when read, so treat it as not verified.

**Workaround.** A five-factor points score in a spreadsheet, or the same thing asked of an assistant with your appointment export: [risk-scoring-methods](../no-show-prediction-and-prevention/risk-scoring-methods.md). Then apply deposits by tier ([deposit automation](../no-show-prediction-and-prevention/deposit-and-policy-automation.md)).

**Worth.** A salon with 40 appointments a week and a 6% no-show rate loses about 2.4 slots a week. Cutting that by a third at a $78 ticket recovers roughly $62 a week, or $3,200 a year of revenue, about $1,400 kept on commission (unsourced estimate; your rate is in your own export).

## 3. Groom notes by voice

**What it would do.** The groomer says "Murphy, matting behind both ears, shaved to a 5 there, sore-looking patch on left hip, tell mum, used the hypoallergenic shampoo, 110 minutes" with clippers still in hand, and a structured note lands on the pet record with a draft message to the owner.

**What exists.** Veterinary software has this as AI scribes. In grooming, the nearest shipped items are phone-call summaries: MoeGo Calling's AI summaries are a closed beta, and Fresha and Booksy offer call transcripts ([feature matrix](vendor-by-vendor-feature-matrix.md)). One third-party phone-agent vendor, FetchDesk, says on its landing page that voice notes let staff update pet profiles in Gingr ([FetchDesk](https://fetchdesk-landing.pages.dev/)); that is a vendor claim about an add-on, not a platform feature, and it was not tested.

**Workaround.** The voice input in any assistant's phone app plus one saved prompt, then paste into the pet note: [voice-notes-to-records](../ai-client-communication-and-records/voice-notes-to-records.md). About 30 seconds a dog.

**Worth.** Mostly retention and upsell: a note that says "sore-looking patch, left hip" becomes a same-day message suggesting the owner show it to their vet, and a client who feels looked after. The groomer decides what to report; the AI only writes it down. Not dollarized here.

## 4. Win-back that learns each client's rhythm

**What it would do.** Notice that the Hendersons come every 5 weeks and are now at 8, while the Patels come every 12 and are fine at 10, and message only the first, at the right moment, with the right offer.

**What exists.** Fixed-interval reminders are common and useful: comeback reminders (Groomer.io), rebook reminders (MoeGo), an overdue-pets-near-your-route finder (Groomsoft). The general platforms can list lapsed clients when asked: Square's Squaremates, GlossGenius Growth Analyst, Vagaro's Vera. Human-salon software has gone further; Zenoti markets a retention feature that scores each guest against their own rhythm ([Zenoti](https://www.zenoti.com/ai-workforce/ai-retention-manager), vendor claim), and GlossGenius says its Marketer agent learns how often each client visits and reminds them when due ([GlossGenius](https://glossgenius.com/marketer), vendor claim). No grooming-first platform page read described per-client rhythm prediction.

**Workaround.** Export appointments, ask an assistant to compute each pet's median gap between visits and list pets now beyond 1.5 times their own gap, then send the sequences in [winback-sequences](../../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md). Text only clients who agreed to marketing texts and have not opted out when you send, 10am-7pm Monday to Saturday, no legal holidays, and take out pets that have died. Timing logic is in [ai-timed-triggers](../../ai-x-pet-marketing/ai-rebooking-and-winback/ai-timed-triggers.md); the non-AI campaign is in [database reactivation](../../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md).

```
From the attached appointment export, for each pet with 3+ completed visits:
compute the median days between visits and the days since the last visit.
List pets where days since last visit is more than 1.5x their own median
and there is no future appointment. Leave out pets marked deceased. Show pet, owner first name, usual gap,
days overdue, last service, lifetime spend. Sort by lifetime spend.
Use code; do not estimate.
```

**Worth.** For 600 active clients, a typical overdue list is 60-120 names; winning back 15 at $78 is $1,170 of revenue per run, about $500 kept on commission (unsourced estimate).

## 5. Vaccine-certificate reading

**What it would do.** The owner uploads a photo of the rabies certificate; the system reads the pet name, vaccine and expiry date, fills the record, and flags mismatches for a person.

**What exists.** Grooming platforms accept the upload and store an expiry date that a person types. One pet-care platform built for boarding and daycare does ship the reading: RunLoyal's Scout AI Vax Verify scans uploaded documents and enters dates, with staff reviewing them and fixing any where names did not match ([RunLoyal support](https://support.runloyal.com/support/solutions/articles/154000251798-vax-verify)). KennelBooker lists an AI vaccination checker as in development. So this gap is closing from the boarding side first.

**Workaround.** Read certificates with a general assistant in a weekly batch, and keep a person as the checker: steps and prompt in [new-client-intake-and-vaccine-capture](../ai-booking-and-scheduling/new-client-intake-and-vaccine-capture.md).

**Worth.** Time and risk. Ten new clients a week at three minutes of squinting and typing each is 26 hours a year, and one lapsed rabies record found before a bite claim rather than after.

## 6. Coat condition from an intake photo

**What it would do.** Look at the side-view photo a new client uploads and say "likely matted at ears and legs; ask if a mat circles a leg, tail, ear or neck, or if there are sores, swelling, a bad smell or maggots (vet first if so). If not, a person can offer the long slot and send the matting policy".

**What exists.** Photo upload at booking. Groomify lists breed suggestion from a pet's photo, which is a different job ([pricing](https://www.groomify.ai/pricing)). No platform page read claimed matting or condition assessment.

**Workaround.** Ask a general assistant to triage the photo against your own rules; it is a second opinion for the person approving the request, never a quote on its own. Prompt and limits in [new-client-intake-and-vaccine-capture](../ai-booking-and-scheduling/new-client-intake-and-vaccine-capture.md); pricing side in [instant-quote-tools](../ai-dynamic-pricing-and-quoting/instant-quote-tools.md).

**Worth.** Each matted dog booked into a standard slot costs about an hour of unplanned time. In the worked example that was 5 dogs in 60.

## 7. "Ask your data" inside pet-specific software

**What exists.** It works today in Square, GlossGenius and Vagaro. In pet software, Gingr lists it with a Q2 2026 date that could not be confirmed as live; Teddy's Ask Teddy acts on the calendar, clients and payroll, builds revenue reports and finds lapsed clients (vendor claim); Groomify labels an "AI Insights" agent. MoeGo, DaySmart Pet and Pawfinity show dashboards only.

**Workaround.** Monthly export plus an assistant. Export paths and prompts in [switching-and-data-export](switching-and-data-export.md).

## 8. Booking conversions for ad platforms

**What exists.** A GA4 Measurement ID field in MoeGo; GA4, Meta Pixel and Google Ads guides at Fresha; nothing found elsewhere ([connection matrix](api-zapier-and-reserve-with-google-matrix.md)).

**Workaround.** Track the "Book now" click on your own website as the conversion, and reconcile against the software's booking report monthly. Setup in [GA4 basics](../../../01-marketing/marketing-analytics-attribution/ga4-basics.md).

## Why these gaps exist, and what that tells you

- **The data is thin.** Platforms record booked length, not actual length; few record why a client lapsed. Gaps 1, 2 and 4 need data the software does not yet collect, which is why your own log beats their roadmap.
- **Selling to owners is easier at the front door.** A receptionist that answers a missed call has an obvious price. A better duration table does not.
- **Closed systems slow outside builders.** With no public API on most pet platforms ([integration access](../../no-code-workflows/grooming-software-integration-access.md)), a third party cannot easily add these features for you.

The practical conclusion: do not wait and do not switch software for a promised version of any of these. Every one has a workaround that costs a $20 a month assistant and an hour or two.

## Feature-request note to send your vendor

```
I'm a [PLAN] customer with [N] groomers. Three things would change how I
use [SOFTWARE]:
1. Record actual start and finish times per appointment and let me export
   them, so durations can be set from real data.
2. An appointment export I can schedule weekly (CSV), including pet ID,
   service, groomer, status, booked minutes and price.
3. [PICK ONE: read uploaded vaccine certificates / voice notes to the pet
   record / a no-show risk flag on new bookings].
Is any of this on your roadmap, and for which quarter?
```

The first two requests are the ones that unlock all eight workarounds.

Ways to live with the lead-handling gaps today are in [gaps and workarounds](../../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/gaps-and-workarounds.md).

## How a groomer makes money with this

1. **Pick the gap that matches your biggest leak and run its workaround this month.** Running late: gap 1. Empty slots from no-shows: gap 2. Quiet weeks: gap 4.
2. **Start logging actual times now.** It costs a clipboard and it is the input the software will need whenever it does ship learned durations.
3. **Use the gaps as demo questions.** "Show me a no-show risk score on my data" ends a lot of vague AI claims in one sentence ([demo questions](mistakes-and-demo-questions.md)).
4. **Re-check quarterly.** These are the cells most likely to flip; the watch list is in [quarterly-reverification-checklist](quarterly-reverification-checklist.md).
5. **If you run several locations and a gap costs you real money,** price a small custom build against the workaround; see [../../build-vs-buy/](../../build-vs-buy/).
