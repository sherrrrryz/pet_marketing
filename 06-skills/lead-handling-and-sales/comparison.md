---
title: Lead handling and sales skills — comparison
domain: skills
type: lead-handling-and-sales
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, ../_taxonomy.md, ../../05-lead-conversion/_taxonomy.md, ../../05-lead-conversion/general/speed-to-lead/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md, ../../04-ai/no-code-workflows/missed-call-text-back.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Lead handling and sales skills — comparison

Everything in this folder, in three groups: **(A) B2B sales and outbound**, **(B) inbound conversation agents (voice and chat)**, **(C) script, reply and enablement skills**. Fit scores are for a grooming business, 1–5. Facts are as observed on 2026-12-24; "listing-only" means the skill text itself was not readable.

## Side by side

### A. B2B sales and outbound

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [Sales plugin rep skills](cluster--anthropic-sales-plugin-rep-skills.md) (lead-triage, route-lead, call-prep, draft-outreach, pipeline-review …) | Anthropic | Claude plugin | Cowork, Claude Code | A rep's deals, accounts, pipeline | Deep | High on provenance and approvals, low on sales technique | CRM, mail, calendar, recorder (uploads work) | Artifacts, drafts, CRM writes | 2 | Free |
| [HubSpot Sales](hubspot--hubspot-sales.md) | HubSpot | Claude plugin | Claude Code, Cowork | Rep's day inside HubSpot | Medium | Medium | HubSpot (mandatory) | HubSpot records, drafts, brief | 2 | Free + HubSpot |
| [lead-triage / call-list](anthropic-small-business--lead-triage.md) | Anthropic (small-business) | Claude skill | Cowork, Claude Code | Rank CRM leads, block call time | Medium | High (refuses fake rankings) | HubSpot or CSV | Ranked list, HTML board, drafts | 2 | Free |
| [revops](coreyhaines31--revops.md) | Corey Haines | Skill pack | Any skills-compatible agent | Lifecycle, scoring, routing, SLAs | Deep | High | None | Design documents | 2 | Free |
| [prospecting + cold-email](cluster--coreyhaines31-prospecting-and-cold-email.md) | Corey Haines | Skill pack | Any | List building and cold outbound | Deep | Very high | None (data and sending tools in practice) | Lead sheet, email sequences | 2 | Free |
| [grow-pipeline, lead-finder, outreach-composer](cluster--anthropic-small-business-pipeline.md) | Anthropic (small-business) | Claude skills | Cowork, Claude Code, Claude chat | Find look-alike companies and write to them | Deep | Very high (profile from real customers, no invented contacts) | None; Apollo or Clay, HubSpot, mail optional | XLSX list, message sequences, CRM records | 2 | Free; enrichment credits |
| [B2B data plugins](cluster--b2b-prospecting-data-plugins.md) (Apollo, Clay, Lusha, ZoomInfo, Hunter, Leadfeeder, Vibe Prospecting) | Vendors | Claude plugins | Claude Code, Cowork | Find and enrich business contacts | Medium–deep | Medium (credit discipline) | Paid vendor account | Contact tables, list saves | 1 | Free + subscription |
| [proposal-builder](anthropic-small-business--proposal-builder.md) | Anthropic (small-business) | Claude skill | Cowork, Claude Code | Priced proposals and estimates | Deep | High (price from history) | None; ledger optional | DOCX / PDF, deposit invoice | 2 | Free |

