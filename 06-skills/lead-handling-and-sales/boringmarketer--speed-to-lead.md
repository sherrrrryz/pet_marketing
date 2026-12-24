---
title: speed-to-lead (Boring Marketing skills)
domain: skills
type: lead-handling-and-sales
angle: boringmarketer--speed-to-lead
skill_name: speed-to-lead (mirrored as boring-marketing-speed-to-lead)
publisher: Boring Marketing, LLC (boringmarketer/boring-marketing-skills)
source_url: https://github.com/boringmarketer/boring-marketing-skills/tree/main/skills/speed-to-lead
kind: skill-pack
runs_on: [claude-code, cowork, codex, cursor]
requires: [a call-log CSV export from the business phone system; Python to run the bundled script; optional Composio or Zapier for automation]
licence: MIT
cost: free (phone system, texting and automation tools are separate)
maintenance: "skill metadata v4.1.1; source repo 1.1k stars, last push 2026-11-17; mirrored in sickn33/agentic-awesome-skills (54.8k stars, last push 2026-12-23) (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-small-business--speed-to-lead.md, mohitagw15856--service-enquiry-reply.md, cluster--automation-templates-missed-call-and-dm-booking.md, ../../05-lead-conversion/general/speed-to-lead/_overview.md, ../../05-lead-conversion/general/funnel-leak-diagnosis/_overview.md, ../../05-lead-conversion/general/calling-texting-compliance/_overview.md, ../../04-ai/no-code-workflows/missed-call-text-back.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# speed-to-lead (Boring Marketing skills)

## What it is

A skill from a pack with a strong local-service slant (32 skills). Source: [boringmarketer/boring-marketing-skills](https://github.com/boringmarketer/boring-marketing-skills), `skills/speed-to-lead/` with three reference files and a Python script, `call_log.py`. The main file, all three references and the script were read in full.

## What it does

Measures how many inbound calls and messages go unanswered and how slowly they are followed up, names the biggest leak, and designs the fix: missed-call text-back, after-hours cover, callback ownership, status texts and a quote-chasing cadence.

## Trigger conditions

Owner phrasings such as: are we missing calls, nobody calls leads back, voicemail fills up, we get calls but not jobs.

## Inputs and outputs

Inputs: 30–90 days of call-log export (OpenPhone, CallRail, RingCentral, Google Voice and others), a message log if the business texts from the same number, form and message leads with arrival and first-reply times, and open quotes. Outputs: a scorecard, a CSV of callers never reached, a ranked list of leaks, message templates and a who-does-what table.

## Tools and connectors required

Python for the script. It uses only standard Python, makes no network calls, and writes a file only when asked. Missing data produces a gap note, never an estimate.

Set these before trusting its numbers:

- **Hours** default to Monday to Friday, 8 to 5. A Tuesday-to-Saturday salon must enter its own.
- **Texts** need their own export; without it, a text-back counts as no follow-up.
- **Follow-up** means any outbound call within 24 hours, even one nobody answered. Calls under 30 seconds do not count as conversations.
- **Clock:** one time offset for the whole file and one opening span per day, so daylight saving changes and lunch closures skew results.

## Method it encodes

- **Scorecard measures:** inbound calls and unique callers per day; answer rate in and out of hours; misses by weekday and hour; share followed up within five minutes and one hour; callers never reached; first-reply time on forms; quotes older than seven days.
- **Leak ranking by lost leads per week,** with a typical cause for each. Nobody owning the callback is called the most common and cheapest to fix.
- **Targets:** missed call returned in 5 minutes, voicemail in 15, after-hours calls by 30 minutes after opening; open quotes chased on days 0, 1, 3, 7 and 14, then at 30 to 60.
- **Text-back rules:** use the phone system's built-in auto-reply first; send from the business's own number; name the business and a person; say when a human will call; invite a reply; sell nothing. Nothing goes live until the owner approves the wording and the number is registered.
- **A2P 10DLC registration on day one.** Registration is about delivery; replying to a caller differs from marketing to them, which needs explicit consent.
- **After hours by trade:** emergency trades need a live answer; scheduled work gets a text-back with a booking link and a morning callback.
- Do not run call ads in hours nobody answers. The script can also test whether calls fall when ads are paused.

## Quality and depth

Deep, evidence-minded and unusually operational. Its evidence file (verified 2026-11-13, refresh due every 180 days) labels vendor data as such and bans the popular claim that 85% of callers won't call back as unsourced. Examples are plumbing and HVAC.

Two texting risks. The templates carry no opt-out line. The quote cadence also sends sales-type texts on days 3 and 14, although the skill itself says marketing texts need consent. Get permission before chasing a quote by text, add a STOP line, and stop at a no. See [calling and texting compliance](../../05-lead-conversion/general/calling-texting-compliance/_overview.md).

## Maintenance, licence and cost

MIT, version 4.1.1, source last pushed 2026-11-17. Free.

## Fit for a grooming business

High. This is the best-fitting skill found for diagnosing lost calls, and the only one that starts from the phone log. Grooming is "scheduled work" in its terms, so its default (text-back with a booking link, morning callbacks) matches [missed-call text-back](../../04-ai/no-code-workflows/missed-call-text-back.md). A solo groomer's busy hands show up in the misses by hour. It lacks intake before quoting, price ranges, deposits and Instagram messages. Its templates need rewording from "what's the job" to "tell me your dog's breed, size and last groom".

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Export 60 days of call history and run the audit. Multiply callers never reached per week by your booking rate and first-visit value for the sales at risk (before groomer pay).
2. Start 10DLC registration the same day. Once the number is registered, turn on the phone system's missed-call auto-reply: no sales pitch, an opt-out line, and "if your pet is hurt or unwell, call your vet".
3. Give one person (or one time block, if solo) ownership of callbacks and of quotes older than seven days.
4. Re-run the script after four weeks and compare follow-up-within-an-hour share.

Example prompt: "Here's my OpenPhone call export and text export for the last 60 days. Our hours are Tue–Sat 8 to 5; set the script to that. Build the scorecard, give me the list of numbers that called and never got a call or text back, tell me the one biggest leak, and write the missed-call text, with an opt-out line, for a dog groomer who is usually mid-groom."
