---
title: Build-vs-buy prompts and templates - decision prompt, cost calculator, project brief, request for quotes, acceptance test, vendor emails
domain: ai
type: build-vs-buy
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, decision-framework.md, total-cost-comparison.md, hiring-an-ai-agency-or-freelancer.md, vendor-lock-in-and-data-portability.md, mistakes-and-failure-modes.md, ../prompt-library/_overview.md, ../tools-landscape/vendor-evaluation-checklist.md, ../cost-and-roi/prompts-and-templates.md, ../no-code-workflows/grooming-software-integration-access.md, ../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md, ../../01-marketing/marketing-budgeting-planning/roi-and-payback-rules.md, ../../02-pet-grooming/software-booking-systems/vendor-comparison.md, ../../05-lead-conversion/general/funnel-leak-diagnosis/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Build-vs-buy prompts and templates

Copy-paste material for the decisions in this folder. Prompts work in any general assistant (ChatGPT, Claude, Gemini). Replace bracketed text. Vendor-demo questions and trial scripts are in the [vendor evaluation checklist](../tools-landscape/vendor-evaluation-checklist.md); grooming-software switching prompts are in [switching and data export](../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md); the master collection is the [prompt library](../prompt-library/_overview.md). Nothing here duplicates those.

An assistant does not know current vendor prices or your software's features unless you give them or it searches. Treat any price it states as unverified and check the vendor's page.

## 1. The leak sentence (fill in before anything else)

```
We lose about $_____ per month because _______________________________.
I measured this by ____________________ over ____ days.
Software I already pay for: ________________________________________.
Hours per month I (or a named person) can give to maintaining a fix: ___.
```

If the first two lines are blank, stop and measure for 30 days.

## 2. Build-or-buy decision prompt

```
Act as a sceptical operations adviser for a small pet grooming business.
Help me decide HOW to solve one problem, using this ladder, lowest rung first:
1 = feature built into software I already pay for
2 = off-the-shelf subscription tool
3 = no-code workflow I build myself (Zapier / Make / saved assistant)
4 = freelancer or agency builds it
5 = custom software

My business: [home-based solo / mobile van / salon with N groomers / N locations],
about $[X] revenue a month, [N] grooms a month, average ticket $[X].
Software I pay for now: [list, with plan names].
The problem: [leak sentence from above, with the measured number].
Hours per month someone here can maintain a fix: [N]. Who: [role].
Budget ceiling: 1.5% of revenue across ALL tools; I currently spend $[X].

Do this:
1. Ask me up to 5 questions you need answered. Wait for my answers.
2. For each rung, say in one line whether it could solve this and why or why not.
   For rung 1, list the exact settings I should look for in my software;
   do not assume the feature exists - tell me how to check.
3. Recommend the LOWEST rung that works. Give a 30-day test plan with one
   number to track.
4. State what would have to be true for the next rung up to be justified.
5. List what could go wrong and how I would notice within a day.
Rules: do not invent prices or product features. Where you are unsure,
say "check the vendor". Do not recommend anything that texts or calls
clients without noting that consent rules apply.
```

## 3. Three-year cost calculator prompt

```
Calculate the 36-month true cost of each option below and show the working
in a table. Do not round until the end.

My hourly value: $[40]. Average ticket: $[80]. Contribution margin: [43]% (43 commission salon, 87 van, 94 home).
Assume subscriptions rise [8]% a year. Add a 10% rebuild allowance to any
option I build or have built.

Option A: [name]. Subscription $[X]/month. Usage $[X]/month. One-time cash $[X].
  My setup hours [N]. My hours per month [N].
Option B: [same fields]
Option C: [same fields]

Output columns: cash over 36 months | my hours over 36 months | true cost |
per month | grooms per month to break even | percent of my monthly revenue
of $[X].
Then: the monthly value of solving the problem is $[X] (measured). Flag any
option where value is under 3 times true monthly cost.
```

Check its arithmetic on one row by hand; assistants make calculation slips.

## 4. Feature request email to your grooming software vendor

Send this before building or buying. A written "no" or "on a higher plan" is useful information.

```
Subject: Feature question from [Business name], account [ID]

Hi,

We are on the [plan] plan. Before we look at outside tools, can you tell me:

1. Does [software] have, on our plan: [missed-call text-back / automatic
   rebook reminders at a set interval / review requests after checkout /
   AI message drafting / AI phone answering / a lead form with instant reply]?
   If it is on a higher plan, which one and at what price?
2. Is any of this on your roadmap for the next two quarters?
3. On our plan, can we get data out automatically: a Zapier app, webhooks or
   an API key? If not, which plan allows it and what does it cost?
4. Can we schedule an automatic weekly export of clients and appointments?

We would rather use your built-in features than add another tool.

Thanks,
[Name, phone]
```

## 5. Project brief for a freelancer (the ten lines and ten tests)

