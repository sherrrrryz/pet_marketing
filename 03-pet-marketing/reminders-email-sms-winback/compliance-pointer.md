---
title: Compliance pointer for grooming texts and emails (TCPA, CAN-SPAM, CASL, carrier rules)
domain: pet-marketing
type: reminders-email-sms-winback
angle: compliance-pointer
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [fundamentals.md, list-building.md, tools-and-vendors.md, mistakes.md, ../marketing-compliance-and-legal/_overview.md, ../policies-and-client-communication/_overview.md, ../../01-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Compliance pointer for grooming texts and emails

This is a short operational pointer, not legal advice. The full treatment belongs in `../marketing-compliance-and-legal/_overview.md`. Rules below were checked on December 24, 2026; US texting rules changed in 2025 and again in late 2026, so confirm with your texting vendor or a lawyer before relying on a detail.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The one-table summary

| Message | US text (TCPA / carriers) | US email (CAN-SPAM) | Canada (CASL, text and email) |
|---|---|---|---|
| Appointment confirmation, reminder, pickup notice | Informational. Consent generally satisfied when the client gives their mobile for appointments. No promotions inside | Transactional/relationship; exempt from most rules but headers must be truthful | Not a commercial message if purely about the booked service (check locally) |
| Rebook nudge, win-back, offer, newsletter, review ask with promo | Marketing. Prior express **written** consent when sent with automated tools. Opt-out in the message. Quiet hours | Commercial. Opt-out model: no prior consent needed, but address + unsubscribe required | Commercial. Express consent, or implied consent within time limits |

## United States: texts

1. **Two consent levels.** Informational messages such as appointment reminders need prior express consent, which the FCC has treated as satisfied when a customer voluntarily provides their number; marketing messages need prior express written consent ([Apptoto summary of FCC rulings](https://www.apptoto.com/best-practices/fcc-tcpa-consent-appointment-reminders); [SimpleTexting compliance guide](https://simpletexting.com/in-depth-guide/sms-compliance-guide/transactional-vs-promotional-texts/)). Adding an offer to a reminder turns it into marketing.
2. **Opt-outs (in force since November 25, 2026).** FCC order 26-67 was adopted September 30, 2026, published October 26, 2026 (91 FR 67214) and took effect **November 25, 2026** ([Federal Register](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls), opened December 24, 2026; amended text at [47 CFR 64.1200(a)(10) to (12)](https://www.law.cornell.edu/cfr/text/47/64.1200)). It replaced the "revoke all" rule. What it requires:
   - Honor an opt-out within a reasonable time, **never more than 10 business days**.
   - You *may* name one exclusive opt-out route (reply keyword, website or phone number, or key-press on a call) if every message discloses it clearly. If replying by text is your exclusive route, printing one keyword is enough, but your system must accept all seven: **stop, quit, end, revoke, opt out, cancel, unsubscribe**.
   - If you name no exclusive route, any reasonable request counts, including "please take me off" or telling the front desk.
   - A STOP to a **marketing** message ends all marketing texts and calls from you. A STOP to an **informational** message may be treated as covering that category only.
   - One confirmation text is allowed if it has no promotion; send it within five minutes.

   **Do this today:** put "Reply STOP to opt out" in every marketing text, test all seven words from your own phone, and process any clear request the same day even if you have designated STOP. A separate [FCC proposal](https://www.federalregister.gov/documents/2026/10/26/2026-21820/modernizing-the-ability-of-consumers-to-control-robocalls) could change these rules again; it is not in force.
3. **One-to-one consent rule.** The FCC's rule requiring consent to name a single seller was vacated by the Eleventh Circuit on January 24, 2025 ([Kelley Drye](https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/eleventh-circuit-vacates-tcpa-11-consent-rule)). It mattered mainly to lead generators. A groomer collecting consent directly from its own clients is unaffected.
4. **Quiet hours.** Federal rules bar telephone solicitations before 8 a.m. or after 9 p.m. in the recipient's local time ([47 CFR 64.1200(c)(1)](https://www.law.cornell.edu/cfr/text/47/64.1200)). Whether this applies to texts sent with consent is disputed and has produced a wave of lawsuits over texts sent minutes outside the window ([National Law Review](https://natlawreview.com/article/tick-tock-dont-get-caught-navigating-tcpas-quiet-hours)). Schedule all marketing texts between 9 a.m. and 8 p.m. recipient time, and from noon on Sundays, and the question rarely arises. Texas bars solicitation calls before noon on Sunday ([ch. 301](https://tcss.legis.texas.gov/resources/BC/htm/BC.301.htm)); the chapter does not mention texts, so noon is a precaution.
5. **Carrier registration (10DLC).** Business texting from standard numbers must be registered with the carriers; Twilio, for one, charges extra carrier fees on unregistered traffic ([Twilio](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc)), and the source we used for outright blocking no longer opens, so treat blocking as likely rather than proven. Carrier and CTIA guidelines also expect a clear opt-in call to action, a confirmation message with program name, frequency, "message and data rates may apply", HELP and STOP instructions ([Infobip summary of US requirements](https://www.infobip.com/docs/essentials/usa-and-canada-compliance/usa-messaging-content-requirements)). Wording is in [list-building.md](list-building.md).
6. **State laws can be stricter. Check locally.**
   - **Pennsylvania:** a client who last came over a year ago and never gave written consent may not get marketing texts on Sundays or legal holidays, before 9 a.m. or after 7 p.m. This matters for win-back lists ([detail](../marketing-compliance-and-legal/sms-tcpa.md)).
   - **Texas:** SB 140 (effective September 1, 2025) put text messages inside the state telephone-solicitation law, whose registration costs $200 plus $10,000 of security ([Bus. & Com. Code ch. 302](https://tcss.legis.texas.gov/resources/BC/htm/BC.302.htm)). Two exemptions are the ones to rely on. **Section 302.058:** you are texting current or former customers and have operated under the same business name for at least two years. **Section 302.059(2):** you have run a retail establishment under the same name for at least two years, displaying consumer goods for sale, and most of your business happens there (a salon with a retail shelf may fit; a van or home studio is doubtful). **Consent alone is unsettled.** Attorney general opinion [KP-0540](https://www.texasattorneygeneral.gov/sites/default/files/opinion-files/opinion/2026/kp-0540.pdf) (November 23, 2026) puts consent-based texts outside chapters 302 and 304 only when they are sent "as part of an ad-based telephone service", and it declines to say whether any particular business qualifies. Do not read it as clearing every groomer who has consent. If you are under two years old, or text people who have never been clients, get a Texas lawyer's view before sending offers. Keep dated consent either way
   - **Florida:** the Florida Telephone Solicitation Act covers marketing texts; a 2023 amendment accepts a checkbox or affirmative reply as written consent and gives senders a 15-day window after a STOP reply before a consumer can sue ([Greenberg Traurig](https://www.gtlaw.com/en/insights/2023/5/florida-legislature-passes-bill-that-would-narrow-liability-under-florida-telephone-solicitation-act)). Florida's statute bars commercial solicitation calls before 8 a.m. or after 8 p.m. in the recipient's time zone and more than three in 24 hours on the same subject ([Fla. Stat. 501.616(6)](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.616.html)); apply both limits to texts. The STOP-then-15-days step is in [section 501.059(10)(c)](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.059.html).
   - Other states (for example Oklahoma, Washington, Maryland) have their own telemarketing statutes; see the [state table](../../05-lead-conversion/general/calling-texting-compliance/state-laws.md).

## United States: email (CAN-SPAM)

From the [FTC's CAN-SPAM compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business):

- Accurate "From", "Reply-To" and routing information; subject lines that are not deceptive.
- Identify the message as an advertisement.
- Include a valid physical postal address (a PO box is acceptable under FTC guidance; home-based groomers commonly use one).
- A clear way to opt out, working for at least 30 days after the send; honor opt-outs within 10 business days.
- You remain responsible even if a vendor or agency sends for you.
- Penalties: up to **$53,088** per violating email. The FTC kept its 2025 amounts for 2026 ([Federal Register, September 15, 2026](https://www.federalregister.gov/documents/2026/09/15/2026-18853/civil-penalty-inflation-adjustments)).
- Appointment reminders are "transactional or relationship" messages and are exempt from most of these requirements, but the exemption is read narrowly: if the subject line or the top of the email promotes something, the message is commercial.

Mailbox providers add their own rules: authentication (SPF or DKIM), spam complaints under 0.3%, and one-click unsubscribe for bulk senders ([Google sender guidelines](https://support.google.com/a/answer/81126)).

## Canada (CASL)

CASL applies to commercial electronic messages by **email and text** and is consent-first.

- **Express consent** (asked for and given) does not expire until withdrawn.
- **Implied consent** from an existing business relationship lasts **two years** from the last purchase and **six months** from an inquiry ([Government of Canada](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/node/7); [Gowling WLG](https://gowlingwlg.com/en/insights-resources/guides/2023/doing-business-in-canada-casl)).
- Every message must identify the sender, give contact information and include a working unsubscribe; you must be able to prove consent ([Government of Canada, getting consent](https://www.fightspam.gc.ca/eic/site/030.nsf/eng/00008.html)).
- Act on an unsubscribe within **10 business days**, at no cost to the client (same government page). Penalties run up to C$10 million ([Gowling WLG](https://gowlingwlg.com/en/insights-resources/guides/2023/doing-business-in-canada-casl); the statute itself blocked automated access).
- Practical effect for win-back: a Canadian client last seen 25 months ago with no express consent cannot be sent a win-back email or text. Collect express consent at intake so the clock never matters.

## Minimum compliant set-up (checklist)

- [ ] Separate, unticked checkboxes for appointment texts, marketing texts and email on intake and online booking; date and method stored.
- [ ] Number registered through your vendor; opt-in confirmation text configured.
- [ ] Reminder templates contain no offers.
- [ ] Marketing texts include business name and "Reply STOP to opt out".
- [ ] STOP, and plain-language requests like "please stop texting me", processed same day; staff know to flag them.
- [ ] Sends scheduled 9 a.m. to 8 p.m. recipient local time, from noon on Sundays.
- [ ] Marketing emails carry postal address and unsubscribe; sent from an authenticated domain.
- [ ] No purchased, borrowed or scraped lists.
- [ ] Canadian clients: express consent on file, or last purchase under two years ago.
- [ ] Inactive status (pet deceased, moved, fired) suppresses all marketing.
- [ ] Consent records exported and backed up quarterly.

## Checked December 24, 2026, and still open

- Opened at the primary source: the FCC order, the FTC penalty notice, Texas chapter 302 and opinion KP-0540, Florida sections 501.059 and 501.616.
- Not opened: the CASL statute and CRTC pages (both refuse automated access). The Canadian rules above rest on a government summary and a law-firm guide.
- Undecided: whether a groomer's consent-based texts fit the "ad-based telephone service" wording that Texas opinion KP-0540 relies on. The opinion is also persuasive, not binding on courts.

## How a groomer makes money with this

- Compliance is what lets you use the highest-return channel at all. A carrier block or a mass opt-out wave shuts down reminders and nudges, which the model in [revenue-impact.md](revenue-impact.md) values at thousands of dollars a year.
- Separate consents can let you keep sending appointment reminders to a client who opts out of marketing, so you do not lose no-show protection. Ask your vendor how STOP is handled; many systems block every text to that number, in which case switch that client's reminders to email or a phone call.
- Clean opt-in records make the client list a transferable asset when you sell the business (`../launch-and-grand-opening/_overview.md` covers buying a book).
- Spend 30 minutes with your software vendor's support confirming the checklist; it costs nothing.
