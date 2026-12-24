---
title: Data Hygiene and Fields — A Field Schema for Client and Pet Records
domain: marketing
type: marketing-automation-crm
angle: data-hygiene-and-fields
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./crm-fundamentals.md, ./automation-map.md, ./scripts-and-templates.md, ./metrics.md, ../email-sms-marketing/segmentation.md, ../email-sms-marketing/list-building-and-consent.md, ../booking-funnel/new-client-intake.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../referrals-word-of-mouth/tracking-referrals.md, ../lapsed-customer-reactivation/lapsed-segmentation.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/privacy-laws-by-state.md, ../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Data Hygiene and Fields

Every automation in the [automation map](./automation-map.md) reads fields. If the field is empty, wrong or free text, the automation silently skips that client. This file gives a concrete schema, the rules for entering data, and a cleaning routine. Which fields power which *segments* is covered in [../email-sms-marketing/segmentation.md](../email-sms-marketing/segmentation.md); what to ask on the *intake form* in [../booking-funnel/new-client-intake.md](../booking-funnel/new-client-intake.md). This file is the database side of both.

Field names below are suggestions; map them to whatever your software calls them. **Tier 1** = an automation breaks without it. **Tier 2** = improves targeting. **Tier 3** = nice to have.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Client (household) record

| Field | Type | Tier | Format / allowed values | Used by |
|---|---|---|---|---|
| `client_id` | auto | 1 | System-generated | De-duplication, integrations |
| `first_name`, `last_name` | text | 1 | Proper case, no nicknames in the name field | Merge fields |
| `mobile` | phone | 1 | One number, digits only or E.164 (+15551234567); flag landlines | Every SMS automation |
| `email` | email | 1 | Lower case; one address | Email flows, receipts |
| `preferred_channel` | pick list | 2 | text / email / call | Channel choice |
| `address`, `zip` | text | 1 mobile, 2 salon | USPS format | Routing, direct mail, zone offers |
| `route_zone` | pick list | 1 mobile | Your zone names | Openings matching |
| `consent_sms_transactional` | yes/no | 1 | Default from booking | Reminders |
| `consent_sms_marketing` | yes/no | 1 | Never default to yes | Rebook, win-back, offers |
| `consent_sms_marketing_date` / `_source` / `_wording` | date / pick list / text | 1 | Source: intake form / web form / signed paper / keyword. Wording: which version they agreed to. A spoken yes is not written consent, so it is not on the list | Proof of consent |
| `consent_email_marketing` (+ date) | yes/no | 1 | | Newsletter, flows |
| `opt_out_sms_date`, `opt_out_email_date` | date | 1 | Set by STOP, unsubscribe, or any request to stop, spoken or written. An SMS opt-out also ends marketing calls | Suppression |
| `acquisition_source` | pick list | 1 | Fixed list from [how-did-you-hear](../marketing-analytics-attribution/how-did-you-hear.md): Google search / Google Maps / referral / Facebook-Instagram / Nextdoor / drive-by / vet / other | Channel ROI |
| `referred_by_client_id` | link | 2 | Link to the referrer's record, not a typed name | Referral rewards ([tracking-referrals](../referrals-word-of-mouth/tracking-referrals.md)) |
| `first_visit_date` | date | 1 | Auto | Cohorts, second-visit flow |
| `last_visit_date` | date | 1 | Auto, completed visits only | All retention triggers |
| `next_appt_date` | date | 1 | Auto; blank if none | Suppression |
| `visits_12m`, `spend_12m`, `avg_ticket` | number | 2 | Auto or monthly export | Value tier |
| `value_tier` | pick list | 2 | A / B / C | Call vs automate |
| `member_status` | pick list | 2 | none / active / paused / cancelled / payment-failed | Suppression, dunning |
| `package_balance` | number | 2 | Visits remaining | Balance reminders |
| `card_on_file` | yes/no | 2 | Token held by processor only | Policy enforcement |
| `no_show_count`, `late_cancel_count` | number | 2 | Auto | Deposit rule |
| `flexible_short_notice` | yes/no | 2 | Intake checkbox | Last-minute openings list |
| `preferred_days` | multi-pick | 3 | Mon-Sat, AM/PM | Openings matching |
| `status` | pick list | 1 | lead / active / lapsed / do-not-book / moved / no-living-pet | Global suppression |
| `do_not_contact_reason` | pick list | 1 | requested / dispute / fired client | Global suppression |
| `home_location` | pick list | 1 multi-loc | Location code | Sender identity |

## Pet record

