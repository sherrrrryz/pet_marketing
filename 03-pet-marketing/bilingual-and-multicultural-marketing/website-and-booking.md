---
title: "Second-language website and booking path"
domain: pet-marketing
type: bilingual-and-multicultural-marketing
angle: website-and-booking
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [google-profile-and-search.md, spanish-copy-bank.md, ../website-and-online-booking-conversion/_overview.md, ../website-and-online-booking-conversion/online-booking-flow.md, ../../05-lead-conversion/general/calling-texting-compliance/consent-language-templates.md]
sourcing: mixed
last_updated: 2026-12-24
---

# A second-language page that leads to a booking

A translated home page that ends in an English-only form is a dead end. Build the short path first and make every step work.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Translate in this order

| Order | Item | Why |
|---|---|---|
| 1 | One landing page: services, prices, area, hours, how to book | Answers the first questions |
| 2 | Booking form and confirmation | Where people drop out |
| 3 | Reminder, ready-for-pickup and running-late texts | Prevents no-shows |
| 4 | Matting, health and price consent | Safety and proof |
| 5 | Vaccine, late and cancellation rules | Must match the English |
| 6 | Pickup and home-care note | Drives the next booking |
| Later | Blog posts, full site | Little effect on bookings |

## Page setup that search engines understand

Google's guidance for sites in several languages ([Google](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)):

- Give each language its own address, such as `/es/` or `/fr/`, rather than swapping text with a cookie.
- Do not redirect visitors automatically on a guess about their language. Link the versions so people can choose.
- Keep one language per page. Google works out the language from the visible text, and side-by-side translations make that harder.
- Translate the main content, not just menus and footers.

Then add `hreflang` tags. Every version must list itself and all the others, and each must point back or the tags are ignored. `es` and `fr-CA` are valid codes; `es-419` is not supported ([Google](https://developers.google.com/search/docs/specialty/international/localized-versions)).

```html
<link rel="alternate" hreflang="en" href="https://example.com/grooming/" />
<link rel="alternate" hreflang="es" href="https://example.com/es/peluqueria-canina/" />
<link rel="alternate" hreflang="x-default" href="https://example.com/grooming/" />
```

Label the switch with the language's own name, "Español" or "Français". A flag stands for a country, not a language.

## Machine translation

Use it for a first draft only. Google lists mass-produced pages made by automated steps such as translating, with little added value, as spam ([Google](https://developers.google.com/search/docs/essentials/spam-policies)). One useful, checked page is not that. The bigger danger is meaning: a tool may turn "groom" into *novio*, a bridegroom.

**Checking routine**

1. A fluent local speaker reads the page without seeing the English and tells you what it says.
2. Compare that with the English for five things: price, what happens to the coat, risks, what the client agrees to, how to say no.
3. Check every number, date and "may", "will", "only", "not" and "before".
4. Write the checker's name and the date on the file.
5. When the English changes, take the other version down until it is updated.

Pay the checker. Budget roughly $400 to $900 for a starter kit of about 2,000 words including review (unsourced estimate).

## Page outline with Spanish copy

Have a fluent local speaker check all Spanish before you publish it.

| Block | English | Spanish |
|---|---|---|
| Headline | Dog grooming in [City], with service in Spanish | Peluquería canina en [Ciudad], con atención en español |
| Proof | You will see the price and approve it before we start. | Usted verá el precio y lo aprobará antes de que empecemos. |
| Price | Full groom from $[X]. The final price depends on size, coat and condition. | Servicio completo desde $[X]. El precio final depende del tamaño, del pelaje y de su estado. |
| Same price | Our prices are the same in every language. | Nuestros precios son los mismos en todos los idiomas. |
| Button | Book an appointment | Reservar una cita |
| Limits | We speak Spanish Tuesday to Friday. At other times, send a message and we will reply in Spanish by the next business day. If your pet is hurt or unwell, please call your vet or an emergency vet now. | Atendemos en español de martes a viernes. En otros horarios, envíenos un mensaje y le responderemos en español a más tardar el siguiente día hábil. Si su mascota está herida o enferma, llame ahora a su veterinario o a un veterinario de urgencias. |

Be exact about availability. "Se habla español" with nobody to answer costs more trust than saying nothing. If one groomer speaks Spanish on two days, say which days.

## Booking software

Ask the vendor, then test on a phone set to the other language:

- [ ] Can service names, questions and buttons all be shown in the language?
- [ ] Who chooses the language: you, the client or the browser?
- [ ] Are confirmation and reminder texts editable per client?
- [ ] Can you store a preferred language on the client record?
- [ ] Is the consent version stored with the signature?

As one example, a Square staff reply said a seller cannot force the booking site's language: it uses the dashboard setting and switches to match the visitor's device or browser ([Square community](https://community.squareup.com/t5/Using-Square/How-to-control-the-language-of-the-client-facing-appointment/td-p/171436)). The thread dates from 2020 to 2022, so check the current behavior. Even then, service names you typed in English may stay English; write both, such as "Bath and nails / Baño y uñas".

**If the software cannot do it**, link the page to a short form instead: name, phone, pet, breed or size, last groom, age, any bites, health problems or missed vaccines, preferred language, best time. Promise a reply time and keep it. Do not ask people to send card details in a message.

**Preferred-language question, shown to every client**

> English: Which language do you prefer for calls and messages? ☐ English ☐ Spanish ☐ Other: ____
>
> Spanish: ¿Qué idioma prefiere para las llamadas y los mensajes? ☐ Inglés ☐ Español ☐ Otro: ____

A language choice is not permission to send offers. Marketing texts need their own unticked box in the same language ([copy bank](spanish-copy-bank.md)).

## Notices must match the claim's language

The Federal Trade Commission's policy is that required disclosures should appear in the language of the ad's target audience ([16 CFR 14.9](https://www.law.cornell.edu/cfr/text/16/14.9)). If the offer is in Spanish, put its limits in Spanish beside it. Not legal advice.

## Launch test

Ask someone who prefers the language to book a pretend appointment on their phone. Time it, note every English word that stopped them, and fix those first.

Track page visits, form starts, bookings and completed first visits by page language. Do not judge the page on visits alone.

## How a groomer makes money with this

- Publish one page and one working form before translating anything else.
- State days and reply times you can keep, so the first contact becomes a booking.
- Show the same prices in both languages, with the same limits beside them.
