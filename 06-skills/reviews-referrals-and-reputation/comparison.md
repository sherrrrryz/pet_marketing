---
title: Reviews, referrals and reputation skills — comparison
domain: skills
type: reviews-referrals-and-reputation
angle: comparison
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [_overview.md, ../_taxonomy.md, ../../01-marketing/reviews-reputation/_overview.md, ../../03-pet-marketing/referral-programs/_overview.md, ../../03-pet-marketing/reviews-and-reputation/_overview.md, ../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Reviews, referrals and reputation skills — comparison

Everything here was observed on 2026-12-24. "Depth" is about the instruction content; connectors have none by nature.

## Side by side

| Skill | Publisher | Kind | Runs on | Scope | Depth | Opinionatedness | Required tools | Output format | Local fit (1-5) | Cost |
|---|---|---|---|---|---|---|---|---|---|---|
| [review-reputation](anthropic-small-business--review-reputation.md) | Anthropic | Plugin skill | Cowork, Claude Code, Claude | Review themes, reply drafts, quiet-customer win-back | Deep | High | None for reviews; CRM, payments, storefront or an appointment export for churn | HTML report with drafts | 5 | Free |
| [reviews](boringmarketer--reviews.md) | boringmarketer | Skill pack | Any SKILL.md agent | Map-pack review gap, replies, rival complaint mining, the ask | Deep | High | None | `review-plan.md` | 5 | Free |
| [review-management](garrettjsmith--review-management.md) | Garrett Smith | Skill pack | Any SKILL.md agent | Review strategy as a ranking lever | Medium to deep | High | Optional LocalSEOData (credits) | Strategy document | 4 | Free; data paid |
| [review-reply](ryze-ai--review-reply.md) | Ryze AI | Skill | Claude, any SKILL.md agent | Google reply queue and drafts | Deep, narrow | High | None; optional Ryze connector | Queue table and drafts | 4 | Free |
| [review-response](indranilbanerjee--review-response.md) | Indranil Banerjee | Plugin skill | Claude Code, Cowork, others | One reply, any platform | Medium | Medium | None | Reply package with variants and escalation flag | 4 | Free (AGPL) |
| [reputation-management](indranilbanerjee--reputation-management.md) | Indranil Banerjee | Plugin skill | Claude Code, Cowork, others | Reputation program, crisis, brand safety | Broad, medium | Medium | None | Plans and playbooks | 3 | Free (AGPL) |
| [referrals](coreyhaines31--referrals.md) | Corey Haines | Skill pack | Any SKILL.md agent | Referral and affiliate design; review program references | Medium (referral), deep (review rules) | Medium | None | Program design, drafts, ledger | 3 | Free |
| [referral-program](alirezarezvani--referral-program.md) | Alireza Rezvani | Skill pack | Claude Code, Codex, Gemini | Referral and affiliate design with ROI calculator | Medium | Medium | Python for calculator | Program spec, ROI table | 3 | Free |
| [referral-incentive-design](mbfinotti--referral-incentive-design.md) | Maya-Beth Finotti | Skill pack | Any SKILL.md agent | Reward structure only | Deep, narrow | Very high | None | One-page reward spec | 3 | Free |
| [testimonial-collector](brianrwagner--testimonial-collector.md) | Brian R. Wagner | Skill pack | Any SKILL.md agent | Testimonial asks and formatting | Medium | Medium | None | Scripts and formatted quotes | 2 | Free |
| [GBP MCP servers](cluster--google-business-profile-mcp-servers.md) | A1-x-Tech, waseemnasir2k26, Insightful Pipe, Sprites | MCP servers | Any MCP client | Read reviews, post replies, posts, metrics | None (tools) | Low, except write gates | Google profile access; API approval if self-hosted | Tool results | 4 | Free to about $30/month and up |
| [OpenGMB](synectus--opengmb.md) | Synectus | App with MCP server | Claude, ChatGPT, any MCP client | Reviews, replies, posts, profile edits, review requests, map grid | None (tools) | High: approval enforced by the server | Google sign-in (hosted) or Docker plus API approval | Approval queue, reports | 4 | $10/month hosted; free self-hosted |
| [Zapier MCP review tools](zapier--review-and-referral-mcp-tools.md) | Zapier | Hosted MCP | Any MCP client | Google reply; NiceJob enroll; Podium message; Birdeye records | None | None | Zapier plus each app | Tool results | 4 | 2 tasks per successful call (Free plan: about 50 calls a month); free until 2027-01-05 |
| [Birdeye MCP](birdeye--mcp-server.md) | Birdeye | Official MCP | Claude, ChatGPT | Read reviews, request conversion, surveys, listings | None | None | Birdeye subscription | Tool results | 2 | Paid subscription |
| [Review data readers](cluster--review-data-readers.md) | Yelp, HasData, Reputation, OpenClaudia, LocalSEOData | MCP servers and one skill | Any MCP client | Read ratings and review text | None to shallow | None | API key each | JSON | 2 | Free tiers, then per call |
| [n8n templates](cluster--n8n-google-review-automation-templates.md) | n8n creators | Workflow templates | n8n | Draft and post replies (19885, 18425); 20580 is an unfinished request-and-reply sketch | Shallow | Low | n8n, Google, OpenAI, Sheets, Twilio | Posted replies, sheet log | 3 | Free template; running costs |
| [Zapier and Make templates](cluster--zapier-make-review-reply-templates.md) | Zapier, Make | Workflow templates | Zapier, Make | Auto-reply to Google reviews | Shallow | None | Platform, Google, OpenAI | Posted reply | 3 | Platform plan |
| [Referral platform MCP](cluster--referral-platform-mcp-servers.md) | Friendbuy, ReferralCandy, Composio | MCP servers | Claude, ChatGPT, others | Referral program data; Referral Rock writes | None | None | Platform subscription | Tool results | 2 | Paid subscription |

## What can act, and what only drafts

This is the question that decides what a groomer can automate.

| Option | Reads own reviews | Drafts reply | **Posts reply to Google** | **Sends review request** | Human gate on writes |
|---|---|---|---|---|---|
| Anthropic review-reputation | Export, paste or web | Yes | No, unless a connector is added | No | Required, one at a time |
| boringmarketer reviews | Browser, paste | Yes | No ("drafts only") | No; writes the scripts | Not applicable |
| garrettjsmith review-management | LocalSEOData or paste | Templates | No | No | Not applicable |
| Ryze review-reply | Paste, CSV, or Ryze connector | Yes | Only through a verified reply tool, per reply, after exact-text confirmation | No; explains the rules | Required |
| digital-marketing-pro (both) | Paste | Yes | No | No | Not applicable |
| coreyhaines31 referrals | Paste | Yes | No | No; drafts invitation | States drafts must not become sends silently |
| A1-x-Tech GBP MCP | Yes | Via the model | **Yes** | No | None in the server; left to the AI client. Also has a raw API tool |
| waseemnasir2k26 GBP MCP | Yes | Template tool | **Yes** | No | Off by default; exact-text single-use token (a setting lets the model mint it) |
| Insightful Pipe GBP MCP | Yes | Via the model | **Yes** | No | Per-action switches and a read-only option; no per-reply approval described |
| Sprites GBP MCP | Yes | Via the model | **Yes** | No | Approval per write |
| OpenGMB | Yes | Yes | **Yes** | Yes (tracked links and QR codes; delivery method not checked) | Enforced: a person approves every reply, except 4 to 5 star ones if you switch auto-approval on |
| NeatListing | Yes | Via the model | **Yes** | No | Set in your AI app; none in the connector |
| Zapier MCP, Google | New and updated reviews | Via the model | **Yes** (`create_reply`) | No | None built in |
| Zapier MCP, NiceJob | Review trigger | No | No | **Yes, indirectly** (`enroll_contact` into the Get Reviews campaign) | None built in |
| Zapier MCP, Podium | Review trigger | No | No | Plain text message only | None built in |
| Birdeye MCP (official) | Yes | Via the model | No | No | Read-only |
| Reputation MCP (official) | Yes | Via the model | No | No | Read-only |
| Yelp, HasData, DataForSEO readers | Public data | Via the model | No | No | Read-only |
| n8n 20580 | Yes | Yes | No as shipped (placeholder address, approved rows would repeat) | Yes, Twilio SMS, but reads the whole sheet and always sends the reminder | Reply approval; no consent check or opt-out |
| n8n 19885 | Yes | Yes | **Yes**; 4 to 5 star "no complaint" replies post unattended | No | Slack approval for the rest |
| n8n 18425 | Yes | Yes | Only if switched on | No | Held by default |
| Zapier ChatGPT template | Yes | Yes | **Yes, every review, unattended** | No | None |

Not found anywhere: a way for an agent to post a reply on Yelp, Facebook or Nextdoor, and any skill or connector that sends a review request through grooming software.

## How they actually differ

**Two skills are built for local businesses; the rest are adapted.** boringmarketer's `reviews` and Anthropic's `review-reputation` both assume an owner-operated service business and a Google profile. They barely overlap: boringmarketer looks outward (pace against three map-pack rivals, rival complaint mining, the ask), Anthropic looks inward (themes across reviews, tickets and disputes, then lapsed customers). Used together they cover the category except for referrals.

**Reply skills differ in what they forbid.** Ryze is the strictest about facts: no "we fixed it" unless the fix is visible, no invented training or refunds, never ask for a rating change, and injury or safety reviews jump the queue. Anthropic is the strictest about process: under 60 words, one approval per reply, never blend platform averages. digital-marketing-pro's `review-response` produces the most output (variants, scores, tone analysis) with the softest rules, and is the only one that classifies escalation with a script. garrettjsmith and digital-marketing-pro advise working keywords into replies; Anthropic, Ryze and boringmarketer do not.

**Strategy skills overlap heavily.** garrettjsmith `review-management` and digital-marketing-pro `reputation-management` both give an ask framework, a response framework, a fake-review procedure and a monitoring list. garrettjsmith is local-ranking-first with cadence targets and non-US regulatory detail; digital-marketing-pro is brand-and-crisis-first for teams with legal and PR. Ryze's review-request rules credit AgriciDaniel's `seo-local` (filed under `seo-and-local-seo/`), so those two say the same thing.

**The three referral skills are one family and one dissenter.** coreyhaines31 `referrals` and alirezarezvani `referral-program` share the loop, the opening questions and the referral-versus-affiliate split; alirezarezvani adds numeric rules and a calculator, coreyhaines31 adds the review-program references. mbfinotti `referral-incentive-design` covers only the reward and disagrees with both on the default: friend-only before double-sided, in-kind before cash, and "do not launch" when the numbers fail. None is written for a local service business (mbfinotti's evidence is mostly from consumer brands); none knows what a referral card is.

**Connectors split on write access and on who holds the Google approval.** Self-hosted GBP servers need the owner's own approved Google Cloud project. Hosted ones (Insightful Pipe, Sprites, Ryze, Zapier, OpenGMB) need only a sign-in and a subscription; NeatListing is free. The first-party vendor servers (Birdeye, Reputation, ReferralCandy) are read-only; write access comes from third parties (Zapier, Composio, community servers).

**Automation templates trade judgment for speed.** n8n 20580 is designed to both ask and reply, but its reply step is a placeholder and its duplicate check does not work. The Zapier template posts with no human in the loop.

### Compliance risks, by item

Background: [FTC rules on reviews and endorsements](../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md), [platform rules](../../03-pet-marketing/reviews-and-reputation/platform-rules-google-yelp-nextdoor-facebook.md), [referral legal notes](../../03-pet-marketing/referral-programs/legal-and-compliance.md).

| Risk | Where it shows up |
|---|---|
| **Review gating** (asking only happy customers, or routing by score) | The `whitespark-tool` skill in localseoskills advises not sending requests to known unhappy customers, against its own pack's no-gating rule. alirezarezvani's "NPS 9 to 10, then ask" trigger is fine for referrals and gating if reused for reviews. Any agent enrolling selected contacts in a NiceJob campaign. Grooming-software review features that route by star threshold. |
| **Incentives for reviews** | digital-marketing-pro's top-level skill frames incentives as allowed with disclosure; Google prohibits them outright, as its companion file and the coreyhaines31 reference both say. Any referral design that pays for "refer or review". The coreyhaines31 `sms` skill (filed under `email-and-sms/`) ships a post-purchase text offering 15% off for a review; delete it. |
| **Steering the rating or content** | digital-marketing-pro's companion file mentions star pre-selection links. boringmarketer's sample in-person line opens with "if we did right by you". |
| **Unattended public replies** | Zapier ChatGPT template (all reviews); n8n 19885 (positive reviews); any MCP reply tool left on "always allow". |
| **Business-written testimonials** | testimonial-collector's draft-on-behalf route; acceptable only for an approved quote on the business's own site, never for a review site. |
| **Texting without consent or registration** | n8n 20580 and Podium `send_message`; only boringmarketer raises A2P 10DLC. |
| **Scraping review sites** | HasData servers; boringmarketer tells its agent not to scrape Google. |
| **Reward issued on unverified input** | Referral Rock via Composio. |

## Which to choose for which job

| Grooming job | Best pick | Runner-up | Why |
|---|---|---|---|
| Set up the review request after pickup (script, text, reminder, target) | boringmarketer `reviews` | garrettjsmith `review-management` | Only one with the ask arithmetic, per-channel scripts and gating rules in the method |
| Actually send the request automatically | Your grooming software's own review text (outside this folder) | Zapier MCP into NiceJob; n8n 20580 only as a specification | No skill sends anything; these are the only send paths found |
| Reply to routine praise and minor complaints each week | Anthropic `review-reputation` | Ryze `review-reply` | Voice profile, under 60 words, per-reply approval |
| Reply to a matted-dog shave-down complaint | Ryze `review-reply` | Anthropic `review-reputation` | Will not claim a fix or offer compensation the owner did not state; Anthropic's "correct one fact, then stop" pattern suits a signed matting policy |
| Reply to an injury allegation | Ryze `review-reply` for the short holding reply | digital-marketing-pro `review-response` for the escalation flag | Injury is an explicit top-of-queue trigger with no admission and no case detail; then follow [the negative review playbook](../../03-pet-marketing/reviews-and-reputation/negative-review-playbook.md) |
| A complaint that is spreading on Nextdoor or Facebook | digital-marketing-pro `reputation-management` | Anthropic `review-reputation` | Only one with a crisis and recovery plan |
| Post approved replies without opening Google | [NeatListing](../seo-and-local-seo/neatlisting--google-business-profile-mcp.md) (free), with replies set to "needs approval" | [OpenGMB](synectus--opengmb.md) if staff or an agent draft for you; Zapier MCP `create_reply` | Google sign-in only; OpenGMB enforces the approval itself for $10 a month |
| See how far behind competitors you are | boringmarketer `reviews` | LocalSEOData via `review-management` | Free hand count from the right map; paid data if many locations |
| Find lapsed clients after a bad review | Anthropic `review-reputation` | none | Only skill that links review and booking history |
| Design a referral offer | mbfinotti `referral-incentive-design` | coreyhaines31 `referrals` | Sizes the reward against margin and tells you when not to launch |
| Check whether a referral offer pays back | alirezarezvani `referral-program` | mbfinotti `referral-incentive-design` | Runnable calculator |
| Collect website testimonials with photos | coreyhaines31 `referrals` (permission ledger) | brianrwagner `testimonial-collector` | Permission and disclosure handling |
| Multi-location reputation reporting | Birdeye MCP (if already a customer) | A GBP MCP server | Response rate, response time and request conversion by location |

## What is missing

1. **No skill knows grooming.** Nothing covers the reviews a groomer dreads: a shave-down of a matted coat, a nick or quicked nail, a dog returned stressed, a refused aggressive dog, a price that rose at pickup. Nothing knows a matting release form, an incident report, when to call the insurer before replying, or that the pet's name and a photo belong in a thank-you.
2. **No send path from an agent to a pet owner at pickup.** No official grooming-software connector was found, so no skill can trigger "appointment checked out, text the review link". The working routes are the software's built-in feature (some route by star rating, which is gating) or a hand-built n8n flow.
3. **No reply path beyond Google.** Agents cannot post replies on Yelp (partner-only API), Facebook or Nextdoor through anything found.
4. **No gating or incentive auditor.** No skill inspects an existing review-request set-up (the software's threshold setting, the wording of the text, a "leave a review, get $5 off" sign) and flags FTC or Google problems.
5. **No local referral skill.** All three referral skills assume software products. Missing: card-and-code mechanics, partner referrals from vets, trainers, daycares and pet stores, staff referral scripts, and state-level rules on rewards.
6. **No link between referral reward and review request done safely.** A skill should keep them as two separate messages on two separate triggers; none says so explicitly for local businesses.
7. **No review-to-marketing reuse for local businesses.** Turning a five-star review into a Google post, a social graphic or a website quote, with permission tracking, exists only in SaaS form (coreyhaines31's ledger).
8. **No measurement of the ask** outside Birdeye: requests sent, reviews received, by groomer and by location.
9. **Custom GPTs.** No review-reply GPT could be verified; GPT Store listings are not reachable by the tools used here.

## How a groomer makes money with this

1. **This week, free:** have someone who reads code check a skill's instructions and scripts before you install it, and keep that exact version. Then install boringmarketer `reviews` or use Anthropic `review-reputation`, paste a review export, and clear the backlog of unanswered reviews with approved drafts. For any review that mentions a hurt or sick pet, check the facts and call your insurer before replying. Unanswered one-star reviews are read by every prospect comparing you with the salon down the road.
2. **This month:** set the pickup ask. Groomer says one sentence at handoff, a text with the Google link and an opt-out line goes within two hours to every client who agreed to texts, one reminder on day 4 or 5. Ask everyone else in person or on a card, and offer nothing. If your software filters by star rating before showing the Google link, turn the filter off.
3. **Then:** design one referral offer for clients (never vets, clinics or their staff) with `referral-incentive-design`, check it with the `referral-program` calculator, pay the reward after the friend's first completed groom, and track "referred by" in your booking software.
4. **Only if volume justifies it:** add a Google reply connector with per-reply approval. Never run an unattended auto-reply on a business where one mishandled injury complaint can reach the whole neighborhood.
5. **Worked example (illustrative, assumed rates):** 220 grooms a month, every client asked, 5% leave a review: 11 new Google reviews a month. If the stronger profile brings 4 extra new clients a month at $600 a year each, that is about $2,400 in first-year sales per month of asking, before groomer pay and supplies, and only if you have room for them. Measure your own ask-to-review rate in month one and redo the math.
