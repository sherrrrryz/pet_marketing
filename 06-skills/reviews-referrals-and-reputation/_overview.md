---
title: Reviews, referrals and reputation skills — overview
domain: skills
type: reviews-referrals-and-reputation
angle: _overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: referral
related: [comparison.md, ../_taxonomy.md, ../../01-marketing/reviews-reputation/_overview.md, ../../03-pet-marketing/referral-programs/_overview.md, ../../03-pet-marketing/reviews-and-reputation/_overview.md, ../../01-marketing/referrals-word-of-mouth/_overview.md, ../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Reviews, referrals and reputation skills

## What this category covers

Packaged agent capabilities for four jobs: asking customers for reviews, answering reviews, watching and repairing reputation, and running referral programs. It includes the instruction skills (what to say and when), the connectors that can read reviews or post a reply (Google Business Profile servers, Zapier, vendor servers from Birdeye and others), referral-platform connectors, and no-code automation templates. Google Business Profile optimization itself belongs to `seo-and-local-seo/`; retention and win-back flows belong to `crm-and-automation/`.

## Why it matters for grooming revenue

A pet owner choosing a groomer reads the rating, the newest reviews and the owner's replies before calling, and a friend's recommendation is the cheapest new client a groomer gets. The underlying knowledge is in [reviews and reputation](../../01-marketing/reviews-reputation/_overview.md), [reviews for pet businesses](../../03-pet-marketing/reviews-and-reputation/_overview.md) and [referral programs](../../03-pet-marketing/referral-programs/_overview.md). This folder documents what an agent can actually be given to do that work, and where it stops: most of it drafts text, very little of it can post or send.

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, what can post or send versus only draft, compliance risks, picks by job, gaps |
| [anthropic-small-business--review-reputation.md](anthropic-small-business--review-reputation.md) | Anthropic's small-business skill: review themes, reply drafts with per-reply approval, lapsed-customer win-back |
| [boringmarketer--reviews.md](boringmarketer--reviews.md) | Local-business review plan: pace against map-pack rivals, replies, rival complaint mining, a non-gated ask |
| [garrettjsmith--review-management.md](garrettjsmith--review-management.md) | Local SEO pack's review strategy skill; optional paid review data |
| [ryze-ai--review-reply.md](ryze-ai--review-reply.md) | Google reply queue and drafts with strict fact and approval rules; injury reviews first |
| [indranilbanerjee--review-response.md](indranilbanerjee--review-response.md) | Single-review reply package with variants and an escalation flag |
| [indranilbanerjee--reputation-management.md](indranilbanerjee--reputation-management.md) | Program-level reputation, crisis and recovery skill for teams |
| [coreyhaines31--referrals.md](coreyhaines31--referrals.md) | Referral and affiliate design, plus careful review-program and platform-rule references |
| [alirezarezvani--referral-program.md](alirezarezvani--referral-program.md) | Referral design with numeric rules and an ROI calculator script |
| [mbfinotti--referral-incentive-design.md](mbfinotti--referral-incentive-design.md) | Reward structure only: who, what, how much, when; will say "do not launch" |
| [brianrwagner--testimonial-collector.md](brianrwagner--testimonial-collector.md) | Testimonial asks and formatting for service providers; one route needs care |
| [cluster--google-business-profile-mcp-servers.md](cluster--google-business-profile-mcp-servers.md) | Four community servers that read Google reviews and can post replies |
| [synectus--opengmb.md](synectus--opengmb.md) | Google profile manager where a person must approve replies, posts and edits; hosted or self-run |
| [zapier--review-and-referral-mcp-tools.md](zapier--review-and-referral-mcp-tools.md) | Zapier MCP actions: Google reply, NiceJob campaign enrollment, Podium message, Birdeye records |
| [birdeye--mcp-server.md](birdeye--mcp-server.md) | Birdeye's official server: wide, read-only |
| [cluster--review-data-readers.md](cluster--review-data-readers.md) | Yelp, Trustpilot, Reputation and DataForSEO-backed readers; none can reply |
| [cluster--n8n-google-review-automation-templates.md](cluster--n8n-google-review-automation-templates.md) | Three n8n templates; two can post replies, the one that also texts requests is unfinished |
| [cluster--zapier-make-review-reply-templates.md](cluster--zapier-make-review-reply-templates.md) | No-code auto-reply templates; the Zapier one posts with no approval |
| [cluster--referral-platform-mcp-servers.md](cluster--referral-platform-mcp-servers.md) | Friendbuy and ReferralCandy official servers; Referral Rock through Composio |

## The landscape

The field is thin compared with SEO or copywriting. About ten instruction skills worth reading were found across six publishers, and only two were written for local service businesses: `reviews` by boringmarketer and `review-reputation` in Anthropic's small-business plugin. The large marketing packs treat reviews as an appendix: coreyhaines31/marketingskills keeps them as reference files inside `referrals`; alirezarezvani/claude-skills has reply templates only inside a local SEO skill; AgriciDaniel/claude-seo scores reviews as one fifth of a local audit. Referral skills are more numerous on skills.sh by install count but are all written for software products.

On the connector side, Google publishes no Business Profile server, so reading and answering Google reviews runs through small community servers, hosted vendors (Insightful Pipe, Sprites, Ryze) or Zapier. Of the review and reputation vendors checked, Birdeye and Reputation have first-party servers and both are read-only; Podium, NiceJob, GatherUp, Grade.us and Trustpilot were found only through integration platforms such as Zapier, Composio and Pipedream, or not at all. Of the referral platforms, Friendbuy and ReferralCandy have first-party servers and Referral Rock is reachable through Composio. Automation templates on n8n, Zapier and Make are plentiful and are the only place where a review request is actually sent or a reply posted without an MCP client.

Nothing found is specific to pets or grooming. No installed plugin on this machine contains a review or referral skill; the Anthropic `small-business` plugin is published but not installed here.

## Choices made

- The Anthropic skill is filed here although it is half retention, because its trigger and primary output are about reviews.
- `seo-local` (AgriciDaniel) and `local-seo-manager` (alirezarezvani) contain review sections but are local SEO skills, so they are left to `seo-and-local-seo/` and only referenced.
- Near-identical connectors and templates are grouped in `cluster--` files.
- Grooming software's own review and referral features were not researched here; they belong to `pet-specific/`. One example (MoeGo's Review Booster and its rating threshold) is documented in [tools and vendors](../../01-marketing/reviews-reputation/tools-and-vendors.md).

