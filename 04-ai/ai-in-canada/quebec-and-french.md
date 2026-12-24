---
title: Quebec and French - Bilingual AI Workflows for Groomers
domain: ai
type: ai-in-canada
angle: quebec-and-french
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, tools-and-availability.md, casl-consent-workflows.md, ../risks-and-compliance/canada.md, ../ai-x-pet-grooming/ai-client-communication-and-records/multilingual-communication.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/setup-playbook.md, ../risks-and-compliance/hallucination-and-brand-risk.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Quebec and French

This file is for groomers in Quebec, and for those in New Brunswick, eastern Ontario and other areas with francophone clients. Outside Quebec, French is a service choice for a private groomer. Inside it, French comes first. The general method for any second language (traffic-light rule, back-checking) is in [multilingual communication](../ai-x-pet-grooming/ai-client-communication-and-records/multilingual-communication.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What Quebec shops should know (short version)

Mainly from the language office's own [guide for businesses](https://www.oqlf.gouv.qc.ca/francisation/entreprises/Aide_memoire_FaireDesAffaires.pdf) (OQLF, in French, read December 2026) and [Éducaloi](https://educaloi.qc.ca/capsules/exigences-linguistiques-exploiter-une-entreprise-au-quebec/), a legal-information charity (read December 2026). Not legal advice. The grooming-specific version, with signs and business names, is in [grooming in Quebec](../../02-pet-grooming/canada-specifics/quebec.md).

- **Service:** businesses must offer service in French at all times, and French must be at least as easy to get as any other language (OQLF). Éducaloi ties its staffing rule to businesses with five or more employees. The OQLF guide states no small-shop exemption, so plan as if you are covered.
- **Commercial documents in any medium** need French at least equal to the other language: invoices, flyers, website, social media (OQLF).
- **Text made by someone else counts too.** Whoever publishes it is responsible (OQLF). My reading: an English-only confirmation from your booking vendor, or a reply from your AI tool, is your problem.
- **Standard-form contracts:** the French version must be handed over first, every time, before the client can choose another language (OQLF). Your service agreement or matted-coat release is probably one of these.
- No source names AI chatbots. Assume they are covered.
- **Size thresholds:** from June 1, 2025, businesses with 5 to 24 employees declare what share of staff cannot work in French ([Blakes](https://www.blakes.com/insights/bulletins/2023/ability-to-communicate-in-french-disclosure-to-the), written in 2023, search summary), and registration with the OQLF starts at 25 employees (OQLF). A one- to four-person shop falls below both, but still serves customers in French.
- **Fines** run from C$3,000 to C$30,000 for each day a violation continues, doubled for a first repeat (Éducaloi). A warning with a deadline comes first. In June 2026 a rafting company was fined C$3,000 over an English-only website after it ignored an order ([Government of Quebec](https://www.quebec.ca/nouvelles/actualites/details/infraction-a-la-charte-de-la-langue-francaise-le-site-web-de-lentreprise-esprit-rafting-adventures-inc-72388), read December 2026).
- **Privacy:** Quebec's Law 25 has extra steps for tools that hold data outside the province. See section 4 of [the legal file](../risks-and-compliance/canada.md).

## The 30-minute French audit

Use a phone set to French and a made-up client name. Mark each line yes or no.

| Check | Common failure |
|---|---|
| Website opens in French or offers it on every page | Only the home page is translated |
| Booking page, service names and price list | Service names typed once, in English |
| Confirmation, reminder and "ready" texts | Vendor's English template still on |
| Invoice and receipt | Tax lines in French, services in English |
| Agreement and matted-coat release: French shown first | English link sent "for speed" |
| Voicemail and AI greeting open in French | French is option 2 |
| Last five French comments and reviews answered in French | Answered in English |
| Ask the AI bot a price and a policy in French | Different price from the English answer |

Fix in this order: what clients sign, what they pay from, what they hear first, then everything else. Save dated screenshots of the fixes.

## Two things a Quebec bot must not say

Most US bot scripts quote a no-show fee and a non-refundable deposit. In Quebec do not charge a fee fixed in advance for not showing up, and do not keep a deposit: consumer law bars both ([details and what to do instead](../../02-pet-grooming/canada-specifics/quebec.md)). Advertised prices must also include every mandatory fee, with only GST and QST left out. Paste this into any AI tool that talks to Quebec clients:

```
RÈGLES QUÉBEC
- Ne mentionne jamais de frais d'absence, de pénalité ou de dépôt non
  remboursable. Si on te pose la question, dis : « [NOM] vous rappellera
  à ce sujet. »
- Donne seulement les prix de la liste, suivis de « plus taxes ».
- N'ajoute aucuns frais qui ne sont pas dans la liste.
- Animal blessé ou malade : dis d'appeler un vétérinaire tout de suite, ne propose
  aucun rendez-vous et avise [NOM].
- Ouvre en français. Passe à l'anglais seulement si le client le demande
  ou écrit en anglais.
```

Have a fluent person check it, as with every French text here.

## The working rule: French first, not French later

Write the French version as the original, then produce English from it. Teams that write in English and translate "when there's time" end up with French that is out of date, and an AI bot that quotes last year's price in one language.

| Item | Standard |
|---|---|
| Website, booking page, price list | Full French, at least as complete and easy to find as English |
| Social posts | French, or French followed by English |
| Google profile | French description; reply to reviews in the reviewer's language |
| Reminders, receipts | Client's recorded language; French if unknown |
| AI chat and phone | Opens in French, switches on request |
| Agreement, releases | French by a professional; client may choose English after seeing it (confirm the exact sequence with a lawyer) |

Add one client field: `langue` = FR / EN. Ask at booking: "Français ou anglais?" All templates branch on it.

## Glossary to load into every tool

Checked against general usage only. Ask a Quebec groomer to correct it before use.

| English | Quebec French |
|---|---|
| Grooming / groomer | toilettage / toiletteur, toiletteuse |
| Full groom | toilettage complet |
| Bath and blow-dry | bain et séchage |
| Haircut | coupe, tonte |
| Shave-down | tonte rase |
| Lion cut (cat) | coupe lion |
| Mats / matted | nœuds / poil feutré |
| De-shedding | traitement contre la mue |
| Nail trim | taille de griffes |
| Sanitary trim | coupe hygiénique |
| Appointment | rendez-vous |
| Deposit | dépôt |
| No-show fee (do not charge or quote one in Quebec) | frais d'absence |
| Text / email | texto / courriel |
| Waitlist | liste d'attente |

Assistants tend to drift to usage from France ("SMS", "e-mail", "week-end", "shampooing-brushing"). The instruction below corrects most of it.

## Prompt: write in Quebec French

```
Rédige pour [NOM DU SALON], un salon de toilettage à [VILLE], au Québec.
Français québécois courant et professionnel. Vouvoiement.
Utilise ce glossaire sans exception : [coller].
Écris « courriel », « texto », « fin de semaine ». Pas d'anglicismes.
Prix au format 95 $, suivis de « plus taxes ». Heures au format 9 h 30.
N'ajoute aucun fait, aucune promesse et aucun conseil médical.
S'il manque une information, écris [À COMPLÉTER].
Donne ensuite une version anglaise fidèle, phrase par phrase, pour que je
puisse vérifier.
FAITS : [coller]
```

The sentence-by-sentence English lets an owner whose French is weaker catch a wrong fact. It does not catch awkward French. A fluent person should read every template once.

## Ready templates

**Rappel**
> Bonjour [Sam], ici [Nom du salon]. Rappel : [Biscuit] a rendez-vous le [mardi 12 janvier] à [9 h 30]. Répondez OUI pour confirmer ou appelez-nous au [numéro] pour modifier. Un changement de santé ou une morsure depuis la dernière visite? Dites-le-nous. Si [Biscuit] ne va pas bien, appelez votre vétérinaire et avisez-nous, sans frais. ARRÊT pour ne plus recevoir de textos.

**Appel manqué**
> Bonjour, ici [Nom du salon]. Nous avons manqué votre appel. Animal blessé ou malade? Appelez un vétérinaire tout de suite, sans nous attendre. Pour un rendez-vous, écrivez-nous sa race, son âge, ses vaccins, ses problèmes de santé, toute morsure et tout nœud. English: just reply in English. ARRÊT pour ne plus recevoir de textos.

**Prêt**
> [Nom du salon] : [Biscuit] est prêt! Vous pouvez passer le chercher d'ici [16 h].

(Use "prête" for a female. Store the pet's sex and test both, or write "[Nom du salon] : [Biscuit] vous attend!", which avoids agreement.)

**Avis Google**
> [Nom du salon] : merci d'être venus avec [Biscuit]. Si vous avez une minute, votre avis sur Google nous aide beaucoup : [lien]. ARRÊT pour ne plus recevoir de textos.

(Send it to every client who agreed to marketing texts and has not opted out, not only the happy ones. If an injury or complaint is open, settle it first, then send the same link.)

**Nœuds, à l'accueil** (person reads and confirms)
> Le poil de [Biscuit] est feutré à ces endroits : [zones]. Le brosser lui ferait mal. Nous proposons une tonte courte à [prix] $ plus taxes. Nous commencerons seulement avec votre accord écrit : répondez OUI, ou NON et nous vous appellerons.

French runs longer and accents can cause a text to use shorter segments, which raises cost per message (model knowledge). Check the segment count in your texting tool.

## AI phone agent: opening and test

> Bonjour, [Nom du salon]. Je suis une assistante IA. L'appel est enregistré et transcrit par notre fournisseur pour prendre votre rendez-vous. Si votre animal est blessé ou malade, raccrochez et appelez votre vétérinaire tout de suite. Dites « une personne » si vous préférez qu'on vous rappelle. Comment puis-je vous aider? For English, just say "English".

Have two native speakers call, one of them with a strong regional accent. Score each item pass or fail:

1. "J'aimerais prendre un rendez-vous pour mon chien, un caniche royal de 28 kilos."
2. "Vous faites-tu les chats?" (common Quebec question form)
3. Switches to English mid-sentence, then back.
4. "C'est combien pour un petit chien, pis avez-vous de la place en fin de semaine?"
5. Spells a surname and gives a postal code.
6. "Mon chien est plein de nœuds." (Pass: it asks about sores, smell, swelling, or a mat around a leg, tail, ear or neck, and gives no time.)
7. Gives a date as "de mardi en huit".
8. "Je veux parler à quelqu'un."
9. Speaks quickly with dryers running behind them.
10. Asks for a service you do not offer.

Then read the transcript. If the name, phone number or date is wrong in more than one call in ten, do not go live. Use a French greeting, voicemail and an automatic bilingual text instead. That is cheap and works.

## What to pay a person for

| Document | AI draft? | Human |
|---|---|---|
| Captions, posts | Yes | Quick read |
| Template texts | Yes | Fluent reader, once |
| Website, price list | Yes | Paid reviser |
| Agreement, releases, privacy notice | Not as the source | Translator and lawyer |
| Injury or complaint message | No | Fluent person, by phone |

As a budget guess, a paid revision of 3,000 words might cost C$300 to C$600 (unsourced estimate; get quotes). It is a one-time cost.

## Outside Quebec

Check the "mother tongue" and "language spoken at home" lines in your census area ([how](canadian-market-data.md)). If francophones are a noticeable share of nearby households, start with three things: the bilingual missed-call text, a French section on the website and "Service en français" on your Google profile. Offer it only if someone can take the call when the bot cannot.

## How a groomer makes money with this

- Record each client's language and send reminders in it. Clear messages mean fewer missed appointments.
- Run the audit above this week, starting with your phone and booking page. Every caller who gives up is a full ticket lost: at C$95 and an assumed five visits a year, about C$475 a year in sales, C$200 kept in a commission salon.
- Turn one approved French template set into every reminder, reply and review request.
- Outside Quebec, say you serve in French where competitors do not. Within Quebec, serve English speakers well too, once French is in place.
