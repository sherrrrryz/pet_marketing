---
title: Integration recipes — call forwarding by carrier, call summaries to a Google Sheet, booking-link texts, and paths into grooming software
domain: ai
type: ai-receptionist-and-phone
angle: integration-recipes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, setup-playbook.md, fundamentals.md, vendor-comparison.md, measuring-recovered-revenue.md, voice-vs-text-back.md, vendor-trial-scorecard.md, ../grooming-software-ai-features/vendor-by-vendor-feature-matrix.md, ../grooming-software-ai-features/switching-and-data-export.md, ../../no-code-workflows/setup-and-tools.md, ../../no-code-workflows/missed-call-text-back.md, ../../no-code-workflows/lead-form-to-booking.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md, ../../../03-pet-marketing/inquiry-and-phone-conversion/new-client-intake.md, ../../../06-skills/pet-specific/moego--open-api-and-ai.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Integration recipes

[setup-playbook.md](setup-playbook.md) gives the order of work. This file gives the exact steps for the four connections that usually stall a setup: getting unanswered calls to the agent, getting call summaries into a lead log, texting the booking link, and getting data into your booking software. Menu names and codes were checked in December 2026; where a source could not be opened first-hand it says so.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Recipe 1: forward only unanswered calls to the agent

You want "conditional" forwarding: your phone rings first, and the call goes to the agent's number only if nobody picks up or the line is busy. Have the agent's 10-digit number ready.

### Cell phone carriers

