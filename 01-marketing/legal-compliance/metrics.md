---
title: Compliance Metrics and Audit Cadence
domain: marketing
type: legal-compliance
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [playbook.md, rule-status-tracker.md, mistakes.md, tools-and-vendors.md, ../email-sms-marketing/metrics.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../retention-loyalty-memberships/churn-diagnosis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Compliance Metrics and Audit Cadence

> **Not legal advice.** The targets below are operating targets chosen for this knowledge graph, not legal thresholds, and are marked as unsourced where they are judgment calls. The legal deadlines cited are sourced in the linked files (verified 2026-12-24).

Compliance is measured by coverage (how much of your marketing rests on documented permission), speed (how fast you honor requests) and freshness (when you last checked). Ten numbers and four recurring audits are enough for a single salon.

## The numbers

| # | Metric | How to calculate | Target | Why |
|---|---|---|---|---|
| 1 | **Text marketing consent coverage** | Contacts with documented written marketing consent / active clients with a mobile number | 60-80% within 6 months of fixing intake (unsourced target) | The size of the list you can legally text; also a revenue metric |
| 2 | **Consent record completeness** | Opted-in contacts with date + source + wording version / all opted-in contacts | 100% | A consent you cannot prove is not usable |
| 3 | **Marketing texts sent to non-consented contacts** | Sends to contacts outside the consent segment | 0 | Each one is a potential $500-$1,500 claim |
| 4 | **Opt-out processing time** | Time from request (any channel) to suppression | Automated: instant. Manual: same business day. Legal outer limit: 10 business days for texts ([tcpa-sms-and-calls.md](tcpa-sms-and-calls.md)) and email ([can-spam.md](can-spam.md)) | The rule most often broken by small teams |
| 5 | **Text opt-out rate per campaign** | STOP replies / messages delivered | Under about 2% per send (unsourced rule of thumb); investigate spikes | High opt-outs signal consent or relevance problems |
| 6 | **Email complaint rate** | Spam complaints / delivered | Under 0.1%; never above 0.3% (Gmail's published bulk-sender thresholds, stated from memory; see [../email-sms-marketing/deliverability-and-10dlc.md](../email-sms-marketing/deliverability-and-10dlc.md)) | Complaints precede blocks and regulator attention |
| 7 | **Out-of-hours sends** | Marketing texts sent outside 10 a.m.-7 p.m. recipient time | 0 | State quiet-hour laws |
| 8 | **Review request coverage** | Customers sent the standard review request / customers served | 90%+ (unsourced target) | Asking everyone is the anti-gating proof and also maximizes review volume |
| 9 | **Membership disputes and "couldn't cancel" complaints** | Chargebacks + complaints per 100 members per quarter | 0 complaints; chargebacks well under 1% of transactions (card networks' monitoring programs begin around that level; stated from memory) | Early warning for auto-renewal problems |
| 10 | **Days since last audit** | Today minus last quarterly audit date | Under 100 | Freshness |

For multi-location operators add: unique consumers per state (against privacy thresholds), percentage of locations on the current form version, and number of unapproved sending tools found.

## The consent log (the one record that matters most)

One row per consent event, exportable from your tools or kept in a spreadsheet:

| Field | Example |
|---|---|
| Client ID / phone / email | 10482 / 555-0142 |
| Consent type | Marketing text / reminders only / email (express) / photo |
| Date and time | 2026-11-03 09:42 |
| Source | Online booking form / paper intake / keyword BELLA / tablet at check-in |
| Wording version | Text-consent v3 (live from 2026-09-01) |
| Evidence | Form PDF link, keyword message log, scanned form |
| Revoked on / how | 2026-12-10, reply "stop texting me" |

Keep it at least four to five years after the last message to that person (the general federal limitation period is four years, [28 U.S.C. 1658](https://www.law.cornell.edu/uscode/text/28/1658); Virginia opt-outs must be honored for at least 10 years, so never purge the opt-out list; California also requires keeping membership consent records, see [gift-card-and-membership-auto-renewal-law.md](gift-card-and-membership-auto-renewal-law.md)).

## Audit cadence

### Every campaign (2-5 minutes)

The pre-flight list in [playbook.md](playbook.md), Part B.

### Monthly (15 minutes)

- [ ] Export the consent list and opt-out list; save to the compliance folder
- [ ] Send yourself a test: reply STOP to a marketing text and click unsubscribe on an email; confirm both work, then re-subscribe
- [ ] Read back through text replies for opt-outs phrased in ordinary language
- [ ] Check metrics 3, 4, 5 and 7
- [ ] New reviews: any from staff or relatives? Any staff replies outside policy?
- [ ] Membership: any cancellation requests older than 2 days?

### Quarterly (45-60 minutes)

- [ ] Re-read [rule-status-tracker.md](rule-status-tracker.md) and re-check the rows marked "reported"; search your state attorney general's site for new rules on texting, pricing, auto-renewal and gift cards
- [ ] Secret-shop your own funnel: book online as a new client. Is the marketing box unchecked? Is the first price all-in? Are conditional fees disclosed?
- [ ] Join and cancel your own membership by each channel
- [ ] Compare advertised prices in every listing with actual tickets; look for any fee charged on most tickets
- [ ] Review all live offers and giveaways for terms and end dates
- [ ] Spot-check 10 recent social posts for audio source, photo permission and disclosure
- [ ] Spot-check 20 random opted-in contacts for complete consent records
- [ ] Confirm two-factor authentication is on and former staff logins are removed
- [ ] Record the audit date and findings in one paragraph

### Annually (2-3 hours, plus attorney time if used)

- [ ] Re-validate every template in [scripts-and-templates.md](scripts-and-templates.md) against current law; update version numbers
- [ ] Send membership annual reminders
- [ ] Review gift card liability and unclaimed-property obligations with your accountant
- [ ] Re-count consumers per state (multi-location) against privacy thresholds; California's revenue threshold changes January 1, 2027 ([privacy-laws-by-state.md](privacy-laws-by-state.md))
- [ ] Check the new FTC civil penalty figure, normally published each January
- [ ] Staff refresher: 15 minutes on consent capture, opt-outs, reviews and photo permission; re-sign the policy
- [ ] Review vendor contracts and insurance coverage
- [ ] Purge or anonymize records past your retention period

### Trigger-based

Run the relevant section immediately when you: switch texting, email, review or booking software; launch a membership, package or gift card program; open in a new state; hire an agency or a front-desk employee; receive any complaint mentioning texts, billing or a review.

## A simple scorecard

Score each line 0 (no), 1 (partly) or 2 (yes) each quarter:

1. Marketing texts go only to documented opt-ins
2. Opt-outs from any channel are processed same day
3. Sends are inside the 10-7 window
4. Every email has footer and working unsubscribe
5. Every customer gets the same review request; no incentives
6. Advertised prices include all mandatory fees
7. Membership terms disclosed, consent recorded, easy cancel tested
8. Gift card paid value does not expire
9. All published images and audio are owned or licensed
10. Audit completed this quarter and logged

18-20: maintain. 14-17: fix within 30 days. Under 14: pause marketing texts and membership sales until items 1, 2 and 7 score 2.

## How a groomer makes money with this

- **Metric 1 is a growth number.** Raising documented text consent from 30% to 70% of a 1,000-client active base adds 400 contacts you can legally send gap-filling and rebooking texts to. If that list fills even one extra $85 appointment a week (unsourced estimates), it is about $4,400 a year from a checkbox.
- **Metric 8 doubles as your review engine**: the same coverage figure that proves you are not gating is the main driver of review volume.
- **Metric 9 protects recurring revenue**: catching cancellation friction early prevents chargebacks and account risk.
- **Put the monthly and quarterly audits on the calendar as recurring tasks** with a named owner. Fifteen minutes a month, about an hour a quarter and 2-3 hours once a year is the running cost of keeping your highest-return channels open.