| Field | Type | Tier | Format / allowed values | Used by |
|---|---|---|---|---|
| `pet_id`, link to `client_id` | auto | 1 | | Everything |
| `pet_name` | text | 1 | As the owner spells it | Merge fields (the highest-value personalization there is) |
| `species` | pick list | 1 | dog / cat / other | Service matching |
| `breed` | pick list | 2 | Pick list plus "mix: ___"; not free text | Content, default interval |
| `coat_type` | pick list | 2 | short-smooth / double / curly-wool / drop-silky / wire / doodle-mix | Interval defaults, add-on targeting |
| `size_band` | pick list | 2 | XS / S / M / L / XL by your price bands | Pricing, slot matching |
| `weight_lb` | number | 3 | Updated at visit | Pricing |
| `birth_date` (or `birth_month`) | date | 2 | Month is enough | Birthday flow, senior flag |
| `target_interval_weeks` | number | 1 | Integer 2-16; set by the groomer at checkout | **Every due / overdue trigger** |
| `last_visit_date`, `next_appt_date` | date | 1 | Per pet, auto | Cycle ratio |
| `usual_service` | pick list | 2 | From your menu | Rebook link, quote |
| `usual_addons` | multi-pick | 3 | | Upsell targeting |
| `preferred_groomer` | pick list | 2 | Staff list | Openings, groomer-leaving risk |
| `rabies_expiry` (+ other vaccines you require) | date | 1 where required | | Expiry reminder; blocks booking if you choose |
| `behaviour_flags` | multi-pick | 2 | muzzle / dryer-fear / dog-reactive / senior-handling / bite-history | Slot rules, safety (operations content: [../../02-pet-grooming/](../../02-pet-grooming/)) |
| `health_notes` | text | 2 | Dated entries | Safety; never used in marketing copy |
| `photo_consent` | yes/no | 2 | Default no | Social posts |
| `pet_status` | pick list | 1 | active / inactive / **deceased** | **Hard stop on every message about this pet.** Steps: [automation map](./automation-map.md#hard-stop-when-a-pet-has-died) |
| `deceased_date` | date | 1 | Date you were told | Starts the 30-day marketing pause for a home with other pets |

## Lead record (before the first booking)

Kept short on purpose; full pipeline in [lead-pipeline.md](./lead-pipeline.md).

`lead_id`, `created_at`, `name`, `mobile`, `channel_in` (call / text / web form / DM / walk-in / online-booking-abandon), `source` (same list as `acquisition_source`), `pet_summary` (breed, size, last groom), `safety_answers` (bites, health, age, vaccines; fill before offering a time), `quote_given`, `followup_ok` (yes / no, with date), `stage`, `next_action_date`, `owner`, `lost_reason`.

## Entry rules (the whole hygiene policy on one card)

1. **One household, one record.** Search by mobile number before creating a client. Phone number is the practical unique key; at least one vendor's importer de-duplicates on primary phone (see the import table in [../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md](../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md)).
2. **Pick lists, not typing,** for source, breed, coat, status. "Google", "google maps", "GMB" and "online" are four values that should be one.
3. **Never tick marketing consent for the client.** They tick it, initial it or text a keyword, and the date is saved. A spoken yes is only the cue to hand over the form. See [../email-sms-marketing/list-building-and-consent.md](../email-sms-marketing/list-building-and-consent.md) and [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md) (US; not legal advice).
4. **Set `target_interval_weeks` at every checkout.** It is the one field only a groomer can fill.
5. **Confirm mobile and email aloud at every third visit** ("Still the 0142 number?"). Contact data goes stale; the commonly quoted decay figures (roughly 22-30% a year) come from B2B vendor blogs about job changes, not consumer data (per search summaries of vendor pages, not opened), so treat your own bounce and failed-text counts as the real measure.
6. **Mark a pet that has died before the next client, and a moved client the same day.** Train every staff member that this is not optional.
7. **Notes are not fields.** "Owner said OK to text deals" in a note cannot be filtered. If it matters to an automation, it gets a field.

## Cleaning routine

First time? Do the [one-afternoon cleanup](./client-list-cleanup-afternoon.md), then keep to this table.

| When | Task | Time |
|---|---|---|
| Weekly | Fix every bounced email and failed text from the past week (call or ask at next visit) | 10 min |
| Monthly | Export clients; sort by mobile to find duplicates; merge. Count blanks in Tier 1 fields (see [metrics.md](./metrics.md)) | 30 min |
| Monthly | Review records with `status = active` and no visit in 12+ months; move to lapsed | 10 min |
| Quarterly | Collapse stray tags and source values into the pick lists | 30 min |
| Yearly | Archive (do not delete) records inactive 3+ years; keep opt-out records so you never re-add someone who unsubscribed | 30 min |

**One-time backfill:** for existing pets with no interval, compute the median gap between their last four completed visits from the appointment export and round to the nearest week; default to 6 weeks for haircut breeds and 8-12 for bath-only breeds where there is no history (unsourced starting points; the per-pet method is in [../lapsed-customer-reactivation/lapsed-segmentation.md](../lapsed-customer-reactivation/lapsed-segmentation.md)).

## How a groomer makes money with this

- **Backfill the interval and consent fields first.** In a hypothetical 400-client shop where 30% of pets have no interval, 120 dogs are invisible to the rebook prompt. If a quarter of them make one extra visit a year, that is 30 visits: $2,550 in sales and about $1,017 kept in a commission salon (30 x $33.89), if you have the slots. This is part of the [rebook-prompt gain](../email-sms-marketing/revenue-impact.md), not an addition to it.
- **Fix the bad numbers.** If 8% of mobile numbers are wrong (unsourced estimate), 32 households get no reminder and no rebook prompt. Asking "still the same number?" at the counter is free.
- **Use `acquisition_source` as a pick list** so you can finally see which channel produces clients who stay; feed it to [../customer-lifetime-value-unit-economics/cac-and-payback.md](../customer-lifetime-value-unit-economics/cac-and-payback.md).
- **Flag `flexible_short_notice`.** That one checkbox builds the list that refills cancelled slots ([../booking-funnel/waitlist-and-gap-filling.md](../booking-funnel/waitlist-and-gap-filling.md)).
- **Mark deceased pets.** It costs nothing and prevents the automated message most likely to lose a household.