| Carrier | Turn on no-answer forwarding | Turn off | Notes and source |
|---|---|---|---|
| Verizon (mobile) | Dial `*71` plus the 10-digit agent number, press call, wait for the beeps | `*73` | `*72` forwards every call, which you do not want. No monthly fee on most plans; forwarded calls are billed as if you answered them. The page does not state ring time ([Verizon support](https://www.verizon.com/support/how-to-use-call-forwarding), read 24 Dec 2026) |
| T-Mobile (and Metro) | No answer: `**61*1` + number + `#`. Busy: `**67*1` + number + `#`. Unreachable or off: `**62*1` + number + `#`. Press call after each | `##61#`, `##67#`, `##62#`, or `##004#` to reset all | Codes as listed on T-Mobile's self-service short-code page per search results; the page itself refused automated access on 24 Dec 2026 ([T-Mobile](https://www.t-mobile.com/support/plans-features/self-service-short-codes/)). Set the three conditions one at a time and check each with `*#61#`, `*#67#`, `*#62#` |
| AT&T (mobile) | Not found on AT&T's own support pages. The same GSM codes as T-Mobile (`**61*`, `**67*`, `**62*`) commonly work (model knowledge, not verified) | `##004#` (not verified) | Call 611 and ask for "conditional call forwarding, no answer and busy, to this number" if the codes fail |
| AT&T business or home landline | No answer: `*92` + number + `#`. Busy: `*90` + number + `#` | `*93#`, `*91#` | From AT&T support articles per search results ([AT&T](https://www.att.com/support/smallbusiness/article/smb-local-long-distance/KM1181691/)); varies by line type |
| Other landline or cable phone | Ask for "call forward no answer and busy" | Provider | Some charge a few dollars a month (unsourced estimate) |

Three things that catch people out:

- **Ring time.** On GSM carriers you can usually set the delay with `**61*1` + number + `**` + seconds + `#`, in 5-second steps from 5 to 30 (model knowledge; test it). Aim for 15-20 seconds, about four rings. Verizon's delay is fixed by the network.
- **Voicemail.** Conditional forwarding replaces your carrier voicemail as the destination. That is the point, but tell staff the old voicemail box is now dead.
- **The iPhone and Android call-forwarding switch** in phone settings forwards every call, not just missed ones (model knowledge). Use the codes instead.

Test from a second phone: let it ring out, call while the line is busy, and call with the phone switched off. All three should reach the agent.

### Quo (formerly OpenPhone)

Verified on Quo's help page, 24 Dec 2026 ([Quo call forwarding](https://support.quo.com/core-concepts/administration/call-flows/call-forwarding.md)).

1. Open the phone number's **call flow builder**.
2. Keep **Incoming call**, then a **Ring users** step for your team.
3. Add a **Forward call** step after **Ring users** as the fallback and enter the agent's number.
4. For after-hours only: drag a **Business hours** step after **Incoming call**, put **Ring users** on the open-hours branch and **Forward call** on the closed branch.
5. Click **Enable this call flow** and check the **Live** indicator.

Limits: US and Canadian destinations only; the caller's own number is passed through; a forwarded call cannot be recorded or transcribed by Quo and will not fall back to Quo voicemail. If you use Quo's own agent, Sona, there is nothing to forward: add Sona as a step in the same builder.

### RingCentral

Per RingCentral's support pages as summarised in search results, not opened first-hand; menu names not verified against the current app ([RingCentral call handling](https://support.ringcentral.com/article-v2/Setting-up-how-incoming-calls-are-handled.html?brand=RingCentral&product=MVP&language=en_US)):

1. In the RingCentral app, click your profile picture, then **Incoming call rules** (shown as **Call rules** in some versions).
2. On the **Work hours** tab, set what happens to a missed call to **Forward to external number** and enter the agent's number.
3. Use the pencil icon to set a separate **After hours** rule that sends calls straight to the agent.
4. For a company main number, an admin changes this under the phone system's call-handling settings; the rule affects every inbound call to that number.

### Google Voice

Google Voice is the awkward one.

- A personal Google Voice number forwards only to **linked numbers**, up to six, and each must be verified ([Google Voice help](https://support.google.com/voice/answer/165221), per search results). Many AI agent numbers cannot complete the verification call.
- Voice-agent vendors' own guides note that Google does not support forwarding to an automated system ([Vapi docs](https://docs.vapi.ai/phone-systems/google-voice), per search results).
- Google Workspace Voice can use a ring group that passes unanswered calls on after about 30 seconds ([ElevenLabs guide](https://elevenlabs.io/docs/reception-ai/integrations/google-voice), per search results).

Practical choices: (a) port the Google Voice number to a phone app with a built-in agent or proper call flows; (b) keep Google Voice ringing your cell, and set the conditional forward on the cell carrier instead, with Google Voice voicemail switched off so the cell's forward wins; (c) accept a text-back rather than a voice agent. Test (b) carefully; behaviour varies by carrier.

### MoeGo number

MoeGo documents forwarding a MoeGo number under Settings > Business > MoeGo Phone Number ([MoeGo blog](https://www.moego.pet/blog/voicemail-auto-reply-pet-service-businesses), Aug 2025). Whether it can forward only unanswered calls to an outside agent is not verified; ask support.

## Recipe 2: call summaries into a Google Sheet lead log

Goal: every AI-answered call becomes one row, so the review in [measuring-recovered-revenue.md](measuring-recovered-revenue.md) takes ten minutes.

**Sheet columns (row 1):**

```
Date | Time | Caller phone | Caller name | New or existing | Pet name | Breed |
Weight | Coat or matting | Request | Outcome (link sent / booked / message /
transfer) | Tag | Source (ad, LSA, GBP, unknown) | Booked? (Y/N) |
First ticket $ | Followed up by | Notes | Recording link
```

**Path A, Zapier app (easiest).** Rosie lists Zapier on every plan, My AI Front Desk includes Zapier on its $99 plan, and Goodcall links a Zapier connector (vendor pricing pages, read 24 Dec 2026).

1. In Zapier, create a Zap. Trigger: your agent's app, event "New call" or "Call completed" (the name varies).
2. Action: **Google Sheets > Create Spreadsheet Row**. Pick the sheet and map caller number, summary and recording link.
3. Optional middle step: an AI step that splits the summary into columns. Prompt:

```
From this call summary, return JSON with: caller_name, new_or_existing,
pet_name, breed, weight_lb, coat_condition, request, outcome, urgency_tag.
In urgency_tag write URGENT for any hurt or ill pet, and BITE for any bite.
Use "unknown" where the summary does not say. Do not guess.
Summary: [CALL SUMMARY]
```

Send only the summary text to the AI step, without the phone number or address, and use an AI account with training on your data switched off.

4. Send three test calls and check three rows appear.

**Path B, webhook.** If the agent offers webhooks but no Zapier app: trigger **Webhooks by Zapier > Catch Hook**, copy the URL Zapier gives you into the agent's webhook setting, place a test call, then map fields to **Create Spreadsheet Row**.

**Path C, email only.** Most agents can email summaries. Create a Gmail filter that labels them "AI calls", then either use Zapier's Gmail trigger (new email matching label) into the same Sheets action, or paste rows by hand once a day. At 45 calls a month, by hand is five minutes a day and costs nothing.

Whichever path you use, the sheet is a log, not an alarm. Keep the agent's instant text or call to your phone switched on for anything tagged URGENT, VET FIRST, REVIEW FIRST, BEHAVIOUR or HEALTH.

Zapier plan limits and prices were not checked for this file; see [../../no-code-workflows/setup-and-tools.md](../../no-code-workflows/setup-and-tools.md).

Privacy: the sheet holds client phone numbers. Share it by named account only, not "anyone with the link".

## Recipe 3: text the booking link during the call

This is the Level 2 pattern from [fundamentals.md](fundamentals.md), and the one most groomers should run.

1. **Get the right link.** Use the new-client booking or intake URL from your software, not the homepage. If your software has separate links for new and existing clients, save both.
2. **Find the texting setting in the agent.** Rosie texts appointment links on every plan including $49 ([Rosie pricing](https://heyrosie.com/pricing)); My AI Front Desk includes 400 SMS a month on its plan ([pricing](https://www.myaifrontdesk.com/pricing)); Dialzara's SMS agent is free with a voice plan at $0.05 per AI message ([pricing](https://dialzara.com/pricing/)). All read 24 Dec 2026.
3. **Write the trigger rule** in the agent's instructions:

```
If the pet is hurt or ill now, say "Please call your vet now" and send no link.
New client or new pet: first ask about bites, health problems, age and vaccines. If there
is a bite, a health problem or missing vaccines, send no link; say [OWNER NAME] will call.
Existing client: first ask "any change in health, or any bite, since last visit?" If yes,
send no link; say [OWNER NAME] will call.
Otherwise, when a caller wants to book, say: "I'll text you our booking link right now
so you can pick a time that suits you." Send the NEW CLIENT link if they have
not been here before, otherwise the EXISTING CLIENT link. Confirm the mobile
number by reading it back before sending. Then ask: "Did that come through?"
Tell new clients the booking is a request until [OWNER NAME] confirms it.
```

4. **Write the text.** Under 160 characters, business name first:

```
[BUSINESS NAME]: thanks for calling! Book [PET NAME]'s groom here: [LINK]
Questions? Reply to this text.
```

5. **Register for texting.** Business texts from a 10-digit number need 10DLC registration, usually filed by the vendor; unregistered messages get filtered. See [voice-vs-text-back.md](voice-vs-text-back.md) and [deliverability-and-10dlc.md](../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md).
6. **Test on two carriers** (for example one Verizon and one T-Mobile phone) and tap the link on each.
7. **Chase unfinished bookings.** Each morning, filter the lead log for "link sent" with "Booked? = N" and send one personal follow-up text, only to callers who asked for the link and have not replied STOP, with your business name, no offer, and between 10 am and 7 pm Monday to Saturday. This single habit is where much of the recovered revenue comes from (unsourced estimate).

A link the caller asked for is a reply to their inquiry. Do not add their number to a marketing list without the opt-in described in [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## Recipe 4: paths into MoeGo, Gingr, Square and Vagaro

What exists as of 24 Dec 2026:

| Software | Zapier app | API or webhooks | Realistic path for an owner |
|---|---|---|---|
| MoeGo | None found. The Zapier app page for MoeGo returned "not found" | Public REST API covering appointments, online booking, customers, pets and leads, plus signed webhooks such as APPOINTMENT_CREATED. API keys are requested through your Customer Success Manager; plan requirement and fee not stated ([MoeGo API docs](https://moegolibrary.github.io/moegoapis), read 24 Dec 2026) | Text the MoeGo online-booking link (Recipe 3). Direct booking needs a vendor or developer with an API key on your account |
| Gingr | No public Zapier app confirmed. Gingr's help center documents sending **webhooks out** to Zapier's Catch Hook: Admin > Custom Configurations, enter the Webhook URL and a signature key ([Gingr help](https://support.gingrapp.com/hc/en-us/articles/25660732990477), per search results; page refused automated access) | A REST API with per-user keys is reported by a third party ([Supergood](https://supergood.ai/api-report-card/gingr), not verified) | Use webhooks to push new reservations out to your sheet. Getting bookings **in** needs a vendor integration (FetchDesk claims one) or the booking link |
| Square Appointments | **Yes.** Triggers include New Appointment and New Customer. Actions include Create Customer, Update Customer and Create Appointment; searches include Find Customer and Find Service. No action to move or cancel an appointment ([Zapier Square page](https://zapier.com/apps/square/integrations), read 24 Dec 2026) | Square's own APIs | Zap: agent call > Find Customer by phone (create if none) > add the call summary as a note. Let the client pick the time through the Square booking link |
| Vagaro | None found; a community-built app exists on Make, unsupported by Make | APIs and webhooks released Sep 23, 2024, switched on by contacting Vagaro's Enterprise Sales team ([Vagaro](https://www.vagaro.com/pro/updates/webhooks), read 24 Dec 2026). A third-party guide reports a $10/month fee, not verified | Text the Vagaro booking link, or let Vera Receptionist handle the follow-up text conversation |

**Why "Create Appointment" in Square is still not a safe default.** It needs the location, team member, service variation and start time, and it does not check breed, weight or matting. Use it only for existing clients and fixed-length services such as a nail trim, and only after ten clean test bookings. For full grooms, create the customer and send the link.

**When a vendor says "we integrate with MoeGo or Gingr."** Ask three questions: is the API access on my account approved by the software company, who pays if the sync is "quoted separately" (AgentZap's wording), and what happens to a call when the API is down. Then make them create, move and cancel a test appointment on a screen share.

## Go-live test for all four recipes

```
[ ] Ring-out, busy and phone-off calls all reach the agent
[ ] Staff can still answer normally within four rings
[ ] A test call about a hurt dog gets "call your vet now", no link, and an instant alert to you
[ ] A test call creates one row in the sheet within 2 minutes
[ ] The booking-link text arrives on two carriers and the link opens
[ ] The summary shows the caller's real number, not your forwarding number
[ ] A test customer appears in the booking software (if using Square Zap)
[ ] You know the code to switch forwarding off in 10 seconds
```

What MoeGo's own interface allows is covered in [MoeGo open API and AI](../../../06-skills/pet-specific/moego--open-api-and-ai.md).

## How a groomer makes money with this

1. Set conditional forwarding with the carrier code as soon as the agent has passed its test calls, including the emergency one, and its greeting says it is an AI and the call is recorded. Forwarding is usually free, reversible in ten seconds, and it is the step that makes every other part of the setup earn money.
2. Start the lead log on day one, by hand if needed. Without it you cannot tell a $99 agent that recovers four clients from one that recovers none.
3. Send the booking link during the call, after the safety questions in Recipe 3, and send one follow-up to each "link sent, not booked" caller, as in Recipe 3, step 7. At a $293 expected first-year value per new client, two extra completions a month is about $590 of revenue, $250 of it kept by a commission salon.
4. Do not pay for a direct-booking integration until the booking link stops being enough. For most single-location groomers it never does.
5. Square users: add the customer-creation Zap so every caller exists in your client list before they book.
