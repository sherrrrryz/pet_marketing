---
title: AI Receptionist for Hair & Beauty Salons, and the AI Receptionist Kit for Small Business (KissMySkills)
domain: skills
type: lead-handling-and-sales
angle: kissmyskills--ai-receptionist-hair-beauty-salons
skill_name: ai-receptionist-for-hair-beauty-salons (also sold in the 7-skill "AI Receptionist Kit for Small Business")
publisher: KissMySkills (footer credits KREAL)
source_url: https://kissmyskills.com/products/ai-receptionist-for-hair-beauty-salons
kind: claude-skill
runs_on: [claude-ai, claude-code, chatgpt, gemini-cli, cursor, codex]
requires: [none; output is pasted into a voice or chat tool the owner already has (page names Retell AI, Vapi, Synthflow, Bland AI, a website chat widget)]
licence: proprietary
cost: "$9 one-time for the salon skill; $39 one-time for the 7-skill kit; all-in-one library $6.99/month or $49/year (as shown on the product pages 2026-12-24)"
maintenance: unknown (no version, date, reviews or sales count on the page)
verification: listing-only
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, synthflow--synthflow-plugin.md, vapi--vapi-skills.md, cluster--community-receptionist-skills.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# AI Receptionist for Hair & Beauty Salons (KissMySkills)

## What it is

A paid, downloadable `.skill` file sold on kissmyskills.com that turns a general assistant into the designer and tester of a salon's AI receptionist. It is one of seven trade-specific receptionist skills (hair and beauty salons, auto repair, law firms, dental clinics, home services and contractors, real estate, restaurants) also sold together as the [AI Receptionist Kit for Small Business](https://kissmyskills.com/products/ai-receptionist-kit-for-small-business). **Verification is listing-only:** I read both product pages; the skill text itself is behind the purchase and was not seen. The salon page describes the file as 233 lines. Everything below is the seller's description. There is no pet-grooming edition in the kit.

## What it does

Per the listing, two modes. In designer mode it interviews the owner and builds a greeting, call flow, intake questions, booking rules, a FAQ drawn only from the owner's answers, escalation and after-hours handling, compliance notes, test-call scripts, and a paste-ready system prompt. In operator mode it plays the receptionist in chat so the owner can test it, reviews pasted call transcripts for missed bookings, and patches the prompt.

## Trigger conditions

Not visible without the file. From the page: used when a salon owner wants to set up, test or improve an AI phone or chat receptionist.

## Inputs and outputs

Input: the owner's answers about services, staff, hours and policies. Output: a system prompt and supporting documents. Missing facts are left as marked placeholders for the owner rather than filled in, according to the page.

## Tools and connectors required

None, and the page is explicit that it does not place calls, send texts, or write into booking software (it names Square, Vagaro, Fresha, Boulevard, Mindbody and GlossGenius as things the owner connects separately).

## Method it encodes

From the listing only:

- A booking flow of service, stylist and time, with a read-back on every call.
- A service-duration matrix including processing time, to avoid double-booking a chair.
- Deposit, cancellation and no-show rules read back at booking.
- Pricing by stylist level where the salon uses it.
- Patch-test and allergy questions before color, lash and tint services.
- Walk-in policy by service and day.
- An escalation and transfer matrix and after-hours handling.
- Stated exclusions: medical questions, injectables, lasers, diagnosis of skin or scalp conditions, promised results.

## Quality and depth

Cannot be judged without the text. On paper the scope is the right one for an appointment business: it is the only item found in this category that names deposits, no-show rules and service durations as receptionist content. No reviews, ratings or sales counts are shown.

## Maintenance, licence and cost

Proprietary download with a 30-day money-back guarantee stated on the page. $9 for the salon skill on the page fetched (a search snippet showed $7, so the price moves). No update history is published.

## Fit for a grooming business

The nearest vertical neighbor rather than a fit. A hair salon and a grooming salon share the appointment mechanics (service plus provider plus duration, deposits, no-shows, read-back), so the skeleton should carry over. Everything pet-specific is absent by definition: breed, weight and coat condition as price drivers; matting and the humane shave-down conversation; vaccination requirements; temperament and bite history; senior or medical flags; price as a range confirmed at check-in; the vet-first redirect. The patch-test logic is the hair-salon equivalent of those screening questions, which suggests the author understands pre-booking screening. A groomer buying it should expect to rewrite the intake and pricing sections, and at that point a free prompt builder plus the scripts in `../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md` gets to the same place. Applies to any business type that plans to run a voice or chat receptionist.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Treat it as a $9 template, not a product. We could not read the file, so read all of it before loading it or pasting its output into a live phone line. Then use the designer interview to force yourself to write down durations by breed group, deposit and no-show rules, and the transfer matrix.
2. Replace its salon intake with grooming intake before pasting the prompt into a voice tool, then test in operator mode with an injured-pet caller (who must be sent to a vet, not booked), a matted-doodle caller and a price shopper.
3. If callers were told they are recorded, paste transcripts back in monthly with names, numbers and addresses removed, and ask which callers wanted to book and did not.

Example prompt: "Run designer mode for my business, but it's a dog grooming salon, not a hair salon. Swap stylist level for groomer, swap patch tests for vaccine and temperament questions, make every price a range by weight and coat condition, send sick, injured or painful pets to a vet and to me instead of booking them, and keep the deposit and no-show read-back."
