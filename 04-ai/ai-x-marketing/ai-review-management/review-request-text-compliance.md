---
title: Review-Request Texts — Consent, 10DLC Registration and Opt-Out
domain: ai
type: ai-review-management
angle: review-request-text-compliance
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, review-request-automation.md, ftc-safe-practices.md, review-gating-audit-of-grooming-software.md, tools-and-vendors.md, worked-90-day-plan.md, ../../risks-and-compliance/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/compliance-checklist.md, ../../risks-and-compliance/cost-of-getting-it-wrong.md, ../../../01-marketing/legal-compliance/tcpa-sms-and-calls.md, ../../../01-marketing/legal-compliance/canada-casl.md, ../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md, ../../../01-marketing/email-sms-marketing/list-building-and-consent.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Review-Request Texts — Consent, 10DLC Registration and Opt-Out

A review request sent by text is still a business text. Three things have to be right: the client agreed to get texts from you, the number you send from is registered with the carriers, and STOP works. This is the short version for review requests only. The full treatment, with the state table and dates, is in [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md); start at [../../risks-and-compliance/](../../risks-and-compliance/_overview.md) for everything else.

Not legal advice. Rules differ by state; check locally.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Consent

**The unsettled question.** Federal texting law (the TCPA) sets a higher consent bar for marketing texts (prior express written consent) than for informational ones such as appointment reminders. No ruling was found that says which category a review request falls in. Vendor compliance guides call it a gray area that depends on wording, and advise treating borderline messages as promotional (vendor guidance found in search results, not verified first-hand; not a legal holding).

**The practical answer.** Do not rely on the gray area. Collect written consent that names this kind of message, then the category does not matter.

Add to the intake form or online booking checkbox (unchecked by default):

```
[ ] I agree to receive text messages from [BUSINESS] at the number above, including appointment reminders, updates about my pet's visit, and follow-up messages such as feedback and review requests. Message frequency varies. Message and data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of service.
```

- Keep the signed or ticked record with a date. Model knowledge: the federal limitation period for TCPA claims is four years, so keep records at least that long.
- Clients who joined before you added this wording: ask them at the next check-in to tick and sign the line above themselves. A spoken yes that staff tick for them is not written consent.
- Keep the review text free of offers. "Leave a review and get $5 off" is a marketing message and also breaks Google's no-incentive rule (see [ftc-safe-practices.md](ftc-safe-practices.md)).
- One request plus at most one reminder, then nothing for six months. Do not re-ask a client who has already reviewed you.

**States.** Several states have their own texting statutes with quiet hours, contact caps or longer opt-out duties (Florida, Oklahoma, Maryland, Texas, Virginia, Oregon and Pennsylvania among them; details and sources in the sibling file above). A safe default everywhere, since a review request is best treated as marketing: send between 10 am and 7 pm in the client's time zone, Monday to Saturday, not on legal holidays. Since a review request goes out within two hours of pickup, hold anything from a late pickup until 10 am on the next sending day.

**Canada.** CASL applies to commercial electronic messages including texts and has its own consent and identification rules; see [../../../01-marketing/legal-compliance/canada-casl.md](../../../01-marketing/legal-compliance/canada-casl.md).

## 2. 10DLC registration

10DLC is the US carriers' registration system for business texts sent by software from an ordinary ten-digit number. It is a carrier requirement, not a statute.

- Twilio's documentation states that anyone sending SMS from a 10DLC number to US recipients through its platform must register, including individuals; registered traffic gets less filtering, and unregistered traffic incurs extra carrier fees ([Twilio A2P 10DLC docs](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc), verified first-hand 2026-12-24). Several vendor guides say carriers have blocked unregistered traffic outright since February 1, 2025 (search results, not verified first-hand).
- Registration has two parts: a brand (who you are) and a campaign (what you send, with sample messages and a description of how clients opt in and out). A sole-proprietor brand, for businesses without an EIN, is limited to one campaign and about 1,000 message segments a day to T-Mobile; a low-volume standard brand needs a tax ID and allows up to five campaigns (same Twilio page, verified). Both limits are far above a grooming shop's review-request volume.
- Fees: Twilio's page does not list amounts. Other providers' published figures are around $4.50 one-time for a brand, about $15 for campaign vetting and $2-$10 a month per campaign (from the sibling file and search results; varies by provider).

**Who does the registering.**

| How you send | Who registers | What you do |
|---|---|---|
| Review request built into grooming software (MoeGo, DaySmart Pet, Groomer.io and others) or a review tool (NiceJob, GatherUp, Podium, Birdeye) | Usually the vendor, sometimes with a form you complete (unsourced generalization; it varies) | Ask: "Is my sending number registered for 10DLC, under whose brand, and does my campaign description cover review requests?" |
| Your own Zapier or Make build through Twilio or a similar provider | You | Register a brand and campaign before the first send; include a review-request sample message. See [../../no-code-workflows/review-request-and-reply.md](../../no-code-workflows/review-request-and-reply.md) |
| Typing each text yourself from your own phone | Not a 10DLC matter in the same way; this is person-to-person texting (model knowledge) | Consent and opt-out still apply. Keep volume human; carriers filter consumer numbers that behave like bulk senders |

