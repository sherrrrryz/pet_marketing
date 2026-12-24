---
title: Monthly Prompt Check — 10 Prompts, 3 Assistants, One Log Sheet
domain: marketing
type: ai-search-visibility
angle: monthly-prompt-check
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fix-list-by-finding.md, measuring-ai-referrals.md, playbook.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/monthly-ai-visibility-test-kit.md, ../../03-pet-marketing/ai-search-and-answer-engine-visibility/testing-and-monitoring.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Monthly Prompt Check

A 40-minute routine for one location: 10 prompts on 3 assistants = 30 answers. Each answer gets a finding code, and each code has a fix in [fix-list-by-finding.md](fix-list-by-finding.md).

For 5 engines, 75 answers and a 0-3 scoring rubric, use the [04-ai test kit](../../04-ai/ai-x-marketing/ai-search-and-aeo/monthly-ai-visibility-test-kit.md) instead. Pick one method and keep it; switching breaks the trend.

## Which three assistants

1. **ChatGPT.** The most used AI tool for local search in SOCi's 2026 survey (57% of consumers, Gemini 51%; [sponsored article, Sept 2026](https://martech.org/ai-usage-surges-6x-for-local-search-fragmenting-the-digital-ecosystem/)).
2. **Google AI Mode.** Also note whether an AI Overview appears on the ordinary results page for the same words.
3. **Gemini app.** It overlapped only 40% with the Google Maps top 20 in [Local Falcon's 2026 study](https://www.localfalcon.com/research/the-state-of-local-ai-search-report), so a good map ranking does not tell you how you do here.

Once a quarter, add Perplexity, Copilot, Ask Maps and Siri for prompts 1, 4 and 10.

## The 10 prompts

Fill the brackets once, save the list, then paste it word for word each month.

| # | Prompt | What it tests |
|---|---|---|
| 1 | Who are the best dog groomers in [town, state]? | General shortlist |
| 2 | I need a dog groomer near [neighborhood or ZIP] that is open on Saturday. | Hours |
| 3 | Who can groom a matted [goldendoodle] near [town] without judging me? | Main specialty |
| 4 | Find a patient groomer for a nervous 13-year-old dog in [town]. | Handling specialty |
| 5 | Which groomers in [town] take cats? | Cats, or whether you are wrongly listed for them |
| 6 | Is there a mobile dog groomer that comes to [suburb]? | Service area |
| 7 | Which groomer in [town] takes dogs over 100 pounds? | Size limit |
| 8 | What does a full groom cost for a [50-pound doodle] in [town], and who publishes prices? | Readable prices |
| 9 | Tell me about [business name] in [town]. Is it a good groomer? | Description of you |
| 10 | What are the hours, phone number, services and prices of [business name] in [town]? | Facts |

Prompts 1-8 never contain your name. Keep prompts for services you do not offer: being left out is then the right answer.

## Running it

1. Same week each month, from inside your service area, VPN off.
2. Private browser window. Stay signed out where allowed; otherwise use a clean account with memory off (in ChatGPT, a Temporary Chat).
3. New chat for every prompt. Run 1-8 first, then 9 and 10.
4. Do not follow up or correct the assistant. You want what a stranger sees.
5. Copy each full answer and its source links into one document headed `2027-01 / ChatGPT / P3`.
6. Log it. Then open the sources under any answer that names a rival and not you.

## The log sheet

Paste this into a spreadsheet as the header row:

```
Month,Assistant,Prompt #,Named? (Y/N),Rivals named,What it said about us,Finding code,Source behind it,Fix,Owner,Date fixed,Re-check date,Result
```

Two filled rows (invented):

```
2027-01,ChatGPT,10,Y,,"Closed Saturdays",WRONG-FACT,Yelp page,Update Yelp hours,Dana,2027-01-06,2027-01-20,Correct
2027-01,Gemini,5,N,"Rival A; Rival B",,NO-EVIDENCE,Rival A cat page,Add cat service and page,Dana,2027-01-15,2027-02-03,Still absent
```

## Finding codes

| Code | Use when |
|---|---|
| OK | Named with correct facts, or correctly left out |
| WRONG-FACT | Hours, phone, address, price, service or offer is wrong |
| CONFUSED | You are mixed up with another business, or shown as closed |
| NOT-FOUND | Prompt 9 or 10 cannot find you |
| NO-EVIDENCE | Named on general prompts, missing on a specialty you really offer |
| OUTRANKED | Never named, while similar shops are |
| ONE-ASSISTANT | Fine on two assistants, missing on the third |
| BAD-THEME | Named with a negative description |
| WRONG-FIT | Named for something you do not do |

## The one-line summary

```
Month ___ | Named on prompts 1-8: ___ of 24 | Wrong facts: ___ | Rival named most: ___ | One fix this month: ___
```

**Reading it.** Answers change on their own. In [BrightLocal's November 2026 study](https://www.brightlocal.com/research/local-ai-visibility-study/), repeat runs shared only 21% to 33% of the businesses named. With 24 answers and a true rate of 30%, chance alone moves the result by about 18 points either way; pooled over three months (72 answers), about 11 points (standard sampling arithmetic, which assumes independent answers, so the real wobble is larger).

- Going from 7 of 24 to 10 of 24 is not news.
- A wrong phone number is news the first time you see it.

## 40-minute schedule

| Minutes | Task |
|---|---|
| 0-25 | Run and paste 30 answers |
| 25-33 | Code them; write the summary line |
| 33-40 | Do the quickest WRONG-FACT fix now; put the rest in the calendar |

If you have only 10 minutes, run prompts 9 and 10. Errors about you cost more than absences.

## How a groomer makes money with this

- Book the first Tuesday of each month as if it were a groom.
- Fix errors first. One recovered client is worth roughly $366 in first-year revenue, of which a commission salon keeps $146 (hypothetical; see [revenue-impact.md](revenue-impact.md)).
- Pick one absent specialty per quarter, starting with the one that has the highest ticket and the fewest rivals named.
