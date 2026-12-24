---
title: Negative Review Handling with AI — The 24-Hour Procedure
domain: ai
type: ai-review-management
angle: negative-review-handling
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, response-prompts-by-scenario.md, ftc-safe-practices.md, platform-ai-features.md, review-mining-for-insights.md, ../../risks-and-compliance/ftc-reviews-and-endorsements.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../ai-x-pet-grooming/ai-client-communication-and-records/difficult-conversation-scripts.md, ../../ai-x-pet-marketing/pet-owner-trust-and-ai-acceptance/complaint-recovery.md, ../../../01-marketing/reviews-reputation/responding-to-negative-reviews.md, ../../../01-marketing/reviews-reputation/review-removal-and-disputes.md, ../../../03-pet-marketing/reviews-and-reputation/negative-review-playbook.md, ../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md, ../../../02-pet-grooming/insurance-liability/claims-scenarios.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Negative Review Handling with AI — The 24-Hour Procedure

A bad review costs most when it is the newest thing on the profile, has no reply, and describes a hurt animal. AI helps with speed, tone and paperwork. It does not replace the phone call.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Where AI helps and where it is dangerous

| Task | Use AI? | Note |
|---|---|---|
| Getting alerted to a new review | Yes (tool notifications, not really AI) | Turn on Google Business Profile email and app notifications; review tools add SMS alerts |
| Classifying severity | Yes | Prompt below |
| Drafting the private outreach message | Yes | You edit |
| Drafting the public reply | Yes, with the scenario prompts | Human approves every one; never auto-post |
| Reconstructing what happened | Partly | AI can summarize your own notes, texts and photos into a timeline. It cannot know facts you did not give it |
| Deciding fault, refund or vet-bill payment | No | Your decision, and your insurer's if there is a claim |
| Writing the removal request | Yes | It is good at matching facts to a policy category |
| Auto-replying to negative reviews with no human | No | One invented sentence in an injury reply can become evidence |

## The procedure

### Hour 0-1: triage

**If the review mentions a hurt or ill pet, call the client first, before the prompt below or any record check.** If the pet is still bleeding, in pain, limping, squinting, struggling to breathe, collapsed, having a seizure, unable to stand or not itself, tell them to go to a vet now.

Paste the review into your assistant with this prompt.

```
[PASTE BUSINESS PROFILE]
Classify this review for a pet grooming business. Return:
1. Severity: A (pet injury, illness, death, escape, alleged abuse) / B (service quality: haircut, matting, shave-down) / C (price, policy, scheduling, wait time, rudeness) / D (likely not a real client, off-topic, or abusive)
2. The specific claims made, as a numbered list, each marked "checkable in our records" or "opinion"
3. What I should look up before replying (appointment record, intake notes, photos, texts, camera, who groomed)
4. Whether this looks like it could become an insurance claim, a chargeback, or a wider social-media post, and why
5. Recommended order of actions for the next 24 hours. If the pet could be hurt or ill, the first action is to phone the client now and send the pet to a vet
Do not draft a reply yet.

REVIEW ([STARS], [PLATFORM], posted [DATE]): [PASTE]
```

### Hour 1-4: get the facts, then call

- Pull the appointment record, intake notes, any matting or senior release, before/after photos, the text thread, and talk to whoever groomed the dog.
- Severity A: if you have not reached the client yet, keep calling yourself. Listen first. Ask how the pet is. Do not argue the facts on the call. Call your insurer the same day, and promise no payment or refund, spoken or written, until they agree; many policies require prompt notice (check your policy). Grooming-side detail: [incident response protocol](../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md) and [claims scenarios](../../../02-pet-grooming/insurance-liability/claims-scenarios.md).
- Severity B and C: text or call. A two-line message is enough to open.

Private outreach prompt:

```
Write a short text message (max 320 characters) from me, [OWNER NAME], to a client who left a [STARS]-star review about [ONE-LINE ISSUE]. Tone: human, direct, not defensive. Start with my name and [BUSINESS]. Say I read their review, I want to understand what happened from their side, and ask whether their pet is hurt, sore or unwell now, and if so to call their vet straight away. Then ask for a good time to call today or tomorrow. Do not mention the review being public, do not ask them to change it, do not offer money.
```

### Hour 4-24: public reply

Use the matching prompt in [response-prompts-by-scenario.md](response-prompts-by-scenario.md). Post once. Do not get into a back-and-forth under the review; if the reviewer adds more, your second reply is one line pointing to your phone number.

