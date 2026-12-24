---
title: Call recording and transcription consent for AI receptionists and chat
domain: ai
type: risks-and-compliance
angle: call-recording-consent
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, compliance-checklist.md, ai-disclosure-laws-by-state.md, privacy-and-client-data.md, tcpa-and-ai-calls-texts.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/, ../ai-x-marketing/ai-lead-capture-chat-and-dm/, ../ai-x-marketing/ai-marketing-analytics-and-reporting/, ../../05-lead-conversion/general/calling-texting-compliance/call-recording-laws.md, ../../01-marketing/sales-phone-scripts/call-recording-consent.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Call recording and transcription consent for AI receptionists

General information, not legal advice.

Almost every AI receptionist records the call, transcribes it, and stores the transcript on the vendor's servers. Many call-tracking and "conversation intelligence" tools do the same to calls your staff answer. That makes two questions unavoidable: did the caller agree to be recorded, and is your AI vendor a third party listening in?

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The basic rule

- **Federal law and most states are "one-party consent":** a call may be recorded if one participant agrees (federal wiretap law, 18 U.S.C. § 2511; model knowledge). Your business is a participant, so recording is allowed.
- **All-party consent states** require everyone on the call to agree. The commonly used list is twelve states, though sources count between nine and fourteen depending on how they treat states with split rules ([50-state survey, Justia](https://www.justia.com/50-state-surveys/recording-phone-calls-and-conversations/); [recordinglaw.com 2026 list](https://recordinglaw.com/united-states-recording-laws/)):

| Usually treated as all-party for phone calls | Notes |
|---|---|
| California | Penal Code § 632 and § 632.7 (mobile calls). Statutory damages of $5,000 per violation under § 637.2 (model knowledge). The most-litigated state by far |
| Florida | |
| Illinois | |
| Maryland | |
| Massachusetts | Bars secret recording |
| Montana | |
| New Hampshire | |
| Pennsylvania | 18 Pa.C.S. § 5703 |
| Washington | RCW 9.73.030 |
| Delaware | Statutes conflict; treat as all-party |
| Connecticut | All-party for civil liability on phone calls |
| Oregon, Michigan, Nevada, Hawaii | Split or disputed rules; treat as all-party to be safe |

- **Interstate calls:** the stricter state's rule is the safe assumption. California's Supreme Court applied California law to a business in another state that recorded calls with Californians (*Kearney v. Salomon Smith Barney*, 2006; model knowledge). A groomer in Arizona whose client has moved to San Diego, or simply has a California mobile number and is standing in California, is exposed to California law.

**Practical conclusion:** you cannot know where a caller is standing. Run every line as if it were all-party: announce the recording at the start, every call, in every state.

## Why AI makes this sharper: the vendor as eavesdropper

California's Invasion of Privacy Act (CIPA) also bans a third party from intercepting a communication without all parties' consent. Plaintiffs now argue that an AI vendor processing the call is that third party.

- ***Ambriz v. Google* (N.D. Cal., Feb 2025):** the court let a class action proceed over Google's contact-center AI, which transcribed and analyzed customer-service calls. The reasoning: Google was not just a tool of the business, because it was capable of using the call data for its own purposes such as improving its models ([Goodwin alert](https://www.goodwinlaw.com/en/insights/publications/2025/02/alerts-practices-dpc-ftec-ai-voice-products-subject-to-california-invasion-of-privacy-claims)).
- ***Taylor v. ConverseNow* (N.D. Cal., Aug 11, 2025):** claims went forward against an AI voice assistant that took restaurant phone orders. The court rejected the argument that an order for food is too mundane to carry a privacy expectation ([WSGR summary](https://www.wsgr.com/en/insights/us-federal-court-allows-cipa-class-action-against-ai-customer-service-provider-to-proceed.html)). A grooming booking call is the same kind of call.
- **2026:** the filings widened to voice agents, meeting notetakers and built-in assistants, including a state-court suit over a voice agent that took a restaurant call. Commentators note that a generic "this call may be recorded" line may not tell the caller that a third-party AI company receives the conversation and may use it ([Holland & Knight, Aug 2026](https://www.hklaw.com/en/insights/publications/2026/08/the-wave-continues-to-build)). At least one court outside California ruled for the AI defendants in January 2026, so outcomes vary.

These are early-stage rulings, not final judgments, and so far the named defendants are mostly the AI vendors, not the small businesses using them. The risk to a groomer is real but indirect: a demand letter, or a vendor that changes terms after being sued. The fix is cheap, so do it.

## What to set up

1. **Announce at the very start, before the caller says anything substantive.** Combine the AI disclosure and the recording notice in one sentence (wording in [compliance-checklist.md](compliance-checklist.md)). Staying on the line after a clear notice is generally treated as consent (model knowledge). In Washington the notice itself must be on the recording, so start recording before the greeting plays.
2. **Mention the AI service, not just "recorded".** Say that an AI assistant is handling and transcribing the call. This addresses the "nobody told me a tech company was listening" argument.
3. **Outbound calls and callbacks need the notice too.** The announcement on your main line does not cover a call your agent or staff place.
4. **Voicemail-to-text and call-tracking numbers** (the numbers ad platforms and marketing agencies give you) often record by default. Google Ads call recording is now on by default for eligible US and Canadian accounts, with a short automated notice ([Google](https://support.google.com/google-ads/answer/16913427)). Find the setting and add the announcement or turn recording off.
5. **Staff calls recorded for "training":** same notice, and tell staff in writing that calls are recorded.
6. **Vendor contract questions** (ask in writing, keep the answer):
   - Do you use our call audio or transcripts to train or improve your models? Can we opt out?
   - Who are your sub-processors (the speech-to-text and language-model companies behind the product)?
   - How long are recordings kept, and can we set auto-delete (30 to 90 days is plenty for a groomer)?
   - Will you sign a data processing agreement stating you act only on our instructions?
   A vendor that contractually cannot use the data for its own purposes is in a much better position under the *Ambriz* reasoning. The full clause list and a ready-to-send email are in [ai-vendor-contract-checklist.md](ai-vendor-contract-checklist.md).
7. **Opt-out path:** if a caller objects to recording, recording stops at once, and the agent transfers to a person or offers a callback on an unrecorded line. It asks for nothing more on the recorded call.
8. **Website chat:** the same California law has been used against websites whose chat widget sends transcripts to a third-party vendor. Put a line above the chat box: "Chats are handled by an AI assistant and saved by our service provider," linked to your privacy policy.
9. **In-salon recording:** AI notetakers or cameras with audio at the front desk are in-person recording, which is all-party in even more states. Leave audio off. A sign alone may not count as everyone's consent, so ask a lawyer before turning audio on.

## Do not record these

- Card numbers read aloud. Have the agent send a payment link instead; recording card data creates payment-card compliance problems (model knowledge).
- Anything after the caller says they do not want to be recorded.

## Copy-paste test script

Call your own number from a mobile phone and check:

```
1. Within the first 10 seconds, did I hear BOTH "AI assistant" and "recorded"?
2. Did the notice play before I was asked for my name, pet or phone number?
3. If I say "I don't want to be recorded", what happens?
4. If I ask "Are you a real person?", what does it say?
5. If I call after hours and it goes to voicemail-to-text, is there a notice?
6. If the agent calls me back, does the callback open with the same notice?
```

Repeat after every vendor update. Voice vendors change default greetings.

The state list for ordinary recorded calls is in [call recording laws](../../05-lead-conversion/general/calling-texting-compliance/call-recording-laws.md), and wording for staff is in [call recording consent](../../01-marketing/sales-phone-scripts/call-recording-consent.md).

## How a groomer makes money with this

- The recording itself is valuable: transcripts show which callers asked for prices and did not book, which is the raw material for better scripts (see [../ai-x-pet-grooming/ai-receptionist-and-phone/](../ai-x-pet-grooming/ai-receptionist-and-phone/)). A 10-second notice keeps that asset usable.
- Short retention lowers both risk and vendor storage fees. Keep 60 days of audio, keep the booking data.
- Use the vendor questionnaire as a buying filter. A vendor that cannot answer the training question in one email is a vendor that will cost you time later.
- One demand letter over an unannounced recording can cost more in legal fees than a year of the AI receptionist subscription (unsourced estimate). The notice takes five minutes to add.
