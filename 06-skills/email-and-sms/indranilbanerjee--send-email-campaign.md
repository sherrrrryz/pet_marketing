---
title: send-email-campaign and email-sequence (indranilbanerjee/digital-marketing-pro)
domain: skills
type: email-and-sms
angle: indranilbanerjee--send-email-campaign
skill_name: send-email-campaign (with companion email-sequence)
publisher: Indranil Banerjee (indranilbanerjee/digital-marketing-pro)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/send-email-campaign/SKILL.md
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [an ESP MCP (SendGrid, Klaviyo, Customer.io, Brevo or Mailchimp) for sending, python3 for the plugin's scripts]
licence: AGPL-3.0
cost: free plugin; needs a paid or free-tier ESP account
maintenance: "1.0k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book, rebook-and-retain, raise-prices-and-upsell, report-results]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [comparison.md, indranilbanerjee--send-sms.md, klaviyo--mcp-server.md, mailchimp--mcp-server.md, anthropic-marketing--email-sequence.md, ../../01-marketing/email-sms-marketing/email-newsletter.md, ../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# send-email-campaign and email-sequence (indranilbanerjee/digital-marketing-pro)

## What it is

Two paired skills in the `digital-marketing-pro` Claude plugin. `email-sequence` (model-invocable) designs a sequence; `send-email-campaign` (user-invoked only, `disable-model-invocation: true`) pushes a campaign through a connected ESP behind an approval gate. They are filed together because the second is the execution half of the first. The plugin also ships an `email-specialist` agent definition and helper scripts (`email-subject-tester.py`, `email-preview.py`, a spam scorer and a send-time optimizer). Sources: [send-email-campaign](https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/send-email-campaign/SKILL.md), [email-sequence](https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/email-sequence/SKILL.md).

## What it does

`email-sequence`: an ESP-ready sequence with 2–3 subject options per email, preview text, copy, timing, branching, personalization, a per-email deliverability checklist and a compliance checklist. `send-email-campaign`: validates content, scores subjects and spam risk, checks consent and required footer elements, sends a test, then triggers the real send and monitors bounces and complaints.

## Trigger conditions

The sequence skill loads on requests such as building a welcome sequence. The send skill only runs when the user types its slash command; the repo includes trigger evals that assert it does not fire by itself and stays quiet on personal email.

## Inputs and outputs

Send inputs: subject, preview text (40–90 characters), body and CTA, target list or segment with last-cleaned date, the platform, personalization fields with fallbacks, optional A/B variants, send time (immediate, scheduled or "optimal"), sender identity on an authenticated domain, unsubscribe handling, UTM parameters, suppression list, plain-text fallback. Outputs: a campaign summary for approval, a test email, then delivery and early engagement readings and a log entry.

## Tools and connectors required

An ESP MCP server for one of SendGrid, Klaviyo, Customer.io, Brevo or Mailchimp. The plugin's `CONNECTORS.md` uses the same `~~email marketing` placeholder scheme as Anthropic's marketing plugin, with Klaviyo as the included server. Whether the final send succeeds depends on what that server exposes: Klaviyo's has a send tool; Mailchimp's schedules; some connectors only draft (see the connector files in this folder). The sequence skill needs nothing.

## Method it encodes

- Load brand profile, compliance rules for the brand's markets and any agency SOPs first.
- Score every subject line with a script and run a spam check on subject and body before anything else.
- A send-time ladder: use the ESP's per-recipient optimization if it exists; otherwise rank windows from the user's own send log; otherwise fall back to a dated population baseline that is capped at medium confidence and refuses to run when stale.
- Confirm consent flags, a working unsubscribe, the one-click header and a physical mailing address.
- Risk tier by audience size: under 1,000 medium, 1,000–10,000 high, above 10,000 critical.
- Typed approval, then a test email the user must confirm renders correctly, then the full send.
- Monitor every 15 minutes for the first hour; alert if bounces exceed 3% or complaints exceed 0.1%; read opens and clicks at one and four hours.
- The sequence skill embeds a bulk-sender checklist (SPF, DKIM, DMARC, one-click unsubscribe, complaint rate under 0.3%, postal address, no purchased lists).

## Quality and depth

Deep, process-heavy and honest about its limits (it states that MCP writes sit outside its code-level approval check and rely on the host's permission prompt). The best pre-send gate found for email. Costs: requires the whole plugin, Python and a brand profile; AGPL; built for agencies running many brands.

## Maintenance, licence and cost

AGPL-3.0, free, very active (pushed 2026-12-22).

## Fit for a grooming business

The gate transfers; the ceremony does not. A groomer's list is almost always in the "medium" tier, so the tiering adds nothing, and send-time optimization on a list of a few hundred is noise. The valuable parts for a salon are the test-send step, the footer and consent check, and the post-send bounce and complaint alert. Best suited to multi-location groups or a marketer serving several salons.

## How a groomer makes money with this

Before installing, have someone who reads code check the instructions and Python scripts, and keep that exact version.

- Send the monthly newsletter or a price-increase notice with a forced test email first, catching a broken booking link before 1,200 clients see it.
- Use the post-send alert to catch a list-quality problem (old addresses imported from paper cards) before it damages inbox placement for rebooking reminders.

Example prompt: "/digital-marketing-pro:send-email-campaign spring-deshed. List: active clients with dogs tagged double-coat who agreed to marketing email, minus unsubscribes, open complaints and pets that have died. Subject options: 'Shedding season is here' / 'Book your de-shed before April fills'. Send Tuesday 9am. Test to me first and show the compliance checklist."
