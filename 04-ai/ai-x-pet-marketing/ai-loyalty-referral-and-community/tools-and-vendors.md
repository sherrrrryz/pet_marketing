---
title: Tools and vendors for AI-run referrals, loyalty, partner outreach and community content (as of Dec 2026)
domain: ai
type: ai-loyalty-referral-and-community
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, playbook.md, by-business-type.md, ../../tools-landscape/_overview.md, ../../tools-landscape/recommended-stacks-by-budget.md, ../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md, ../../ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md, ../../build-vs-buy/_overview.md, ../../../03-pet-marketing/referral-programs/tracking-and-tools.md, ../../../03-pet-marketing/memberships-and-subscriptions/tools-and-billing.md, ../../../06-skills/reviews-referrals-and-reputation/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and vendors

Vendor and price truth for the whole AI domain lives in [tools-landscape](../../tools-landscape/_overview.md), and grooming-software features in [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md). Non-AI tracking tools for referrals are in [03-pet-marketing/referral-programs/tracking-and-tools.md](../../../03-pet-marketing/referral-programs/tracking-and-tools.md) and membership billing in [tools-and-billing.md](../../../03-pet-marketing/memberships-and-subscriptions/tools-and-billing.md). This file answers one narrower question: **for this type, what do you actually need to buy?**

Short answer: for most single-location groomers, nothing beyond a general AI assistant and what you already own. Prices below were gathered in Dec 2026 from search-result summaries of aggregator and vendor pages; they change often, so confirm on the vendor's site before budgeting.

## The decision in one table

| Layer | Use what you have | Buy something |
|---|---|---|
| Brain (analysis, drafting, research) | A general assistant: ChatGPT, Claude or Gemini | Never a "loyalty AI" product for a single shop |
| Referral attribution | Intake-form field plus a spreadsheet | Native referral module in grooming software, if included in your plan |
| Reward crediting | Account credit in grooming software | Same |
| Loyalty points or tiers | Your software's loyalty feature, or tiers kept in a spreadsheet with non-cash perks | Square Loyalty if you already run on Square |
| Membership billing | Grooming software or payment processor recurring billing | Do not bolt on a separate subscription app |
| Partner outreach | Your own email, a spreadsheet tracker | A CRM only if you manage 50+ partners across locations |
| Event content | Assistant plus Canva | Nothing |
| Glue | Manual weekly routine | Zapier or Make once the routine is stable |

## Stack by budget

### About $20 a month: assistant only

| Tool | Job here | Price | Notes |
|---|---|---|---|
| ChatGPT Plus, Claude Pro or Gemini (pick one) | Data analysis on exports, drafting, partner research with web search | About $20 a month (unverified — check vendor site, as of Dec 2026) | Needs file upload with code execution and web search. Use a setting or plan that excludes your data from training; see [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md) |
| Google Sheets or Excel | Tracker: referrals, members, partners, events | Free or already owned | |
| Canva free tier | Flyers, certificates, referral cards | Free (unverified) | AI layout help is enough; use real photos |
| Your grooming software | Export, account credits, intake form | Already paying | |

This stack runs everything in [playbook.md](playbook.md). It suits home-based and solo mobile groomers, and most single salons.

### About $50-$120 a month: native modules and light automation

