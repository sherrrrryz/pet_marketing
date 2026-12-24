---
title: signup, onboarding and paywalls (coreyhaines31/marketingskills)
domain: skills
type: cro-and-landing-pages
angle: cluster--coreyhaines31-saas-funnel-skills
skill_name: signup / onboarding / paywalls
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/signup
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, codex, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22 (observed 2026-12-24); signup v2.0.4, onboarding v2.0.8, paywalls v2.1.5"
verification: read-skill-text-partial
unread: "most of the onboarding and paywalls skills"
jobs: [convert-leads]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, coreyhaines31--cro.md, cluster--alirezarezvani-cro-suite.md, ../../01-marketing/booking-funnel/_overview.md, ../../01-marketing/booking-funnel/new-client-intake.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# signup, onboarding and paywalls (coreyhaines31/marketingskills)

## What it is

Three software-funnel skills from Corey Haines's pack, filed together because they share a template and all assume a product with user accounts: [`signup`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/signup) (registration and trial start), [`onboarding`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/onboarding) (first-run activation) and [`paywalls`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/paywalls) (in-app upgrade screens). `signup` was read in full; `onboarding` and `paywalls` were read at the frontmatter and opening sections only.

## What it does

- `signup`: cuts fields and steps from account creation, decides single-step vs multi-step, handles social sign-in, password UX, verification and mobile entry.
- `onboarding`: shortens the path from sign-up to first value ("aha moment"), with reference files on activation models and a minimum path to value.
- `paywalls`: decides when and how hard to ask free users to pay, including mobile subscription paywalls.

## Trigger conditions

`signup`: better registration or trial-start flows, which fields to cut, whether to require a card, drop-off before an account exists. `onboarding`: why new users do not stick, what the first session should do. `paywalls`: upgrade screens, feature gates, limit-reached and trial-expired screens. Lead forms that create no account are explicitly sent back to `cro`.

## Inputs and outputs

`signup` asks for flow type, number of steps, required fields, completion rate, drop-off point and what data is truly needed. It returns audit findings (issue, impact, fix, priority), changes grouped as quick wins / high-impact / test hypotheses, and optionally a redesigned form with field order and all microcopy. It ends with a self-check: every required field must trace to something the business needs at that moment.

## Tools and connectors required

None for any of the three.

## Method it encodes

`signup` in summary: every field lowers completion, so defer anything not needed to start; show value before asking for commitment; reduce perceived effort (progress indicator, smart defaults, prefill); remove uncertainty about what happens next. Field rules: one email field with typo detection, visible labels rather than placeholders, phone deferred unless essential and explained if required. Multi-step is advised above three or four fields, easy questions first. Mobile rules: 44px targets, correct keyboard types, autofill, single column, sticky button. Measurement: start rate, completion rate, field-level drop-off, mobile vs desktop.

## Quality and depth

Each is 6k to 13k characters with evals; `onboarding` and `paywalls` add references. Competent, current and entirely SaaS-framed.

## Maintenance, licence and cost

MIT, free; same repository as the rest of the pack.

## Fit for a grooming business

`onboarding` and `paywalls` have no real grooming use: a salon has no freemium tier and no in-app activation. Their nearest analogues (first-visit experience, membership upsell) are better served by knowledge in `../../01-marketing/retention-loyalty-memberships/` than by these skills.

`signup` is marginal but not empty. A groomer's "signup" is the **new-client account and intake inside the booking software**: name, phone, pet, breed, weight, vaccination record, card on file. The skill's rules map onto it well: ask only what is needed to hold the slot, defer the rest (vaccination upload, coat history, vet details) to a follow-up text before the visit, show progress, never clear the form on error, and treat a required card as a deliberate trade-off rather than a default. The gap is that most groomers cannot edit these fields freely because the booking vendor controls the flow; the skill then becomes a checklist for choosing or configuring the vendor.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Book an appointment on your own site from a phone as a stranger; list every field and screen; give the list to an agent with `signup` loaded and ask which fields can move to after booking.
- Never cut the questions that keep pets safe or protect you: health problems, bites, puppy age, vaccines, acceptance of your cancellation policy, and a separate, unticked box for marketing texts. Any answer deferred until after booking must be checked by a person before the visit.
- Make other fields optional where your booking software lets you, then compare the share of started bookings that complete (most booking tools report this) over the next 30 days.
- If the vendor forces a long intake before showing times, that is a reason to switch vendors; see `../../01-marketing/booking-funnel/online-booking-ux.md`.

Example prompt: "Use the signup skill on my new-client booking flow. Here are the 14 fields and 5 screens a first-time client sees. I need name, mobile number, dog breed and size to quote a slot. Keep health, bite history, puppy age, vaccines, policy acceptance and text consent before the visit. Tell me which fields to defer to a pre-visit text and rewrite the labels and error messages."
