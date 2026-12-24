---
title: Marketing prompts - local search, reviews, social, ads, win-back and referrals
domain: ai
type: prompt-library
angle: marketing-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, setup-prompts.md, client-communication-prompts.md, image-and-video-prompts.md, ../ai-x-marketing/generative-copywriting/_overview.md, ../ai-x-marketing/ai-for-local-seo/_overview.md, ../ai-x-marketing/ai-review-management/_overview.md, ../ai-x-marketing/ai-paid-ads/_overview.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../risks-and-compliance/ftc-reviews-and-endorsements.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../01-marketing/local-seo-google-business-profile/, ../../03-pet-marketing/grooming-offers/_overview.md, ../../03-pet-marketing/reviews-and-reputation/responding-to-reviews.md, ../../03-pet-marketing/referral-programs/, ../../01-marketing/lapsed-customer-reactivation/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Marketing prompts

Eighteen prompts, ordered roughly by payoff for a typical groomer: get found locally, turn reviews into bookings, bring back lapsed clients, then social and ads. All assume your PROFILE, VOICE and GUARDRAILS blocks from [setup-prompts.md](setup-prompts.md) are saved in the chat tool. Placeholders are in [BRACKETS].

Three rules that apply to everything here:

- **Texts and emails need consent.** Marketing texts need opt-in and an opt-out line. Right before every send, including each later message in a sequence, remove anyone who opted out (STOP covers every pet on that number), has booked, has an open complaint or has lost the pet. Two-line summary and state detail in [tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md).
- **Reviews must be real.** Never ask AI to write a review, and do not offer a reward for a positive one; see [ftc-reviews-and-endorsements.md](../risks-and-compliance/ftc-reviews-and-endorsements.md).
- **Character limits and ad formats change.** Limits quoted below are from model knowledge `(unverified - check the platform)`.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Get found

### MKT-01 Google Business Profile description and services

**Feed in:** PROFILE, menu table, neighbourhoods. **Good output:** a description that names the city and the specific services in the first two lines, and service blurbs with your real prices.

```
Write my Google Business Profile business description (under 750 characters) and a short description for each service on my menu (under 300 characters each).

The reader is a pet owner searching on a phone for a groomer near [NEIGHBOURHOODS]. Lead with what we do and where, then what makes us different using facts from PROFILE. Mention services and breeds people actually search for, in natural sentences. Leave out phone numbers, links, offers and superlatives like "best", because Google's guidelines restrict them. Give me two versions of the main description.
```

### MKT-02 Four weeks of Google Business Profile posts

