---
title: Community receptionist skills — tradie-receptionist, ai-receptionist-skills, skipcalls-receptionist
domain: skills
type: lead-handling-and-sales
angle: cluster--community-receptionist-skills
skill_name: tradie-receptionist; ai-receptionist-skills (12 policy skills); skipcalls-receptionist
publisher: dazzadify; nguyenbui1105; cail-io (SkipCalls)
source_url: https://github.com/nguyenbui1105/ai-receptionist-skills
kind: skill-pack
runs_on: [claude-code, codex, cursor, any-mcp-client]
requires: [none for the first two (procedures only); SkipCalls account and its MCP server for the third]
licence: not stated (tradie-receptionist); MIT (ai-receptionist-skills, skipcalls-agent-skill)
cost: free; SkipCalls is a paid service (pricing not checked)
maintenance: "dazzadify/tradie-receptionist-skill 0 stars, last push 2026-12-05; nguyenbui1105/ai-receptionist-skills 1 star, last push 2026-11-17; cail-io/skipcalls-agent-skill 0 stars, last push 2026-12-19 (observed 2026-12-24)"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, kissmyskills--ai-receptionist-hair-beauty-salons.md, synthflow--synthflow-plugin.md, vapi--vapi-skills.md, ../../05-lead-conversion/general/phone-call-handling/_overview.md, ../../05-lead-conversion/general/calling-texting-compliance/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Community receptionist skills

## What it is

Three small, recent, almost unstarred GitHub projects that package *receptionist behavior* as skills. They are clustered because each is a single author's attempt at the same thing and none has community validation. They matter because they are the only free, readable examples found of inbound-call procedure written as agent skills.

- **tradie-receptionist** ([repo](https://github.com/dazzadify/tradie-receptionist-skill)): one skill plus three references (business information template, reception procedures, acceptance scenarios). Australian trades. SKILL.md read in full (about 4.5k characters); references by name.
- **ai-receptionist-skills** ([repo](https://github.com/nguyenbui1105/ai-receptionist-skills)): a catalog of twelve short "portable policy documents" for a voice receptionist. Catalog README and the `appointment-scheduling` skill read.
- **skipcalls-receptionist** ([repo](https://github.com/cail-io/skipcalls-agent-skill), also listed on skills.sh): a vendor skill for operating SkipCalls' hosted AI phone receptionist through its MCP server at `be.skipcalls.com/mcp`. Frontmatter and section headings read (about 11k characters).

## What it does

- *tradie-receptionist:* intake, urgency screening, spoken replies, complaints, call summaries and scheduling handoffs to a human coordinator, using only confirmed business facts.
- *ai-receptionist-skills:* one skill each for AI identity disclosure, intake routing, grounded business answers, appointment scheduling, customer and asset capture, human handoff, confirmations, follow-up texts, compliance and privacy, conversation quality, voice cloning consent, and the real-time voice runtime.
- *skipcalls-receptionist:* configure greeting, tasks, calendars, transfers, SMS behavior and business-profile Q&A; pull inbound calls and transcripts; manage caller follow-up; schedule a one-time outbound call.

## Trigger conditions

Reception work on supplied transcripts, simulated enquiries or authorized live handling (tradie); each policy skill names its own trigger, such as every incoming call for identity disclosure or a booking request for scheduling; any mention of SkipCalls, an AI receptionist, missed or inbound calls or transcripts (SkipCalls).

## Inputs and outputs

Inputs: approved business facts and a caller's words. Outputs: spoken-style replies, structured call summaries, handoff notes, and (SkipCalls) real configuration changes and call lists.

## Tools and connectors required

The first two explicitly supply procedure, not telephony: no phone connectivity, no permission to call, message, record or book. SkipCalls needs its account and connector.

## Method it encodes

- **Truthful identity:** say you are an AI receptionist; never imply you are a human or a licensed professional.
- **Danger first:** screen for immediate danger before routine intake and never delay emergency advice to complete a record.
- **Approved facts only:** no prices, attendance times, refunds or booking confirmations without authority and current evidence; a request is not a commitment, and an unknown stays unknown.
- **Read-back and explicit yes** before committing a booking; offer only slots the calendar actually returned; never say "confirmed" without a successful booking result; use an idempotency key so a retry cannot double-book.
- **Minimal data:** never ask for passwords, one-time codes or card details; caller ID alone is not identity.
- **Log promises exactly,** with owner and due time, and never claim a handoff was received without delivery evidence.
- Acceptance scenarios exist for practice (tradie), and each policy skill states an acceptance test.

## Quality and depth

Thin in volume, careful in safety. The policy-document approach is sound and reusable. None contains trade content (questions to ask, how to price), and none has stars, reviews or evidence of production use beyond the authors' statements.

## Maintenance, licence and cost

All pushed in November or December 2026. Two are MIT; the tradie skill has no licence file, so reuse rights are unclear.

## Fit for a grooming business

Useful as a rulebook to put *around* a grooming receptionist, whatever tool runs it. The rules map cleanly: "danger first" becomes the injured or overheated pet call that must go to a vet or the owner's cell; "approved facts only" stops the agent inventing a doodle price; read-back and explicit yes fits booking a first appointment; "never ask for card details" means deposits go through a payment link, not the conversation. What a groomer still has to write is all the substance: intake fields, price ranges, policies, service area. Suitable for any business type that is configuring an AI receptionist; not a reason to adopt one.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Copy the rule list above into the "never" section of your AI receptionist's prompt before it takes a single call.
2. Borrow the acceptance-scenario idea: write ten test calls (new puppy, matted senior, cat, aggressive dog, price shopper, reschedule, complaint, emergency, wrong number, vendor) and pass all ten before going live.
3. Require a read-back of pet name, service, date, time and deposit amount on every booking; fewer wrong bookings means fewer no-shows.

Example prompt: "Act as my salon's receptionist under these rules: disclose you're an AI, send any injured or unwell pet to a vet or to me before anything else, use only the facts in my business sheet, never quote outside my price ranges, read back every booking and wait for a yes. I'll play ten callers; after each, tell me which rule was at risk."
