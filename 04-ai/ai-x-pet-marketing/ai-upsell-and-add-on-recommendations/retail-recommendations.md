---
title: AI-assisted retail and home-care recommendations
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: retail-recommendations
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, recommendation-rules-by-breed-and-coat.md, scripts.md, by-business-type.md, ../personalized-pet-owner-messaging/_overview.md, ../ai-pet-lifecycle-marketing/_overview.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../02-pet-grooming/retail-and-product-sales/home-care-recommendation-system.md, ../../../02-pet-grooming/retail-and-product-sales/what-to-stock.md, ../../../02-pet-grooming/retail-and-product-sales/margins-and-keystone-pricing.md, ../../../02-pet-grooming/retail-and-product-sales/sales-tax-on-retail.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI-assisted retail and home-care recommendations

Retail is the weakest of the four upsell lines for most groomers and the one where AI hype is loudest. A groomer cannot beat Chewy or Amazon on price or range. The only edge is that the groomer has just had hands on this specific dog and can say "this brush, used this way, on this coat". AI's job is to turn that knowledge into a written, personalized home-care recommendation for every pet without the groomer writing anything. The sale follows from the advice, not the other way round.

What to stock, supplier terms and margin math are in [02-pet-grooming/retail-and-product-sales](../../../02-pet-grooming/retail-and-product-sales/_overview.md). This file covers the recommendation layer.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why bother, in numbers

