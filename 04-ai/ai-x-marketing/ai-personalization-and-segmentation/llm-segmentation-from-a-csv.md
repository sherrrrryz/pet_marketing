---
title: Segmenting a client list with an LLM, starting from a CSV export
domain: ai
type: ai-personalization-and-segmentation
angle: llm-segmentation-from-a-csv
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, rfm-and-behavioral-segments.md, small-list-limits.md, playbook.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../prompt-library/_overview.md, ../../data-and-integrations/_overview.md, ../../../02-pet-grooming/software-booking-systems/vendor-comparison.md, ../../../01-marketing/email-sms-marketing/segmentation.md, ../../../06-skills/crm-and-automation/anthropic-small-business--reactivate.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Segmenting a client list with an LLM, starting from a CSV export

A chat assistant with a code tool (ChatGPT's data analysis, Claude's analysis tool, Gemini) can take an appointment export and return a scored, segmented client list in about ten minutes. It replaces the spreadsheet formulas in [rfm-and-behavioral-segments.md](rfm-and-behavioral-segments.md) and adds one thing a spreadsheet cannot do: reading free-text groomer notes.

It has two hard limits. It will miscount if it reads the file as text instead of running code on it, and it has no idea which clients you already spoke to last week. The procedure below is built around those two limits.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What you need

