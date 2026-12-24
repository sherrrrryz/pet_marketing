---
title: Partner outreach with AI — list building, personalised first touch, follow-up, tracking
domain: ai
type: ai-loyalty-referral-and-community
angle: partner-outreach-with-ai
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, prompts-and-templates.md, community-and-event-content.md, ../../../03-pet-marketing/local-partnerships/fundamentals.md, ../../../03-pet-marketing/local-partnerships/outreach-scripts.md, ../../../03-pet-marketing/local-partnerships/partnership-agreements-and-tracking.md, ../../../03-pet-marketing/local-partnerships/vets.md, ../../../01-marketing/partnerships-community-marketing/partner-types-and-prospecting.md, ../../ai-x-marketing/ai-market-research/_overview.md, ../../risks-and-compliance/email-rules-can-spam.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Partner outreach with AI

Which partners are worth having and what to offer each is covered in [03-pet-marketing/local-partnerships](../../../03-pet-marketing/local-partnerships/fundamentals.md), with base scripts in [outreach-scripts.md](../../../03-pet-marketing/local-partnerships/outreach-scripts.md). This file covers the part AI changes: a groomer who used to contact three partners a year can research forty and write to the best twenty in an afternoon, with one true detail in each message.

The limit is equally clear. AI gets you the reply. The partnership starts when you walk in with referral cards and ten minutes of conversation. Emails with no visit behind them rarely lead anywhere (my judgment).

## The pipeline

| Stage | Who does it | Time |
|---|---|---|
| 1. Build a list of 40 local prospects | AI assistant with web search, you review | 30 min |
| 2. Score and pick the top 20 | AI proposes, you decide | 15 min |
| 3. Research one specific hook per prospect | AI, you spot-check | 30 min |
| 4. Draft first-touch messages | AI in your voice | 20 min |
| 5. Send from your own inbox, 10 a day | You | 10 min a day for 2-4 days |
| 6. Follow up twice | AI drafts, you send | 5 min each |
| 7. Visit the repliers in person | You | 20 min each |
| 8. Track referrals by partner, monthly thank-you | AI summarises tracker | 15 min a month |

## Stage 1-2: list building and scoring

Prompt for an assistant with web search (ChatGPT, Claude, Gemini or Perplexity):

```
I own [Salon], a dog grooming [salon / mobile van] in [city, ZIP]. I serve a radius of
about [X] miles. Search the web and build a table of up to 40 local businesses and
organisations that serve dog owners but do NOT offer grooming:
vet clinics, dog trainers, daycare/boarding without a groomer, dog walkers and sitters,
independent pet supply stores, rescues and shelters, breeders of coated breeds
(doodles, poodles, shih tzus), apartment communities that advertise as pet-friendly,
realtors who market to pet owners, dog-friendly breweries and cafes.
Columns: name, type, address, distance from [ZIP], website, public contact email or
contact form URL, owner or manager name if published, one line on what they do.
Only include what you actually found, with the source URL for each row. Write "not
found" rather than guessing an email. Exclude anything that offers grooming.
```

Check every row. Assistants invent email addresses and include businesses that closed. Drop any row without a source URL. Businesses that offer grooming are competitors; some daycares added it recently, so click through.

Then score:

```
Score each row 1-5 on: (a) how many dog owners they see per week at the moment those
owners need a groomer (new puppy, new adoption, new resident, matted dog), (b) whether
they have anything to gain from me, (c) distance. Explain each score in under 12 words.
Rank and give me the top 20.
```

Typical ranking for a salon (unsourced estimate; your town may differ): vet clinics without grooming, trainers running puppy classes, rescues, pet-friendly apartment communities, independent pet stores, sitters and walkers. For a mobile van: apartment communities and HOAs first, because one partner fills a whole route stop. See [apartment-complexes-and-hoas.md](../../../03-pet-marketing/local-partnerships/apartment-complexes-and-hoas.md).

## Stage 3-4: the hook and the first touch

A generic "let's partner" email gets ignored. One true, specific sentence about the prospect is what earns a reply.

```
For each of these 20 prospects, look at their website and public social pages and give
me ONE specific, verifiable detail I can mention (a class they run, a recent adoption
event, a breed they focus on, a policy like "dogs must be groomed before boarding").
Include the URL where you saw it. If you find nothing specific, say so.
```

Then draft:

```
Write a first-touch email to each prospect. Rules: under 110 words; plain text; from
me, [Name], owner and groomer; open with the specific detail; say in one sentence what
their clients get (the offer below); say in one sentence what they get; ask for a
10-minute stop-by on a named day, not a "call"; no buzzwords, no "synergy", no
"I hope this finds you well"; include my full postal address and "reply 'no thanks' and I
won't write again" at the bottom. Subject line under 6 words, lower case is fine.
Offers by type:
- Vet: free nail trim card for their clients' new-puppy packs, used once the vet says the
  puppy's vaccines allow it; nothing of value to the clinic or its staff; when I notice something unusual on
  their patient I tell the owner to call them and write down what I saw (no diagnosis)
- Trainer: $15 off first groom for class graduates, once their vet says vaccines allow it; I hand their card to every puppy owner
- Rescue: free first groom for adopted dogs within 30 days (we ask about bites, health, age and vaccines first), up to [N] a month, plus [N] free
  pre-adoption grooms a month
- Apartment: monthly on-site nail-trim hour or van day (same questions first, and my insurer's written yes); resident discount
- Sitter/walker: mutual referral, $15 credit each way, and we both tell the client about it
```

Example output for a trainer:

