---
title: AI-designed print and signage — flyers, door hangers, postcards, menus, banners, van wraps
domain: ai
type: generative-images-and-design
angle: print-and-signage
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, tool-comparison.md, brand-kit-and-consistency.md, prompts-and-templates.md, mistakes-and-failure-modes.md, revenue-impact.md, ../generative-copywriting/channel-by-channel-prompts.md, ../../../01-marketing/direct-mail-offline/eddm-and-postcards.md, ../../../03-pet-marketing/mobile-route-density-marketing/neighbor-and-street-offers.md, ../../../02-pet-grooming/service-menu/menu-architecture.md, ../../../03-pet-marketing/local-partnerships/, ../../../06-skills/design-and-brand/vistaprint--ai-connector.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI-designed print and signage

Print is where AI design saves the most money for a groomer, because the alternative was paying a designer $50-150 per piece or using the printer's clip-art template (unsourced estimate). It is also where AI images fail most visibly: a picture that looks fine on a phone prints blurry at banner size, and one wrong digit in a phone number costs a whole print run. This file covers file specs, what to put on each piece, and the dollar math. Who to mail and where to hang is in [01-marketing/direct-mail-offline](../../../01-marketing/direct-mail-offline/eddm-and-postcards.md) and [neighbor-and-street-offers.md](../../../03-pet-marketing/mobile-route-density-marketing/neighbor-and-street-offers.md).

## The four rules of AI print

1. **Layout tool for words, generator for pictures.** Type every word (name, price, phone, URL) as live text in Canva or Adobe Express. Never print text that an image generator drew.
2. **Size the file for the print, not the screen.** 300 pixels per inch at final size.
3. **Real dogs on the front.** A generated dog on a flyer is an implied claim about your work. Use your own photo with a release; rules in [licensing-and-authenticity.md](licensing-and-authenticity.md).
4. **Proof on paper before the run.** Print one copy on any printer at 100% size and read it from arm's length.

## File specs that prevent reprints

