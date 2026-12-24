---
title: Deliverability and 10DLC Registration
domain: marketing
type: email-sms-marketing
angle: deliverability-and-10dlc
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [list-building-and-consent.md, sms-strategy.md, tools-and-vendors.md, metrics.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/can-spam.md, ../website-conversion-optimization/website-platforms.md, ../marketing-automation-crm/booking-software-as-crm.md, rcs-and-whatsapp.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Deliverability and 10DLC Registration

A message that is blocked earns nothing. Two gatekeepers decide whether yours arrive: **mailbox providers** (Gmail, Yahoo, Outlook, Apple) for email and **mobile carriers** (AT&T, T-Mobile, Verizon) for SMS. Both now require senders to identify themselves.

## Part 1: Email deliverability

### What Gmail and Yahoo require

Google's sender guidelines ([Google Workspace Admin Help](https://support.google.com/a/answer/81126)) set two tiers:

| Requirement | All senders | Bulk senders (about 5,000+/day to Gmail) |
|---|---|---|
| SPF or DKIM authentication | Required | Both SPF **and** DKIM required |
| DMARC record | Recommended | Required (policy may be `p=none`) |
| From-domain alignment with SPF or DKIM | — | Required |
| TLS for transmission | Required | Required |
| Spam complaint rate in Postmaster Tools | Below 0.3%; aim under 0.1% | Below 0.3% |
| One-click unsubscribe on marketing mail | — | Required, plus visible link in body |
| Do not impersonate Gmail From: addresses | Required | Required |

Google treats a sender as "bulk" once it sends close to 5,000 messages to personal Gmail accounts in a day, and the status does not expire ([Google FAQ](https://support.google.com/a/answer/14229414)). Since November 2025 Gmail has been rejecting more mail that fails these rules, temporarily or for good (same FAQ). Yahoo asks for the same basics and the same 0.3% limit, but names no daily volume for "bulk". It wants the list-unsubscribe header on marketing mail and unsubscribes processed within **2 days** ([best practices](https://senders.yahooinc.com/best-practices), [FAQ](https://senders.yahooinc.com/faqs)); Google recommends 48 hours. Both are far shorter than the 10 business days US law allows. Microsoft announced similar authentication rules for domains sending over 5,000 a day to Outlook.com and Hotmail from May 5, 2025 ([Microsoft](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem/4399730), search excerpt). All were checked on December 24, 2026.

A grooming shop will never be a bulk sender by volume. Follow the bulk rules anyway: your email tool sends through shared infrastructure, and full authentication is what separates you from spammers on it.

### The gmail.com trap

Sending marketing email through an ESP with a From address like `yourshop@gmail.com` fails authentication, because you cannot authenticate a domain you do not control, and Gmail and Yahoo publish DMARC policies that cause such mail to be rejected or spam-foldered when sent from third-party servers (mechanism stated from general knowledge; Google's guideline says not to impersonate Gmail From: headers, [source](https://support.google.com/a/answer/81126)). **Use an address on your own domain** (`hello@yourshop.com`). A domain costs roughly $10-$20 a year (unsourced estimate).

### Setup checklist (one hour, once)

1. Own a domain; create a mailbox such as `hello@yourshop.com`.
2. In your ESP, open "domain authentication" and copy the DNS records it gives you.
3. At your domain registrar or DNS host, add:
   - the **DKIM** records (usually 2-3 CNAMEs),
   - an **SPF** TXT record or the include your ESP specifies (one SPF record per domain; merge includes rather than adding a second record),
   - a **DMARC** TXT record at `_dmarc.yourshop.com`, starting with `v=DMARC1; p=none; rua=mailto:hello@yourshop.com`.
4. Click "verify" in the ESP. Send a test to a Gmail address, open "Show original", and confirm SPF, DKIM and DMARC all say PASS.
5. If your booking software sends reminders "from" your domain, authenticate it too, or let it send from its own domain.
6. Register the domain in Google Postmaster Tools to see your spam rate once volume allows.

### Staying out of spam after setup

- **Complaints matter most.** Keep under 0.1% (1 complaint per 1,000 delivered). On a 600-contact list, a single complaint on a send is 0.17%, so list quality matters more for small senders than for large ones.
- **Send only to people who know you.** No purchased or scraped lists.
- **Sunset unengaged contacts:** no click/open and no visit in 12 months means out of campaigns.
- **Remove hard bounces** automatically (ESPs do this).
- **Consistent volume and identity:** same From name and address, regular cadence.
- **Easy unsubscribe.** A hidden link produces spam complaints instead, which are far worse.
- **New domain or tool:** warm up by sending first to your most engaged 100-200 contacts for two or three sends (unsourced estimate).

## Part 2: SMS deliverability and registration

### Why registration exists

US carriers require every business that texts from a standard 10-digit local number through software to register its **brand** (who you are) and **campaign** (what you send) with The Campaign Registry (TCR). Unregistered traffic is surcharged and filtered: carrier tables show unregistered SMS billed at $0.010 to $0.012 per message versus $0.0035 to $0.0050 for registered traffic ([Bandwidth carrier fees](https://www.bandwidth.com/support/en/articles/12823178)), and many providers block it outright. Treat an unregistered number as undeliverable.

If you text clients from a personal phone, this does not apply, but you also have no automation, no opt-out handling and no records. If you text through booking software or any SMS platform, the registration applies; often the software handles it and asks you for business details.

### Brand types and fees

Fees start with TCR and the carriers. TCR publishes no public price list, and vendors pass the fees on with or without a markup.

| Brand type | Who it is for | One-time | Monthly campaign fee | Limits |
|---|---|---|---|---|
| **Sole Proprietor** | One person with no EIN | $4.50 brand + $15 campaign review = **$19.50** | $2 | One campaign; about 1,000 segments a day to T-Mobile, 3,000 across carriers |
| **Low-Volume Standard** | Has an EIN; most salons | $4.50 + $15 = **$19.50** | $1.50 for a low-volume mixed campaign | 2,000 a day to T-Mobile, about 6,000 across carriers |
| **Standard** | EIN, high volume, large chains | $4.50 + $41.50 vetting + $15 = **$61** | $10 for most use cases | 2,000 a day to unlimited, by trust score |

Sources: brand, vetting and limits from [Twilio](https://www.twilio.com/docs/trust-hub/registrations/a2p-10dlc-brand); campaign review and monthly fees from [Telnyx](https://support.telnyx.com/en/articles/5634625-10dlc-fees-and-charges), which says it adds no markup.

**Your vendor's bill may differ.** HighLevel charges $22.50 or $64 as a bundle ([HighLevel](https://help.gohighlevel.com/support/solutions/articles/155000005200-a2p-10dlc-messaging-fees-registration-monthly-and-carr), November 2026). Bandwidth lists $9 per brand and $3 or $20 a month ([Bandwidth](https://www.bandwidth.com/support/en/articles/12823086), September 2026). SimpleTexting lists $4 once, and EZ Texting includes registration ([tools-and-vendors.md](tools-and-vendors.md)). Campaign fees usually start with a three-month minimum.

**Is a rejected campaign charged again?** Telnyx and [Vonage](https://api.support.vonage.com/hc/en-us/articles/360058158511-10-DLC-Pricing-and-Fees) (search excerpt) say yes, $15 each time. HighLevel says no. Ask before you submit.

**Steps**

1. Get the exact legal name, EIN and address from your IRS letter. A sole proprietor without an EIN uses the name on a government ID and a physical address, not a PO box, and confirms a PIN sent to a mobile phone within 24 hours ([Telnyx](https://support.telnyx.com/en/articles/13545282-guide-to-sole-proprietor-10dlc-brand-and-campaign-registration)). A business with LLC or Inc in its name must use an EIN.
2. Publish the privacy policy, SMS terms and opt-in form (checklist below).
3. Submit the **brand** through your booking or texting vendor. You cannot register with TCR yourself.
4. Submit the **campaign**: use case, description, opt-in flow, two or three sample messages.
5. Link the number to the approved campaign, then send a test to an AT&T, a T-Mobile and a Verizon phone.

**Timing.** Campaign review typically takes 2 to 3 business days at Telnyx (from its sole-proprietor guide) and up to 5 at [Twilio](https://www.twilio.com/docs/trust-hub/registrations/a2p-10dlc-campaign). A brand sent to manual review takes 7 business days or more (Twilio, search excerpt). Allow one to three weeks in all, longer after a rejection.

### What reviewers check (get-approved checklist)

1. **Legal name, EIN and address match IRS records exactly** (the name on your EIN letter, not your trade name, in the legal-name field).
2. **A live website** showing the business name, services, and contact details.
3. **A privacy policy** that states mobile opt-in data is not shared with third parties for marketing.
4. **Terms** or an SMS policy page with program description, frequency, "msg & data rates may apply", STOP/HELP.
5. **A visible opt-in method** the reviewer can verify: a web form screenshot or URL with the unticked checkbox and disclosure, or the keyword flow.
6. **Sample messages** that match the declared use case, include the brand name, and include opt-out language for marketing samples.
7. **Use case** chosen honestly: most groomers fit "low-volume mixed" (reminders + marketing) or "customer care + marketing".

Items 2-6 are the usual rejection reasons (unsourced estimate, consistent with provider guides). Opt-in copy is in [scripts-and-templates.md](scripts-and-templates.md).

### Toll-free numbers as an alternative

A toll-free number (8XX) goes through toll-free verification instead of 10DLC. It is no longer a lighter path: since early 2026 new toll-free submissions require a business registration number (EIN) for all business types except sole proprietors ([Twilio changelog, Feb 17, 2026](https://www.twilio.com/en-us/changelog/business-registration-numbers-required-for-toll-free-messaging-p)), and approval can take up to a week ([SimpleTexting](https://simpletexting.com/pricing/)). An unverified toll-free number cannot text the US or Canada at all ([Twilio](https://www.twilio.com/docs/messaging/compliance/toll-free/console-onboarding)). For a local business a **local number is usually the better choice**: clients recognize the area code, and you can text-enable the existing shop line.

### Carrier filtering after registration

Registered traffic can still be filtered. Avoid:

- public link shorteners;
- messages with no brand name;
- ALL CAPS, excessive punctuation, and words associated with prohibited categories;
- identical blasts to people who do not respond over many sends (prune non-responders from marketing lists);
- sudden volume spikes from a new number;
- high opt-out or complaint rates.

Monitor delivery rate per send; investigate anything under about 95% (unsourced estimate).

## Canada

10DLC is a US carrier system, but it reaches into Canada. A Canadian number that texts US phones needs full registration. For Canada-only texting, one large platform asks for either registration or an identity check on numbers bought since March 26, 2025, and neither on older ones ([HighLevel](https://help.gohighlevel.com/support/solutions/articles/155000004915)). No carrier or industry-association page confirming that rule was found, so ask your vendor. Consent law is separate: read [../legal-compliance/canada-casl.md](../legal-compliance/canada-casl.md).

## How a groomer makes money with this

- If your From address is a gmail.com or yahoo.com address inside an ESP, switch to your own domain and authenticate it this week; this alone can move your email from spam to inbox.
- Ask your booking-software or SMS vendor: "Is my number registered for A2P 10DLC, under which brand type, and what is my delivery rate?" Unregistered reminders that silently fail produce no-shows.
- Budget $19.50 to $25 once and $1.50 to $2 a month for a single shop. Prepare the website, privacy line and opt-in screenshot first; a rejection costs a week or more, and with some vendors another $15.
- Check SPF/DKIM/DMARC pass and delivery rate quarterly; put it on the calendar.