> Subject: your puppy class grads
>
> Hi Dana, I saw your six-week puppy class at Riverside Park just started a new session. I own Tidy Paws Grooming on Elm St and groom a lot of first-timers.
>
> I'd like to give every graduate $15 off a first puppy groom, once their vet says the puppy's vaccines allow it, with a gentle intro visit so clippers and dryers are not scary. In return I hand your card to every puppy owner who asks me about pulling and jumping, which is most of them.
>
> Could I drop off a stack of cards Thursday around 2? Ten minutes.
>
> Sam Ortiz, Tidy Paws Grooming, 214 Elm St, [City, State ZIP]
> Reply "no thanks" and I won't write again.

**Vets need extra care.** Never give a vet clinic or its staff anything of value for referrals: no cash, credit, free grooms, gifts or lunches. Some states restrict it and many clinics refuse it (check locally; unsourced). Any offer goes to the clinic's clients. Lead with what makes their life easier: you send owners to them, with a written note of what you saw. See [vets.md](../../../03-pet-marketing/local-partnerships/vets.md).

## Sending rules

- **Send from your own email, by hand, about 10 a day.** Do not buy a cold-email tool or a second domain for 40 emails. Bulk tools are how small businesses land in spam.
- **CAN-SPAM covers business-to-business email.** The FTC's guide says there is no B2B exception, requires a valid postal address and a working opt-out honoured within 10 business days, and lists penalties of up to $53,088 per violating email ([FTC CAN-SPAM guide](https://www.ftc.gov/business-guidance/resources/CAN-SPAM-act-compliance-guide-business)). The template above includes both. More in [email-rules-can-spam.md](../../risks-and-compliance/email-rules-can-spam.md).
- **Do not cold-text partners' mobile numbers** and do not use an AI voice agent to call them. See [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).
- Where there is only a contact form, use it, or call the front desk yourself and ask who handles local partnerships.
- Instagram DM works well for trainers, walkers and rescues. Keep it to three sentences.

## Follow-up cadence

| Day | Touch | Content |
|---|---|---|
| 0 | Email or DM | First touch |
| 4 | Reply on same thread | One line: "Still happy to drop cards by Thursday if useful." |
| 10 | Walk in or phone | Bring cards (a small gift is fine, except at a vet clinic); ask for the manager by name |
| 30 | Only if they engaged | Share one result: "Three of your grads have booked." |

After two unanswered touches and one visit, stop. Mark them "revisit in 6 months".

Expected funnel (unsourced estimate from typical local outreach): 20 contacted, 6-8 replies, 4-5 accept cards, 2-3 send at least one client in 90 days, 1 becomes a steady source of 2-4 clients a month. The whole value is in that last one or two.

## The partner tracker

One spreadsheet, one row per partner: type, contact, date of last touch, what you gave them (cards, code), their referral code, referrals this month, referrals total, revenue from their referrals, what you sent back to them, next action and date.

Give each partner a short code (VET-OAK, TRAIN-DANA) printed on their cards and add it to the "who can we thank?" intake answer described in [referral-program-automation.md](referral-program-automation.md). Monthly prompt:

```
Attached: partner tracker and this month's "who can we thank?" answers only (no client
names or contact details). Match answers to
partners (allow variants like "Oak Vet", "Dr. Patel"). Update referral counts. Then:
1) rank partners by referred revenue last 90 days; 2) list partners with zero referrals
in 90 days and suggest keep/refresh/drop; 3) draft a 3-sentence thank-you update for the
top 5 with their real numbers; 4) list partners I have sent nothing back to.
```

Item 4 matters. Partnerships die when the flow is one-way. Tell the trainer when you sent them someone.

For formal terms (who pays what, how long, exclusivity), use [partnership-agreements-and-tracking.md](../../../03-pet-marketing/local-partnerships/partnership-agreements-and-tracking.md). Have the assistant draft a one-page summary of what you agreed and email it to the partner; that is enough for most arrangements under a few hundred dollars a year.

## Worked example: solo mobile van

Assumptions (unsourced estimates): $110 a groom, 6 dogs a day, the van loses about 50 minutes a day driving between scattered stops. Outreach sprint targets 12 pet-friendly apartment communities within 6 miles. Three agree to a monthly "groom day" announced in the resident newsletter.

| Item | Number |
|---|---|
| Residents booking per community per month after 3 months | 4 |
| New recurring grooms per month | 12 |
| Kept from those grooms after fuel, supplies and card fees | 12 x $94 = $1,128 a month ($1,320 in sales) |
| Driving saved: four dogs at one stop skip about 3 drives of 8 minutes, on 3 groom days a month | about 75 minutes = roughly 1 extra dog a month, $94 kept, if there is a client to fill it |
| Cost | Resident discount $10 x 12 = $120; cards and flyers $40 |
| Net monthly gain | about $1,060, before paying yourself, and only with open slots |
| Time invested | 3 hours for the sprint, 2 hours of visits |

Route density is the reason this beats ads for a van; see [03-pet-marketing/mobile-route-density-marketing](../../../03-pet-marketing/mobile-route-density-marketing/).

## How a groomer makes money with this

- Block two hours this week for stages 1-4. Leave with 20 drafted emails you have personally checked.
- Send 10 a day from your own inbox. Visit every replier within a week with cards carrying a partner code.
- Add the partner code to your intake question so you can count who sends what.
- Run the monthly tracker prompt and send the top five a thank-you with real numbers. Drop partners that send nothing after two refreshes.
- Protect the one or two partners that produce: send them clients back, remember their staff at the holidays (a card only for vet clinics), and give their referrals your best slots, once you have asked about bites, health, age and vaccines.
