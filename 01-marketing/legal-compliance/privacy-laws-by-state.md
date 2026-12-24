---
title: State Privacy Laws and Thresholds
domain: marketing
type: legal-compliance
angle: privacy-laws-by-state
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [rule-status-tracker.md, scripts-and-templates.md, by-business-type.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../paid-social/retargeting.md, ../website-conversion-optimization/trust-signals.md, ../booking-funnel/new-client-intake.md, website-privacy-cookies-and-session-replay.md, state-quick-reference.md, ../../04-ai/risks-and-compliance/privacy-and-client-data.md]
sourcing: mixed
last_updated: 2026-12-24
---

# State Privacy Laws and Thresholds

> **Not legal advice.** Checked 2026-12-24. The count of state laws changes every legislative session, and most rows below rest on comparison tables, not each statute. Check your own state in the [IAPP state tracker](https://www.iapp.org/resources/article/us-state-privacy-laws-overview) before deciding a law does or does not apply to you.

## Short answer for most groomers

There is no general federal consumer privacy law. About two dozen states have "comprehensive" privacy laws: counts in late 2026 run to 23 or 24 enacted, depending on whether Florida's narrower law is included, with about 20 in effect ([Byte Back, June 2026](https://www.bytebacklaw.com/2026/06/u-s-state-privacy-law-landscape-expands-to-24-states-what-the-latest-legislative-wave-means-for-businesses/); [Osano](https://www.osano.com/articles/multi-state-privacy-compliance)). Almost all of them apply only above a size threshold that a single salon will not reach. **But three sets of obligations apply to every business regardless of size**, and those are where a groomer should spend effort:

1. **Do what your privacy policy says.** Breaking your own stated practices is a deceptive act under FTC Act Section 5 and state law.
2. **Data breach notification.** Every state has a breach notification statute ([Perkins Coie chart](https://perkinscoie.com/sites/default/files/2025-09/Security%20Breach%20Notification%20Law%20Chart%20--%20Sepetmber%202025_0.pdf)). If client names plus card or other sensitive data are exposed, you may have to notify clients and the state.
3. **Channel-specific consent**: text, email and Canadian rules in the other files of this folder.

## Thresholds: who the comprehensive laws cover

| State | Applies when (simplified) | Source and confidence |
|---|---|---|
| **California** (CCPA/CPRA) | Any one of: annual gross revenue over $26,625,000 (rising to $28,488,750 on January 1, 2027); buying, selling or sharing personal information of 100,000+ consumers or households; or 50%+ of revenue from selling or sharing personal information | [California privacy agency](https://www.cppa.ca.gov/regulations/cpi_adjustment.html); verified |
| **Virginia, Colorado, Utah, Iowa, Indiana, Kentucky, Oregon, New Jersey, Minnesota** | 100,000+ residents a year, or 25,000+ combined with revenue from selling data (the revenue share varies). Utah also requires $25 million in revenue | [Future of Privacy Forum report, December 2026](https://fpf.org/wp-content/uploads/2026/12/FPF-2026-Anatomy-of-a-State-Comprehensive-Privacy-Law-Report-R2.pdf), [Captain Compliance table](https://captaincompliance.com/education/state-privacy-law-thresholds/); agree with each other |
| **Lower-threshold states** | 35,000 residents: New Hampshire, Maryland, Rhode Island, and Delaware until December 31, 2026. **On January 1, 2027 Delaware drops to 10,000, or 5,000 if over 20% of revenue comes from selling data**; people whose data you use only to complete a payment do not count. Montana: 25,000 | [6 Del. C. 12D-103](https://delcode.delaware.gov/title6/c012d/index.html), opened; others per the same two sources |
| **Connecticut** | From July 1, 2026: 35,000 consumers (down from 100,000), **or** processing sensitive data, **or** offering personal data for sale | [Morgan Lewis, July 2026](https://www.morganlewis.com/pubs/2026/07/us-state-consumer-privacy-law-update-notable-changes-across-existing-frameworks); verified via search summary |
| **Texas and Nebraska** | No customer-count threshold. They apply to any business operating in the state that is **not** a small business under federal SBA size standards. Even exempt small businesses in Texas may not sell sensitive personal data without consent | [Tex. Bus. & Com. Code 541.107](https://texas.public.law/statutes/tex._bus._and_com._code_section_541.107), opened; Nebraska per the same two sources |
| **Florida** | "Controller" duties require more than $1 billion in global revenue | [Fla. Stat. 501.702](https://m.flsenate.gov/statutes/501.702) |
| **Tennessee** | Revenue over $25 million plus 175,000 residents, or 25,000 with over half of revenue from selling data | Same two sources |
| **Laws enacted in 2026** | Louisiana: any one of over $25 million revenue, data of 75,000+ consumers, or 50%+ of revenue from selling data (January 1, 2027). Oklahoma: 100,000, or 25,000 plus sales revenue (January 1, 2027). Alabama: more than 25,000, or over 25% of revenue from selling data (May 1, 2027). Vermont: 35,000, or sensitive data of 3,000, or offering data of 3,000 for sale (reported January 1, 2028) | [Captain Compliance](https://captaincompliance.com/education/state-privacy-law-thresholds/); dates per [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/12/time-for-a-tune-up-2027-privacy-and-ai-law-changes) |

### Does a grooming business hit these?

- A single salon with 2,000-5,000 client records: **no** in threshold states. Website visitors can count as "consumers" if you run tracking pixels, but a local site rarely sees 35,000 unique in-state visitors a year (unsourced estimate; check your analytics). Delaware salons with tracking pixels should count, since 10,000 is within reach.
- A salon in **Texas or Nebraska**: exempt as a small business under SBA size standards (for most service businesses the standard is revenue in the millions of dollars; look up your NAICS code), with the sensitive-data caveat.
- A salon in **Connecticut** that sells or shares data, or processes sensitive data: check the new triggers.
- A **multi-location group or franchise system** with a shared database, an app and ad retargeting across 20+ locations: thresholds can be reached. See [by-business-type.md](by-business-type.md).

## What "sensitive" data a groomer actually holds

Pet data (breed, vaccine records, behavior notes) is not personal data about a person in the sense these laws use, though it sits in the owner's record. The personal data you hold is ordinary: names, phones, emails, addresses, card tokens, gate codes and alarm instructions for mobile visits, sometimes notes about an owner's health or disability. Treat gate codes, home-access notes and any health notes as sensitive in practice: restrict who can see them and delete them when the client leaves.

## The baseline every groomer should run

- **A plain privacy policy on the website** stating what you collect, why, who you share it with (booking software, payment processor, email and text providers, ad platforms), and how to ask for deletion or to opt out. California's online privacy law requires a posted policy for any commercial site collecting personal information from California residents, with no size threshold; a business violates it only if it fails to post within 30 days of being notified ([Business and Professions Code 22575](https://california.public.law/codes/ca_bus_and_prof_code_section_22575)). Texting registration also requires a privacy policy that says phone numbers and consent are not shared for marketing ([../email-sms-marketing/deliverability-and-10dlc.md](../email-sms-marketing/deliverability-and-10dlc.md)).
- **Do not sell or trade your client list.** Not with a pet store, a trainer or a vet partner. Co-marketing should run the other way: each business messages its own list about the partner.
- **Uploading customer lists to ad platforms** (custom audiences) is "sharing" under California law if you are covered, and in any state it must be consistent with your privacy policy. Say so in the policy or do not do it.
- **Cookie and pixel disclosure.** If you run Meta or Google tracking, say so in the policy. A consent banner is not generally required in the US for a small business outside the comprehensive laws, though wiretap-style lawsuits over website trackers are common in California. What changes on January 1, 2027, and what to switch off: [website-privacy-cookies-and-session-replay.md](website-privacy-cookies-and-session-replay.md).
- **Security basics**: unique logins per staff member, two-factor authentication on booking, email and payment accounts, no client spreadsheets on personal phones, card data only inside the processor.
- **A breach plan on one page**: who to call (processor, insurer, attorney), where the state notification rules are, client notice template.
- **Retention**: purge or anonymize records of clients inactive for a set period (for example 3-4 years) after your win-back attempts are done. Keep consent records for five years after the last message, and never delete the opt-out list ([metrics.md](metrics.md)).

## Children and employees

Not a marketing issue for most groomers, but note: do not collect data from children under 13 online (the federal children's privacy law), and staff photos and videos used in marketing need the employee's consent ([copyright-and-image-rights.md](copyright-and-image-rights.md)).

## AI tools

Pasting client records into an AI chatbot or connecting an AI assistant to your booking system is a disclosure to a vendor. Use business accounts with data-protection terms and mention service providers in your policy. See [privacy and client data](../../04-ai/risks-and-compliance/privacy-and-client-data.md).

## How a groomer makes money with this

- **A visible privacy line raises opt-in rates.** "We never sell your number or share it with others for their marketing" (use it only if true) next to the phone field is cheap reassurance that gets more clients to give a mobile number and tick the text box ([../booking-funnel/new-client-intake.md](../booking-funnel/new-client-intake.md)).
- **Clean data is usable data.** Recording consent, source and last-visit date per client is both the privacy baseline and the foundation for segmentation and win-back campaigns ([../marketing-automation-crm/data-hygiene-and-fields.md](../marketing-automation-crm/data-hygiene-and-fields.md)).
- **Avoid the expensive event.** A breach of a few thousand records means notification costs, processor penalties and lost trust; two-factor authentication on four accounts is free.
- **Keep the list as your asset.** Never renting or trading it protects both compliance and the value of the business when you sell it.
- **Multi-location owners**: count your unique consumers per state once a year and compare against the chart; budget for a privacy review when you pass about 10,000 records in Delaware, 25,000 elsewhere or enter California at scale.
