---
title: Minimum viable lead tracker — a copy-paste spreadsheet layout
domain: lead-conversion
layer: general
type: lead-tracking-crm-pipeline
angle: minimum-viable-tracker
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [pipeline-stages.md, lead-source-attribution.md, daily-and-weekly-routine.md, crm-tools-and-vendors.md, ../funnel-metrics-and-benchmarks/metric-definitions.md, ../funnel-metrics-and-benchmarks/scorecard-template.md, ../../pet-industry-specifics/grooming-funnel-benchmarks/measuring-in-grooming-software.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Minimum viable lead tracker

Start with seven columns. That is enough for a solo groomer or a small shop, on paper, in a notes app or in a sheet.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Start here: the seven-column log

One line per new lead, written the same day.

| Time in | Name / pet / breed / phone | Channel and how they heard | First reply | OK to follow up | Outcome | Next step and date |
|---|---|---|---|---|---|---|
| Tue 9:42 | Dana / Milo / mini doodle / 555-0134 | Missed call, Google | 9:55 text | Yes, 12/1 | Booked Thu 9:00 | Send form |
| Tue 2:15 | Sam / Bear / husky / 555-0171 | Instagram DM | 2:28 DM | Yes, 12/1 | Quoted $95–$120 | Text Wed 10:30 |

Each week, count two things: leads that came in, and leads that booked. Ask "OK if I text you about openings?" in the first exchange and write down the yes with its date. Before you offer a new pet a time, ask about bites, health, age and vaccines, and note the answers on the line. A solo groomer's version with reply-time targets is in [batching callbacks](../../pet-industry-specifics/solo-groomer-hands-busy-problem/batching-callbacks.md).

**Few leads?** Eight a month is too few for a percentage: one booking more or less moves it by 12 points. Read each lost lead instead, and look at a rate only after about 50 leads (unsourced rule of thumb), roughly six months at that pace.

Everything below is optional. Move up when several people answer the phone, or when you want response time, show rate and cost per source worked out for you.

## Optional: the full spreadsheet

You can build this in Google Sheets or Excel in about 20 minutes. It has three tabs: `Leads` (one row per lead), `Lists` (dropdown values) and `Summary` (the numbers). The layout is original to this knowledge graph. Formulas are written for Google Sheets; they also work in current Excel.

### Tab 1: `Leads`

#### Header row (copy this line into cell A1, then use Data → Split text to columns)

```
Lead ID,Date in,Time in,Name,Phone,Channel,Source,Source detail,Wants,First response at,Response min,Stage,Fit,Quote $,Booked on,Appt date,Showed,First ticket $,Rebooked,Closed reason,Next action,Next action date,Owner,Notes,OK to follow up,OK date
```

#### What goes in each column

| Col | Header | Type | Rule |
|---|---|---|---|
| A | Lead ID | Number | 1, 2, 3… Never reuse |
| B | Date in | Date | When the inquiry arrived, not when you logged it |
| C | Time in | Time | 24-hour, e.g. 14:35 |
| D | Name | Text | First name is enough at first contact |
| E | Phone | Text | Format as plain text so leading zeros and + signs survive |
| F | Channel | Dropdown | How they contacted you |
| G | Source | Dropdown | What sent them; see [lead-source-attribution.md](lead-source-attribution.md) |
| H | Source detail | Text | Referrer's name, ad campaign, tracking number label, or their own words |
| I | Wants | Text | Service requested, in a few words |
| J | First response at | Date + time | When a person (or approved auto-reply) first responded |
| K | Response min | Formula | Minutes from inquiry to first response |
| L | Stage | Dropdown | Exactly the names in [pipeline-stages.md](pipeline-stages.md) |
| M | Fit | Dropdown | Fit / Fit with conditions / Not now / Not a fit / Unknown |
| N | Quote $ | Number | The price or top of range you gave |
| O | Booked on | Date | The day the appointment was made |
| P | Appt date | Date | First appointment date |
| Q | Showed | Dropdown | Yes / No-show / Late cancel / Cancelled / Rescheduled / (blank until the day) |
| R | First ticket $ | Number | What they paid at visit one |
| S | Rebooked | Dropdown | Yes / No / (blank) |
| T | Closed reason | Dropdown | L1–L10, N1–N2, F1–F5 or Z1–Z3, defined in [reason-codes-and-dispositions.md](reason-codes-and-dispositions.md) |
| U | Next action | Text | "Text follow-up 2", "Call re: Saturday opening" |
| V | Next action date | Date | Required for every open lead |
| W | Owner | Dropdown | Staff initials |
| X | Notes | Text | Anything else, including red-flag numbers |
| Y | OK to follow up | Dropdown | Yes / No / Opted out / (blank = not asked). Ask in the first exchange |
| Z | OK date | Date | The day they said yes; some states require it ([state laws](../calling-texting-compliance/state-laws.md)) |

#### Formula for column K (paste in K2 and fill down)

```
=IF(J2="","",ROUND((J2-(B2+C2))*1440,0))
```

This subtracts the inquiry date and time from the first-response timestamp and converts days to minutes. Enter J as a full date and time (for example `12/24/2026 14:41`).

#### Conditional formatting (Format → Conditional formatting, apply to the whole data range)

| Rule (custom formula) | Colour | Meaning |
|---|---|---|
| `=AND($V2<>"",$V2<TODAY(),$L2<>"Rebooked",$L2<>"Lost",$L2<>"Not a fit",$L2<>"Not a lead")` | Red row | Next action is overdue |
| `=AND($V2="",OR($L2="New",$L2="Contacted",$L2="Qualified",$L2="Offered"))` | Orange row | Open lead with no next action |
| `=AND($L2="New",$J2="")` | Yellow cell in J | Nobody has responded yet |

Freeze the header row and columns A–D. Add a filter to the header row so you can sort by `Next action date`.

### Tab 2: `Lists`

Type these in columns and point each dropdown at its column (Data → Data validation → Dropdown from a range).

```
Channel            Source               Stage           Fit                   Showed        Closed reason
Call - answered    Google Ads           New             Fit                   Yes           L1 No response
Call - missed      Google Maps/GBP      Contacted       Fit with conditions   No-show       L2 Quiet after quote
Text               Google organic       Qualified       Not now               Cancelled     L3 Price
Web form           Facebook/IG ad       Offered         Not a fit             Rescheduled   L4 No suitable time
Web chat           Facebook organic     Booked          Unknown               Late cancel   L5 Booked elsewhere
Instagram DM       Instagram organic    Confirmed                                           L6 Cancelled before visit
Facebook msg       Referral - client    Kept                                                L7 No-show
Online booking     Referral - business  Rebooked                                            L8 No longer needs it
Walk-in            Yelp                 Lost                                                L9 Unknown
Email              Nextdoor             Not a fit                                           L10 Trust or risk
                   Drive-by/sign        Nurture                                             N1 Not now, dated
                   Event/flyer          Not a lead                                          N2 Waitlist
                   Reactivation                                                             F1 Service
                   Other                                                                    F2 Area
                   Unknown                                                                  F3 Safety
                                                                                            F4 Economics
                                                                                            F5 Policy
                                                                                            Z1 Spam or vendor
                                                                                            Z2 Wrong number
                                                                                            Z3 Existing client
```

Keep `Unknown` as a source so that staff do not guess; the aim is to keep it under 15% of leads.

### Tab 3: `Summary`

Put the first day of the period in `B1` and the last day in `B2`. Then paste these. `Leads!` ranges assume up to 2,000 rows.

| Cell | Label | Formula |
|---|---|---|
| B4 | Leads | `=COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!L2:L2000,"<>Not a lead")` |
| B5 | Not a fit | `=COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!M2:M2000,"Not a fit")` |
| B6 | Qualified leads | `=B4-B5` |
| B7 | Booked | `=COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!O2:O2000,"<>")` |
| B8 | Kept | `=COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!Q2:Q2000,"Yes")` |
| B9 | No-shows | `=COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!Q2:Q2000,"No-show")` |
| B10 | Rebooked | `=COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!S2:S2000,"Yes")` |
| B11 | Booking rate (qualified) | `=IF(B6=0,"",B7/B6)` |
| B12 | Show rate (late cancels count as missed) | `=IFERROR(B8/(B8+B9+COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!Q2:Q2000,"Late cancel")),"")` |
| B13 | Lead-to-kept rate | `=IF(B6=0,"",B8/B6)` |
| B14 | Rebook rate | `=IF(B8=0,"",B10/B8)` |
| B15 | Median response (min) | `=IFERROR(MEDIAN(FILTER(Leads!K2:K2000,Leads!B2:B2000>=B1,Leads!B2:B2000<=B2,Leads!K2:K2000<>"")),"")` |
| B16 | Responded within 5 min | `=IFERROR(COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!K2:K2000,"<=5")/COUNTIFS(Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2,Leads!K2:K2000,"<>"),"")` |
| B17 | Revenue from first visits | `=SUMIFS(Leads!R2:R2000,Leads!B2:B2000,">="&B1,Leads!B2:B2000,"<="&B2)` |

These are **cohort** numbers: they follow the leads that arrived in the period, whenever they booked or showed. That is the right way to judge a month of leads, but recent periods will look worse than they are until appointments have happened. Definitions and the cohort-versus-calendar distinction are in [../funnel-metrics-and-benchmarks/metric-definitions.md](../funnel-metrics-and-benchmarks/metric-definitions.md).

#### By-source table

List each source name in `A21:A35`, then:

| Column | Formula (row 21, fill down) |
|---|---|
| B: Leads | `=COUNTIFS(Leads!G$2:G$2000,$A21,Leads!B$2:B$2000,">="&$B$1,Leads!B$2:B$2000,"<="&$B$2,Leads!L$2:L$2000,"<>Not a lead")` |
| C: Booked | `=COUNTIFS(Leads!G$2:G$2000,$A21,Leads!B$2:B$2000,">="&$B$1,Leads!B$2:B$2000,"<="&$B$2,Leads!O$2:O$2000,"<>")` |
| D: Kept | `=COUNTIFS(Leads!G$2:G$2000,$A21,Leads!B$2:B$2000,">="&$B$1,Leads!B$2:B$2000,"<="&$B$2,Leads!Q$2:Q$2000,"Yes")` |
| E: Spend $ | Type in the month's spend for that source |
| F: Cost per lead | `=IF(B21=0,"",E21/B21)` |
| G: Cost per booked | `=IF(C21=0,"",E21/C21)` |
| H: Cost per kept | `=IF(D21=0,"",E21/D21)` |

#### Lost-reason table

List the closed reasons in `A40:A59`, spelled exactly as in the dropdown (for example `L1 No response`), then in B40: `=COUNTIFS(Leads!T$2:T$2000,$A40,Leads!B$2:B$2000,">="&$B$1,Leads!B$2:B$2000,"<="&$B$2)` and fill down.

### A sample of filled rows

| ID | Date in | Time | Name | Channel | Source | Wants | Resp. min | Stage | Fit | Quote | Appt | Showed | Ticket | Rebooked | Closed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 12/01 | 09:12 | Ana | Call - answered | Google Maps/GBP | Full service | 0 | Rebooked | Fit | 85 | 12/04 | Yes | 85 | Yes | |
| 102 | 12/01 | 19:40 | Ben | Web form | Google Ads | Price inquiry | 805 | Lost | Unknown | | | | | | L1 |
| 103 | 12/02 | 11:03 | Cara | Instagram DM | Instagram organic | Full service | 22 | Offered | Fit | 95 | | | | | |
| 104 | 12/02 | 13:30 | Dev | Call - answered | Google Ads | Full service | 0 | Not a fit | Not a fit | | | | | | F2 |
| 105 | 12/03 | 08:15 | Eve | Online booking | Referral - client | Full service | 0 | Lost | Fit | 85 | 12/07 | No-show | | | L7 |

## When to stop using a spreadsheet

Move to a CRM or to your booking software's lead tools ([crm-tools-and-vendors.md](crm-tools-and-vendors.md)) when any of these is true:

- More than about 100 new leads a month (unsourced estimate)
- Three or more people update it and rows are being overwritten
- You want follow-up texts to send automatically from the stage (only to people who gave written consent)
- You have more than one location

## How a groomer makes money with this

- Start the seven-column log today. It costs nothing.
- Log every new inquiry for the next 30 days, including missed calls and price-only questions.
- Each morning, work every line whose next step is due. Follow up only where "OK to follow up" says yes.
- Once a month, count leads and bookings. If you use the full sheet, read `Summary`: booking rate, show rate, median response time, and cost per kept appointment by source. Enter them in the scorecard in [../funnel-metrics-and-benchmarks/scorecard-template.md](../funnel-metrics-and-benchmarks/scorecard-template.md).
- If your grooming software already records some of these fields, see [../../pet-industry-specifics/grooming-funnel-benchmarks/measuring-in-grooming-software.md](../../pet-industry-specifics/grooming-funnel-benchmarks/measuring-in-grooming-software.md) before duplicating them.
