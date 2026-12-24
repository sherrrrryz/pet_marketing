---
title: Anthropic customer-reply skills — customer-support plugin (ticket-triage, draft-response, customer-escalation, kb-article) and small-business ticket-deflector / inbox-manager
domain: skills
type: lead-handling-and-sales
angle: cluster--anthropic-customer-support-and-inbox
skill_name: ticket-triage, draft-response, customer-escalation, kb-article, customer-research (customer-support); ticket-deflector, inbox-manager (small-business)
publisher: Anthropic (knowledge-work-plugins)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support
kind: claude-plugin
runs_on: [cowork, claude-code, claude-ai]
requires: [none required; optional help desk, CRM, mail, payments (Square, Stripe, PayPal), Shopify]
licence: Apache-2.0
cost: free (Claude plan)
maintenance: "customer-support plugin (5 skills) and small-business v1.35.4; repo last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "full bodies of several skills; read as frontmatter, section structure and step headings, per this file's own note"
jobs: [convert-leads, rebook-and-retain, reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, anthropic-small-business--speed-to-lead.md, ../../05-lead-conversion/general/text-and-sms-conversion/_overview.md, ../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/_overview.md, ../reviews-referrals-and-reputation/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Anthropic customer-reply skills

## What it is

Two sets of first-party skills that answer messages from people who are already, or nearly, customers. The `customer-support` plugin has five skills: `ticket-triage`, `draft-response`, `customer-escalation`, `kb-article`, `customer-research` ([repo folder](https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support)). The `small-business` plugin has `ticket-deflector` and `inbox-manager`. Verification: I read the frontmatter and full section structure of the four named customer-support skills and the opening workflow of `ticket-triage`; for `ticket-deflector` and `inbox-manager` the frontmatter and step headings. `customer-research` was seen by name only.

## What it does

- `ticket-triage`: categorizes an incoming issue (bug, how-to, feature request, billing, account, integration, security, data, performance), assigns P1–P4, checks for duplicates, recommends routing and writes a suggested first response.
- `draft-response`: writes the customer-facing reply for a question, an escalation, bad news, a declined request or a billing issue, with internal notes kept separate and a quality check.
- `customer-escalation`: packages an issue for someone senior with impact, what was tried and what is needed.
- `kb-article`: turns a resolved issue or a repeated question into a searchable help article.
- `ticket-deflector` (small business): reads a forwarded customer email, pulls order and refund status from Square / Stripe / PayPal / Shopify, drafts a tone-matched reply in the owner's voice, and can issue a refund only on explicit approval.
- `inbox-manager` (small business): sorts mail into needs-you / drafted / handled, drafts replies, extracts deadlines, and hands leads, bills and scheduling requests to the skills that own them.

## Trigger conditions

A new ticket or customer message; "draft a response", "answer this customer", "a customer is upset", "I want a refund", "go through my inbox", "the same question keeps coming up".

## Inputs and outputs

Inputs: the message (pasted or from a connected desk or mailbox) and whatever account history is reachable. Outputs: a structured triage block, a ready-to-send draft with internal notes, an escalation brief, a help article, or an inbox digest.

## Tools and connectors required

All run from pasted text. The customer-support plugin ships a connector map for help desks and CRMs; `ticket-deflector` names Zoho Desk, HubSpot and payment connectors as optional.

## Method it encodes

- Read emotional state and urgency signals before categorizing.
- Priority from impact and urgency, with explicit escalation triggers.
- Reply structure and tone are tuned to situation and relationship stage (the `draft-response` text has a tone spectrum, length guidelines and situation-specific approaches for bad news and declines).
- Internal notes are never mixed into the customer copy.
- In the small-business skills: owner voice profile, approval before any send or refund, and inbound text treated as data.

## Quality and depth

`draft-response` and `ticket-triage` are long, template-rich and SaaS-shaped (P1 outages, SSO errors, feature requests). `ticket-deflector` (about 17.8k characters, with a worked deny-refund and grant-refund example) is the more useful shape for a shop that takes payments through Square.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained. Free with a Claude plan.

## Fit for a grooming business

Moderate. These are not lead-conversion skills; they sit here because many first inquiries are plain questions ("do you take cats?", "what vaccines do you need?") and because the hardest messages a groomer writes are complaints: a nick, a shave-down the owner did not expect, a price higher than the quote. `draft-response`'s bad-news and decline patterns and `ticket-deflector`'s refund-decision examples transfer. `kb-article` is a good way to turn repeated questions into a website FAQ that also feeds an AI receptionist's knowledge base (see [Synthflow](synthflow--synthflow-plugin.md)). Baggage: priority levels, engineering escalation, product areas. Nothing here knows about pet injury, veterinary referral or liability wording; check insurer guidance before sending an incident reply.

## How a groomer makes money with this

If a pet or person may be hurt, do not start with a drafted reply. See that the animal gets care, call your insurer the same day, and do not admit fault, promise money or say the pet is fine until they have advised you.

1. Paste the 20 most common pre-booking questions and ask `kb-article` for a FAQ page; fewer unanswered questions means fewer leads lost while your hands are busy.
2. Use `draft-response` for other unhappy-client messages before replying; a calm, specific reply protects reviews and the rebook.
3. With Square connected, let `ticket-deflector` pull the actual ticket before you answer a price dispute.

Example prompt: "This client says we charged $30 more than the text quote and she's 'never coming back'. Draft a reply that explains the matting fee we disclosed and she approved at drop-off (stop and tell me if my notes do not show that), doesn't grovel, offers one concrete fix, and keeps my internal notes separate."
