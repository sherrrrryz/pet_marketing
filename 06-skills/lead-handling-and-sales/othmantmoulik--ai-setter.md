---
title: ai-setter (othmantmoulik/ai-setter)
domain: skills
type: lead-handling-and-sales
angle: othmantmoulik--ai-setter
skill_name: ai-setter
publisher: othmantmoulik
source_url: https://github.com/othmantmoulik/ai-setter
kind: claude-plugin
runs_on: [claude-code]
requires: [none to design; live setters in its default stack use GoHighLevel, ManyChat, Cloudflare Workers, Claude, Fathom, Slack]
licence: MIT
cost: free (the tools it wires together are paid)
maintenance: "0 stars, last push 2026-12-10 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its seven reference files"
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [comparison.md, cluster--automation-templates-missed-call-and-dm-booking.md, louisblythe--sales-skills.md, ../../05-lead-conversion/general/text-and-sms-conversion/_overview.md, ../../05-lead-conversion/general/calling-texting-compliance/_overview.md, ../../05-lead-conversion/general/objection-handling/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ai-setter (othmantmoulik/ai-setter)

## What it is

A Claude Code plugin with one large skill: a standard operating procedure for AI "appointment setters", meaning DM, SMS, WhatsApp and email bots that answer leads and book calls. Source: [SKILL.md](https://github.com/othmantmoulik/ai-setter/blob/main/skills/ai-setter/SKILL.md) (about 36.7k characters) with reference files for setup, a blank business file, a prompt template, confirm / move / waitlist flows, a draft mode and non-GoHighLevel setups. The skill says it is built on Cole Gordon's "STA" setting method and on setters running in production. I read roughly the first third of the SKILL.md (sections 0 to 2). New and unstarred, so treat its performance figures as the author's own.

## What it does

Guides an agent through setting up, prompting, testing, reviewing and fixing a chat-based setter for any business. It separates a fixed core (conversation method, booking and show-rate system, follow-up, handoff, testing, hard lines) from a per-business file (`setter-rules.md`) holding the offer, price policy, fit rules, voice, calendars and people.

## Trigger conditions

Any task about an AI setter, appointment setting, a DM or inbox bot, a setter script, lead qualification in chat, call confirmations and show rate, no-show follow-up, or replacing a human setter.

## Inputs and outputs

Input: a completed business file, produced by a setup interview that the owner must confirm before anything is built. Output: a filled setter prompt, channel and timing rules, confirmation and waitlist flows, test cases, and dated lessons written back into the business file.

## Tools and connectors required

None to produce the design. Running a setter requires a messaging automation tool and a CRM; the defaults are GoHighLevel and ManyChat, with a reference file for other stacks.

## Method it encodes

- **Speed to lead:** a new form or quiz lead gets a first text or DM within five minutes at any hour; short, names where they came from, one easy question.
- **Channel rules per message:** Instagram and Facebook DMs only within 24 hours of the lead's last message; WhatsApp free text within 24 hours and approved templates afterwards; SMS only with consent and a registered number; email as fallback. Quiet hours (9 pm to 7:30 am, lead's time) for anything the business initiates, but not for replies to someone who just wrote.
- **Buttons open the conversation, AI takes over when the person types;** it reports a live test where tap questions were answered far more often than typed ones (author's figure).
- **Conversation in six moves:** context, goal, gap, pain, the "set", book and confirm. One question per reply; skip anything already answered; make the set by about the fifth reply.
- **Objections:** pace first, find which kind it is (does it work / trust / money), then offer times; a second no ends the exchange kindly.
- **Price questions** follow the business file's policy exactly and always end by offering the booking.
- **Hard lines:** never claim to be human and confirm it is an AI if sincerely asked; no fake scarcity; no invented facts or results; no income or credit questions.
- Voicemail drop and missed-call text-back are allowed channels when the business turns them on.

## Quality and depth

Very deep for a zero-star project, with clear separation of method and business facts and explicit ethical limits. It is written for high-ticket offers sold on a sales call (coaching, consulting), so its goal is "book the call", and the discovery sequence (goal, gap, pain) is far heavier than a grooming enquiry needs.

## Maintenance, licence and cost

MIT, single author, last push two weeks before observation, no community signal yet.

## Fit for a grooming business

Mixed. The operating rules transfer and are hard to find elsewhere in skill form: the per-channel messaging windows, quiet hours, buttons first, five-minute first touch, honest AI disclosure, confirmation and waitlist flows, and the idea of one business file that holds prices and policies so the bot never improvises. The conversation method does not: nobody needs to be asked what has them thinking about a change before booking a bath. A groomer would replace the six moves with intake (breed, size, coat, last groom, vaccines), a range, a deposit link and two slots. Most useful to a salon or multi-location group building a DM and SMS booking bot on GoHighLevel or ManyChat; overkill for a solo groomer.

## How a groomer makes money with this

Before installing, have someone who reads code check the skill and its seven reference files (we did not read them), and keep that exact version. Add one hard line of your own: a sick, injured or painful pet goes to a vet and to you at once, never to a booking.

1. Use the setup interview to write your own `setter-rules.md`: prices by size band, deposit, service area, breeds not taken, who gets handoffs. That file is valuable even with no bot.
2. Build the DM flow buttons-first ("Dog or cat?", "Under 25 lb / 25–60 / over 60") and let the AI take over on free text.
3. Adopt the confirm / move / waitlist flow to backfill cancellations from a waitlist of clients who agreed in writing to such texts, with an opt-out line. Test with your own phone before going live.

Example prompt: "Using the setter standard, set up a business file for my grooming salon. Replace the discovery conversation with a four-question grooming intake, a price range from my table and two appointment options, keep every hard line, send sick or injured pets to a vet and to me instead of booking them, and write the Instagram DM opening with buttons."
