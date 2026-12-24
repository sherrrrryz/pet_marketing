---
title: Website Privacy, Cookies and Session Replay
domain: marketing
type: legal-compliance
angle: website-privacy-cookies-and-session-replay
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [privacy-laws-by-state.md, demand-letters-and-insurance.md, rule-status-tracker.md, tools-and-vendors.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../paid-social/retargeting.md, ../../04-ai/risks-and-compliance/privacy-and-client-data.md, ../../04-ai/risks-and-compliance/call-recording-consent.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Website Privacy, Cookies and Session Replay

> **Not legal advice.** Checked 2026-12-24. Most state privacy laws only reach businesses larger than one salon ([thresholds](privacy-laws-by-state.md)). Website wiretap claims are different: the California sections below set no size threshold.

## The short version

1. Post an accurate privacy policy.
2. Remove session replay. If you must keep it, mask all fields, exclude forms, load it only after consent and delete recordings after 30 days.
3. Keep trackers off booking, intake and login pages.
4. If you have meaningful California traffic, block non-essential trackers until the visitor agrees.
5. Announce recording before phone calls and chat.

## California wiretap claims (CIPA) today

The California Invasion of Privacy Act dates from the telephone era. Plaintiffs use it against chat boxes, pixels and recording scripts. A person can sue for $5,000 per violation or three times actual damages, whichever is greater, without proving actual damages ([Penal Code 637.2](https://california.public.law/codes/ca_penal_code_section_637.2)).

| Section | Website theory | Private lawsuits after January 1, 2027 |
|---|---|---|
| 631 | A vendor reads the visitor's messages in transit | **Still allowed** |
| 632, 632.7 | Recording a confidential or mobile-phone communication | **Still allowed** |
| 638.51 | A tracker acts as a "pen register," logging addressing data | **No**, for websites and apps. Only the attorney general may sue |

**SB 690** makes that last change. The governor signed it on September 30, 2026. It takes effect January 1, 2027 and also reaches pending claims in suits filed within the two years before that date ([Pillsbury](https://www.pillsburylaw.com/en/news-and-insights/governor-newsom-sb690-private-cipa-pen-register-trap-trace-website-tracking-suits.html)). It does not cover demand letters sent before a suit ([Sidley](https://www.sidley.com/en/insights/newsupdates/2026/09/californias-sb-690-clears-the-legislature-what-it-means-for-cipa-website-tracking-claims)). An earlier version with a broad "commercial business purpose" exemption was dropped, so older articles describing that exemption are out of date. The signed text itself was not opened here.

**Practical reading:** a letter relying only on a pen-register theory gets weaker in 2027. One about chat or session replay does not.

### How courts have been ruling

Results differ by judge. From [Covington's 2025 review](https://www.insideclassactions.com/2026/01/27/2025-website-wiretapping-roundup/):

- **Consent worked.** In Lakes v. Ubisoft, a cookie banner and policy defeated the claims.
- **Timing matters.** In Torres v. Prudential, session replay data was not shown to have been read while in transit.
- **Harm matters in federal court.** After the Ninth Circuit's Popa v. Microsoft (August 2025), some tracking cases failed because no concrete injury was shown. State courts can apply different standing rules.

A June 2025 unpublished Ninth Circuit decision, Mikulsky v. Bloomingdale's, went the other way and revived a session-replay claim (search summary). No later controlling decision was found.

## Tools on a typical grooming site

| Tool | Risk | What to do |
|---|---|---|
| **Session replay or heatmaps** (records clicks and typing) | High | Remove. If kept: mask all fields, exclude forms, load after consent, delete after 30 days |
| **Chat widget or AI assistant** | High | Notice above the box before typing starts; vendor may not reuse the content |
| **Ad pixel** (Meta, TikTok, Google) | Medium | Load after consent; never on intake forms |
| **Analytics** | Lower | Disclose; restrict data sharing |
| **Embedded booking page** | Depends | Ask the vendor which trackers it loads |
| **Embedded map or video** | Lower | Disclose, or use a click-to-load image |
| **Call-tracking number** | High if recorded | Announce recording at the start |

Risk ratings are our judgment from the cases above.

### Chat notice

> "If your pet is hurt or unwell, please call your vet now, don't wait for us. Chat is handled by [Vendor], which records and stores this conversation for us. By sending a message you agree. Prefer not to? Call [phone]. [Privacy Policy]"

## Cookie banner: when and how

No general US rule was found that requires a small business outside the state privacy laws to show a banner. It is still a useful defense for a site with California visitors, if it works:

- Non-essential tools load **after** a click on Accept, not before.
- Decline is as easy to find as Accept.
- "By using this site you agree" is weak evidence of consent.
- The choice is recorded.

A banner that says "we ask first" while pixels fire on page load is worse than none, because it is a false statement.

## Ten-minute self-check

1. Open your site in a private browser window.
2. Open developer tools and choose the Network tab.
3. Load the home page and touch nothing. Search the list for "facebook," "tiktok," "clarity," "hotjar" and "doubleclick." If any appear now, they are loading before consent; fix that first.
4. Click Decline and reload. Those names should be gone.
5. Repeat on booking and intake pages.
6. Save screenshots with the date.

## What the policy must say

California requires a posted policy if your site collects personal information from its residents, whatever your size ([22575](https://california.public.law/codes/ca_bus_and_prof_code_section_22575)). It must cover the types of information collected and shared, how you announce changes, how you respond to "do not track" signals, whether others track visitors across sites, any process for reviewing or changing the data, and the policy's effective date. You are in violation of the posting duty only if you fail to post within 30 days of notice.

> "Our site uses [analytics tool] to count visits and, if you accept, [ad platform] to show our ads elsewhere. [Booking vendor] and [chat vendor] receive what you type into their tools. We do not sell your information. To see, correct or delete it, email [address]. [Ad and analytics companies] may collect information about your visits here and on other sites over time. Our site [does / does not] respond to browser 'do not track' signals. We will post changes on this page. Effective [date]."

This is a starting point, not a complete policy.

Delete any sentence that is not true for you.

## If a letter arrives

Capture the current settings, then turn off the tool named. Do not explain your technology in a reply. Follow [the 72-hour steps](demand-letters-and-insurance.md) and ask a lawyer whether SB 690 affects the claim.

## Outside California

Other states have wiretap laws that plaintiffs have used against websites, including Pennsylvania, Massachusetts and Florida (general knowledge; current status not researched). The same setup reduces the risk there. For Canada, see the [Canada page](../../04-ai/risks-and-compliance/canada.md).

## Worked example (hypothetical)

A salon runs a free session-replay script for 14 months and looks at it twice. A demand letter from one visitor asks for $5,000. Two to four hours of a lawyer at $400 costs $800 to $1,600 (unsourced estimate). Removing the script takes ten minutes and loses nothing. The ad pixel, which supports retargeting that brings in bookings, is worth keeping behind a consent click.

## How a groomer makes money with this

- **Keep the trackers that earn money and remove the rest.** Fewer scripts also help mobile pages load faster.
- **Track the booking, not the typing.** A "booking completed" event tells you which ad worked without sending form contents anywhere. Fire it on the confirmation page only, after consent.
- **Use the privacy line as reassurance** beside the phone field. Clients who trust the form are more likely to finish it.
