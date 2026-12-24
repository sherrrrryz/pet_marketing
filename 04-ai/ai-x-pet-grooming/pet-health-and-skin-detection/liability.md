---
title: Liability when groomers talk about pet health or use AI health tools — exposures, documentation, waiver wording, mistakes
domain: ai
type: pet-health-and-skin-detection
angle: liability
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, groomer-scope-of-practice.md, vet-referral-workflow.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/cost-of-getting-it-wrong.md, ../../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md, ../../../02-pet-grooming/insurance-liability/claims-scenarios.md, ../../../02-pet-grooming/insurance-liability/coverage-types.md, ../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md, ../../../02-pet-grooming/client-policies-forms/senior-and-health-release.md, ../../../02-pet-grooming/client-policies-forms/emergency-vet-authorization.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Liability when groomers talk about pet health or use AI health tools

General information, not legal advice. No court case about a groomer relaying an AI app's health result was found in research, so most of this file is risk reasoning from general principles (model knowledge), clearly marked. Ask your insurer and a local lawyer the questions listed below. This file also covers the mistakes-and-failure-modes angle for this type.

## Five exposures, ranked by how likely they are for a small shop

| # | Exposure | How it happens | Who comes after you | Likelihood (unsourced estimate) |
|---|---|---|---|---|
| 1 | **Blamed for a pre-existing condition** | Owner sees a sore, lump or ear problem after a groom and assumes you caused it | Owner: refund demand, bad review, small claims | High. This is the everyday one |
| 2 | **False reassurance** | "It's just a fatty lump." Owner waits. It was not | Owner: negligence claim for the delay | Medium |
| 3 | **Wrong alarm or wrong label** | "That's mange." Owner pays for a vet visit, or tells others the dog from your shop "had mange" | Owner; possibly another client or a breeder | Medium |
| 4 | **Unlicensed practice** | Diagnosing, recommending medication, scaling teeth, advertising a "health scan" | State veterinary board: cease-and-desist, citation, fine. Insurer may deny related claims | Low frequency, high consequence |
| 5 | **Assumed duty** | You sell or promise a check that "catches problems early", then miss something visible | Owner: "I paid for a check and you missed it" | Low, rises if you charge for the check |

Exposure 1 is where documentation pays for itself immediately. A Canadian small-claims tribunal case shows the pattern: a groomer noticed discoloration under a dog's skin, stopped and advised a vet visit; the owner later claimed the groomer had burned the dog; the groomer had given a goodwill refund without admitting fault; the tribunal did not order the groomer to pay the vet costs, and the dispute turned on whether a pre-existing condition was involved ([CTV News on the BC Civil Resolution Tribunal decision](https://bc.ctvnews.ca/groomer-not-required-to-pay-vet-costs-after-owner-claims-dog-was-badly-burned-crt-1.6018950)). The groomer's contemporaneous account of what was seen and said was the defence.

## What AI adds to each exposure

| AI use | Effect on exposure |
|---|---|
| LLM formats your own observations into a dated report with photos | Lowers 1 and 2. A consistent written record is strong evidence |
| LLM output adds a disease name or cause you did not say ("consistent with yeast dermatitis") and you send it unread | Raises 3 and 4. A written diagnosis is worse than a spoken one because it is permanent and forwardable |
| You run a client's photo through a health app or chatbot and report the answer | Raises 2, 3 and 4 together. The tool's vendor disclaims everything in its terms; the statement was made by your business |
| You market "AI skin and coat health scan" | Creates 4 (holding out) and 5 (assumed duty) before you groom a single dog |
| Client photos and health notes stored in a chatbot or an unsecured phone album | Privacy and client-trust exposure; see [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md) |