### B. Inbound conversation agents (voice and chat)

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [Synthflow plugin](synthflow--synthflow-plugin.md) | Synthflow | Claude plugin + MCP | Claude Code, Cowork, claude.ai | Operate and maintain a voice agent | Deep | High (prompt structure, safe publish) | Synthflow account | Call audits, prompt findings, live changes | 3 | Free + Synthflow |
| [Vapi skills + MCP](vapi--vapi-skills.md) | Vapi | Skill pack + MCP | Claude, Cursor, Codex, ChatGPT | Build, prompt and test phone agents | Deep | High (capability grounding) | Vapi account for live use | Prompts, API resources, simulations | 3 | Free + per-minute |
| [Twilio developer kit](twilio--twilio-developer-kit.md) | Twilio | Skill pack + docs MCP | Claude Code, Cursor, Codex | Telephony and messaging architecture | Deep | High on architecture, none on conversation | Twilio, hosting, a developer | Plans and code | 2 | Free + usage |
| [Retell MCP / ElevenLabs agents](cluster--retell-and-elevenlabs-voice-agent-servers.md) | Retell AI; ElevenLabs | MCP server; skill | Any MCP client | Administer a voice-agent account | Shallow (Retell) / deep reference (ElevenLabs) | Low | Vendor account | API actions, code | 2 | Free + usage |
| [Salon receptionist designer](kissmyskills--ai-receptionist-hair-beauty-salons.md) | KissMySkills | Paid skill file | Claude, ChatGPT, others | Design and test a salon receptionist prompt | Unknown (listing-only) | Appears high | None | System prompt, FAQ, test scripts | 3 | $9 |
| [Community receptionist skills](cluster--community-receptionist-skills.md) | Three small authors | Skill packs; one vendor connector | Claude Code and others | Receptionist rules and procedures | Shallow–medium | High on safety | None (SkipCalls needs account) | Spoken replies, summaries, rules | 3 | Free |
| [n8n / Zapier templates](cluster--automation-templates-missed-call-and-dm-booking.md) | Community creators | Agent templates | n8n, Zapier | Missed-call text-back, DM reply, chat booking | Shallow–medium (one careful) | Low–medium | Twilio, LLM key, Sheets, Meta app | Live SMS / DM replies, sheet rows, calendar events | 3 | Free–$19 + usage |
| [Lindy AI Receptionist](lindy--ai-receptionist.md) | Lindy | Hosted agent | Lindy | Answer, book, confirm, deposit invoice | Unknown (listing-only) | Unknown | Lindy account, calendar | Answered calls, bookings, invoices | 3 | Trial credit; price not shown |
| [ai-setter](othmantmoulik--ai-setter.md) | othmantmoulik | Claude plugin | Claude Code | Standard for DM / SMS setter bots | Deep | Very high | None to design; GoHighLevel / ManyChat to run | Business file, bot prompt, flows | 3 | Free |

### C. Script, reply and enablement skills

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output | Local fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [speed-to-lead](anthropic-small-business--speed-to-lead.md) | Anthropic (small-business) | Claude skill | Cowork, Claude Code | Sort and answer inbound email / form inquiries | Deep | Very high (never auto-sends) | None; mail, CRM, calendar optional | Drafts, hot-lead page, digest | 4 | Free |
| [speed-to-lead](boringmarketer--speed-to-lead.md) | Boring Marketing | Skill pack | Claude Code, others | Call-log audit and text-back setup | Deep | Very high | Call-log CSV, Python | Scorecard, never-reached list, templates | 4 | Free |
| [service-enquiry-reply](mohitagw15856--service-enquiry-reply.md) | mohitagw15856 | Claude skill | Claude, Cursor | First reply, missed-call text, follow-up | Shallow | Very high (word caps, three questions) | None | Paste-ready messages | 4 | Free |
| [handle-objection](anthropic-sales--handle-objection.md) | Anthropic (sales) | Claude skill | Cowork, Claude Code | One live objection | Medium | High | None; CRM optional | Talk track, proof, don't list | 3 | Free |
| [sales-enablement](coreyhaines31--sales-enablement.md) | Corey Haines | Skill pack | Any | Objection docs, talk tracks, collateral | Deep | High | None | Tables, scripts, documents | 3 | Free |
| [Sales-Skills](louisblythe--sales-skills.md) | louisblythe / Apparate | Skill pack | Any | 122 sales and sales-bot skills | Medium, broad | Medium | None | Frameworks, drills | 2 | Free |
| [customer-support + ticket-deflector](cluster--anthropic-customer-support-and-inbox.md) | Anthropic | Claude plugin / skills | Cowork, Claude Code | Triage and answer customer messages | Deep | Medium–high | None; payments optional | Triage block, reply drafts, FAQ | 3 | Free |

