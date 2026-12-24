---
title: email-marketing (kostja94/marketing-skills)
domain: skills
type: email-and-sms
angle: kostja94--email-marketing
skill_name: email-marketing
publisher: kostja94 (kostja94/marketing-skills)
source_url: https://github.com/kostja94/marketing-skills/blob/main/skills/channels/owned/email-marketing/SKILL.md
kind: skill-pack
runs_on: [cursor, claude-code, openclaw, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "1.2k stars, last push 2026-12-12, skill metadata version 2.0.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, resend--resend-skills.md, coreyhaines31--emails.md, ../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md, ../../01-marketing/email-sms-marketing/list-building-and-consent.md, ../../01-marketing/legal-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# email-marketing (kostja94/marketing-skills)

## What it is

The single email skill in `kostja94/marketing-skills`, a pack of 160+ marketing skills organized by channel, page type and component. It lives at `skills/channels/owned/email-marketing/SKILL.md`, is compact (one file, no references or scripts) and reads like a senior deliverability consultant's checklist. The pack has no SMS skill; a sibling `newsletter-signup` component skill covers the form and belongs to the CRO category.

## What it does

Audits and designs the *infrastructure and governance* of an email program: which mail goes from which domain, consent boundaries, SPF/DKIM/DMARC and bulk-sender rules, list hygiene and sunset policy, and how to measure after Apple Mail Privacy Protection. It deliberately hands copywriting to the pack's `copywriting` skill and attribution to its analytics skills.

## Trigger conditions

Auditing, designing or implementing lifecycle email, newsletters, deliverability set-up, or deciding where the line sits between opt-in marketing and cold outbound.

## Inputs and outputs

Reads the project's root context file when present; otherwise works from verified facts and records unknowns: jurisdictions (US, EU/UK, Canada), business model, list size, current ESP and DNS set-up, and whether the mail is opt-in or cold. The deliverable is a report: scope and jurisdictions, a three-track domain and ESP isolation plan, a DNS authentication and compliance checklist, a lifecycle and cadence map, hygiene and sunset rules, and KPIs, with observed facts kept separate from proposed changes.

## Tools and connectors required

None. It refuses three things outright: triggering live sends to production lists, recommending bought or scraped lists, and changing production DNS without authorization.

## Method it encodes

- **Three tracks that never share a domain or consent pool**: transactional (root or a notify subdomain), opt-in marketing and newsletter (a dedicated subdomain, with consent source and date stored), and cold outbound (separate secondary domains, slow warm-up, low daily caps).
- **Legal gates by jurisdiction**: CAN-SPAM as an opt-out regime with postal address and a working unsubscribe; GDPR/PECR and CASL as opt-in regimes.
- **Bulk-sender enforcement** for Gmail, Yahoo and Microsoft at 5,000+ consumer messages a day: aligned SPF, DKIM and DMARC, RFC 8058 one-click unsubscribe processed within 48 hours, complaint rate under 0.30% with a 0.10% working target, monitored through Google Postmaster Tools and Microsoft SNDS.
- **Measurement**: never use open rate as the primary KPI or as the only sunset trigger; judge by click-through, conversions and attributed revenue with a UTM convention per sequence and step.
- **Pre-send gate**: a checklist that must pass before anything goes out.
- Primary sources are linked (Google, Yahoo, Microsoft, FTC, RFC 8058).

## Quality and depth

Short but dense and current; the most technically precise deliverability content of the community skills in this folder, and the only one that separates "observed" from "proposed". It is not a drafting skill and gives no sequence templates. Thresholds such as 5,000 messages a day are far above a grooming salon's volume, so much of the enforcement detail will not bind, though authentication still matters at any size.

## Maintenance, licence and cost

MIT, free, active (pushed 2026-12-12; v2.0.0).

## Fit for a grooming business

Partial. A salon with 400–3,000 clients sends through an ESP or grooming software on shared infrastructure and never runs cold outbound, so two of the three tracks are irrelevant. What transfers: authenticate your own domain, keep appointment mail (transactional) apart from promotions, store how and when each client consented, sunset the dead addresses, and stop trusting open rates. Most useful to a multi-location operator or an agent builder who needs a pre-send gate; overkill for a solo groomer.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Fix the leak before writing more email: if rebooking reminders and promos land in spam because the salon sends from an unauthenticated address, every sequence underperforms. Have the agent produce the DNS checklist and hand it to whoever manages the domain.
- Replace "open rate" with "bookings from email" as the number reviewed each month.
- Set a sunset rule so a small list stays healthy.

Example prompt: "Use the email-marketing skill to audit my set-up: I send appointment confirmations from my grooming software and a monthly newsletter from Mailchimp using my salon's own domain. US only, about 1,200 clients. Give me the authentication checklist and a sunset rule, and mark what you could not verify."
