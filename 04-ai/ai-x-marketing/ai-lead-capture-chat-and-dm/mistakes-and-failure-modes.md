---
title: Mistakes and failure modes in AI chat, DM and text lead capture
domain: ai
type: ai-lead-capture-chat-and-dm
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - knowledge-base-and-prompts.md
  - handoff-and-lead-qualification.md
  - metrics-and-benchmarks.md
  - sms-text-back-and-google-profile-messaging.md
  - instagram-facebook-and-whatsapp-dm.md
  - ../../risks-and-compliance/hallucination-and-brand-risk.md
  - ../../risks-and-compliance/tcpa-and-ai-calls-texts.md
  - ../../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/where-ai-helps-vs-hurts.md
  - ../agentic-marketing-workflows/failure-modes-and-guardrails.md
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

Fourteen ways these setups go wrong in a grooming business, each with the symptom you will see and the fix. They are ordered roughly by how much money or reputation they cost.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Accuracy failures

### 1. The bot quotes one exact price
**Symptom:** a client arrives with a matted 70 lb doodle and a screenshot saying "$85."
**Why:** the knowledge base contains a flat price list, or the instructions do not forbid single prices.
**Fix:** ranges only, each with what moves it; the sentence "final price is confirmed at drop-off before any work starts" in every quote; matting and handling fees disclosed up front. Test with question 1 and 11 of the test set in [knowledge-base-and-prompts.md](knowledge-base-and-prompts.md).

### 2. The bot invents a policy or a service
**Symptom:** "Yes, we offer sedation grooming." You do not.
**Why:** the fact sheet lacks the "we do not" lines and the instructions allow general knowledge.
**Fix:** restrict answers to your sources if the tool has that setting; add the "not on the sheet, so I'll check" rule; write explicit "we do not" lines. Background in [`hallucination-and-brand-risk`](../../risks-and-compliance/hallucination-and-brand-risk.md).

### 3. Conflicting sources
**Symptom:** the bot gives last year's prices some of the time.
**Why:** it crawled your website, an old PDF menu and your Facebook page, and they disagree. Google's Business Profile AI messaging pilot is reported to answer from profile fields and website content, so the same problem applies there ([BizIQ, Nov 2026](https://biziq.com/blog/google-business-profile-ai-powered-messaging-how-to-turn-it-on-and-get-ready/)).
**Fix:** one master fact sheet; delete or correct every other source; date the sheet.

### 4. Health or behavior advice
**Symptom:** the bot tells an owner the ear smell "is probably yeast" or that their reactive dog "will be fine."
**Why:** language models answer pet-health questions readily.
**Fix:** hard rule: health goes to the vet, behavior history goes to the owner. Audit for this weekly. See [`groomer-scope-of-practice`](../../ai-x-pet-grooming/pet-health-and-skin-detection/groomer-scope-of-practice.md).

### 5. Promising a time that is not open
**Symptom:** "We have Saturday at 10!" You do not.
**Why:** the agent cannot see the calendar and was not told so.
**Fix:** it may state availability only when a booking tool returned it; otherwise link plus typical wait.

## Handoff failures

### 6. Handoff into a void
**Symptom:** a week-old "needs owner" tag on a lead who has since booked elsewhere.
**Why:** notifications go to an unread email; nobody owns the queue.
**Fix:** phone notification, a named owner per shift, a stated reply time, and a weekly check of handoff response time. This is the most common way an agent ends up making things worse than no agent, because the customer was told a person would reply.

### 7. No way to reach a human
**Symptom:** a frustrated customer types "agent" five times.
**Fix:** "type 'human' any time" in the opener; the two-failures rule; an immediate handoff on complaint or injury words. Some state chatbot laws and Meta's own guidance expect a clear route to a person; see [fundamentals.md](fundamentals.md).

### 8. Bot and human talking at once
**Symptom:** you reply to a DM and the bot answers the customer's next message with a canned flow.
**Fix:** enable "pause automation when a human replies"; check how long the pause lasts, and keep alerts on for paused threads so a message about a hurt or ill pet is never left with no reply.

## Conversation design failures

### 9. Interrogation before an answer
**Symptom:** many conversations end after the bot's second question.
**Why:** the flow demands name, email, phone, breed, weight before saying anything about price.
**Fix:** answer first, then one question at a time; ask for contact details only when there is a reason.

### 10. The 24-hour window closes on a warm lead
**Symptom:** Instagram leads who got a range and never heard from you again.
**Why:** no follow-up inside Meta's standard 24-hour window, after which automated promotional messages are not allowed ([Meta policy](https://developers.facebook.com/documentation/business-messaging/messenger-platform/policy)).
**Fix:** one follow-up at about 20 hours; collect a phone number with consent for later follow-up by text.