Accuracy context that matters for the second and third rows: no premarket review applies to animal health apps ([FDA](https://www.fda.gov/animal-veterinary/animal-health-literacy/how-fda-regulates-animal-devices)), and the accuracy figures for consumer photo checkers found in research were vendor-supplied (see [consumer-ai-health-apps.md](consumer-ai-health-apps.md) and [fundamentals.md](fundamentals.md)). General chatbots can also state things that are simply wrong; see [hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

## The documentation standard

Do these on every dog, and you have an answer when exposure 1 happens.

1. **Check-in look, with the owner present.** 30 seconds: run hands over the dog, look in both ears, lift the lips. Anything visible gets said out loud and photographed before the owner leaves. "There's a scab behind the left ear. I'm taking a photo so we both have it."
2. **Photos with automatic timestamps**, saved to the client record, not a personal camera roll. Include something for scale.
3. **Findings in observation language** (location, size, color, reaction), per [groomer-scope-of-practice.md](groomer-scope-of-practice.md).
4. **What you did and did not do** around the finding ("avoided the area", "did not clean left ear").
5. **Owner notified: time and channel.** A text creates the record for you.
6. **Under matting, tell the owner in advance** that skin problems may be revealed once the coat is off, and get the matted-coat release signed before starting. If a mat circles a leg, tail, ear or neck, or there are open sores, swelling, a bad smell or maggots, do not clip: vet first.
7. **Keep records for at least as long as your state's limitation period for property damage or negligence claims.** Periods are commonly two to four years but vary (model knowledge; check your state). Keeping records three to five years is a practical default.
8. **If something goes wrong, get the animal care first, then follow your incident protocol** and call your insurer the same day, before offering money. Most policies require prompt notice, according to practitioner guidance (search summary; read your own policy). Procedure: [incident-response-protocol.md](../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md).

## Wording for your client agreement

Have a local lawyer review before use. Waivers can limit ordinary claims but generally do not excuse gross negligence or intentional acts, and enforceability differs by state; see [waivers-what-they-do-and-dont.md](../../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md).

```
HEALTH OBSERVATIONS
[Salon] staff are pet groomers, not veterinarians. During grooming we
may notice and tell you about changes in your pet's skin, coat, ears,
eyes, mouth, weight or behavior. These are observations only. They are
not a veterinary examination, diagnosis, or treatment advice, and the
absence of a comment does not mean your pet is healthy. Please consult
your veterinarian about any concern.

Grooming can reveal or aggravate conditions that already exist,
including skin problems hidden under matted coat. We will stop and
contact you if we see something that concerns us.

[ ] I agree that [Salon] may photograph my pet for its grooming record.
[ ] I agree that [Salon] may share observations and photos with my
    veterinarian: ______________________ (clinic name)

We use software, including AI writing tools, to format our grooming
notes. We do not use AI to assess your pet's health.
```

The sentence "the absence of a comment does not mean your pet is healthy" is the one that addresses exposure 5.

## Questions to ask your insurer this week

1. Does my policy's professional liability (or "care, custody and control" / animal bailee) coverage respond to a claim that I gave wrong advice about a pet's condition, or only to physical injury during grooming?
2. Is there an exclusion for services requiring a licence I do not hold (veterinary practice)? Most professional policies exclude unlicensed acts (model knowledge, verify).
3. Does offering a paid "wellness check" change my class of business or premium?
4. If I refund a client as goodwill, does that affect coverage of a later claim?
5. Are photo records and texts acceptable evidence of notification?

Coverage types are explained in [coverage-types.md](../../../02-pet-grooming/insurance-liability/coverage-types.md).

## Mistakes and failure modes

| Mistake | What goes wrong | Fix |
|---|---|---|
| Reassuring to be kind | Owner delays the vet; you gave the reason | "I can't judge that" is the kind answer |
| Naming the condition because you have seen it a hundred times | You are probably right, and it is still unlicensed practice | Describe; let the vet name it |
| Recommending a product as a cure ("this shampoo clears that up") | Treatment advice; product-liability flavor if the dog reacts | Recommend products for coat care and comfort only |
| Cleaning or shaving the problem area before anyone sees it | Destroys what the vet needed to see; you may be blamed for the irritation | Leave it, photograph it, call |
| Telling the owner only verbally at a busy pickup | No record; owner later says nobody told them | Text the report every time |
| Sending the AI-written report without reading it | The model "helpfully" added a likely cause | Run the checker prompt; read before sending |
| Posting a lesion photo on social media as a "look what we found" story | Privacy, embarrassment, implied diagnosis in public | Never post health findings, even with permission, unless the vet outcome is known and the owner wrote the story |
| Calling the service a "scan", "screening" or "exam" | Holding out; assumed duty | "Grooming check and photo report" |
| Charging for the check and skipping it when busy | Paid-for duty not performed | Include it in every groom or do not sell it |
| Staff member photographs a client's dog with a personal health app "just to see" | Your business is now the source of a diagnosis | Written rule: no health apps on client pets |
| Ignoring your own records ("that lump's always been there") | It doubled since March and the record shows it | Re-measure every visit; compare numbers, not memory |
| Arguing with the owner's app or their vet | You lose either way | State your observation; defer to the vet |

## Cost comparison

| Item | Cost |
|---|---|
| Voice-note report and photos per dog | Under 1 minute of staff time |
| General AI assistant subscription used for formatting | About $20 a month per seat for the mainstream paid tiers (unverified — check vendor site; see [tools-landscape](../../tools-landscape/general-assistants.md)) |
| One refund plus vet bill paid "to make it go away" on a disputed pre-existing sore | $300-$1,000 (unsourced estimate) |
| One-star review naming your shop for "giving my dog an infection" | Lost bookings you cannot measure |
| A veterinary board complaint | Legal fees and time, even if dismissed |

Two forms reduce the exposure: the [senior and health release](../../../02-pet-grooming/client-policies-forms/senior-and-health-release.md) and the [emergency vet authorization](../../../02-pet-grooming/client-policies-forms/emergency-vet-authorization.md).

## How a groomer makes money with this

- Liability control is a cost lever: preventing one disputed-condition refund a quarter ($300-$1,000) covers the software many times over, though not the staff time if you pay extra for the check ([full costs](revenue-impact-and-metrics.md)).
- Add the health-observations clause to your client agreement and have every active client re-sign at their next visit.
- Make the 30-second check-in look with the owner present a non-negotiable step; it prevents the most common dispute.
- Call your insurer with the five questions and write the answers in your policy folder.
- Ban health apps on client pets in writing and have staff initial it.
- Review ten sent report cards a month for diagnosis language; coach the groomer whose notes drift.
