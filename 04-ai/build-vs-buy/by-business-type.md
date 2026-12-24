---
title: Build vs buy by business type - home-based solo, mobile, single salon, multi-location and franchise
domain: ai
type: build-vs-buy
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, decision-framework.md, option-comparison.md, total-cost-comparison.md, hiring-an-ai-agency-or-freelancer.md, custom-development-and-ai-built-apps.md, ../tools-landscape/recommended-stacks-by-budget.md, ../adoption-roadmap/roadmap-by-business-type.md, ../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../02-pet-grooming/home-based-grooming/, ../../02-pet-grooming/mobile-grooming-operations/, ../../02-pet-grooming/unit-economics/model-comparison-by-business-type.md, ../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/, ../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/central-vs-local-booking.md, ../../02-pet-grooming/home-based-grooming/capacity-limits-and-growth-path.md, ../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Build vs buy by business type

The right rung of the [ladder](decision-framework.md) depends mostly on two numbers: monthly revenue, which sets what you can spend, and spare hours, which sets what you can maintain. This file gives the default answer for each business type, what to build, what to buy, what to refuse, and a worked budget. Tool prices come from [recommended stacks](../tools-landscape/recommended-stacks-by-budget.md) (as of Dec 2026); build prices from [total-cost-comparison.md](total-cost-comparison.md). The judgments are mine.

## One-table answer

| | Home-based solo | Mobile | Single salon | Multi-location (2-9) | Franchise / 10+ |
|---|---|---|---|---|---|
| Example revenue per month | $7,500 | $12,500 | $35,000 | $140,000 (4 x $35,000) | $350,000+ |
| Tool budget at 0.5-1.5% | $38-113 | $63-188 | $175-525 | $700-2,100 | $1,750-5,250+ |
| Scarce resource | Money | Attention while driving and grooming | Front-desk time | Consistency across locations | Integration and governance |
| Default rung | 1, plus a free or $20 assistant | 1-2 | 1-2, one or two rung 3 builds | 2-4 | 2-5 |
| Build yourself | Almost nothing | One glue workflow at most | Lead-form reply, review drafts, weekly digest | Shared prompt and script library; reporting | Prototypes |
| Hire a freelancer | No | Rarely; one $300-500 job | Once, fixed price | Yes, scoped projects | Yes, or in-house staff |
| Agency retainer | No | No | No | Only with a monthly bookings report | Possibly |
| Custom development | No | No | No | No | Under five conditions |

## Home-based solo

Assumptions: 5 dogs a day, 20 days, $75, about $7,500 a month; contribution $70 a groom, before paying yourself.

**Position.** Often full or close to it. Hands are in the tub all day, so the constraint is replying to messages, not generating them. Money is tight and every subscription is visible.

**Default.** Rung 1 for everything in the appointment book. A general assistant on the free tier or $20. Nothing else until the book has empty slots that marketing could fill.

**Build.** A saved prompt that turns your weekly export (client ID and pet only; no phones, emails or addresses) into a list of who is overdue and a draft text for each. Send those texts only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. That is a "build" of 20 minutes with no automation platform.

**Buy.** Nothing above $20 unless a measured leak justifies it. An off-the-shelf AI receptionist at a true cost of about $226 a month is 3% of revenue and needs more than three extra grooms a month to break even, which is most of a working day of open slots you probably do not have.

**Refuse.** Agencies, voice agents, all-in-one CRMs, anything annual.

**Worked budget.** $20 assistant + $0 built-in = $20 a month, 0.27% of revenue. Break-even: under half a groom. The hands-busy problem has cheaper fixes than software: see [solo groomer hands-busy](../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/).

**If full with a waitlist:** the build-vs-buy answer is "neither". Raise prices by $5; on 100 grooms that is about $485 a month after card fees if nobody leaves, more than any tool will return.

## Mobile / house-call

Assumptions: 5 dogs a day, 20 days, $125, about $12,500 a month; contribution $109 a stop, before paying yourself.

**Position.** High ticket, low volume, and nobody answers the phone while the van is moving or the dryer is on. A single recovered booking is worth $109, and a new client about $501 in the first year. Route density matters more than lead volume.

**Default.** Rung 1 (grooming software built for mobile usually includes route tools and client texts), plus missed-call text-back, plus a $20 assistant.

**Buy.** An AI receptionist at $79-99 only when 30 or more new-caller calls a month go unanswered after text-back has been running for 30 days. A DM bot at $29-39 (not verified) if Instagram is the main lead source.

**Build.** At most one glue workflow: lead form to instant text with a service-area check ("We cover these ZIP codes; reply with yours. If your pet is hurt or ill, call a vet now, don't wait for us."). The ZIP filter saves you from quoting people you will never serve. If you cannot spare the three hours, this is the one job worth a $300-500 fixed-price freelancer.

**Refuse.** Building your own route optimizer. Routing is a hard, solved problem; use the one in your software or a dedicated routing product ([mobile route optimization](../ai-x-pet-grooming/mobile-route-optimization/_overview.md)). Also refuse website chat and per-location platforms.

**Worked budget.** Assistant $20 + text-back $0-19 + receptionist $99 = about $120-140 sticker, about $215-250 true cost with your hours. Break-even: 2.0-2.3 stops a month at $109, or about 18 missed new callers at a one-in-eight recovery. With 30 missed new callers you get about 4 stops, $409: under twice the cost on first visits and comfortable on repeats. The 30 is a safety margin, not the break-even. It all needs open slots.

## Single salon (2-5 groomers)

Assumptions: 3 groomers, $35,000 a month, 440 grooms at $80; contribution $34 after groomer commission.

