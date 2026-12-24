---
title: Scripts and Templates — Budget Sheet, Scorecard, Review Agenda, Calendar Grid, Vendor Wording
domain: marketing
type: marketing-budgeting-planning
angle: scripts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [playbook.md, one-page-marketing-plan.md, ninety-day-plan.md, annual-marketing-calendar.md, roi-and-payback-rules.md, metrics.md, ../customer-lifetime-value-unit-economics/scripts-and-templates.md, ../marketing-team-outsourcing-agencies/vendor-scorecard.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../experimentation-testing/test-log-template.md, ../sales-phone-scripts/front-desk-training.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Scripts and templates

Copy-paste material for the routines in [playbook.md](playbook.md). The two largest templates live on their own pages: the [one-page marketing plan](one-page-marketing-plan.md) and the [ninety-day plan](ninety-day-plan.md). Spreadsheet formulas work in Google Sheets and Excel. Example values are hypothetical.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. Budget sheet (tab "Budget")

One row per line, one column per month. Columns A to D are labels; E onward are months, planned and actual side by side.

```
Row 1:  AAC | 90 |  Payback window | 6 months |  Stop-loss | 270 |  Revenue target/mo | 25500

      A (Line)                     B (Bucket)  C (Fixed/Var)  D (Owner)   E (Jan plan)  F (Jan actual)  G (Feb plan) ...
 3    Email/SMS tool               Keep        Fixed          Owner       50
 4    Win-back offers redeemed     Keep        Variable       Front desk  60
 5    Referral rewards             Multiply    Variable       Front desk  150
 6    Review cards, signage        Multiply    Fixed          Owner       10
 7    Partner cards / basket       Multiply    Variable       Owner       60
 8    Google Search / LSA          Capture     Variable       Owner       1015
 9    Call tracking                Capture     Fixed          Owner       55
10    Meta retargeting             Create      Variable       Owner       100
11    Mail (EDDM)                  Create      Variable       Owner       0
12    Design app                   Production  Fixed          Owner       15
13    Reserve / test               Test        Variable       Owner       100
14    TOTAL                                                               =SUM(E3:E13)
15    % of revenue                                                        =E14/$H$1
16    Fixed share                                                         =SUMIF($C3:$C13,"Fixed",E3:E13)/E14
17    Variance vs plan (actual col)                                       =(F14-E14)/E14
```

Notes:
- Put the revenue target in H1 (shown at the end of row 1).
- January's search line is high because the flexible budget is weighted to slow months: search, tracking, Meta and the reserve add up to $1,270, which is 12% of the year's $10,600 ([annual-marketing-calendar.md](annual-marketing-calendar.md)).
- Enter actuals from the card statement on the first Monday of the next month.

## 2. Channel scorecard (tab "Scorecard")

```
      A (Channel)       B (Spend)  C (Offers)  D (Fee share)  E (Leads)  F (New clients)  G (CAC)            H (% of AAC)      I (Returned 90d)  J (2nd-visit %)  K (Decision)
 2    Google Search     400        60          0              13         6                =(B2+C2+D2)/F2     =G2/Budget!$B$1   4                 =I2/F2           Wait
 3    LSA
 4    Referral          0          150         0              -          5
 5    Mail
 6    Walk-by / free    0          0           0              -          9
 7    TOTAL             =SUM(B2:B6) ...                                  =SUM(F2:F6)      =(B7+C7+D7)/F7
```

Column K takes one of five words: Scale, Hold, Cut, Wait, Pause. The rule for each is the decision table in [roi-and-payback-rules.md](roi-and-payback-rules.md). An automatic suggestion:

```
=IF(Budget!$J$1>0.95,"Pause",IF(F2<10,IF(B2+C2+D2>=Budget!$F$1*(F2+1),"Cut","Wait"),IF(H2<0.7,"Scale",IF(H2<=1,"Hold","Cut"))))
```

where Budget!J1 holds current utilization and Budget!F1 the stop-loss. The formula ignores the 60-day condition; apply that by eye.

## 3. Monthly budget review agenda (45 minutes)

```
MARKETING BUDGET REVIEW — first Monday — [month]
Attendees: owner (+ front desk lead / manager)

1. Numbers in (10 min)
   - Actual spend per line entered?            Y / N
   - New clients by source entered?            Y / N
   - Utilization last month: ____%   Marketing % of revenue: ____%

2. Capacity gate (2 min)
   Under 85% -> acquisition on | 85-95% -> weak days only | over 95% -> pause

3. Channel by channel (15 min)
   For each: spend, new clients, CAC, % of AAC, sample met?, decision word.

4. Leaks (8 min)
   Rebooked at checkout: ____%   Missed calls: ____   Second-visit rate: ____%
   One fix for the worst of the three.

5. Next month (5 min)
   Budget caps to change: ______________________
   Calendar items starting in the next 6 weeks: ______________________

6. Decision log (5 min)
   One line per decision: date | channel | decision | reason | who updates the platform today
```

## 4. Decision log (tab "Decisions")

```
Date       | Channel        | Decision | From -> To   | Reason (numbers)                          | Recheck on
2027-02-01 | Google Search  | Scale    | $400 -> $500 | CAC $61 = 68% of AAC, 2 months, 18 open   | 2027-03-01
2027-02-01 | Meta retarget  | Wait     | $100         | 3 clients in 35 days, sample not met      | 2027-03-01
2027-03-01 | Mail test      | Cut      | $960 -> $0   | CAC $102 > AAC $90, 11 clients, 60 days   | Re-test Jan
```

A year of these lines is the most useful input to the next annual plan.

## 5. Annual calendar grid (tab "Calendar")

```
            Jan   Feb   Mar   Apr   May   Jun   Jul   Aug   Sep   Oct   Nov   Dec
Demand index (yours)
Flexible budget weight %
Flexible $ 
Capacity events
Headline campaign
Offer
Channels
Asset due dates
Fixed dates (closures, price increase, pre-booking opens)
Owner
```

Fill "demand index" from your own weekly grooms; method and default weights in [annual-marketing-calendar.md](annual-marketing-calendar.md).

## 6. Campaign one-liner

Every campaign on the calendar gets one line in this form before any money is spent:

```
[Campaign name]: from [start] to [end], we will spend $[amount] on [channel] offering [offer]
to [audience], to get [number] new clients at under $[AAC] each. Tracked by [code/number].
Pass mark: [number] clients by [date]. Stop at $[stop-loss] spent with no new client. Owner: [name].
```

Example: "January Fill: from Jan 5 to Feb 15, we will spend $700 on Google Search offering $15 off a first groom booked Tuesday to Thursday, to dog owners within 5 miles, to get 10 new clients at under $90 each, discount included. Tracked by the 555-0142 call number and code JAN15. Pass mark: 10 clients by Feb 28. Stop at $270 spent with no new client. Owner: Dana."

## 7. Wording for vendors and staff

**Asking an agency or freelancer for the right report (email).**

> Subject: Monthly report format
>
> Hi [name], starting this month please send one page with, per channel: total spend including your fee, number of leads, number of new clients who completed a first appointment (I will send you this count from our booking system on the 2nd), and cost per new client. My ceiling is $[AAC] per new client. I do not need impressions, clicks or ROAS on this page. Please also confirm the ad account and tracking numbers are registered in my business's name. Thanks, [owner]

**Declining an unplanned sales pitch (phone).**

> "Thanks. We set our marketing plan each quarter and this isn't in it. If you email me the price, the contract length and how I'd track new clients from it, I'll look at it at our next review on [date]. We don't sign anything between reviews."

**Asking for a pilot instead of a contract.**

> "I'd like to test this for 90 days at $[amount] a month, month to month, with a clear number: [N] new clients at under $[AAC] each. If it hits that, I'll commit to a longer term. Can you do that?"

**Front desk: capturing the source (every new client).**

> "Welcome! So we can thank the right people, how did you hear about us?"
> (If "Google":) "Was that an ad at the top, or the map listing?"
> (If a person:) "Who can we thank?" — record the name for the referral credit (never for a vet or clinic staff member; just thank them).

More intake wording in [../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md).

**Telling staff the quarter's plan (2-minute huddle).**

> "This quarter we have one goal: [goal]. Three things get us there. One: [initiative 1], that's [name]. Two: [initiative 2], that's [name]. Three: [initiative 3], I've got that one. The numbers go on the whiteboard every Monday. If someone asks us to do anything else in marketing before [date], the answer is 'next quarter'."

**Pausing ads because you are full (note to self or agency).**

> "We are booked [N] weeks out. Please pause all campaigns except the one on our business name as of today. Keep the account, the tracking and the audiences intact. We will review on [date] or sooner if a groomer's schedule opens up."

## 8. Quarterly subscription audit (tab "Tools")

```
Tool | $/mo | Billing (mo/yr) | Renewal date | Used last 30 days? | Booking software does this? | Buy again today? | Keep / Cancel / Downgrade
```

Rule: cancel anything that fails two of the three yes/no tests ([tools-and-vendors.md](tools-and-vendors.md)). Before cancelling a text or email tool, export its opt-outs and consent records and load them into the tool you keep.

## 9. Test card

```
TEST: ______________________      Dates: ______ to ______
Budget (max): $______             Stop-loss: $______
Hypothesis: If we ______, we will get ______ new clients at under $______.
Pass mark (written before launch): ______
Result: spend $______ | new clients ______ | CAC $______ | rebooked at 90 days ______
Verdict: Adopt / Repeat once / Drop      Lesson: ______________________
```

A fuller log format is in [../experimentation-testing/test-log-template.md](../experimentation-testing/test-log-template.md).

## How a groomer makes money with this

- Build one spreadsheet with the tabs Budget, Scorecard, Decisions, Calendar and Tools. Paste in templates 1, 2, 4, 5 and 8. Thirty minutes.
- Send the agency email today if someone else runs your ads. Reports in cost per new client change the conversation within a month.
- Print the monthly agenda and keep it with the one-page plan.
- Use the sales-pitch script the next time a rep calls. It saves the cost of one impulse contract, often $200 to $500 a month for a year (unsourced estimate).
