---
title: Build Your Lapsed List in a Spreadsheet
domain: marketing
type: lapsed-customer-reactivation
angle: lapsed-list-spreadsheet-method
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [lapsed-segmentation.md, metrics.md, phone-win-back-call-guide.md, database-reactivation-campaign.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../legal-compliance/tcpa-sms-and-calls.md, ../../05-lead-conversion/pet-industry-specifics/pet-loss-and-sensitive-replies/list-hygiene.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Build Your Lapsed List in a Spreadsheet

Two exports, two tabs, about an hour the first time (estimate). You get three things: who is late, who you may contact and how, and **how many late clients come back without any message**. That last number tells you whether win-back is really earning anything.

What each segment means, and why late is measured against the dog's own interval, is in [lapsed-segmentation.md](lapsed-segmentation.md). The formulas below are for Google Sheets or Excel 365. Test them on five dogs you know before you trust them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: export

Ask your booking software for:

1. **Completed appointments**, last 24 months: pet ID, client ID, date. Leave out no-shows and cancellations.
2. **Pets and clients**: names, status, birth year, contact permission, average ticket, any future booking.

No pet ID? Join client ID and pet name, for example `1042-Bella`.

## Step 2: the Visits tab

Paste the appointments, then sort by pet ID, then by date, oldest first. If a dog has two rows on one day, keep one.

| Column | Contents | Formula in row 2, copied down |
|---|---|---|
| A | Pet ID | pasted |
| B | Client ID | pasted |
| C | Visit date | pasted |
| D | Days since previous visit | `=IF(A2=A1,C2-C1,"")` |

## Step 3: the Pets tab

One row per pet. Columns A to K are pasted or typed.

| Column | Contents |
|---|---|
| A, B | Pet ID, client ID |
| C, D | Owner first name, pet name |
| E | Status: `Active`, `Deceased`, `Rehomed`, `Moved`, `Do not rebook`, `Complaint` |
| F | Pet's birth year |
| G | Default interval in days, from the [coat table](lapsed-segmentation.md) |
| H | Future booking: `Y` or `N` |
| I | Text permission: `Written`, `Reminders only`, `Stopped` |
| J | Email allowed: `Y` or `N` |
| K | Average ticket |

Then add the calculated columns:

| Column | Result | Formula in row 2 |
|---|---|---|
| L | Last visit | `=MAXIFS(Visits!C:C,Visits!A:A,A2)` |
| M | Usual interval | `=IF(COUNTIFS(Visits!A:A,A2,Visits!D:D,">0")>=2,MEDIAN(FILTER(Visits!D:D,Visits!A:A=A2,ISNUMBER(Visits!D:D))),G2)` |
| N | Days since | `=TODAY()-L2` |
| O | Lateness ratio | `=N2/M2` |
| P | Segment | `=IF(H2="Y","Active",IF(N2>730,"Archive",IF(O2<1,"Active",IF(O2<1.25,"Due",IF(OR(O2>4,N2>365),"Lost",IF(O2<2,"Overdue","At-risk"))))))` |
| Q | Household last seen | `=MAXIFS(Visits!C:C,Visits!B:B,B2)` |
| R | Value, last active year | `=K2*COUNTIFS(Visits!A:A,A2,Visits!C:C,">"&EDATE(L2,-12))` |
| S | Safe to contact? | `=IF(E2<>"Active","No: "&E2,IF(H2="Y","No: booked",IF(TODAY()-Q2<M2,"Ask in person",IF(F2="","By hand: no birth year",IF(YEAR(L2)-F2>=12,"By hand: older pet","OK")))))` |
| T | Channel | `=IF(S2<>"OK",S2,IF(I2="Written","Text",IF(J2="Y","Email",IF(AND(I2<>"Stopped",N2<=365),"Call","Mail"))))` |

A blank status counts as "not Active", so an unfinished row is never sent by mistake.

**Worked example (made up).** Bella came on June 1, July 13, August 24 and October 5. Her usual interval is 42 days. On December 24 it has been 80 days. 80 ÷ 42 = 1.9, so she is overdue and close to at-risk. Four visits at $85 make her value $340.

## Step 4: read three groups by eye

The formulas cannot know what happened at home. Before any send, look at:

1. **"By hand: older pet" and "By hand: no birth year."** Look up or estimate a missing birth year from the notes, then fill it in. Twelve is a working age line; use ten for giant breeds. A long silence from an old dog's family may mean the dog has died. Leave them out of every automatic message. If you write, use a note that is safe either way and does not name the pet. Wording and software steps are in [list hygiene for deceased pets](../../05-lead-conversion/pet-industry-specifics/pet-loss-and-sensitive-replies/list-hygiene.md).
2. **"Ask in person."** This also marks dogs that are not due yet; skip those (column P says Active). For the rest, the family still visits with one pet and another has stopped. Do not text. At the next visit, ask "How's everyone at home?" and let them tell you.
3. **Your top 20 by value.** Read the notes. Look for illness, a complaint or a move.

When you learn that a pet has died, change its status the same minute, cancel anything booked, and check any other tool that holds a copy of your list. Then answer the owner, not the spreadsheet.

## Step 5: check permission

Column T applies this folder's rules:

- **Text** only with written consent to marketing texts. Reminder consent is not enough.
- **Stopped** means no marketing texts and no calls. A STOP covers both.
- **Call** only if the last visit was within 12 months. Longer gaps need the checks in the [phone guide](phone-win-back-call-guide.md).
- **Canada:** the table does not cover it. Texts and email need consent under [CASL](../legal-compliance/canada-casl.md).

The full rules are in [texts and calls](../legal-compliance/tcpa-sms-and-calls.md). Send 10 a.m. to 7 p.m. Monday to Saturday, never on legal holidays.

## Step 6: find out who returns anyway

Your own history holds the answer, if you were not already sending win-back messages. Put `1.25` in a cell on a tab named `Settings`, cell B1. Then add to the Visits tab:

| Column | Result | Formula in row 2 |
|---|---|---|
| E | Usual interval | `=XLOOKUP(A2,Pets!A:A,Pets!M:M)` |
| F | Days to next visit | `=IF(A3=A2,C3-C2,"")` |
| G | Became late at least 30 days ago | `=IF(AND(IF(F2="",TODAY()-C2,F2)>Settings!$B$1*E2,TODAY()-C2>=Settings!$B$1*E2+30),1,0)` |
| H | Came back within 30 days of that | `=IF(AND(G2=1,ISNUMBER(F2),F2<=Settings!$B$1*E2+30),1,0)` |

**Return-anyway rate** = `=SUM(H:H)/SUM(G:G)`

Change B1 to `2` for at-risk and `4` for lost. For at-risk, this counts only dogs who actually reached twice their interval.

**Example (made up).** Over two years, dogs became overdue 240 times. In 31 cases the dog was back within 30 days. That is 13% with no win-back at all. If your first campaign brings back 20%, the campaign added about 7 points, not 20.

Limits: reminders you sent in the past are baked in, busy seasons differ, and dogs with one visit rely on the default interval. Use at least 100 late cases before you lean on the number. A [holdout](metrics.md) is stronger proof.

## Step 7: make the send list

1. Keep rows where T says Text, Email, Call or Mail.
2. Remove the whole client if any of their pets is marked `Complaint` or `Do not rebook`, has died recently, or has a future booking. Then keep one row per client ID, so a two-dog home gets one message.
3. Sort by segment, then by value, highest first.
4. Copy the result **as values** to a new tab named with the date. This is your record of who was contacted and in which segment. Do not let it recalculate.
5. Cut the list to your open slots ([wave size](database-reactivation-campaign.md)).

Repeat monthly. With the formulas in place, it is a paste, a sort and a read.

**Privacy:** the file holds names and numbers. Keep it in one protected place, share it with as few people as possible, and remove contact details before you paste any of it into an outside AI tool.

## How a groomer makes money with this

- **Contact the right 20 first.** Sorting by value puts a 7-visit regular ahead of a one-time nail trim.
- **Count only extra clients.** In the [example salon](revenue-impact.md) an extra returning client is worth about $97 of contribution over 12 months. A client who was coming anyway is worth nothing extra.
- **Spend where the gap is widest.** If 13% of overdue dogs return alone and almost no at-risk dogs do, your phone time belongs with the at-risk list.
- **Run it before buying software.** An hour with an export shows whether you have 20 lapsed clients or 200.
