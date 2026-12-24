---
title: Privacy basics - what a groomer can and cannot paste into an AI assistant
domain: ai
type: foundations
angle: privacy-basics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, context-and-memory.md, limits-and-hallucination.md, model-families-and-assistants.md, ../risks-and-compliance/privacy-and-client-data.md, ../risks-and-compliance/compliance-checklist.md, ../risks-and-compliance/call-recording-consent.md, ../data-and-integrations/_overview.md, ../../01-marketing/legal-compliance/_overview.md, ../../01-marketing/email-sms-marketing/_overview.md, ../../02-pet-grooming/staffing-compensation/compensation-mistakes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Privacy basics

This is the short, practical version: settings to change in ten minutes and a rule for what goes into a chat. It is general information, not legal advice. State privacy law, breach notification and vendor contracts are covered in [../risks-and-compliance/privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What actually happens to what you type

When you send a message to a cloud assistant:

1. It is transmitted to and stored on the vendor's servers, usually in your chat history until you delete it.
2. On consumer plans it may be used to train future models unless you turn that off.
3. Some conversations may be reviewed by people (safety review, feedback you submitted).
4. Memory features may save facts from it and reuse them in later chats.
5. If you connected email, a drive or a calendar, the assistant can read those when answering.

None of this is sinister, and none of it is the same as posting publicly. The realistic risks for a groomer are narrower: a staff member's personal account holding your whole client list after they leave; client details surfacing in a place a client would not expect; and being unable to say what you did with data if a client asks.

## Turn off training: the settings (as of Dec 2026)

Menu names move. If a path below does not match, search the settings page for "training" or "improve".

| Assistant | Consumer plans | Where the switch is | Notes |
|---|---|---|---|
| ChatGPT | Training on by default (verify in your account) | Settings > Data controls > turn off "Improve the model for everyone" ([OpenAI Data Controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq), read Dec 2026) | Chats you rate with thumbs up/down may still be used, per the same page. A temporary-chat mode keeps a conversation out of history |
| Claude | Since late 2025, consumer users are asked to choose whether chats are used for training ([TechCrunch](https://www.techcrunch.com/2025/08/28/anthropic-users-face-a-new-choice-opt-out-or-share-your-data-for-ai-training/)) | Privacy settings > turn off "Model Improvement" ([Anthropic privacy center](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training), read Dec 2026) | Applies to Free, Pro and Max. Content flagged for policy violations can be retained longer |
| Gemini | Historically tied to activity history; Google began splitting the two in Nov 2026 | Look in Gemini's activity settings for "Keep Activity" and, if your account has it, the separate training switch ([9to5Google](https://9to5google.com/2026/11/16/gemini-history-ai-training/)). Rollout is gradual and reports disagree on the default, so check yours | On Workspace accounts an admin controls this |
| Copilot (Microsoft 365) | Business plans fall under Microsoft's commercial terms | Admin center | (unverified - check vendor site) |

Two cautions ([TechRepublic guide](https://www.techrepublic.com/article/news-ai-training-opt-out-settings/)): opting out is not retroactive (what was already used stays used), and the opt-out does not stop storage, only training.

**Business and team plans.** Vendors market their business tiers (ChatGPT Business, Claude Team, Google Workspace, Microsoft 365 Copilot) as not training on customer data by default. OpenAI's own page says it does not train on ChatGPT Business, Enterprise or Edu data by default ([OpenAI business data](https://openai.com/business-data/)). For Claude Team, Google Workspace and Microsoft 365 Copilot, no current primary source was confirmed, so read the plan's data page before relying on it (unverified - check vendor site).

Stanford researchers who reviewed the major developers' privacy policies advise users to think twice about what they share with chatbots and to opt out of training where possible ([Stanford HAI](https://hai.stanford.edu/news/be-careful-what-you-tell-your-ai-chatbot)).

## The traffic-light rule for what goes in

| | Paste freely | Paste with care (training off, business or team plan preferred, minimum needed) | Never paste |
|---|---|---|---|
| Examples | Your prices, policies, service menu, your own marketing copy, public reviews, supplier price lists, anonymous totals ("412 grooms in October") | Appointment exports with client names and pet names; a client's message you are replying to; staff schedules; notes about a dog's behavior | Card numbers, bank details, passwords, Social Security numbers, a client's home alarm or gate code, medical information about a person, a staff member's disciplinary or health details, anything a client told you in confidence |
| Why | It is yours and mostly public already | Personal data about your clients. Low sensitivity, but they did not hand it to you for this | Harm if exposed, and no business reason to share it |

Mobile groomers hold more sensitive data than salons: home addresses, gate codes, when the owner is out. Keep that in the routing or booking software, not in chat.

## Minimize: the 2-minute habit

Most jobs do not need identities. Before uploading an export:

1. For a texting list, first keep only clients who agreed to marketing texts and have not opted out. Then delete the columns you do not need: phone, email, address, payment.
2. Keep first name + pet name + breed + last visit date + last ticket. That is enough for rebooking lists, lapse analysis and average-ticket work.
3. For pure numbers work, delete names too and keep a client ID.

Prompt to make the assistant help:

```text
I have an appointment export that I have not uploaded yet. Here are the column
names only: [LIST]. Tell me which you need for [goal] and which I should delete
before I upload it.
```

## A 10-minute setup checklist

- [ ] Turn training off in the assistant you use (table above).
- [ ] Open the memory settings and delete anything you would not want repeated.
- [ ] Use one business login for the shop, or a team plan, so staff are not using personal accounts for client data.
- [ ] Turn on two-factor authentication for that login.
- [ ] Remove former staff from shared workspaces the day they leave.
- [ ] Review which connectors (email, drive, calendar) are switched on; turn off any you do not use.
- [ ] Add one line to your client intake or privacy notice (wording below).
- [ ] If an AI tool records calls, check the consent rule for your state: [../risks-and-compliance/call-recording-consent.md](../risks-and-compliance/call-recording-consent.md).

Suggested notice line, to adapt (not legal advice). Publish only sentences that are true in your shop:

> "We use software tools, including AI-assisted tools, to schedule appointments and draft messages. We do not sell your information. A person reviews messages about your pet's care."

Several states have comprehensive consumer privacy laws, most with revenue or record-count thresholds that a single grooming shop usually falls below, and California's rules are the broadest. Thresholds and state lists change yearly, so check [../risks-and-compliance/privacy-and-client-data.md](../risks-and-compliance/privacy-and-client-data.md) and your state attorney general's site. Canadian shops fall under PIPEDA and provincial law regardless of size (unsourced; verify locally).

## Third-party AI tools: five questions before you connect one

An AI receptionist, chat widget or marketing tool will hold more client data than your chat assistant does. Ask the vendor, in writing:

1. Do you use my clients' data or call recordings to train models, yours or anyone else's?
2. Which AI providers do you send data to?
3. How long do you keep call recordings and transcripts, and can I delete them?
4. If I cancel, can I export my data and will you delete your copy?
5. Who at your company can listen to or read my clients' conversations?

A vendor that cannot answer these in a short email is not ready for your client list.

## What privacy mistakes cost

- **Trust.** Grooming is a relationship business built on repeat visits. A client who feels their details were handled carelessly does not complain; they stop booking. One lost six-week client at $75 is about $650 a year.
- **Staff departures.** A groomer who leaves with the client list in a personal AI account's history has a ready-made marketing file. This is the most likely real-world loss for a salon (author's judgement).
- **Regulatory.** Small shops rarely meet state privacy-law thresholds, but texting and call-recording violations have per-message and per-call penalties: see [../risks-and-compliance/cost-of-getting-it-wrong.md](../risks-and-compliance/cost-of-getting-it-wrong.md).

## How a groomer makes money with this

1. **Privacy done once removes the reason to hesitate.** Owners who are unsure what is safe either avoid AI entirely or paste everything. Ten minutes on the checklist lets you use exports for rebooking and lapse analysis with a clear conscience, and that analysis is where the revenue is (see [revenue-impact.md](revenue-impact.md)).
2. **Protect the client list, your main asset.** For a 3-groomer salon with 900 active clients at roughly $450 a year each, the list represents about $400,000 of annual revenue. A team plan at about $20-$30 a seat and same-day offboarding is cheap insurance against it walking out in someone's chat history (unsourced estimate).
3. **Use minimized exports.** Once the list is cut to opted-in clients, first name, pet name and last visit date is all a rebooking campaign needs. Less data in means less to explain later.
4. **Say it plainly to clients.** The one-line notice and a human-reviews-it promise turn AI from a worry into a non-issue. See [../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/_overview.md](../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/_overview.md).
5. **Vet vendors with the five questions** before paying for any tool that touches calls or client records.
