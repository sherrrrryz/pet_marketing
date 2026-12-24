---
title: Clean Your Client List in One Afternoon
domain: marketing
type: marketing-automation-crm
angle: client-list-cleanup-afternoon
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./data-hygiene-and-fields.md, ./first-five-automations.md, ./automation-map.md, ./metrics.md, ./revenue-impact.md, ../../04-ai/data-and-integrations/export-and-cleanup.md, ../legal-compliance/tcpa-sms-and-calls.md, ../lapsed-customer-reactivation/lapsed-segmentation.md, ../email-sms-marketing/list-building-and-consent.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Clean Your Client List in One Afternoon

About four hours, one spreadsheet, no new software and no AI. The order matters: first the records that could hurt someone, then the ones that could break the law, then the ones that cost you visits. If you run out of time, stop where you are; the worst problems are already fixed.

Prefer to have an assistant do the sorting? Use [export and cleanup with AI](../../04-ai/data-and-integrations/export-and-cleanup.md). It also lists **where the export button is** in each platform.

Times are estimates for about 400 clients.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The afternoon

| Time | Job | Done when |
|---|---|---|
| 0:00-0:15 | 1. Pause and export | Marketing automations are paused; a dated copy is saved |
| 0:15-0:35 | 2. Pets that have died | Every one is marked, with nothing queued |
| 0:35-0:55 | 3. People who asked you to stop | Opt-outs from every tool are on the client record |
| 0:55-1:30 | 4. Phones and emails | Bad numbers are fixed or flagged |
| 1:30-2:05 | 5. Duplicates | One household, one record |
| 2:05-2:30 | 6. Consent, in three piles | You know who may get marketing texts |
| 2:30-3:20 | 7. Rebooking interval | The 100 most frequent pets have one |
| 3:20-3:40 | 8. Moved clients and sources | Statuses and sources use the pick lists |
| 3:40-4:00 | 9. Count, check, switch on | Before and after numbers are written down |

Make every correction **in the booking software**. The spreadsheet only finds the problems.

## 1. Pause and export (15 minutes)

- Pause rebook, win-back, birthday and campaign messages. Leave appointment reminders on.
- Export clients, pets, and 24 months of appointments plus everything in the future.
- Save the untouched files with today's date. Work on a copy.
- Paste them into one Google Sheet with tabs named `Clients`, `Pets` and `Appointments`, with columns in this order. Leave a column empty if your export lacks it.

| Tab | Columns, from A |
|---|---|
| Clients | A client ID, B name, C mobile, D email, E marketing consent (yes/no), F consent date, G opt-out date, H status |
| Pets | A pet ID, B client ID, C pet name, D breed, E interval in weeks, F last visit, G next appointment, H status |
| Appointments | A date, B client ID, C pet ID, D status |

The sheet holds personal data. Keep it private and delete the working copy when you finish.

## 2. Pets that have died (20 minutes)

The software often does not know. People do.