If the campaign you registered says "appointment reminders" and you start sending review requests on it, the content no longer matches the registration. Update the campaign description and samples (carrier practice as described by providers; not verified first-hand).

More on deliverability: [../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md](../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md).

## 3. Opt-out

The FCC rewrote its opt-out rules in 2026. As summarized by a law firm ([Faegre Drinker, Oct 2026](https://www.faegredrinker.com/en/insights/publications/2026/10/new-fcc-rule-gives-callers-more-control-over-tcpa-opt-outs-if-they-act), read first-hand 2026-12-24; the FCC order itself was not read):

- The final rule was published October 26, 2026 and took effect in late November 2026 (the article gives both November 25 and 26; the sibling file uses November 25).
- Opt-outs must be honored within a reasonable time, never more than 10 business days. The FCC has proposed cutting that to seven. Aim for instant.
- Seven reply words must work: stop, quit, end, revoke, opt out, cancel, unsubscribe. You only need to print one instruction, such as "Reply STOP to opt out".
- If every text states your opt-out method clearly, you may treat that method as the exclusive one. If a text leaves it out, any reasonable method counts for that message, including a client telling the front desk.
- An opt-out from an informational message type may be treated as covering that type only; an opt-out from a marketing text ends all marketing texts from you.
- One confirmation text is allowed if it only confirms the opt-out and contains no marketing.

For review requests this means:

1. End every review request with "Reply STOP to opt out".
2. Because nobody can say for certain whether a review request is informational or marketing, treat a STOP in reply to one as ending review requests and promotions both, for every pet on that number. Keep sending appointment reminders only if your software tracks them as a separate type; if it has one opt-out flag, stop everything and confirm reminders by phone.
3. Give front-desk staff a way to mark "no texts" the same day a client says so in person.
4. Test it: reply STOP from your own phone to a test request and confirm no further review or marketing texts arrive.
5. A STOP is not a complaint to argue with. Do not text back asking why.

## Compliant review-request text

```
[BUSINESS]: Thanks for bringing [PET NAME] in today, [CLIENT FIRST NAME]. If you have a minute, an honest Google review helps other pet owners find us: [GOOGLE REVIEW LINK]. Anything we should fix? Reply here. Reply STOP to opt out.
```

Checklist against the message: business named; no incentive; no star rating requested; same text to every client; public link present; opt-out stated; sent 10 am-7 pm Mon-Sat; client has a consent record.

## What an AI assistant can and cannot do here

- Can: draft the consent wording for your form from the template above, rewrite your review text in your voice, and check a batch of message templates against the checklist.
- Cannot: tell you whether your state treats the message as a solicitation, or register your number. An assistant's summary of texting law may be out of date, since the FCC rules changed in November 2026; verify dates against the sibling compliance file or counsel.

```
Check each of these text message templates for a pet grooming business against this list and tell me which items each one fails: (1) names the business, (2) contains no discount, gift or reward, (3) does not ask for a particular star rating or wording, (4) includes a public review link, (5) ends with "Reply STOP to opt out", (6) under 320 characters. Do not rewrite unless I ask.
Templates:
[PASTE TEMPLATES]
```

## See also in other domains

Non-AI treatment of the same ground: [01-marketing/legal-compliance/tcpa-sms-and-calls.md](../../../01-marketing/legal-compliance/tcpa-sms-and-calls.md); [01-marketing/email-sms-marketing/list-building-and-consent.md](../../../01-marketing/email-sms-marketing/list-building-and-consent.md); [01-marketing/email-sms-marketing/deliverability-and-10dlc.md](../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md).

## How a groomer makes money with this

1. Add the consent line to the intake form today. Text converts at several times the rate of email for review requests (vendor data in [numbers-and-benchmarks.md](numbers-and-benchmarks.md)), so every client without a consent record is a review you can only ask for by email or in person.
2. Ask your software vendor the 10DLC question in writing. Unregistered or mismatched traffic gets filtered silently: you think 100 requests went out and 40 arrived. If your request-to-review rate is under 10%, check delivery before rewriting the message.
3. Put "Reply STOP to opt out" on every request and test it. Statutory damages under the TCPA are $500 to $1,500 per message (model knowledge; see [../../risks-and-compliance/cost-of-getting-it-wrong.md](../../risks-and-compliance/cost-of-getting-it-wrong.md)); the fix is nine words.
4. Keep to one request and one reminder per client every six months. Over-asking drives opt-outs, and a client who opts out of texts is also lost to rebooking reminders, which are worth far more than one review.