| Item | Detail |
|---|---|
| An appointment-history export | One row per appointment, past and future, including cancelled and no-show rows: client ID, pet name, breed, date, services, add-ons, promo code, amount, status. Most grooming software exports this as CSV or Excel; menu names vary by vendor |
| A client export | Client ID, ZIP, marketing opt-in status for SMS and email, first-visit date |
| An LLM plan that runs code on uploaded files | ChatGPT Plus and Claude Pro are both $20 a month as of late 2026 ([Tom's Guide](https://www.tomsguide.com/ai/claude-pro-vs-chatgpt-plus-i-tested-both-subscriptions-to-see-which-ones-actually-worth-usd20)). Reported spreadsheet upload caps are far above what a grooming list needs, though third-party sources disagree on exact figures ([Tech Insider comparison](https://tech-insider.org/ie/chatgpt-vs-claude-vs-gemini-file-upload-2026/)) (unverified — check vendor site) |
| 45 minutes the first time, 15 minutes each month after | |

A 650-client salon with three years of history has roughly 15,000 appointment rows. That is a file of 1 to 2 MB, trivial for any of these tools.

## Step 1: strip the file before you upload it

The model needs behavior, not identity. Delete these columns before upload: client name, phone, email, street address, card details, vaccination documents, free-text notes that name people. Keep `client_id`, pet name (optional), breed, ZIP, dates, services, amounts and status. You re-join names and phone numbers afterwards in your own spreadsheet using `client_id`.

Then check the training setting on the account you use:

- ChatGPT personal plans (Free, Plus, Pro) share content for model training by default; the switch is Settings > Data controls > "Improve the model for everyone" ([OpenAI help center](https://help.openai.com/en/articles/7730893-data-controls-faq)). Business, Enterprise and Edu workspaces are not used for training by default (same source).
- Claude Free, Pro and Max users choose whether chats are used for training through a privacy setting; commercial plans are excluded from training ([Anthropic](https://www.anthropic.com/news/updates-to-our-consumer-terms), [Claude privacy center](https://privacy.claude.com/en/articles/12109829-what-are-the-model-improvement-privacy-settings)).

Turn training off, and still upload the stripped file. State privacy laws and what your own privacy notice promised clients are covered in [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## Step 2: the segmentation prompt

Upload both files and paste this. Edit the bracketed parts.

```
You are analysing appointment data for a dog grooming business.
Use your code tool for every calculation. Do not estimate or read
rows by eye. Show me the code you ran.

Files: appointments.csv (one row per appointment) and clients.csv.
Today's date is [DATE]. A visit is a row with status = "completed".
Several pets of one client on the same date are one visit: add their
amounts together. Use rows with any other status only for
has_future_appt and no_show_risk.

For each client_id calculate:
1. last_visit, first_visit, lifetime_visits
2. visits_12m and spend_12m (exclude tips)
3. usual_interval_days = median gap between their last 4 completed
   visits. If fewer than 3 visits, use 42 days for [doodle, poodle,
   bichon, shih tzu, yorkie, maltese], 70 for double-coated breeds,
   84 otherwise.
4. cycle_ratio = days since last_visit / usual_interval_days
5. has_future_appt = any row with status "booked" dated after today
6. avg_ticket = spend_12m / visits_12m

Assign exactly one segment per client, testing in this order:
- "Booked" if has_future_appt
- "Lost" if cycle_ratio > 4 or last_visit over 365 days ago
- "Lapsing" if cycle_ratio > 2
- "New-not-returned" if lifetime_visits = 1
- "Stretcher" if cycle_ratio > 1.3 and visits_12m >= 4
- "Regular" if visits_12m >= 7, or if visits_12m >= 4 and
  usual_interval_days >= 70
- "Occasional" otherwise

Also add yes/no flags: addon_buyer (add-on in 2 of last 4 visits),
discount_only (promo on 3 of last 4), no_show_risk (2+ no-shows or
late cancels in 12 months), multi_pet, flexible_day (3+ different
weekdays booked). If the file has no column for a flag, return
"unknown" for it.

Return: (a) a table of segment, client count, share of clients,
12-month revenue, average ticket; (b) a downloadable CSV with one
row per client_id and all columns above; (c) a list of any rows you
dropped and why.
```

The ordered rule list matters. Without an order, models put the same client in two segments and the counts stop adding up.

## Step 3: verify before you send anything

Never message off an unverified segment file. Four checks, ten minutes:

| Check | How | Pass condition |
|---|---|---|
| Totals | Ask: "Sum the segment counts and compare with the number of unique client_id values in clients.csv" | Equal, or the difference is explained by dropped rows |
| Revenue | Compare the model's total 12-month revenue with your software's sales report | Within 2%. A bigger gap usually means tips, retail or refunds were handled differently |
| Spot check | Pick 10 client IDs you know well, at least one from each segment | You agree with at least 9. If not, read the code for the interval calculation |
| Booked exclusion | Filter the output for clients you know have an upcoming appointment | All are in "Booked" |

If a check fails, tell the model what was wrong and have it re-run. Do not hand-edit the output; you will repeat the edit next month.

## Step 4: let the model read the notes

This is where an LLM earns its place. Groomer notes hold information that no dropdown captures. Export notes with `client_id` only, search the notes for names, phone numbers, addresses and gate codes and delete them, then:

```
For each row, read the groomer note and return these columns:
matting (none / mild / severe), behavior (easy / nervous / needs
muzzle / two-person), owner_preference (max 8 words, e.g. "likes
teddy-bear face, hates short ears"), upsell_fit (one of: de-shed,
teeth, nail grind, none), staff_check (copy word for word any
phrase about skin, ears, eyes, lumps, pain, age, medication or a bite;
do not interpret it).
Use only what the note says. If the note is empty or unclear,
return "unknown". Do not guess from breed. If staff_check has any
text, set upsell_fit to "none".
```

Read 30 rows against the original notes before trusting it. Expect it to be right on clear notes and to over-read short ones ("grumpy today" becoming "needs muzzle"). The "unknown" instruction and the spot check are what keep that in bounds. The `staff_check` column goes to the groomer, who decides what to do and speaks to the owner. It never picks a message; see [hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

## Step 5: ask for the business reading

Once the numbers are verified, ask questions a spreadsheet cannot answer in one step:

```
Using the verified client table:
1. Which three segments hold the most recoverable revenue in the
   next 60 days? Show the arithmetic, and state every assumption
   about response rates as an assumption.
2. Which segments are too small to act on (under 25 clients)?
3. For each segment over 25 clients, suggest one message angle that
   is not a discount.
4. What in this data surprised you, and what would you check before
   believing it?
```

Treat the response-rate assumptions as guesses. The model has no data on how your clients respond, and it will produce confident percentages unless told to label them. Realistic ranges are in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md).

## Step 6: get the segments back into your system

| Route | Effort | When to use |
|---|---|---|
| Add a tag per client by hand | 1 to 2 hours for 300 clients | Solo operators; fine once a quarter |
| Bulk import of tags, if your software supports it | 10 minutes | Check your vendor's import options (unverified — check vendor site) |
| Keep segments in the spreadsheet, export a phone or email list per segment, paste into your mass-message tool | 15 minutes a month | Works with almost any software |
| Automate with a no-code flow | Half a day to build | 1,000+ clients or multiple locations; see [no-code-workflows](../../no-code-workflows/_overview.md) |

On the day of any send, keep only clients opted in to marketing for that channel (blank counts as no), then remove anyone who has opted out since, has an open complaint, or whose pet has died. An LLM-built segment is not consent. Consent rules are summarized in [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## Monthly refresh prompt

Keep the chat (or a saved project) and each month upload the new export:

```
Re-run the same segmentation on this month's files with today's
date as [DATE]. Then compare with last month's client table and
list: clients who moved from Stretcher or Lapsing to Booked or
Regular (wins), clients who moved from Regular to Stretcher
(early warnings), and the net change in each segment's size.
```

The movement list is the most useful output of the whole exercise. The "early warnings" are five to fifteen names in a typical salon, short enough for the groomer to contact personally: a text if they opted in to marketing texts, a phone call if not.

## Where this does not work

- **Under about 100 active clients.** You know them. Sort the export by last visit and call the overdue ones.
- **When the export has no completed/cancelled status.** Booked-then-cancelled rows will count as visits and every segment will be wrong.
- **For prediction.** This sorts clients by what they did. Forecasting who will lapse is a different method with stricter data needs; see [predictive-analytics-and-churn](../predictive-analytics-and-churn/_overview.md).

## How a groomer makes money with this

1. Tonight: export appointments and clients, delete the identifying columns, turn off model training, and run the Step 2 prompt.
2. Run the four checks. Fix the export, not the output.
3. Run the notes prompt once. The `upsell_fit` and `matting` columns give you the add-on and shorter-cycle lists that no menu filter produces.
4. Pull the "New-not-returned" and "Stretcher" lists, filter to opted-in clients, and send each one message this week using [offer-matching.md](offer-matching.md).
5. Save the chat and repeat monthly with the refresh prompt. Contact the "early warning" names personally: text if opted in, otherwise call.
6. Budget: $20 a month and 15 minutes. If it does not recover one groom a month, stop.