1. Read the pet list aloud to every groomer, or send it round: "Has anyone here died?"
2. Search client and pet notes for: passed, died, RIP, rainbow, put down, put to sleep, euthan, loss.
3. For each one, run the [hard stop](./automation-map.md#hard-stop-when-a-pet-has-died): mark the pet, cancel future visits quietly, clear queued messages, check the other tools and any membership billing.
4. Not sure? Set the pet inactive and ask a person to call. Do not let an automation find out.

## 3. People who asked you to stop (20 minutes)

1. Export the unsubscribe or STOP list from **every** tool that sends: booking software, email tool, review tool, texting app.
2. Search message replies and notes for: stop, remove, unsubscribe, wrong number, do not text, leave me alone.
3. Put the opt-out date on the client record. A stop to a marketing text ends marketing texts and calls from the whole business ([rules](../legal-compliance/tcpa-sms-and-calls.md)).
4. Never clear an opt-out during a cleanup.

## 4. Phones and emails (35 minutes)

Add these to the `Clients` tab in row 2 and fill down. They are for US and Canadian numbers. Check the first five rows by eye before you trust a column.

```
I  Clean mobile   =RIGHT(REGEXREPLACE(TO_TEXT(C2),"[^0-9]",""),10)
J  Mobile check   =IF(REGEXMATCH(I2,"^[2-9][0-9]{2}[2-9][0-9]{6}$"),"ok","check")
K  Email check    =IF(D2="","blank",IF(ISEMAIL(D2),"ok","check"))
```

Sort by `J`, then by last visit. Fix recent clients first. An "ok" means the number has the right shape, not that it works or that it is a mobile. Numbers with extensions will show wrong; fix them by hand.

For anyone you cannot fix, add a note to ask at the next visit. Do not look people up online.

## 5. Duplicates (35 minutes)

```
L  Duplicate      =IF(AND(J2="ok",COUNTIF(I$2:I,I2)>1),"DUP","")
```

Sort by `L`, then `I`. Before you merge two records, check which facts must survive:

| If either record has... | The merged record keeps |
|---|---|
| An opt-out | **The opt-out** |
| A pet that has died | **The deceased mark** |
| Marketing consent | The consent only if it has a date and source, and there is no later opt-out |
| A bite, seizure or allergy note | The note |
| A future appointment, package or membership | All of it; check the balance after merging |

Same phone, different surnames can be a couple, or a number that changed hands. Ask; do not guess.

## 6. Consent, in three piles (25 minutes)

```
M  May get marketing texts  =IF(AND(J2="ok",LOWER(E2)="yes",F2<>"",G2="",LOWER(H2)="active"),"yes","no")
```

| Pile | Who | What to do |
|---|---|---|
| **Yes** | Written consent with a date, no opt-out | Rebook prompts, openings and offers are allowed, 10am-7pm in their time zone, Monday to Saturday, no legal holidays |
| **Ask** | A client, but no dated consent | Appointment messages only. Hand them the form at the next visit. Do not text them to ask |
| **Never** | Opted out or do-not-contact | No marketing texts or calls |

Do not bulk-tick the "Ask" pile. A spoken yes at the counter is a cue to hand over the tablet, not consent. Wording: [consent forms](../email-sms-marketing/list-building-and-consent.md).

## 7. Rebooking interval (50 minutes)

This is the field that decides when a prompt goes out. On the `Pets` tab:

```
I  Suggested weeks  =IFERROR(LET(d,SORT(UNIQUE(FILTER(Appointments!A:A,Appointments!C:C=A2,
                     LOWER(Appointments!D:D)="completed")),1,FALSE),
                     IF(ROWS(d)<4,"ask groomer",
                     ROUND(MEDIAN(INDEX(d,1)-INDEX(d,2),INDEX(d,2)-INDEX(d,3),INDEX(d,3)-INDEX(d,4))/7,0))),
                     "ask groomer")
```

It takes the middle gap between the last four completed visits. Change `completed` to the word your software uses.

- Start with the 100 pets that come most often.
- History shows what the client *does*, not what the coat needs. If the groomer wants a shorter gap, agree it with the client at checkout; do not just change the number.
- Fix the odd ones: under 2 weeks or over 16 usually means a split record or a missed season.
- Some software stores one frequency per client, not per pet ([what MoeGo documents](./booking-software-as-crm.md#stop-rules-what-the-help-pages-say)). Use the shorter one.

## 8. Moved clients and sources (20 minutes)

- Set anyone you know has moved to `moved`. No visit in 12 months becomes `lapsed`, not deleted.
- Replace typed sources with your list of about eight ([the list](../marketing-analytics-attribution/how-did-you-hear.md)). Blank is better than a guess.

## 9. Count, check, switch on (20 minutes)

| | Before | After |
|---|---|---|
| Pets marked deceased | | |
| Opt-outs on the record | | |
| Active clients with a good mobile | | |
| Duplicate records | | |
| Active clients with dated marketing consent | | |
| Active pets with an interval | | |

Now export again and run the due list on the `Pets` tab:

```
J  Due list         =IF(AND(LOWER(H2)="active",F2<>"",ISNUMBER(E2),OR(G2="",G2<TODAY())),
                     IF(TODAY()>=F2+E2*7-10,"DUE",""),"")
```

Read the first 20 names marked DUE. Any that have died, opted out or already booked? If so, find out why before you switch anything on. This list checks pets, not consent, so match it to the "Yes" pile before texting. Then turn automations on one at a time with the [first five checklist](./first-five-automations.md).

## Keep it clean

- Search by mobile number before adding a client.
- Enter the interval at every checkout.
- Mark a pet that has died before the next client walks in.
- Repeat jobs 3, 4 and 5 monthly: about 30 minutes ([routine](./data-hygiene-and-fields.md#cleaning-routine)).

## How a groomer makes money with this

- **It pays through other work.** A clean list lets rebook prompts reach more dogs. That gain is counted in the [email and text model](../email-sms-marketing/revenue-impact.md); see [what belongs where](./revenue-impact.md).
- **Know the bar.** Four hours at $30 is $120. A commission salon keeps $33.89 per groom, so about 4 extra grooms repay the afternoon, if you have open slots.
- **Text the due list this week**, "Yes" pile only, best clients first, no more people than you have openings.
- **Do job 2 even if you do nothing else.** It takes 20 minutes and prevents the worst message a groomer can send.
