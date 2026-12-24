---
title: Email and SMS skills compared
domain: skills
type: email-and-sms
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, ../_taxonomy.md, ../../01-marketing/email-sms-marketing/_overview.md, ../../01-marketing/legal-compliance/_overview.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md, ../../03-pet-marketing/reminders-email-sms-winback/reminder-sequences.md, ../../04-ai/risks-and-compliance/tcpa-and-ai-calls-texts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Email and SMS skills compared

Everything below was observed on 2026-12-24. "Sends" means the package gives an agent a working path to deliver a message to a client; "drafts" means it produces text or a draft object that a person must send.

## 1. Side by side

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Local-business fit | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [email-sequence](anthropic-marketing--email-sequence.md) | Anthropic | Claude skill | Cowork, Claude Code | Email sequence design | medium | medium | none | Overview table, full drafts, flow diagram, tests, metrics | 3 | free |
| [emails](coreyhaines31--emails.md) | Corey Haines | skill pack | any Agent Skills client | Lifecycle email, price-change notices | deep | high | none | Sequence header, per-email blocks, metrics plan. Ignore its hint to ask only happy clients for reviews; ask everyone | 4 | free |
| [sms](coreyhaines31--sms.md) | Corey Haines | skill pack | any Agent Skills client | SMS/MMS/WhatsApp strategy and compliance | deep | high | none | Compliance check first, then strategy, sequences with character counts. Its quiet-hours default omits Texas and Sunday rules; its Canada section omits the 6-month limit after an inquiry | 4 | free |
| [email-sequence](alirezarezvani--email-sequence.md) | Alireza Rezvani | skill pack | Claude Code, Codex, Gemini CLI | Email sequence design plus scoring script | medium | medium | Python 3 (optional) | Per-email blocks plus 0–100 score | 3 | free |
| [email-marketing](kostja94--email-marketing.md) | kostja94 | skill pack | Cursor, Claude Code | Deliverability, consent, domain isolation | medium (dense) | very high | none | Audit report, observed vs proposed | 3 | free |
| [send-sms](indranilbanerjee--send-sms.md) | Indranil Banerjee | Claude plugin | Claude Code, Cowork | Gated SMS/WhatsApp send | deep | very high | Twilio or Brevo MCP, Python, brand profile | Send confirmation, compliance and delivery report | 3 | free (AGPL) |
| [send-email-campaign + email-sequence](indranilbanerjee--send-email-campaign.md) | Indranil Banerjee | Claude plugin | Claude Code, Cowork | Sequence design and gated email send | deep | very high | ESP MCP, Python | Campaign summary, test send, monitoring log | 3 | free (AGPL) |
| [OpenClaudia email skills](cluster--openclaudia-email-skills.md) | OpenClaudia | skill pack | Claude Code, Codex | Sequences, subject lines, newsletters | medium | medium | optional Resend API key | Templates, subject options, test plan | 3 | free |
| [klaviyo-analyst](thatrebeccarae--klaviyo-analyst.md) | Rebecca Rae Barton | skill pack | Claude Code, Cowork | Klaviyo account audit | deep | high | Klaviyo MCP | Four-phase audit, three-tier recommendations | 2 | free |
| [Klaviyo MCP](klaviyo--mcp-server.md) | Klaviyo | MCP server | Claude, ChatGPT, Cursor, Codex | Email (and Klaviyo SMS set-up) account actions | n/a (connector, 300+ tools) | none | Klaviyo account | API results | 3 | Klaviyo plan |
| [Mailchimp MCP](mailchimp--mcp-server.md) | Intuit Mailchimp | MCP server | Claude, ChatGPT, Gemini, Cursor | Email audiences, campaigns, reports | n/a (33 core tools) | none | Mailchimp account | API results | 4 | Mailchimp plan |
| [ActiveCampaign plugin](activecampaign--activecampaign-plugin.md) | ActiveCampaign | Claude plugin (skills + MCP) | Claude Code, Cowork, Codex, Cursor | Email, automation design, contacts, CRM | medium-deep | medium | ActiveCampaign account | Briefs, reports, drafts in the account | 4 | ActiveCampaign plan |
| [Brevo MCP](brevo--mcp-server.md) | Brevo | MCP server | Claude, ChatGPT, Cursor, Codex | Email, SMS and WhatsApp campaigns, contacts | n/a (27 modules) | none | Brevo account | API results | 3 | Brevo plan |
| [Resend plugin](resend--resend-skills.md) | Resend | Claude plugin (skills + MCP) | Claude Code, Cursor, Codex | Transactional email engineering, deliverability | deep | high | Resend account, code | Code, checklists | 2 | Resend plan |
| [Twilio developer kit](twilio--twilio-developer-kit.md) | Twilio | Claude plugin (skills + docs MCP) | Claude Code, Cursor, Codex | SMS/voice/email engineering and compliance | deep | high | Twilio account, code | Architecture advice, code | 2 | Twilio usage |
| [EZ Texting MCP](eztexting--mcp-server.md) | EZ Texting | MCP server | Claude, ChatGPT, Cursor | SMS/MMS sends, contacts, workflows | n/a (49 tools) | none | EZ Texting account | API results | 4 | From $25/month (500 credits) plus fees |
| [Customer.io, Loops, Constant Contact, HubSpot](cluster--esp-mcp-customerio-loops-constant-contact-hubspot.md) | vendors | MCP servers | Claude and other MCP clients | Email drafts and data | n/a | none | vendor account | API results | 1–4 | vendor plan |
| [n8n / Zapier reminder templates](cluster--n8n-zapier-appointment-reminder-templates.md) | community, Zapier | agent templates | n8n, Zapier | Reminders, no-show recovery, win-back texts | uneven: 20316 deep, 19004 small, 6491 an empty outline | low | Google Calendar, Twilio, Sheets | Running automation | 4 | free to $49 + usage |
| [Gmail connector](google--gmail-connector.md) | Google | MCP server | Claude | One-to-one mailbox | n/a (29 tools) | none | Google account | Drafts and sent mail | 3 | free |