**Feed in:** what is happening this month (openings, seasonal issue, a new add-on). **Good output:** 4 posts of 150-300 characters (Google's suggested length), each about one thing, each with one call to action and a photo to take.

```
Write four weekly Google Business Profile posts for [MONTH]. This month: [OPENINGS, SEASONAL ISSUE, NEW SERVICE OR ADD-ON, ANY OFFER WITH END DATE].

Each post covers one topic, is 150 to 300 characters, starts with the useful point, names our city or neighbourhood once, and ends with one action (Book, Call). A post that names open times also says "We ask a few health and safety questions before we confirm." For each, describe the real photo I should take in the salon to go with it.
```

### MKT-03 Service or breed page for the website

**Feed in:** the service, who it is for, price, what happens step by step. **Good output:** 500-700 words a first-time owner could read, with a price section and 5 FAQs; nothing you do not actually do.

```
Write a web page for [SERVICE OR BREED, e.g. "Doodle grooming in CITY"]. The reader is a pet owner deciding whether to book with us for the first time.

Structure: a plain headline with the service and city; who it is for; what happens during the appointment step by step; how long it takes; price or price range from my menu and what changes the price; how often to book; five questions owners ask, with short answers; how to book. Use only facts from PROFILE and the notes below, and write in my VOICE. Then give me a page title under 60 characters and a meta description under 155.

NOTES: [YOUR PROCESS, TIMES, PRICE FACTORS]
```

### MKT-04 Questions people ask AI assistants

**Feed in:** PROFILE, FAQ BANK. **Good output:** 15 questions with 40-60 word factual answers you can publish on an FAQ page. Background in [ai-search-and-aeo](../ai-x-marketing/ai-search-and-aeo/_overview.md).

```
Pet owners now ask AI assistants things like "who grooms anxious doodles near [CITY]". List 15 specific questions a local owner might ask that my business is a good answer to. For each, write a 40 to 60 word answer in plain factual sentences that names my business, city and the relevant service, using only facts in PROFILE. I will publish these as an FAQ page, so each answer must make sense on its own. Any answer about a hurt, ill or badly matted pet says to see a vet first, and any answer about a dog that has bitten says we ask about it before giving a time.
```

## Reviews

### MKT-05 Review request sequence

**Feed in:** your review link, when clients are happiest (usually pickup). **Good output:** an ask of under 300 characters, one reminder, and a front-desk line; no incentive, sent to every client rather than only happy ones.

```
Write a review request I send to every client after a groom, not just the happy ones. If an injury or complaint is open, I hold it until that is settled, then send the same words. I need: (1) a text under 300 characters, for clients who agreed to texts, sent about two hours after pickup (next day if that falls outside 10am-7pm Monday to Saturday) that names [BUSINESS NAME], uses the pet's name and includes [REVIEW LINK], plus an email version for everyone else; (2) one reminder three days later, shorter, with a different angle, not sent to anyone who replied STOP; (3) one sentence my front desk says at pickup. In my VOICE. No reward for reviewing, and nothing that asks for a particular star rating. End texts with "Reply STOP to opt out".
```

### MKT-06 Reply to a positive review

**Feed in:** the review text. **Good output:** 2-4 sentences that mention something specific from the review and do not repeat the same template every time.

```
If this review mentions an injury, a sick pet or a death, write no reply: tell me to phone the client now, and to send a hurt or ill pet to a vet. Otherwise write a reply to this Google review in my VOICE, two to four sentences. Refer to one specific thing the reviewer said, and name the pet or the service only if they did. Do not confirm any visit, service or booking they did not mention. Do not copy phrasing from my last replies, shown below, so the replies do not look templated.

REVIEW: [PASTE]
MY LAST THREE REPLIES: [PASTE]
```

### MKT-07 Reply to a negative review

**Feed in:** the review, and your honest account of what happened. **Good output:** under 100 words, calm, no argument, no private details, an offline contact route. If a pet was hurt, call your insurer before you reply. Playbook in [negative-review-playbook.md](../../03-pet-marketing/reviews-and-reputation/negative-review-playbook.md).

```
Help me reply publicly to this negative review. The real audience is future clients reading it, so the reply should show that we listen and act, without arguing the facts in public.

If the review mentions a hurt, ill or dead pet, write no reply yet: tell me to phone the client now, send a hurt or ill pet to a vet, and call my insurer before replying. Otherwise, first tell me whether the reviewer has a fair point, based on my account. Then write a reply under 100 words: acknowledge the experience, say one thing about how we handle this kind of situation generally, and invite them to call [NAME] at [PHONE]. Reveal no details about the pet or the visit that the reviewer did not post. No excuses, no blame. Give me a firmer second version for the case where the review is factually false, still with no details and without saying whether they are a client.

REVIEW: [PASTE]
WHAT HAPPENED, PRIVATELY: [YOUR ACCOUNT]
```

### MKT-08 Mine your reviews for copy

**Feed in:** 30-100 reviews pasted (yours, and optionally competitors'). **Good output:** counted themes and exact client phrases to reuse as headlines.

```
Below are reviews of my business [AND OF TWO COMPETITORS]. Sort what people praise and complain about into themes and count how many reviews mention each. Quote the ten most vivid exact phrases clients used about us. Then tell me: the one strength I under-advertise, the one complaint to fix first, and three ad or web headlines built from clients' own words. Mark each exact quote "ask permission before use".

REVIEWS: [PASTE]
```

## Bring clients back

### MKT-09 Win-back sequence for lapsed clients

**Feed in:** how you define lapsed (for example 12+ weeks for a 6-week breed), any offer, open slots. **Good output:** three messages over about 10 days, each under 320 characters, the first with no discount. Strategy in [ai-rebooking-and-winback](../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md).

```
Write a three-message win-back sequence for clients who have not booked in [X] weeks and who agreed to marketing texts from us. Merge fields available: [PET NAME], [OWNER FIRST NAME], [LAST SERVICE].

Message 1 (day 0): a friendly check-in about the pet's coat being due, with the booking link, no discount. Message 2 (day 4): a helpful reason tied to [SEASON OR COAT ISSUE] and two specific open times. Message 3 (day 10): [OFFER, OR "no offer"] with an end date, and a line saying this is the last reminder. Each under 320 characters, asking "Any health change or bite since last time? Tell us before you book", naming [BUSINESS NAME], in my VOICE, ending "Reply STOP to opt out". I send texts only 10am-7pm Monday to Saturday. Also give an email version of message 1 with a subject line under 45 characters, ending with [POSTAL ADDRESS] and [UNSUBSCRIBE LINK].
```

### MKT-10 Fill this week's open slots

**Feed in:** the open slots and which clients are due. Text new pets on the waitlist only after a person has checked bites, health, age and vaccines. **Good output:** a short text to due clients, a waitlist text, and a story post; no price cut unless you chose one.

```
I have these open appointments: [DAY/TIME/GROOMER]. Write: (1) a text to clients who are due or overdue offering these exact times, first to reply gets each one once I confirm; (2) a text to my waitlist that names no time to new pets and asks about bites, health, age, vaccines and mats first; (3) a short Instagram or Facebook story caption that says "New dogs: a few questions before we confirm"; (4) the reply I send before confirming a regular: "Any change in health, or any bite, since last time?" Make the openings sound like good news rather than desperation, and do not offer a discount unless I list one here: [OFFER OR NONE]. Texts go only to clients who agreed to marketing texts, 10am-7pm Monday to Saturday: under 320 characters, starting with [BUSINESS NAME], ending "Reply STOP to opt out".
```

### MKT-11 Monthly email newsletter

**Feed in:** 3-5 things from this month. **Good output:** about 250 words, one main story, one booking prompt, three subject lines.

```
Write this month's client email, about 250 words. Contents: [SEASONAL COAT TIP], [SHOP NEWS], [PET OF THE MONTH - OWNER HAS APPROVED], [HOLIDAY OR SCHEDULE NOTE], [OFFER IF ANY]. Lead with the most useful item for the pet owner. One booking button line, placed after the first section. Give three subject lines under 45 characters and one line of preview text. End with a footer: [BUSINESS NAME], [POSTAL ADDRESS], [UNSUBSCRIBE LINK].
```

### MKT-12 Referral programme copy

**Feed in:** the reward on both sides and how it is tracked. Leave out vets and clinic staff: they get no reward. Never tie the reward to a review. **Good output:** a 2-sentence explanation, a counter card, a text, and a line staff can say. Design help in [referral-programs](../../03-pet-marketing/referral-programs/).

```
My referral offer: existing client gets [REWARD], new client gets [REWARD], tracked by [METHOD]. Vets and vet clinic staff cannot earn it. Write: a two-sentence explanation; text for a card at the checkout counter (under 40 words); a text message to send after a client's third visit, only to clients who agreed to marketing texts, naming [BUSINESS NAME] and ending "Reply STOP to opt out"; and one natural sentence staff say at pickup when an owner compliments the groom. Then list anything about the offer a client could find confusing.
```

## Social

### MKT-13 One-month social calendar

**Feed in:** how many posts a week you will really do, what you can film. **Good output:** a table you can follow, about 70 percent real dogs from your table.

```
Plan [NUMBER] posts a week for four weeks for [INSTAGRAM / FACEBOOK / TIKTOK]. I can realistically shoot: [BEFORE/AFTERS, TIMELAPSES, STAFF, TIPS]. Give a table: date, format, topic, the opening line, the shot I need, and the action for the viewer. Most posts should show real dogs we groomed; add a few owner-education posts and at most one promotional post a week. Mark the posts that need an owner's photo permission.
```

### MKT-14 Captions from today's dogs

**Feed in:** a line about each photo (pet, breed, service, anything funny), only for pets whose owner gave a written yes to posting. **Good output:** captions of 1-3 lines that sound like you, each different.

```
Write captions for today's photos. For each: one to three lines in my VOICE, a different angle each time (the transformation, the personality, a care tip, the owner's reaction), city or neighbourhood mentioned in about one in three, and five relevant hashtags including two local ones. Do not state facts about the dog I did not give you.

PHOTOS: [PET NAME, BREED, SERVICE, ONE DETAIL - PER PHOTO]
```

### MKT-15 Local community post (Nextdoor, Facebook groups)

**Feed in:** group rules, what you are announcing. **Good output:** reads like a neighbour, not an ad; useful first.

```
Write a post for [NEXTDOOR / LOCAL FACEBOOK GROUP] introducing my grooming business to neighbours in [AREA]. Group rules: [PASTE OR SUMMARISE]. Write it as a neighbour: who I am, one useful seasonal tip for local dog owners, what I offer and where, and how to reach me. Under 120 words, no hard sell, no hashtags.
```

## Ads and offers

### MKT-16 Google Search ad set

**Feed in:** the service, area, offer, landing page. **Good output:** 15 headlines of up to 30 characters, 4 descriptions of up to 90, keywords and negatives, with character counts shown. See [ai-paid-ads](../ai-x-marketing/ai-paid-ads/_overview.md) before spending, and set a daily budget cap and a stop date first.

```
Write a responsive search ad for [SERVICE] in [CITY/AREA]. Give 15 headlines of at most 30 characters and 4 descriptions of at most 90 characters, with the character count beside each. Include the city, the service, a real differentiator from PROFILE, the price or "from $X" if I list one, and a booking action. Then suggest 15 phrase-match keywords and 20 negative keywords (for example jobs, school, DIY, free). Offer: [OFFER OR NONE].
```

### MKT-17 Meta ad for new clients

**Feed in:** the offer, target client from SET-05, the real photo or video you will use (the owner must have said yes in writing to paid ads, not just posting). Set a daily budget cap and a stop date first. **Good output:** three angles, each with primary text, headline and what the creative shows.

```
Write three Facebook and Instagram ad variations aimed at [IDEAL CLIENT] within [X] miles of [AREA]. Offer: [NEW-CLIENT OFFER AND END DATE]. Each variation takes a different angle (convenience, gentle handling, the result). For each give primary text under 125 characters, a headline under 40, and a description of the real photo or video to use. Make no claim PROFILE does not support.
```

### MKT-18 Offer builder and sanity check

**Feed in:** goal, average ticket, how full you are. **Good output:** three offers with margin math; at least one that is not a discount. Background in [discount-discipline.md](../../03-pet-marketing/grooming-offers/discount-discipline.md).

```
I want to [GOAL: fill weekdays / win new clients / raise add-on sales]. My average ticket is $[X], my book is about [Y]% full, and a groom costs me roughly $[Z] in labour and supplies. Propose three offers, at least one of which adds value instead of cutting price. For each: the exact wording, who it targets, what it costs me per booking, what it costs if [X]% of the people who use it would have booked anyway, and how many extra bookings I need to come out ahead. Then tell me which you would run and why.
```

## How a groomer makes money with this

Worked example, 3-groomer salon at about $35,000 a month, $78 average ticket (assumptions; all results are unsourced estimates):

| Prompt | Realistic result | Monthly value |
|---|---|---|
| MKT-09 to 300 opted-in lapsed clients | 8% rebook = 24 grooms | 24 x $78 = $1,872 in sales, about $740 kept after commission and supplies, once; then recurring for those who stay |
| MKT-10 weekly | 3 extra filled slots a week (some of them by the same win-back clients) | 13 x $78 = about $1,000 in sales, about $400 kept |
| MKT-05 to every client | 10 extra reviews a month, better map ranking | Indirect; a few extra new clients a month |
| MKT-01 to MKT-03 | One-time, 2 hours | Indirect; compounding |

- Start with MKT-09 and MKT-10: they sell to people who already know you and cost little more than a text. Send only to clients who agreed to marketing texts and have not opted out.
- Then make MKT-05 automatic through your grooming software, only if every client gets the same public link whatever they rate (test it by rating yourself low), or the workflow in [review-request-and-reply.md](../no-code-workflows/review-request-and-reply.md).
- Run paid ads (MKT-16, MKT-17) with a daily cap and a stop date, and only when the book has room and the phone is answered; otherwise you pay for leads you lose. See [missed-calls-and-after-hours](../../05-lead-conversion/general/missed-calls-and-after-hours/).
- Read every output before sending. The AI does not know that Mrs. Lee's dog died in October.