**Position.** The first business type with a real choice. There is a front desk (or a phone that rings while everyone is grooming), enough volume that a leak is worth hundreds a month, and usually one person who could spend two hours a month on tools.

**Default.** Rung 1 switched on (rebook texts to opted-in clients only; the same review link to every client); rung 2 for an assistant and, if measured, a receptionist; one or two rung 3 builds.

**Build (in this order).**

| Build | True cost per month | Expected value | Recipe |
|---|---|---|---|
| Lead form to instant text | About $43 | About $102 of first-visit contribution at 60 leads | [lead-form-to-booking](../no-code-workflows/lead-form-to-booking.md) |
| New review to drafted reply | Shares the same automation plan | 1-2 hours a month saved; faster replies | [review-request-and-reply](../no-code-workflows/review-request-and-reply.md) |
| Weekly numbers digest | Same plan | Catches a falling rebook rate a month sooner | [weekly-report](../no-code-workflows/weekly-report.md) |

**Buy.** The receptionist, not a self-built voice agent: the three-year saving from building is about $35 a month for 50 extra hours of your time.

**Hire.** Once, if the builds above stall: $300-800 fixed, in your accounts, with a handover page.

**Refuse.** Retainers ($500 a month is your whole tool budget for one job), quote-only annual platforms, a custom app.

**Worked budget.** Assistant $20 + design $15 + receptionist $129 + automation $20 = $184 sticker, 0.5% of revenue. With hours, about $310 true cost. Break-even about 9 grooms a month across all of it. The lead-form and phone fixes together target 7-8 first visits (about $255), so the stack does not pay on first visits alone; at $156 of first-year value, two new clients a month cover it.

**Who owns it.** Name one person. If the owner grooms full time, the manager or lead receptionist owns the tools and gets one paid hour a week for it. A salon with no owner for its automations should stay on rungs 1-2.

## Multi-location (2-9 locations)

Assumptions: 4 locations at $35,000, $140,000 a month.

**Position.** The problems change. Leaks multiply by four, but the bigger cost is inconsistency: four different ways of answering the phone, quoting a doodle and replying to a review. Build-vs-buy becomes "what do we standardise centrally".

**Default.** One grooming software across all locations, on the tier that gives data access. One shared assistant workspace with a common shop profile, price rules and reply scripts. One platform for inbox and reviews, piloted at one location for 30 days before rollout.

**Build or hire.** This is where rung 4 earns its place:

| Project | Budget | Value test |
|---|---|---|
| Central call handling: one AI agent routing to the right location's booking | $2,500-8,000 build plus usage | 144 unanswered new-caller calls (4 x the single salon's 36) x one in eight = 18 clients: $612 a month on first visits, about $2,800 at $156 of first-year value |
| Cross-location weekly dashboard (rebook rate, no-shows, average ticket, reviews) | $1,500-4,000 | Finds the weakest location. Price the gain first: 2 rebook points on 440 grooms is about 9 bookings; if a third would otherwise be lost, that is 3 x $34, about $100 a month |
| Shared review-reply and DM workflow with location tags | $800-2,000 | Staff hours; consistent voice |

A build at $5,000 plus $300 a month of usage and upkeep is about $440 a month over three years, 0.3% of group revenue, against $612 of monthly first-visit contribution (about $2,800 of first-year value) in the call example.

**Precondition.** A named operations owner with four or more hours a week. Without one, buy a platform and accept its limits. Central or local booking is itself a decision: [central vs local booking](../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/central-vs-local-booking.md).

**Refuse.** Letting each location choose tools; per-location annual contracts signed before a pilot; custom software.

## Franchise systems and 10+ locations

**Franchisor.** The technology stack is part of what franchisees pay for, so building or commissioning proprietary pieces can be justified under the five conditions in [custom-development-and-ai-built-apps.md](custom-development-and-ai-built-apps.md). Negotiate enterprise terms and API access with the grooming software vendor first; that is usually cheaper than building around a closed system.

**Franchisee.** Your build-vs-buy choice is mostly made for you. Read the franchise agreement and operations manual for required software, approved vendors and technology fees before buying or building anything. Use what the brand supplies fully, then add only what the agreement allows: typically a general assistant for local content and review replies. Ask the franchisor in writing before connecting any outside tool to brand systems or client data.

**Large independent group.** Treat tools as a function with a budget (1-1.5% of revenue), an owner and a quarterly review. Detail: [multi-location and franchise ops](../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).

## Stage matters as much as type

| Stage | Build-vs-buy stance |
|---|---|
| Launch, first 6 months | Buy nothing beyond grooming software and a $0-20 assistant. Your hours go to getting clients |
| Filling the book | Fix lead response and missed calls: rungs 1-2, one rung 3 build |
| Full, raising prices | Stop buying lead tools. Spend on no-show prevention and time savings only |
| Adding staff or locations | Standardise scripts and prompts before adding tools; then rung 4 projects |

Growth ceilings that decide whether a build can ever pay back: [home-based capacity limits](../../02-pet-grooming/home-based-grooming/capacity-limits-and-growth-path.md) and [scaling a mobile fleet](../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md).

## How a groomer makes money with this

- **Find your column and adopt the default rung.** For three of the five types that means spending under $60 a month and building almost nothing.
- **Home-based and full?** Raise prices with 30-60 days' notice; skip the tools.
- **Mobile:** measure missed new-caller calls for 30 days. The phone stack breaks even at about 18; buy only above 30 a month.
- **Single salon:** build the lead-form reply first ($43 a month true cost against about $102 of first-visit contribution), buy the receptionist rather than building it, and name one owner for all of it.
- **Multi-location:** standardise software and scripts, pilot at one location, then pay for one scoped central-calls or dashboard project with a value test attached.
- **Franchisees:** read the agreement before you spend a dollar on outside tools.