- One small-business planning source puts retail at 10% to 20% of a typical grooming salon's revenue, at a 20% to 35% gross margin ([Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-salon-profit-margin); a blog estimate, not a survey). Many solo groomers sell close to nothing (unsourced estimate).
- Owners are doing more at home. APPA's 2026 dog report says 51% of dog owners groom at home, and that under economic pressure owners cut professional services before products; at-home dental care and grooming wipes grew ([APPA](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders); [Petfood Industry summary](https://www.petfoodindustry.com/pet-food-market/market-trends-and-reports/news/15831080/report-dog-owners-embrace-value-driven-spending), site refused our check).
- In human salons, a software vendor's consumer data says about 37% of clients usually or always act on a provider's recommendation ([Zenoti](https://www.zenoti.com/thecheckin/beauty-wellness-upselling-recommendations); vendor survey, beauty industry, read from a search excerpt, so verify before quoting).

Reading those together: the client is going to buy a brush and a shampoo somewhere. A specific recommendation from the person who grooms the dog is the best chance that some of that spend lands with you.

## The core SKU list (keep it short)

AI recommendations only work against a small, fixed catalog. If the model can choose from the whole internet it will recommend things you do not carry, or things that do not exist. Give it 10 to 15 SKUs:

| Need | SKU type | Example retail price (unsourced estimates) | Coat groups |
|---|---|---|---|
| Line brushing | Slicker brush, long pin | $18-$30 | Curly, drop, combination |
| Mat check | Steel comb, medium/coarse | $12-$18 | Curly, drop |
| Undercoat | Undercoat rake | $15-$25 | Double |
| Loose hair | Rubber curry or grooming mitt | $8-$14 | Short |
| Between-groom spray | Detangling or conditioning spray | $14-$20 | Curly, drop, combination |
| Bath at home | Gentle shampoo (the one you use) | $16-$24 | All |
| Face | Tear-stain wipes or face wash | $10-$16 | Drop, flat-faced breeds |
| Paws | Paw balm | $10-$15 | All, winter and summer |
| Teeth | Enzymatic toothpaste and finger brush kit | $10-$16 | All not bite-flagged |
| Smell | Cologne or deodorizing spray | $10-$14 | All without skin flags |
| Treat | Single-ingredient chews at the counter | $6-$12 | All (ask about allergies) |

Leave out supplements, calming products, flea and tick medication, ear medication and anything a vet should choose.

## The home-care card

The unit of recommendation is a card: three lines of advice and one product, handed over at pickup, or texted by 7pm to clients who agreed to marketing texts and have not opted out (Monday to Saturday, no legal holidays, business name and STOP line).

> **Milo's home care (goldendoodle, wavy fleece coat)**
> 1. Brush to the skin three times a week behind the ears, under the collar and in the armpits. These are where his mats started.
> 2. After brushing, run the comb through. If the comb stops, there is a tangle the brush skipped. If a mat is tight, or the skin is sore, swollen or smells, stop. Don't cut it; call your vet.
> 3. Dry him fully after rain or swimming; damp curls felt.
> **What we use on him:** long-pin slicker ($24) and steel comb ($14). Both are at the front desk, or reply BRUSH and we'll have them bagged at his next visit.

### Prompt to generate cards in bulk

```
You write home-care cards for a dog grooming salon. For each pet below write: a title line with name and coat in plain words; exactly three numbered care tips specific to the coat group and to the groomer's note; then ONE product recommendation chosen only from our catalog (below), with price.
Rules:
- Tips are about brushing, bathing, drying, nails, paws, face. No medical advice, no diagnosing, no supplements. If the note mentions a cut, bleeding, an injury or a pet that seems ill, write no card, only "PHONE THE OWNER, VET FIRST". If it mentions skin, ears, lumps, limping, weight, or a mat circling a leg, tail, ear or neck, write "Ask your vet about ___" and recommend no product for that issue.
- Do not recommend a product the client bought from us in the last 6 months (purchase list below).
- If nothing in the catalog fits, write "No product needed".
- 80 words maximum per card. Warm, plain, no exclamation marks, no pet-parent baby talk.
CATALOG: ...
PETS (name, breed, coat group, groomer note from today, past retail purchases): ...
```

A groomer reads each card before it goes out. That takes about ten seconds a card and catches the two errors that matter: wrong coat group, and advice that contradicts what the groomer told the owner in person. Anything urgent (bleeding, a hurt or squinting eye, trouble breathing, collapse, sudden lameness) is a call to the owner and a vet at once, not a card.

## Where the recommendation appears

| Moment | Format | Notes |
|---|---|---|
| Pickup | Printed card or a card on the counter screen | Product is physically next to the register. Highest conversion |
| Evening after the visit | Text with the three tips and the product line | Needs marketing-text consent because it names a product for sale; a tips-only version does not sell anything and is safer for clients without marketing consent. See [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md) |
| Report card or photo message | One line under the after photo | A product line makes it marketing: opted-in clients only, one line at most, and none on a report with a health finding |
| Before the next visit | A separate text: "It's [Business]. Want the slicker brush bagged for pickup Thursday? Reply STOP to opt out" | It sells something, so opted-in clients only, and never inside the appointment reminder. Good for mobile and home-based with little shelf space |
| First visit of a puppy | Puppy starter kit as a bundle | See [ai-pet-lifecycle-marketing](../ai-pet-lifecycle-marketing/_overview.md) |

## Replenishment

Consumables run out on a predictable clock. A simple rule beats a prediction model: shampoo and conditioning spray, remind at 10 weeks; toothpaste, 8 weeks; wipes, 6 weeks (unsourced estimates; adjust to bottle size). Time it a few days before the next appointment, as a separate marketing text to opted-in clients: "It's [Business]. Milo's detangling spray is probably running low. Want one set aside Thursday? Reply STOP to opt out." The model writes the line; the rule decides when.

## Dollar math

Assumptions: 3-groomer salon, about 450 appointments a month; home-care cards generated for every appointment; product bought on 8% of visits at an average $22 (unsourced planning estimates).

- Revenue: 450 x 8% x $22 = 36 sales, **$792 a month**.
- Gross profit at keystone (cost is half of retail, 50% margin before shrink and tax handling; unsourced, and note the blog figure above is lower at 20% to 35%): about **$280 to $400 a month**.
- Inventory needed: 12 SKUs x 4 units x about $9 average cost = roughly $430 on the shelf.
- Labor: generating and checking cards, about 30 minutes a day if done by hand in a chat tool, or roughly 10 hours a month. Against $280 to $400 of gross profit that is $28 to $40 an hour, so write one card per coat group and hand out the same seven, or merge fields into a template.

Solo mobile groomer (about 130 grooms a month): 8% x 130 x $22 = $229 a month revenue, about $100 gross profit. That is thin. For a van, the card is worth sending for retention reasons, with at most three or four SKUs carried on board.

Be honest about scale: retail from recommendations is a few hundred dollars a month of profit for a small shop. It is worth doing after pre-visit add-on offers and a maintenance plan are running, not before.

## Sales tax

Retail products are generally taxable even in states where grooming services are not; rules differ by state. See [sales-tax-on-retail.md](../../../02-pet-grooming/retail-and-product-sales/sales-tax-on-retail.md) and check your state revenue department.

## Guardrails

- **No health claims.** "Supports skin health", "treats hot spots", "calms anxiety" are claims you cannot back. The prompt bans them; the human check enforces it.
- **No invented products.** Closed catalog only.
- **No affiliate links disguised as advice.** If you send clients to an online store where you earn a commission, say so. FTC endorsement rules apply; see [ftc-reviews-and-endorsements.md](../../risks-and-compliance/ftc-reviews-and-endorsements.md).
- **Do not recommend what they already own.** Keep purchase history in the export.
- **The tool you use is what you sell.** A recommendation is believable when the client watched you use that brush on their dog.

## How a groomer makes money with this

- Cut your retail range to the 10 to 15 SKUs you actually use on dogs, and price them at keystone or better.
- Generate a home-care card for every dog this week from groomer notes, with one product line. Hand it over at pickup.
- Put the recommended product within arm's reach of the card. A recommendation for something in a back room does not sell.
- Add the two replenishment reminders (spray and shampoo at 10 weeks) as separate texts to opted-in clients, a few days before their next visit.
- Count product sales per 100 appointments before and after. If it is under 5 after six weeks, keep the cards for retention value and stop expecting retail to matter.