## Checked and dropped

- **Custom GPTs for review replies:** none could be opened or verified; search returned only automation templates. Not catalogued.
- **Podium first-party MCP server:** none found. GitHub repositories named `podium-mcp` are mobile test tools, a stream checker and a LinkedIn post generator, all unrelated.
- **Birdeye community repositories** (`aiopinions/birdeye-mcp-server` and similar): wrap Birdeye.so, a crypto data service. Unrelated.
- **Trustpilot first-party MCP server:** none found; only scrapers and wrappers. One scraper (HasData) is recorded in the readers cluster.
- **NiceJob, GatherUp, Grade.us first-party servers:** none found. NiceJob's Zapier page was read and is in the Zapier file. GatherUp (Composio) and Grade.us (Pipedream) appeared in search results only and were not opened.
- **Yelp owner tooling:** the official Yelp server is consumer search. The review-reply API is a partner API with sales-enabled prerequisites; no server for it was found.
- **`reputemap-com` repository:** README returned 404. Dropped.
- **`T31K`, `lemon-squared`, `chiekh-a` Google review repositories:** no description; not opened.
- **skills.sh `coreyhaines31/marketingskills/referral-program`:** an old listing; the current repository has only `referrals`.
- **`appeeky/aso-skills` review-management and referral-program:** app-store reviews; irrelevant.
- **`apify-brand-reputation-monitoring`, `clawfu-skills/reputation-recovery`, `kostja94/testimonials-generator`, `nexscope-ai/review-monitoring`, `referral-abuse-guardrails`:** seen in skills.sh search results; not opened, so not catalogued.
- **n8n templates 20037 (paid) and 14896, Zapier sibling templates:** seen in search results only.
- **Third-party hosted listings** (Vinkius, Truto, Merge, Apify actors) for Birdeye, Podium, Trustpilot, ReferralCandy: seen in search results only.
- **skillsmp.com and claudepluginhub.com:** both returned a 403 bot wall to keyword searches on 2026-12-24. **tessl.io/registry:** the page loads but its results could not be read as text. skills.sh's search API (queries: review response, reputation, referral, google reviews, testimonial) and GitHub repository search were used instead, so skills listed only on those three directories may have been missed.

## Related knowledge

- [Reviews and reputation (general marketing)](../../01-marketing/reviews-reputation/_overview.md) and its [review request system](../../01-marketing/reviews-reputation/review-request-system.md)
- [Reviews and reputation for pet businesses](../../03-pet-marketing/reviews-and-reputation/_overview.md), including [the negative review playbook](../../03-pet-marketing/reviews-and-reputation/negative-review-playbook.md)
- [Referral programs for pet businesses](../../03-pet-marketing/referral-programs/_overview.md) and [referrals and word of mouth](../../01-marketing/referrals-word-of-mouth/_overview.md)
- [FTC rules on reviews and endorsements](../../01-marketing/legal-compliance/ftc-reviews-and-endorsements.md)
- [Local SEO and Google Business Profile](../../01-marketing/local-seo-google-business-profile/_overview.md)
- Other domains' maps: [02-pet-grooming](../../02-pet-grooming/_taxonomy.md), [04-ai](../../04-ai/_taxonomy.md), [05-lead-conversion](../../05-lead-conversion/_taxonomy.md)

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

- If a review alleges an injury, call your insurer before replying, and do not admit fault or offer money in the reply.
- Start with a drafting skill and an export; no connector is needed to clear a backlog of unanswered reviews or to write the pickup ask.
- Ask after every completed appointment, with no filter by mood and no reward. Ask in person, or by text only to clients who opted in. While an injury or complaint is open, pause the message and send the same one once it is settled, and count asks against reviews each month.
- Add write access (a Google reply connector, an automation) only with per-action approval, and only once the weekly routine exists.
- Keep referral rewards and review requests as two separate programs, and never reward a vet clinic or its staff. Details and picks by job are in [comparison.md](comparison.md).
