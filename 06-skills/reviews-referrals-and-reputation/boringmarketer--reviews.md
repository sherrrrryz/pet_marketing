---
title: reviews (boringmarketer / boring-marketing-skills)
domain: skills
type: reviews-referrals-and-reputation
angle: boringmarketer--reviews
skill_name: reviews
publisher: boringmarketer (Boring Marketing)
source_url: https://github.com/boringmarketer/boring-marketing-skills/tree/main/skills/reviews
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent that reads SKILL.md]
requires: [none; optional FIRECRAWL_API_KEY for review pages that block plain fetches]
licence: MIT
cost: free
maintenance: "1,145 stars, last push 2026-11-17, skill version 4.1.1 (observed 2026-12-24)"
verification: read-skill-text
jobs: [reviews-and-referrals, get-found]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, garrettjsmith--review-management.md, anthropic-small-business--review-reputation.md, ../../01-marketing/reviews-reputation/review-request-system.md, ../../03-pet-marketing/reviews-and-reputation/request-scripts-and-templates.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# reviews (boringmarketer)

## What it is

One of 32 skills in `boringmarketer/boring-marketing-skills`, a pack aimed at local service businesses and the agencies that serve them ([skill](https://github.com/boringmarketer/boring-marketing-skills/tree/main/skills/reviews)). The main file and all three references were read in full.

## What it does

Compares the business with the three listings above it in the map pack, finds where its reviews stall, drafts the owed replies, mines rivals' bad reviews for promises the business can make, and designs a review ask that runs after every job.

## Trigger conditions

Reviews have slowed, replies are behind, a rival outranks the business on Maps, or the owner asks how to get more reviews or answer a bad one.

## Inputs and outputs

Inputs: business name and city (or the profile link), the main service, roughly how many jobs a month; optionally a review export and a phone screenshot of the map results taken inside the service area. Output: a `review-plan.md` of about 1,200 to 2,500 words with a diagnosis, a four-listing scoreboard, ranked fixes, reply drafts, rival complaints, the ask (who, when, scripts, monthly target) and sources.

## Tools and connectors required

None. It reads listings through a browser or the owner's phone and explicitly tells the agent not to use Maps scrapers. It only drafts; it never posts a reply or sends an ask.

## Method it encodes

- **Pace before total.** Count new reviews in roughly the last 90 days for the business and three rivals; counts taken from relative dates carry a `~`.
- **Order of diagnosis:** pace, silence (newest review older than about two weeks), unanswered bad reviews, thin profile, rating, total count.
- **Turn the gap into arithmetic:** monthly target = rivals' median 90-day count ÷ 3; asks needed = target ÷ the measured share of asked customers who review. If asks needed exceed jobs done, say the gap takes two or three quarters.
- **Replies:** unanswered 1 to 3 star reviews from the last year first; specific to the review; calm and short for bad ones; health businesses never confirm a patient; suspected fakes are reported and still answered.
- **Rival mining:** tag complaints in customers' words, count across rivals, convert only the complaints the business already beats into promises, and never ask customers to mention the promise.
- **The ask:** every customer after every finished job, an in-person mention, a text within a couple of hours, one reminder at 3 to 5 days, then stop. Choosing whom to ask by mood, or a "rate us first" survey, is named as gating. No incentives, no star requests, no staff or family reviews, never on the business's device. Backlog customers are asked once, in small batches.
- **Texting:** US numbers need A2P 10DLC registration first; the message stays about the job.

## Quality and depth

Deep: a 16 KB skill plus three references (ask playbook with scripts by channel, reply playbook, policy facts). Policy facts were last verified 2026-11-13 and are due a refresh every 90 days. One wobble: the sample in-person line in the ask playbook opens "If we did right by you today", which is close to the conditional phrasing its own rules warn against; have the groomer drop it. The skill ends with an optional one-line promotion for the author's paid services.

## Maintenance, licence and cost

MIT, free, version 4.1.1, pushed five weeks before observation.

## Fit for a grooming business

Very high. A grooming visit is a "finished job" with a named person (the groomer) and a natural handoff moment (pickup), which is exactly the pattern the skill is built on. Examples are plumbing and dental, so the groomer supplies the vocabulary. It does not cover pet-injury complaints or breed-specific matting disputes; see [the negative review playbook](../../03-pet-marketing/reviews-and-reputation/negative-review-playbook.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Get the scoreboard: your 90-day review count against the three groomers above you. That number sets the monthly ask target.
- Wire the ask to pickup: groomer mentions it at handoff (a mention only; the policy file warns against pressing for a review on the premises), text goes out within two hours with the dog's name to every client who agreed to texts, with an opt-out line, one reminder on day 4. Pause automatic texts while an injury is being handled. Check that STOP works, and that your review tool has no "how did we do?" screen that hides the link from unhappy clients.
- Mine rivals' 1 to 3 star reviews. If the recurring complaint is "kept my dog six hours", your promise is a stated pickup window, on the site and in the Google profile.

Example prompt: "Run the reviews skill for [salon], [city], main service dog grooming, about 220 grooms a month. I have attached a phone screenshot of the map results from our front door and an export of our reviews. Write the review ask for pickup: what the groomer says, the text with an opt-out line, and the day-4 reminder. Ask every client who agreed to texts, no incentives."
