---
title: Consumer AI pet-health apps and devices — what exists, what is proven, how a groomer should respond
domain: ai
type: pet-health-and-skin-detection
angle: consumer-ai-health-apps
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, groomer-scope-of-practice.md, ../../tools-landscape/_overview.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../03-pet-marketing/pet-owner-demographics-and-spending/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Consumer AI pet-health apps and devices

Everything named here appeared in search results during research in December 2026. Product pages were not opened, so features and prices are as reported by listings, press or reviews and should be checked on the vendor's site. Accuracy numbers are vendor claims unless stated otherwise. This file also serves as the tools-and-vendors angle for this type; general AI vendor truth lives in [tools-landscape](../../tools-landscape/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why a groomer needs to know these exist

Not to use them on client dogs (see [groomer-scope-of-practice.md](groomer-scope-of-practice.md)), but because clients arrive having used them. Survey coverage released in November 2026 reported that 36% of US dog and cat owners had used AI for pet care, and that owners still rated veterinary teams well above AI for accuracy and trust; 82% named AI's inability to physically examine the pet as a drawback ([PetfoodIndustry survey report](https://www.petfoodindustry.com/pet-food-market/market-trends-and-reports/news/16425154/survey-pet-owners-turning-to-ai-for-pet-care), site refused our check). You are one of the few people who does physically examine the pet between vet visits.

## Regulatory backdrop in two lines

