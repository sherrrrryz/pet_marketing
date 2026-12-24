---
title: Scripts and templates — sizing worksheet, interview guides, surveys, scorecards
domain: marketing
type: market-research-segmentation
angle: scripts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [local-market-sizing.md, customer-surveys-and-interviews.md, personas-and-jobs-to-be-done.md, customer-segmentation.md, site-and-territory-selection.md, playbook.md, ../legal-compliance/tcpa-sms-and-calls.md, ../competitive-analysis/mystery-shopping.md, ../sales-phone-scripts/inbound-call-framework.md, ../../04-ai/prompt-library/]
sourcing: mixed
last_updated: 2026-12-24
---

# Scripts and templates

Copy, paste, edit the bracketed parts. Other templates in this folder: the persona page in [personas-and-jobs-to-be-done.md](personas-and-jobs-to-be-done.md), the site scorecard in [site-and-territory-selection.md](site-and-territory-selection.md) and the market brief in [playbook.md](playbook.md). Text messages go only to clients whose consent covers them ([../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md)).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. Market-sizing worksheet (spreadsheet layout)

One row per ZCTA. Columns A-E are typed in from data.census.gov; the rest are formulas. Rates sit in cells B1:B7 so cases can be switched quickly.

```
B1  Dog rate, owner households        0.460
B2  Dog rate, renter households       0.252
B3  Share using a pro groomer         0.30   (low)  0.36 (base)  0.40 (high)
B4  Dogs groomed per household        1.2
B5  Visits per dog per year           3.2    (low)  4 (base)     4.6 (high)
B6  Average ticket                    65     (low)  75 (base)    85 (high)
B7  Grooms per groomer per year       1500

Row 10 headers:
A ZCTA | B Households | C Owner share | D Median HH income | E Groomer FTEs (your count)
F Dog households      =B11*(C11*$B$1+(1-C11)*$B$2)
G Grooming households =F11*$B$3
H Annual visits       =G11*$B$4*$B$5
I Annual dollars      =H11*$B$6
J Dog HH per FTE      =F11/E11
K Supply capacity     =E11*$B$7
L Demand / capacity   =H11/K11
M Your client HH      (from booking export)
N Penetration         =M11/F11
```

Totals row, then:

```
Households I need        = (my groomers * B7) / (B4 * B5)
Share of dog HH I need   = Households I need / SUM(F)
Top-down check           = SUM(B) * 93 * 0.295    (BLS pet services per household x grooming share)
```

Sources for the dog rates, use rate, visits, $93 and 0.295 are in [benchmarks.md](benchmarks.md). B4, B6 and B7 are unsourced estimates: replace them with your own. The step-by-step version with a real ZIP is in [size-your-local-market-worksheet.md](size-your-local-market-worksheet.md).

## 2. Competitor supply sheet

```
Name | Type (salon/mobile/home/big-box/vet) | ZIP | Groomers (est.) | Google rating | # reviews |
Small-dog full groom price | Next Saturday opening (date called) | Niche / claim | Notes
```

Phone line for the availability check: "Hi, I have a [breed], about [weight]. What is your next Saturday opening for a full groom, and roughly what would it cost?" More in [../competitive-analysis/mystery-shopping.md](../competitive-analysis/mystery-shopping.md).

## 3. Interview recruitment

**Text to a current client (written consent to marketing texts only; otherwise phone)**

> Hi [Name], it's [You] from [Shop]. I'm working on making the shop better and I'd value 15 minutes of your honest opinion by phone this week. As a thank-you I'll take $15 off [Dog]'s next groom. Would [day] at [time] work? Reply STOP to opt out.

**Text to a lapsed client (written consent to marketing texts only; otherwise phone. Not if the pet has died, was ill, or was 12 or older)**

> Hi [Name], it's [You] from [Shop]. We haven't seen [Dog] in a while and I'm not writing to sell you anything. I'm trying to learn what we could do better. Could I ask you three quick questions by phone, about 10 minutes? Happy to send a $15 gift card for your time. Reply STOP to opt out.

**In person at pickup**

"Can I ask a favor? I'm talking to a few of our favorite clients to learn what we should keep doing and what to fix. Could I call you for 15 minutes this week? I'll take $15 off next time."

## 4. Client interview guide (15 minutes)

Opening: "Thanks for doing this. There are no wrong answers and you won't hurt my feelings. Is it OK if I record so I don't have to write while we talk?"

