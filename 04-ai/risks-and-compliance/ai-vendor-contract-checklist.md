---
title: AI vendor contract checklist - what to check in the terms and what to email the vendor
domain: ai
type: risks-and-compliance
angle: ai-vendor-contract-checklist
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, privacy-and-client-data.md, call-recording-consent.md, tcpa-and-ai-calls-texts.md, hallucination-and-brand-risk.md, copyright-and-ai-content.md, canada.md, deceased-pet-and-suppression-list.md, chargebacks-and-no-show-fees.md, cost-of-getting-it-wrong.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/vendor-comparison.md, ../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md, ../ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md, ../build-vs-buy/, ../tools-landscape/, ../data-and-integrations/, ../../01-marketing/marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI vendor contract checklist

General information, not legal advice. Checked Dec 24, 2026.

A groomer does not negotiate with an AI vendor. You click "I agree" on terms written for the vendor. What you can do is read sixteen clauses before you connect your phone line and client list, ask the vendor a short set of questions in writing, and choose the vendor whose answers are acceptable. This file is that reading list and that email. It applies to AI receptionists and voice agents, chat and DM bots, AI texting and email tools, AI features inside grooming software, review tools, and general assistants used for work.

## Why read the terms at all

Because the default allocation is: the vendor supplies the tool, and you carry the legal risk of using it. One voice-agent platform's public terms show the pattern clearly ([Vapi Terms of Service](https://vapi.ai/terms-of-service), last updated Sept 14, 2026, read Dec 2026):

- The customer indemnifies the vendor for claims arising from the customer's breach of law, with the TCPA named expressly.
- Each side's liability is capped at the greater of $100 or what the customer paid in the previous 12 months.
- The vendor uses customer content to provide the service and to improve call features such as speech recognition, says it will not share content with third parties for their own model training, and offers a zero-data-retention option.
- For third-party model and voice providers the customer selects, the customer is responsible for reviewing those providers' terms.
- Terms can change on 30 days' notice; continued use is acceptance. Disputes go to arbitration in the vendor's home state. No data-export right is stated.

That is not unusual or unfair for a developer platform, and it is cited here as an example, not a criticism. Other vendors' terms surfaced in search say the same in different words: the customer is "wholly responsible" for getting consent to record, call or text; the customer bears sole responsibility for TCPA and state telemarketing compliance and can be suspended without refund (search excerpts of Invoca and Clerk Chat terms; not opened). The practical reading: a $500-per-text claim over a 400-text campaign is $200,000 on paper, the vendor's exposure to you is capped at roughly a year of subscription fees, and you may owe the vendor its legal costs. Compliance is yours to set up. See [tcpa-and-ai-calls-texts.md](tcpa-and-ai-calls-texts.md).

## The checklist

Where to look: Terms of Service, Privacy Policy, Data Processing Addendum (DPA), Acceptable Use Policy, sub-processor list, and any "AI terms" or "telephony terms" page. Search each for the words in the second column.

