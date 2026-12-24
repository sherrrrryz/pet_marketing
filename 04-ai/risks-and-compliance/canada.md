---
title: Canada - CASL, privacy law, automated calls, recording and fake reviews for groomers using AI
domain: ai
type: risks-and-compliance
angle: canada
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, tcpa-and-ai-calls-texts.md, call-recording-consent.md, privacy-and-client-data.md, ftc-reviews-and-endorsements.md, hallucination-and-brand-risk.md, deceased-pet-and-suppression-list.md, ai-vendor-contract-checklist.md, regulation-change-log.md, ../../01-marketing/legal-compliance/canada-casl.md, ../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/setup-playbook.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md, ../../02-pet-grooming/licensing-regulation/canada-provinces.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Canada: the rules that touch AI in a grooming business

General information, not legal advice. Checked Dec 24, 2026. The CRTC, the federal Justice Laws site and the Privacy Commissioner's site refused automated reading during research, so several points below rest on search excerpts of those pages plus law-firm summaries. Each one is marked.

This file is for groomers located in Canada and for US groomers with Canadian clients. The CASL basics (the three requirements, the two-year and six-month implied-consent clocks, penalties) are already written up in [../../01-marketing/legal-compliance/canada-casl.md](../../01-marketing/legal-compliance/canada-casl.md). Read that first. This file adds what changes when the sender, caller or note-taker is an AI.

## The five regimes at a glance

| What your AI tool does | Canadian rule | Regulator | Small-business exemption? |
|---|---|---|---|
| Sends marketing texts, emails or DMs | CASL (opt-in) | CRTC | No |
| Places calls with a synthetic or recorded voice | Unsolicited Telecommunications Rules, ADAD part | CRTC | No |
| Records or transcribes calls and chats | PIPEDA or a provincial private-sector law | Federal or provincial privacy commissioner | No |
| Stores client data with a US AI vendor | Same privacy laws; Quebec adds an assessment step | Same | No |
| Writes, requests or summarizes reviews | Competition Act, deceptive marketing | Competition Bureau | No |

## 1. CASL when an AI writes and sends the message

CASL covers any "commercial electronic message" sent to an electronic address. Per the CRTC's FAQ, that includes SMS and other messaging to phones ([CRTC FAQ](https://crtc.gc.ca/eng/com500/faq500.htm), read as a search excerpt). The federal anti-spam site confirms that text messages need consent, the business name, and an opt-out that is honored, and that offering STOP is not enough if you do not act on it ([ISED, "Texting for good client relations"](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/node/35), page dated Mar 26, 2025).

What AI changes:

