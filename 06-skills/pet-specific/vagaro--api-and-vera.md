---
title: Vagaro - gated public API, webhooks and the Vera AI receptionist (chat and SMS)
domain: skills
type: pet-specific
angle: vagaro--api-and-vera
skill_name: Vagaro Public APIs, Webhooks and Vera Receptionist
publisher: Vagaro
source_url: https://docs.vagaro.com/
kind: saas-agent
runs_on: [vagaro; any HTTP client once API access is approved]
requires: [Vagaro subscription; API and webhook access approved by Vagaro on request]
licence: proprietary
cost: needs paid Vagaro subscription; Vera price not stated on the launch page
maintenance: "Vera Receptionist released 2026-08-24 per Vagaro's update page (observed 2026-12-24)"
verification: read-readme
jobs: [convert-leads, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--general-booking-tools.md, cluster--salon-barber-spa-skills.md, square--mcp-server.md, ../lead-handling-and-sales/, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Vagaro - gated public API, webhooks and the Vera AI receptionist

## What it is

Vagaro is salon, spa and fitness booking software that some groomers use. It has three surfaces relevant to agents: a public API, webhooks, and a built-in AI chatbot named Vera. There is no official MCP server; [Cotlet](cotlet--grooming-software-browser-mcp.md) lists an unofficial browser-based one, not opened. A community skill, `pp-vagaro`, works from the consumer side of Vagaro's marketplace (see [cluster--salon-barber-spa-skills.md](cluster--salon-barber-spa-skills.md)).

## What it does

- **Public APIs** ([docs.vagaro.com](https://docs.vagaro.com/)): described as a way to "programmatically retrieve information and make changes to your Vagaro account".
- **Webhooks**: notifications for four event families (appointments, customers, form responses, transactions). Limits stated in the docs: up to ten webhooks per business, no duplicates, a verification token to confirm the sender, and a health indicator based on the last 20 deliveries. Multi-location businesses subscribe by group.
- **Vera Receptionist**: an AI chatbot inside Vagaro's messaging product. Per Vagaro's update page it replies to messages from the Vagaro listing page and the business's text-marketing number, including after hours; answers questions about hours, location, services and products; checks availability and sends a link to book, reschedule or cancel; looks up a client's upcoming appointments, packages and memberships; and hands off to staff when asked.

## Trigger conditions

Vera responds to inbound client messages. The API and webhooks are used by whatever a developer builds.

## Inputs and outputs

Vera: client chat and SMS in, answers and booking links out. Note that it sends a link; the page does not say it completes the booking inside the conversation. API: JSON.

## Tools and connectors required

API access is by application: in Vagaro settings under Developers, "APIs & Webhooks", submit the contact form; Vagaro says review takes about five business days. Who qualifies, the cost and the auth method are not stated on the getting-started page.

## Method it encodes

None published. Vera's scope is deliberately narrow: answer, look up, link, hand off.

## Quality and depth

Vera is text-only. The launch page does not mention phone calls, so missed calls, the main leak for groomers, are not covered. The page lists salon, spa, medical spa, barber, tanning, nail, pilates and mental health as business types and does not mention pet grooming, so there is no breed, size or coat intake. Third-party AI receptionist vendors market voice add-ons for Vagaro; those claims were not verified.

## Maintenance, licence and cost

Proprietary. Vera's price and plan tier are not on the launch page.

## Fit for a grooming business

Moderate. A groomer already on Vagaro gets after-hours text answers and booking links with no set-up, which beats silence. The lack of pet intake means Vera can route a large matted dog into a short slot, so first-time clients should be sent to a request form, not a direct booking link. The API is real but gated behind an approval step with unstated criteria.

## How a groomer makes money with this

Before turning Vera on, test it with a made-up "my dog is hurt" message. If it offers a booking link instead of saying to call a vet, or does not say it is an AI, leave it off until Vagaro shows you how to fix that. Check AI disclosure rules locally.

- Turn Vera on for existing-client questions (hours, "when is Bella's appointment", reschedule links) to cut phone time.
- Route new-client messages to a form-response webhook, then call back within the hour with a quote; speed of reply decides who gets the booking. See `../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/`.
- Apply for API access only if you have a developer; otherwise the transactions webhook plus a no-code tool is enough, though webhooks also need Vagaro's approval; until then, use a request form and check it daily to queue review requests. Have a person release them, in the same words to every opted-in client, and hold them while an injury or complaint is open.

Example prompt (for an agent receiving Vagaro form-response webhooks): "A new-client form came in: breed, weight, last groom date, matting yes or no. If it mentions illness, injury, pain or a very young puppy, do not offer a slot: flag it for me to call, and suggest a vet. Otherwise estimate the slot length from our time table, draft a reply with a price range and two openings, and flag it for me to approve."
