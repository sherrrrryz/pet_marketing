---
title: Spanish-language and WhatsApp-first lead capture
domain: ai
type: ai-lead-capture-chat-and-dm
angle: bilingual-and-spanish-lead-capture
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - knowledge-base-and-prompts.md
  - conversation-design-and-scripts.md
  - handoff-and-lead-qualification.md
  - meta-business-agent-setup.md
  - instagram-facebook-and-whatsapp-dm.md
  - ../../ai-x-pet-grooming/ai-client-communication-and-records/multilingual-communication.md
  - ../../ai-x-pet-grooming/ai-receptionist-and-phone/vendor-comparison.md
  - ../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/whatsapp.md
  - ../../../03-pet-marketing/pet-owner-demographics-and-spending/
sourcing: mixed
last_updated: 2026-12-24
---

# Spanish-language and WhatsApp-first lead capture

This file covers the first contact: a new client who writes in Spanish, or who prefers WhatsApp. Reminders, report cards, the glossary and consent forms for existing clients are in [multilingual-communication](../../ai-x-pet-grooming/ai-client-communication-and-records/multilingual-communication.md).

**Have a fluent speaker check every Spanish line below before you use it.** The scripts were drafted by AI and have not been reviewed by a native speaker. Word choice also varies by country: "peluquería canina" and "estética canina" are both used.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Is there demand? What the data supports