```
PROJECT BRIEF - [Business name], [city, state]

1. What we are: [3-groomer salon], about [440] grooms a month, open [hours].
2. The problem: [60 web/Facebook leads a month wait an average of 5 hours
   for a reply; we book about 1 in 4].
3. What we want: when a lead form is submitted, within 1 minute (a) text the
   person our reply below, (b) add a row to our Google Sheet, (c) alert
   [phone] by text.
4. Reply text: "Hi [first name], this is [Business]. Thanks for asking about
   grooming for [pet name]. Please reply with breed, age, any bites or
   health problems, and whether vaccines are current. We'll text a price
   range and times. Pet hurt or ill? Call a vet now. Reply STOP to opt out."
5. Tools we have: [grooming software + plan], [form tool], [phone app],
   Google Workspace. We will create any new accounts ourselves and add you.
6. Must not do: no marketing texts beyond this one reply, which goes out at
   once at any hour because the person has just asked; no second automatic
   text; nothing that quotes a firm price. The form must say we will reply
   by text about the request.
7. If it fails: we get an email within 15 minutes saying which step failed.
8. Volume: about [60] a month now, up to [200].
9. Budget and timing: fixed price, [$300-500], live within [10] days.
10. Handover: one-page diagram, list of accounts, how to pause it, 20-minute
    recorded walkthrough, 30 days of fixes.

ACCEPTANCE TESTS (all ten must pass)
1. Normal lead, business hours: text arrives in under 60 seconds.
2. Lead at 11 pm: the one reply still arrives in under 60 seconds and says
   when a person will answer; sheet row created at once.
3. Lead with no phone number: no text attempted; owner alerted; row created.
4. Phone in a different format, e.g. (555) 123-4567: still works.
5. Same person submits twice in 10 minutes: one text, two rows flagged duplicate.
6. Pet name blank: text reads naturally without it.
7. Person replies STOP: no further texts, even if the form comes in again (owner
   alerted instead); sheet shows opted out.
8. Person replies with answers or a question: it reaches our normal
   inbox/phone, and a person reads it before offering a time.
9. Form tool is down or the text step errors: failure email arrives.
10. 20 test leads in 5 minutes: all 20 handled, none lost.
```

Change the content for a voice or DM project; keep the ten-line and ten-test shape. Consent wording and quiet hours vary by state: [TCPA and AI calls](../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## 6. Request for quotes (send to three builders)

```
Subject: Fixed-price quote request: [lead form to instant text] for a
grooming salon

Hi [Name],

Brief and acceptance tests attached. Please reply with:
1. Fixed price and delivery date.
2. The platforms you would use and what each will cost us per month at
   [60] and [200] leads.
3. Confirmation that everything is built in OUR accounts and that we own it.
4. One client we can contact whose system you built at least 12 months ago.
5. What you would do differently from our brief, and why.
6. Your rate for changes after the 30-day fix period.

Before a larger project we would like to start with a paid 2-3 hour test task.
We do not need a call before a written quote.

Thanks,
[Name]
```

## 7. Scoring prompt for the replies

```
Here is my project brief and three quotes [paste]. Score each quote 1-5 on:
answered all six questions; price within budget; our accounts and ownership
confirmed in plain words; named the platforms and monthly costs; evidence of
a 12-month-old client system; raised a sensible risk I had not thought of.
List anything vague, any promise of results without measurement, and any
sign that the system would live in their account. Recommend one and give me
three follow-up questions for that builder.
```

## 8. Vendor export and exit email

```
Subject: Data export and cancellation terms - [Business name]

Hi,

Please confirm in writing:
1. How we export all clients, pets, appointment history, notes and next-due
   dates, and in what file format. Can we do it ourselves at any time?
2. Whether conversation logs and our text opt-in / opt-out list can be
   exported.
3. Whether we keep our phone number if we leave, and the port-out process.
4. Our current term, renewal date and the notice needed to cancel.
5. How long our data stays retrievable after cancellation, and how to request
   deletion.
6. Whether our client data is used to train AI models, and how to opt out.

Thank you,
[Name]
```

File the reply with your contracts. What to do with the answers: [vendor-lock-in-and-data-portability.md](vendor-lock-in-and-data-portability.md).

## 9. One-page system record (keep one per build or tool)

```
Name:                         Owner (person):
What it does (2 lines):
Leak it fixes and $/month:
Accounts it uses + login email (no passwords here):
Monthly cost: subscription $___ usage $___ hours ___
How I know it is working (alert / weekly count):
How to pause it:
Built by / contact:           Date built:        Last tested:
Renewal date and notice:
Review date (every 90 days):  Keep / change / kill:
Bookings tagged last 60 days: ___  True cost last 60 days: $___
```

## 10. Quarterly build-vs-buy review prompt

```
Here are my system records [paste all] and my grooming software's release
notes for the last quarter [paste or summarise]. For each system:
1. Does my grooming software now do this natively? If the notes suggest so,
   tell me what to check.
2. Is tagged-bookings value at least 3 times true cost? If not, say so plainly.
3. Any two systems doing the same job?
4. Any system with no owner, no alert, or not tested in 90 days?
Give me a keep / move down a rung / kill list and the single change with the
biggest dollar effect.
```

## How a groomer makes money with this

- **Fill in the leak sentence today.** It takes two minutes and stops most bad purchases before they start.
- **Send template 4 to your grooming software vendor this week.** The cheapest fix is a setting or a plan you already have; a written answer also tells you whether outside tools can ever reach your data.
- **Run prompt 2 on your largest leak** and do the 30-day test it gives you.
- **Never hire without template 5.** Ten lines and ten tests let a builder quote a fixed price ($300-500 is a sensible budget for the lead-form job) and give you grounds to withhold the final payment until it works.
- **Keep a system record for every tool** and run prompt 10 each quarter. In the tools-landscape worked audit a 3-groomer salon found $255 a month of removable spend ([mistakes and failure modes](../tools-landscape/mistakes-and-failure-modes.md)); the records make that audit a ten-minute job.