1. "Tell me about [Dog]. How long have you had [him/her]?"
2. "Take me back to when you first started looking for a groomer. What was going on?" *(the trigger)*
3. "What were you doing about grooming before that?" *(the alternative)*
4. "Where did you look? Who else did you consider?"
5. "What almost stopped you from booking with us?" *(the anxiety)*
6. "What made you pick us in the end?"
7. "Tell me about the first visit. What do you remember?"
8. "What do we do now that you'd be upset to lose?"
9. "What is one thing that annoys you, even a little?"
10. "If a friend asked about us, what would you say?" *(write this down word for word)*
11. "Who else do you know with a dog like [Dog]?" *(referral lead)*

Follow-ups for any answer: "Tell me more about that." "What happened next?" "Why did that matter?"

Do not ask: "Would you use...?", "How much would you pay for...?", "Don't you think...?"

## 5. Exit interview (lapsed or one-time client, 10 minutes)

1. "What made you decide to try us in the first place?"
2. "How was that visit, honestly?"
3. "What are you doing for grooming now?"
4. "What made that a better fit?"
5. "Is there anything that would have kept you with us?"

Close: "That's really useful, thank you. I'm sending the gift card now." Do not pitch on this call. If the pet is hurt or unwell now, tell them to call a vet, and phone your insurer after the call. If they raise any other complaint, apologize once and note it; recovery steps are in [../customer-experience-service-recovery/service-recovery.md](../customer-experience-service-recovery/service-recovery.md).

## 6. Pre-launch intercept script (dog park, pet store, community event)

"Hi, I'm opening a grooming [salon/van] in [area] and I'm trying to get it right. Can I ask you three quick questions about [dog's name]?"

1. "How do you handle grooming now? Home, a groomer, somewhere else?"
2. "When was the last time, and how did it go?"
3. "What is the most annoying part?"

If they use a groomer: "Roughly how far ahead do you have to book?" "About what do you pay?"

Close: "Thank you. If you'd like first pick of appointment times when we open, here's the founding-client list." Hand over a card with a QR code to the waitlist; its form asks about bites, health, age and vaccines before anyone is offered a time. Tally answers the same day.

## 7-9. Surveys

The non-return text, new-client survey and yearly client survey, with sending scripts and an action for each answer, are in [client-survey-kit.md](client-survey-kit.md).

## 10. Unmet-request tally (front desk, one week)

```
Date | Day/time requested | Service | Dog size/coat | New or existing | Why we couldn't (full / don't offer / outside area) |
```

End of week: count by reason and multiply the "full" rows by the average ticket to get demand turned away in dollars.

## 11. New-client phone intake line

Add to every first call: "So I can match you with the right groomer, what made you start looking for a new groomer?" Log the answer in a "trigger" field. Ten answers give you the push forces in [personas-and-jobs-to-be-done.md](personas-and-jobs-to-be-done.md). Call structure is in [../sales-phone-scripts/inbound-call-framework.md](../sales-phone-scripts/inbound-call-framework.md).

## 12. Interview synthesis sheet

```
Client | Segment | Dog/coat | Trigger | Alternative before us | Anxiety | Why us | Why stay | Annoyance | Best quote | Referral lead
```

After eight rows: bold anything that appears three or more times.

## 13. Segment action card

```
Segment: __________  Clients: ____  Revenue share: ____%  Value per client per year: $____
Revenue per groomer hour: $____
What we do differently for them:
  Booking priority: ________________
  Offer: ___________________________
  Message: _________________________
  Price rule: ______________________
Goal this quarter: ________________
```

## 14. AI prompt for transcript themes

> Below are notes from [8] customer interviews for a dog grooming [salon]. Group what was said into: triggers for looking for a groomer, alternatives considered, anxieties before booking, reasons for choosing us, reasons for staying, complaints. For each theme give the number of interviews that mentioned it and two word-for-word quotes. Do not invent quotes. List anything said only once separately. Before the themes, list every note that mentions a pet that was hurt, ill or died, or a bite, so a person can phone that client. Do not suggest a cause or a treatment.

Remove names and phone numbers before pasting. More prompts: [../../04-ai/prompt-library/](../../04-ai/prompt-library/).

## How a groomer makes money with this

- Build the worksheet in section 1 once; it answers "should I advertise in this ZIP?" and "can this area support another chair?" for years.
- Send the non-return text in [client-survey-kit.md](client-survey-kit.md) this week, only to clients with written consent to marketing texts. It costs nothing and usually exposes one fixable leak; the reply scripts turn some answers straight into rebookings.
- Run the interview guide with eight clients and paste the answers to question 10 into your homepage, ads and Google Business Profile.
- Use the tally in section 10 to put a dollar figure on turned-away demand before deciding on hours, staff or a price increase.
