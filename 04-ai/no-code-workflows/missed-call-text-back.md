---
title: Workflow 1 - Missed-call text-back
domain: ai
type: no-code-workflows
angle: missed-call-text-back
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [setup-and-tools.md, lead-form-to-booking.md, troubleshooting-and-maintenance.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/, ../ai-x-marketing/ai-lead-capture-chat-and-dm/, ../risks-and-compliance/, ../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md, ../../01-marketing/legal-compliance/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 1 - Missed-call text-back

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

When a call to the business line is not answered, the caller gets a text within seconds: who you are, why you could not pick up (hands on a dog), and a link to book. A groomer with clippers running cannot answer; the text keeps the caller from dialing the next shop on the list. Why speed matters is covered in [../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md](../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md).

There are two levels. Level 1 uses a setting inside the phone app and takes 20 minutes. Level 2 adds Zapier so known clients and new callers get different texts and every missed call is logged.

## What you need

| Item | Cost (Dec 2026) | Notes |
|---|---|---|
| Quo business line (formerly OpenPhone) | Starter $19/user/mo monthly, $15 annual | Auto-replies are included on every plan ([Quo pricing](https://www.quo.com/pricing)) |
| US carrier registration in Quo | $19.50 one-time + $1.50/mo | Required to text US numbers; approval takes 2-5 business days ([Quo support](https://support.quo.com/getting-started/carrier-registration/carrier-registration)) |
| Online booking link | From your grooming software | The form must ask new clients about bites, health, age and vaccines, and a person must approve first visits. If your booking page cannot do that, use a request form link |
| Level 2 only: Zapier Professional | $29.99/mo monthly | Multi-step Zap with a Filter |
| Level 2 only: per-text fee | 1 cent per segment | Applies to texts sent through Zapier, Make or the API ([Quo pricing](https://www.quo.com/pricing)) |

Start the carrier registration first. Nothing can be tested until it is approved.

If your grooming software already includes a business number with missed-call texting, use that instead and skip this file. An AI voice agent that answers and books is a different product; see [../ai-x-pet-grooming/ai-receptionist-and-phone/](../ai-x-pet-grooming/ai-receptionist-and-phone/).

## Level 1 build: Quo auto-reply (no Zapier)

Auto-replies can only be set up in Quo's web or desktop app, not the mobile app ([Quo support](https://support.quo.com/core-concepts/ai-automations/auto-replies)).

1. Sign up at quo.com, pick a local number, or port your existing business number in. Publish this number on Google Business Profile, your website and your Facebook page.
2. In the web app open **Settings**, then **Phone Numbers** under Workspace, and click your number.
3. Set **Business hours** for the number so "during hours" and "after hours" mean something.
4. Scroll to **Auto-Replies**.
5. Under the business-hours group, turn on the reply for **missed call without a voicemail** and paste Text A below. Turn on the reply for **missed call with a voicemail** and paste Text B.
6. Under the after-hours group, turn on both missed-call replies and paste Text C.
7. Leave the **incoming message** auto-reply off during business hours (it fires on every first text and annoys regulars). Turn it on after hours with Text D if you want.
8. Record a voicemail greeting that says the same thing: "We're grooming and can't pick up. If your pet is hurt or ill, please hang up and call your vet now. Otherwise, check your texts: we just sent a link to ask for a visit. We confirm after a few safety questions."

### The texts

These run to two segments. Do not shorten them by cutting the vet line or the safety questions. Replace the brackets.

```
Text A (business hours, no voicemail)
Hi, it's [NAME] at [SALON]. Sorry we missed you - hands on a dog right now. Pet hurt or ill? Call a vet now. Ask for a visit: [LINK]. We confirm after a few safety questions. Or reply with your pup's breed and what you need. Reply STOP to opt out.
```

```
Text B (business hours, voicemail left)
Hi, it's [NAME] at [SALON]. Pet hurt or ill? Call a vet now. Got your voicemail and will call back by [TIME, e.g. 5pm]. Ask for a visit: [LINK]. We confirm after a few safety questions, or text us here. Reply STOP to opt out.
```

```
Text C (after hours)
Hi from [SALON]. We're closed until [OPEN TIME]. Pet hurt or ill? Call a vet now, don't wait for us. Ask for a visit: [LINK]. We confirm after a few safety questions. Or text your question and we'll answer first thing. Reply STOP to opt out.
```

```
Text D (after-hours incoming text)
Thanks for texting [SALON]. We're closed and will reply when we open at [OPEN TIME]. Pet hurt or ill? Call a vet now. Ask for a visit: [LINK]. We confirm after a few safety questions.
```

Do not add a discount or promotion. A plain reply to someone who just called you is a response to their inquiry; an offer starts to look like marketing, which needs prior consent. See [../risks-and-compliance/](../risks-and-compliance/). Not legal advice; check your state's rules.

## Level 2 build: Zapier version with client lookup and a log

Use this when you want regulars to get a reply by name rather than the new-caller pitch, and you want a list of every missed call.

Add a tab named `Missed calls` to the `Salon Automation` sheet with headers `Date | From number | Known client | Client name | Pet name | Texted | Outcome`.

In Quo, turn **off** the business-hours missed-call auto-replies from Level 1 and leave the after-hours ones on. The Zap covers open hours only, so nobody gets two texts.

1. In Zapier click **Create**, then **Zap**.
2. **Trigger:** app **Quo**, event **Incoming Call Completed**. Connect your Quo account and pick the phone number. This trigger fires on every inbound call, answered or not; for a missed call the `answeredAt` field is empty ([Zapier Quo page](https://zapier.com/apps/quo/integrations)).
3. **Action:** **Filter by Zapier**. Condition: `Answered At` **Does not exist**. The Zap stops here for answered calls and uses no tasks. Then limit it to your open hours: add **Formatter by Zapier > Date / Time** twice to turn the call time into an hour (`H`) and a weekday (`dddd`) in your time zone, and a second **Filter** that continues only on your open days, from opening hour to closing hour.
4. **Action:** **Google Sheets**, event **Lookup Spreadsheet Row**. Spreadsheet `Salon Automation`, worksheet `Clients`, lookup column `Mobile`, lookup value = the caller's number from step 2. Tick the option to continue if nothing is found. Then add a **Filter**: `Text block` **Does not contain** `STOP`. Call those people back instead.
5. **Action:** **Paths by Zapier**. Path A rule: the lookup's `Client first name` **Exists**. Path B rule: it **Does not exist**.
6. **Path A action:** **Quo**, event **Send a Message**. To = caller's number. Body: `Hi [Client first name], it's [NAME] at [SALON]. Sorry I missed you - mid-groom. Pet hurt or ill? Call a vet now. Or text me here what you need, or ask for a visit at [LINK]. If you book, tell us any health change or bite since last time and we'll confirm. Reply STOP to opt out.` Leave the pet's name out: the lookup returns only the first pet on that number, and it may have died.
7. **Path B action:** **Quo**, **Send a Message** with Text A.
8. **Final action in each path:** **Google Sheets**, **Create Spreadsheet Row** in `Missed calls`, mapping date, number, and names.
9. Click **Publish**.

Tasks per missed call: lookup 1 + text 1 + log 1 = 3. Filter and Paths are free ([Zapier](https://zapier.com/blog/what-is-a-task-in-zapier/)).

**Make version:** Quo's pricing page lists Make as a supported integration; build the same chain as trigger module, filter on the connecting line, Google Sheets "Search Rows", a Router, and a send-message module. Module names were not verified for this file.

**Twilio version:** the Zapier Twilio app has a **New Call** trigger and a **Send SMS** action ([Zapier Twilio page](https://zapier.com/apps/twilio/integrations)), but a Twilio number does not ring your phone until you configure call forwarding in the Twilio Console, and you must complete A2P 10DLC registration yourself. For a non-technical owner Quo is the shorter path.

### Optional AI step: suggested replies, not auto-replies

When a caller texts back "how much for a golden?", an AI can draft the answer for you to send. Do not let it send by itself; price quotes and matting questions are where a wrong answer costs money.

1. New Zap. **Trigger:** **Quo**, **Incoming Message Received**.
2. **Action:** **AI by Zapier**, **Analyze and Return Data**, with this prompt:

```
You draft text-message replies for [SALON], a [salon / mobile / home-based]
dog groomer in [CITY]. Draft ONE reply under 300 characters to the client
message below. Rules:
- Use only these facts: [PASTE: services, price RANGES by size, hours,
  booking link, vaccine requirements, service area].
- Never give an exact price. Give the range and say the final price depends
  on coat condition and is confirmed at drop-off.
- New client or new pet: ask about bites, health problems, age and vaccines,
  and offer no time. Existing client: ask about any change in health, or any bite,
  since last time before offering the link.
- If a pet may be hurt or ill now (collapse, seizure, trouble breathing, cannot
  stand, bleeding), reply only: "NEEDS OWNER - PHONE NOW, SEND TO A VET".
  Same reply for a mat circling a leg, tail, ear or neck, or sores, swelling, a bad
  smell or maggots.
- If the message mentions matting, aggression, a bite, a past injury or illness,
  a complaint, a refund, a pet that has died, a request to stop texts, or anything not
  covered by the facts, reply only: "NEEDS OWNER".
- Warm, plain, no emojis, no exclamation marks.
Client message: [MESSAGE BODY FROM STEP 1]
```

3. **Action:** **Gmail**, **Send Email** to yourself with the client's number, their message and the draft. Copy, edit, send from the Quo app. Turn on phone alerts for these emails and open every "NEEDS OWNER" at once: a hurt or sick pet gets a phone call and is sent to a vet, not a text.

## Test plan

1. Call the Quo number from a phone that is **not** in the `Clients` sheet. Let it ring out, no voicemail. Expect Text A (or Path B text) within about a minute.
2. Call again and leave a voicemail. Expect Text B.
3. Add your own mobile to `Clients` with a fake pet name. Call and hang up. Expect the Path A text with your first name.
4. Answer a call normally. Expect no text and, in Zapier's **Zap history**, a run marked as filtered.
5. Reply STOP to one of the texts and confirm no further automated texts arrive.
6. Call after hours. Expect Text C exactly once, and nothing from the Zap.
7. Tap the booking link in the text on a phone. It should open the booking page, not a login screen.

## Cost per month

| | Level 1 | Level 2 |
|---|---|---|
| Quo Starter | $19.00 | $19.00 |
| Carrier registration | $1.50 | $1.50 |
| Zapier | $0 | $29.99 (shared with other workflows) |
| 40 missed calls x 3 tasks | - | 120 of 750 tasks |
| 40 texts x 1-2 segments at 1 cent | not verified whether native auto-replies are billed per segment | about $0.80 |
| **Total** | **about $20.50** | **about $51** |

## Worked revenue example

Assumptions (unsourced estimates; replace with your own call log): 40 inbound calls a week, 25% missed = 10 missed calls. Half are booking intent = 5. Without a text-back 1 of 5 calls again or leaves a usable voicemail; with it 3 of 5 book or reply.

- Extra bookings: 2 per week, about 8.7 per month.
- Owner-groomer at $75, keeping $70 after supplies and card fee: 8.7 x $70 = about $610/mo in first visits. A salon paying commission keeps about $32 of the $75: about $280/mo.
- Mobile at $115, keeping about $99 after fuel, supplies and card fee: about $860/mo.
- All of this needs open slots. With a full book the workflow only builds a waitlist.
- A new client is worth more than the first visit: about $322 in the first year for a home-based groomer, first visit included, after allowing for those who never return ([baseline](../cost-and-roi/roi-formulas.md)). Do not add it to the line above.

Against about $20-$51 a month, the workflow needs one recovered booking a month to break even, or two in a commission salon.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| No texts send at all | Carrier registration pending or rejected | Check registration status in Quo settings; a rejection costs a $15 resubmission ([Quo support](https://support.quo.com/getting-started/carrier-registration/carrier-registration)) |
| Caller gets two texts | Level 1 auto-reply and Level 2 Zap both on | Turn off the Quo auto-reply for business hours |
| Same caller gets several texts | They rang three times in ten minutes | Accept it, or look up the number in `Missed calls` first and stop if today's date is already there |
| Text sent to a landline | Caller used a landline | Nothing to fix; the voicemail greeting covers them |
| Regular gets the stranger text | Number stored as `(555) 123-4567` in the sheet, but Quo sends `+15551234567` | Reformat the `Mobile` column to `+1` format |
| Robocallers get texts | Spam calls trigger it too | Add a Filter: call duration or ring time above a few seconds, or accept the small cost |
| People still call your personal cell | Old number is on Google, Facebook, the van | Update every listing; set conditional forwarding from the cell to Quo |
| Text arrives 10+ minutes late | Zap was off or errored | See [troubleshooting-and-maintenance.md](troubleshooting-and-maintenance.md) |

## The no-automation manual version

1. Change the voicemail greeting: "You've reached [SALON]. We're grooming and can't pick up. If your pet is hurt or ill, please hang up and call your vet now. Otherwise text this number or ask for a visit at [short URL]. We confirm after a few safety questions."
2. On iPhone, when a call comes in you can tap **Message** and choose a saved reply; edit the saved replies under **Settings > Apps > Phone > Respond with Text**. Android phones have a similar **Quick responses** setting in the Phone app. Save Text A as the first option. Menu wording varies by phone model and OS version.
3. Three times a day (10:30, 1:30, 4:30) open the missed-call list and text every number you have not replied to, voicemails about a hurt or ill pet first: phone those and send them to a vet. Set phone alarms. Your voicemail greeting covers the hours between.
4. Tally missed calls and call-backs on a sticky note for two weeks. That count is your baseline for judging the automated version.

## How a groomer makes money with this

- Start Quo carrier registration today; it is the only step with a waiting period.
- Turn on the Level 1 auto-replies with Text A, B and C the day registration clears. That alone captures most of the value.
- Put the booking link in every text. The caller can act on it at once instead of waiting for you to call back. The text must say "If your pet is hurt or ill, go to a vet now" first, and the form behind the link must ask about bites, health, age and vaccines.
- Log missed calls for a month (Level 2 or sticky note) and compare bookings from those numbers before and after. Keep the workflow only if the numbers show recovered appointments.
- Mobile groomers: add your service-area ZIP codes to the new-caller text so out-of-area callers self-screen and you do not spend drive-time minutes on call-backs.
