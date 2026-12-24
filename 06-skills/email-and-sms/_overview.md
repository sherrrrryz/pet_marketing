---
title: Email and SMS skills — overview
domain: skills
type: email-and-sms
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, ../_taxonomy.md, ../../01-marketing/email-sms-marketing/_overview.md, ../../01-marketing/legal-compliance/_overview.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md, ../../01-marketing/retention-loyalty-memberships/rebooking-systems.md, ../../02-pet-grooming/no-shows-deposits/reminder-cadence.md, ../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md, ../../03-pet-marketing/price-increases-and-communication/announcement-templates.md, ../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Email and SMS skills — overview

## What this category covers

AI agent skills and connectors for owned messaging: email sequences and newsletters, text-message (SMS, MMS, WhatsApp) marketing, deliverability, and the connectors to email service providers (ESPs) and texting platforms that let an agent draft, schedule or send. CRM pipelines and general workflow automation belong to `crm-and-automation`; cold outbound email and voice or chat receptionists belong to `lead-handling-and-sales` (see [`../_taxonomy.md`](../_taxonomy.md)).

## Why it matters for grooming revenue

Grooming is a repeat-visit business, and the messages that keep the book full are few and predictable: confirmation and reminder texts (fewer no-shows), the rebook nudge at the dog's interval, the win-back for lapsed clients, the new-client welcome, last-minute-opening blasts, and the price-increase announcement. All of them go to people the groomer already has, so the cost is near zero and the legal exposure (consent and opt-out for texts, footer and unsubscribe for email) is the main way to get it wrong. A growth agent for groomers needs three things from this category: something that writes these messages well, something that knows when a message is allowed, and something that can deliver it. This folder shows that today those are three different packages.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, who knows compliance, who can send, decision table, gaps |
| [anthropic-marketing--email-sequence.md](anthropic-marketing--email-sequence.md) | Installed Anthropic skill: full sequence design with branching and a flow diagram; drafts only, no compliance |
| [coreyhaines31--emails.md](coreyhaines31--emails.md) | Most rigorous email drafting skill; anti-fabrication rules and a price-change sequence |
| [coreyhaines31--sms.md](coreyhaines31--sms.md) | SMS strategy skill that leads with TCPA, consent, STOP and 10DLC; drafts only |
| [alirezarezvani--email-sequence.md](alirezarezvani--email-sequence.md) | Near-copy of an earlier Corey Haines skill plus a Python scoring script |
| [kostja94--email-marketing.md](kostja94--email-marketing.md) | Deliverability, consent and domain-isolation audit skill; refuses live sends |
| [indranilbanerjee--send-sms.md](indranilbanerjee--send-sms.md) | Approval-gated SMS/WhatsApp send with consent, quiet-hour and opt-out checks |
| [indranilbanerjee--send-email-campaign.md](indranilbanerjee--send-email-campaign.md) | Approval-gated email send with spam, footer and consent checks, plus its sequence designer |
| [cluster--openclaudia-email-skills.md](cluster--openclaudia-email-skills.md) | Sequence templates, subject-line generator, newsletter planner; ungated Resend send path |
| [thatrebeccarae--klaviyo-analyst.md](thatrebeccarae--klaviyo-analyst.md) | Klaviyo account audit skill built on the Klaviyo MCP, read-only by default |
| [klaviyo--mcp-server.md](klaviyo--mcp-server.md) | Official Klaviyo connector; 300+ tools; can send and schedule campaigns |
| [mailchimp--mcp-server.md](mailchimp--mcp-server.md) | Official Mailchimp connector; Read / Write / Send permission tiers; schedules, no SMS |
| [activecampaign--activecampaign-plugin.md](activecampaign--activecampaign-plugin.md) | Official plugin: six skills plus MCP; drafts and tags, human sends |
| [brevo--mcp-server.md](brevo--mcp-server.md) | Official Brevo connector covering email, SMS and WhatsApp campaigns |
| [resend--resend-skills.md](resend--resend-skills.md) | Official Resend plugin: email API skills, a strong deliverability skill, send-capable MCP; for developers |
| [twilio--twilio-developer-kit.md](twilio--twilio-developer-kit.md) | Official Twilio skills (57) with the best SMS compliance reference; its MCP is docs-only |
| [eztexting--mcp-server.md](eztexting--mcp-server.md) | Official SMB texting connector that can send and schedule texts |
| [cluster--esp-mcp-customerio-loops-constant-contact-hubspot.md](cluster--esp-mcp-customerio-loops-constant-contact-hubspot.md) | Four more first-party ESP connectors and what each can and cannot send |
| [cluster--n8n-zapier-appointment-reminder-templates.md](cluster--n8n-zapier-appointment-reminder-templates.md) | Non-Claude equivalent: calendar-to-Twilio reminder, no-show and win-back templates |
| [google--gmail-connector.md](google--gmail-connector.md) | Google's Gmail connector: one-to-one drafting and sending, not bulk |

## The landscape