## How they actually differ

**Who the customer is assumed to be.** Group A assumes a company buying through a committee. Its scoring models use industry and headcount, its data sources index employees, and its outputs are briefs and pipelines. Only one line in the whole group acknowledges households: Anthropic's sales `lead-triage` marks firmographic rows "n/a" for consumer leads. Group B assumes nothing about the customer because it contains almost no conversation content: these are tools for running an agent whose script you bring. Group C is where a consumer shows up, and only in three skills: Anthropic's small-business `speed-to-lead`, Boring Marketing's `speed-to-lead`, and `service-enquiry-reply`.

**Outbound for an owner.** `lead-finder` and `outreach-composer` cover the same ground as Corey Haines' prospecting and cold-email pair, but build the target profile from the owner's best and worst customers, work without a data vendor, and hold every batch for approval. Their warm-introduction sequence, sent after the referrer agrees, is the part a groomer can use with vets and daycares. Neither contains consent or cold-email law guidance, and neither is for messaging pet owners.

**Acts versus drafts.** Everything from Anthropic drafts and waits for approval, except urgent-lead alerts to a team channel you approved in advance; `speed-to-lead` states that there is no auto-send mode. That is safe and it means the owner remains the bottleneck at 11 am with a dog on the table. The only things that reply on their own are the voice agents, the n8n / Zapier templates and Lindy. The skills that *make those safe* are a different set again (Synthflow's `prompt-review`, `regression-test` and `safe-agent-change`; Vapi's prompt builder and simulations; the community receptionist rules).

**Diagnose versus respond.** The two skills named `speed-to-lead` do different jobs. Boring Marketing's measures the leak from the phone log and sets up text-back; Anthropic's answers the email and form inquiries. They are complements, not duplicates. `service-enquiry-reply` overlaps Anthropic's reply step but is channel-agnostic and far shorter, and it adds the missed-call text and the follow-up.

**Channels.** Phone: Boring Marketing (audit), voice vendors (live). SMS: n8n 22664 and 15103, `ai-setter`, Twilio skills. Instagram / Facebook / WhatsApp DM: n8n 20386 and `ai-setter` only. Email and web forms: Anthropic `speed-to-lead`. Google Business Profile messages: mentioned by Boring Marketing as something to time by hand, along with Yelp, Angi, Thumbtack and Facebook leads; no skill handles them. No single item covers all channels.

**Depth and opinion.** Deepest and most opinionated: Anthropic `speed-to-lead`, Boring Marketing `speed-to-lead`, Corey Haines' four skills, Synthflow's skills, Vapi's prompt builder, `ai-setter`. Thin but sharp: `service-enquiry-reply`. Broad and generic: Sales-Skills. Thin wrappers: Retell's three-tool MCP server, the Zapier template.

**Objection handling, three ways.** Anthropic `handle-objection` grounds one answer in your CRM evidence and has no objection bank. `sales-enablement` builds the reusable bank and a one-screen table. Sales-Skills `objection-handling` teaches LAER and drills. For a front desk, build with the second, practice with the third, and use the first for the odd hard case.

**Near-duplicates and forks.** Sales-Skills describes itself as an adaptation of Corey Haines' pack. `sickn33/agentic-awesome-skills` mirrors Boring Marketing's skill under the name `boring-marketing-speed-to-lead`. HubSpot Sales, the Anthropic sales plugin and ZoomInfo's plugin each ship their own call-prep, follow-up and daily-brief skills doing the same thing against different data. The seven B2B data plugins are interchangeable for a groomer (all fit 1). Anthropic has two different skills called `lead-triage` (sales plugin and small-business plugin) with different scoring models. The three community receptionist repos independently arrive at the same rules (disclose AI, approved facts only, read-back before booking).

**Quoting.** Only two items touch price logic. `proposal-builder` prices from comparable past jobs and shows the arithmetic, for project work. The salon receptionist listing mentions pricing by stylist level. Nothing encodes a range built from breed, weight and coat condition with final price at check-in.

