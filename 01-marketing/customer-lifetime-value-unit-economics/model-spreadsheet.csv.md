---
title: Unit Economics Spreadsheet: Copy, Paste, Fill In
domain: marketing
type: customer-lifetime-value-unit-economics
angle: model-spreadsheet
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [worked-models.md, standard-assumptions.md, sensitivity-and-scenarios.md, clv-calculation.md, ../../02-pet-grooming/unit-economics/pnl-worksheet-template.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The model as a spreadsheet

Four example businesses are filled in. Column F is yours. Cell numbers match [worked-models.md](worked-models.md), which explains the results. The inputs are assumptions ([why these](standard-assumptions.md)).

## Set it up (5 minutes)

1. Copy everything in the block below into a plain text file and save it as `model.csv`.
2. **Google Sheets:** File > Import > Upload, and leave "Convert text to numbers, dates, and formulas" ticked. **Excel:** open the file.
3. Type your numbers in column F, rows 2 to 17, then rows 46, 51 and 52. Column F shows errors until rows 2 to 17 are filled.
4. Format percentages and dollars as you like. Enter percentages as decimals: 55% is 0.55.

Check your copy: B21 should show 33.89, B27 537.14 and B47 365.50.

```csv
Input,Salon,Mobile van,Home-based,Chain (per location),Yours
Average ticket before tips,85,107,70,82,
Groomer commission %,0.5,0,0,0.48,
Employer payroll tax %,0.0765,0,0,0.0765,
Supplies per groom,3,4,3,3,
Card fee %,0.026,0.026,0.026,0.024,
Card fee fixed,0.15,0.15,0.15,0.15,
Other variable cost per visit (travel),0,9.12,0,0,
Visits a year for a regular (first included),7,8,7,6.5,
Regular rate: share of new clients who become regulars,0.55,0.7,0.65,0.5,
Annual retention of regulars,0.75,0.8,0.8,0.7,
Discount rate,0.1,0.1,0.1,0.1,
Cost to acquire a client (paid),63,45,20,70,
Fixed costs per month,8500,2949,314,16200,
Capacity: grooms per week,90,25,16,198,
Weeks open per year,50,48,48,51,
Utilization,0.8,1,1,0.78,
Outputs,,,,,
Labor per visit,=B2*B3*(1+B4),=C2*C3*(1+C4),=D2*D3*(1+D4),=E2*E3*(1+E4),=F2*F3*(1+F4)
Card fee per visit,=B2*B6+B7,=C2*C6+C7,=D2*D6+D7,=E2*E6+E7,=F2*F6+F7
CONTRIBUTION PER VISIT,=B2-B19-B5-B20-B8,=C2-C19-C5-C20-C8,=D2-D19-D5-D20-D8,=E2-E19-E5-E20-E8,=F2-F19-F5-F20-F8
Contribution margin %,=B21/B2,=C21/C2,=D21/D2,=E21/E2,=F21/F2
Contribution per year from a regular,=B9*B21,=C9*C21,=D9*D21,=E9*E21,=F9*F21
Expected years as a client,=1/(1-B11),=1/(1-C11),=1/(1-D11),=1/(1-E11),=1/(1-F11)
Lifetime value of a regular,=B23*B24,=C23*C24,=D23*D24,=E23*E24,=F23*F24
"Same, discounted",=B23*(1+B12)/(1+B12-B11),=C23*(1+C12)/(1+C12-C11),=D23*(1+D12)/(1+D12-D11),=E23*(1+E12)/(1+E12-E11),=F23*(1+F12)/(1+F12-F11)
LIFETIME VALUE OF A NEW CLIENT,=B21+B10*(B25-B21),=C21+C10*(C25-C21),=D21+D10*(D25-D21),=E21+E10*(E25-E21),=F21+F10*(F25-F21)
Lifetime value to acquisition cost,=B27/B13,=C27/C13,=D27/D13,=E27/E13,=F27/F13
Payback in visits,"=ROUNDUP(1+MAX(0,(B13-B21)/(B10*B21)),0)","=ROUNDUP(1+MAX(0,(C13-C21)/(C10*C21)),0)","=ROUNDUP(1+MAX(0,(D13-D21)/(D10*D21)),0)","=ROUNDUP(1+MAX(0,(E13-E21)/(E10*E21)),0)","=ROUNDUP(1+MAX(0,(F13-F21)/(F10*F21)),0)"
Payback in weeks,=(B29-1)*52/B9,=(C29-1)*52/C9,=(D29-1)*52/D9,=(E29-1)*52/E9,=(F29-1)*52/F9
Allowable cost: value limit,=B27/3,=C27/3,=D27/3,=E27/3,=F27/3
Allowable cost: 6-month cash limit,"=B21+B10*B21*ROUNDDOWN(B9/2,0)","=C21+C10*C21*ROUNDDOWN(C9/2,0)","=D21+D10*D21*ROUNDDOWN(D9/2,0)","=E21+E10*E21*ROUNDDOWN(E9/2,0)","=F21+F10*F21*ROUNDDOWN(F9/2,0)"
ALLOWABLE COST TO USE (if slots are open),"=MIN(B31,B32)","=MIN(C31,C32)","=MIN(D31,D32)","=MIN(E31,E32)","=MIN(F31,F32)"
Capacity per year,=B15*B16,=C15*C16,=D15*D16,=E15*E16,=F15*F16
Grooms per year,=B34*B17,=C34*C17,=D34*D17,=E34*E17,=F34*F17
Revenue,=B35*B2,=C35*C2,=D35*D2,=E35*E2,=F35*F2
Contribution,=B35*B21,=C35*C21,=D35*D21,=E35*E21,=F35*F21
Fixed costs per year,=B14*12,=C14*12,=D14*12,=E14*12,=F14*12
Operating profit,=B37-B38,=C37-C38,=D37-D38,=E37-E38,=F37-F38
Break-even grooms per year,=B38/B21,=C38/C21,=D38/D21,=E38/E21,=F38/F21
BREAK-EVEN UTILIZATION,=B40/B34,=C40/C34,=D40/D34,=E40/E34,=F40/F34
Value of 1 utilization point,=B34*0.01*B21,=C34*0.01*C21,=D34*0.01*D21,=E34*0.01*E21,=F34*0.01*F21
Regulars needed,=B35/B9,=C35/C9,=D35/D9,=E35/E9,=F35/F9
New clients a year to stand still,=B43*(1-B11)/B10,=C43*(1-C11)/C10,=D43*(1-D11)/D10,=E43*(1-E11)/E10,=F43*(1-F11)/F10
First-year value,,,,,
Input: first-appointment show rate,0.88,0.95,0.9,0.85,
First-year revenue per kept new client,=B2*(1+B10*(B9-1)),=C2*(1+C10*(C9-1)),=D2*(1+D10*(D9-1)),=E2*(1+E10*(E9-1)),=F2*(1+F10*(F9-1))
First-year contribution per kept new client,=B21*(1+B10*(B9-1)),=C21*(1+C10*(C9-1)),=D21*(1+D10*(D9-1)),=E21*(1+E10*(E9-1)),=F21*(1+F10*(F9-1))
First-year revenue per booked new client,=B46*B47,=C46*C47,=D46*D47,=E46*E47,=F46*F47
First-year contribution per booked new client,=B46*B48,=C46*C48,=D46*D48,=E46*E48,=F46*F48
Input: owner hours per visit (0 if staff paid),0,1.5,1.5,0,
Input: hourly pay you would owe a replacement,0,35,30,0,
Owner's pay per visit,=B51*B52,=C51*C52,=D51*D52,=E51*E52,=F51*F52
Contribution after owner pay,=B21-B53,=C21-C53,=D21-D53,=E21-E53,=F21-F53
New-client lifetime value after owner pay,=B54+B10*(B9*B54/(1-B11)-B54),=C54+C10*(C9*C54/(1-C11)-C54),=D54+D10*(D9*D54/(1-D11)-D54),=E54+E10*(E9*E54/(1-E11)-E54),=F54+F10*(F9*F54/(1-F11)-F54)
Break-even utilization after owner pay,=B38/B54/B34,=C38/C54/C34,=D38/D54/D34,=E38/E54/E34,=F38/F54/F34
```

## What to read first

| Row | Example salon | What it tells you |
|---|---|---|
| 21 | $33.89 | What one filled slot adds |
| 27 | $537 | What a new client is worth over the years |
| 33 | $90 | The most to pay for one, while slots are open |
| 41 | 66.9% | How full you must be to cover fixed costs |
| 44 | 234 | New clients a year just to stay the same size |
| 47 | $365.50 | First-year revenue from a kept new client |
| 55 | $537 (mobile $1,088, home $463) | Client value after paying yourself |

## Notes on the inputs

- **Row 3.** Put 0% if you groom alone, then use rows 51 and 52 for your own pay.
- **Row 4.** 7.65% is the employer's Social Security and Medicare share ([IRS](https://www.irs.gov/taxtopics/tc751)). Use about 12% to allow for unemployment tax and workers' compensation.
- **Row 6.** Use 3.5% if most clients pay with a saved card ([Square](https://squareup.com/us/en/payments/our-fees)).
- **Row 8.** Mobile: miles per stop × 76¢ ([IRS rate from July 1, 2026](https://www.irs.gov/tax-professionals/standard-mileage-rates)). 12 miles is $9.12. The IRS had not published a 2027 rate when this was checked on December 24, 2026.
- **Row 9.** Count the first visit.
- **Row 11.** If you do not know it, use 75% and mark it as a guess. This input moves the answer most.
- **Hourly groomers.** Set row 3 to 0%. For yearly results, put the average labor cost per dog in row 8 ($43.42 in the [hourly example](standard-assumptions.md)). To value one empty slot, leave row 8 at 0.
- **Rows 29 to 33** ignore the owner's wage. Owner-operators: copy your pay per visit (row 53) into row 8, on top of travel, to see the stricter version. Then set row 51 to 0 so you do not count it twice.

## Try one change at a time

In the salon column, change one cell, note row 39 (yearly profit) and row 27 (client value), and change it back.

| Change | Row 39: profit | Row 27: new-client value |
|---|---|---|
| Start | $20,000 | $537 |
| B2 to 90 | $27,843 | $572 |
| B11 to 0.80 | no change* | $668 |
| B17 to 0.85 | $27,624 | no change |

*The sheet holds your volume steady, so better retention shows up as fewer new clients needed (row 44 falls from 234 to 187), not as profit. If you have open slots, 26 more regulars a year is worth about $6,100 ([revenue impact](revenue-impact.md)).

For a full yearly profit-and-loss sheet with every cost line, use [02's worksheet](../../02-pet-grooming/unit-economics/pnl-worksheet-template.md).

## How a groomer makes money with this

- Fill in column F with last year's numbers, then read rows 33 and 41. They tell you whether to buy clients or raise prices.
- Before signing a lease, a van loan or an ad contract, change the one cell it affects and look at row 39.
- Keep a dated copy each quarter. The change from one copy to the next is worth more than any outside benchmark.
