---
title: Workflow 2 - Review request after checkout, and AI-drafted review replies you approve
domain: ai
type: no-code-workflows
angle: review-request-and-reply
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [setup-and-tools.md, new-client-welcome-sequence.md, grooming-software-integration-access.md, ../ai-x-marketing/ai-review-management/review-request-automation.md, ../ai-x-marketing/ai-review-management/response-prompts-by-scenario.md, ../ai-x-marketing/ai-review-management/negative-review-handling.md, ../risks-and-compliance/ftc-reviews-and-endorsements.md, ../../01-marketing/reviews-reputation/fundamentals.md, ../../01-marketing/reviews-reputation/benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 2 - Review request after checkout, and AI-drafted review replies you approve

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

Two linked automations:

- **2A, the ask.** About two hours after a pet is checked out, the client gets one text with your Google review link. Each client is asked once, not after every visit.
- **2B, the reply.** When a new Google review arrives, an AI drafts a reply in your voice. You approve or edit it, and only then is it posted.

Timing, wording tests and platform choice are covered in [../ai-x-marketing/ai-review-management/review-request-automation.md](../ai-x-marketing/ai-review-management/review-request-automation.md). This file is the build.

## Rules that shape the build

- **Ask every client, not just the happy ones.** Sending the link only to clients you expect to be positive ("review gating") is against Google's review policies, and the FTC's Consumer Reviews and Testimonials Rule bars paying or rewarding people for reviews that must express a particular sentiment ([FTC announcement, Aug 2024](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)). So the Zap has no "only if 5 stars" step and offers no reward for a good review.
- **Never let AI write the review itself**, and never post a reply nobody read.
- **Text only clients with `OK to text` = `YES`.** No ruling settles whether a review request is marketing, so treat it as marketing: consent, STOP line, 10am to 7pm, Monday to Saturday, no legal holidays ([review-request texts](../ai-x-marketing/ai-review-management/review-request-text-compliance.md)).
- Details and penalties: [../risks-and-compliance/ftc-reviews-and-endorsements.md](../risks-and-compliance/ftc-reviews-and-endorsements.md). Not legal advice.

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| Verified Google Business Profile | Free |
| Zapier Professional (multi-step, Filter, Delay) | $29.99/mo monthly ([Zapier pricing](https://zapier.com/pricing)) |
| Quo line with carrier registration, or Twilio | See [setup-and-tools.md](setup-and-tools.md) |
| `Salon Automation` sheet with a `Reviews` tab | Free |
| A checkout signal from your software | See trigger table below |

## Step 0: get the review link (5 minutes)

On a computer, search Google for your business name while signed in to the account that manages the profile. In the profile panel select **Read reviews**, then the **Get more reviews** share icon, then **Copy** ([Google help](https://support.google.com/business/answer/16816815?hl=en)). The same panel shows a QR code you can save for a counter sign; Google says the QR code can currently be generated only on a computer. Copy the link from the panel; do not hand-build one.

## 2A build: the review request

### Pick your trigger

| Your software | Trigger to use | Verified |
|---|---|---|
| Square Appointments / Square POS | **Square**, **New Payment** or **New Invoice** | Listed on [Zapier Square page](https://zapier.com/apps/square/integrations) |
| Acuity Scheduling | **Acuity Scheduling**, **Appointment Start** plus a Delay | Listed on [Zapier Acuity page](https://zapier.com/apps/acuity-scheduling/integrations) |
| Gingr | **Webhooks by Zapier**, **Catch Hook**, fed by Gingr's check-out webhook | Per Gingr support articles; see [grooming-software-integration-access.md](grooming-software-integration-access.md) |
| Software that emails a receipt or "checked out" notice | **Email Parser by Zapier**, **New Email** | Parser listed on [Zapier](https://zapier.com/apps/email-parser/integrations) |
| Anything else (MoeGo, Pawfinity, DaySmart Pet, paper) | **Google Sheets**, **New Spreadsheet Row** in the `Reviews` tab, filled by a 10-second end-of-day paste or a Google Form | Always works |

If your software has a built-in review request (several grooming platforms do), switch it on only if every client gets the same public link whatever they rate; some tools send the link only to high raters, which Google bars. Test it by rating yourself low. If it passes, and it sends only to clients with marketing-text consent, build only 2B.

### Steps (shown with the Google Sheets trigger)

Set up the `Reviews` tab with headers: `Date | Client first name | Mobile | Pet name | Groomer | Asked on | Notes`. Add a column `Review asked` to the `Clients` tab.

**Before pickup:** if a pet was hurt or unwell, or there is a complaint, set `Status` to `Hold` on every row in `Clients` with that mobile, and pause any built-in review request too. Clear it once the matter is settled, then ask in the same words.

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Sheets**, **New Spreadsheet Row**, spreadsheet `Salon Automation`, worksheet `Reviews`.
3. **Action:** **Google Sheets**, **Lookup Spreadsheet Row**, worksheet `Clients`, lookup column `Mobile`, value from step 2.
4. **Action:** **Filter by Zapier**, all of:
   - `OK to text` **(Text) Exactly matches** `YES`
   - `Review asked` **Does not exist**
   - `Text block` **does not contain** `STOP`
   - `Status` **does not contain** `Hold`, `Deceased` or `Do not contact`
   Add a second check on the time: use **Formatter by Zapier > Date / Time** to get the hour and weekday, and continue only if the hour number is 8 to 16 (8:00am to 4:59pm), Monday to Saturday. Turn the Zap off on legal holidays. The text then lands inside marketing hours. A later pickup is skipped, not marked, so that client is asked after the next visit.
5. **Action:** **Google Sheets**, **Update Spreadsheet Row** in `Clients`: set `Review asked` to today's date (use the Zap's built-in date value). Do this before the wait, or an owner who collects two pets gets two texts.
6. **Action:** **Delay by Zapier**, **Delay For**, `2` `hours`. Delay steps use no tasks and are available on paid plans ([Zapier help](https://help.zapier.com/hc/en-us/articles/8496288754829-Add-delays-to-Classic-Zaps)). Then repeat the lookup from step 3 and **Filter**: `OK to text` is still `YES`, `Text block` does not contain `STOP` and `Status` passes the same test, in case the client opted out or reported a problem during the wait. If a complaint or injury stopped the text, clear `Review asked` once it is settled so that client is asked too, in the same words.
7. **Action:** **Quo**, **Send a Message** (or **Twilio**, **Send SMS**). To = `Mobile`. Body:

```
Hi [Client first name], thanks for bringing [Pet name] in. If you have
30 seconds, a Google review helps other pet parents find us: [REVIEW LINK]
If anything wasn't right, please call us at [PHONE]. Thank you either way. - [NAME], [SALON]. Reply STOP to opt out.
```

8. **Publish.**

If you paste a day's checkouts in one go, do it at 10 the next morning and shorten the delay to one minute.

Tasks per checkout: lookup 2 + text 1 + update 1 = 4, and one when the first filter stops the run.

If nobody is at the desk to add rows, make a Google Form called "Checked out" with three questions (client mobile, client first name, pet name), save it to the tablet's home screen, and the groomer taps it at pickup. A form always writes to its own new tab: choose **Responses > Link to Sheets**, pick `Salon Automation`, rename the new tab `Checked out`, and use that tab as the trigger instead of `Reviews`.

### Should the text itself be AI-written?

No. A fixed message is easy to test and cannot say something wrong. Use AI offline to produce variants to test; prompts are in [../ai-x-marketing/ai-review-management/review-request-automation.md](../ai-x-marketing/ai-review-management/review-request-automation.md).

## 2B build: AI-drafted reply with approval

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Business Profile**, **New Review**. Connect the Google account that manages the profile and pick the location. Zapier's page lists two triggers (**New Review**, **Updated Review**) and two actions (**Create Reply**, **Create Post**) for this app ([Zapier GBP page](https://zapier.com/apps/google-my-business/integrations)).
3. **Action:** **AI by Zapier**, **Analyze and Return Data**. Choose the standard model tier. Prompt:

```
You write public replies to Google reviews for [SALON], a [salon / mobile /
home-based] pet groomer in [CITY]. Voice: [3 ADJECTIVES, e.g. warm, plain,
a little funny]. Owner's name: [NAME].

Write ONE reply to the review below.
Rules:
- 2 to 4 sentences. No emojis unless the reviewer used one. No hashtags.
- Mention the pet's name only if the reviewer did.
- Thank them for one specific thing they said. Do not repeat the same
  opening used in other replies ("Thank you so much for...").
- Never mention health, behavior, matting, pricing, or anything about the
  visit that the reviewer did not write themselves.
- Do not offer discounts or ask for anything.
- If the rating is 3 stars or lower, or the text mentions injury, illness,
  a bite, a cut, a refund, or a legal threat: write a 2-sentence reply that
  thanks them, says you take it seriously, and invites them to call
  [PHONE]. Then on a new line write: FLAG FOR OWNER. If a pet may be hurt or
  ill, write instead: FLAG FOR OWNER - PHONE THIS CLIENT NOW, SEND TO A VET.

Star rating: [RATING FROM STEP 2]
Reviewer name: [REVIEWER NAME FROM STEP 2]
Review text: [COMMENT FROM STEP 2]
```

4. **Action:** **Human in the Loop by Zapier**, **Request Approval**. Put the star rating, review text and the AI draft in the request, and send it to your own email. The step pauses the Zap until you approve, and lets the reviewer change the data before it continues ([Zapier Human in the Loop page](https://zapier.com/apps/human-in-the-loop/integrations)). Which plans include this app was not verified; if it is not available on your account, use the fallback below.
5. **Filter by Zapier**: the approved text does not contain `FLAG FOR OWNER`, so a flagged draft is never posted. **Action:** **Google Business Profile**, **Create Reply**. Review = the review from step 2. Reply text = the approved text from step 4.
6. **Publish.**

Tasks per review: AI 1 + approval 1 + reply 1 = 3 ([Zapier on task counting](https://zapier.com/blog/what-is-a-task-in-zapier/)).

**Fallback without Human in the Loop:** replace steps 4-5 with **Gmail**, **Send Email** to yourself, subject `New [RATING]-star review from [REVIEWER]`, body = review text + draft. Open Google, paste the draft into the reply box, edit, post. This takes about a minute per review and removes any chance of an unapproved post.

**Low-star reviews:** add **Paths by Zapier** after step 3. Path "3 stars or lower": email only, marked urgent, never the Create Reply action. Handle those by phone first; see [../ai-x-marketing/ai-review-management/negative-review-handling.md](../ai-x-marketing/ai-review-management/negative-review-handling.md).

**Make / n8n:** both can build 2A from a Google Sheets trigger and an SMS module. A Google Business Profile review trigger in Make or n8n was not verified for this file.

## Test plan

1. Add a `Reviews` row with your own mobile; set `OK to text` = YES in `Clients`. For the test, temporarily set the Delay to 1 minute. Expect one text. Tap the link: it must open the star-rating box for your business.
2. Add the same row again. Expect no text (filter: already asked). Check **Zap history** shows "Filtered".
3. Blank your `OK to text`, clear `Review asked`, add a row. Expect no text.
4. Reply STOP to the test text and confirm nothing further arrives.
5. For 2B, wait for the next real client review. Never ask a friend who is not a client to post one: that is a fake review. Expect the approval email within about 15 minutes. Edit one word and approve. Confirm the edited text appears under the review on Google.
6. Paste a harsh sample review into the AI step's test field. Expect a short reply and the line FLAG FOR OWNER.
7. Restore the Delay to 2 hours.

## Cost per month

Month one: 120 checkouts, 100 of them clients with text consent who have not been asked, 10 new reviews.

| Item | Tasks | Dollars |
|---|---|---|
| 2A: 100 sends x 4 tasks; 20 filtered runs x 1 task (the lookup runs before the filter) | 420 | within plan |
| 2B: 10 reviews x 3 tasks | 30 | within plan |
| 100 texts x 2 segments at 1 cent (Quo via Zapier) | - | $2.00 |
| Zapier Professional | - | $29.99 (shared) |

After month one most regulars have been asked, so volume drops to new clients only.

## Worked revenue example

Assumptions (unsourced estimates): a shop with 45 Google reviews gets 1-2 new reviews a month from occasional verbal asks. With a text to every consenting client once, 10% leave a review.

- Month one: 100 asks x 10% = 10 reviews. Months after: about 15 new clients x 10% = 1-2 extra on top of the baseline.
- In three months the profile goes from 45 to roughly 60+ reviews, with recent dates and replies on every one.
- If the stronger profile produces 3 additional new-client bookings a month at $75, that is $225/mo in first-visit sales, about $210 kept by an owner-groomer or $97 by a commission salon; at a 6-week cadence and 60% retention, roughly 16 follow-on visits a year from each month's new clients, about $1,120 or $510 kept.

How review count and recency affect local ranking and conversion: [../../01-marketing/reviews-reputation/benchmarks.md](../../01-marketing/reviews-reputation/benchmarks.md).

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Regulars asked every visit | `Review asked` not being written back | Check step 5 maps the right row; test twice |
| Text goes out while the dog is still on the table | Row added at check-in, not check-out | Trigger on payment or pickup, or lengthen the Delay |
| Link opens Maps, not the review box | Wrong link copied | Re-copy from **Get more reviews** |
| AI reply mentions something private ("glad the ear infection cleared up") | The model inferred from review text | The prompt bans it; you still read every draft |
| Replies all sound the same | Fixed prompt, no variety | Add "vary the first sentence" and rotate two prompts monthly |
| New Review trigger stops firing | Google connection expired | Reconnect in Zapier **App connections**; see [troubleshooting-and-maintenance.md](troubleshooting-and-maintenance.md) |
| Two staff ask the same client | Counter QR code plus text | Fine; one extra ask at the counter is not a problem, repeated texts are |

## The no-automation manual version

1. Save the review link as a text shortcut on your phone (iPhone: **Settings > General > Keyboard > Text Replacement**, shortcut `rvw`).
2. At the end of each day, open today's appointments and text each not-yet-asked client who has marketing-text consent and has not opted out the message above, happy or not. If a pet was hurt or a complaint is open, settle that first, then ask in the same words. Send before 7pm, Monday to Saturday, not on legal holidays. Put a tick in the client's notes.
3. Print the QR code from the Google panel and tape it at the counter and in the van.
4. Every Friday, open the Google Maps app or search your business name, read new reviews, and reply. Paste the review into ChatGPT, Claude or Gemini with the prompt from 2B and edit the result.

Ten minutes a day, fifteen on Friday. Do this for two weeks before automating so you know what a good message and a good reply look like.

## How a groomer makes money with this

- Copy your review link today and send it by hand to the last 20 clients who have marketing-text consent and have not opted out, happy or not. Skip open injuries or complaints until they are settled, and pets that have died. Send 10am-7pm, Monday to Saturday, not on legal holidays. That produces reviews this week and tells you your real response rate.
- Build 2A with the Google Sheets trigger first; swap in a software trigger later if yours supports one.
- Reply to every review within 48 hours using 2B. A profile with owner replies reads as an active business to people comparing three groomers.
- Never filter by expected sentiment and never reward positive reviews. One platform penalty or FTC complaint costs more than the reviews were worth.
- Count reviews on the first of each month in the `Weekly numbers` tab so the weekly report ([weekly-report.md](weekly-report.md)) shows the trend.