**Deposits.** `proposal-builder` triggers a deposit invoice on acceptance; Lindy's page describes an evening deposit-invoice sweep; the salon listing says deposit rules are read back at booking. Nothing collects a card or deposit as a step in the booking conversation.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Find out how many leads you are losing | [Boring Marketing speed-to-lead](boringmarketer--speed-to-lead.md) | Anthropic speed-to-lead digest | Starts from the call log and outputs the list of callers never reached |
| Text back a missed call | Built-in phone or grooming-software auto-reply, worded with [service-enquiry-reply](mohitagw15856--service-enquiry-reply.md) | [n8n 22664](cluster--automation-templates-missed-call-and-dm-booking.md) | Free and immediate; the template only pays off if you need after-hours FAQ answers |
| Answer web-form and email inquiries fast | [Anthropic speed-to-lead](anthropic-small-business--speed-to-lead.md) | service-enquiry-reply | Reads the inbox, sorts, drafts with real slots, logs |
| Answer a text or DM correctly | [service-enquiry-reply](mohitagw15856--service-enquiry-reply.md) | Anthropic speed-to-lead with pasted text | Three-question cap, photo request, no invented price |
| Answer the phone when you cannot | A hosted voice agent, maintained with [Synthflow's plugin](synthflow--synthflow-plugin.md) | [Vapi](vapi--vapi-skills.md) (if you have a developer); [Lindy](lindy--ai-receptionist.md) (Google Calendar shops) | Synthflow's skills cover review, safe change and testing without code |
| Write the receptionist's prompt and rules | [Vapi prompt builder](vapi--vapi-skills.md) plus the [community receptionist rules](cluster--community-receptionist-skills.md) | [Salon receptionist designer](kissmyskills--ai-receptionist-hair-beauty-salons.md) | Free, readable, and explicit about what a voice channel cannot do |
| Quote correctly | None fits; derive a range table from your own tickets with [proposal-builder's method](anthropic-small-business--proposal-builder.md) | — | No skill knows breed, size and coat pricing |
| Handle objections | [sales-enablement](coreyhaines31--sales-enablement.md) to build the sheet | [handle-objection](anthropic-sales--handle-objection.md) for one hard case; [Sales-Skills](louisblythe--sales-skills.md) for drills | Table format suits a front desk |
| Decline a bad-fit lead politely | Anthropic speed-to-lead (out-of-scope bucket) | service-enquiry-reply ("if it is not for you") | Both draft a refer-on reply |
| Chase quotes that did not book | [lead-triage / call-list](anthropic-small-business--lead-triage.md) | Boring Marketing's quote cadence (get text consent first) | Daily top-five with talking points and a calendar block. Without HubSpot use `lead-triage`, and tell it to put new leads first: its scoring favors leads 7 to 21 days old |
| Take a deposit | None | Lindy (invoice sweep, unverified) | Gap |
| Book into grooming software | None | — | Gap; all book into Google Calendar, Calendly, Cal.com or GoHighLevel |
| Route leads across locations | Sales plugin [route-lead](cluster--anthropic-sales-plugin-rep-skills.md) | [revops](coreyhaines31--revops.md) for the rules | Deterministic routing card a human accepts |
| Reply to a complaint | [draft-response / ticket-deflector](cluster--anthropic-customer-support-and-inbox.md) | — | Bad-news patterns and refund-decision examples |
| Find referral partners | [prospecting (Local SMB branch)](cluster--coreyhaines31-prospecting-and-cold-email.md) | [lead-finder](cluster--anthropic-small-business-pipeline.md) | The only sensible use of the outbound group; lead-finder suits owners who can name two or three partners already sending clients |
| Write to a referral partner | [outreach-composer](cluster--anthropic-small-business-pipeline.md) | cold-email (Corey Haines) | Warm-introduction sequence in the owner's own voice, drafts only |

## What is missing

1. **No grooming lead-response skill.** Nothing takes a grooming inquiry and produces a correct reply: the minimum intake (species, breed, weight, coat condition, last groom, behavior, vaccines), a price *range* from the shop's own table, the matting and final-price-at-check-in disclosure, and two real slots.
2. **No quote engine for breed × size × coat.** No skill builds or applies a price-range table, and none supports photo-based quoting from an owner's picture sent by text or DM.
3. **No deposit step.** No skill or template sends a deposit or card-on-file link inside the booking conversation and confirms payment before holding the slot.
4. **No official connector to grooming software.** Every booking action targets Google Calendar, Calendly, Cal.com or GoHighLevel. Nothing reads availability from or writes appointments to MoeGo, Gingr, DaySmart Pet, Pawfinity or similar (one unofficial, browser-based route exists since November 2026: [Cotlet](../pet-specific/cotlet--grooming-software-browser-mcp.md)).
5. **No unified inbound inbox skill.** Phone, SMS, Instagram / Facebook DM, Google Business Profile messages and web forms are each handled by a different item or by none. GBP messages and Yelp requests are only timed by hand (Boring Marketing); no skill answers them.
6. **No consumer objection library.** Objection content is B2B (budget, authority, status quo). Nothing covers "the other groomer is cheaper", "why a deposit?", "three weeks is too long", "he was hurt last time", or "can you just shave him?" with pet-owner psychology.
7. **No bad-fit screening for pets.** Nothing encodes how to screen and decline aggressive dogs, severe pelting, out-of-scope breeds or species, with a vet-first redirect and review-risk awareness.
8. **No draft-to-send middle ground.** Anthropic's skills never send; templates send everything. No skill implements "auto-send the safe first acknowledgment within five minutes, hold anything with a price for approval".
9. **No vertical receptionist prompt for grooming.** The paid kit covers hair salons, dental, auto, law, home services, real estate and restaurants, not pet services; free receptionist rule sets have no trade content.
10. **No first-visit-to-rebook handoff.** Lead skills stop at "booked"; none checks that the lead showed, or prompts the standing-appointment offer at checkout.
11. **No consumer-texting compliance check inside the lead skills.** TCPA consent, 10DLC and Meta's 24-hour messaging window appear in Twilio's developer skill, Boring Marketing's notes and `ai-setter`, but no reply skill verifies them before a follow-up is sent. Anthropic's `outreach-composer` honors removal requests but says nothing about consent.
12. **No call-scoring skill for human front desks.** Synthflow reviews AI calls; nothing scores a recorded human call against a grooming call rubric.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

Before installing any skill, plugin or template here, have someone who reads code check its instructions and scripts, and keep that exact version. Whatever answers your leads must send sick, injured or painful pets to a vet or to you, never to a booking.

1. **This week, free:** audit the call log, turn on missed-call text-back once your number is registered, and generate five standing reply templates (form, DM, missed call, 24-hour follow-up, decline) with a reply skill and your own price ranges. Send follow-up texts only to people who agreed to them, with an opt-out line, and stop at a no.
2. **This month:** write the one-page business sheet (intake, ranges, deposit, area, declines) and the one-screen objection table; practice the table weekly.
3. **If inquiries arrive by email and web form:** schedule Anthropic `speed-to-lead` twice a day and approve drafts from your phone between dogs.
4. **If more than a handful of calls a week still go unanswered:** trial a hosted voice agent on after-hours and overflow calls only, with callers told it is an AI and that calls are recorded, a range-only price rule and a human handoff, and review its calls weekly.
5. **Do not pay for** B2B prospecting data, a sales-CRM plugin, or a custom Twilio build unless you run multiple locations or sell to businesses.
6. **Worked example (illustrative arithmetic, unsourced estimate):** if an audit finds 6 callers a week never reached, a text-back recovers a third of them, and a new recurring client is worth $600 in the first year, that is 2 clients × 52 weeks × $600 ≈ $62,000 of first-year sales. That is the most it could be, not profit: groomer pay and supplies come out of it, you need about two open new-client slots a week, and some callers would have rung back. A cautious case is a quarter of it. Replace each number with your own from the audit and from `../../05-lead-conversion/_taxonomy.md` (`groomer-dollar-math`).
