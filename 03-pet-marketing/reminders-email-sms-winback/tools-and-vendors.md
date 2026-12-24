---
title: Tools and vendors for grooming reminders, texting and email
domain: pet-marketing
type: reminders-email-sms-winback
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [fundamentals.md, reminder-sequences.md, list-building.md, compliance-pointer.md, ../grooming-marketing-software-stack/_overview.md, ../reviews-and-reputation/_overview.md, ../marketing-budget-and-channel-mix/_overview.md, ../../02-pet-grooming/_taxonomy.md, ../../04-ai/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Tools and vendors for reminders, texting and email

Scope: only the messaging features. Full software comparison lives in `../grooming-marketing-software-stack/_overview.md`. Prices were checked in December 2026; vendors change them often, and several aggregator listings disagree with vendor pages, so confirm before buying.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Decision rule

**Use the messaging built into your grooming software first.** It already knows the appointment, the pet's name, the last visit and the interval, and the vendor handles carrier registration of your texting number. Add a separate email tool only for newsletters if the built-in one is weak. Add a standalone texting tool only if you have no grooming software at all.

## Grooming software: what the messaging costs and includes

| Vendor | Plan and price (USD/month) | Texts included | Messaging features | Source |
|---|---|---|---|---|
| MoeGo | Basic $49; Growth $99 per van; Ultimate $159 per van; Enterprise custom | 200 SMS (Basic); 900 SMS (Growth); 900 plus unlimited automated messages (Ultimate) | Auto reminders, two-way messaging and mass text from Basic; rebook reminders within auto messages; review booster on Ultimate | [MoeGo pricing page](https://www.moego.pet/pricing) (mobile pricing shown; salon tiers differ and overage price per text is not published there) |
| DaySmart Pet (formerly 123Pet) | Basic $29; Deluxe $69; Deluxe Growth $149; Premium $199 (with DaySmart payments; $10 to $20 more without) | 500 / 1,000 / 1,000 / 2,500 texts and 1,000 / 5,000 / 10,000 / 10,000 emails | Appointment reminders on all plans; email marketing from Deluxe; two-way texting and text marketing included from Deluxe Growth, add-on below that | [DaySmart Pet pricing page](https://www.daysmart.com/pet/prices/) |
| Gingr | "Spa" tier for groomers $109/month, or $100/month billed annually | Not stated | "Client communications" and "built-in marketing tools" listed on the entry tier; text allowance and email-campaign limits are not on the page, so ask | [Gingr pricing page](https://www.gingrapp.com/pricing) |
| Pawfinity | Groom & Train $65 monthly ($60 billed annually); Royal $115 ($105) | Up to 250 complimentary credits on Royal; then $0.05 a text under 500, falling to $0.035 above 1,500, plus carrier surcharges | Two-way SMS on all plans; inbound texts free | [Pawfinity pricing](https://www.pawfinity.com/pricing) |
| Square Appointments | Free $0; Plus $49; Premium $149 per location | Appointment reminders are listed under the Free plan | Custom reminder text and confirmations need a paid plan; marketing is a separate product (below) | [Square pricing](https://squareup.com/us/en/appointments/pricing); [reminders page](https://squareup.com/us/en/appointments/features/reminders) |

Questions to ask any grooming-software vendor before relying on it for this type:

1. Is texting **two-way** (can clients reply C, and do replies land in a shared inbox)?
2. Can reminder timing be set per message (72h and 24h), and can a second reminder be limited to unconfirmed clients?
3. Is the rebook reminder driven by a **per-pet interval**, and what happens once the due date passes? MoeGo, for example, stops automatic reminders when a client becomes "lapsed" and requires a manual resend or a workflow ([MoeGo help center](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)).
4. How many texts are included, what does an extra text cost, and do automated messages count against the allotment?
5. Are consent flags stored separately for appointment and marketing messages, with timestamps?
6. Does the vendor register your number (10DLC) and is there a fee?
7. Can I filter by last-visit date, breed/coat, groomer and spend to build segments?
8. Can I export the full client list with consent fields if I leave?

## Estimating text volume

Monthly texts ≈ (appointments x reminder texts per appointment) + nudges + win-back + broadcasts + replies you send.

| Business | Appointments/mo | Reminders (x2.5 incl. confirmations and pickup) | Nudges + win-back | Broadcasts | Total |
|---|---|---|---|---|---|
| Home-based solo | 100 | 250 | 60 | 40 | ~350 |
| One mobile van | 126 | 315 (+126 on-my-way) | 70 | 50 | ~560 |
| 3-groomer salon | 320 | 800 | 200 | 150 | ~1,150 |

So a 200-text plan is too small for any full-time groomer, and a busy salon will exceed 900 to 1,000 unless automated messages are unlimited. Long messages cost more: a text over 160 characters (or 70 with an emoji) is billed as multiple segments by carriers and by API providers such as [Twilio](https://www.twilio.com/en-us/sms/pricing/us).

## Square Marketing (for groomers running on Square)

- Email: priced by subscribed contacts. Square's Canadian help page lists $20 a month up to 500 contacts, $30 to 1,000, $45 to 2,000 ([Square help](https://squareup.com/help/article/6150)). US prices differ; read them in your Square dashboard.
- Text marketing: Square's [text marketing page](https://squareup.com/us/en/software/marketing/sms) offers a 30-day free trial but shows no price. Earlier figures we recorded (about $20 to $35 a month by volume) are not on it; read the price in your Square dashboard before budgeting.

## Standalone email tools (newsletter only)

| Tool | Price | Notes | Source |
|---|---|---|---|
| Mailchimp | Free plan limited to about 250 contacts and 500 sends a month with no automations; Essentials from $13; Standard from $20 (500 contacts) | Fine for a monthly newsletter; SMS is a paid add-on on paid plans | [Mailchimp pricing](https://mailchimp.com/pricing/marketing/) and [TechRadar review, 2026](https://www.techradar.com/reviews/mailchimp) (prices and free-plan limits are from TechRadar) |
| Your grooming software's email | Included (DaySmart Deluxe and up; MoeGo workflows) | Has pet merge fields, which standalone tools lack unless you import them | See table above |

Other mainstream options (MailerLite, Brevo, Constant Contact, Klaviyo) work the same way; no pricing was verified for them in this research.

If you send from your own domain, set up SPF and DKIM (your email tool walks you through it). Gmail requires at least one of them for all senders and SPF, DKIM and DMARC for bulk senders, and expects spam complaints below 0.1% and never at 0.3% ([Google sender guidelines](https://support.google.com/a/answer/81126)). Sending a newsletter from a free @gmail.com address through a bulk tool is likely to land in spam.

## Standalone texting tools (only if you have no grooming software)

| Tool | Entry price | Source |
|---|---|---|
| SimpleTexting | From $29 a month, unlimited contacts | [DDIY comparison](https://ddiy.co/simpletexting-vs-ez-texting/), third-party; confirm before buying |
| EZ Texting | From $20 a month for under 500 contacts; $60 above that | Same |
| Twilio (developer API) | Pay per message segment plus carrier fees; third-party guides put the US base at under one cent per segment | [Twilio US SMS pricing](https://www.twilio.com/en-us/sms/pricing/us). Not practical without a developer |

Drawback: none of these know when the dog is due. You would export lists by hand. For a business doing more than about 60 appointments a month, grooming software pays for itself on reminders alone.

## Number registration (10DLC)

US carriers require business texting from normal 10-digit numbers to be registered with The Campaign Registry; unregistered messages draw extra carrier fees ([Twilio 10DLC docs](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc)) and are commonly filtered (the source we had for a February 2025 blocking date no longer opens). Grooming software vendors and tools like SimpleTexting do this for you, sometimes after asking for your EIN, website and sample messages. Sole proprietors without an EIN can register as a "sole proprietor" brand limited to one campaign and one number ([Twilio 10DLC docs](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc)); Telnyx lists that brand fee at $4 one time ([Telnyx 10DLC pricing](https://telnyx.com/pricing/ten-dlc)). **Do not run business reminders from a personal phone plan or a consumer group-text app at scale**; carriers filter it and you lose opt-out handling and consent records.

## Stack by business type

| Business | Recommended set-up | Approx. monthly messaging cost |
|---|---|---|
| Home-based solo, under 100 appts/mo | Entry grooming software with 500 texts (for example DaySmart Basic at $29) or Square Appointments free reminders; newsletter through the same tool or Mailchimp free | $0 to $50 |
| One mobile van | Mobile-specific plan with on-my-way texts and 900+ texts (for example MoeGo Growth at $99 per van) | $99 to $159 |
| 3-groomer salon | Plan with two-way texting, text marketing and 1,000 to 2,500 texts, or unlimited automated messages | $149 to $240 |
| Multi-location | Enterprise tier with per-location numbers, central templates, location segments and shared consent records | Custom quote |

These are software plan prices, not incremental messaging costs; most of the plan pays for scheduling and payments.

## How a groomer makes money with this

- Audit your current plan against the eight questions. Most groomers already pay for automated reminders and rebook nudges and have not switched them on. Turn on reminders for everyone, and nudges only for clients with marketing consent.
- Size your text allotment using the volume table so messages do not silently stop mid-month.
- If your plan lacks two-way texting or text marketing, price the upgrade against the model in [revenue-impact.md](revenue-impact.md): an extra $50 to $100 a month takes two or three recovered $90 appointments in a commission salon, one or two for an owner who grooms.
- Send newsletters from a domain address with SPF and DKIM set, so the holiday-booking email reaches the inbox.
