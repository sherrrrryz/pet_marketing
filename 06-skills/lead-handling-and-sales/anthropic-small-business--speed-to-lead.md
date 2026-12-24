---
title: speed-to-lead (Anthropic Small Business plugin)
domain: skills
type: lead-handling-and-sales
angle: anthropic-small-business--speed-to-lead
skill_name: speed-to-lead
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/speed-to-lead
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none for pasted inquiries; HubSpot plus Gmail or Microsoft 365 for the connected version; optional Google Calendar, Slack or RingEx Chat]
licence: Apache-2.0
cost: free (needs a paid Claude plan; connectors are the user's own subscriptions)
maintenance: "plugin v1.35.4 dated 2026-12-16; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-small-business--lead-triage.md, boringmarketer--speed-to-lead.md, mohitagw15856--service-enquiry-reply.md, ../../05-lead-conversion/general/speed-to-lead/_overview.md, ../../05-lead-conversion/general/lead-qualification-and-bad-fit/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# speed-to-lead (Anthropic Small Business plugin)

## What it is

A skill in Anthropic's 44-skill `small-business` plugin, for inquiries coming *in* to an owner-run business. Source: [SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/speed-to-lead/SKILL.md) and four reference files, all read in full.

## What it does

Finds new inquiries in email, web-form notices and the CRM, sorts them, drafts a short reply in the owner's voice with real calendar times, alerts the owner to urgent ones, logs everything and writes a digest. It never sends a reply without approval.

## Trigger conditions

Worries about slow replies or leads going cold, a missed form, or a request to answer one lead. It suits a single forwarded message or a scheduled overnight run.

## Inputs and outputs

In: inquiries (connected or pasted), your criteria for the work you take, a saved writing voice and a calendar. Out: a draft per inquiry, an urgent-lead alert, log entries, and a digest shown as a page with copy buttons.

## Tools and connectors required

The connected version uses HubSpot plus Gmail or Microsoft 365, with Google Calendar optional. With nothing connected it works on pasted inquiries and asks for the client's availability instead of inventing times. It does not read phone calls, texts, Instagram or Facebook messages.

## Method it encodes

- **Four buckets.** Hot (urgent: tell a person now), qualified (reply and book), unclear (ask the *one* question that settles it), out of scope (say so and refer on). Urgency beats fit when deciding whom to alert.
- **Criteria without an interview.** It drafts them from past customers, or from two lines you write, then takes one round of corrections.
- **Reply shape.** Answer the question asked, confirm you can help, offer two or three real slots, give one next step, all under 100 words. No generic "we'll be in touch".
- **No auto-send, even on request.** You can approve a batch you have seen, but nothing that arrives later.
- **One unattended message.** After you approve a team channel once, urgent leads are posted there without asking each time. Keep client phone numbers out of wide channels.
- **No prices.** Drafts give direction, not a number, and flag the request for you. Complaints go to a separate skill.
- **Safety.** Requests for money, passwords or account access get no draft. A flood of near-identical inquiries is kept out of batch approval.
- **Two measures:** median time from inquiry to draft, and age of the oldest unapproved draft.

## Quality and depth

Deep, specific and strict. Two cautions. Its examples are commercial heating and cooling, and the sample urgent reply promises a call "in the next few minutes", which is untrue if the draft waits for approval. Also, the measures track drafts, not replies, so you remain the bottleneck during a busy day. The plugin has no scheduler; unattended runs need the app's scheduled tasks.

## Maintenance, licence and cost

Apache-2.0, maintained by Anthropic, version 1.35.4 (2026-12-16). Free, but needs a [paid Claude plan](https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin).

## Fit for a grooming business

The closest first-party match to answering grooming inquiries. The buckets translate well: book now, need breed, size or coat condition, or outside your area. Missing are phone and text, where many grooming leads arrive; questions about each pet; deposits; and booking into grooming software. If your appointments live there and not in Google Calendar, paste in your open slots. Supply your service area, the dogs you take, your matting policy and [approved price-range wording](../../05-lead-conversion/pet-industry-specifics/grooming-price-ranges-that-convert/_overview.md). It suits shops with web-form and email leads better than solo groomers who live in texts.

## How a groomer makes money with this

1. Connect the business inbox, and schedule runs for 7:00 am and 1:00 pm so drafts are waiting.
2. Write your criteria once: ZIP codes, breeds and weights, what you decline, and whom you refer to. Add one fixed rule: a sick, injured, painful or badly matted pet, or a puppy too young for your vaccine policy, gets no booking slot; it is flagged to you, and urgent signs are told to call a vet now.
3. Paste in texts and direct messages so every channel gets the same quality of reply.
4. Approve drafts between dogs, and watch the oldest-draft age. Track your real reply time yourself; the business case is in [speed to lead](../../05-lead-conversion/general/speed-to-lead/_overview.md).

Example prompt: "Go through the inquiries since yesterday at 5. For each, tell me if it's a dog we take, and draft a reply that answers their question, uses my approved price range below (this overrides your no-price default), asks for a coat photo if they didn't describe it, and offers my two earliest new-client slots. If a pet sounds sick, injured, in pain or badly matted, offer no slot; flag it to me first and say to call a vet if it is urgent. Don't send anything."
