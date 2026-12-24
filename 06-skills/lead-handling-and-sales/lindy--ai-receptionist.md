---
title: AI Receptionist role template (Lindy)
domain: skills
type: lead-handling-and-sales
angle: lindy--ai-receptionist
skill_name: AI Receptionist ("Answer Calls and Book Appointments")
publisher: Lindy
source_url: https://www.lindy.ai/hire/receptionist
kind: saas-agent
runs_on: [lindy]
requires: [Lindy account; a phone line through Lindy; calendar (Google Calendar or Calendly), optional HubSpot, Stripe, Gmail, Slack]
licence: proprietary
cost: "free to try with $50 in credits per the page; paid tiers not shown on the page"
maintenance: unknown (marketing page live 2026-12-24)
verification: listing-only
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, synthflow--synthflow-plugin.md, cluster--automation-templates-missed-call-and-dm-booking.md, kissmyskills--ai-receptionist-hair-beauty-salons.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# AI Receptionist role template (Lindy)

## What it is

Lindy is a hosted no-code agent platform that sells pre-built "roles". Its receptionist role is described at [lindy.ai/hire/receptionist](https://www.lindy.ai/hire/receptionist). **Verification is listing-only and weak:** the role page is marketing copy with illustrative examples, not a documented workflow, and the template URLs that search engines return for Lindy (`/templates/ai-receptionist`, `/templates/lead-qualifier`) served a generic executive-assistant page when opened on 2026-12-24, so no template specification could be read. It is included as the clearest example of a hosted, non-Claude packaged receptionist; Relevance AI was checked for the same purpose and only use-case marketing pages were found (see the overview).

## What it does

According to the page:

- Answers every inbound call around the clock and handles common questions such as pricing and hours.
- Books appointments into open slots the owner defines.
- Texts a booking confirmation and an intake form.
- Creates a CRM lead with call notes.
- Runs daily routines: at 5 pm it checks open quotes, sends deposit invoices and schedules follow-ups; at 6 pm it summarizes the day's calls and bookings.
- Asks the owner first before quoting off-list prices or taking jobs outside the service area.

## Trigger conditions

An inbound call, plus scheduled daily routines. The owner can also give it tasks by Slack, Teams, text or voice memo.

## Inputs and outputs

Input: the owner's services, price list, service area and open slots, described in plain language. Output: answered calls, calendar bookings, confirmation texts with an intake form, CRM records, deposit invoices and a daily summary.

## Tools and connectors required

Phone, Google Calendar or Calendly, HubSpot, Stripe, Gmail, Slack and others are listed, with a claim of several thousand integrations and MCP support. Nothing runs without a Lindy subscription.

## Method it encodes

Only what the page shows: a price *list* the agent may quote from, with an ask-the-owner gate for anything off-list or out of area; booking into owner-defined slots rather than the whole calendar; a confirmation text that carries an intake form; and an end-of-day sweep that chases open quotes and sends deposit invoices. The examples on the page are home-renovation jobs (kitchen remodel, deck repair).

## Quality and depth

Unknown. The described flow is the most complete end-to-end version of the grooming lead job seen in this category (answer, quote from a list, book, confirm, intake form, deposit invoice, follow up open quotes), but it is a product claim and none of it was tested or documented in detail.

## Maintenance, licence and cost

Proprietary SaaS. The page advertises a free trial credit; ongoing price was not shown and was not researched here.

## Fit for a grooming business

On paper this is close: owner-defined slots suit "two new-client slots a week", the off-list gate suits "never quote a matted giant breed without me", the intake-form text suits collecting breed, weight, coat and vaccine records after the call, and the deposit-invoice sweep is the only deposit step found in any hosted template. The catches are the usual ones. It books into Google Calendar or Calendly, not grooming software, so a salon on MoeGo or Gingr would double-enter or need a bridge. A flat price list is wrong for grooming unless written as ranges by size and coat. A deposit *invoice* sent at 5 pm is weaker than a card-on-file at booking (see `../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/_overview.md`). Best suited to solo, home-based and mobile groomers who already schedule in Google Calendar and lose calls while working.

## How a groomer makes money with this

1. Switch off the evening sweep that sends deposit invoices and follow-ups on its own; review those yourself. Set callers to be told it is an AI and whether calls are recorded, and send sick or injured pets to a vet and to you. Then trial it on after-hours and unanswered calls only, with a price list written as ranges and the off-list gate left on.
2. Put the grooming intake (breed, weight, last groom, matting, vaccines, behavior) in the form it texts after booking, so the quote can be confirmed before the visit.
3. Use the evening summary as the callback list: phone anyone who called and did not book. Text only those who agreed to it, with an opt-out line.
4. Compare its monthly cost with the value of one recovered new client per week before committing.

Example instruction (to the hosted agent): "Quote only from this table of ranges by weight and coat. For anything matted, over 90 lb, a cat, or outside these ZIP codes, take a message and ask me. If a pet sounds sick, hurt or in pain, say to call a vet now and alert me; do not book it. Offer only my Tuesday 10:00 and Thursday 1:00 new-client slots, read out the deposit and cancellation policy, and only after a yes text the intake form and the $25 deposit link."