The FDA does not require premarket clearance or approval for devices intended for animals, and animal-only device makers do not have to register or list them, though the FDA can act against misbranded or adulterated products ([FDA: how FDA regulates animal devices](https://www.fda.gov/animal-veterinary/animal-health-literacy/how-fda-regulates-animal-devices)). In practice nobody checks a pet-health app's accuracy claim before it reaches the App Store.

## Photo-based checkers

| Product | What it says it does | Evidence and caveats | Cost (as of Dec 2026) |
|---|---|---|---|
| **Greenies Canine Dental Check** (Mars) | Owner uploads a photo of the dog's teeth and gums; the tool looks for tartar and gum irritation and suggests next steps. US launch May 2025 ([Retail Tech Innovation Hub](https://retailtechinnovationhub.com/home/2025/5/6/mars-announces-stateside-launch-of-greenies-canine-dental-check-ai-powered-tool-for-pet-parents)). For dogs over six months; photo should show the side of the mouth with lips pulled back ([Kinship](https://www.kinship.com/dog-health/canine-dental-check)) | Mars says the model was trained on more than 53,000 images ([PetfoodIndustry](https://www.petfoodindustry.com/pet-food-marketing-and-branding/news/15745641/mars-petcare-mars-launches-aipowered-dental-health-tool-for-dogs)). No independent accuracy study surfaced. It is published by a dental-chew brand | Appears free (unverified — check vendor site) |
| **TTcare** (AI for Pet) | Analyzes photos and video of eyes, skin, teeth and gait ([Google for Startups](https://startup.google.com/alumni/stories/ai-for-pet/)) | Developer claims of "over 90%" accuracy are reported in press ([PetaPixel](https://petapixel.com/2023/01/19/ai-can-diagnose-your-pets-health-issues-from-phone-photos)); a Google startup case study cites 95% ([Google for Startups](https://startup.google.co.in/alumni/stories/ai-for-pet/)). Neither is third-party | Free download; full checks need a paid membership; price not found (unverified) |
| **Tably** (Sylvester.ai) | Scores a cat's pain from a face photo using the Feline Grimace Scale: ears, eyes, muzzle, whiskers, head position ([Global News](https://globalnews.ca/news/9332850/alberta-ai-app-cat-mood-health)) | The underlying scale was validated in a 2019 peer-reviewed study, per press coverage; the app's own accuracy figures (89% to 97% depending on the article) come from the company and assume a clear, front-on, well-lit photo ([MedicalExpo e-mag](https://emag.medicalexpo.com/sylvester-ais-ai-powered-tools-transform-cat-care)). Current availability not confirmed | Not found (unverified) |
| **Pet Snap Health** | Photo analysis for skin and dental concerns with severity ratings and follow-up photo tracking ([App Store](https://apps.apple.com/us/app/-/id6757993414)) | Developer listing only | Free tier with paid features (unverified) |
| **Pet Well: AI Vet Health Tracker** | Skin, eyes, ears, mouth; listing uses the phrase "clinical-grade" ([App Store](https://apps.apple.com/app/id6757748720)) | No independent validation cited in the listing | Unverified |
| **Everfur** | Skin imaging plus gum and teeth photo screens; listing states results are not veterinary diagnoses ([App Store](https://apps.apple.com/us/app/id6763074878)) | Developer listing only | Unverified |
| **Pawinsight** | Photo scans for skin, eyes, body condition; listing says analysis runs on Google Gemini vision ([App Store](https://apps.apple.com/app/id6776571628)) | A general-purpose vision model with a pet wrapper, not a veterinary-trained model | Unverified |
| **Pet Check AI**, **PawScan AI** | Photo triage that sorts concerns and suggests vet contact ([Pet Check AI](https://apps.apple.com/ca/app/id6749246922); [PawScan AI](https://apps.apple.com/app/id6755793400)) | Developer listings; each disclaims replacing a vet | Unverified |

Pattern to notice: the newest listings are small apps built on general vision models. Their descriptions are confident and their disclaimers say the opposite. The general chatbots (ChatGPT, Gemini, Claude) will also describe a pet photo if an owner uploads one; a telehealth company's vet who tested ChatGPT on pet questions reported serious risks ([Vetster](https://vetster.com/en/wellness/can-chat-gpt-be-trusted-for-pet-health); a vendor with a commercial interest in the answer).

## Wearables and sensors

| Product | What it tracks | Notes | Cost (as of Dec 2026) |
|---|---|---|---|
| **Maven Pet** | Scratching, activity and rest, respiratory rate, water intake; positioned as a health monitor, not a GPS tracker ([maven.pet](https://maven.pet)) | Reviews describe a subscription model with the sensor included ([Petful](https://www.petful.com/dogs/pet-tracker/reviews/maven-pet-smart-collar/)) | About $19.99/month reported by a comparison site (unverified — check vendor site) |
| **PetPace** (2.0 and 3.0) | Biometric collar aimed at chronic conditions such as arthritis and epilepsy; has a multi-week learning period ([Dogster review](https://www.dogster.com/dog-health-care/petpace-health-2-0-smart-collar-review)). The newer model adds telehealth access ([dvm360](https://dvm360.com/view/vet-grade-ai-powered-dog-collar)) | Collar plus subscription | One listing showed a 3.0 collar-plus-subscription bundle at $599 ([Gadget Flow](https://thegadgetflow.com/product/petpace-3-0-ai-health-monitoring-collar/price/)); undated, unverified |
| **Fi Series 3+** | GPS collar with AI behavior and health insights, released mid-2025 ([dvm360](https://www.dvm360.com/view/ai-powered-dog-collar-is-launched)) | Primarily a tracker | Not found |
| **Tractive** | GPS tracker with health monitoring; acquired Whistle, whose devices stopped working on August 31, 2025 ([Engadget](https://www.engadget.com/wearables/whistle-pet-trackers-are-shutting-down-next-month-212828325.html)) | A client still describing "Whistle scratching alerts" is remembering a dead product | Not found |

PetSmart's buyer guide notes that some collars detect scratching patterns that may point to skin allergies or parasites ([PetSmart](https://www.petsmart.com/learning-center/dog-care/best-smart-collars-for-tracking-your-dogs-health-and-safety)). The Whistle shutdown is a useful caution: a subscription health device can be switched off by its owner.

## Human help on the other end

Owners who want a professional opinion without a clinic visit have telehealth. Reported prices vary widely by source: Chewy's page advertises virtual visits at $49.99 ([Chewy](https://chewy.com/pethealth/connect-with-a-vet/virtual-visit)), while roundups cite free chat for Chewy customers and $30-$75 or more per Vetster session ([GoodRx](https://www.goodrx.com/pet-health/pets/telehealth-apps-pets)). Whether a telehealth vet can diagnose or prescribe depends on state rules about establishing a veterinarian-client-patient relationship remotely; check locally. It is a reasonable thing to mention to a client who says they cannot get a vet appointment for three weeks. It is not a substitute for a red or orange finding ([tier table](vet-referral-workflow.md)): those go to an open clinic or an emergency vet.

## What to tell clients: scripts

**"My app says his teeth are fine."**
"Good that you're checking. Photos can miss the back teeth and anything under the gumline. What I saw today is brown buildup on the upper back teeth on both sides. I took a picture for you. Please show your vet, whatever the app said."

**"The app said it's ringworm. Can you use a medicated shampoo?"**
"I can't confirm what it is, and neither can a photo app for certain. If it is something contagious I need to know before we groom, for the other dogs' sake. Please have your vet look first; if they prescribe a bath I'm happy to do it with their instructions."

**"Which app should I get?"**
"I don't recommend one over another; none of them replaces a vet. If something is worrying you now, book the vet now. Dated photos are useful to bring along, but don't wait to collect them."

**"Her collar says she's scratching 40% more."**
"Thanks, I'll write that down as something you told me. What I saw today is thinner coat and pink skin on the belly and inner thighs. Please show your vet both; it's all in her report."

Notice that none of these confirm, deny or rank the app. They put your observation next to it and point to the vet.

## Should you recommend, resell or partner with any of these?

| Idea | Verdict |
|---|---|
| Affiliate link to a health app or collar | Weak. No groomer affiliate program was found in research; the liability of having "recommended" a tool that missed something is real |
| Running a dental photo check at the table as a free extra | No. Relaying a tool's output is the scope problem described in [groomer-scope-of-practice.md](groomer-scope-of-practice.md) |
| Mentioning that free owner-run tools exist, with "it doesn't replace your vet" | Fine. It positions you as informed |
| Asking at check-in "any app or collar alerts since last time?" | Good. Free information, logged as owner-reported |
| Buying a collar for the shop | No use case |

## How a groomer makes money with this

- Add one intake question, "Has your vet, an app or a collar flagged anything since the last visit?", and log the answer. It costs nothing and makes your check sharper.
- Use the scripts above so that an owner's app result becomes a reason to trust your hands-on observation and book the vet, not an argument.
- When you report a finding, show the owner how to photograph the spot with a coin for scale, to take to the vet. Say "book the vet first"; the photos never replace or delay that visit.
- If the area is not red, sore or smelly, offer the legal add-on next to the owner's concern: teeth brushing (about $10-$12 at chains and in price guides: [CareCredit](https://www.carecredit.com/well-u/pet-care/dog-grooming-cost/), [Hepper](https://articles.hepper.com/dog-grooming-costs/)) is hygiene, and you can say so.
- Do not spend money on any device or app for the shop. The return is in your own documentation habit.
