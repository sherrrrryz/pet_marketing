---
title: How AI tools are priced and how to read a price page (the map before the vendors)
domain: ai
type: tools-landscape
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, general-assistants.md, marketing-tools.md, voice-and-chat-agents.md, automation-platforms.md, grooming-software.md, recommended-stacks-by-budget.md, vendor-evaluation-checklist.md, ../cost-and-roi/_overview.md, ../foundations/_overview.md, ../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md, ../../01-marketing/email-sms-marketing/tools-and-vendors.md, ../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/pricing-and-fees.md]
sourcing: mixed
last_updated: 2026-12-24
---

# How AI tools are priced and how to read a price page

Every vendor file in this folder quotes prices. This file explains the six ways those prices are built, so you can turn any price page into "what will this cost my shop per month" in five minutes. All prices in this folder are as of Dec 2026 and change often; most were read on the vendor's own page. Re-check the vendor's own page before you pay.

## The five tool layers a grooming business can buy

| Layer | What it does | Typical buyer | Where it is covered |
|---|---|---|---|
| 1. Grooming software | Calendar, client and pet records, reminders, payments, online booking | Everyone | [grooming-software.md](grooming-software.md) (summary) and [the grooming-software type](../ai-x-pet-grooming/grooming-software-ai-features/_overview.md) (detail) |
| 2. General assistant | Writes, summarizes, plans, analyzes exports, makes images | Everyone | [general-assistants.md](general-assistants.md) |
| 3. Marketing tools | Design, email/SMS, reviews, social scheduling, video, local SEO | Shops actively filling the book | [marketing-tools.md](marketing-tools.md) |
| 4. Voice and chat agents | Answer the phone, text back, reply to DMs and website chat | Shops missing calls | [voice-and-chat-agents.md](voice-and-chat-agents.md) |
| 5. Automation platform | Glue between the tools above | Owners comfortable with a little setup | [automation-platforms.md](automation-platforms.md) |

Buy in that order. Layers 1 and 2 pay for themselves in almost every shop. Layers 3 to 5 only pay when a specific leak exists (missed calls, no review requests, lapsed clients).

## The six pricing models