### 11. Sounding like a robot, or pretending not to be one
**Symptom:** complaints that "your bot is annoying," or a customer who feels tricked on learning "Jessica" is software.
**Fix:** disclose; keep messages short; use the dog's name; one emoji at most; never give the bot a fake human identity. See [`pet-owner-trust-and-ai-acceptance`](../../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/_overview.md).

## Compliance failures

*General information, not legal advice; check your state.*

### 12. Texting without registration or consent
**Symptom:** texts silently not delivered; or a demand letter citing the TCPA.
**Why:** unregistered 10DLC traffic gets filtered; promotional texts went to people who only ever asked a question.
**Fix:** register before sending; keep the agent to replies on inbound conversations; separate, explicit opt-in for marketing; honor every stop request, including free-text ones, as the FCC's revocation rules require ([Federal Register, Oct 26, 2026](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls)). Detail in [`tcpa-and-ai-calls-texts`](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

### 13. Using DMs as a broadcast list, or breaking comment-reply limits
**Symptom:** automation restricted or the account flagged.
**Why:** sending promotions outside the messaging window, or more than the one allowed private reply to a comment.
**Fix:** design to the rules in [instagram-facebook-and-whatsapp-dm.md](instagram-facebook-and-whatsapp-dm.md); use only tools that connect through Meta's official interface, never ones that ask for your Instagram password to "automate" from a browser.

### 14. Pasting client data where it does not belong
**Symptom:** client names, phone numbers and pet medical notes sitting in a chatbot's training sources or a consumer AI chat.
**Fix:** the fact sheet contains business facts only; strip personal data before analyzing transcripts in outside tools; know where your vendor stores conversation logs. See [`privacy-and-client-data`](../../risks-and-compliance/privacy-and-client-data.md).

## Business failures

These are less dramatic but more common.

- **Automating a channel nobody uses.** A website widget on a site with 80 visits a month. Follow the inquiries.
- **Measuring chats instead of bookings.** A dashboard full of "resolved conversations" and no new clients. Use the metrics in [metrics-and-benchmarks.md](metrics-and-benchmarks.md).
- **Buying an annual contract first.** Several all-in-one vendors are commonly reported to sell 12-month agreements ([third-party summary of Podium terms](https://www.eesel.ai/blog/podium-pricing)). Trial monthly, commit after 60 days of data.
- **Setting and forgetting.** Prices change in January; the bot quotes the old ones until April. Put a monthly fact-sheet review on the calendar.
- **Letting an agency own everything.** If the phone number, the Meta connection and the account belong to the agency, leaving means starting over. Get ownership in writing.
- **Driving demand into a full book.** Faster replies to people you cannot serve for six weeks creates frustration. Switch to qualify-and-waitlist and raise prices.
- **Forgetting the phone.** Some clients, often older ones, will only call. A text agent does not fix missed calls unless text-back is attached; see [`ai-receptionist-and-phone`](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md).

## A pre-launch guardrail checklist

```
[ ] Disclosure in first message
[ ] Answers restricted to fact sheet; "I'll check" fallback works
[ ] Ranges only; final-price sentence present; matting fee disclosed
[ ] Hurt or ill pet -> "call a vet now", no slot, plus an alert to you
[ ] Mat circling a leg, tail, ear or neck, or sores, swelling, bad smell -> vet first, no slot
[ ] Bites, health, age and vaccines asked before any time or link
[ ] "Stop texting me" ends every later message, for every pet on that number
[ ] Health -> vet; bite history / medical / complaint / refund -> human
[ ] "Human" keyword works; two-failure rule works
[ ] Handoff notification reaches a phone; owner named; reply time stated
[ ] No availability claims without calendar access
[ ] After-hours wording tested at night
[ ] 24-hour follow-up built (DM); consent wording present (text / web form)
[ ] 10DLC registered (text)
[ ] Bot pauses when human replies; a hurt or ill pet in a paused thread still alerts you
[ ] No client personal data in knowledge sources
[ ] 25-question test set passed; transcripts review scheduled weekly
[ ] Monthly fact-sheet review on calendar
```

## When to turn it off

Turn the agent off, or back to after-hours only, if any of these happen: two or more wrong answers on price, vaccines or health in a week; a handoff response time you cannot keep; a complaint that names the bot in a public review; or 60 days with no measurable gain in booked new clients. A plain auto-reply with "If your pet is hurt or ill, call a vet now" and your booking link and an honest reply time is a respectable fallback.

## How a groomer makes money with this

- Run the checklist before launch and again after any tool or policy change. Most expensive failures (items 1, 2, 4 and 6) are prevented by four lines in the instructions and one working phone notification.
- Audit 20 transcripts a week and log every error by type; fix the fact sheet the same day.
- Keep contracts monthly and accounts in your own name until the numbers justify more.
- Treat the first complaint about the bot as a free consulting report: reply personally, fix the cause, and note it in the fact sheet.
- Protect the revenue you already have: a wrong quote that becomes a one-star review costs more than the agent earns in a month, so guardrails come before growth.