Twenty-eight distinct packages are covered in nineteen files: twelve skills from seven publishers (Anthropic, Corey Haines, Alireza Rezvani, kostja94, Indranil Banerjee, OpenClaudia and Rebecca Rae Barton), three first-party vendor plugins that bundle skills with a connector (ActiveCampaign, Resend, Twilio), nine first-party connectors (Klaviyo, Mailchimp, Brevo, EZ Texting, Customer.io, Loops, Constant Contact, HubSpot's email tools and Google's Gmail), and four automation templates. Email is crowded and repetitive: at least five skills produce a near-identical welcome series, and one popular skill is a visible derivative of another. SMS is thin: one real strategy skill (coreyhaines31 `sms`), one gated send command (digital-marketing-pro `send-sms`) and Twilio's engineering skills. First-party ESP connectors became normal during 2026; every major email vendor checked now has one, but they differ sharply in whether an agent may send, schedule or only draft. Nothing in the category is built for appointment-based or pet businesses.

Decisions made while writing: HubSpot is filed under CRM, so only its marketing-email tools are noted in the ESP cluster; `cold-email` skills are linked, not catalogued; n8n and Zapier appointment templates are filed here because messaging is their whole job.

## Checked and dropped

- **coreyhaines31 `cold-email`, alirezarezvani `cold-email`, thatrebeccarae `cold-email-outreach`, onewave-ai `cold-email-sequence-generator`** — exist; owned by lead-handling-and-sales.
- **onewave-ai `sms-text-optimizer`** — opened; 1.3 KB of generic boilerplate with no SMS method. Not worth a file.
- **onewave-ai `email-subject-line-optimizer`, `email-template-generator`, `internal-email-composer`; thatrebeccarae `email-composer`, `klaviyo-developer`; alirezarezvani `email-template-builder` and `productivity/email` inbox skills** — seen in repo trees, not opened; inbox triage and developer templates are outside this category's core.
- **kostja94 `newsletter-signup`** — exists; a form component, owned by CRO.
- **Twilio official MCP as a way to send texts** — does not do that; documentation search only. Covered inside the Twilio file.
- **`twilio-labs/mcp`** — exists (alpha, last push 2026-02-14); exposes the Twilio API as tools. Noted in the Twilio file, not given its own file.
- **Attentive MCP** — a page titled "MCP" exists at docs.attentive.com/docs/mcp but returned no readable content; could not verify. Attentive is an enterprise e-commerce tool and irrelevant to groomers in any case.
- **Postscript MCP** — only a community listing on mcp.so appeared in search; not opened. Shopify-only platform; dropped.
- **SimpleTexting MCP** — only a third-party (Pipedream) hosted wrapper appeared in search; no first-party server found.
- **Textmagic MCP** — nothing found.
- **Unofficial Mailchimp servers** (`mailchimp-mcp`, `mcp-mailchimp` on PyPI, vendor-hosted wrappers) — seen in search only; the official server supersedes them.
- **Brevo "Claude connector never sends" claim** — appeared in a search summary; Brevo's marketing pages returned only titles, so it is recorded as unverified in the Brevo file.
- **Klaviyo SMS-campaign support via MCP, HubSpot and Constant Contact send capability** — not confirmed; stated as unverified in the relevant files.
- **Custom GPTs for email or SMS** — the GPT Store was not searched; n8n and Zapier templates serve as the non-Claude equivalent.

## Related knowledge in the other domains

- What to send and when: [`../../01-marketing/email-sms-marketing/_overview.md`](../../01-marketing/email-sms-marketing/_overview.md), especially `core-automated-flows.md`, `sms-strategy.md`, `segmentation.md` and `deliverability-and-10dlc.md`.
- Consent, opt-out and TCPA: [`../../01-marketing/legal-compliance/_overview.md`](../../01-marketing/legal-compliance/_overview.md), [`../../01-marketing/email-sms-marketing/list-building-and-consent.md`](../../01-marketing/email-sms-marketing/list-building-and-consent.md), [`../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md`](../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md).
- Win-back: [`../../01-marketing/lapsed-customer-reactivation/_overview.md`](../../01-marketing/lapsed-customer-reactivation/_overview.md) and `win-back-sequences.md`.
- Rebooking and reminders for groomers: [`../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md`](../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md), `rebook-nudge-templates.md`, [`../../02-pet-grooming/no-shows-deposits/reminder-cadence.md`](../../02-pet-grooming/no-shows-deposits/reminder-cadence.md), [`../../01-marketing/retention-loyalty-memberships/rebooking-systems.md`](../../01-marketing/retention-loyalty-memberships/rebooking-systems.md).
- Price increases: [`../../03-pet-marketing/price-increases-and-communication/announcement-templates.md`](../../03-pet-marketing/price-increases-and-communication/announcement-templates.md).
- No-code automation: [`../../04-ai/no-code-workflows/setup-and-tools.md`](../../04-ai/no-code-workflows/setup-and-tools.md).

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

Before any list is used: remove STOP replies, unsubscribes, open complaints or injuries, clients who moved and pets that have died. Rebook nudges, win-backs and open-slot texts are marketing and need a recorded written opt-in. In Canada, email needs consent too.

1. Use a drafting skill (start with coreyhaines31 `emails` and `sms`) to write the five core messages once: welcome, reminder, rebook nudge, win-back, price increase.
2. Before any marketing text, run the compliance check from the `sms` skill and confirm it against the legal-compliance files.
3. Connect the email or texting tool already paid for (Mailchimp, Constant Contact, ActiveCampaign, Brevo, EZ Texting) and let the agent prepare segments and drafts; keep the final send as a human click, always.
4. If booking lives in Google Calendar, add a no-show recovery template after adding the opt-out check it lacks and having someone read what it sends; otherwise switch on the reminder features of the grooming software.
5. Review monthly by bookings produced, not opens.