| # | Clause | Search for | Good | Red flag |
|---|---|---|---|---|
| 1 | **Training on your data** | "train", "improve", "machine learning", "aggregate", "de-identified" | "We do not use customer content to train models", or training is opt-in. Applies to audio, transcripts and uploaded lists | "We may use your content to improve our services" with no opt-out; a broad licence to "de-identified" data with no definition |
| 2 | **Who else gets the data (sub-processors)** | "sub-processor", "third-party providers", "service providers" | A public, dated list naming the speech-to-text, language-model, voice and telephony companies, with notice before changes | "We may share with partners"; no list; you are told to read each upstream provider's terms yourself |
| 3 | **Recording, transcripts and voice data** | "recording", "transcript", "retention", "voiceprint", "biometric" | You control whether calls are recorded; retention is configurable (30 to 90 days is plenty); no voiceprints or speaker-identification templates | Recording always on; indefinite retention; silence about biometrics. Canada's privacy regulator treats voiceprints as sensitive data ([canada.md](canada.md)) |
| 4 | **Role: processor or independent user** | "on your behalf", "processor", "service provider", "controller", "for our own purposes" | Vendor acts only on your instructions | Vendor reserves the right to use conversations for its own purposes. This is the fact that mattered in the California eavesdropping cases ([call-recording-consent.md](call-recording-consent.md)) |
| 5 | **TCPA and messaging responsibility** | "TCPA", "consent", "telemarketing", "10DLC", "opt-out", "applicable law" | Expect it to be yours. Good vendors also give you tools: consent fields, STOP handling, quiet-hour settings, send logs you can export | A marketing page that says "fully TCPA compliant" while the terms put all of it on you. The terms are what count |
| 6 | **Indemnity** | "indemnify", "defend", "hold harmless" | Mutual: vendor covers claims that its product infringes someone's rights or that it breached its own data promises; you cover misuse | One-way, from you to them, covering "any use of the service" |
| 7 | **Liability cap** | "limitation of liability", "in no event", "aggregate liability" | At least 12 months of fees; breaches of confidentiality or data security carved out of the cap or given a higher one | A flat $50 or $100; cap applies to data breaches too |
| 8 | **Accuracy disclaimers** | "as is", "accuracy", "output", "hallucinat" | Expected: every vendor disclaims accuracy. Look for controls instead: a knowledge base you approve, restricted topics, transfer to a person | No way to restrict what the bot says. You are bound by its statements to clients ([hallucination-and-brand-risk.md](hallucination-and-brand-risk.md)) |
| 9 | **Ownership of inputs and outputs** | "ownership", "licence", "output", "your content" | You own your client data, prompts, scripts and outputs; vendor's licence is limited to running the service | Vendor may use your content for "any business purpose" or "marketing" (your call recordings as demo material) |
| 10 | **Data export** | "export", "portability", "retrieve", "upon termination" | Self-serve export of contacts, consent records, opt-out list, call logs, transcripts and recordings in CSV or audio files, including for a period after cancellation | No export right; export "at our discretion" or for a fee; consent and opt-out records not exportable. You need those for years: keep opt-outs at least 10 (Virginia) |
| 11 | **Termination and deletion** | "terminate", "suspend", "delete", "30 days" | You can cancel monthly; data deleted within a stated period after you leave, with confirmation on request | Annual auto-renewal with a long notice window; suspension "at any time for any reason" with no refund; no deletion commitment |
| 12 | **Phone number ownership** | "port", "number", "telephone number" | You can port your business number out; numbers bought through the vendor are portable too | The vendor owns the number. Losing the number on your Google profile and van is a real cost |
| 13 | **Security and breach notice** | "security", "breach", "incident", "SOC 2", "encrypt" | Notice of a breach within a stated time (72 hours is common); encryption; two-factor login | No breach-notice commitment. You have state-law duties to notify clients and cannot meet them if nobody tells you |
| 14 | **Changes to terms and price** | "modify", "amend", "pricing", "notice" | Email notice at least 30 days before material changes, with a right to cancel | Changes effective on posting |
| 15 | **Disputes** | "arbitration", "governing law", "class action", "venue" | Small-claims court carve-out; your home state | Arbitration in a distant state for a $99-a-month product means you will never bring a claim. Know that going in |
| 16 | **Use restrictions that hit grooming** | "acceptable use", "medical", "payment card", "sensitive" | Clear list | Bans on entering payment card data (good: do not do it anyway) or on "medical advice" that your bot might trip when asked about a dog's skin |

Items 1, 3, 4, 10 and 12 decide whether a vendor is usable. The rest tell you how much risk you are carrying.

General AI assistants are a separate case with public data-use settings; the menu paths for ChatGPT, Claude and Gemini are in [privacy-and-client-data.md](privacy-and-client-data.md).

## The email to send before you sign up

Send it to sales and support, and save the reply as a PDF with the date. A written answer from the vendor is evidence of what you were told, and a vendor that will not answer has answered.

```
Subject: Pre-purchase questions on data use and compliance - [BUSINESS NAME]

Hello,

We are a [salon / mobile / multi-location] pet grooming business evaluating [PRODUCT] for [answering calls / texting clients / chat]. Before we connect our phone line and client list, could you answer the following in writing, with links to the relevant terms where they exist?

Data use
1. Do you use our call audio, transcripts, messages or uploaded client lists to train or improve AI models, yours or anyone else's? If yes, how do we opt out, and does the opt-out cover past data?
2. Which third parties process our data (speech-to-text, language model, voice, telephony, hosting)? Is there a current sub-processor list, and do they train on our data?
3. Do you act only on our instructions as a service provider or processor? Will you sign a data processing addendum?

Recording and retention
4. Are calls and chats recorded by default? Can we turn recording off, set an automatic deletion period, and delete an individual call on request?
5. Do you create voiceprints, speaker-identification templates or any biometric data from callers?
6. In which country is our data stored?

Calls and texts
7. What tools do you provide for consent records, opt-out handling (STOP and the other standard keywords), sending hours by recipient time zone, and daily message caps? Can opt-outs be exported and imported?
8. Does your agent state that it is an AI and that the call is recorded at the start of each call, and can we edit that wording?
9. Who registers our 10DLC brand and campaign, and who owns the phone number? Can we port numbers in and out?

Exit
10. What can we export ourselves (contacts, consent and opt-out records, call logs, transcripts, recordings), in what format, and for how long after cancellation?
11. After we cancel, when is our data deleted, and will you confirm deletion in writing?

Risk
12. Do your terms require us to indemnify you for TCPA or recording-law claims? Do you indemnify customers for anything (for example, intellectual-property claims about the product or your own data breach)?
13. What is your liability cap, and does it apply to a breach of our client data?
14. How quickly do you notify customers of a security incident affecting their data?
15. How much notice do you give before changing terms or prices?

Thank you,
[NAME], [BUSINESS NAME]
```

