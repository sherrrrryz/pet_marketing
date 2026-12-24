---
title: Review Request Automation — Setup, Timing and Wording
domain: ai
type: ai-review-management
angle: review-request-automation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, tools-and-vendors.md, ftc-safe-practices.md, platform-ai-features.md, numbers-and-benchmarks.md, by-business-type.md, ../../no-code-workflows/review-request-and-reply.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../ai-crm-and-marketing-automation/_overview.md, ../../../01-marketing/email-sms-marketing/, ../../../01-marketing/reviews-reputation/review-request-system.md, ../../../03-pet-marketing/reviews-and-reputation/review-request-system.md, ../../../03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md, ../../../01-marketing/legal-compliance/tcpa-sms-and-calls.md, ../../../01-marketing/email-sms-marketing/list-building-and-consent.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Review Request Automation — Setup, Timing and Wording

The whole job: within a couple of hours of every completed groom, each client who agreed to texts gets one short text (email or card for the rest) with a direct link to your Google review form, and one reminder a few days later if they did nothing. No one on staff has to remember.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1 — Get the link (5 minutes, free)

1. On a computer, sign in to the Google account that manages your Business Profile and search your business name.
2. Click **Read reviews**, then **Get more reviews** (older screens say **Ask for reviews**).
3. Click **Copy** for the link. Right-click the QR code and choose **Save image as...** to download it. Google notes the QR code can only be generated in a computer browser ([Google Business Profile Help](https://support.google.com/business/answer/16816815?hl=en), checked Dec 2026).
4. Paste the link into a note on your phone. Test it in a private browser window: it should open the star-rating box directly.

Print the QR code on a counter card, on the report card that goes home with the dog, and on a sticker inside the van door for mobile.

## Step 2 — Pick the sending method

| Method | Cost | Best for |
|---|---|---|
| Built into your grooming software (MoeGo Review Booster, DaySmart Pet Reputation Management, others) | Often a higher tier or an add-on (MoeGo: Ultimate plan; DaySmart Pet: Deluxe Growth and up, or $49/month add-on; Groomer.io: $9.99/month add-on), see [tools-and-vendors.md](tools-and-vendors.md) | Almost everyone. Trigger is the checkout event, so nothing is missed |
| Dedicated review tool (NiceJob, GatherUp, Grade.us) | Roughly $95-$135/month, see [tools-and-vendors.md](tools-and-vendors.md) | Shops whose software has no review feature, or that want multi-site monitoring and AI replies in one inbox |
| No-code build (booking software -> Zapier / Make -> SMS tool) | $20-$50/month in automation and SMS fees (unsourced estimate) | Owners comfortable with Zapier; see [../../no-code-workflows/review-request-and-reply.md](../../no-code-workflows/review-request-and-reply.md) |
| Manual saved reply on your phone | Free | Solo groomers under about 6 dogs a day |

MoeGo's help center describes Review Booster as a toggle that automatically sends a customizable first message after the service is finished, or a manual send from the appointment detail page ([MoeGo Help](https://help.moego.pet/en/articles/11369533-moego-marketing-review-booster)). DaySmart Pet's product page says it sends an automated text or email after the appointment ([DaySmart Pet](https://www.daysmart.com/pet/dog-grooming-software/)); its help article sets the default send at one month after the visit unless you change the Interval setting, which is far too late, so change it ([DaySmart Pet Help](https://help.daysmartpet.com/en/articles/13215786-reputation-management-cloud), verified first-hand 2026-12-24). MoeGo's auto-send options are immediately, 30 minutes, 1 hour or 2 hours after checkout, and the client must reply with a rating within 24 hours for the follow-up to fire (verified first-hand 2026-12-24).

**Check one setting before you switch any of these on.** Both tools ask for a star rating first and send the public review link only to clients who rate high (verified first-hand 2026-12-24 in each vendor's help article: DaySmart Pet prompts 4-5 star raters to post on Google and gives 1-3 star raters no public prompt; MoeGo sends review links at or above a threshold you choose of 5, 4+ or 3+ and a different message to everyone else; Groomer.io's $9.99/month Request Reviews add-on does the same at 4-5 stars). That pattern is called review gating. Google's policy prohibits selectively soliciting positive reviews. None of the three help articles documents a send-to-everyone option, so the safer route is to put your Google link directly in the first message text. Platform-by-platform steps in [review-gating-audit-of-grooming-software.md](review-gating-audit-of-grooming-software.md); legal detail in [ftc-safe-practices.md](ftc-safe-practices.md); texting consent in [review-request-text-compliance.md](review-request-text-compliance.md).

## Step 3 — Timing

There is no independent grooming-specific study. What exists is vendor data pointing the same way: one vendor's analysis of its own sends reports requests within 2 hours converting at about 3.2 times the rate of those sent after 24 hours ([ApexReviewPro](https://apexreviewpro.com/blog/sms-vs-email-review-requests.html), vendor data, not independently verified). The logic fits grooming: the emotional peak is the reunion at pickup and the first hour at home when the dog smells good and the family reacts.

Recommended schedule:

| Situation | Send first request | Why |
|---|---|---|
| Salon pickup before 5:30 pm, Monday to Saturday | 60-90 minutes after checkout | Client is home, has seen the groom in good light |
| Later pickup, or a Sunday or holiday | Next sending day from 10 am, Monday to Saturday | Keep every request between 10 am and 7 pm: Pennsylvania's limit is 7 pm and several states stop at 8 pm ([state table](../../risks-and-compliance/appointment-texts-state-by-state.md)) |
| Mobile groom | 30-60 minutes after you leave | Client was present; the moment fades fast |
| First-time client | Same as above, in the same words as everyone else | New clients are the most likely to write detailed reviews |
| Shave-down, complaint at pickup, injury, or a refused service | Pause it that day. The owner calls first; once the pet is looked after and you have talked, send the same request | An automatic cheerful text after an injury does harm, but you may not drop clients because you expect a bad review; see below |
| Regular who comes every 4-6 weeks | Ask once, then no more than every 6 months | Google allows edits, not multiple reviews; repeated asks annoy |

One reminder, 3 to 5 days later, to people who did not click. Check again just before it goes: no reminder to anyone who has replied STOP, complained or lost the pet. Then stop.

**About unhappy clients:** the legitimate way to reduce bad reviews is to fix the problem before the request fires. If someone is upset at pickup, deal with it there and then (redo, partial refund, call from the owner; after an injury, vet care first and no money promised until your insurer agrees). You are not required to text someone mid-dispute within the hour; a consistent rule such as "requests go out the next morning" gives you time to make the recovery call first. What you cannot do is build a system that asks only the people who said they were happy.

## Step 4 — Wording

Short, personal, pet's name, one link. Do not ask for 5 stars, do not suggest what to write, do not offer anything in return. Google's policy bars asking for specific content in a review, such as a staff member's name ([Google](https://support.google.com/contributionpolicy/answer/7400114?hl=en), read 2026-12-24).

SMS (under 160 characters where possible):

```
Hi [CLIENT FIRST NAME], it's [GROOMER NAME] at [BUSINESS]. Thanks for bringing [PET NAME] in today. If you have a minute, would you share an honest review? [GOOGLE LINK] Reply STOP to opt out
```

Reminder, 3-5 days later:

```
[BUSINESS]: Hi [CLIENT FIRST NAME], one reminder in case you meant to: an honest Google review helps other pet parents find us: [GOOGLE LINK] Thank you! - [GROOMER NAME]. Reply STOP to opt out
```

Email subject and body:

```
Subject: How did [PET NAME]'s groom go?

Hi [CLIENT FIRST NAME],

Thanks for trusting us with [PET NAME] today. We're a small [shop / mobile business] and reviews are how most new clients find us.

If you can spare a minute, please tell others how it went, good or bad: [GOOGLE LINK]

If anything wasn't right, reply to this email or call [PHONE] and I'll sort it out personally.

[OWNER NAME]
[BUSINESS], [MAILING ADDRESS]
Unsubscribe: [LINK]
```

The "if anything wasn't right" line is fine: it offers a second channel without withholding the public one.

### Prompt to generate and test variations

```
You write short, friendly text messages for a pet grooming business.
[PASTE BUSINESS PROFILE]

Write 6 variations of a post-groom review request SMS. Rules:
- Max 160 characters including the placeholder [LINK] and "Reply STOP to opt out"
- Use [CLIENT] and [PET] placeholders
- Ask for an "honest review". Never ask for 5 stars, a positive review, or specific words
- No incentives, discounts or contests
- No emojis in 3 of them, one emoji max in the other 3
- Vary the angle: gratitude, helping other pet parents, small-business, short and plain
- Name the business in every message
Then write one reminder message for day 4, max 160 characters, same rules.
List each with its character count.
```

Run two variations for a month each and keep the one with the higher review-per-request rate.

## Step 5 — Consent and hygiene

- A review request by text goes to a mobile number, so the Telephone Consumer Protection Act and state texting laws apply. Collect written consent to text on your intake form, include opt-out wording, and honor STOP. The details, including state laws such as Florida's and Oklahoma's, are in [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Not legal advice.
- Send from the same number clients already get appointment reminders from. Unknown numbers get ignored.
- Exclude: clients who opted out, clients asked in the last 6 months, deceased pets (flag the profile the day you learn).
- Yelp is different: do not put a Yelp link in any request. Yelp says its software targets solicited reviews ([Yelp blog](https://blog.yelp.com/news/dont-ask-reviews-yelp-not-recommend-solicited-reviews/)). See [platform-ai-features.md](platform-ai-features.md).

## What good looks like

The planning range in this folder is 10-25% of text requests producing a review and 2-8% of emails (figures and caveats in [numbers-and-benchmarks.md](numbers-and-benchmarks.md)). A salon doing 300 grooms a month, asking each unique client once per six months, might send 120 requests a month and should expect 12-30 new reviews in the first months, tapering as regulars are used up and settling at the rate of new clients plus re-asks (unsourced estimate based on those ranges).

## See also in other domains

Non-AI treatment of the same ground: [01-marketing/reviews-reputation/review-request-system.md](../../../01-marketing/reviews-reputation/review-request-system.md); [03-pet-marketing/reviews-and-reputation/review-request-system.md](../../../03-pet-marketing/reviews-and-reputation/review-request-system.md); [03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md](../../../03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md); [01-marketing/legal-compliance/tcpa-sms-and-calls.md](../../../01-marketing/legal-compliance/tcpa-sms-and-calls.md); [01-marketing/email-sms-marketing/list-building-and-consent.md](../../../01-marketing/email-sms-marketing/list-building-and-consent.md).

## How a groomer makes money with this

1. Put the same public link in front of every client. Turn off or bypass any "rate us first" step, then rate yourself low to test it.
2. Only then turn on the automatic request, for clients who agreed to texts and have not opted out (email or card for the rest). Set the delay to 60-90 minutes after checkout (next sending day for evening pickups) and one reminder at day 4.
3. Add the QR code to the take-home report card and say the same sentence to every client at pickup: "You'll get a text from us later; an honest review really helps." A spoken ask plus a text outperforms either alone (unsourced estimate from field practice).
4. Call any client who left unhappy before the next-morning request goes out. A fixed problem is the only legitimate filter.
5. Review the numbers monthly: requests sent, reviews received, rate. If the rate is under 10% by text, change the wording and the timing before you change the tool.
