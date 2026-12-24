---
title: Run your own case study - a 30-day before-and-after for one tool
domain: ai
type: case-studies
angle: run-your-own-case-study
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, pattern-summary.md, illustrative-models-by-business-type.md, vendor-claimed-results-and-how-to-read-them.md, ../cost-and-roi/measurement-plan.md, ../cost-and-roi/roi-formulas.md, ../no-code-workflows/missed-call-text-back.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../../02-pet-grooming/unit-economics/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Run your own case study

No independent, measured grooming case was found for this folder. Thirty days of your own call log is better evidence for your shop than anything published. This file is the kit: the log, the counting rules, the day-30 sums and a one-page write-up. It is written for a missed-call tool, the best-supported first test; the last table adapts it.

For a longer trial, several tools at once or a control group, use the [measurement plan](../cost-and-roi/measurement-plan.md). Thirty days is a quick screen: enough to drop a tool that does nothing, not enough to prove a small gain.

## Before day 1

- **One change only.** No price rise, new ad or new hire in the same 30 days. If one happens, write it down.
- **Check there is room.** Count open slots for the next four weeks. If there are none, do not run the test; the tool cannot earn anything.
- **Avoid distorted weeks.** Do not compare the fortnight before Christmas with January.
- **Write the pass mark now.** For example: "Keep it if recovered new clients who showed up are worth at least twice the monthly bill."
- **Pay monthly,** with a cancel date in the calendar on day 44. The tool starts on day 15, so that is the day the count closes and just before its second monthly bill.

## The log

One row per new inquiry or missed call, every day for 30 days, including the 14 days before the tool is on. Two minutes at closing, from your phone's call list.

| Column | Fill in |
|---|---|
| Date, time | From the call list |
| Phase | OFF (days 1-14) or ON (days 15-30) |
| Channel | Call / text / DM / form |
| Answered live? | Y / N |
| Type | New client / existing client / spam or sales / unknown |
| Followed up by | Nobody / me / tool |
| Minutes to first reply | Number |
| Outcome | Booked / declined / no response / not a fit |
| First groom kept? | Y / N / not yet |
| Notes | Wrong answer, complaint, asked for a person |

Each week also write: open slots, dogs groomed, days open.

### Counting rules (these decide whether the result is honest)

1. **Count new clients who showed up,** not calls handled, chats or bookings.
2. **One household is one row.** Three calls from the same number count once.
3. **Existing clients are logged separately.** They would mostly have called back.
4. **"Recovered" means the first contact was missed and the tool's reply came before yours.**
5. **During OFF, behave normally.** If you suddenly return every call because you are measuring, the baseline is false.
6. **Give late bookings time.** Close the count on day 44, so grooms booked in the final two weeks can happen. Give the OFF group the same 14 days.

## Day-30 sums

```
A. OFF: missed new-client contacts that became kept first grooms / total missed new-client contacts
B. ON:  the same
C. Extra clients = (B - A) x missed new-client contacts in the ON period
D. Monthly extra = C x 30 / days in the ON period
E. Value = D x first-year contribution per new client
   (this folder's planning values: salon $119, mobile $382, home $245)
F. Net = E - full monthly bill (plan + usage + registration)
```

The planning values assume half of new clients stay; see [illustrative models](illustrative-models-by-business-type.md). For a cautious reading, use the first visit only: $34, $109 or $70. Never count more extra clients than you had open slots.

### Worked example (invented numbers, not a real case)

A mobile groomer tests a $40 missed-call text-back.

| | OFF, 14 days | ON, 16 days |
|---|---|---|
| Missed new-client contacts | 12 | 14 |
| Kept first grooms from them | 1 | 4 |
| Rate | 8% | 29% |

Extra clients: (29% - 8%) x 14 = 2.8, or 5.3 a month. First-visit value alone is 5.3 x $109 = $578 against $40. With first-year value it is about $2,020.

**Now doubt it.** The whole result rests on three more clients than before. If two would have called back anyway, the gain is 0.8 clients in 16 days, 1.6 a month: $174 at first-visit value. Still above $40, so the decision is safe even though the percentage is not. That is the test to apply: **take away two clients and ask whether you would still pay.**

## Decide

| Result | Do |
|---|---|
| Passes even with two clients removed | Keep monthly; recheck at day 90 |
| Passes only at the full count | Run 30 more days, change nothing |
| No difference, but replies went out quickly | Read the threads. Usually price, no open slots, or a weak message; fix one thing and retest once |
| Any wrong price, booking of a dog you would refuse, or complaint | Switch it off until it is fixed, whatever the revenue says |
| You stopped logging | Cancel. A tool you cannot judge is a cost |

## Ask an assistant to check your work

```
Attached is a 30-day log of new inquiries to my grooming business. Phase OFF is
before the tool, ON is after. Using code: count missed new-client contacts and
kept first grooms per phase, treating repeat numbers as one household. Show the
rows you counted. Then argue against the result: what else could explain it,
what happens if two ON bookings are removed, and is the sample large enough to
say anything? Do not calculate a percentage lift as a headline.
```

Replace names and numbers with codes first.

## One-page write-up

```
Business: [type, groomers, town size]      Tool and plan: [name, $/month]
Dates: OFF [..] to [..]; ON [..] to [..]    Open slots a week: [..]
What changed besides the tool: [..]
Missed new-client contacts: OFF [..] ON [..]
Kept first grooms from them: OFF [..] ON [..]
Full cost including usage: $[..]
Problems: [wrong answers, complaints, hours of my time]
Decision and why: [..]
What I would not claim from this: [..]
```

Keep it even if the tool failed. It is a strong reference to trade with other groomers, and useful when you ask a vendor for a better rate. If a vendor wants to publish it, insist on the counts and dates appearing beside any percentage, and disclose any discount you received.

## Adapting it

| Tool | Log instead | Compare |
|---|---|---|
| Rebooking or win-back texts | Clients due who opted in to marketing texts and have not opted out, contacted, booked within 21 days | Random half contacted, half not. Stronger than before and after |
| AI phone agent | Same log plus hang-ups and handoffs | OFF and ON, as above |
| Review requests | Checkouts, requests (every client, same link, no reward), reviews | Reviews per 100 checkouts |
| Add-on prompts | Dogs, add-ons offered, add-ons sold | Alternate weeks |
| Drafting assistant | Minutes on messages, five timed samples | Time saved; put no dollar value on it unless you groomed another dog or cut paid hours |

## How a groomer makes money with this

1. **Start the OFF log tomorrow.** It is free, and the count of missed new callers alone tells you whether any tool is worth trying.
2. **Set the pass mark and cancel date before you enter a card.** Most waste is a $40 to $300 subscription nobody judged.
3. **Keep the winners month to month** and put the next test on the calendar. One honest test a quarter is plenty.
