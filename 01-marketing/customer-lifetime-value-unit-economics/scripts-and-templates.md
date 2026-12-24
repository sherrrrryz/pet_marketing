---
title: Unit Economics Scripts and Templates
domain: marketing
type: customer-lifetime-value-unit-economics
angle: scripts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [worked-models.md, cohort-analysis.md, playbook.md, metrics.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-budgeting-planning/one-page-marketing-plan.md, ../retention-loyalty-memberships/rebooking-systems.md, ../../04-ai/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Scripts and templates

Copy-paste material. The main model sheet is in [worked-models.md](worked-models.md) and the cohort workbook in [cohort-analysis.md](cohort-analysis.md); this page adds the supporting templates and the words to use with staff, vendors and clients. Sample numbers are hypothetical.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Template 1: expense sorter (variable vs fixed)

Sheet `Expenses`: A = expense line, B = last 12 months total, C = `V` or `F`.

```
Total variable:            =SUMIFS(B:B,C:C,"V")
Total fixed:               =SUMIFS(B:B,C:C,"F")
Variable cost per groom:   =SUMIFS(B:B,C:C,"V")/Grooms
Contribution per groom:    =AvgTicket-SUMIFS(B:B,C:C,"V")/Grooms
Fixed cost per month:      =SUMIFS(B:B,C:C,"F")/12
```

Starter classification:

| Line | V/F |
|---|---|
| Groomer commission; payroll tax on commission; per-dog bather pay | V |
| Shampoo, conditioner, blades, sharpening by usage, bows, ear and nail supplies | V |
| Card processing | V |
| Fuel, generator fuel, per-mile wear (mobile) | V |
| Rent, utilities, insurance, licenses | F |
| Hourly reception, manager salary, hourly bather who is scheduled regardless | F |
| Software, phone, internet, website | F |
| Van loan or lease, vehicle insurance | F |
| Marketing | F (handled separately as CAC) |
| Owner's grooming | V, at the commission or hourly rate you would pay a replacement |

## Template 2: channel CAC tracker

Sheet `Channels`, one row per channel per month:

| A Month | B Channel | C Media spend | D Fees | E Discounts given | F Rewards paid | G Owner hours | H Leads | I First visits |
|---|---|---|---|---|---|---|---|---|
| 2026-11 | Google Ads | 520 | 0 | 0 | 0 | 1 | 17 | 8 |
| 2026-11 | Referral | 0 | 0 | 60 | 120 | 0 | n/a | 6 |

```
J  Total cost:              =C2+D2+E2+F2+G2*OwnerRate
K  Cost per lead:           =IF(H2>0,C2/H2,"")
L  Lead-to-first-visit:     =IF(H2>0,I2/H2,"")
M  CAC:                     =IF(I2>0,J2/I2,"")
N  vs allowable:            =IF(M2="","",IF(M2<=AllowableCAC,"OK","OVER"))
```

Rolling 3-month CAC for a channel (more stable than one month):

```
=SUMIFS(J:J,B:B,"Google Ads",A:A,">="&StartMonth)/SUMIFS(I:I,B:B,"Google Ads",A:A,">="&StartMonth)
```

## Template 3: contribution per hour by service

| A Service | B Price | C Supplies | D Hours | E Commission % |
|---|---|---|---|---|

```
F  Card fee:               =B2*0.026+0.15
G  Labor:                  =B2*E2*1.0765
H  Contribution:           =B2-C2-F2-G2
I  Contribution per hour:  =H2/D2
J  Price to hit target/hr: =(TargetPerHour*D2+C2+0.15)/(1-0.026-E2*1.0765)
```

Sort by column I, lowest first. Column J is the price that would bring the service up to your target contribution per hour.

## Template 4: weekly utilization by day

| | Tue | Wed | Thu | Fri | Sat | Week |
|---|---|---|---|---|---|---|
| Capacity (slots) | | | | | | `=SUM(B2:F2)` |
| Completed | | | | | | `=SUM(B3:F3)` |
| No-shows / late cancels | | | | | | `=SUM(B4:F4)` |
| Utilization | `=B3/B2` | | | | | `=G3/G2` |
| Lost contribution | `=(B2-B3)*ContribPerGroom` | | | | | `=SUM(B6:F6)` |

## Template 5: one-page monthly unit-economics review

```
MONTH: ________   Completed by: ________

1. Utilization ____%   (break-even ____%)   Weakest day: ____ at ____%
2. Contribution per visit $____   (3-month avg $____)
3. New clients ____   (stand-still pace ____ per month)
4. 90-day second-visit rate, cohort of ________: ____ of ____ = ____%
5. CAC by channel vs allowable $____:
     ____________ $____   OK / OVER
     ____________ $____   OK / OVER
     ____________ $____   OK / OVER
6. No-shows ____  x  contribution $____  =  $____ lost

This month the constraint is:   DEMAND  /  CAPACITY  /  STAFF  /  CASH
So the one thing I will do is: _______________________________________
I will stop doing: ___________________________________________________
```

## Template 6: location or groomer scorecard (chains and multi-groomer salons)

| | Site A | Site B | Site C | Site D | Best − worst |
|---|---|---|---|---|---|
| Utilization | | | | | |
| Average ticket | | | | | |
| Rebook-at-checkout rate | | | | | |
| 90-day second-visit rate | | | | | |
| No-show rate | | | | | |
| New clients | | | | | |
| Local CAC | | | | | |
| Four-wall contribution | | | | | |

Rank each row; discuss only the two widest gaps each month.

## Script 1: data request to your booking-software support

> Subject: Export request: appointment history
>
> Hi, I need to export my completed appointment history to CSV for the last 24 months. For each appointment I need: client ID, appointment date, service name, amount charged before tax and tip, staff member, and status (completed, no-show, cancelled). I also need a client list with client ID, date of first appointment, date of last appointment, total number of completed appointments, and the "referral source" field. Can you tell me which reports contain these, or send the export? If a field is not available on my plan, please tell me which plan includes it. Thank you.

## Script 2: request to your bookkeeper

> Could you split a few lines on the monthly P&L from now on? I'd like separate accounts for: (1) groomer commission wages, (2) employer payroll taxes on those wages, (3) grooming supplies used on dogs, (4) card processing fees, (5) retail cost of goods, (6) marketing, with sub-lines for ads, print, and discounts or referral credits. Everything else can stay as it is. I'm tracking contribution per groom and this makes it a two-minute job.

## Script 3: the source question (phone and check-in)

> "And so I can thank the right person: how did you hear about us?"

If the answer is vague ("online"): "Was that a Google search, Google Maps, Facebook or Instagram, or Nextdoor?" If a referral: "Who can I thank?" Record the name; it feeds the referral reward, except for a vet or clinic staff member, who gets a thank-you and nothing of value ([../referrals-word-of-mouth/tracking-referrals.md](../referrals-word-of-mouth/tracking-referrals.md)). Full guidance: [../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md).

## Script 4: explaining the numbers to the team (5-minute huddle)

> "Two numbers decide whether this shop grows: how many first-time clients come back, and how many of our slots are filled. Right now ___ of every 10 new clients come back. Each one who becomes a regular is worth about $___ to the shop over the years and about $___ in commission to whoever grooms them. The thing that moves it most is offering the next appointment before they leave. So from today, at every pick-up: 'Bella's coat will be ready for her next groom around the week of the 14th. I have Thursday at 10 or Saturday at 9, which works? We'll check in about health before the day.' I'll post our rebook number every Friday."

Fill the blanks from your model: in the hypothetical salon, a regular is worth $949 in contribution to the shop and 7 × $42.50 × 4 years = $1,190 in commission to the groomer. Showing staff their own side of the number is what makes it land.

## Script 5: seat-of-the-pants check when someone sells you marketing

Ask any vendor or salesperson:

1. "What does a lead cost with you, and what counts as a lead?"
2. "What share of those leads become paying first visits for businesses like mine?" (If they do not know, assume 30% to 50%, an unsourced planning range.)
3. Compute CAC on the spot: cost per lead ÷ that share, plus any discount they want you to offer.
4. Compare with your allowable CAC. Say: "My ceiling is $___ per new client including the offer. At your numbers I'd be at $___. What can we change to get under it, and can I start with a 60-day test with a tracked number?"

## Prompt for an AI assistant (optional)

> I run a dog grooming [salon / mobile van / home-based business]. Below is a 12-month expense export with names removed. Classify each line as variable per groom or fixed, using the test "does this cost rise if I groom one more dog this week?". Then total each group, and with [N] completed grooms and average ticket $[X], calculate variable cost per groom, contribution per groom and break-even grooms per year. Show the arithmetic and list any lines you were unsure about.

Remove client names and contact details first, and verify the arithmetic in your sheet. More in [`../../04-ai/`](../../04-ai/).

## How a groomer makes money with this

- Send Script 1 and Script 2 today; both are five-minute jobs that remove the two usual blockers (no export, no cost split).
- Start Template 2 this month. After three months you will know your CAC by channel, which most local competitors never learn.
- Fill Template 5 on the first Monday of every month and keep the pages; the "I will stop doing" line saves as much money as the "I will do" line.
- Use Script 4 at one team huddle and post the rebook number weekly. In the hypothetical salon, each extra regular kept is worth $949 to the shop and $1,190 to the groomer, so the incentive is shared.
