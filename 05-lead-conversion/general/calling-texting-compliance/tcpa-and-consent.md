---
title: TCPA, Consent Levels, Opt-Outs, Quiet Hours and Do Not Call
domain: lead-conversion
layer: general
type: calling-texting-compliance
angle: tcpa-and-consent
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, rule-status-and-change-log.md, email-and-can-spam.md, state-laws.md, consent-language-templates.md, mistakes.md, ../follow-up-cadences/stopping-rules.md, ../text-and-sms-conversion/two-way-text-playbook.md, ../conversion-automation-and-ai/human-handoff-rules.md, ../../../01-marketing/legal-compliance/rule-status-tracker.md]
builds_on: []
sourcing: web-researched
last_updated: 2026-12-24
---

# TCPA, Consent Levels, Opt-Outs, Quiet Hours and Do Not Call

Not legal advice. US federal rules only; for Canada see [Canada's rules](../../../01-marketing/legal-compliance/canada-casl.md). State rules that go further are in [state-laws.md](state-laws.md). Status checked 2026-12-24.

## 1. Consent levels

The FCC's rule, [47 CFR 64.1200](https://www.law.cornell.edu/cfr/text/47/64.1200), sets three tiers for calls and texts to mobile numbers.

| Situation | Consent needed | Paragraph |
|---|---|---|
| Manually dialed live call or hand-typed one-to-one text | No TCPA robocall consent; Do Not Call rules still apply to sales calls (section 4) | (c), (d) |
| Autodialed or prerecorded / artificial-voice message that is informational (reminder, confirmation, answer to a question) | Prior express consent (giving the number for that purpose) | (a)(1) |
| Autodialed or prerecorded / artificial-voice message that is advertising or telemarketing | Prior express written consent | (a)(2) |

Prior express written consent has specific ingredients under (f)(9): a signed agreement (an electronic signature counts) that clearly authorizes marketing calls or texts using an autodialer or prerecorded voice, names the phone number, and states that agreeing is not a condition of buying anything. Wording is in [consent-language-templates.md](consent-language-templates.md).

### Informational vs marketing: where the line falls

| Informational | Marketing |
|---|---|
| "Your appointment is Thursday 10:00. Any health change or bite since we last spoke? If not, reply C to confirm." | "$15 off your first groom this week only." |
| "We got your message. A full groom for a 30 lb doodle starts at $95. How old is he, any bites or health problems, and are his vaccines up to date?" (answering the question asked) | "We have openings! Book now." sent to everyone who ever inquired |
| "Hi, it's [Shop]. Sorry we missed your call. If your pet is hurt or unwell, call your vet or [emergency clinic] now. How can we help?" | "Add a teeth-brushing for $12" to anyone, client or not |

A message with both is treated as marketing. Keep reminders clean of offers.

## 2. Replying to an inbound inquiry

This is the core lead-conversion case and the safest one.

- A person who calls, texts or submits a form with their number has asked to hear back. A prompt reply about their question, by the channel they used, is solicited contact.
- An inquiry also creates an established business relationship that lasts **three months**, which permits live sales calls even to a number on the Do Not Call Registry ([64.1200(f)(5)](https://www.law.cornell.edu/cfr/text/47/64.1200); [FTC](https://www.ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0)).
- What an inquiry does **not** do: it does not create written consent for automated marketing texts. If you want to put the lead into a drip sequence or a promotions list, the form they submitted must carry written-consent wording.

Working rule: answer the question fast and ask if you may follow up. With a yes, follow up on that same request by hand for a week or so, with one more message when the coat is due (automate it only if the form carried written consent). With no yes, send only the first reply; in Pennsylvania and Washington this is the law. Send promotions only to those who opted in to promotions.

## 3. The one-to-one consent rule: not in force

In December 2023 the FCC adopted a rule requiring that written consent name one seller at a time and be "logically and topically" related to the website where it was collected. It was aimed at lead-generation sites that sell one consent to many buyers.

- The Eleventh Circuit vacated it on 2025-01-24 in *Insurance Marketing Coalition v. FCC*, holding the FCC exceeded its authority.
- The FCC did not appeal and issued a final rule removing the language from 64.1200(f) ([Goodwin, 2025-09-15](https://www.goodwinlaw.com/en/insights/blogs/2025/09/the-fcc-issues-final-rule-formally-eliminating-the-one-to-one-consent-requirement)).
- I found no 2026 action reviving it. Status as of 2026-12-24: not in force.

What this means for a groomer: almost nothing changes if you collect your own leads. If you buy leads from a marketplace or directory, the seller's consent wording can lawfully cover several businesses again, but you still carry the risk if that consent was sloppy. Ask the vendor for the exact consent text and a timestamped record for each lead before you text it.

## 4. Do Not Call: the national registry and your own list

- **National registry.** Sales calls to residential and wireless numbers on the registry are prohibited unless an exception applies ([64.1200(c)(2)](https://www.law.cornell.edu/cfr/text/47/64.1200)). The exceptions that matter: established business relationship (18 months after the last purchase or payment, 3 months after an inquiry or application), signed written permission, or a personal relationship.
- **Registry access.** If you only call people who asked in the last 3 months or paid in the last 18, and who have not told you to stop, you are generally inside the exemptions. Older leads and lapsed clients are not covered unless you have their signed permission. If you ever cold-call consumers, you must subscribe to the registry and scrub at least every 31 days; the first five area codes are free, then $85 per area code from 2026-10-01 ([91 FR, FTC fee rule](https://www.govinfo.gov/content/pkg/FR-2026-08-26/html/2026-17428.htm); [FTC Q&A](https://www.ftc.gov/business-guidance/resources/qa-telemarketers-sellers-about-dnc-provisions-tsr-0)).
- **Your internal list.** Anyone who tells you not to call or text goes on your own do-not-contact list. A request ends the EBR exemption even if they remain a client. For telemarketing and artificial-voice calls you need a written policy, trained staff, honoring within 10 business days, and the number kept on your do-not-contact list for at least 5 years ([64.1200(d)](https://www.law.cornell.edu/cfr/text/47/64.1200)). Virginia requires at least 10 years ([state-laws.md](state-laws.md)), so never expire an opt-out.
- **Texts and the registry.** The FCC applies Do Not Call rules to texts. Whether a consumer can sue privately over texts under § 227(c)(5) is split: in *Steidinger v. Blackstone Medical* (No. 25-2398, 2026-07-14) the Seventh Circuit held that a text is not a "telephone call" for that purpose, binding in Illinois, Indiana and Wisconsin only; autodialer claims, FCC enforcement and state laws are unaffected ([opinion listing](https://law.justia.com/cases/federal/appellate-courts/ca7/25-2398/25-2398-2026-07-14.html); [Skadden](https://www.skadden.com/insights/publications/2026/07/7th-circuit-finds-that-the-private-right-of-action); [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/07/federal-appeals-court-holds-texts-are-not-telephone-calls)). Treat texts as covered. A (c)(5) suit needs more than one call in 12 months and carries up to $500, trebled if willful ([47 U.S.C. § 227(c)(5)](https://www.law.cornell.edu/uscode/text/47/227)).
- **Damages under the autodialer and artificial-voice rules.** Actual loss or $500 per violation, up to three times that if willful or knowing ([§ 227(b)(3)](https://www.law.cornell.edu/uscode/text/47/227)). Federal claims generally can be filed for 4 years ([28 U.S.C. § 1658(a)](https://www.law.cornell.edu/uscode/text/28/1658)), so keep consent records at least that long.
- **Written consent in the Fifth Circuit.** On 2026-02-25, *Bradford v. Sovereign Pest Control* held the statute requires only prior express consent, not written consent, for these calls in Texas, Louisiana and Mississippi ([opinion](https://www.ca5.uscourts.gov/opinions/pub/24/24-20379-CV0.pdf), listed in search and not read; [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/03/tcpa-reset-fifth-circuit-rejects-prior-express-written-consent-rule), [Nixon Peabody](https://www.nixonpeabody.com/insights/alerts/2026/02/27/fifth-circuit-holds-the-tcpa-does-not-require-prior-express-written-consent)). Keep collecting written consent: other courts, carriers and state laws still expect it.

## 5. Quiet hours

Telephone solicitations may not be made before 8 a.m. or after 9 p.m. local time **at the called party's location** ([64.1200(c)(1)](https://www.law.cornell.edu/cfr/text/47/64.1200)). Several states end earlier (Pennsylvania at 7 p.m., others at 8 p.m.) and Texas starts later; see [state-laws.md](state-laws.md).

Practical setting: automated follow-ups only between 10 a.m. and 7 p.m. recipient time, Monday to Saturday, and never on legal holidays. A reply to a lead who texts you at 9:40 p.m. is an answer to their message, not a solicitation, but keep it to the answer and hold any offer until morning.

## 6. Opt-out (revocation of consent): the 2025 rule and the 2026 rewrite

Timeline:

1. **2025-04-11**: FCC revocation rules take effect. A person may revoke consent by any reasonable method; you must honor it within a reasonable time, not more than 10 business days; a one-time confirmation text is allowed if it contains no marketing and is presumed fine when sent within five minutes ([64.1200(a)(10), (a)(12)](https://www.law.cornell.edu/cfr/text/47/64.1200)).
2. **"Revoke-all" delayed**: the part saying one opt-out ends all robocalls and robotexts from you on every topic was waived to 2026-04-11, then to 2027-01-31 ([FCC DA 26-12, 2026-01-06](https://docs.fcc.gov/public/attachments/DA-26-12A1.txt)). This delay is now moot.
3. **2026-09-30**: the FCC adopted FCC 26-67, replacing revoke-all. Published 2026-10-26 at 91 FR 67214, effective **2026-11-25** ([Federal Register](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls)).

What the amended [64.1200(a)(10)–(12)](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls) says:

- An opt-out sent in reply to an **informational** message may be applied to that category only. A client who stops payment reminders can still get appointment reminders.
- **Marketing is one category.** A stop in reply to any marketing text ends all marketing calls and texts from you.
- You may **designate an exclusive opt-out method** if you disclose it clearly in the call or text: an automated key-press or voice opt-out on a call, a reply keyword, or a website or phone number. If you designate nothing, "any reasonable means" still applies.
- Text senders must recognize all seven standard words even if they advertise one: stop, quit, end, revoke, opt out, cancel, unsubscribe.
- The 10-business-day deadline stays. A [further notice](https://www.federalregister.gov/documents/2026/10/26/2026-21820/modernizing-the-ability-of-consumers-to-control-robocalls) asks about shortening it (seven business days was suggested), requiring two-way texting and a revoke-all option; reply comments are due 2026-12-28. Nothing adopted.

What to do: put "Reply STOP to opt out" in the first message of any automated thread and in every marketing text; make sure your platform catches all seven words; when a human reads "please don't text me" in free text, opt the person out by hand that day.

## 7. AI and prerecorded voices

The FCC ruled in February 2024 (FCC 24-17) that AI-generated voices are "artificial" voices under the TCPA, so outbound calls using them need prior express consent, and written consent if they are marketing ([FCC 24-17, released 2024-02-08](https://docs.fcc.gov/public/attachments/FCC-24-17A1.txt); [Wiley](https://www.wiley.law/alert-FCC-Extends-Regulatory-Reach-Over-AI-Announces-TCPA-Restrictions-Cover-AI-Generated-Voices-in-Outbound-Calls)). The ruling concerns outbound calls. An AI receptionist answering your inbound line is a different case; details in [conversion-automation-and-ai](../conversion-automation-and-ai/human-handoff-rules.md).

## How a groomer makes money with this

- Use the three-month inquiry window on purpose: every unbooked inquiry who said follow-up is OK gets a live call or hand-sent text at day 0, 1, 3 and 7, and once more at day 35–45 (see [follow-up cadences](../follow-up-cadences/cadence-playbook.md)), all inside the federal exemption. Stop at the first "no". No OK to follow up: send only the first reply (in Pennsylvania and Washington this is the law).
- Add written-consent wording to your quote and booking forms so the lead can also receive automated follow-up and later offers. On 60 inquiries a month with a 50% tick rate (unsourced estimate), that is 360 marketable contacts a year you would otherwise have to leave alone.
- Keep reminders free of promotions so they stay informational. The federal rule lets reminders continue after a marketing opt-out, but our house rule is simpler and safer: treat every STOP as stop-everything, the same day. Ask in person at the next visit if they want reminders back.
- Stop on the first "no", same day. It protects you legally and keeps your number's carrier reputation clean so the next lead's text is delivered.
