---
title: Troubleshooting and maintenance for no-code grooming automations
domain: ai
type: no-code-workflows
angle: troubleshooting-and-maintenance
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [setup-and-tools.md, grooming-software-integration-access.md, missed-call-text-back.md, rebooking-reminder.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../risks-and-compliance/, ../build-vs-buy/, ../data-and-integrations/, ../adoption-roadmap/, ../../01-marketing/legal-compliance/rule-status-tracker.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Troubleshooting and maintenance

Automations fail quietly. A Zap that stopped sending review requests three weeks ago shows no error on your phone; you just get fewer reviews. This file covers how to find out what broke, the fixes for the common failures, an opt-out safety net every texting workflow needs, and a maintenance routine of about 30 minutes a month.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Where to look first: Zap history

In Zapier, open **Zap history** from the left menu. Each run of each Zap is listed with a status. The ones that matter (Zapier's exact labels vary a little between views):

| Status | Meaning | What to do |
|---|---|---|
| Success | Every step ran | Nothing |
| Filtered | A Filter stopped the run on purpose | Nothing, unless everything is being filtered (then the filter condition is wrong) |
| Errored / Stopped | A step failed | Click the run, open the red step, read the message |
| Held | Zapier paused it (too many runs at once, or an account limit) | Fix the cause, then review and release. For texts, first drop anyone who has since opted out, and release only in sending hours |
| Waiting / Delayed | Sitting in a Delay step | Nothing |

Click any run to see exactly what data went in and came out of each step. This is the single most useful screen in Zapier: if a text had the wrong name, the run shows which field supplied it.

A failed action step can be replayed from Zap history, one run or many at once, and an account owner can switch on **Autoreplay**, which retries a failed step several times before giving up ([Zapier help: Zap history](https://help.zapier.com/hc/en-us/sections/14037659123853-Zap-history)). Filter and Paths steps are not replayed, so leave Autoreplay off for Zaps that text clients: a retry could skip the opt-out check. Before replaying a batch of failed text-message runs, leave out anyone who has since opted out, cancelled or lost the pet, and check the dates: replaying last Tuesday's review requests on Saturday night sends them on Saturday night.

Make calls the equivalent screen the scenario's **History**; n8n calls it **Executions**.

## Symptom, cause, fix

| Symptom | Most likely cause | Fix |
|---|---|---|
| Nothing has run for days | Zap switched off (Zapier can pause a Zap that keeps erroring), or the trigger app connection expired | Open the Zap, read the banner, reconnect the app under **App connections**, switch the Zap on |
| Runs show "Filtered" for everyone | Filter compares against the wrong text (`Yes` vs `YES`, trailing space) | Open a filtered run, look at the actual value, match it exactly or use "contains" |
| Texts not delivered | Carrier registration not approved or lapsed; number not in `+1` format; recipient opted out | Check registration status in Quo or Twilio; check the number format in the run; check the opt-out list |
| Texts delivered to the wrong person | Lookup matched the first row with that number (shared family phone, two pets) | Add a supporting lookup column (pet name) |
| Message shows a blank where a name should be ("Hi , ") | The mapped field was empty for that record | Add a Filter: name **Exists**; or use Formatter's default value |
| Message shows raw placeholders ("[Pet name]") | Template text was typed, not mapped from the data picker | Re-insert the field from the dropdown |
| Duplicate messages | Two Zaps on the same trigger; or the software's own reminder plus yours; or a row pasted twice | Search your Zaps by trigger app; keep one source per message; dedupe the sheet |
| New rows in the sheet do not trigger | Rows added above the bottom, blank rows in the middle, or header row renamed | Keep data contiguous, never rename or reorder columns without re-testing the Zap, add new rows at the bottom |
| Message went out with half its details | The Zap fired while someone was still typing the row | Build rows elsewhere and paste them in complete |
| Dates are wrong by a day or sent at odd hours | Time zone mismatch between the sheet, Zapier and the phone system | Set the same time zone in Google Sheets (**File > Settings**), Zapier account settings and Quo |
| Delay step errors | More runs queued than the delay allows, or a delay longer than the 30-day maximum ([Zapier help](https://help.zapier.com/hc/en-us/articles/8496288754829-Add-delays-to-Classic-Zaps)) | Shorten the delay; for long waits use a scheduled check on a date column instead |
| AI step output changed style or started adding extra text | The underlying model was updated, or the prompt was edited | Re-run your five saved test inputs (below); tighten the format instruction; pin a specific model where the step allows |
| AI step invents a fact | The prompt did not forbid it, or the input field was empty | Add "use only the facts below; if missing, leave it out"; add a Filter so the step does not run on empty input |
| Task usage spikes | A loop or a bulk paste triggered hundreds of runs | Turn the Zap off, check Zap history, find the batch; paste in smaller batches |
| Facebook or Google steps fail after months of working | Password change, two-factor change, or a Page role change revoked access | Reconnect the app; make sure the connecting account still has admin rights |
| Google Business Profile trigger silent | Connected the wrong Google account or location | Reconnect with the account that manages the profile |
| Emails to clients going to spam | New volume from a free address, link-heavy or image-heavy messages | Plain text, one or two links, send from the address clients already correspond with |

### Ask an AI to read the error

Zapier's error messages are often a line of technical text. Paste it into any assistant:

```
I run a small grooming salon and built an automation in [Zapier / Make].
A step failed. Explain in plain English what this error means, the two
most likely causes, and exactly where to click to fix each. If you are not
sure, say so. Do not suggest writing code.
Step: [APP AND ACTION NAME, e.g. Quo - Send a Message]
Error text: [PASTE]
What the step was supposed to do: [ONE SENTENCE]
```

Remove client names and phone numbers from anything you paste.

## The opt-out safety net (build this before sending any texts)

Your phone provider blocks further texts to someone who replies STOP, but your sheet still says `YES`, and people opt out in other words too. Under the FCC's opt-out rules as rewritten on 25 November 2026, seven reply words must work (stop, quit, end, revoke, opt out, cancel, unsubscribe), any other reasonable request counts too unless your messages clearly name one exclusive way to opt out, and you have at most 10 business days to honor it; see [../risks-and-compliance/tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md) and the status notes in [../../01-marketing/legal-compliance/rule-status-tracker.md](../../01-marketing/legal-compliance/rule-status-tracker.md). Not legal advice.

**The sheet part.** Add a tab `Opt-outs` with headers `Date | Mobile | Message | Note`. In `Clients!AP2` (`Text block`) enter and drag down:
`=IF(C2="","",IF(SUMPRODUCT((RIGHT(REGEXREPLACE(TO_TEXT('Opt-outs'!B$2:B),"\D",""),10)=RIGHT(REGEXREPLACE(TO_TEXT(C2),"\D",""),10))*('Opt-outs'!D$2:D<>"Rejoined"))>0,"STOP",""))`
Every pet on that number now shows `STOP`, and the rebooking, win-back, birthday and vaccine lists drop it. A lookup alone would clear only the first pet. If a client opts back in, write `Rejoined` in `Note` on each of their rows and log the new consent.

**The Zap.**

1. Zapier: **Create > Zap**. **Trigger:** **Quo**, **Incoming Message Received** (or **Twilio**, **New SMS**).
2. **Action:** **AI by Zapier**, **Analyze and Return Data**:

```
Does this text message ask to stop receiving messages or express that the
sender does not want to be contacted? Examples that count: "stop",
"unsubscribe", "remove me", "wrong number", "don't text me", "quit",
"leave me alone", "no more texts", "end", "revoke", "opt out", "cancel".
"Cancel" alone counts; "cancel Tuesday's appointment" does not. Answer with exactly one word: OPTOUT or
OTHER.
Message: [MESSAGE BODY]
```

3. **Action:** **Filter by Zapier**: output **does not contain** `OTHER`. An odd or blank AI answer then reaches you instead of vanishing.
4. **Action:** **Google Sheets**, **Create Spreadsheet Row** in `Opt-outs`: date, number, message.
5. **Action:** **Gmail**, **Send Email** to yourself: `Opt-out: [number] said "[message]"`.

When the email arrives, clear `OK to text` on every row with that number in `Clients` and `Waitlist` (and `OK appt texts` in `Clients` and `New clients`), and add a `REVOKED` row to the [consent log](sms-consent-capture.md). If they want no contact at all, also set `Status` to `Do not contact`, which stops emails too. If the AI caught a message that was not an opt-out, delete the row.

Test it by texting STOP from your own phone. If no row appears, your provider may handle the word itself and not pass it on; then check the provider's opt-out list weekly and add the rows by hand.

Also add a row by hand when a client says it in person, by email, or on the phone. When someone replies "unsubscribe" to an email, clear `OK to email` on every row with that address. If your grooming software sends texts too, record the opt-out there as well.

## The kill switch

If a wrong message is going out:

1. Zapier > **Zaps**: switch every texting or emailing Zap off with its on/off toggle, except the opt-out Zap, which must stay on. Zapier's help says delayed steps that come due while a Zap is off do not run later ([Zapier help](https://help.zapier.com/hc/en-us/articles/8496288754829-Add-delays-to-Classic-Zaps)), so list the good messages you lose and send those by hand.
2. Open **Zap history**, filter by the Zap, and count who received what.
3. Fix the cause. Test with your own number. Turn the fixed Zap back on, then the others one at a time, and check that the opt-out Zap is still on.
4. If clients received something wrong, send one short correction by the same channel. Leave out anyone who has opted out. Phone anyone whose pet has died:

```
Hi [First name], [NAME] at [SALON]. You got a message from us earlier by
mistake - please ignore it. Sorry for the noise.
```

Do not explain the automation. Do not send a discount as an apology to the whole list; that is a new marketing message.

## Build habits that prevent most problems

- **Name Zaps by number and job:** `1 Missed call text-back`, `2A Review ask`, `2B Review reply`. Put them in one folder.
- **One change at a time.** Edit, test with your own number, publish. Never edit two Zaps in one sitting without testing between.
- **Keep a `README` tab** in `Salon Automation`: one row per Zap with what triggers it, what it sends, the date you last changed it, and the prompt text. When something breaks in eight months, this is how you or a helper understands it.
- **Keep a test client.** A row in `Clients` named `ZZ Test` with your own mobile and email. Every test uses it.
- **Save five test inputs per AI prompt** (a normal case, an empty field, an angry message, a long message, a strange breed) and the outputs you accepted. Re-run them when the prompt or model changes.
- **Never rename or reorder sheet columns** that a Zap uses without re-opening each Zap that touches the tab.
- **Leave pay-per-task off.** Zapier's pricing page describes overage billing at a higher per-task rate when it is enabled ([Zapier pricing](https://zapier.com/pricing)); for a small shop, a paused Zap is cheaper than a surprise bill and tells you something looped.

## Maintenance routine

**Weekly, 5 minutes (Monday, with the appointment export):**

- Open Zap history, filter to **Errored**. Zero is the goal. Fix the cause; replay only after leaving out anyone who has opted out, cancelled or lost the pet, and checking the dates.
- Glance at task usage on the Zapier home page. Above 80% mid-month means find out why.
- Skim the `Send queue` and `Leads` tabs for rows that look wrong.

**Monthly, 20 minutes (first Monday):**

- Send a test through every Zap using `ZZ Test`. Confirm each message arrives and reads correctly.
- Read ten real AI outputs (captions, review replies, lead classifications). Note anything off and adjust the prompt.
- Check every message template for stale facts: prices, hours, holiday closures, booking link, staff names.
- Confirm carrier registration is still active and the phone bill matches expectations.
- **File > Download > Microsoft Excel** on the `Salon Automation` sheet and store the copy somewhere other than Google Drive.
- Check the bills: Zapier, phone provider, any AI account. Compare with the cost table in [setup-and-tools.md](setup-and-tools.md).

**Quarterly, 30 minutes:**

- Review who has access to the sheet (**Share**), to Zapier, to the phone system and to Meta Business Suite. Remove former staff.
- Confirm two-factor authentication is on for Google, Zapier, the phone provider and Meta.
- Re-read vendor pricing pages. Prices and plan limits in this folder are dated Dec 2026 and will drift.
- Ask whether each workflow still earns its keep: reviews gained, reminders that led to bookings, leads converted. Turn off what does not.
- Check [../risks-and-compliance/](../risks-and-compliance/) for rule changes affecting texts and reviews.

**When something changes in the business:**

| Event | What to update |
|---|---|
| Price increase | First give clients 30 to 60 days' notice. Then, on the start date: lead reply fact sheet, welcome email, AI suggested-reply prompt |
| New hours or holiday closure | Missed-call texts, Quo business hours, after-hours text |
| New booking link or software | Every template; search each Zap for the old link |
| Staff member leaves | Remove access; change shared passwords; update groomer names in forms |
| New phone number | Zap triggers, registration, every listing |
| Changed a Google or Facebook password | Reconnect those apps in Zapier the same day |
| New location | Duplicate Zaps per location or add a location column and a Path |

## When to get help

Get a freelancer or switch to a packaged tool when: you have spent more than three hours on one error; a workflow needs a developer-only API; you are past three locations; or the person who built everything is the only one who understands it. Options and costs: [../build-vs-buy/](../build-vs-buy/). Hand the helper the `README` tab first.

## How a groomer makes money with this

- Build the opt-out safety net before the first automated text goes out. It is the cheapest protection against the most expensive mistake.
- Put the five-minute Monday check on the calendar. An automation that silently stopped for a month has cost you a month of reviews, reminders or lead replies.
- Run the monthly test with `ZZ Test`. Stale prices or a dead booking link in an automated message lose bookings every day until someone notices.
- Keep the `README` tab current so a manager, spouse or freelancer can fix things without you.
- Cut workflows that do not show results in the quarterly review. Fewer automations that work beat many that nobody watches.
