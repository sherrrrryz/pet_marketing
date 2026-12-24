---
title: Power and water systems on a grooming van or trailer
domain: pet-grooming
type: mobile-grooming-operations
angle: power-and-water-systems
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [./converters-and-van-prices.md, ./operating-costs-per-day.md, ./maintenance-and-downtime.md, ./weather-winter-and-heat.md, ../equipment-tools-products/mobile-equipment.md, ../equipment-tools-products/dryers.md, ../licensing-regulation/mobile-specific-rules.md, ../safety-animal-handling/dryer-and-heat-safety.md, ../daily-operations-sops/bathing-and-drying-efficiency.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Power and water systems

Power and water decide how many dogs the unit can do before it has to go home. Size them for your worst day (five big dogs in August), not your average one.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What draws power

Figures from a portable-power vendor's sizing guide ([UDPOWER](https://udpwr.com/blogs/portable-power-station-knowledge/mobile-dog-grooming-van-portable-power-station)); it sells batteries, so treat it as indicative.

| Load | Draw | Typical use |
|---|---|---|
| Dual-motor high-velocity dryer | 2,040 W (17 A) | 20 to 35 min on a large dog |
| Single-motor HV dryers | 1,350 to 1,400 W | 15 to 25 min |
| 2.5-gallon electric water heater | 1,440 W | about 360 Wh per 15-minute reheat |
| Rooftop A/C, 13,500 BTU class | 1,200 to 1,600 W | continuous on hot days |
| Table lift, pump, lights, clippers | under 300 W combined | small |

Energy per dog in the same guide: about 390 Wh for a small short coat, 650 Wh for a medium curly coat, and 1,080 to 1,440 Wh for a large double coat.

**Peak load.** Dryer 2,040 W + A/C 1,400 W + water heater 1,440 W = 4,880 W at the same moment. That is why a single 2,400 to 3,000 W inverter trips, and why Wag'n Tails fits dual 3,000 W inverters ([Dyna Groom page](https://www.wagntails.com/all-vehicles/dyna-groom-van-2/)).

**Daily energy (my arithmetic).** Five medium dogs × 650 Wh = 3.3 kWh. Add A/C for 8 hours at 1.4 kW = 11.2 kWh. A summer day is about 14.5 kWh; a mild day under 5 kWh. Air conditioning, not the dryer, sizes the battery in the South.

## Three ways to get the power

| | Generator | Lithium + inverter | Client shore power |
|---|---|---|---|
| How it works | Onboard gasoline, diesel or propane generator runs while you groom | Battery bank charged overnight from an outlet, inverters make 120 V | Extension cord to the client's outlet |
| Running cost | 0.3 gal/h idling to 0.9 at full load on gasoline for an Onan QG 7000i ([Cummins spec sheet](https://apelectric.com/content/PDF/Cummins/70hglca-8312_spec_sheet.pdf)): about $10 to $15 a day at 6 hours ([working](./operating-costs-per-day.md)) | Overnight electricity, about $1.70 a day (unsourced estimate) | Free to you |
| Noise and fumes | Loud; carbon monoxide hazard ([rules below](#safety-exhaust-propane-batteries-cords)); HOA complaints | Near silent | Silent |
| Maintenance | Oil, filters, plugs by run-hours; the most common no-start causes are simple | Almost none; a trailer builder quotes 10 to 15 years of pack life ([Groomer to Groomer, Feb 2026](https://digital.groomertogroomer.com/issue/february-2026/whats-new-in-mobile-grooming/)) | None |
| Limits | Fuel only | Pack size; cold slows charging; long A/C days | Household 15 A circuit (1,800 W, about 1,440 W continuous) cannot run a dual-motor dryer, or a dryer and A/C together; clients may dislike it ([Groomer to Groomer, Nov 2024](https://digital.groomertogroomer.com/issue/november-2024/the-mobile-grooming-model-what-to-consider-before-you-hit-the-road/)) |
| Up-front cost | Lower | Higher (same Feb 2026 article) | Lowest |

New vans now lead with lithium. In the February 2026 trade round-up, Wag'n Tails, Hanvey (the all-electric BVE, one overnight charge for a 10-hour day), Mobile Grooming World (all-inverter, no generator) and Gryphon all lead with battery systems; generators remain available: Wag'n Tails still offers gasoline and diesel options, and most of Bella's trailers carry a 13,000 W tri-fuel unit.

### Sizing a lithium system: a check you can do

Wag'n Tails' standard pack is 1,200 Ah and the Endura upgrade is 1,600 Ah for $4,000; Endura charges from a standard 20-amp outlet where the earlier system needed a dedicated 30-amp one ([Wag'n Tails](https://wagntails.com/cleanpower-system/)). The page gives no voltage. **If** the packs are 12-volt class, that is roughly 15 kWh and 20 kWh (my assumption and arithmetic; ask the converter for kWh).

- Against a 14.5 kWh summer day, 15 kWh has no margin; 20 kWh does.
- A 20-amp, 120 V outlet delivers about 1.9 kW continuously, so a 10-hour overnight charge returns about 19 kWh (my arithmetic). A deeply drained big pack needs the full night.
- Ask every converter the same four questions: usable kWh, continuous inverter watts, hours to recharge from empty on a 20-amp outlet, and whether it can charge from the engine while driving.

Questions for a groomer employing others: can the groomer charge the van at their own home? A dedicated outdoor outlet on its own breaker costs a few hundred dollars to install (unsourced estimate) and is cheaper than one dead-battery day.

## Safety: exhaust, propane, batteries, cords

These four can kill or burn you, an employee or a dog. Your manuals and local code come first.

**Generator exhaust (carbon monoxide).** Carbon monoxide has no smell, so "I would notice the exhaust" is not protection.

- Fit a working carbon monoxide alarm in the salon and test it before each start. Check your generator's model and serial number for a recall. The Onan manual for the QG 5500 and 7000 also requires an exhaust-leak check at every start and after every eight hours of running, and a shutdown and repair if you find one ([Cummins Onan manual](https://cdn.shopify.com/s/files/1/1163/1976/files/cummins_qg7000_manual.pdf)).
- **Do not run roof vents or exhaust fans while parked with the generator running.** The same manual warns that a fan can pull exhaust into the vehicle. If you need ventilation, ask the converter how to get it safely on your layout.
- Park so exhaust blows away from the van. Walls, snow banks, tall grass and other vehicles trap it. Never run it in a garage, even with the door open. Seal any gap between the generator bay and the salon.
- **Portable generators stay outside, away from the van, with the exhaust pointed away from doors, windows and air intakes, and never in a box or shed.** That is the generator makers' own advice to mobile groomers ([Pet Age, Oct 2025](https://www.petage.com/?p=498267)). For houses, the US safety agency says at least 20 feet ([CPSC](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center)).
- **Alarm, headache, dizziness, nausea or a groggy dog: people out into fresh air first. Bring the pet only if it costs no time. Call 911 from outside. Do not go back in.** Tell 911 if a pet is still inside. Any pet that was inside goes to a vet, at once if it is groggy or sick. Shut the generator down only if you can do it from outside. Do not run it again until a technician has inspected and repaired it.
- Refuel with the generator off and cool, and no flames or running appliances nearby.

**Propane.** Some vans still carry it: the Supreme, Pet Pro+ and Elite pages list a 20,000 BTU LP furnace. Fit a propane detector near the floor, because the gas is heavier than air. Turn off the supply valve and every appliance while driving and refuelling ([U-Haul](https://www.uhaul.com/Tips/Propane/Rv-Propane-Safety-And-Storage-Tips-9689)). If you smell gas: no flames, no switches, no phone inside; everyone out; close the tank valve if that is safe; call from a distance; stay out until a technician clears it ([Iowa HHS propane leaflet](https://hhs.iowa.gov/media/8349/download)). Have the system checked every year. The US Fire Administration recommends a trained technician's inspection at least yearly, plus working smoke and carbon monoxide alarms and an extinguisher within reach ([USFA, recreational vehicles](https://www.usfa.fema.gov/downloads/pdf/publications/rv-fire-safety-handout.pdf)).

**Lithium batteries.** Do not charge lithium iron phosphate packs below 0°C (32°F) unless the pack heats itself; it permanently damages them ([REDARC tech tip](https://cdn2.shopify.com/s/files/1/2204/8993/files/Why_You_Should_not_charge_a_lithium_battery_below_0.pdf?438)). Some makers set the limit higher, so read your manual. Use only the charger the converter specifies. Stop using a pack that is swollen, hot, wet or crash-damaged, and call the converter (general practice).

**Cords and breakers (general electrical practice, unsourced).**

- Use a short, heavy-gauge outdoor cord in one piece, fully unrolled, into a GFCI-protected outlet. Keep the connection off wet ground.
- A GFCI or breaker that trips again after one reset is reporting a fault. Unplug, stop and have it repaired. Never bypass it or fit a bigger breaker. A taped cord is scrap, not repaired.
- Never feed a van or a house from two sources at once. Connecting a generator to shore power can electrocute someone; the Onan manual requires an approved transfer switch.

## Water

### Tank sizes seen on real units

| Unit | Fresh | Grey | Heater | Source |
|---|---|---|---|---|
| All six current Wag'n Tails models (the Elite can go to 100/100) | 50 gal | 50 gal | On-demand electric (Ultra, Dyna) | [Ultra page](https://www.wagntails.com/all-vehicles/ultra-groom-van/) |
| 2019 Hanvey Sprinter (used listing) | 60 gal | 40 gal | On-demand | Search excerpt of a [UsedVending listing](https://UsedVending.com/i/Well-Equipped-2019-Mercedes-Sprinter-2500-Mobile-Pet-Grooming-Van-for-Sale-in-Vermont-/VT-MB-788N3) |
| 2022 ProMaster 1500 (used listing) | 50 gal | 30 gal | 5-gallon tank | Search excerpt of a [UsedVending listing](https://usedvending.com/i/2022-RAM-ProMaster-1500-Pet-Grooming-Truck-Mobile-Business-Unit-for-Sale-in-Maryland-/MD-MB-081M3) |
| 2015 Lark 9'x12' trailer | 40 gal | not stated | not stated | Same catalogue |

### How far 50 gallons goes

Water per dog depends on coat and on whether you use a recirculating bathing pump. My working figures (unsourced estimates): 6 to 10 gallons for a small or medium dog with recirculation, 12 to 20 for a large double coat. So 50 gallons is 5 to 7 ordinary dogs, or 3 big ones. If your day is four Newfoundlands, you need a mid-day refill: carry a drinking-water-safe hose and ask the client when booking.

A grey tank smaller than the fresh tank (the 50/30 and 60/40 layouts above) fills first once hair and suds are in it. Dump daily regardless.

### Water is weight

Fifty gallons weighs about 417 lb (8.34 lb a gallon). Payload left on each Wag'n Tails model, taking the gross vehicle weight rating minus the "CVW" on its spec page (my subtraction; ask the converter exactly what CVW includes):

| Model | GVWR | CVW | Difference |
|---|---|---|---|
| Ultra Groom (ProMaster 2500) | 8,900 lb | 8,134 lb | 766 lb |
| Dyna Groom (Transit 350) | 10,360 lb | 9,038 lb | 1,322 lb |
| Quantum Groom (Sprinter) | 9,050 lb | 7,380 lb | 1,670 lb |
| Supreme Groom (Sprinter) | 11,023 lb | 9,356 lb | 1,667 lb |
| Pet Pro+ (Transit 350HD) | 9,950 lb | 7,800 lb | 2,150 lb |

If CVW excludes water, a full fresh tank, a groomer, a Great Dane, towels and stock can approach the limit on the tightest model. Overweight vans wear brakes, tyres and suspension faster and can be an insurance problem after a crash. Do not carry "spare" water you will not use.

### Hot water

On-demand electric heaters save space and standby energy but add a 1,440 W-class load while running. Small tank heaters recover slowly between dogs. In freezing weather leave heaters on so they do not freeze, but only with water in them: an electric element switched on dry burns out, so turn the heater off before you drain the system ([Jodi Murphy](https://jodimurphy.squarespace.com/blog/2024/12/9/mobile-grooming-climate-control-winter-summer) for leaving them on; the dry-element warning is general knowledge). On-demand units can swing in temperature when the flow changes: run the water over your own wrist before it touches the dog, every time. More in [weather](./weather-winter-and-heat.md).

### Grey water disposal

The rule is the same almost everywhere: sanitary sewer yes, street and storm drain no.

- Alameda County's Clean Water Program tells mobile pet care providers to filter hair out first, then discharge to a cleanout, sink or toilet connected to the sanitary sewer, at the client's premises or the home base, after approval from the local wastewater authority; "biodegradable" shampoo changes nothing ([Clean Water Program fact sheet](https://www.alamedaca.gov/files/content/public/departments/public-works-department/clean-water-program/petgrooming.pdf)).
- San Diego allows three routes for mobile businesses: landscaping that absorbs all of it, with the owner's permission, no harmful chemicals or debris in it, and you staying until it has soaked in; a sewer cleanout or toilet with permission; or a dump station or home base, possibly with a permit. Water with flea or medicated product in it does not belong on a lawn: use the sewer. Do not carry the landscaping option to other places: New York bars any discharge to the ground. Storm-drain discharge can cost up to $10,000 a day per incident ([City of San Diego](https://www.sandiego.gov/sites/default/files/mobile_business_fact_sheet.pdf)).
- Check your own city and sanitary district; Canadian municipalities set this in sewer-use bylaws. Full treatment in [mobile-specific rules](../licensing-regulation/mobile-specific-rules.md).

Practical routine: hair trap on the tub drain, dump at your home cleanout each evening, close the valve, and deodorise the tank in summer. **Use bleach or vinegar, never both, and rinse the tank and lines fully before switching: together they release toxic gas** ([disinfectant rules](../safety-animal-handling/sanitation-and-disease-control.md)). Work with the generator off, the doors open and no pet on board. One veteran's method is a couple of gallons of fresh water plus a cup of bleach for 30 minutes, then drain, with vinegar as the non-corrosive alternative (Jodi Murphy, same post).

## How a groomer makes money with this

1. Size for the worst day. A van that cannot finish dog five in August loses $125 on each of the hottest 40 days: $5,000 a year.
2. Ask converters for usable kWh and recharge hours in writing, and compare with the 14.5 kWh summer-day estimate above adjusted for your climate.
3. If you run a generator, cost it: about $15 a day in fuel is $3,600 a year at the cautious 0.75 gal/h ([operating costs](./operating-costs-per-day.md)). That is the budget a lithium upgrade has to beat.
4. Book big, thick-coated dogs first on the route, when water and battery are full.
5. Sell self-sufficiency. "We never plug into your house" is a line a multi-city fleet uses in its FAQ ([Barkbus](https://www.barkbus.com/faq)); if you need the client's outlet or tap, say so at booking and price accordingly.
6. Keep a written dump routine and your sewer authority's approval on file. One storm-drain complaint can cost more than a year of dump fees.