| Model | You pay for | Examples (as of Dec 2026) | What bites you |
|---|---|---|---|
| Flat per month | One account | ChatGPT Plus $20 ([OpenAI pricing](https://chatgpt.com/pricing)), Midjourney Basic $10 ([eesel summary](https://eesel.ai/blog/midjourney-pricing); not verified) | Usage caps you only find when you hit them |
| Per seat | Each staff login | Claude Team $25/seat monthly ([Claude pricing](https://claude.com/pricing)), Quo phone $19/user ([Quo](https://www.quo.com/pricing)) | Seat minimums; paying for bathers who never log in |
| Per contact or profile | Size of your client list | Mailchimp Essentials from $13 at 500 contacts ([EmailVendorSelection](https://www.emailvendorselection.com/mailchimp-pricing/)), ManyChat Pro $29-39 up to 2,500 contacts ([ManyChat](https://manychat.com/blog/manychat-pricing-explained/); not verified) | Price steps up as the list grows, including dead contacts |
| Per unit of work | Tasks, credits, executions | Zapier Professional from $19.99 for 750 tasks ([Zapier](https://zapier.com/pricing)), n8n Starter about EUR 20 for 2,500 executions ([n8n](https://n8n.io/pricing)) | Each vendor counts a "unit" differently; see [automation-platforms.md](automation-platforms.md) |
| Per minute, call or outcome | Each conversation handled | Retell voice about $0.07-0.44 per minute ([Retell](https://www.retellai.com/pricing)), Intercom Fin $0.99 per outcome ([Fin pricing](https://fin.ai/pricing)) | Spam calls and long calls burn the budget |
| Per location, quote only | Each storefront, sold by a salesperson | [Birdeye](https://birdeye.com/pricing/) and [Podium](https://www.podium.com/pricing); neither publishes a price | Annual contracts, setup fees, auto-renewal. |

Most real tools stack two models: a base fee plus usage. GoHighLevel is $97 a month for the platform, then SMS, calls, email and AI are billed on top ([SaaS CRM Review](https://saascrmreview.com/gohighlevel-pricing/); not verified). Zapier charges a plan fee, then bills extra tasks at a higher rate if you leave pay-per-task on ([Zapier](https://zapier.com/pricing)).

## Convert any price to "per groom"

A tool cost means nothing until you divide it by your volume. Use this once per tool.

**Formula:** monthly cost / grooms per month = cost per groom. Compare against your average ticket.

| Business (assumptions stated) | Grooms per month | $100/month tool costs per groom | As % of ticket |
|---|---|---|---|
| Home-based solo, 5 dogs/day, 20 days, $75 ticket | 100 | $1.00 | 1.3% |
| Mobile van, 5 dogs/day, 20 days, $125 ticket | 100 | $1.00 | 0.8% |
| 3-groomer salon, about $35,000/month, $80 ticket | about 440 | $0.23 | 0.3% |

The same $100 tool is a rounding error for the salon and a real line item for the home groomer. That is why the stacks in [recommended-stacks-by-budget.md](recommended-stacks-by-budget.md) differ by business type.

**Break-even in grooms:** monthly cost / contribution per groom, which is the ticket minus groomer pay, supplies and card fee: about $34 of $80 in a commission salon, $109 of $125 in a van, $70 of $75 at home (model figures; see [break-even and contribution margin](../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md) for your own number). A $150/month AI receptionist breaks even at 150 / 109 = 1.4 extra stops a month for a van and 150 / 34 = 4.4 extra grooms for a salon. That is only the floor. Keep a tool at three times its cost or better, give it one 30-day fix at one to three times, and cancel it below its cost at day 60: [keep, fix or kill](../adoption-roadmap/metrics.md).

## The usage meters, decoded

| Meter name | Who uses it | Plain meaning | Grooming-scale estimate |
|---|---|---|---|
| Task | Zapier | One completed action step. Triggers and Zapier's own built-in tools do not count ([Zapier](https://zapier.com/blog/what-is-a-task-in-zapier/)) | A 4-action review-request Zap x 400 grooms = 1,600 tasks |
| Credit | Make, HubSpot, Otterly, Canva, Firefly | Vendor-defined. In Make, roughly one credit per module run, more for AI steps ([Make help](https://make.com/en/help/general/pricing-parameters)) | Same flow in Make = about 2,000 credits including the trigger |
| Execution | n8n | One whole workflow run, however many steps ([CloudZero](https://www.cloudzero.com/blog/n8n-pricing/)) | Same flow = 400 executions |
| Active contact | ManyChat, Klaviyo | A person you can message or who interacted | Most single shops stay under 2,500 |
| Conversation / outcome | Tidio, Intercom | A chat thread, or a chat the AI closed | 50-150 a month for one shop (unsourced estimate) |
| Minute | Voice agents | Talk time, billed per minute | 150 calls x 3 minutes = 450 minutes |
| SMS segment | Twilio, GoHighLevel | 160 characters (70 with emoji). Twilio's US rate is $0.0083 per segment plus carrier fees of about $0.0035-0.005 ([Twilio](https://www.twilio.com/en-us/sms/pricing/us)) | A 2-segment reminder to 400 clients = 800 segments, about $10 |

## Five questions to answer from any price page

1. **What is the unit?** Seat, contact, task, minute, location.
2. **What is my volume of that unit?** Pull it from your grooming software: grooms per month, client count, inbound calls per month (your phone carrier's log has this).
3. **What happens at the cap?** Zapier keeps running and bills overage if pay-per-task is on, and stops if it is off ([Zapier](https://zapier.com/pricing)); n8n Cloud stops workflows when executions run out ([Emergent](https://emergent.sh/learn/n8n-pricing)). A stopped reminder flow costs more than an overage bill.
4. **Is the price monthly or "billed annually"?** Most headline prices are the annual rate. Canva Pro is $18 monthly or $144 a year ([Piktochart](https://piktochart.com/blog/canva-pricing-2026-costs-raised/); not verified). Pay monthly for the first 60 days of any new tool, then switch to annual only for the ones you still open every week.
5. **What is not on the page?** SMS carrier fees, 10DLC registration ($4 one-time for a small sender's brand or $44 standard, plus $15 vetting and $1.50-10 a month per campaign on [Twilio](https://www.twilio.com/en-us/phone-numbers/a2p-10dlc)), phone numbers, setup fees, payment processing.

## Free, bundled, standalone: the order to check

Before buying any standalone AI tool, check in this order:

1. **Already inside your grooming software?** Reminders, review requests, two-way texting and online booking usually are. See [the feature matrix](../ai-x-pet-grooming/grooming-software-ai-features/vendor-by-vendor-feature-matrix.md).
2. **Already inside something you pay for?** Google Workspace Business Starter ($7 per user on annual billing) includes Gemini in Gmail ([Google Workspace pricing](https://workspace.google.com/pricing)). Canva includes AI writing and image tools. Your phone system may include call summaries.
3. **Doable with a $20 general assistant plus copy and paste?** Review replies, social captions, a price-increase letter, policy rewrites: yes. Leave out client names and contact details, approve every reply yourself, and give 30 to 60 days' notice of a price rise.
4. **Free tier good enough?** Check the plan limits against your weekly volume.
5. Only then buy the dedicated tool.

## How a groomer makes money with this

- **Today:** list every software subscription on your card statement. Next to each, write the unit, your volume, and cost per groom using the table above. Anything over 1% of ticket that you cannot tie to booked grooms goes on a cancel-or-prove list.
- **This week:** pull three numbers from your systems: grooms per month, active clients, inbound calls per month (answered and missed). Every sizing decision in this folder needs them.
- **Before any purchase:** run the five price-page questions, then the break-even-in-grooms formula. Write the break-even number on a sticky note, check it at day 30, and decide at day 60 with the keep, fix or cancel rule above.
- **Money rule:** a small shop rarely needs more than one tool per layer. Two tools that both send review requests or both answer texts is paying twice and confusing clients. See [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).