- **The consent clock has to be data, not memory.** An AI win-back flow will happily text a client whose last groom was 26 months ago. Under CASL that client's implied consent ran out at 24 months. Add two fields to every Canadian client record: `consent_type` (express / implied-purchase / implied-inquiry) and `consent_expires`. The automation's first filter is "not unsubscribed, and either express or expiry date in the future", checked again at the moment of sending.
- **Asking for consent by text is itself a commercial message.** Do not let an AI agent text lapsed contacts "Reply YES to keep hearing from us" once the clock has run out. Ask while implied consent is still alive, or ask in person or on the booking form.
- **Identification in a short text.** Every message needs your business name and a way to reach you. The contact details must stay valid for at least 60 days after sending ([CRTC Bulletin 2012-548](https://crtc.gc.ca/eng/archive/2012/2012-548.htm), search excerpt). Older CRTC guidance allowed a link to a web page carrying the full details when they do not fit in a text; whether the current FAQ still says so is not verified. Safe pattern: "[Salon name]: ... Info/stop: [short link]. Reply STOP to opt out."
- **Unsubscribe within 10 business days**, no cost, readily performed (CRTC guidance, search excerpt). Sync it the same day across tools: see [deceased-pet-and-suppression-list.md](deceased-pet-and-suppression-list.md).
- **Reminders versus marketing.** A message that only confirms or reminds about a booked appointment sits in the Act's list of messages that do not need consent (section 6(6); the statute text could not be opened, so this is from model knowledge and the 01-marketing file). They still need identification and an unsubscribe. An AI that appends "add a blueberry facial for $12?" to a reminder has turned it into a message that needs consent.
- **Proof is on you.** Keep the form wording, date and method for each consent ([CRTC enforcement advisory on consent records](https://www.canada.ca/en/radio-television-telecommunications/news/2016/07/enforcement-advisory-notice-for-businesses-and-individuals-on-how-to-keep-records-of-consent.html)).

CASL has no quiet-hours rule for texts. Use 10 am to 7 pm local anyway.

## 2. AI voice calls: the ADAD rules

CASL does not cover voice calls. Those fall under the CRTC's Unsolicited Telecommunications Rules ([CRTC rules index](https://crtc.gc.ca/eng/trules-reglest.htm); details below are from search excerpts of the CRTC's ["Key rules" page](https://crtc.gc.ca/eng/phone/telemarketing/tobligations/rules-regles.htm)).

An ADAD (automatic dialing-announcing device) is equipment that dials numbers and delivers a prerecorded or synthesized voice message. An AI voice agent placing outbound calls speaks in a synthesized voice, so treat it as an ADAD. That reading is my inference; the CRTC has not said so in any source found.

| Rule | What it says | Status |
|---|---|---|
| Sales calls by ADAD | Only with the person's express consent to receive ADAD calls at that number, and you carry the burden of proving it. An existing business relationship is not enough; the CRTC refused to add that exception in 2014 ([CRTC 2014-155](https://crtc.gc.ca/eng/archive/2014/2014-155.htm)) | Verified via search excerpt |
| Non-sales calls by ADAD (reminders, "your dog is ready") | No consent needed, but calling hours, identification and disconnect rules still apply | Verified via search excerpt |
| Calling hours for telemarketing | 9:00 am to 9:30 pm weekdays, 10:00 am to 6:00 pm weekends, unless provincial law is stricter | Verified via search excerpt |
| Identification | State who is calling and give a contact number or address, valid for 60 days. Repeat at the end if the message runs over 60 seconds | From a CRTC fact sheet on political calls; assumed to match the general ADAD rule, not verified |
| Internal do-not-call list | Add anyone who asks; 14 days to process, per a 2014 CRTC decision | Verified via search excerpt; current figure not re-checked |
| National Do Not Call List | Telemarketers must register and subscribe; calls to your own recent customers are exempt (commonly stated as 18 months after a purchase, 6 months after an inquiry) | Exemption periods from model knowledge; see [DNCL exemptions page](https://lnnte-dncl.gc.ca/en/Organization/Exemptions) |

Pending: the CRTC opened a review to modernize these rules on June 11, 2026 (Notice of Consultation [CRTC 2026-132](https://crtc.gc.ca/eng/archive/2026/2026-132.htm)), with comments due July 27, 2026. One industry group asked for the ADAD definition to be rewritten so AI-generated voices are clearly inside it ([M3AAWG submission](https://www.m3aawg.org/sites/default/files/doc_files/m3aawg-crtc-2026-132-comments-july-24-2026.pdf)). No decision was found as of Dec 2026.

Practical settings for a Canadian AI receptionist:

1. Inbound answering: no ADAD issue. Disclose AI and recording in the greeting.
2. Outbound reminders by AI voice: allowed without consent, inside the calling hours, with the salon named in the first sentence and a callback number.
3. Outbound AI voice with any offer ("we have openings Friday", win-back, upsell): off, unless the client record holds express consent that mentions automated calls.
4. Missed-call callback by AI: keep it to the caller's own inquiry and place it promptly.

## 3. Recording and transcription

Two layers, and people confuse them.

- **Criminal Code, section 184.** Intercepting a private communication is an offence unless one party consents. A participant may record their own call ([McGill Law Journal case comment](https://lawjournal.mcgill.ca/?p=14099); [Mondaq explainer](https://www.mondaq.com/canada/telecoms-mobile-cable-communications/1569014/can-i-record-a-conversation-in-ontario)). So Canada is "one-party" in the criminal sense.
- **Privacy law.** A business recording customers is collecting personal information. The Privacy Commissioner's guidance says to tell the caller the call is recorded, say why, and get consent, whichever side placed the call, and to offer another way to do business if the caller objects and recording is not essential ([OPC, "Recording of Customer Telephone Calls"](https://priv.gc.ca/en/privacy-topics/surveillance/02_05_d_14), search excerpt; the page itself could not be opened).

The OPC updated that guidance on Oct 8, 2026 to deal with voiceprints: a voiceprint (a template that recognizes a person's voice) is sensitive biometric information, express consent may be needed, and a generic "this call may be recorded" line will generally not cover it. You stay accountable for what an outsourced provider does with the audio ([MLT Aikins summary, Nov 24, 2026](https://www.mltaikins.com/insights/opc-updates-guidance-on-recording-customer-calls/)). The summary does not mention AI by name. A groomer does not need voice authentication. Ask the vendor to confirm in writing that it creates no voiceprints or speaker-identification templates from your callers.

Greeting that covers both layers:

```
Thanks for calling [SALON]. I'm an AI assistant. This call is recorded and transcribed by our service provider so we can book your appointment and keep accurate notes. If you'd rather not be recorded, say "person" and I'll have [NAME] call you back. If your pet is hurt or ill, please hang up and call a vet now.
```

## 4. Privacy law and US-hosted AI tools

- **PIPEDA** applies to commercial activity regardless of business size. British Columbia, Alberta and Quebec have their own private-sector laws that apply inside those provinces instead (model knowledge; see [privacy-and-client-data.md](privacy-and-client-data.md) for the US side).
- **Quebec (Law 25).** All phases are in force. Every business needs a named person responsible for personal information with the title and contact details published; a person must be told when a decision about them is made only by automated processing; penalties run up to C$25 million or 4% of worldwide turnover on the penal side, with a lower administrative tier reported as C$10 million or 2% ([BLG guide, Feb 2026](https://www.blg.com/en/insights/2026/02/quebecs-private-sector-act-compliance-guide-for-organizations); [Osler](https://www.osler.com/en/insights/updates/law-25-a-new-enforcement-scheme-for-protection-of-personal-information-in-the-private-sector-in-que/), search excerpt). The law also expects a privacy impact assessment before personal information leaves Quebec, which describes nearly every AI receptionist and chatbot (model knowledge; not verified against the statute). A Quebec groomer should write a one-page assessment per AI vendor: what data goes, where it is stored, what the contract says. The questions in [ai-vendor-contract-checklist.md](ai-vendor-contract-checklist.md) produce that page.
- **Alberta.** The province consulted on modernizing its Personal Information Protection Act from Feb 2 to May 1, 2026; no amending bill was found ([Alberta engagement page](https://www.alberta.ca/personal-information-protection-act-engagement)).
- **British Columbia.** Not researched in this pass. Not verified.
- **Federal reform.** Bill C-36, the Protecting Privacy and Consumer Data Act, was introduced June 15, 2026 to replace PIPEDA's privacy part. It proposes penalties up to the greater of C$10 million or 3% of global revenue, a limited private right of action, and disclosure of automated decision systems with legal or similarly significant effects. It contains no AI act; the earlier AI bill (AIDA) died with Bill C-27 in January 2025 ([DLA Piper](https://www.dlapiper.com/en-us/insights/publications/2026/06/canada-tables-bill-c36-the-protecting-privacy-and-consumer-data-act)). It is not law. PIPEDA still governs.

Canada has no general "you are talking to a bot" statute in the sources found. Disclose anyway: a misleading impression is a Competition Act and consumer-protection problem, and a British Columbia tribunal held an airline to what its chatbot said (see [hallucination-and-brand-risk.md](hallucination-and-brand-risk.md)).

## 5. Fake reviews and the Competition Bureau

- The Bureau's stated position (Jan 18, 2024): employees who review their employer or a competitor must disclose the connection, even when the opinion is honest; if the disclosure cannot be made clearly, they should not post or rate; a business that permits misleading reviews can be liable ([Competition Bureau](https://www.canada.ca/en/competition-bureau/news/2024/01/online-reviews-posted-by-employees-businesses-could-be-liable.html)).
- Penalties under the civil deceptive-marketing provisions: for an individual, the greater of C$750,000 (C$1 million for later orders) and three times the benefit obtained; for a corporation, the greater of C$10 million (C$15 million later) and three times the benefit, or 3% of annual worldwide gross revenue if the benefit cannot be worked out ([Bureau guide to the 2022 amendments](https://competition-bureau.canada.ca/en/guide-2022-amendments-competition-act); corporate formula partly from model knowledge).
- Since June 20, 2025 private parties can ask the Competition Tribunal for leave to bring deceptive-marketing cases (reported in law-firm summaries surfaced in search; not opened).
- Current activity: the Bureau's investigation of fake reviews on Amazon.ca continued through 2026, though it lost a bid for data at the Federal Court of Appeal in March 2026 ([Canadian Lawyer](https://www.canadianlawyermag.com/news/general/fca-rejects-competition-commissioners-data-request-amid-alleged-amazon-fake-reviews-investigation/393920)). On Dec 8, 2026 it announced an investigation of a Vancouver lender over alleged deceptive marketing and incentivised online reviews ([Digital Policy Alert entry](https://digitalpolicyalert.org/event/46709-competition-bureau-opened-investigation-into-spring-financial-over-alleged-deceptive-marketing-and-incentivised-online-reviews); the Bureau's own release was not opened).

For AI tools the rule is the same as in the US file ([ftc-reviews-and-endorsements.md](ftc-reviews-and-endorsements.md)): AI may draft your replies and send requests to every client; it may not write reviews, and staff or family reviews need the relationship stated.

## 6. Provincial rules that catch AI users

| Rule | What it means for your AI tools |
|---|---|
| **Quebec: no no-show fee, no kept deposit.** Section 13 of the Consumer Protection Act bars a clause charging a fixed amount or percentage for not performing ([LegisQuébec](https://www.legisquebec.gouv.qc.ca/en/document/cs/p-40.1); [Lambert Avocats](https://lambertavocats.ca/en/legal-capsules/cancellation-fees/)) | Take the fee out of every bot script, policy draft and auto-charge rule. What to do instead: [grooming in Quebec](../../02-pet-grooming/canada-specifics/quebec.md) |
| **Quebec: French.** Service and commercial documents must be available in French, whoever or whatever wrote them | Bot, texts and booking page open in French: [quebec-and-french.md](../ai-in-canada/quebec-and-french.md) |
| **Ontario: AI in hiring.** Since Jan 1, 2026 employers with 25 or more staff must say in public job postings when AI screens applicants ([Littler](https://www.littler.com/news-analysis/asap/canada-new-ontario-job-posting-requirements-force-january-1-2026)) | Most shops are below 25 staff; groups may not be |

Working consent flows are in [casl-consent-workflows.md](../ai-in-canada/casl-consent-workflows.md), and list clean-up is in [casl-records-and-list-cleanup.md](../ai-in-canada/casl-records-and-list-cleanup.md).

## What is different from the US, in one table

| Topic | US | Canada |
|---|---|---|
| Marketing email | Opt-out | Opt-in |
| Lapsed-client win-back | Allowed by email; text needs prior written consent | Blocked on every channel once implied consent expires, unless express consent is on file |
| AI voice sales call | Prior express written consent | Express consent; no existing-customer exception |
| Private lawsuits over texts | Common ($500 to $1,500 each) | CASL's private right of action has never been brought into force (per the 01-marketing file; verify) |
| Recording | State-by-state one-party or all-party | One-party criminally, notice-and-consent under privacy law everywhere |
| Privacy law for a small shop | Mostly exempt by size | Covered at any size |

## Not verified in this pass

The current CRTC FAQ wording on texts and on identification by link; CASL section 6(6) text; current ADAD identification and 14-day rules; DNCL exemption periods; Quebec's cross-border assessment duty and penalty tiers against the statute; British Columbia and Alberta specifics; the Bureau's Dec 2026 release; provincial consumer-protection rules on telemarketing hours.

Grooming-specific provincial rules are in [Canada provinces](../../02-pet-grooming/licensing-regulation/canada-provinces.md).

## How a groomer makes money with this

- **Capture express consent on the intake form from day one.** It never expires, so a client who lapses at month 25 is still reachable. If 30 of 400 clients lapse past two years annually and a win-back sequence recovers 10% at a C$95 ticket with five visits a year after return, that is 3 clients and about C$1,425 a year in sales, roughly C$600 kept in a commission salon, that implied consent alone would forfeit (assumptions stated, the five visits included; unsourced estimate).
- **Run a consent-upgrade message to active clients now**, while their implied consent is live, so AI rebooking flows keep working later.
- **Keep AI voice outbound to reminders only.** Reminder calls need no consent and protect no-show revenue; AI sales calls need express consent you probably do not have.
- **Put the AI and recording notice in the greeting.** Say the call is recorded, say why, and offer a way out, as the greeting above does. That follows the Privacy Commissioner's guidance as summarized here and removes the most likely complaint.
- **US border groomers:** tag Canadian postal codes and area codes, and exclude them from AI win-back flows unless express consent is recorded. The rest of the list keeps running.
