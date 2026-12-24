---
title: Tracking Sources — Where Each Marketing Number Comes From
domain: pet-marketing
type: marketing-metrics-and-benchmarks
angle: tracking-sources
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, kpi-definitions.md, monthly-scorecard.md, mistakes.md, ../paid-ads-for-groomers/tracking-and-attribution.md, ../google-business-profile-local-seo/metrics.md, ../referral-programs/tracking-and-tools.md, ../inquiry-and-phone-conversion/_overview.md, ../grooming-marketing-software-stack/_overview.md, ../marketing-compliance-and-legal/_overview.md, ../../04-ai/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tracking Sources: Where Each Marketing Number Comes From

A scorecard is only as good as its inputs. This file lists the six data sources a grooming business has, what each can and cannot tell you, and a two-hour setup that makes source tracking reliable. Ad-platform conversion setup is covered in [../paid-ads-for-groomers/tracking-and-attribution.md](../paid-ads-for-groomers/tracking-and-attribution.md) and is not repeated here.

## The six sources

| # | Source | Gives you | Blind spots |
|---|---|---|---|
| 1 | Grooming software or appointment book | Visits, ticket, rebooking, retention, intervals, no-shows, new versus returning, add-ons | Where the client came from, unless you record it |
| 2 | Client-stated source at intake ("How did you hear about us?") | The client's own answer; the only way to see referrals, van sightings, neighbors, vet recommendations | Memory. People say "Google" for everything online |
| 3 | Google Business Profile performance | Profile views, search terms, taps on call, website clicks, direction requests, messages | Not clients. Taps are not conversations |
| 4 | Ad platforms (Local Services, Google Ads, Meta, Yelp, Nextdoor) | Spend, leads, cost per lead | Each platform credits itself; none knows who showed up |
| 5 | Phone and message logs, with or without call tracking | Call volume, missed calls, response time, which number was dialed | Needs a person or a tool to mark outcomes |
| 6 | Website analytics and tagged links | Visits by source, booking-page clicks, which link or QR code was used | Phone calls and walk-ins |

The rule: **money and retention numbers come from source 1; "where from" comes from source 2, checked against 3 to 6.** Never take a platform's own count of "conversions" as your count of new clients.

## Source 1: grooming software

