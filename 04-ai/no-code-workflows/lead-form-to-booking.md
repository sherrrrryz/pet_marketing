---
title: Workflow 4 - Website or Facebook lead form to instant reply with a booking link
domain: ai
type: no-code-workflows
angle: lead-form-to-booking
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [setup-and-tools.md, missed-call-text-back.md, new-client-welcome-sequence.md, ../ai-x-marketing/ai-lead-capture-chat-and-dm/website-chat.md, ../ai-x-marketing/ai-paid-ads/meta-advantage-plus.md, ../ai-x-pet-grooming/ai-booking-and-scheduling/smart-online-booking.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md, ../../01-marketing/booking-funnel/funnel-map-and-leak-audit.md, ../../01-marketing/website-conversion-optimization/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 4 - Website or Facebook lead form to instant reply with a booking link

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

Someone fills in "Request a groom" on your website or a Facebook lead ad at 9:40 p.m. Within a couple of minutes they get an email, and a text if they ticked the consent box, with your price range for their dog's size, what to expect, and a link to request a time. You read their answers about bites, health, age and vaccines and confirm each first visit yourself. The lead lands in a sheet, you get an alert, and if they have not booked a day later they get one follow-up. An AI step reads the notes field and holds back the leads you should handle personally (matted, aggressive, giant breed, outside the service area).

Why a fast reply matters is in [../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md](../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md).

## What you need

| Item | Cost (Dec 2026) | Notes |
|---|---|---|
| Google Form (or your site builder's form) | Free | Embed on the website's contact or "new clients" page |
| Facebook lead ad form (optional) | Ad spend only | The Zapier trigger **Facebook Lead Ads > New Lead** needs a paid Zapier plan, Professional or higher ([Zapier Facebook Lead Ads page](https://zapier.com/apps/facebook-lead-ads/integrations)) |
| Zapier Professional | $29.99/mo monthly | Multi-step, Paths, Delay, AI step ([Zapier pricing](https://zapier.com/pricing)) |
| Gmail | Free | Sends the email reply |
| Quo or Twilio | See [setup-and-tools.md](setup-and-tools.md) | Sends the text reply |
| `Leads` tab in `Salon Automation` | Free | |

## Step 1: build the form (20 minutes)

1. Go to forms.google.com, click **Blank form**, title it `Request a groom - [SALON]`.
2. Add these questions. Mark the first nine **Required**.
   - Your first name (Short answer)
   - Mobile number (Short answer)
   - Email (Short answer; click the three dots > **Response validation** > Text > Email)
   - Pet's name (Short answer)
   - Breed or mix (Short answer)
   - Pet's age (Short answer)
   - Has your pet ever bitten, snapped at or growled at anyone? (Multiple choice: No / Yes)
   - Any health problem, injury, medicine or recent surgery? (Multiple choice: No / Yes)
   - Are your pet's vaccines up to date? (Multiple choice: Yes / No / Not sure)
   - Weight (Multiple choice: Under 20 lb / 20-40 lb / 40-70 lb / Over 70 lb)
   - What do you need? (Multiple choice: Full groom / Bath and tidy / Nails only / Not sure)
   - When was the last professional groom? (Multiple choice: Under 8 weeks / 2-6 months / Over 6 months / Never)
   - ZIP code (Short answer; needed for mobile groomers)
   - Anything we should know? (Paragraph)
   - Checkbox question with one option, not required: `Yes, text me about my request and appointment at the number above. Message and data rates may apply. Reply STOP to opt out. Consent is not a condition of purchase.`
3. Open the **Responses** tab, click **Link to Sheets**, choose **Select existing spreadsheet**, pick `Salon Automation`. Rename the new tab `Leads`. Add columns at the far right: `Category | Status | Followed up`.
   At the top of the form write: `If your pet is hurt or ill now, please call your vet. Do not wait for us.`
4. Click **Send** (or **Publish**), copy the link, and click the **<>** embed option to get the code for your website. Paste it into an embed block on the site.

The checkbox wording is a starting point, not legal advice. Consent requirements for texts are covered in [../risks-and-compliance/tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md); some states add rules on timing and frequency, so check locally.

**Facebook version:** in Meta Ads Manager create a campaign with the Leads objective and an instant form with the same questions (long forms lose people, so drop others first, but keep the bite, health, age and vaccine questions). In Zapier use the trigger **Facebook Lead Ads**, **New Lead**. Zapier's page says you need admin access to the Page and must grant Zapier lead access in the Page's settings under **Integrations > Lead Access**. Campaign setup is in [../ai-x-marketing/ai-paid-ads/meta-advantage-plus.md](../ai-x-marketing/ai-paid-ads/meta-advantage-plus.md).

## Step 2: write your fact sheet

The replies are assembled from facts you control. Write them once:

```
Price ranges (final price confirmed at drop-off, depends on coat condition):
Under 20 lb: full groom $[60-75], bath and tidy $[40-50]
20-40 lb: full groom $[70-90], bath and tidy $[45-60]
40-70 lb: full groom $[85-110], bath and tidy $[55-75]
Over 70 lb: full groom from $[110], bath and tidy from $[75]
Nails only: $[18], walk-in [days/hours]
Vaccines required: [rabies; others]
Hours: [HOURS]
Service area ZIPs (mobile): [LIST]
Booking link: [LINK]
Phone: [PHONE]
```

## Step 3: the Zap

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Forms**, **New Form Response**, pick the form ([Zapier Google Forms page](https://zapier.com/apps/google-forms/integrations)). For Facebook: **Facebook Lead Ads**, **New Lead**.
3. **Action:** **AI by Zapier**, **Analyze and Return Data**, standard tier, with this prompt:

```
Classify a new-client request for a pet groomer. Return exactly one word:
STANDARD or OWNER.

Return OWNER if ANY of these is true:
- the bite answer or the health answer is anything but "No"
- the vaccine answer is anything but "Yes"
- the pet is under 6 months or over 10 years old, or the age is blank or unclear
- notes mention matting, tangles, "hasn't been groomed", aggression, biting,
  muzzle, fear, seizures, heart, surgery, senior with health problems,
  any injury, wound, bleeding, limping, pain, illness, medicine, or an eye,
  ear, skin or breathing problem,
  a complaint about another groomer, or a request for a discount
- last professional groom is "Over 6 months" or "Never" AND the breed is a
  doodle, poodle, bichon, shih tzu, or other curly or long coat
- weight is "Over 70 lb"
- ZIP code is not in this list: [SERVICE AREA ZIPS, or "any"]
- the pet is not a dog [or: not a dog or cat]
Otherwise return STANDARD.

Breed: [BREED]   Weight: [WEIGHT]   Service: [SERVICE]
Last groom: [LAST GROOM]   ZIP: [ZIP]   Age: [AGE]
Bites: [BITE ANSWER]   Health: [HEALTH ANSWER]   Vaccines: [VACCINE ANSWER]
Notes: [NOTES]
```

4. **Action:** **Google Sheets**, **Update Spreadsheet Row** in `Leads` (find the row with **Lookup Spreadsheet Row** on the email column first, or skip this step and read the category from the alert email). Set `Category` to the AI output and `Status` to `New`.
5. **Action:** **Paths by Zapier**. Path A rule: AI output **(Text) Contains** `STANDARD`. Path B rule: AI output **(Text) Does not contain** `STANDARD`.

**Path A, standard lead:**

6. **Gmail**, **Send Email**. To = lead's email. Subject: `[Pet name]'s grooming request - [SALON]`. Body:

```
Hi [First name],

Thanks for asking about a groom for [Pet name]. I'm [NAME], the owner.

For a [WEIGHT] dog, a full groom usually runs $[RANGE] and a bath and tidy
$[RANGE]. The exact price depends on coat condition and is confirmed when
I see [Pet name] at drop-off.

Ask for a time here: [BOOKING LINK]. I read your answers and confirm each
first visit myself.

Please bring proof of [VACCINES]. First visits take about [2-3] hours.
If [Pet name] is hurt or unwell, please call your vet now, don't wait for us.
Questions? Reply to this email or text [PHONE].

[NAME]
[SALON]
```

   Set your booking page so new clients' visits wait for your approval. If it cannot do that, replace the link with "Reply with a day that suits you".

   To insert the right range for the weight, either build four Paths (one per weight) or add a **Formatter by Zapier**, **Utilities > Lookup Table** step before the email that maps each weight option to its range text.
7. **Filter by Zapier**: text-consent answer **Exists**.
8. **Quo**, **Send a Message**: `Hi [First name], it's [NAME] at [SALON]. Got your request for [Pet name]. Prices and what to expect are in your email. Ask for a time here: [LINK]. I'll confirm it myself. Reply STOP to opt out.`

**Path B, owner lead:**

6. **Gmail**, **Send Email** to the lead: `Thanks for asking about [Pet name]. I'd like to ask a couple of questions before quoting so I get it right. I'll [text/call] you personally by [TIME WINDOW]. If [Pet name] is hurt or unwell, please call your vet now rather than wait for me. - [NAME], [SALON]`
7. **Gmail**, **Send Email** to yourself, subject `OWNER LEAD: [Pet name], [BREED]`, body = all form answers.

**Back on the main line, for every lead:**

9. In a second Zap (simpler than adding to the paths): **Trigger** **Google Sheets**, **New Spreadsheet Row** in `Leads`. **Action** **Delay by Zapier**, **Delay For** `1` `day`. **Action** **Google Sheets**, **Lookup Spreadsheet Row** by email (re-reads the current status). **Action** **Filter by Zapier**: `Status` **(Text) Exactly matches** `New` and `Category` contains `STANDARD`. **Action** **Gmail**, **Send Email**: `Hi [First name], just checking you got my note about [Pet name]. I have openings on [DAYS]. Ask for a time here and I'll confirm it: [LINK]. If the timing isn't right, no problem. - [NAME], [SALON], [STREET ADDRESS]. Reply "unsubscribe" to stop.` **Action** **Google Sheets**, **Update Spreadsheet Row**: `Followed up` = today.
10. **Publish** both Zaps.

When a lead books, type `Booked` in `Status`; if they say no or ask you to stop, type `Stop`. Either one stops the follow-up. `Booked` also gives you a conversion number for the weekly report. One follow-up is enough; a third message to a stranger reads as pestering.

**Make / n8n:** the same chain works from a Google Forms or Google Sheets trigger, an AI module, a router and Gmail. Make's Free plan checks every 15 minutes at best ([Make pricing](https://www.make.com/en/pricing)), which is slow for this workflow; use a paid tier.

## Test plan

1. Submit the form as a 30 lb beagle, age 4, no bites, no health problem, vaccines up to date, groomed last month, no notes, consent ticked, your own email and mobile. Expect: row in `Leads`, Category STANDARD, the email with the 20-40 lb range, and a text, all within about 5 minutes (Zapier Professional checks polling triggers every 2 minutes per the [pricing page](https://zapier.com/pricing)).
2. Submit as a doodle, never groomed, notes "very matted and nervous". Expect Category OWNER, the holding email, the alert to you, and no price. Repeat as the beagle with the bite answer "Yes", then with vaccines "Not sure". Expect OWNER both times.
3. Submit with consent unticked. Expect the email and no text.
4. Submit with a ZIP outside your area (mobile). Expect OWNER.
5. Temporarily change the Delay to 2 minutes. Submit a standard lead, leave `Status` as New. Expect the follow-up. Submit another, set `Status` to Booked within a minute. Expect no follow-up.
6. Open each email on a phone. Tap the booking link. It must open the booking page with no login wall.
7. Send yourself the email at a Gmail and a non-Gmail address and check it does not land in spam.

## Cost per month

20 leads a month:

| Item | Tasks |
|---|---|
| AI classify 1 + row update 2 + email 1 + text 1 | about 5 per lead |
| Follow-up Zap: lookup 1 + email 1 + update 1 (only when it sends) | about 3 for half the leads |
| **Total** | **about 130 tasks**, within the 750-task plan |

Texts: 20 x 2 segments x 1 cent = $0.40 through Quo.

## Worked revenue example

Assumptions (unsourced estimates): 20 form leads a month. Replying the next morning converts 6 (30%). Replying in minutes with a price range and link converts 10 (50%), and the follow-up adds 1.

- Extra new clients: 5 a month.
- First visits, kept after supplies, fuel, card fee and any commission: 5 x $70 = $350 (owner-groomer at $75), 5 x $32 = $160 (commission salon) or 5 x $99 = $495 (mobile at $115). Open slots needed.
- If 60% become regulars at 8 visits a year, each month's extra clients are worth 3 x 8 x $70 = $1,680 a year to an owner-groomer, $770 to a commission salon.

The classification step also saves the cost of the wrong auto-reply: one quoted "$70" to a pelted doodle that turns into a $140 dematting job is an argument at the counter and often a bad review.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Reply goes to spam | New sending pattern from a free Gmail address | Keep the email plain text, no images, one link; ask leads on the form's confirmation message to check spam |
| Lead typed the mobile wrong | No validation | Add **Response validation > Regular expression** for 10 digits, and always send the email too |
| AI returns a sentence, not one word | Model ignored the format | The Path rule uses "contains STANDARD", which tolerates extra words; anything else falls to OWNER, the safe side |
| Facebook leads stop arriving | Lead access revoked or Page role changed | Re-grant under **Integrations > Lead Access**; reconnect in Zapier |
| Price ranges out of date | You raised prices and forgot the Zap | Put a reminder in the monthly maintenance list ([troubleshooting-and-maintenance.md](troubleshooting-and-maintenance.md)) |
| Follow-up sent to someone who booked by phone | `Status` not updated | Update `Status` when you add them to the calendar; or lengthen the delay to 2 days |
| Form spam | Bots | In the form's **Settings**, require sign-in only if spam becomes a problem; it reduces real leads |

## The no-automation manual version

1. Build the same Google Form and link it to the sheet.
2. In the form's **Responses** tab, open the three-dot menu and turn on **Get email notifications for new responses**.
3. In Gmail, turn on templates (**Settings > See all settings > Advanced > Templates > Enable**), write the standard reply once and save it (**three dots in the compose window > Templates > Save draft as template**).
4. When a notification arrives, reply from your phone with the template, changing the name and price range. If the answers or notes mention matting, a bite, a health problem or missing vaccines, or the pet is very young or old, call instead of quoting; a hurt or sick pet goes to a vet first. Aim for under 15 minutes during the day; set a rule for yourself to clear overnight leads before the first dog, any hurt or sick pet first.

## How a groomer makes money with this

- Put the form on your website and link it from your Google Business Profile and Instagram bio today, even before the Zap exists. A form with email notifications already beats "call us".
- Write the fact sheet with price ranges. Leads who see a range before booking arrive with fewer surprises and argue less at checkout.
- Let the AI sort, not sell. Its job here is one word; you close the tricky ones personally, which is where a groomer wins a long-term client.
- Mark `Booked` religiously for one month, then compare conversion against your old habit. If instant reply does not raise it, your prices or availability are the bottleneck, not speed.
- Mobile groomers: keep the ZIP list current so out-of-area leads never receive a booking link you cannot honor.