Canadian businesses add: "Do you support express-consent records and consent-expiry dates for CASL, and can you confirm your position on Quebec's Law 25 for data stored outside Quebec?"

## Reading the reply

| Answer | Meaning |
|---|---|
| Clear yes or no with a link to the term | Good sign regardless of the answer; you can decide |
| "We take privacy seriously" with no specifics | Treat as "yes, we train on it" and "no, you cannot export" |
| "That's on our roadmap" | It does not exist. Decide on what exists |
| "Our platform is fully compliant" | No platform makes your sending compliant. Ask question 7 again |
| No reply in a week | Do not connect a phone line to a company that does not answer email |

Have an AI assistant do the first read of long terms, then check every finding yourself:

```
Attached are the Terms of Service, Privacy Policy and Data Processing Addendum for [VENDOR], an AI [phone / texting / chat] product I am considering for a small pet grooming business. For each topic below, quote the exact sentence(s) that address it and give the section number. If the documents are silent, write "NOT ADDRESSED". Do not infer or reassure.
Topics: use of customer data for training or product improvement; sub-processors; call recording and retention; biometric or voice data; who is responsible for TCPA, telemarketing and recording-consent compliance; indemnification by customer; indemnification by vendor; liability cap and exclusions; data export; deletion after termination; phone number ownership and porting; breach notification; changes to terms; auto-renewal and cancellation notice; arbitration and venue.
Then list the five clauses a small business should worry about most, with one line each on why.
```

Quotes are the point. A summary without section numbers cannot be checked, and assistants do misread contracts.

## By business type

| Type | Minimum to check | Notes |
|---|---|---|
| Home-based or solo | Items 1, 3, 10, 12 | Monthly billing only. Your phone number is your business; never let a vendor own it |
| Mobile | Same, plus item 2 | Gate codes and access notes must never enter a tool whose sub-processors you cannot name |
| Salon | Items 1-5, 10-13 | Send the email. Keep replies in a folder with your consent-form versions |
| Multi-location or franchise | All sixteen | You may cross privacy-law thresholds. Ask for a DPA, a higher liability cap and breach notice in the contract; at 5 or more locations a vendor will often negotiate (unsourced estimate). A franchisor's mandated vendor does not remove a franchisee's liability |

## What switching costs if you skip item 10

A salon with 600 clients leaves an AI texting tool that will not export consent records. Rebuilding SMS marketing consent by asking again (at the desk or on the booking form, not by text) recovers perhaps 50% in three months (unsourced estimate). If the consented list had been producing 3 gap-fill bookings a week at $80, halving it loses about $120 a week in sales, or roughly $1,560 over 13 weeks (about $660 of contribution at $34 a groom), on top of migration time. Checking export before sign-up takes five minutes. The migration steps are in [switching-and-data-export.md](../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md).

## Not verified in this pass

Terms of specific grooming-software vendors and AI receptionist products aimed at salons (see [vendor-comparison.md](../ai-x-pet-grooming/ai-receptionist-and-phone/vendor-comparison.md) for product facts); the Invoca and Clerk Chat terms beyond search excerpts; how often vendors agree to changes for small accounts. Terms change: re-read items 1, 3 and 10 whenever a vendor emails "we've updated our terms".

For service agreements with agencies, see [agency contracts and red flags](../../01-marketing/marketing-team-outsourcing-agencies/agency-contracts-and-red-flags.md).

## How a groomer makes money with this

- **Send the 15-question email before any trial that touches your phone line or client list.** It costs ten minutes and screens out vendors that would cost you the client list or the phone number later.
- **Choose on items 1, 3, 4, 10 and 12, then on price.** A tool that is $30 a month cheaper and trains on your call audio or keeps your number is not cheaper.
- **Assume TCPA and recording compliance is yours**, and spend the setup hour on consent boxes, greetings and opt-out sync. That hour is what lets the tool run and earn.
- **Export consent and opt-out records quarterly**, whatever the vendor promises. Your right to keep marketing to clients after a switch depends on having those records yourself.
- **Keep every written vendor answer.** If a client complaint or a demand letter arrives, "the vendor told us in writing on this date" changes the conversation with the vendor, your insurer and your lawyer.
