---
title: Website Accessibility and the ADA for a Grooming Business
domain: marketing
type: website-conversion-optimization
angle: accessibility-ada
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [cro-audit-checklist.md, mobile-and-speed.md, tools-and-vendors.md, scripts-and-templates.md, ../legal-compliance/_overview.md, ../legal-compliance/privacy-laws-by-state.md, ../legal-compliance/canada-casl.md, ../../02-pet-grooming/]
sourcing: mixed
last_updated: 2026-12-24
---

# Website Accessibility and the ADA

**Not legal advice.** This is an orientation for owners. Booking-flow tests and service-dog rules for groomers are in the [pet-specific accessibility file](../../03-pet-marketing/website-and-online-booking-conversion/accessibility-and-ada.md). Rules differ by state and court; talk to a lawyer if you receive a demand letter.

## Why a groomer should care

1. **Customers.** People with low vision, color blindness, tremor, hearing loss or cognitive disabilities own pets and book groomers. About 28.7% of US adults report a disability ([CDC](https://www.cdc.gov/disability-and-health/articles-documents/disability-and-health-data-now.html), 2022 data, search excerpt). A site they cannot use is a booking you do not get.
2. **Conversion.** Most accessibility fixes — readable contrast, big tap targets, labeled forms, clear link text — are also conversion fixes for everyone on a phone in sunlight.
3. **Legal exposure.** Small businesses do get sued over websites. Federal filings rose in 2025 after two years of decline.

## The law in plain terms (US)

- **ADA Title III** bars disability discrimination by "places of public accommodation", a list that names barber shops, beauty shops and any "other service establishment" ([28 CFR 36.104](https://www.law.cornell.edu/cfr/text/28/36.104)). A grooming salon is not named, but it fits that last group (our reading).
- The Department of Justice's position, restated in its March 2022 web guidance, is that the ADA applies to the websites of businesses open to the public ([ADA.gov web guidance](https://www.ada.gov/resources/web-guidance); [DOJ announcement](https://www.justice.gov/archives/opa/pr/justice-department-issues-web-accessibility-guidance-under-americans-disabilities-act)).
- **There is no federal regulation setting a technical standard for private businesses.** ADA.gov says businesses "have flexibility in how they comply" and points to WCAG as helpful guidance. The DOJ's 2024 rule adopting WCAG 2.1 Level AA covers state and local governments only, and in April 2026 its deadlines moved to April 2027 and April 2028 ([ADA.gov](https://www.ada.gov/resources/2024-03-08-web-rule/)). Anyone who says that rule binds your salon is wrong. In practice, courts, settlements and DOJ enforcement treat **WCAG 2.1 AA** as the benchmark for Title III ([Business Law Today, ABA, 2025](https://businesslawtoday.org/2025/08/digital-accessibility-under-title-iii-of-the-ada-recent-developments-and-risk-mitigation-best-practices/)).
- Federal courts disagree on whether a website must be tied to a physical location to be covered (model knowledge). A salon with a storefront falls on the covered side of that debate; mobile and home-based groomers should assume coverage too.
- **A private ADA suit** can win a court order to fix the site, plus legal fees. Money damages come only in cases the Attorney General brings ([42 USC 12188](https://www.law.cornell.edu/uscode/text/42/12188); fees are general knowledge). **State laws add money**: California's Unruh Act allows at least $4,000 plus legal fees ([California Civil Rights Department](https://calcivilrights.ca.gov/unruh/), search excerpt). New York state and city human-rights laws are also commonly used (model knowledge).

## How big is the risk

| Measure | Figure | Source |
|---|---|---|
| Digital accessibility lawsuits, 2025 | 5,114: 3,210 federal, plus 1,904 in New York and California state courts | [UsableNet](https://info.usablenet.com/2025-year-end-report-on-web-accessibility-lawsuits) |
| Federal website accessibility suits, 2025 | 3,117, up 27% on 2024; 36% of all federal ADA Title III filings | [Seyfarth Shaw](https://www.adatitleiii.com/2026/03/federal-court-website-accessibility-lawsuit-filings-bounce-back-in-2025/) |
| Federal suits by state, 2025 | New York 1,021; Florida 961 (up from 470); Illinois 585; California 4 | [Seyfarth Shaw](https://www.adatitleiii.com/2026/03/federal-court-website-accessibility-lawsuit-filings-bounce-back-in-2025/). Many California cases go to state court instead |
| Repeat targets | 1,427 suits in 2025 hit companies already sued | [UsableNet](https://info.usablenet.com/2025-year-end-report-on-web-accessibility-lawsuits) full report; not shown on its public page, so not rechecked |

Most targets are e-commerce and restaurant sites, and reports describe smaller businesses as frequent defendants ([Hawaii Tribune-Herald, syndicated](https://www.hawaiitribune-herald.com/syndicated/website-accessibility-lawsuits-are-rising-and-smaller-businesses-are-frequent-targets)). A local groomer's absolute risk is low but not zero, highest in NY, FL, CA and IL, and higher if you sell products online. Typical small-business settlements are commonly reported in the low five figures including fees (unsourced estimate).

## Overlay widgets are not a shield

Products promising instant compliance from one line of JavaScript have a poor record. The FTC's 2025 final order required accessiBe to pay $1 million and barred it from claiming its automated tool makes sites WCAG-compliant without evidence ([FTC](https://ftc.gov/news-events/news/press-releases/2025/04/ftc-approves-final-order-requiring-accessibe-pay-1-million)). Sites running overlays continue to be named in lawsuits (model knowledge; UsableNet's reports track this). Fix the site itself.

## What WCAG asks for, in owner language

WCAG organizes requirements under four principles: perceivable, operable, understandable, robust. WCAG 2.2 has been the current W3C recommendation since October 5, 2023; it keeps nearly all of 2.1, so meeting 2.2 AA covers the 2.1 AA benchmark in practice ([W3C](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)). The failures automated scans actually find on home pages are few and repetitive: 95.9% of the top million home pages had detectable failures in 2026, dominated by low-contrast text (83.9% of pages), missing image alt text (53.1%) and unlabeled form fields (51%) ([WebAIM Million](https://webaim.org/projects/million/)). Six error types make up about 96% of what is detected.

## The practical fix list (most sites: one afternoon)

| # | Fix | How to check | Effort |
|---|---|---|---|
| 1 | **Contrast**: body text at least 4.5:1 against its background; large text 3:1 (WCAG AA) | WebAIM Contrast Checker; WAVE | Change two or three theme colors |
| 2 | **Alt text** on every meaningful image ("Shih Tzu after a teddy-bear trim"); empty alt on decorative ones | WAVE | 20-40 minutes |
| 3 | **Form labels**: every field has a visible label, not just placeholder text; errors explained in text | WAVE; try the form | Builder settings |
| 4 | **Link and button names**: "Book a groom", not "Click here"; icon-only buttons (phone, menu, social) have accessible names | WAVE "empty link/button" errors | 15 minutes |
| 5 | **Keyboard access**: Tab through the site and the booking flow; focus is visible; nothing traps you | Laptop, no mouse | Test 10 minutes; fixes vary |
| 6 | **Headings in order**: one H1, logical H2/H3 | WAVE structure tab | 10 minutes |
| 7 | **Page language set** and descriptive page titles | Lighthouse | Builder setting |
| 8 | **No text baked into images**: prices, hours and promos must be real text | Look | Retype |
| 9 | **Captions** on videos with speech | Watch muted | Auto-caption, then correct |
| 10 | **Tap targets** at least 24 × 24 px, ideally 44+ ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)) | Thumb test | Theme spacing |
| 11 | **No autoplay** audio/video; motion can be paused | Look | Remove |
| 12 | **PDFs**: replace PDF price lists and intake forms with web pages/forms | Look | 30-60 minutes |
| 13 | **Accessibility statement** with phone and email for help, linked in the footer | Template in [`scripts-and-templates.md`](scripts-and-templates.md) | 10 minutes |

**Third-party booking widgets** are part of your site in a visitor's eyes. Tab through the booking flow; if it fails, report it to the vendor in writing and offer phone/text booking prominently as an alternative path ([`../booking-funnel/online-booking-ux.md`](../booking-funnel/online-booking-ux.md)).

Automated tools catch only a portion of issues (commonly estimated at 30-40%; unsourced estimate). The keyboard test and a five-minute screen-reader pass (VoiceOver on iPhone, TalkBack on Android) cover much of the rest for a small site.

## If you get a demand letter

Do not ignore it, and do not argue by email. Save a dated copy of your site and your fix log, tell your insurer in writing, and call a lawyer if there are court papers. The first-72-hours checklist and a holding reply are in [`../legal-compliance/demand-letters-and-insurance.md`](../legal-compliance/demand-letters-and-insurance.md).

## Tax help

The IRS Disabled Access Credit gives eligible small businesses (prior-year revenue of $1 million or less, or 30 or fewer full-time employees) a non-refundable credit of 50% of eligible access expenditures, claimed on Form 8826, and it can be claimed each year expenses are incurred ([IRS](https://www.irs.gov/newsroom/tax-benefits-to-help-offset-the-cost-of-making-businesses-accessible-to-people-with-disabilities)). It covers yearly spending above $250 and up to $10,250, so the most you can get is $5,000 ([ADA.gov](https://www.ada.gov/resources/tax-incentives-businesses), search excerpt; the $5,000 cap is on [Form 8826](https://www.irs.gov/pub/irs-pdf/f8826.pdf)). The IRS page does not address websites specifically; ask your CPA whether your web accessibility spending qualifies.

## Canada

Canadian groomers face provincial rules instead of the ADA. Ontario requires businesses with 50 or more employees to meet WCAG 2.0 AA on public websites ([Ontario](https://www.ontario.ca/page/how-make-websites-accessible), search excerpt). Other provinces have their own acts (model knowledge; check yours). Smaller businesses still have human-rights-code duties to accommodate.

## How a groomer makes money with this

- Run WAVE on your homepage and booking page; fix contrast, alt text, labels and link names this week. The same fixes make the site easier for every phone user, which lifts bookings.
- Skip overlay subscriptions (often $40-$100+ a month; unsourced estimate) and put a few hundred dollars into a one-time template fix instead.
- Publish an accessibility statement with a direct phone/text line; it converts disabled customers and shows good faith.
- Keep a dated log of audits and fixes, and ask your CPA about the Disabled Access Credit for what you spend.
