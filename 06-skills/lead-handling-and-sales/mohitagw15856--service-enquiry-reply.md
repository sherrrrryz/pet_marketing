---
title: service-enquiry-reply (mohitagw15856/pm-claude-skills, pm-local-services plugin)
domain: skills
type: lead-handling-and-sales
angle: mohitagw15856--service-enquiry-reply
skill_name: service-enquiry-reply
publisher: mohitagw15856 (pm-claude-skills)
source_url: https://github.com/mohitagw15856/pm-claude-skills/tree/main/skills/service-enquiry-reply
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai, cursor, windsurf]
requires: [none]
licence: MIT
cost: free
maintenance: "repo 1.7k stars, last push 2026-12-23 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, anthropic-small-business--speed-to-lead.md, boringmarketer--speed-to-lead.md, ../../05-lead-conversion/general/text-and-sms-conversion/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../05-lead-conversion/general/lead-qualification-and-bad-fit/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# service-enquiry-reply (pm-claude-skills, pm-local-services plugin)

## What it is

A short, single-file skill that writes the first reply to a new customer enquiry for a local service business. It lives in a large community repo, [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills), and is packaged in that repo's `pm-local-services` plugin (Claude and Cursor manifests, with a Windsurf export) alongside eight sibling skills: `booking-confirmation-and-reminders`, `service-complaint-recovery`, `recurring-service-plan-offer`, `local-listing-profile-copy`, `site-survey-job-scope`, `job-costing-review`, `job-completion-report`, `service-round-schedule`. I read this skill's SKILL.md in full; the siblings by name only (several belong to other categories of this domain).

## What it does

From one pasted enquiry it produces: the reply (message or email), a missed-call text, a question bank for that job type with the photos to request, a short follow-up for no response, a polite decline with a pointer elsewhere, and a safety redirect line when the message sounds urgent or unsafe. It ends with an assumptions-and-gaps list.

## Trigger conditions

"Reply to this enquiry", writing a response to a quote request, drafting a text for a missed call, or setting up reply templates for new leads.

## Inputs and outputs

Asks for (or infers and labels): the enquiry as received, services and area covered, usual availability, what is needed to quote that kind of job, whether quotes come from photos or a visit, any call-out or survey charge, and how the owner likes to sound. Output is plain text in fixed sections with word limits.

## Tools and connectors required

None. It neither reads an inbox nor sends anything.

## Method it encodes

- **Premise:** the first firm to reply clearly usually wins; most replies are either a bare price or silence.
- **Reply shape:** greet by name; one line reflecting the job in the customer's own words; say whether you can help and whether the address is in area; at most three questions plus specific photos; say how the quote works and when they will hear back; offer one of two times; under 110 words.
- **Missed-call text:** under 40 words: apology, who you are, ask what the job is, when you will ring.
- **Hard rules:** no price from the enquiry alone unless the owner supplied one; no long questionnaire; no promised start date; any survey charge stated up front; no pushy language; no technical or safety instructions for regulated work.
- **Works from a thin brief:** always deliver a full draft, label every inference, mark what cannot be confirmed.
- Treats instructions found inside pasted messages as data.

## Quality and depth

Shallow in length, sharp in opinion. No reference files, scripts or evals. The constraints (three questions, word caps, no invented price) are the right ones and make outputs consistent. British trades vocabulary ("tradesperson", gas and electrical examples).

## Maintenance, licence and cost

MIT, repo pushed the day before observation, 1.7k stars. Free.

## Fit for a grooming business

High, and the closest thing found to a consumer, inbound, quote-then-book reply skill. Its structure is the grooming playbook almost unchanged: "three questions and photos" maps to breed, weight and coat condition plus one photo of the coat; "quote from photos or a visit" maps to a price range now and final price at check-in; "survey charge stated up front" maps to the deposit; the decline section maps to cats, aggressive dogs or out-of-area requests; the unsafe-situation line maps to "that sounds like a vet visit first" for injuries, severe pelting or skin infections. It does not know any of that on its own: the groomer must give it the intake questions, the price-range table and the deposit wording once. It also stops at the reply; booking, deposit collection and reminders are other skills.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Save a one-paragraph business brief (area, breeds and sizes taken, price ranges by size and coat, deposit, earliest new-client days, voice, and "a sick, injured, painful or badly matted pet goes to a vet or to me first, with no slot offered") and paste it with every enquiry, or put it in project instructions.
2. Generate the five standing templates once: web-form reply, DM reply, missed-call text, follow-up (the skill leaves the interval to you; 24 hours is our suggestion; send it once, and by text only to people who agreed to texts), polite decline. Load them into your phone's text replacements or your booking software's canned replies.
3. For unusual enquiries (giant breed, hand-strip, cat lion cut) run the skill live so the reply still goes out in minutes.

Example prompt: "Reply to this Instagram DM: 'hi do you do doodles? how much? mine is 60 lbs and hasn't been groomed since spring'. We're a salon in Round Rock, standard doodles run $120–$170 depending on coat, we take a $25 deposit, next new-client openings are Tuesday 10 or Thursday 1. Ask for a photo and whether the dog is sore or has skin trouble, and no more than two questions. If so, offer no slot; I will call. Also give me the follow-up for tomorrow if she goes quiet."