### Who understands SMS compliance, and who can actually send

| Skill | Knows SMS compliance (TCPA, consent, STOP, quiet hours, 10DLC) | Knows email compliance (CAN-SPAM footer, unsubscribe, authentication) | Can send email | Can send SMS |
|---|---|---|---|---|
| Anthropic email-sequence | No | No | No, drafts | No |
| coreyhaines31 emails | No | No | No, drafts | No |
| coreyhaines31 sms | **Yes, in depth** (consent tiers, disclosure template, STOP/HELP wording, quiet hours, 10DLC, Canada's CASL); but one template trades a discount for a review, which Google bans | n/a | No | No, drafts and plans |
| alirezarezvani email-sequence | No | Spam-word lint only | No, drafts | No |
| kostja94 email-marketing | No | **Yes, in depth** | No, refuses live sends | No |
| digital-marketing-pro send-sms | **Yes, enforced as gates** before sending | n/a | No | **Yes**, through a Twilio or Brevo MCP the user supplies, after typed approval |
| digital-marketing-pro send-email-campaign | n/a | **Yes, enforced as gates** | **Yes**, through an ESP MCP, after typed approval and a test | No |
| OpenClaudia email skills | No | One paragraph in the send section | **Yes**, raw Resend API call, no gate | No |
| klaviyo-analyst | Mentions it; no procedure | Deliverability audit | No, read-only by design | No |
| Klaviyo MCP | No (platform enforces its own rules) | No | **Yes** (`send_campaign`, schedule) | Unverified for SMS campaigns |
| Mailchimp MCP | No | No | **Schedules** and test-sends; no send-now, automation, SMS or contact-edit tool in either catalog | No |
| ActiveCampaign plugin | No | Deliverability advice | **No**, drafts in the account; human sends | No |
| Brevo MCP | No | No | Creates and manages; sending not explicit | **Yes per docs** (SMS campaign module); directory connector may be draft-only (unverified) |
| Resend plugin | No | **Yes, in depth** | **Yes** (transactional API and MCP) | No |
| Twilio developer kit | **Yes, in depth** (onboarding and traffic rules) | CAN-SPAM summary | Through code only (SendGrid / Twilio Email) | Through code only; **the official MCP is docs-only and cannot send** |
| EZ Texting MCP | No checks at the connector; platform rules apply | n/a | No | **Yes**, immediately or scheduled |
| Customer.io / Loops / Constant Contact / HubSpot | No | No | Customer.io with live scope; Loops transactional; Constant Contact and HubSpot drafts | No |
| n8n / Zapier templates | Only 20316: per-channel opt-out, STOP replies and sending hours; no consent record | No | Yes (Gmail leg) | **Yes** (Twilio node), unattended |
| Gmail connector | n/a | No | **Yes**, one-to-one | No |

## How they actually differ

**Brains versus hands.** The category splits cleanly into packages that know what to say and when (the drafting and strategy skills) and packages that can press the button (connectors and templates). Almost nothing does both. The two exceptions are the `digital-marketing-pro` send commands, which wrap a send in compliance gates but ship no connector of their own, and the ActiveCampaign plugin, which bundles vendor skills with vendor tools and then deliberately stops at a draft. OpenClaudia's `email-sequence` also does both, in the least careful way: a raw API call with no approval, consent or suppression step.

**The compliance knowledge sits in three places.** For text messages: `coreyhaines31/sms` (marketer's view), Twilio's `twilio-compliance-onboarding` and `twilio-compliance-traffic` (engineer's view), and `digital-marketing-pro/send-sms` (as executable gates with a dated rules file). For email: `kostja94/email-marketing`, Resend's `email-best-practices`, and the `digital-marketing-pro` email skills. The two most widely installed email drafting skills, Anthropic's and Corey Haines's, contain no legal or deliverability content at all; they assume another skill or the ESP handles it.

**The hands do not check anything.** No connector verified here checks consent, quiet hours or content before sending. Klaviyo, Mailchimp, Customer.io and ActiveCampaign add confirmation prompts or permission scopes; EZ Texting and Brevo rely on the platform and the AI client's approval prompt. An agent that pairs a send-capable connector with a drafting skill that has no compliance content can send a non-compliant promotional text in one turn.

**Sending capability varies more than the marketing suggests.** Ranked by how far an agent can get unaided: EZ Texting (sends texts now), Klaviyo (sends and schedules email), Customer.io (sends with an explicit live scope), Mailchimp (schedules, tests), Brevo (SMS campaigns per docs; email unclear), Loops (transactional only), then draft-only: ActiveCampaign, HubSpot, and probably Constant Contact. Twilio, the name most people associate with programmatic texting, ships an official MCP that only searches documentation.

**Near-duplicates.** `alirezarezvani/email-sequence` matches an earlier `coreyhaines31/emails` almost line for line and adds only a scoring script; choose one. Anthropic's `email-sequence` and `digital-marketing-pro/email-sequence` share the same shape (types, 2–3 subject options, preview text of 40–90 characters, branching, benchmarks) and the latter's connector file reuses Anthropic's `~~email marketing` placeholder scheme. OpenClaudia's sequence templates overlap all of them. Five skills in this folder will produce an essentially similar welcome series.

**Generic versus local.** Every drafting skill is written for SaaS or e-commerce: trials, carts, upgrades, shipping. None knows that the trigger is an appointment, that the interval depends on coat type, that the "product" is a recurring visit, or that the reader is a pet owner. The only appointment-native items are the n8n templates and one skill inside Twilio's kit that names appointment reminders as a use case.

**Output format.** Anthropic's skill gives the most presentable deliverable (table plus diagram). Corey Haines's gives the most disciplined copy. `kostja94` gives an audit, not copy. The `digital-marketing-pro` commands give an audit trail. Connectors give data.

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Write a new-client welcome email series | coreyhaines31 `emails` | Anthropic `email-sequence` | Strictest about real proof and one job per email; Anthropic's is already installed and gives a cleaner build sheet |
| Announce a price increase | coreyhaines31 `emails` (price-change reference) | Gmail connector for one-to-one notes to top clients | Only skill with a dedicated heads-up / reminder / effective structure and grandfathering branches |
| Write a lapsed-client win-back (email + text) | coreyhaines31 `emails` + `sms` together | Anthropic `email-sequence` for the email half | The pair covers both channels and the SMS half starts with a consent check |
| Decide whether a text is allowed, and what must be in place first | coreyhaines31 `sms` | Twilio `twilio-compliance-traffic` / `-onboarding` | Marketer-readable; Twilio's is more exact on registration timelines |
| Actually send a promotional text to clients who opted in | EZ Texting MCP under the `sms` skill | Brevo MCP with `digital-marketing-pro/send-sms` | EZ Texting is the verified send path; the DMP gate is the most careful but heavy |
| Actually send or schedule the monthly email | Mailchimp MCP (schedule + test) | Klaviyo MCP | Mailchimp is the tool small salons already have and its permission tiers are the safest |
| Draft inside the ESP but keep a human on the send button | ActiveCampaign plugin | Constant Contact or HubSpot connector | Designed for exactly that hand-off |
| Appointment reminders and no-show rebooking texts without grooming software | n8n template 20316 ($49) | n8n 19004 (free, no-show texts only) | 20316 handles opt-out, sending hours and an interval per service; add a consent column |
| Fix "my emails go to spam" | kostja94 `email-marketing` | Resend `email-best-practices`; ActiveCampaign deliverability-advisor if on that platform | Clear checklist with thresholds and primary sources |
| Audit what the email program is missing | klaviyo-analyst (if on Klaviyo) | ActiveCampaign `/automation-audit` | Only audit skills tied to live account data |
| Reply to enquiries and send individual rebook nudges | Gmail connector (draft mode) | — | One-to-one mail from the owner's own address |
| Build a grooming growth agent's messaging layer | Twilio developer kit + Resend plugin as engineering reference | digital-marketing-pro send gates as the pattern | First-party infrastructure knowledge plus a tested approval pattern |

## What is missing

1. **No skill is triggered by appointments.** Nothing models the grooming message set: booking confirmation, 48/24-hour reminder with reply-to-confirm, ready-for-pickup, post-visit care note and review ask, rebook nudge at the dog's own interval, overdue, lapsed. The SMS templates that exist are cart, shipping and replenishment.
2. **No official connector to grooming software.** None of the skills, connectors or templates read for this category reads from grooming software (for the one unofficial route, see [Cotlet](../pet-specific/cotlet--grooming-software-browser-mcp.md)), so "clients overdue by breed interval" cannot be pulled by an agent; every send path here depends on a manual export into an ESP or texting tool. (The pet-specific category owns the definitive check.)
3. **No lightweight consent-aware send gate for a small business.** The only gate is inside an AGPL agency plugin that needs Python, brand profiles and approval records. Nothing simple says: this message is promotional, these 37 recipients lack written consent, it is 9:40pm in their time zone, hold until 9am.
4. **No skill that classifies a groomer's message as transactional or marketing.** A reminder that also says "add a teeth-brushing for $10" changes category. The knowledge exists in pieces across the SMS skills but no skill applies it to a draft.
5. **No SMS copy skill for service businesses.** Character-count discipline exists; pet-owner voice, pet-name personalization, two-way reply handling ("C to confirm") and waitlist backfill wording do not.
6. **Twilio has no official send-capable MCP.** The official server is documentation-only; the API-exposing one is an alpha last pushed in February 2026. Textmagic, SimpleTexting, Postscript and Attentive had no first-party server we could open and read.
7. **Email drafting skills omit the footer.** None of the three main drafting skills adds or checks a postal address, unsubscribe line or sender identity.
8. **No price-increase text or in-salon script companion.** The price-change sequence is email-only and subscription-framed.
9. **No measurement tied to bookings.** Benchmarks are opens and clicks, mostly unsourced; nothing reports "appointments booked within 7 days of this message" or revenue recovered from no-shows.
10. **No state-level awareness.** The SMS skills name a few stricter states for quiet hours; none adapts to the salon's state or flags when local verification is needed.

## How a groomer makes money with this

1. **Start with two free brains.** First have someone who reads code check the instructions and any scripts, and keep that exact version. Then add the `emails` and `sms` skills from coreyhaines31/marketingskills alongside the already-installed Anthropic `email-sequence`. Use them to write three assets once: a new-client welcome series, a lapsed-client win-back in email and text, and the price-increase announcement.
2. **Run the SMS compliance check before any promotional text.** Confirm number registration and that the intake or booking form captures written marketing-text consent. Leave out anyone who replied STOP or unsubscribed, has an open complaint, or whose pet has died. Marketing email needs a mailing address and unsubscribe link, and consent in Canada. This is the step that keeps a cheap channel from becoming an expensive mistake; cross-check with `../../01-marketing/legal-compliance/_overview.md`.
3. **Connect the tool already in use, read-only first.** Mailchimp, Constant Contact or ActiveCampaign for email; EZ Texting or Brevo for texts. Ask what past sends produced before sending more.
4. **Keep a human on the send button** until three or four sends have gone out cleanly: schedule-with-test in Mailchimp, drafts in ActiveCampaign, an approval prompt on EZ Texting.
5. **Worked example (illustrative, unsourced estimate).** A salon with 600 active clients and an average ticket of $75 has, say, 90 clients more than eight weeks overdue. If a three-step win-back to those who opted in brings back 10 and half return to a regular six-week schedule, that is $750 in sales at once and roughly five clients × 8 visits × $75 = $3,000 in sales over the following year. This is not profit: subtract groomer pay, supplies and message costs, and some of these clients would have come back anyway.
6. **Automate the reminder and no-show legs last**, inside grooming software if it has them, otherwise with an n8n template plus added consent, do-not-contact and quiet-hour filters, tested on your own number first.
