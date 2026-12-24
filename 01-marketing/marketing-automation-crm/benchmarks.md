---
title: Marketing Automation and CRM — Benchmarks
domain: marketing
type: marketing-automation-crm
angle: benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./metrics.md, ./booking-software-as-crm.md, ./integrations-and-zapier.md, ./revenue-impact.md, ../email-sms-marketing/benchmarks.md, ../booking-funnel/benchmarks.md, ../lapsed-customer-reactivation/benchmarks.md, ../retention-loyalty-memberships/benchmarks.md, ../customer-lifetime-value-unit-economics/benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Benchmarks

Honest summary first: **there is no published benchmark for CRM data quality or automation coverage in pet grooming.** What exists is (a) vendor list prices, which are facts, (b) general small-business CRM surveys, mostly vendor-sponsored, and (c) message-performance benchmarks, which belong to the sibling types. This file collects (a) and (b), points to (c), and gives clearly labeled working targets for the rest.

## Small-business CRM use

| Finding | Number | Source and quality |
|---|---|---|
| US small businesses (≤100 employees) not using a CRM | 56% | Bigin by Zoho / SMB Group, 2023, 1,500+ respondents ([Bigin](https://www.bigin.com/lp/state-of-customer-operations-2023.html)); vendor-commissioned |
| Non-users who say they are too small to need one | about 48% | Same |
| CRM users reporting 5-10 hours a week saved | 42% | Same; self-reported |
| CRM users spending over $100 a month on it | 52% | Same |

Other adoption figures circulating in CRM-vendor roundups range from 50% to 71% for small firms and could not be traced to a primary survey (per search summaries, pages not opened); do not rely on them.

## What the software costs (list prices read 24 Dec 2026)

| Item | Price | Source |
|---|---|---|
| Grooming platform, entry tier | $29-$109/mo (DaySmart Pet Basic $29 with its payments; MoeGo mobile $49, salon $79; Pawfinity $65; PetLinx $74; Gingr Spa $109) | Vendor pricing pages linked in [booking-software-as-crm.md](./booking-software-as-crm.md) |
| Tier that names marketing automation | MoeGo salon Growth $149 and Ultimate $239 per location; DaySmart Pet Deluxe Growth $149 with payments; Square Plus $49 per location, with unlimited marketing email and 500 texts | Same; [Square](https://squareup.com/us/en/software/marketing/pricing) |
| General appointment tool | Square Appointments Free $0, Plus $49, Premium $149 per location | [Square](https://squareup.com/us/en/appointments/pricing) |
| Per-text price where metered | $0.05 falling to $0.035 by volume, plus US carrier surcharge | [Pawfinity](https://www.pawfinity.com/pricing/) |
| Included texts where bundled, per month | 200-900 per van (MoeGo mobile); 300-1,350 per location (MoeGo salon); 500-2,500 (DaySmart Pet) | Vendor pages |
| Zapier | Free: 100 tasks/mo; Professional from $19.99/mo annual or $29.99 monthly for 750 tasks | [Zapier](https://zapier.com/pricing) |
| Make | Free: 1,000 credits/mo; Core $11/mo at 10,000 credits | [Make](https://www.make.com/en/pricing) |
| General CRM, free tier | HubSpot: 1,000 contacts, 2 users, 2,000 emails/mo; Starter list price $20 per seat/mo, with new-customer promotions at $7-$10 | [HubSpot](https://www.hubspot.com/pricing/crm) |

**Rule-of-thumb budget (unsourced estimate):** a single-location groomer's whole CRM-and-automation layer should cost roughly $80-$300 a month, or about 1-4 average grooms. Above that, ask which automation-map row the extra money unlocks.

## Message and funnel performance (owned elsewhere)

| Topic | Where the sourced numbers are |
|---|---|
| Flows versus broadcasts, open/click/opt-out rates, cost per text | [../email-sms-marketing/benchmarks.md](../email-sms-marketing/benchmarks.md) |
| Answer rates, speed to lead, no-show rates, reminder effect | [../booking-funnel/benchmarks.md](../booking-funnel/benchmarks.md) |
| Reactivation rates by channel | [../lapsed-customer-reactivation/benchmarks.md](../lapsed-customer-reactivation/benchmarks.md) |
| Rebook and retention rates | [../retention-loyalty-memberships/benchmarks.md](../retention-loyalty-memberships/benchmarks.md) |

One number worth repeating here because it justifies the whole folder: in Klaviyo's benchmark data, automated flows generate nearly 41% of email revenue from 5.3% of sends ([Klaviyo, 2026](https://www.klaviyo.com/products/email-marketing/benchmarks), more than 183,000 customers). That is mostly online retail, and it is revenue *credited* to the email, not sales that would have been lost without it.

## Data quality: working targets, not benchmarks

No grooming or consumer-services study of contact-data decay turned up. The frequently quoted "22-30% of contact data goes bad each year" comes from B2B data vendors and reflects job changes (per search summaries of vendor blogs, not opened). Use your own failed-text and bounce counts. The targets below are **unsourced working targets** for active clients (a visit in the last 12 months):

| Measure | Acceptable | Good |
|---|---|---|
| Valid mobile on file | 95% | 98%+ |
| Email on file | 70% | 85%+ |
| SMS marketing consent recorded with date | 50% | 75%+ |
| Pets with a target interval | 80% | 95%+ |
| Acquisition source filled (clients added in last 12 months) | 80% | 95%+ |
| Duplicate records | under 3% | under 1% |
| Text delivery failures per month | under 3% | under 1% |
| Email hard bounces per send | under 2% | under 0.5% |

## Automation coverage: working targets

| Measure | Launch | Established |
|---|---|---|
| Core rows live (B1, B5, R1, V4, P1, L1) | 3 of 6 | 6 of 6 |
| Share of completed visits that trigger a review request | 60% | 90%+ |
| Share of due pets (no future booking) that receive a prompt within 7 days of due date | 60% | 95%+ |
| Inquiries logged in the pipeline | 70% | 95%+ |
| First response to an inquiry in business hours | under 30 min | under 5 min (see [speed-to-lead evidence](../booking-funnel/missed-calls-and-speed-to-lead.md)) |
| Automations tested in the last 30 days | half | all |

All unsourced; calibrate against your own first 60 days.

## How a groomer makes money with this

- Compare your software bill with the cost table. If you pay for a tier that names rebook and review automation and those map rows are off, either drop the tier or set them up properly: test the stops first, then send only to clients with dated written marketing consent, 10am to 7pm Monday to Saturday.
- Score your own data against the working targets; the lowest-scoring Tier 1 field is this month's project.
- Do not wait for an industry benchmark that does not exist. Record your own baseline (day 30 of the [playbook](./playbook.md)) and beat it; in a market this small, your own trend is the only reliable comparison.
- Treat vendor-survey time savings (5-10 hours a week) as an upper bound. For a groomer, an hour saved is only worth money if it becomes a groom or a follow-up call.
