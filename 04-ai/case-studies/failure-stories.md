---
title: AI failure stories and what they cost - documented cases (as of Dec 2026)
domain: ai
type: case-studies
angle: failure-stories
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, pattern-summary.md, vendor-claimed-results-and-how-to-read-them.md, ../risks-and-compliance/hallucination-and-brand-risk.md, ../risks-and-compliance/ftc-reviews-and-endorsements.md, ../risks-and-compliance/ai-disclosure-laws-by-state.md, ../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/_overview.md, ../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md, ../../01-marketing/customer-experience-service-recovery/_overview.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../02-pet-grooming/safety-animal-handling/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI failure stories and what they cost

**No documented AI failure at a grooming business was found** in the search for this file (Dec 2026). Small businesses do not publish their failures and vendors do not write them up. The documented failures are at large companies, reported by news outlets, courts and regulators, which makes them better evidence than any success story in this folder. Each one below maps onto a mistake a groomer can make with a $50-a-month tool.

A final section lists grooming-specific failure scenarios. Those are clearly labelled as illustrative, not real cases.

## Documented failures

### 1. Air Canada: the business is bound by what its chatbot says

| Field | Detail |
|---|---|
| Source | British Columbia Civil Resolution Tribunal, *Moffatt v. Air Canada*, decided Feb 14, 2024; reported by [CBC](https://amp.cbc.ca/lite/story/1.7116416) and summarized by the [American Bar Association](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/) |
| What happened | The airline's website chatbot told a customer he could claim a bereavement fare after travel. The real policy did not allow that |
| Outcome | The tribunal ordered Air Canada to pay $812 (Canadian). It rejected the argument that the chatbot was a separate party, and rejected the idea that the customer should have checked the chatbot against the rest of the website. The airline had earlier offered a $200 voucher. Neither linked page would open, so these details are not verified: seen in a search result only |
| Grooming equivalent | A website or DM bot that states a price, a "no matting fee" promise, a refund or a same-day slot that is not your policy |

The amount was small; the principle is what matters. A Canadian tribunal ruling does not bind US courts, but US consumer-protection law also holds a business responsible for what its advertising and agents tell customers (general principle, not legal advice; see [hallucination-and-brand-risk](../risks-and-compliance/hallucination-and-brand-risk.md)).

### 2. Chevrolet of Watsonville: an open-ended chatbot can be talked into anything

| Field | Detail |
|---|---|
| Source | News coverage from December 2023, for example [VentureBeat](https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service) and [GM Authority](https://gmauthority.com/blog/2023/12/gm-dealer-chat-bot-agrees-to-sell-2024-chevy-tahoe-for-1/amp/); logged in the [AI Incident Database](https://incidentdatabase.ai/reports/3520) |
| What happened | A visitor instructed the dealership's ChatGPT-based website bot to agree with everything and call each answer legally binding, then "bought" a 2024 Tahoe for $1. The post dated Dec 17, 2023 spread widely and others copied the trick on other dealers' bots. The Incident Database copy of the GM Authority report was opened; VentureBeat and the exact date were not checked |
| Outcome | No vehicle was sold and reporting says the offer was not binding. The bot was taken down. The cost was public embarrassment and a removed sales channel |
| Grooming equivalent | A chat widget built on a general model with no limits, able to "agree" to a free groom, write a poem about your competitor, or give flea-treatment dosing advice |

### 3. McDonald's and IBM: voice AI that is not accurate enough gets switched off

| Field | Detail |
|---|---|
| Source | [NBC News](https://www.nbcnews.com/business/business-news/mcdonalds-end-ai-drive-test-ibm-rcna157603) and [Fortune](https://fortune.com/2024/06/17/mcdonalds-ai-order-taking-drive-thru-ends/), June 2024 |
| What happened | An AI order-taker ran in more than 100 US drive-thrus from 2021. A memo to franchisees said it would be shut off by July 26, 2024 |
| Outcome | Franchisees reportedly put accuracy in the low-to-mid 80% range; a BTIG analyst said it needed at least 95%. McDonald's said it still expected to use voice ordering in future |
| Grooming equivalent | A voice agent that mishears "Shih Tzu" as "shiatsu", a dog's name, a street address, or a caller with an accent, a barking dog or a van's road noise in the background |

A three-year test by one of the largest companies in the world still fell short. A groomer should assume a voice agent needs testing with real, messy calls before it goes live.

### 4. Klarna: cutting too far on cost lowers quality

| Field | Detail |
|---|---|
| Source | [Bloomberg](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service), May 2025; context from [CMSWire](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/) |
| What happened | Klarna had said its AI assistant did the work of 700 customer-service agents. In May 2025 the chief executive said the cost-cutting had gone too far, that cost had been too dominant a factor, and that quality suffered. The company began recruiting human agents again. (Bloomberg refused access, so the May statement is not verified: seen in a search result only) |
| The other side | The CEO disputes that this was a retreat and says the AI now does the work of about 800 agents, up from 700 (CMSWire, opened) |
| Grooming equivalent | Sending every call and message to a bot, with no easy route to a person, to avoid paying a receptionist |

The lesson is narrower than the headlines: AI stayed, but a human option came back.

### 5. Callers who will not talk to a machine

| Finding | Source and who paid for it |
|---|---|
| 31% of adults say they would hang up when connected to an AI agent, 31% would stay on and 38% say it depends; 85% would rather speak to a person (6,000 adults in the US, UK and Canada, May 2026) | [AnswerConnect](https://www.answerconnect.com/blog/?p=14654) with OnePoll, also in [Entrepreneur](https://www.entrepreneur.com/building-a-business/grow-your-business/this-global-survey-reveals-a-brutal-truth-about-ai-in-customer-service-heres-what-every-leader-needs-to-hear). AnswerConnect sells human answering |
| 22% would hang up immediately (the report also gives this as 22% of the 55% who react badly, which would be about 12% of everyone); 37% lose trust in a brand that hides AI (2,000 US consumers, 2025) | [Answering Service Care](https://answeringservicecare.com/insights/robots-reveal-yourself-the-ai-call-report/), also a human answering service |
| 59% prefer a human when both are equally available (700 US buyers of high-stakes purchases such as insurance, cars and healthcare, 2026) | [Invoca](https://www.invoca.com/blog/ai-in-customer-experience-what-buyers-told-us), a call-analytics vendor |
| About 68% would be comfortable with voice AI if they can transfer to a person | PolyAI survey of 1,087 US consumers, Nov 2026, reported by [Tom's Guide](https://www.tomsguide.com/ai/nearly-70-percent-of-holiday-shoppers-would-give-ai-a-chance-on-one-condition) |

These are stated intentions from surveys with commercial sponsors, not measured hang-ups. One G2 reviewer of an AI receptionist product also reported that a small number of callers are put off once they realize it is AI ([G2](https://g2.com/products/smith-ai-ai-receptionist/reviews); not verified: seen in a search result only). Fuller treatment of pet-owner attitudes is in [pet-owner-trust-and-ai-acceptance](../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/_overview.md).

### 6. Faked before-and-after photos (grooming trade press)

A September 2025 [Groomer to Groomer](https://digital.groomertogroomer.com/issue/september-2025/artificial-intelligence-part-of-your-grooming-toolkit/) article quotes a groomer and educator warning that some people are starting to fake before-and-after grooming results with AI. No named business or penalty was reported. The exposure is real: a photo that misrepresents your work is deceptive advertising, and a client whose dog does not come out looking like the picture will say so in a review. See [ftc-reviews-and-endorsements](../risks-and-compliance/ftc-reviews-and-endorsements.md).

### 7. Vendors that oversold

The FTC's "Operation AI Comply" (announced September 2024) brought five actions over deceptive AI claims ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes)). In August 2025 the agency sued Air AI over growth and earnings claims made to entrepreneurs and small businesses ([Benesch](https://www.beneschlaw.com/insight/one-year-in-ftcs-operation-ai-comply-continues-under-new-administration-signaling-enduring-enforcement-focus.html)). Under a settlement proposed in March 2026 its owners would be banned from marketing business opportunities and pay $50,000 of an $18 million judgment, the rest suspended because they cannot pay ([FTC](https://www.ftc.gov/news-events/news/press-releases/2026/03/air-ai-its-owners-will-be-banned-marketing-business-opportunities-settle-ftc-charges-company-misled)). For a groomer the failure here is as a buyer: money paid up front for an "AI employee" that does not do what the pitch said.

## What each failure maps to in a grooming shop

| Failure | Guardrail | Time to set up |
|---|---|---|
| Bot states a wrong price or policy | Give the bot a written fact sheet with price *ranges* ("from $65, final price at check-in after we see the coat") and tell it to say "I'll have the groomer confirm" for anything not on the sheet | 1 hour |
| Bot can be talked into anything | Use a tool built for booking with a fixed scope, not a raw general chatbot. Test with silly requests before launch | 30 minutes |
| Voice agent mishears | Run 20 test calls: breeds, dog names, addresses, background barking. Require text confirmation of every booking detail | 1 hour |
| No way to reach a person | "Press 0 or say 'person' at any time", plus a same-day callback promise you keep | 15 minutes |
| Client feels tricked | Disclose at the start: "This is the salon's AI assistant." Some states require it; see [ai-disclosure-laws-by-state](../risks-and-compliance/ai-disclosure-laws-by-state.md) | 5 minutes |
| Health or safety question | Hard rule: any mention of injury, illness, medication, seizures, aggression or a senior dog goes to a human at once. If the pet may be hurt or ill now, the bot says "please call your vet or the nearest emergency vet right away", never "we'll get back to you" | 15 minutes |
| Overselling vendor | Monthly plan, trial, reference calls ([how to read vendor claims](vendor-claimed-results-and-how-to-read-them.md)) | n/a |

## Illustrative grooming failure scenarios (not real cases)

These are constructed to show the dollar scale. No such incident was found in research.

| Scenario | Dollar math (shared baselines) |
|---|---|
| A salon's chat bot quotes "$55 for a doodle full groom". The real price for a matted standard doodle is $140. Ten owners a month arrive expecting $55. If the salon honors it, that is 10 x $85 = $850 a month in lost sales, of which a commission salon loses about $400 (all $850 if it still pays groomers on the menu price). If it does not, expect arguments at the counter and some one-star reviews | Salon, $80 average ticket |
| A mobile groomer's voice agent books a stop 40 minutes outside the service area. The van loses one slot: $125 ticket, about $109 contribution, plus fuel | Mobile, 5 dogs a day |
| A solo groomer sends all calls to AI with no human option. If 22% to 31% of callers hang up, the higher readings of the surveys above, and she gets 20 new-client calls a month, 4 to 6 never engage. She was missing most of those calls anyway, so the net effect is still positive only if the agent books more than she lost by removing voicemail callbacks | Home-based, $70 contribution per dog |
| A salon pays $3,000 up front for a custom "AI employee" build that is abandoned after two months | Equal to the contribution from 88 dogs at $34 |

## Early-warning signs in your own shop

- Clients at the counter mention a price, time or promise you do not recognize.
- Call recordings or chat logs show the same question answered two different ways.
- The share of calls ending in under 15 seconds rises after you switch the agent on.
- Bookings made by the agent no-show more often than bookings made by staff.
- A review mentions "the robot", "couldn't reach anyone" or "the chatbot said".

Any one of these is a reason to read ten transcripts that day.

## How a groomer makes money with this

1. **Losses avoided are profit.** One honored wrong quote a week at $85 is about $370 a month in sales, about $170 of it the salon's own money after groomer pay. That is more than many AI tools cost. An hour spent on the fact sheet prevents it.
2. **Keep a human path.** Use AI for the calls and messages you cannot answer, and let anyone reach a person. That captures the upside shown in [comparable-local-service-cases.md](comparable-local-service-cases.md) without the Klarna problem.
3. **Read 10 transcripts a week for the first month,** then 10 a month. It takes 15 minutes and it is the only quality control that works.
4. **Never let AI alter a dog in a photo or write a review.** Use it for backgrounds and wording only.
5. **Pay monthly.** If the tool fails for your shop, your loss is one month's fee, not a year.
