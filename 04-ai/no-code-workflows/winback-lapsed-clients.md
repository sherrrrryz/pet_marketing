---
title: Workflow 8 - Win-back for lapsed clients (3 to 26 weeks overdue)
domain: ai
type: no-code-workflows
angle: winback-lapsed-clients
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [rebooking-reminder.md, setup-and-tools.md, sms-consent-capture.md, troubleshooting-and-maintenance.md, assistant-only-versions.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/message-templates.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/offer-strategy.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/ai-timed-triggers.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../01-marketing/lapsed-customer-reactivation/win-back-sequences.md, ../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md, ../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 8 - Win-back for lapsed clients (3 to 26 weeks overdue)

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

The [rebooking reminder](rebooking-reminder.md) stops at three weeks overdue. This workflow picks up from there. The sheet sorts every overdue pet into one of three stages, you glance at the list once a week, and a Zap sends the right message for the stage: a personal nudge, then a question with a small value-add, then one last message. After stage 3 the client is marked inactive and never messaged by this workflow again.

The strategy (why three steps, what each should say, what to offer) is in [../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md](../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md) and [offer-strategy.md](../ai-x-pet-marketing/ai-rebooking-and-winback/offer-strategy.md). This file is only the build.

**Check first:** if your grooming software has a "lapsed client" or "we miss you" campaign with per-pet timing and an exclusion for booked clients, use it, but only for clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, not on legal holidays.

## The stages

"Overdue" means weeks past `Next due date` (last visit plus the pet's cadence), so a 10-week Lab is not treated like a 5-week doodle.

| Stage | Fires when | Channel | Message job |
|---|---|---|---|
| 1 | 3 to under 7 weeks overdue | Text (email if no text consent) | Personal nudge, no offer |
| 2 | 7+ weeks overdue and under 26 weeks since last visit, at least 21 days after stage 1 | Text | A question, plus a complimentary add-on on return |
| 3 | 26 to 30 weeks since the last visit | Email first; text only with clear, recent consent | Last message, easy way to say "we've moved on" |
| Done | After stage 3 | None | The Zap sets `Status` to `Inactive` |
| Too old | More than 30 weeks since last visit | None | Stage is blank. Set `Inactive` by hand when you tidy the list |

For a dog on a 5-week cadence these land at about weeks 8, 12 and 26 since the last groom, which matches the sibling sequence file.

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| `Salon Automation` sheet with the rebooking formulas from [rebooking-reminder.md](rebooking-reminder.md) (`Last visit date`, `Next due date`, `Future appt`) | Free |
| Zapier Professional | $29.99/mo billed monthly, 750 tasks ([Zapier pricing](https://zapier.com/pricing)) |
| Quo with carrier registration | $19/mo plus $1.50/mo; 1 cent per text segment sent through Zapier ([Quo pricing](https://www.quo.com/pricing)) |
| Gmail | Free |
| Marketing text consent in `OK to text`, email permission in `OK to email` | See [sms-consent-capture.md](sms-consent-capture.md). A win-back text is marketing. Not legal advice. |
| The opt-out safety net Zap | Build it first: [troubleshooting-and-maintenance.md](troubleshooting-and-maintenance.md) |

## Part 1: the sheet (40 minutes, once)

Column letters assume the `Clients` tab as built in the earlier files (A-Q from setup, R `Review asked`, S `Rebook reminder sent`, T `Future appt`, U `Due flag`). Adjust if yours differ.

1. Add these headers to `Clients`: V `Weeks overdue`, W `Winback stage`, X `Winback 1 sent`, Y `Winback 2 sent`, Z `Winback 3 sent`. AA `Status` and AP `Text block` are already there from [setup-and-tools.md](setup-and-tools.md).
2. `Status` is blank or `Active` for a normal client. Other values: `Inactive`, `Deceased`, `Moved`, `Do not contact`. Any of those removes the pet from this workflow.
3. In `V2`, then drag down:
   `=IF(OR(L2="",T2="YES"),"",ROUNDDOWN((TODAY()-L2)/7,0))`
4. In `W2`, then drag down:
   `=IF(OR(H2="",L2="",T2="YES",NOT(OR(AA2="",AA2="Active"))),"",LET(ow,(TODAY()-L2)/7,sv,(TODAY()-H2)/7,n1,OR(X2="",X2<H2),n2,OR(Y2="",Y2<H2),n3,OR(Z2="",Z2<H2),IF(AND(ow>=3,sv>=26,sv<=30,n3,OR(n2,TODAY()-Y2>=21)),3,IF(AND(ow>=7,sv<26,n2,OR(n1,TODAY()-X2>=21)),2,IF(AND(ow>=3,ow<7,n1,OR(S2="",S2<H2,TODAY()-S2>=10)),1,"")))))`
   In words: no stage if the pet has a future appointment, has no cadence, or has a `Status` other than blank or `Active`. Stage 3 at 26-30 weeks since the last visit if not already sent this cycle and stage 2 is at least 21 days old. Stage 2 at 7+ weeks overdue if stage 1 went out at least 21 days ago. Stage 1 at 3-7 weeks overdue if the rebooking reminder went out at least 10 days ago or never. `X2<H2` means "that message was for an earlier cycle", so a client who comes back and lapses again re-enters cleanly.
5. Add a tab `Winback list`. Type these headers in row 1: `Client first name | Mobile | Email | Pet name | Breed | Last visit | Stage | OK to text | OK to email`. In `A2`:
   `=IFERROR(FILTER({Clients!A2:A,Clients!C2:C,Clients!D2:D,Clients!E2:E,Clients!F2:F,Clients!H2:H,Clients!W2:W,ARRAYFORMULA(IF(Clients!AP2:AP="",Clients!M2:M,"")),Clients!N2:N},Clients!W2:W<>""),"")`
   A number that replied STOP shows a blank `OK to text`, even if its `YES` was never cleared.
6. Add a tab `Winback send` with the same headers plus `Queued on`.
7. Add a tab `Came back`. In `A1`: `=IFERROR(FILTER({Clients!A2:A,Clients!E2:E,Clients!H2:H},Clients!AA2:AA="Inactive",(Clients!T2:T="YES")+((Clients!Z2:Z<>"")*(Clients!H2:H>Clients!Z2:Z))),"Nobody")`
   These clients are marked `Inactive` but have booked or visited since. Set them back to `Active`, or their reminders stay off.

Test with four fake pets whose last visits were 9, 13, 27 and 40 weeks ago on a 5-week cadence. Expect stages 1, 2, 3 and blank. A pet that has never had stage 1 enters at whichever stage matches its gap, which is what you want for the backlog. Then type today's date into `Winback 1 sent` for the 13-week pet: its stage should go blank until 21 days have passed. Blank its `Cadence weeks`: the stage should be blank, not an error.

**The backlog.** The first time you open `Winback list` it will show every client who lapsed in the past six months. Work through them in batches of 15 a week ([database reactivation](../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md)). Clients beyond 30 weeks get nothing from this workflow; if you contact them at all, send one email by hand.

## Part 2: the Zap

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Sheets**, **New Spreadsheet Row**, spreadsheet `Salon Automation`, worksheet `Winback send`.
3. **Action:** **Paths by Zapier** with four paths:
   - **Path 1 text:** `Stage` **Exactly matches** `1` AND `OK to text` **Exactly matches** `YES`.
   - **Path 1 email:** `Stage` = `1` AND `OK to text` **Does not exist** AND `OK to email` = `YES`.
   - **Path 2:** `Stage` = `2` AND `OK to text` = `YES`.
   - **Path 3:** `Stage` = `3` AND `OK to email` = `YES`.
4. **First in every path:** **Google Sheets**, **Lookup Spreadsheet Row** in `Clients` (lookup `Mobile`, supporting lookup `Pet name`), then **Filter by Zapier** on that row: `Status` is blank or `Active`, and `Text block` **Does not exist** (text paths) or `OK to email` **Exactly matches** `YES` (email paths). This is the last check for a STOP or a sad message that came in after you pasted.
5. **In each text path, next:** **Quo**, **Send a Message** (action name per the [Zapier Quo page](https://zapier.com/apps/quo/integrations), checked 24 Dec 2026). To = `Mobile`. Body = the stage template below.
6. **In each email path, next:** **Gmail**, **Send Email**. To = `Email`, From name = your own name, subject and body from the template. The stage 1 email uses the stage 1 text without its STOP line, and must end with your postal address and "reply 'unsubscribe' to stop emails", as in stage 3.
7. **Last in every path:** **Google Sheets**, **Update Spreadsheet Row** on the row from step 4, writing today's date into `Winback 1 sent`, `Winback 2 sent` or `Winback 3 sent` according to the path.
8. **Path 3 only:** in the same Update step also set `Status` to `Inactive`. If they book, the `Came back` tab tells you to set it back to `Active`.
9. **Publish.**

Rows that match no path (no consent on any channel) do nothing and cost no tasks. That includes stage 2 clients with email permission only; copy the stage 1 email path for stage 2 if you have many. Paths and Filters do not use tasks ([Zapier](https://zapier.com/blog/what-is-a-task-in-zapier/)). Tasks per message: lookup 1 + send 1 + update 1 = 3.

### Weekly routine (10 minutes, same sitting as the rebooking export)

1. Paste the fresh appointment export into `Appointments raw` as usual. This is what makes the stop rule work: anyone who booked since last week now has `Future appt` = YES and drops off the list.
2. Open `Winback list`. Delete nobody; instead, for anyone you know has moved, lost the pet, or should not come back, change `Status` in `Clients`.
3. Copy the rows you want (15 or fewer, and one pet per household in a week), paste into `Winback send` with **Paste special > Values only**, fill `Queued on`.
4. Do this between 10 a.m. and 5 p.m. on a weekday that is not a legal holiday, so texts arrive inside a safe sending window ([quiet hours](../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

## The messages

Fixed templates are the default. Full alternatives by coat type are in [message-templates.md](../ai-x-pet-marketing/ai-rebooking-and-winback/message-templates.md).

```
Stage 1 text
Hi [Client first name], it's [NAME] at [SALON]. It's been a while since
[Pet name]'s last groom and I have a couple of openings next week. Want
one? Reply with a day, and any health change or bite since last time.
Reply STOP to opt out.
```

```
Stage 2 text
Hi [Client first name], [NAME] from [SALON]. Checking in on [Pet name] -
has something changed, or did we miss something last time? If you'd like
to come back, [ADD-ON, e.g. a nail grind] is on me if you book in the
next two weeks. Reply with a day, and any health change or bite since.
Reply STOP to opt out.
```

```
Stage 3 email
Subject: [Pet name] and [SALON]

Hi [Client first name],

It has been about six months since we saw [Pet name], so this is my last
note. If you would like to come back, the door is open: reply with a day,
and tell me about any change in health, or any bite, since last time.

If you have found another groomer, moved, or things have changed with
[Pet name], a one-line reply is all I need and I will stop writing.

[NAME], [SALON]
[ADDRESS] - reply "unsubscribe" to stop emails
```

When someone replies "unsubscribe", clear `OK to email` on every row with that address the same day.

Stage 2 for a long-coated dog should also say plainly that after this long a shorter trim may be needed. Add a `Coat type` condition as a fifth path if you see many doodles on the list.

### Optional AI step (stage 1 and 2 only)

Insert **AI by Zapier**, **Analyze and Return Data** before the Send step and use its output as the body. Standard model tier; it costs at least one extra task per message ([Zapier](https://zapier.com/blog/what-is-a-task-in-zapier/)).

```
Write one SMS from a pet groomer to a client who has not rebooked.
Under 300 characters. Plain, warm, first person, no emojis, no
exclamation marks, no guilt, no discount.

Sender: [NAME] at [SALON]. Client: [Client first name]. Pet: [Pet name],
[Breed]. Stage: [Stage]. 

Stage 1: say it has been a while, offer openings next week, ask for a day.
Stage 2: ask whether something changed or whether we missed something,
then say [ADD-ON] is complimentary if they book in the next two weeks,
ask for a day.
Always ask word for word: "Any health change or bite since last time?"
and ask them to reply before booking if so. Do not mention how many weeks it
has been. Beyond that question, do not mention health,
matting, behavior, price or anything about past visits. Do not invent
facts. End with: Reply STOP to opt out. Return only the message.
```

Never use an AI step for stage 3 or for replies about a complaint or a pet that has died.

## Stop rules (how each one is enforced)

| Rule | Enforced by |
|---|---|
| Client booked | `Future appt` = YES blanks the stage; depends on the weekly export including future dates |
| Client opted out | Opt-out safety net clears `OK to text`; no path matches |
| Pet died, client moved, client fired | You set `Status`; the formula blanks the stage |
| Already sent this stage | `Winback N sent` date is after the last visit |
| Sequence finished | Path 3 sets `Status` to `Inactive` |
| Too old | More than 30 weeks since last visit returns blank |
| Reply of any kind | You read it and act; see below |

### Sorting replies

When a client says yes, check that the vaccines on file are current and ask "Any change in health, or any bite, since last time?" If the vaccines have lapsed or the answer is yes, a person reviews it before you confirm the visit.

Replies arrive in Quo. If volume is more than a handful a week, add a second Zap: **Quo**, **Incoming Message Received**; **AI by Zapier** with the prompt below; **Gmail**, **Send Email** to yourself with the label and the message. You still answer personally.

```
Label this reply to a grooming win-back text with exactly one of:
BOOK, NOT NOW, SWITCHED, COMPLAINT, PET DIED, PET HURT OR ILL, MOVED,
OPT OUT, WRONG NUMBER, OTHER. Then give a one-line suggested action for the
owner. For PET HURT OR ILL the action is always "CALL NOW, SEND TO A VET".
For BOOK with any health change or bite, it is "REVIEW BEFORE GIVING A TIME".
Do not draft a reply for COMPLAINT, PET DIED or PET HURT OR ILL.
Message: [MESSAGE BODY]
```

For `PET DIED`, `MOVED`, `SWITCHED` and `WRONG NUMBER`, change `Status` the same day. For `COMPLAINT` and `PET HURT OR ILL`, set `Status` to `Hold` until it is settled or the pet is well, so stage 2 does not go out. For `OPT OUT` and `WRONG NUMBER`, add the number to the `Opt-outs` tab.

## Test plan

1. Create the four fake pets above with your own mobile and email, consent `YES`.
2. Paste the stage 1 row into `Winback send`. Expect one text; `Winback 1 sent` filled; the row leaves `Winback list`.
3. Type a date 5 days ago into `Winback 1 sent` on the 13-week pet: it must not show. Change it to 25 days ago: it should appear as stage 2. Send it.
4. Paste the stage 3 row. Expect an email, no text, and `Status` = `Inactive`.
5. Add a future appointment for a fake pet in `Appointments raw`. It must vanish from `Winback list`.
6. Clear `OK to text` on a stage 1 row and paste it. Expect the email path. Clear both consents: expect no message and no error.
7. Set a fake pet's `Status` to `Deceased`. It must vanish.

## Cost per month

Assume 220 pets, steady state after the backlog: 25 stage 1, 14 stage 2, 8 stage 3 messages a month.

| Item | Tasks | Dollars |
|---|---|---|
| 47 messages x 3 tasks | 141 | inside the 750-task plan |
| 39 texts x 2 segments at 1 cent | - | $0.78 |
| Reply-sorting Zap, about 20 replies x 2 tasks | 40 | - |

## Worked revenue example

Assumptions (unsourced estimates; the sibling [metrics file](../ai-x-pet-marketing/ai-rebooking-and-winback/metrics-and-benchmarks.md) has published ranges): stage 1 books 20%, stage 2 books 10%, stage 3 books 4%.

- Bookings a month: 25 x 0.20 + 14 x 0.10 + 8 x 0.04 = 5 + 1.4 + 0.3 = about 6.7.
- Some stage 1 clients are only late. If half of those 5 would have come back without a text, 4.2 bookings are truly extra.
- Kept from those return visits: owner-groomer at $75, 4.2 x $70 = about $290/mo; commission salon, 4.2 x $32 = about $135/mo; mobile at $115, 4.2 x $99 = about $415/mo. Open slots needed.
- A recovered client who returns to a 6-week cadence makes about 8.7 visits a year, worth about $610 to an owner-groomer or $280 to a commission salon. Recovering two for good is about $1,220 or $560 a year from each month's cohort. Their first return visit is already in the line above, so do not add the two figures together.
- Cost of the complimentary add-on in stage 2 (a nail grind, a few minutes): about 1.4 a month.

The other return is information. Thirty "why we left" replies a year tell you whether the problem is price, wait time for a slot, or one groomer.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| "We miss you" text to someone booked yesterday | Export was stale | Paste the export first, every time, before opening the list |
| Stage 2 never appears | `Winback 1 sent` is blank because stage 1 was sent by hand | Type the date into the column |
| Whole backlog texted in one day | Pasted 200 rows | Batches of 15; Quo's API also enforces daily sending caps and a limit on new conversations ([Quo API reference](https://www.quo.com/docs/2026-03-30/messages/send-a-message)) |
| Stage 3 sends a text | Path rule wrong | Stage 3 path must end in Gmail only |
| Client returns, lapses again, gets nothing | Old sent-dates blocking | The `X2<H2` test handles this; check the formula was copied whole |
| Message about a pet that died | `Status` not updated | Update `Status` the moment you hear, from any source |
| Text to a number that changed hands | Six-month-old numbers get reassigned | Stage 3 is email-first for this reason |

**Make / n8n:** the same sheet drives either platform. Make: **Watch New Rows** on `Winback send`, a **Router** with one route per stage, Quo **Send a Text Message (SMS)**, then **Search Rows** and **Update a Row**. n8n: Google Sheets trigger or a Schedule Trigger reading `Winback send`, an **If** or **Switch** node, an **HTTP Request** to the Quo API. Details and caveats in [make-and-n8n-builds.md](make-and-n8n-builds.md).

## The no-automation manual version

1. Monday, after the rebooking texts: sort your client export by last visit date.
2. Mark three groups: about 8-11 weeks, 12-25 weeks, 26-30 weeks since the last visit, with nothing booked. Take out anyone without marketing-text consent, anyone who has opted out, open complaints and pets that have died.
3. Paste first names and pet names only (no phone numbers) into ChatGPT, Claude or Gemini with the three templates and "fill one message per row, change only the names".
4. Send groups one and two from your business phone, 10am-7pm Monday to Saturday, not on legal holidays. Send the last group by email, to clients who agreed to email. Write `WB1`, `WB2` or `WB3` and the date on the client record.
5. After WB3, mark the client inactive.

Fifteen clients takes about 20 minutes.

## How a groomer makes money with this

- Run the manual version this week on the 15 best lapsed clients (five or more lifetime visits, 8-12 weeks out) who agreed to marketing texts and have not opted out. They know you, and they lapsed recently enough to come back.
- Build the sheet stages before the Zap. The list alone, read weekly, changes behavior even if you send every message by hand.
- Keep stage 1 offer-free. Save the complimentary add-on for stage 2 so you do not train regulars to wait for it.
- Record every reason a client gives for leaving in `Notes`. Review them quarterly and fix the most common one.
- Mark stage 3 non-responders `Inactive` and stop. A smaller, cleaner list protects your texting number's reputation and your own time.
