---
title: Accessibility and the ADA for Grooming Websites and Booking Flows
domain: pet-marketing
type: website-and-online-booking-conversion
angle: accessibility-and-ada
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, online-booking-flow.md, page-structure-and-copy.md, tools-and-builders.md, mistakes.md, by-business-type.md, ../marketing-compliance-and-legal/_overview.md, ../inquiry-and-phone-conversion/_overview.md, ../../01-marketing/website-conversion-optimization/accessibility-ada.md, ../../02-pet-grooming/insurance-liability/]
sourcing: mixed
last_updated: 2026-12-24
---

# Accessibility and the ADA for Grooming Sites

Lawsuit counts, state add-ons such as California's Unruh Act, overlay widgets, demand letters and the general fix list are in the [general accessibility file](../../01-marketing/website-conversion-optimization/accessibility-ada.md). This file covers what is particular to groomers: the booking flow, photo-heavy pages, home studios, relay calls and service dogs. It is general information, not legal advice.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What the law says, in its own words

- **Websites.** The Department of Justice says the ADA's requirements "apply to all the goods, services, privileges, or activities offered by public accommodations", including those offered on the web. It also says businesses "have flexibility in how they comply" and that it has no regulation setting detailed web standards. It points to WCAG as helpful guidance ([ADA.gov](https://www.ada.gov/resources/web-guidance/)). So no federal rule says a private groomer must meet a given WCAG level, but WCAG 2.1 AA is the sensible target.
- **Home studios.** Working from home is not an automatic exemption. Where a place of public accommodation is in a private residence, the part "used exclusively as a residence is not covered". The part used for the business, or for both, is covered, and coverage extends to the entry route, including the front sidewalk, door and hallways, and to areas clients use, including restrooms ([28 CFR 36.207](https://www.law.cornell.edu/cfr/text/28/36.207)). Whether your studio is a public accommodation is a question for a lawyer.
- **Mobile vans.** No source specific to grooming vans was found. Assume the website duty applies and ask a lawyer about the vehicle.
- **Phone calls.** Businesses must accept calls placed through relay services used by people who are deaf or have speech disabilities ([ADA.gov](https://www.ada.gov/resources/effective-communication/)).

State law can go further. Canada has separate provincial rules, summarized in the general file.

## Where grooming sites shut people out

| Common on groomer sites | Who it blocks | Fix |
|---|---|---|
| Price list as a photo of the wall menu | Screen-reader users; anyone zooming on a phone | Type it as a text table |
| "Pick the picture that matches your dog's coat" with no words | Blind and low-vision owners | Put the words on each option: "brushed regularly", "some tangles", "matted" |
| Calendar showing open days in green and full days in grey | Color-blind and low-vision owners | Add text: "3 openings", "Full" |
| Before-and-after gallery with no descriptions | Screen-reader users | Alt text naming breed, cut and change |
| Van walk-through or safety video without captions | Deaf owners; anyone watching muted | Add captions and correct them |
| Paw-print icon as the only Book button | Screen-reader users | Visible words: "Book online" |
| Small add-on checkboxes set close together | Owners with tremor or limited dexterity | Targets of at least 24 by 24 CSS pixels, the WCAG 2.2 AA minimum ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)) |
| "Call to book" as the only route | Deaf owners; owners with speech disabilities | Add online booking, text and email |
| Slot hold that expires with no warning | Anyone who needs more time | Ask the vendor for a warning and an extension |

These failures are common everywhere. WebAIM's 2026 scan found low-contrast text on 83.9% of one million home pages, missing image descriptions on 53.1% and unlabeled form fields on 51% ([WebAIM](https://webaim.org/projects/million/)).

**Alt text that works.** Weak: "IMG_2043" or "cute dog". Better: "Cream goldendoodle after a one-inch teddy bear cut, face rounded, ears trimmed to the jaw." It helps the owner judge your work, and it describes the photo to search engines too.

## The 20-minute test

Do this on your site and then on the vendor's booking page.

1. **Unplug the mouse (5 minutes).** Use Tab, Shift+Tab, Enter and the arrow keys. Can you see where you are, choose a service, pick a date and reach the deposit screen?
2. **Turn on VoiceOver or TalkBack (5 minutes).** Close your eyes and book a bath. Does each field say what it wants? Are dates and "full" days read aloud?
3. **Zoom to 200% (3 minutes).** Does the price table still read? Does the sticky Book bar cover the form?
4. **Make a mistake (3 minutes).** Leave weight blank. Does the page say in words what is wrong?
5. **Run a free checker such as WAVE (4 minutes).** Fix contrast, labels and empty links first.

Stop before paying, or cancel the test booking. Write down the date and each result.

## When the booking tool fails

You usually cannot fix the vendor's page, but you can report the problem and offer another way in.

**Email to the vendor**

> Hi, I use [Software] for online booking at [Salon Name]. In a test on [date], I could not [choose a date using only the keyboard / hear which days are full with VoiceOver]. Please tell me (1) whether this is a known issue, (2) when it will be fixed, and (3) whether you have an accessibility conformance report (VPAT) for the client booking page.

**Line beside every Book button**

> Trouble booking online? Text or call [Phone] or email [Email]. We'll book it for you at the same price.

Honor any online-only offer for people who book this way. Then make sure someone replies: a promised alternative that goes to a full voicemail box is not one ([inquiry and phone conversion](../inquiry-and-phone-conversion/_overview.md)).

## Accessibility statement

Put it in the footer and edit it to be true.

> **Accessibility at [Salon Name].** We want every pet owner to be able to use this site and book with us. We last tested it on [date] and are working on [known issue]. If something doesn't work for you, call or text [Phone] or email [Email], and we'll help you book, send prices or complete forms another way. Our entrance is [step-free / has one step; call and we'll meet you outside].

Do not claim "fully ADA compliant" or "WCAG certified". You would have to prove it.

## Front-desk rules that belong with the website

**Relay calls.** Train staff not to hang up when an operator introduces the call.

> "Thanks, I'm familiar with relay. This is [Name] at [Salon Name]. How can I help?"

**A client's service dog in the lobby.** Where the need is not obvious, staff may ask only whether the dog is a service animal required because of a disability, and what work or task it has been trained to perform. They may not ask for papers or a demonstration ([ADA.gov](https://www.ada.gov/topics/service-animals/)). Allergies and fear of dogs are not valid reasons to refuse. A dog can be removed if it is out of control and the handler does not act, or if it is not housebroken ([ADA.gov FAQ page](https://www.ada.gov/resources/service-animals-2010-requirements/)).

**A service dog booked for a groom.** The rule against pet fees covers charges other customers without animals do not pay (same page). Reading that as leaving your normal grooming price in place is our interpretation, not a quoted rule. Some handlers will want to stay close; decide in advance where they can wait.

## What it costs and what it returns

Illustration with unsourced inputs: a salon with 500 visitors a month converts 3%, or 15 bookings. If fixes let one extra owner a month finish a booking, that is 12 a year. At a 90% show rate and $297.50 of first-year revenue ([model](revenue-impact.md)), 12 x 0.90 x $297.50 = **$3,213** in sales, about $1,450 of it kept at a 45% margin. An afternoon of your time, or a few hundred dollars for a freelancer, is recovered quickly.

A US small business may also be able to claim the Disabled Access Credit, 50% of eligible access costs on Form 8826, if in the prior year it had revenue of $1 million or less or no more than 30 full-time workers ([IRS](https://www.irs.gov/newsroom/tax-benefits-to-help-offset-the-cost-of-making-businesses-accessible-to-people-with-disabilities)). The IRS page does not say whether website work qualifies. Ask your tax preparer.

## How a groomer makes money with this

- Retype the price list and add words to every picture choice in the booking flow today. Both also help hurried owners on phones.
- Put the "Trouble booking online?" line beside each Book button. It catches bookings lost to any fault in the tool, not only access problems.
- Run the 20-minute test each quarter and keep the dated notes.
- Ask for the vendor's conformance report before signing a software contract, while you still have leverage.
- Describe your before-and-after photos properly. The gallery is your strongest sales page, and right now some owners cannot see it.