Reports to find (names differ by product): appointments or sales summary, new versus returning clients, clients without an upcoming appointment, recurring appointments, no-shows and cancellations, and a full appointment export. MoeGo's help center describes a client and pet summary report covering first-time versus returning clients and retention, with the caveat that a client who visits twice in the period is counted twice in its client-type counts ([MoeGo help](https://help.moego.pet/en/articles/14191867-client-pet-summary-report)). It also reports a "rebooked" status: clients with a finished visit in the range and a future appointment after it. The double-counting caveat is typical: check how your software defines each number before trusting a built-in "retention" figure. MyTime's retention report counts clients who return within 30, 45, 60 or 90 days of their first appointment in the range, to any staff member unless you switch on a same-staff filter ([MyTime help](https://help.mytime.com/support/solutions/articles/31000174426-client-retention-report)). A 30-day window marks every six-week client as lost, so that is not the annual retention used in this domain.

If a report is missing, export appointments with pet ID, date, service, price, groomer and status. The step-by-step version of that is in [cohort-analysis-from-software-exports.md](cohort-analysis-from-software-exports.md). Every tier-1 and tier-2 metric in [kpi-definitions.md](kpi-definitions.md) can be computed from that file; spreadsheet formulas are in [../rebooking-and-retention/metrics.md](../rebooking-and-retention/metrics.md). Software comparison is in [../grooming-marketing-software-stack/_overview.md](../grooming-marketing-software-stack/_overview.md).

## Source 2: the intake question

This is the highest-value tracking step and it is free. Make it a required dropdown on the new-client form, not a free-text box, and have whoever books the first visit ask it out loud when the form was skipped.

**Standard source list (copy this exactly; keep it under 15 options):**

1. Google Maps or Google search (found us, no ad)
2. Google ad or "Google Guaranteed" listing
3. Friend, family or neighbor (name: ____)
4. Vet, trainer, daycare or other business (name: ____)
5. Saw the van / drove or walked past
6. Nextdoor or a neighborhood Facebook group
7. Instagram, TikTok or Facebook
8. Yelp
9. Mailer, door hanger or flyer
10. Event or rescue
11. Returning after a long break
12. Other (____)

**Script for the phone or the counter:**

> "Welcome! Quick question so we can thank the right person: how did you first hear about us? ... And did anyone recommend us by name?"

The second question recovers referrals that the client first describes as "I looked you up". When a client says "Google", ask: "Was that on the map, or one of the listings at the very top marked as an ad?" Most people can answer.

## Source 3: Google Business Profile

Google's performance page reports interactions, the search terms people used, views, direction requests, calls, messages and website clicks ([Google](https://support.google.com/business/answer/9918094?hl=en)). Three details from that page matter when you read it:

- Views count unique visitors, at most once per person per day, not impressions.
- Calls are taps on the call button and require a phone number on the profile; they are not answered calls.
- Search-term data refreshes at the start of each month and can lag by up to five days.

Record four numbers monthly: views, calls, website clicks, direction requests. Add a tagged link (below) as your profile's website and booking link so profile traffic is separable in website analytics. Deeper guidance is in [../google-business-profile-local-seo/metrics.md](../google-business-profile-local-seo/metrics.md).

## Source 4: ad platforms

For Local Services Ads, the report shows charged leads, spend, a breakdown by call, message and booking, and credits. Bookings appear only if you mark each lead as booked in the inbox, a feature available in the US and Canada ([Google](https://support.google.com/localservices/answer/6226265?hl=en)). Mark every lead within a day. It takes seconds and turns the report into a real booking rate.

For every platform, record monthly: spend, leads, and then your own count of new clients who named that source or arrived through its tracked number or link.

## Source 5: phone and messages

Most grooming leads arrive by call or text, so this is where tracking usually breaks.

| Option | Cost | What it gives |
|---|---|---|
| Tally sheet by the phone: new-caller inquiries, booked, missed | Free | Booking rate and missed-call count |
| Carrier or phone-app call log reviewed weekly | Free | Missed calls and callback times |
| Call tracking numbers, one per major channel, forwarding to your line | Roughly $30 to $60 a month for a small plan (unsourced estimate; check current vendor pricing) | Calls by channel, missed-call alerts, recordings where legal |
| Missed-call text-back in grooming software or a phone app | Often included | Recovers leads; logs response time |

Cautions: keep your real number as the primary number on your Google Business Profile and directory listings so citations stay consistent (see [../google-business-profile-local-seo/_overview.md](../google-business-profile-local-seo/_overview.md)), and use tracking numbers on ads, mailers and the van. Call recording rules vary: some US states, including California and Florida, require all parties' consent, and Canada requires notice and consent. Check locally before recording; see [../marketing-compliance-and-legal/_overview.md](../marketing-compliance-and-legal/_overview.md).

## Source 6: website analytics and tagged links

Add UTM parameters to every link you control. Google Analytics reads `utm_source`, `utm_medium` and `utm_campaign` from the link and reports them under traffic acquisition; Google recommends always setting all three, and values are case sensitive ([Google Analytics help](https://support.google.com/analytics/answer/10917952?hl=en)).

Ready-to-use patterns (replace the domain):

| Placement | Link |
|---|---|
| Google Business Profile website button | `yoursite.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp` |
| Google Business Profile booking link | `yoursite.com/book?utm_source=google&utm_medium=organic&utm_campaign=gbp-booking` |
| Instagram bio | `yoursite.com/book?utm_source=instagram&utm_medium=social&utm_campaign=bio` |
| Email newsletter | `yoursite.com/book?utm_source=newsletter&utm_medium=email&utm_campaign=2027-01` |
| QR code on a door hanger | `yoursite.com/book?utm_source=doorhanger&utm_medium=print&utm_campaign=oakhill-2027-03` |
| QR code on the van | `yoursite.com/book?utm_source=van&utm_medium=offline&utm_campaign=wrap` |

Use lowercase only and keep a one-page list of the values you use. For print and vehicles, a QR code pointing at a tagged link, or a short promo word the client gives at booking ("mention OAKHILL"), does the same job.

## Reconciling the sources

Platform counts and client answers will disagree. Use this order of trust for "which channel gets credit for this new client":

1. A named referrer (always wins; you owe someone a thank-you).
2. A tracked phone number, tagged link or promo word used at booking.
3. The client's stated source.
4. Platform-reported leads, used only for cost per lead.

Then sanity-check monthly: if Local Services reports 14 charged leads and only 2 new clients named Google ads, either the phone is losing them or clients are answering "Google Maps". Listen to a few calls or ask the follow-up question for a month before changing the budget.

## Two-hour setup checklist

- [ ] Add the required source dropdown and "referred by" field to the intake form (20 minutes)
- [ ] Print the tally sheet for phone inquiries: new caller / booked / missed (10 minutes)
- [ ] Tag the Google Business Profile, social bio, email and booking links with UTM parameters (30 minutes)
- [ ] Turn on missed-call text-back if your software has it (15 minutes)
- [ ] Start marking Local Services leads as booked (5 minutes, then daily)
- [ ] Create the scorecard spreadsheet with one tab per month ([monthly-scorecard.md](monthly-scorecard.md)) (30 minutes)
- [ ] Brief staff on the two intake questions (10 minutes)

## Privacy and data handling

Collect only what you use. Remove names, phone numbers and addresses before uploading an export to any outside tool, including AI assistants ([../../04-ai/_taxonomy.md](../../04-ai/_taxonomy.md)). Canadian businesses fall under federal or provincial privacy law for client data; US state privacy laws mostly exempt very small businesses but check locally.

## How a groomer makes money with this

- Make the source question mandatory today. Within 90 days you will know which channel actually fills chairs, which is the precondition for every budget decision in [revenue-impact.md](revenue-impact.md).
- Count missed calls for two weeks ([call-log-audit](../../05-lead-conversion/general/missed-calls-and-after-hours/call-log-audit.md)). Each recovered call that turns into a new client is worth about $143 of first-year contribution in a commissioned salon and about $520 for a mobile owner-operator ([ltv-and-cac-worked-examples.md](ltv-and-cac-worked-examples.md)).
- Mark Local Services leads as booked so you can see the booking rate by channel.
- Put a tagged QR code on every printed piece so print can be judged like any other channel.
- Record the referrer's name on every referral and thank them within a week ([../referral-programs/tracking-and-tools.md](../referral-programs/tracking-and-tools.md)).