Speed target: within one business day. 80% of consumers say they are likely to use a business that answers all of its reviews, and 42% are unlikely to use one that never does ([BrightLocal](https://www.brightlocal.com/research/local-consumer-review-survey/), read Dec 2026); an unanswered 1-star is the worst state to leave a profile in.

### Day 2-14: recover and learn

- Fix what was actually wrong (redo the groom, refund what is fair; after an injury, no money until the insurer agrees). Give it because it is right, with no condition about the review. Offering money or a freebie in exchange for changing or deleting a review is prohibited by Google's policy ([contribution policy](https://support.google.com/contributionpolicy/answer/7400114?hl=en)), and the FTC's rule Q&A says that while the rule itself does not ban incentives for removing negative reviews, such offers could be an unfair practice under the FTC Act ([FTC Q&A](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers), verified first-hand 2026-12-24).
- If the client is satisfied, some will edit the review on their own. You may tell a client that reviews can be edited if they ask; do not request it.
- Log it: date, category, root cause, fix. Feed the log into the quarterly mining session in [review-mining-for-insights.md](review-mining-for-insights.md).
- The only real cure for one bad review is recent good ones. Check that your automated requests are running.

## Things you must not do

- **Threaten.** Section 465.7 of the FTC rule covers suppressing reviews through groundless legal threats, intimidation or false accusations, as lawyers summarizing the rule describe it ([KJK](https://kjk.com/2026/08/06/ftc-consumer-review-rule-enforcement-what-businesses-need-to-know/)). A "cease and desist" drafted by ChatGPT and sent to an unhappy client is exactly the wrong use of AI.
- **Ban reviews in your service agreement.** The Consumer Review Fairness Act makes form-contract clauses that restrict or penalize honest reviews void and enforceable against the business by the FTC and states ([statute text](https://www.govinfo.gov/link/statute/130/1355)). If your intake form has a "no negative reviews" or "fee for defamatory reviews" clause, remove it.
- **Disclose private details.** Do not post that the dog bit staff, has a health condition, or that the client owes money, unless the reviewer already said so.
- **Post fake positives to bury it.** Covered by the FTC rule; see [ftc-safe-practices.md](ftc-safe-practices.md).
- **Pay a "review removal" service that guarantees deletion.** Google does not sell removal and only takes down reviews that break its content policy, so nobody can honestly guarantee a deletion.

## Requesting removal

Only reviews that break the platform's content policy come down. "Unfair" is not a category.

**Google** (process as described in 2026 third-party guides such as [Heymark](https://heymark.ai/en/solutions/report-google-business-profile-review/); confirm in your own profile):
1. In your Business Profile or on Google Maps, open the review, choose the three-dot menu, **Report review**, and pick the category (fake engagement / spam, conflict of interest, off-topic, harassment, and so on).
2. Track it in Google's **Reviews Management Tool** (search that name while signed in).
3. If Google finds no violation, you get one appeal per review; you can submit up to 10 reviews in an appeal. Name the policy and attach evidence.
4. Timing is uncertain; guides in 2026 report anything from days to weeks.

**Yelp:** report from the review's flag icon in Yelp for Business. Yelp does not remove reviews for being negative and its recommendation software is automated.

**Facebook:** recommendations cannot be deleted individually; you can report one, and Meta says star-only recommendations cannot be reported (per [Cloutly's 2026 guide](https://cloutly.com/blog/facebook-reviews/) quoting Meta's help text). Turning Recommendations off hides all of them, good ones included.

**Nextdoor:** report the post or comment through the menu on the post; a civil reply from your Business Page is usually the better move.

Evidence prompt:

```
I am appealing a Google review removal decision. Using only the facts below, write an appeal of under 150 words. Start by naming the single policy category that applies ([fake engagement / conflict of interest / off-topic / harassment]). Then give the facts as 3-4 bullet points, each one verifiable. No emotion, no speculation about who wrote it.

FACTS: [PASTE]
REVIEW TEXT: [PASTE]
```

## When it spreads beyond the review

If the complaint is also on a local Facebook group, Nextdoor or TikTok, the same rules apply: one calm statement, the owner's name and phone number, no facts about the pet. Ask an assistant to draft the statement in three lengths (2 sentences, 5 sentences, a longer version for your own page) so you are not improvising at midnight. Incident communication at depth belongs to the pet-marketing domain's crisis-and-incident-communication type.

## See also in other domains

Non-AI treatment of the same ground: [01-marketing/reviews-reputation/responding-to-negative-reviews.md](../../../01-marketing/reviews-reputation/responding-to-negative-reviews.md); [01-marketing/reviews-reputation/review-removal-and-disputes.md](../../../01-marketing/reviews-reputation/review-removal-and-disputes.md); [03-pet-marketing/reviews-and-reputation/negative-review-playbook.md](../../../03-pet-marketing/reviews-and-reputation/negative-review-playbook.md); [02-pet-grooming/safety-animal-handling/incident-response-protocol.md](../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md); [02-pet-grooming/insurance-liability/claims-scenarios.md](../../../02-pet-grooming/insurance-liability/claims-scenarios.md).

## How a groomer makes money with this

1. Turn on instant notifications for new Google reviews and assign one named person to respond within one business day.
2. Print the severity table and the "must not do" list and keep them at the desk. In an A-severity case, the order is always: call the client at once and send a hurt pet to a vet, call the insurer the same day, then a short public reply. Promise no money before the insurer agrees.
3. Save the triage, outreach and appeal prompts. A bad review at 9 pm is when you least want to write from scratch.
4. Delete any anti-review clause from your service agreement this week.
5. Protect the revenue at stake: one visible, unanswered injury review can cost more new clients in a month than your whole ad budget brings in (unsourced estimate). A calm reply plus five fresh reviews in the following weeks is the recovery plan.
