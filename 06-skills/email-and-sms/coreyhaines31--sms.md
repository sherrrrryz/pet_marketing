---
title: sms (coreyhaines31/marketingskills)
domain: skills
type: email-and-sms
angle: coreyhaines31--sms
skill_name: sms
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/sms/SKILL.md
kind: skill-pack
runs_on: [claude-code, codex, cursor, any-agent-skills-client]
requires: [none; an SMS platform to actually send]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill version 1.1.5 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, coreyhaines31--emails.md, twilio--twilio-developer-kit.md, indranilbanerjee--send-sms.md, ../../01-marketing/email-sms-marketing/sms-strategy.md, ../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md, ../../01-marketing/legal-compliance/_overview.md, ../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# sms (coreyhaines31/marketingskills)

## What it is

The SMS, MMS and WhatsApp marketing skill in Corey Haines's `marketingskills` pack: a long `SKILL.md` with four reference files (`compliance.md`, `platforms.md`, `sequence-templates.md`, `whatsapp.md`), all read in full; its test cases were not. It is the only general-purpose *strategy* skill found that treats text-message compliance as the first step. Source: [skills/sms](https://github.com/coreyhaines31/marketingskills/tree/main/skills/sms).

## What it does

Plans an SMS program: whether texting is worth it, which flows to build first, message copy with character counts, platform choice, measurement, and the compliance set-up needed before the first send. It drafts and advises; sending needs a separate platform.

## Trigger conditions

When the user wants SMS, MMS or WhatsApp marketing, asks whether texting is worthwhile or a message is allowed, or mentions win-back texts, TCPA or A2P 10DLC.

## Inputs and outputs

Reads the shared context file, then asks about business type, list size, existing programs, number registration, opt-in method and goal. Output order is fixed: compliance blockers, strategy, sequences (trigger, delay, copy, segment), platform, measurement, and STOP/HELP reply wording.

## Tools and connectors required

None.

## Method it encodes

- US basics: written consent for marketing texts, a full disclosure at opt-in, immediate handling of STOP, dated consent records, and carrier registration of the sending number.
- If a message could wait a day, email it.
- One segment (160 characters; 70 with an emoji), one ask, brand name in every text.
- Sequences for welcome, abandoned cart, post-purchase, win-back, promotions, replenishment and VIP, with transactional texts kept separate.

## Which references help a groomer

- **Useful:** `compliance.md` for the opt-in, STOP and HELP wording and the common registration rejections.
- **Partly useful:** `sequence-templates.md`. Replenishment and win-back adapt to rebooking; the rest is online retail. There is no appointment reminder, rebooking or ready-for-pickup template.
- **Mostly irrelevant:** `platforms.md`, except that it names SimpleTexting for salons and other simple local use (from about $30 a month by its figures). It covers no grooming or booking software.
- **Skip in the US:** `whatsapp.md`. It reports that Meta does not deliver marketing templates to US numbers and that SMS reaches more people in the US and Canada.

## Advice to override

- **Quiet hours.** Its 9am–8pm default is not safe everywhere: it omits Texas and says nothing about Sundays. Our [texting rules file](../../01-marketing/legal-compliance/tcpa-sms-and-calls.md) recommends 10am–7pm, Monday to Saturday.
- **Opt-outs.** The skill lists keywords only. US rules can also require you to honor other reasonable requests, such as "please stop texting me".
- **Canada.** It gives 24 months of implied consent but omits the 6-month limit for people who only enquired. No template carries the mailing address, and most lack the unsubscribe line, that it says every Canadian message needs. See [canada-casl.md](../../01-marketing/legal-compliance/canada-casl.md).
- **Reviews.** Delete the template offering 15% off for a review; Google forbids it.
- **False urgency.** The win-back series calls a 15% code expiring, then sends 20% off as a last chance; a cart text claims items are selling fast. Say only what is true.
- **Frequency.** Its cap of four to six marketing texts a week is far too many. One or two a month is plenty.

## Quality and depth

Deep and specific, but written for online stores. Benchmarks and response rates carry no sources, and vendor prices are marked approximate. The legal sections describe themselves as guidance, not legal advice.

## Maintenance, licence and cost

MIT, free, actively maintained (v1.1.5; repo pushed 2026-12-22).

## Fit for a grooming business

The compliance steps, segment discipline and one-ask rule transfer unchanged. Swap cart and shipping flows for confirmation, reminder, pickup, rebook nudge and lapsed win-back, and label each as service or marketing: adding a promotion to a reminder makes it marketing. Most groomers send through their booking software, so ask that vendor about registration, STOP handling and quiet hours.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run the compliance check first: number registered, consent wording on the booking form. Having a mobile number is not consent. Leave out STOP replies, open complaints and pets that have died.
- Draft a three-text win-back for consenting clients 8+ weeks overdue, each under 160 characters with the salon name and one booking link. Lead with an open slot, not a discount.
- Fill cancellations with a short text to clients who opted in to last-minute openings.
- Trim reminder texts to one segment to cut per-message cost.

Example prompt: "Use the sms skill. US dog groomer, 600 clients with mobile numbers, texting through my booking software. Check what I need in place to send a 'last-minute opening Thursday' text and a 3-step win-back, then write them with character counts and an opt-out line, for clients with a recorded written opt-in only; leave out STOP replies, open complaints and pets that have died. Send window 10am–7pm Monday to Saturday, no discounts, no review rewards."