| Tool | Job here | Price | Notes |
|---|---|---|---|
| Grooming software with native membership, loyalty and referral features | Automatic credit, member billing, points | Varies by plan. MoeGo markets an all-in-one membership, package, loyalty and referral module ([MoeGo product page](https://www.moego.pet/membership-loyalty), vendor claim); I could not confirm a price or which tier includes it. Capterra lists one MoeGo plan with no public free tier ([Capterra](https://www.capterra.com/p/165732/MoeGo/pricing/), site refused our check) | Ask in the demo: can a referral reward fire only when the friend's invoice is paid? Can I export member usage per visit? Feature matrix: [vendor-by-vendor-feature-matrix.md](../../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md) |
| Square Loyalty (if your POS is Square) | Points per visit or dollar, automatic enrolment by phone number | Included in Square Plus at $49 a month per location according to [Square's pricing page](https://www.squareup.com/us/en/point-of-sale/pricing) and [Merchant Maverick](https://www.merchantmaverick.com/square-loyalty-program-review/). Older standalone tiers of $45-$105 a month by loyalty-visit volume still appear on aggregator listings and may be stale | Points programmes discount your most loyal clients; read Question 5 in [loyalty-and-membership-analytics.md](loyalty-and-membership-analytics.md) first |
| Zapier or Make | Trigger thank-you, failed-payment notice, event follow-up | See [automation-platforms.md](../../tools-landscape/automation-platforms.md) for current tiers | Only useful if your grooming software exposes triggers |

### About $150-$400 a month: all-in-one CRM or dedicated referral platform

Usually only for multi-location groups or a single shop above roughly $80k a month (unsourced estimate).

| Tool | Job here | Price | Verdict for groomers |
|---|---|---|---|
| All-in-one SMB CRM (GoHighLevel, Podium, Birdeye and similar) | Referral and review flows, pipelines for partners, AI-drafted messages | See [all-in-one-smb-crms.md](../../ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md) | Worth it if you already use one for texting and reviews. Do not buy one just for referrals |
| Referral Factory | Branded referral pages, links, reward rules | Capterra lists a $95 a month Starter (one campaign, 500 users) and $200 a month Basic; other aggregators list $200 as the entry price ([Capterra](https://www.capterra.com/p/218230/Referral-Factory/pricing/)) | Possible for a multi-location group wanting unique links per client. Integration with grooming software is the unknown (unverified) |
| Referral Rock | Same, service-business oriented | $175 a month entry on [Capterra](https://www.capterra.com/p/139089/Referral-Rock-Software/pricing/) (site refused our check); other listings show $250 a month for the entry plan | Overkill for one shop |
| ReferralCandy | E-commerce referral | From about $29-$39 a month plus a percentage fee on referral sales, depending on the source ([Capterra](https://capterra.com/p/119331/ReferralCandy/), site refused our check) | Built for online stores. Skip unless you sell retail online |

Math check before buying a referral platform: at $200 a month the tool must produce about 0.9 extra retained clients a month (at $525 first-year sales, about $226 kept) over what the free intake-question method produces. It might, through trackable links. It will not if clients still have to be asked by a human, which they do.

## AI features worth having, and ones to ignore

| Feature | Verdict |
|---|---|
| AI-drafted messages inside your texting or CRM tool | Useful if it can see pet name, last service and visit count. If it only sees first name, a general assistant with your export does better |
| "Predictive churn score" for clients or members | Useful only if the vendor explains the inputs and you can export the list. A black-box score you cannot act on is decoration. Methods: [predictive-analytics-and-churn](../../ai-x-marketing/predictive-analytics-and-churn/_overview.md) |
| AI "best time to send" | Marginal for a list of a few hundred. Ignore as a buying reason |
| AI agent that sends cold outreach automatically | Avoid for partner outreach. Twenty checked, hand-sent emails suit a local area better than hundreds of automated ones (my judgment), and automated sending raises spam and compliance risk |
| AI image generation for event flyers | Fine for backgrounds and layout. Never for "photos" of dogs you groomed |
| Agent "skills" for referral programme design | Exist for assistants that support skills; reviewed in [06-skills/reviews-referrals-and-reputation](../../../06-skills/reviews-referrals-and-reputation/_overview.md). Helpful for drafting programme rules, not for running the programme |

## Twelve questions for any vendor demo

1. Can a referral reward be set to fire only after the referred client's first **paid** invoice?
2. Can I record a referrer who is a partner business, not a client?
3. Can I export every referral with dates, referrer, referred client and revenue?
4. Does membership billing retry failed cards, and can I control the wording of the notice?
5. Can a member pause instead of cancel? Can they cancel online? (Several states require easy cancellation; see [legal-and-cancellation.md](../../../03-pet-marketing/memberships-and-subscriptions/legal-and-cancellation.md).)
6. Can I see per-member usage against fees paid?
7. What does the AI feature read: which fields, which history?
8. Is my client data used to train your models or shared with a model provider? Under what terms?
9. Can I approve AI-drafted messages before they send?
10. How is marketing consent stored per client and per channel?
11. Which events can be sent to Zapier, Make or a webhook?
12. What does it cost at my volume, including texting fees and add-ons? See [pricing-and-ai-add-on-costs.md](../../ai-x-pet-grooming/grooming-software-ai-features/pricing-and-ai-add-on-costs.md).

## What a year costs versus what it returns

3-groomer salon on the middle stack (unsourced estimates except where linked):

| Item | Annual cost |
|---|---|
| Assistant, one seat | $240 |
| Automation platform, entry tier | ~$240-$360 |
| Referral cards, certificates, event supplies | $300 |
| Referral rewards (about 6 booked friends a month x $30) | $2,160 |
| Adopted-dog free grooms (6 a month x $35 cost) | $2,520 |
| Owner time, ~1.5 h a week at $40 | $3,120 |
| **Total** | **about $8,600-$8,700** |

Against year-one added sales of roughly $38,000 (see [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md)), of which about $16,500 is kept after groomer pay, supplies and card fees. That leaves about $7,500-$8,000 after these costs. Note that software is the smallest line. Rewards and time are the real cost, which is why buying a bigger tool rarely changes the result.

## How a groomer makes money with this

- Start on the $20 stack. Upgrade only when a manual step has been stable for a month and is costing you more than 30 minutes a week.
- Before buying anything, check what your current grooming software plan already includes. You may already be paying for a membership or loyalty module you never switched on.
- If you are on Square, loyalty comes with Plus; set the reward as an add-on, not a free groom.
- Take the twelve questions to every demo and write the answers down. Question 1 and question 8 eliminate most poor fits.
- Spend the saved software money on rewards and free adopter grooms. Those lines, not the tool, produce the clients.
