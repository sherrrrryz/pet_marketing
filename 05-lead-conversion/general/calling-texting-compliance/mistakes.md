---
title: Calling and Texting Compliance — Mistakes and Failure Modes
domain: lead-conversion
layer: general
type: calling-texting-compliance
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [rule-status-and-change-log.md, email-and-can-spam.md, lead-data-privacy-and-retention.md, by-business-type.md, fundamentals.md, tcpa-and-consent.md, state-laws.md, ten-dlc-and-carrier-rules.md, call-recording-laws.md, consent-language-templates.md, ../text-and-sms-conversion/mistakes.md, ../conversion-automation-and-ai/mistakes.md, ../lead-nurture-and-reactivation/old-lead-reactivation-campaign.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Calling and Texting Compliance — Mistakes and Failure Modes

Not legal advice. Each mistake below lists what goes wrong, what it costs, and the fix. Two opposite errors both lose money: doing too much without consent, and doing too little out of fear.

## Mistakes that create legal or carrier exposure

### 1. Blasting old leads with a promotion and no written consent
An owner exports every phone number from three years of inquiries and sends "We have openings this week, 15% off."
- **Why it is a problem:** automated marketing texts need prior express written consent under [47 CFR 64.1200(a)(2)](https://www.law.cornell.edu/cfr/text/47/64.1200) and under Florida, Oklahoma, Maryland and Washington law ([state-laws.md](state-laws.md)). The inquiry exemption for calls lasts three months and does not cover automated texts.
- **Exposure math:** 400 texts × $500 statutory damages ([47 U.S.C. § 227(b)(3)](https://www.law.cornell.edu/uscode/text/47/227)) = $200,000 theoretical, against perhaps 8 bookings × $85 = $680.
- **Fix:** send only to contacts with a logged marketing opt-in. For the rest, a live call or a hand-typed individual text to leads from the last three months (Washington and Pennsylvania numbers: only if they agreed to follow-up); nothing to older ones except email with an address and unsubscribe link (US only; Canada needs consent).

### 2. Texting from an unregistered number
- **What happens:** carriers block or filter the messages ([ten-dlc-and-carrier-rules.md](ten-dlc-and-carrier-rules.md)). The owner sees "sent" and assumes leads are ignoring them.
- **Fix:** register brand and campaign; send a monthly test to phones on each major carrier.

### 3. Ignoring a stop that is not the word STOP
"Please take me off your list", "wrong number", "not interested".
- **Rule:** unless you have designated and disclosed an exclusive opt-out method under the rule effective 2026-11-25, any reasonable means of revoking counts, and a reply-text designation still requires honoring all seven standard words ([Federal Register](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls)). The deadline is 10 business days at most.
- **Fix:** a person reads replies daily and opts out by hand. "Wrong number" always means remove.

### 4. Texting a number that now belongs to someone else
Mobile numbers are reassigned. Consent belongs to the person, not the number (model knowledge).
- **Fix:** treat any "who is this?" as an opt-out; remove numbers that bounce; for large lists there is an [FCC Reassigned Numbers Database](https://www.fcc.gov/reassigned-numbers-database), which a single salon rarely needs if it prunes stale contacts.

### 5. Putting offers in reminders
"Reminder: Milo's groom is tomorrow at 10. Add a blueberry facial for $10!"
- **Problem:** the message becomes marketing, needs written consent, and an annoyed STOP may now turn off the reminders that protect your show rate.
- **Fix:** reminders carry appointment facts only. Upsells go in the pre-visit message to opted-in clients or happen at drop-off.

### 6. Sending at the wrong hour or in the wrong time zone
Scheduling software set to the salon's time zone texts a client who moved, or fires at 8:45 p.m. in a state with an 8 p.m. cutoff.
- **Fix:** offers and follow-ups 10 a.m.–7 p.m. recipient time, Monday to Saturday, no legal holidays (Pennsylvania bans both days); reminders 9 a.m.–8 p.m.

### 7. Too many attempts in a day
Call, text, call, text within a few hours. Florida, Oklahoma and Maryland cap solicitation calls at three per 24 hours ([Florida § 501.616](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.616.html)).
- **Fix:** two attempts per lead per day at most. A call and its text count as one attempt, and never send more than three calls and texts combined in 24 hours. See [stopping rules](../follow-up-cadences/stopping-rules.md).

### 8. Turning on an AI outbound caller without consent
An AI voice that calls leads back is an "artificial voice" under the TCPA ([Wiley on FCC 24-17](https://www.wiley.law/alert-FCC-Extends-Regulatory-Reach-Over-AI-Announces-TCPA-Restrictions-Cover-AI-Generated-Voices-in-Outbound-Calls)).
- **Fix:** AI answers inbound calls; humans make outbound callbacks unless the lead's form included the prerecorded/AI voice consent line in the [templates](consent-language-templates.md).

### 9. Recording without notice
Covered in [call-recording-laws.md](call-recording-laws.md). The usual gap is outbound callbacks and agency-installed tracking numbers.

### 10. Trusting purchased or shared leads
A lead marketplace says the consumer "consented". The one-to-one consent rule that would have forced seller-specific consent was vacated in 2025 ([Goodwin](https://www.goodwinlaw.com/en/insights/blogs/2025/09/the-fcc-issues-final-rule-formally-eliminating-the-one-to-one-consent-requirement)), so broad multi-seller consent wording is back in circulation, and you are the one who gets sued if it does not hold up.
- **Fix:** do not contact bought or scraped lists. If a person used a marketplace to ask groomers for quotes, get the vendor's record of that request, check the number against the Do Not Call Registry unless they asked for you by name, call by hand promptly, and get your own consent before any automated text.

### 11. No records
When a complaint arrives, the business cannot show when or how the person agreed.
- **Fix:** form tool logs, scanned intake forms, and consent records kept at least 4 years (the federal limitations period, [28 U.S.C. § 1658](https://www.law.cornell.edu/uscode/text/28/1658)) and opt-outs never expired (5 years federal, [64.1200(d)](https://www.law.cornell.edu/cfr/text/47/64.1200); 10 in Virginia).

### 12. Email without an address or unsubscribe link
Sending promotions from a personal Gmail with no footer breaks [CAN-SPAM](email-and-can-spam.md), which allows penalties up to $53,088 per email ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)).
- **Fix:** use an email tool that inserts the footer and handles unsubscribes.

## Mistakes of over-caution that cost bookings

### 13. Not replying by text because "we need consent first"
A person who texts you or asks for a text back has requested the reply. Waiting to mail them a consent form loses the booking to whoever answered. Reply, and collect broader consent in the same thread.

### 14. Never following up an unbooked inquiry
The three-month inquiry window exists so that you can follow up ([FTC](https://www.ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0)). A short, polite, hand-sent sequence that stops at the first "no" is generally allowed under US federal rules (Pennsylvania and Washington: get a yes to follow-up first) and is where a large share of recoverable revenue sits (see [follow-up-cadences](../follow-up-cadences/fundamentals.md)).

### 15. Making consent a wall
Required checkboxes, pop-up legal text and three-paragraph disclaimers above the form reduce inquiries. Consent boxes should be optional, short and next to the number field.

### 16. Assuming one state's rule applies everywhere
Either "we're in a one-party state so recording is fine" (the caller may not be) or "Florida is strict so we never text" (Florida exempts replies to express requests and existing relationships; see [state-laws.md](state-laws.md)).

## Ten-minute monthly audit

| Check | Pass? |
|---|---|
| 10DLC registration active; test texts delivered on three carriers | |
| Every form shows current consent wording; boxes unchecked by default | |
| Opt-out log up to date; all replies from the month read by a person | |
| Offers and follow-ups limited to 10 a.m.–7 p.m. Mon–Sat, no legal holidays; reminders to 9 a.m.–8 p.m. (recipient time) | |
| No offers inside reminder templates | |
| Recording disclosure plays on inbound and is spoken on outbound | |
| Any new tool (AI receptionist, chat, tracking numbers) reviewed against items 2, 8 and 9 | |
| Bulk sends this month went only to logged marketing opt-ins | |

## What to do if a demand letter or complaint arrives

1. Stop all messages to that person immediately and note the time.
2. Preserve everything: consent record, message history, opt-out log. Do not edit or delete.
3. Do not reply to the sender or argue by text.
4. Call a lawyer who handles TCPA defense, and notify your business insurer; some policies exclude TCPA claims, so find out before you need it ([Anderson Kill](https://andersonkill.com/wp-content/uploads/2023/09/PublicationID_3095_AK-Policyholder-Alert-Calling-All-Robo-Callers-and-Texters-and-Emailers.pdf) describes a standard form that does).

## How a groomer makes money with this

- Fix mistakes 2, 13 and 14 first. They are the ones costing bookings today: unregistered numbers, slow or absent text replies, and no follow-up.
- Then close 1, 3 and 5, which are the ones most likely to produce a complaint.
- Run the ten-minute audit on the first Monday of each month. A blocked number or a broken opt-out found in a month instead of a year is the difference between a small leak and a season of lost leads.
- Use the freed confidence to follow up more, not less: inside the rules above, a salon can give every unbooked inquiry a first reply and, where they agreed to follow-up, up to three nudges in about a week and one message when the coat is due ([grooming track](../follow-up-cadences/cadence-playbook.md)).