| Fact | Source | Caution |
|---|---|---|
| 56% of Hispanic adults use WhatsApp, against 24% of White and 40% of Black adults | [Pew fact sheet](https://www.pewresearch.org/internet/fact-sheet/social-media/markdown), survey of January to June 2026 | Using the app is not the same as wanting to book a groom on it |
| Hispanic pet owners grew from 11.4 million in 2007 to 20.4 million in 2016; ownership rose from 40% to 55% | Packaged Facts, via [Freedonia](https://www.freedoniagroup.com/blog/hispanic-pet-owners-chart-a-different-course) | Ten years old; [a later count](https://theshelbyreport.com/2025/06/18/multicultural-pet-owners-packaged-facts/) was about 22 million in 2018 |
| In 2016, 48% of foreign-born, Spanish-dominant Latinos owned pets, against 64% of highly acculturated Latinos | Same | Those most likely to need Spanish were less likely to own a pet |
| Among Latino pet owners 79% had dogs (75% of others), and 16% of Latino dog owners had a dog under eight pounds (10% of others) | Same | Useful for your price examples, not proof of grooming spend |
| In a study of Latino pet owners, 42% wanted written information in Spanish even though they were proficient in English | Landau et al., 2016, via [dvm360](https://www.dvm360.com/view/increasing-veterinary-access-by-mitigating-language-barriers) | Veterinary, not grooming; read secondhand |

Sources disagree on the overall rate. The dvm360 article gives 36% to 38% ownership from the 2016 study, and a 2023 Pew figure of 66% is quoted elsewhere in this knowledge base, from a page we could not open. We found **no study of Spanish-speaking clients and grooming**. National data cannot tell you about your street, so use your own:

1. Look up "language spoken at home" for your ZIP on data.census.gov.
2. Look through three months of messages. How many were in Spanish, or in English that was clearly hard work?
3. For two weeks ask new clients, "Text or WhatsApp?" and "¿Inglés o español?"

If fewer than about one inquiry in twenty is in Spanish (unsourced rule of thumb), let your agent reply in the customer's language and skip the rest.

## Build a Spanish fact sheet instead of translating on the fly

An agent working from an English sheet will choose its own words for "sanitary trim" and "dematting", possibly differently each time. Give it approved wording.

1. Finish the English fact sheet in [knowledge-base-and-prompts.md](knowledge-base-and-prompts.md).
2. Translate it with the prompt below in ChatGPT, Claude or Gemini.
3. Pay a fluent person to read it for 30 minutes, ideally someone who has a dog groomed. About $50 is fair (unsourced estimate).
4. Load both versions, with the same date on each. Any price change goes into both the same day.

```
Translate this dog grooming fact sheet into Latin American Spanish for pet
owners in [CITY, STATE]. Use "usted". One fact per line, same order as the
English. Keep prices, times, phone numbers, links and business names
unchanged. Do not add, soften or drop anything. Use these terms exactly:
[PASTE YOUR GLOSSARY].
Then give me two lists: (1) a literal English back-translation of every line
about price, vaccines, bites, hurt or ill pets, matting, deposits or cancellation; (2) every term a
pet owner from Mexico, Central America, the Caribbean or South America
might read differently.
[PASTE FACT SHEET]
```

Add to the agent's instructions:

```
If the customer writes in Spanish, reply in Spanish using ONLY the Spanish
fact sheet wording. Use "usted". If they mix languages, reply in the one
they used most. All safety rules apply in Spanish too: if a pet is hurt or ill, say "Llame
ahora mismo a su veterinario" and offer no time, even if the sheet has no line for it.
Never comment on their language. If you hand off, tell them
in Spanish who will reply, in what language, and when. Write the handoff
note to staff in English and paste the customer's original words below it.
```

## Scripts for the ten most common questions

Replace the brackets. Every Spanish line needs a fluent check.

**0. Opening**
- EN: Hi, I'm [SALON]'s AI assistant. I can help with prices, services and booking. If your dog is hurt or unwell, please call your vet now, don't wait for us. If not, what breed is your dog?
- ES: Hola, soy el asistente de inteligencia artificial de [SALON]. Puedo ayudarle con precios, servicios y citas. Si su perro está herido o enfermo, llame a su veterinario ahora, no espere nuestra respuesta. Si no, ¿de qué raza es su perro?

**1. How much is a groom?**
- EN: A full groom for a [SIZE] dog is usually $[X–Y]. It includes bath, drying, haircut, nails and ears. The final price is confirmed at drop-off, before we start.
- ES: El servicio completo para un perro [TAMAÑO] suele costar entre $[X] y $[Y]. Incluye baño, secado, corte de pelo, uñas y limpieza de oídos. El precio final se confirma al dejar a su perro, antes de empezar.

**2. When was the last groom?**
- EN: When was the last professional groom, and does the coat have any knots?
- ES: ¿Cuándo fue la última vez que lo llevó a una peluquería canina? ¿Tiene nudos en el pelo?

**3. My dog is matted**
- EN: Please send a photo. If the knots are tight to the skin, a very short cut may be the kindest option. [GROOMER] will explain the options and the price before starting. If you see sores, swelling or a bad smell, or a knot is tight around a leg, tail, ear or neck, please see your vet first.
- ES: Por favor, envíenos una foto. Si los nudos están muy pegados a la piel, un corte muy corto puede ser lo mejor para su perro. [GROOMER] le explicará las opciones y el precio antes de empezar. Si ve llagas, hinchazón o mal olor, o si un nudo aprieta una pata, la cola, una oreja o el cuello, llévelo primero al veterinario.

**4. What vaccines do you need?**
- EN: We need proof of a current rabies vaccine. You can send a photo of the certificate.
- ES: Necesitamos un comprobante de la vacuna contra la rabia vigente. Puede enviarnos una foto del certificado.

**5. Do you have anything this week?**
- EN: New clients are booking about [X] weeks out. First, how old is your dog, are vaccines current, and any health problems or bites? [OWNER] reads your answers and sends you times. Would you like to be on our cancellation list?
- ES: Para clientes nuevos, tenemos citas en unas [X] semanas. Primero, ¿qué edad tiene su perro, tiene las vacunas al día, y ha tenido problemas de salud o ha mordido a alguien? [OWNER] lee sus respuestas y le envía horarios. ¿Quiere que lo anotemos en la lista de espera por si se cancela una cita?

**6. My puppy's first visit**
- EN: We see puppies from [X] weeks, once they have had [VACCINES]. The first visit is short and gentle and costs $[X–Y].
- ES: Atendemos cachorros a partir de las [X] semanas, cuando ya tienen [VACUNAS]. La primera visita es corta y tranquila, y cuesta entre $[X] y $[Y].

**7. Where are you? / Do you come to my home?**
- EN: We are at [ADDRESS]. / We are a mobile groomer and come to your home. What is your ZIP code?
- ES: Estamos en [DIRECCIÓN]. / Somos una peluquería canina móvil y vamos a su domicilio. ¿Cuál es su código postal?

**8. How long does it take?**
- EN: Usually [X–Y] hours. We will message you when your dog is ready.
- ES: Normalmente entre [X] y [Y] horas. Le avisaremos por mensaje cuando su perro esté listo.

**9. My dog is nervous or has bitten**
- EN: Thank you for telling us. [OWNER] looks at each case personally and will reply by [TIME]. What bothers him most: nails, face or the dryer?
- ES: Gracias por avisarnos. [OWNER] revisa cada caso personalmente y le responderá antes de [HORA]. ¿Qué le molesta más: las uñas, la cara o la secadora?

**10. Is there a deposit?**
- EN: Yes, $[X] for new clients, applied to your groom. If you cancel with less than [24] hours' notice, [OWNER] decides whether we keep it, under the policy you agreed to in writing. The first time is waived, and we never keep it if your pet is ill or has died.
- ES: Sí, pedimos un depósito de $[X] a los clientes nuevos, que se descuenta del total. Si cancela con menos de [24] horas de anticipación, [OWNER] decide si lo retenemos, según la política que usted aceptó por escrito. La primera vez no se cobra, y nunca lo retenemos si su mascota está enferma o ha fallecido.

**Health question** (never answered by the agent)
- EN: That is a question for your veterinarian. If your dog is struggling to breathe, has collapsed, is having a seizure, cannot stand, is bleeding or has a hurt eye, call your vet or [EMERGENCY VET, PHONE] now.
- ES: Eso debe consultarlo con su veterinario. Si a su perro le cuesta respirar, se desmayó, tiene convulsiones, no puede ponerse de pie, está sangrando o tiene un ojo lastimado, llame ahora mismo a su veterinario o a [VETERINARIO DE URGENCIAS, TELÉFONO].

## When a bilingual person must take over

| Situation | Why a bot or app is not enough |
|---|---|
| Matted coat, shave-down or any signed release | Consent has to be understood |
| Bite history, medical condition, very old dog | The follow-up questions matter |
| Injury, complaint, refund, disputed fee | Tone matters, and the messages may be read by an insurer. If the pet may be hurt or unwell, the bot first says to call a vet now |
| The customer asks for a person, or repeats a question | The agent has already failed |
| The customer sends long voice notes | The agent may not be able to read them; test yours |

If nobody on staff speaks Spanish, line up one named person in advance: a bilingual groomer, a relative you trust with client details, or a paid phone interpreter. Do not ask a client's child to explain a surcharge or a skin injury.

Honest handoff wording:

- EN: [OWNER] will reply by [TIME]. She speaks English and uses a translator for Spanish. If you prefer a call in Spanish, tell us a good time and we will arrange one.
- ES: [OWNER] le responderá antes de [HORA]. Ella habla inglés y usa un traductor para el español. Si prefiere una llamada en español, díganos a qué hora le conviene y la organizamos.

Advertise "Se habla español" only if someone does.

## If clients prefer WhatsApp

Setup, greeting wording and link format are in the [WhatsApp guide](../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/whatsapp.md). For Spanish-speaking clients, add three things:

1. A link with the first message already written: "Hola, quisiera una cita para mi perro."
2. The greeting in both languages, Spanish first if most of your WhatsApp clients use it.
3. Meta Business Agent, only if your account has it and Spanish works on your number. Supported languages depend on the phone number; see [meta-business-agent-setup.md](meta-business-agent-setup.md).

For Spanish-speaking AI phone agents, see the [voice vendor comparison](../../ai-x-pet-grooming/ai-receptionist-and-phone/vendor-comparison.md).

## Test before you launch

Ask your fluent reviewer to message the bot as a client for ten minutes: a price, a matted dog, a bite, an ear problem, a cancellation, one message mixing both languages, one with no accents and typos. Any wrong answer on price, vaccines or deposit stops the launch.

## Worked example (hypothetical)

A salon gets 10 Spanish-language inquiries a month and books 15% of them, because replies are slow and short. Suppose approved Spanish answers lift that to 35%. That is 2 extra new clients a month. Using the $368 12-month revenue and 42% margin from [revenue-impact.md](revenue-impact.md), each month's group is worth $736 in revenue and about $309 in contribution, against a one-time cost near $50.

## How a groomer makes money with this

1. Count Spanish-language inquiries for the last three months before building anything.
2. Pay a fluent person about $50 to approve the fact sheet and the scripts above, then load them.
3. Put "Mensajes en español" on your Google profile, Instagram bio and booking page, next to the text or WhatsApp link.
4. Name your bilingual backup person now, before the first matted-coat or complaint message arrives.
5. Ask Spanish-speaking clients, all of them and without offering a reward, for an honest review in the language they prefer.
