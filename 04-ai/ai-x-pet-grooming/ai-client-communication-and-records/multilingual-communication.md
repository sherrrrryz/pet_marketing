---
title: Multilingual client communication — where AI translation works and where it does not
domain: ai
type: ai-client-communication-and-records
angle: multilingual-communication
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, report-cards-and-post-groom-messages.md, client-faq-knowledge-base.md, tools-and-vendors.md, ../ai-hiring-and-staffing/_overview.md, ../../ai-x-marketing/generative-copywriting/_overview.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/text-and-dm-templates.md, ../../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Multilingual client communication

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Is this worth doing in your market?

About 74.2 million people in the US, 22.9% of those aged 5 and up, speak a language other than English at home, and 44.9 million of them speak Spanish, per 2025 survey figures summarized by [USAFacts](https://usafacts.org/answers/how-many-people-speak-a-language-other-than-english-at-home/country/united-states/). About 61.5% of Spanish speakers say they speak English "very well" ([USAFacts](https://usafacts.org/explainers/how-many-people-speak-each-language-at-home/language/spanish/)), so well over a third speak it less than very well. Many of those may prefer Spanish for anything that matters.

Pet ownership is not lower in that group overall: 66% of Hispanic adults own a pet versus 68% of White adults ([Pew Research, 2023](https://www.pewresearch.org/short-reads/2023/07/07/about-half-us-of-pet-owners-say-their-pets-are-as-much-a-part-of-their-family-as-a-human-member/)). Ownership is lower among foreign-born, Spanish-dominant Latinos, about 48% in older Packaged Facts data reported by [Freedonia](https://www.freedoniagroup.com/blog/hispanic-pet-owners-chart-a-different-course).

A quick local test before investing any time:

1. Look up your ZIP code's "language spoken at home" on data.census.gov. If one non-English language is above roughly 10% of households, it is worth doing (threshold is an unsourced rule of thumb).
2. Count how often in the last month a client handed the phone to a child or relative to translate. More than twice a month means misunderstandings are likely.
3. Check whether any groomer within 5 miles advertises "Se habla español" or the local equivalent. If none does, this is a cheap differentiator.

## What machine translation is good at, by evidence

Medical researchers have tested this more carefully than anyone, on patient instructions:

| Study | Finding |
|---|---|
| Google Translate on emergency discharge instructions, 2019 | 92% of sentences accurate in Spanish, 81% in Chinese; about 2% of Spanish and 8% of Chinese sentences had potential for significant harm ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6450297/)) |
| Google Translate, 400 instructions across languages, 2021 | Meaning kept in 82.5% overall; Spanish 94%, Chinese 81.7%; authors said not to rely on it for patient instructions ([PubMed](https://pubmed.ncbi.nlm.nih.gov/33674922/)) |
| ChatGPT-4 vs Google Translate | Both at 90% or better sentence accuracy for Spanish and Chinese, weaker for Russian; ChatGPT-4 generally more accurate ([J Med Artif Intell](https://jmai.amegroups.org/article/view/9019/html)) |
| Neural translation vs professional translators, 2025 | Comparable for Spanish in some respects; consistently worse for Chinese, Vietnamese and Somali ([JAMA Network Open](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2839035)) |

What that means for a groomer:

- **Spanish, routine messages:** good enough to send after a quick sanity check.
- **Chinese, Vietnamese, Korean, Tagalog, Russian and others:** fine for reminders and pickup texts; have a fluent person check anything that matters.
- **In those studies about one Spanish sentence in 12 to 16 was off, and nearly one Chinese sentence in five.** In a reminder that is usually harmless. In a matted-coat consent or an injury explanation it is not.

Grooming vocabulary is a specific weak spot. "Sanitary trim", "teddy bear head", "de-shed", "dematting", "hand stripping" and "quick" (of a nail) have no standard translation and get rendered literally. Fix this with a glossary (below).

## Traffic-light rule

| Level | Message types | How to produce |
|---|---|---|
| Green: AI translate and send | Appointment reminder, ready for pickup, directions, hours, thank-you, review request | Pre-translated templates with merge fields |
| Yellow: AI translate, send bilingual | Report cards, home-care tips, price quotes, policy explanations, add-on suggestions | AI draft; send the translation with the English below it |
| Red: human check required | Matted-coat release, service agreement, vaccination policy, incident or injury message, refusal of service, anything with money in dispute | Fluent staff member, a paid translator for the fixed documents, or a phone call with a trusted interpreter |

The color covers translation only. A quote, add-on or rebook offer sent by text also needs marketing consent, in any language ([rule](report-cards-and-post-groom-messages.md#when-the-card-may-offer-a-slot)).

Sending yellow messages bilingually is the cheapest safety device there is: a bilingual family member can spot a bad translation, and you have a record of what you meant.

## Set up once: the glossary and the templates

**Step 1. Build a glossary with a fluent person.** Twenty terms is enough. Pay a bilingual groomer, bather or client $50 for half an hour if nobody on staff is fluent.

| English | Spanish (example; confirm with a local speaker) |
|---|---|
| Full groom | Corte y baño completo |
| Bath and tidy | Baño y retoque |
| Matted / matting | Enredado, con nudos pegados a la piel |
| Shave-down | Rapado / corte muy corto |
| Nail trim / grinding | Corte de uñas / limado |
| De-shed treatment | Tratamiento para la muda (reducir el pelo suelto) |
| Sanitary trim | Corte higiénico |
| Deposit / no-show fee | Depósito / cargo por no presentarse |

Usage varies by country of origin. "Peluquería canina" and "estética canina" are both in use; ask your own clients which they say.

**Step 2. Give the assistant the glossary and this prompt:**

```
Translate the groomer's message into [Latin American Spanish] for a pet
owner. Use the glossary terms exactly. Keep it as short and warm as the
English. Use "usted" unless I say otherwise. Keep names, dates, times and
prices unchanged. Do not add or drop any fact. If the message is about a hurt,
ill or dead pet, a bite or a complaint, first tell me to phone the owner with a
fluent speaker, and not to wait for a text.

Then: (1) translate your Spanish back into English literally so I can check
it, and (2) list any phrase you were unsure of.

Glossary: ...
Message: ...
```

The back-translation is your check when you cannot read the language. If the back-translation says something you did not mean, do not send.

**Step 3. Pre-translate the ten green templates once** and save them as saved replies in your grooming software, tagged ES (or ZH, VI). Have the fluent person approve them. After that, routine messages in a second language need no translation step.

Example green templates in Spanish (have a fluent speaker confirm before use):

> Hola {owner}, le recordamos la cita de {pet} mañana a las {time} en {salon}. ¿Algún cambio de salud, o alguna mordida, desde la última visita? Si {pet} está enfermo/a o herido/a, llame a su veterinario ahora y avísenos; no hay ningún cargo. Si todo está bien, responda SÍ para confirmar. Gracias.

> Hola {owner}, {pet} ya está listo/a y quedó muy bien. Puede recogerlo/a antes de las {time}. Total: ${amount}.

**Step 4. Mark the language on the client record** ("Language: ES, prefers text") so every staff member and every automation uses it.

## At the counter and on the phone

- **Live conversation:** Google Translate's Live translate mode handles back-and-forth speech in more than 70 languages ([Google](https://blog.google/products/translate/language-learning-live-translate/)), and Google announced a newer Gemini-based live translation model rolling out to the app in June 2026 ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-3-5-translate/?linkId=62248424)). Pricing was not confirmed in search results (unverified — check the app). Apple's built-in Translate app has a conversation mode as well (from model knowledge; languages unverified).
- **Use it for the consult**, and show the owner photos of lengths rather than describing them. Photos are language-free. Point at a picture, point at the dog, confirm with a thumbs up.
- **Salon noise hurts live translation** as it hurts dictation. Step to the door.
- **Phone calls:** an AI receptionist that takes calls in Spanish is a separate decision; see [ai-receptionist-and-phone](../ai-receptionist-and-phone/_overview.md).

## Documents

Translate your service agreement and matted-coat release once, professionally. A certified translation of a one-page form typically runs $25-$75 (unsourced estimate). Keep the English version as the signed, governing document and attach the translation.

Legal note, two lines: California Civil Code § 1632 requires a translated copy of certain listed contract types when the deal is negotiated primarily in Spanish, Chinese, Tagalog, Vietnamese or Korean ([statute](https://california.public.law/codes/ca_civ_code_section_1632)). The listed categories are mostly credit, vehicle, lease and similar contracts; whether a grooming agreement is covered was not confirmed, so ask a California lawyer if you sign clients up in those languages. Other states: check locally.

## Staff, not only clients

The same setup works inward. Many salons have bathers whose first language is not English. Translate the closing checklist, the dryer safety rules and the "tell me immediately if" list, and have a fluent person verify the safety items. See [ai-staff-training-and-sops](../ai-staff-training-and-sops/_overview.md).

## What not to promise

Do not put "Se habla español" on the door if nobody does. "Mensajes y recordatorios en español" (messages and reminders in Spanish) is honest and still sets you apart. A client who arrives expecting a Spanish-speaking groomer and meets a phone app feels misled.

## Worked example

Home-based solo groomer, 5 dogs a day at $70, in a ZIP where 25% of households speak Spanish at home. She has two Spanish-preferring clients today, both referred by the same family.

- Setup: 1 hour with a bilingual client to build the glossary and approve 10 templates, paid with a free bath ($45 value).
- She adds "Recordatorios y mensajes en español" to her Google Business Profile description and booking page.
- If that brings 3 new recurring clients in a year at $70 every 6 weeks (8.7 visits a year once they are on the cycle): 3 x 8.7 x about $65 after supplies and card fees = about $1,700 a year if she has room for them, plus their referrals (unsourced estimate; the 3 is an assumption, not a benchmark).

The payoff depends entirely on local demand. In a ZIP with 3% non-English households, skip this file.

## How a groomer makes money with this

- Check your ZIP's language data and your own last month of awkward handovers before doing anything.
- Spend one hour and about $50 on a glossary and ten approved templates. Routine messages then need no translation work.
- Send report cards and quotes bilingually; keep consent forms and incident conversations with a human who is fluent.
- Record language preference on the client file.
- Advertise exactly what you offer, in that language, on your Google profile and booking page.