| Spec | What to set | Source |
|---|---|---|
| Resolution | 300 PPI at final print size; Vistaprint states this is its minimum for uploaded images | [Vistaprint](https://www.vistaprint.com/hub/print-resolution) |
| Bleed | Typically 0.125 in beyond the trim on every side; the printer's product template has the exact figure | [Vistaprint prepress checklist](https://www.vistaprint.com/hub/prepress-checklist/), [business card example](https://www.vistaprint.com/hub/business-card-file-prep/) |
| Safe zone | Keep text and logo at least 0.125 in inside the trim; many printers want more | Same |
| Color | CMYK; expect bright screen teal and orange to print duller | Printer guidance in search results; model knowledge |
| Export | PDF Print with fonts embedded; tick crop marks and bleed in Canva | Canva option names from model knowledge |

**Pixel math.** Multiply inches by 300.

| Piece | Trim size | Pixels needed at 300 PPI |
|---|---|---|
| Postcard | 4 x 6 in | 1200 x 1800 |
| EDDM flat (common) | 6.5 x 9 in | 1950 x 2700 |
| Flyer | 8.5 x 11 in | 2550 x 3300 |
| Door hanger | 4.25 x 11 in | 1275 x 3300 |
| Sandwich board insert | 24 x 36 in | 150 PPI is fine at viewing distance: 3600 x 5400 |
| Banner 2 x 6 ft | 24 x 72 in | 100 PPI is typical: 2400 x 7200. Ask the sign shop |

Large-format PPI figures are common sign-trade practice from model knowledge; confirm with your printer.

A ChatGPT image is reported at up to about 2,000 px on the long edge ([limits review](https://www.ai-toolbox.co/chatgpt-management-and-productivity/chatgpt-image-generation-limits-2026)). That covers a postcard at full bleed, and roughly a half-page image on a flyer. For anything bigger, use the generated image as a partial background, upscale it (see [photo-enhancement-and-background-removal.md](photo-enhancement-and-background-removal.md)), or use flat brand color instead. Logos must be vector, not upscaled.

## What goes on each piece

| Piece | One job | Must contain | AI helps with |
|---|---|---|---|
| Door hanger / neighbor card (mobile) | "I groom on your street" | Real van or dog photo, "We're on [street] every other [day]", one offer, QR to booking, phone | Layout, QR placement, three headline options |
| EDDM postcard | First visit | Big real before/after, offer with deadline, map or "5 minutes from [landmark]", QR + phone | Resizing, background, proof-reading |
| Counter price menu | Raise average ticket | Services in good/better/best order, add-ons with prices, "ask about" line | Table layout, hierarchy. Menu logic: [menu-architecture.md](../../../02-pet-grooming/service-menu/menu-architecture.md) |
| Rebooking card | Next appointment | Date line, "Pet unwell, or any bite, before then? Call your vet for illness, and tell us", "book before you leave" incentive (all discounts together: 5% at most with commission groomers, 10% for an owner who grooms and has empty slots) | Template only |
| Partner flyer (vet, pet store, daycare) | Referral | Partner's name, offer for their clients, tracking code. Nothing of value to a vet clinic or its staff | Variant per partner in minutes |
| Sandwich board / window cling | Walk-by awareness | 5 words or fewer, arrow or phone | Readability check |
| Van wrap | Moving billboard | Name, one line of what you do, phone or URL, big dog photo | Concept mockup only |

## Workflow: a door hanger in 30 minutes

1. Ask a chat assistant for copy (prompt in [prompts-and-templates.md](prompts-and-templates.md)): headline, 20-word body, offer, call to action.
2. Open Canva, choose the door hanger size your printer lists, apply the brand kit.
3. Drop in one real photo. Remove the background or tidy it; do not touch the dog.
4. Generate a QR code to your booking page with a tracking tag (e.g. `?utm_source=doorhanger&utm_campaign=maple-st`). Make it at least 1 inch square (unsourced rule of thumb) and test it with two phones.
5. Run the pre-press check below.
6. Export PDF Print with bleed and crop marks. Print one at home. Read every digit aloud.
7. Order.
8. Hang them on door handles, never in or on a mailbox (federal law), skip homes with a "no soliciting" sign, and check your city's handbill rules first ([details](../../../01-marketing/direct-mail-offline/flyers-door-hangers-print.md)).

Pre-press check prompt (upload the exported PDF or a screenshot):

```
Act as a print proof-reader. This is a [door hanger, 4.25 x 11 in] for my
dog grooming business. Check and list problems only:
1. Spelling and grammar, every word.
2. Phone number and URL: read them back to me character by character.
3. Anything within 1/8 inch of the edge that could be cut off.
4. Text smaller than about 8 pt or low contrast.
5. Is there exactly one offer, one deadline and one call to action?
6. Anything in the image that looks AI-generated or distorted (paws,
   eyes, leash, garbled lettering).
Do not rewrite the design.
```

The assistant cannot verify your phone number is correct. You compare its read-back to your real number.

## Van wraps and large signage

A wrap is a multi-year asset, so use AI for the concept and a wrap shop for the file.

- Cost: full cargo-van wraps are commonly quoted at about $2,500-$6,000 and partial wraps at about $1,200-$3,500 ([CostInsightHub](https://costinsighthub.com/us/auto/how-much-does-a-van-wrap-cost), [Wrapmate](https://blog.wrapmate.com/how-much-do-vehicle-wraps-cost/)). Get three local quotes.
- Reach: wrap vendors commonly cite 30,000-70,000 impressions a day ([AdQuick](https://www.adquick.com/car-wrap-advertising)); that is a vendor claim with no independent study found. An Outdoor Advertising Association figure reported by [Automotive Fleet](https://www.automotive-fleet.com/news/vehicle-wraps-offer-better-value-than-tv-radio-ads) puts wrap cost at about $0.77 per thousand impressions. A van parked in driveways in your own service area is worth more than highway impressions.
- AI's role: upload a side photo of your van and ask ChatGPT or Gemini for three mockups with your logo and colors. Take the best to the wrap shop as a brief. The shop builds the production file on a vehicle template from vector art.
- Legibility: name and phone readable in three seconds. A rule of thumb in the sign trade is about 1 inch of letter height per 10 feet of reading distance (model knowledge), so a phone number meant to be read from 50 feet should be 5 inches tall or more.
- Do not put a generated dog on a wrap. It will be on the van for five years, and wraps are where warped paws get noticed.

## Dollar math

**Postage and print inputs (as of Dec 2026).** EDDM Retail postage is $0.260 per piece since July 12, 2026 ([USPS Notice 123](https://pe.usps.com/Archive/PDF/DMMArchive20260712/Notice123.pdf)). The January 17, 2027 USPS change covers shipping services ([USPS](https://about.usps.com/newsroom/national-releases/2026/1112-usps-recommends-shipping-price-adjustments-for-2027.htm)), not mailing rates, per [Pitney Bowes](https://www.pitneybowes.com/us/blog/the-2027-usps-playbook-what-is-changing-what-it-is-costing-you-and-how-to-save.html); re-check before you mail. A 4 x 6 card is letter-size and not EDDM-eligible; a flat must exceed 6.125 in high, 11.5 in long or 0.25 in thick ([4OVER4 guide](https://v2.4over4.com/guide/eddm-pricing-explained)). Online print starting prices were listed at about $19.99 per 100 flyers, $25.99 per 100 postcards and $54.99 per 100 door hangers at Vistaprint in an undated review ([Fit Small Business](https://fitsmallbusiness.com/vistaprint-review/)); unit cost falls sharply at 500+ (unverified — check vendor site).

**Example A: mobile groomer, door hangers.** Assumptions: $110 per groom, 6 dogs a day; 500 hangers at about $0.30 each = $150 (unsourced estimate); hung on streets already on the route in 5 hours of walking; response 0.5-1% (unsourced estimate; door-to-door response varies widely); half of responders become 6-week regulars.

- New first grooms: 2.5-5, so $275-$550 immediately.
- Regulars: 1.25-2.5 on average. One regular at 8 visits a year is $880 a year.
- First-year revenue: about $1,240-$2,475, of which about $1,050-$2,100 is kept after fuel, supplies and card fees, on $150 of print plus five hours of walking. The route benefit (a new stop next to an existing stop saves drive time) is covered in [route-density-economics.md](../../../03-pet-marketing/mobile-route-density-marketing/route-density-economics.md).
- AI's share: it removed a $75-150 design fee and let you print a street-specific version ("We're on Maple St every other Tuesday") for the cost of five minutes.

**Example B: 3-groomer salon, EDDM.** 2,000 postcards to two carrier routes: postage 2,000 x $0.26 = $520; print about $300 (unsourced estimate); total about $820. At a 0.3-0.5% response (unsourced estimate) that is 6-10 new clients, or $82-$137 per new client. With an $80 average ticket and 6 visits a year for those who stay, a retained client brings $480 in year one. A commission salon keeps about $34 a visit, so $34 from a one-time client and about $205 from one who stays. To cover $820 in year one, about 4 of 6 responders must stay at the low response, or 3 of 10 at the high one. AI does not change the response rate much; it removes the design cost and makes it cheap to test two versions (split the routes, different QR tags).

## Where AI is not worth it

- Storefront channel letters, lit signs and anything needing a permit: the sign company designs to code.
- Embroidery and screen-print: needs vector art and limited colors; send the shop your logo file.
- A one-off "closed Monday" door sign: type it in a document.

## How a groomer makes money with this

- **Print street-specific and partner-specific versions.** Variable copy is nearly free with templates, and "we're on Maple St every other Tuesday" beats a generic flyer, without giving away a client's address (principle in [neighbor-and-street-offers.md](../../../03-pet-marketing/mobile-route-density-marketing/neighbor-and-street-offers.md)).
- **Put a tagged QR code on every printed piece** so you know which piece produced the booking. Track it per [revenue-impact.md](revenue-impact.md).
- **Redesign the counter menu first.** It is seen by every client, costs under $30 to reprint, and is the piece most likely to lift add-on sales.
- **Proof on paper, read digits aloud.** One avoided reprint of 2,000 postcards saves about $300.
- **Use AI for the wrap concept, pay the wrap shop for the file.**
