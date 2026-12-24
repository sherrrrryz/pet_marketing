---
title: Photo-based quoting tools — where photos arrive and where to keep them
domain: lead-conversion
layer: pet-industry-specifics
type: photo-based-quoting
angle: tools
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [playbook.md, limits-and-disclaimers.md, ../grooming-software-lead-capture/feature-comparison.md, ../grooming-software-lead-capture/gaps-and-workarounds.md, ../grooming-intake-before-quoting/form-templates.md, ../../../04-ai/_taxonomy.md]
builds_on: [../../general/text-and-sms-conversion/tools-and-vendors.md, ../../general/chat-dm-and-gbp-messaging/unified-inbox-tools.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools for photo-based quoting

General texting and inbox tools are compared in Layer 1 ([text tools and vendors](../../general/text-and-sms-conversion/tools-and-vendors.md), [unified inbox tools](../../general/chat-dm-and-gbp-messaging/unified-inbox-tools.md)); grooming software as a whole is compared in [feature comparison](../grooming-software-lead-capture/feature-comparison.md). This file answers narrower questions: through which channels can an owner send a photo, what did vendor documentation confirm, and where should the photo live afterward. Software features change often; verify in a trial before relying on any of this.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What a photo-quote setup needs

1. **An inbound channel that accepts pictures** from someone who is not yet a client.
2. **A fast way to reply** with saved templates.
3. **A place to store the photo against the pet**, with the quote.
4. **A way for anyone at check-in to see it.**

A solo groomer can meet all four with a phone. A multi-groomer salon needs the photo to reach the person at the door.

## Inbound channels

| Channel | Receives photos from non-clients? | Notes |
|---|---|---|
| Business mobile number (native texting, iMessage/RCS/MMS) | Yes | Simplest. Use a dedicated business phone or line so quotes do not live on a personal number |
| Instagram and Facebook DMs | Yes | Natural for photos. Saved replies are built in to Meta's inbox `(model knowledge; check current features)`. Move confirmed bookings to text |
| Business texting or unified-inbox service | Usually, but confirm inbound picture messaging (MMS) is included on your plan and number type | Vendors differ and some charge more for picture messages `(model knowledge)`. Ask before signing |
| Grooming software's two-way messaging | Depends on the product. Gingr's Messaging Bundle and Kennel Connection's Unlimited SMS add-on list picture messages ([Gingr](https://www.gingrapp.com/pricing), [Kennel Connection](https://www.kennelconnection.com/pricing)); no vendor page read says whether a stranger's inbound photo lands in the thread | Test it: text a photo to your own software number |
| Web form with a file-upload field | Yes | Good for after-hours. See the quote-request form in [form templates](../grooming-intake-before-quoting/form-templates.md) |
| Online booking photo question | Yes, inside the booking flow | See MoeGo below |
| Email | Yes | Slow; use only if the owner prefers it |
| Landline | No | If your published number is a landline, add a text-enabled number for photos or text-enable the landline through a provider `(model knowledge)` |

## What grooming software documentation confirms

| Product | Photo-related capability found | Source |
|---|---|---|
| MoeGo | "Pet image" is an optional system question in online booking, letting clients add a photo of the pet; it is also a default pet question on intake forms. Intake-form links can be shared by text, email, website or the message center. Coat-type questions can carry uploaded reference images | [Online booking questions](https://help.moego.pet/en/articles/12642776-online-booking-questions-setting), [intake forms](https://help.moego.pet/en/articles/11116728-setting-up-your-intake-forms) |
| DaySmart Pet | Client record has a Photos tab for before/after pictures or pictures of what the client wants; files are uploaded from the computer | [Quick start guide](https://help.daysmartpet.com/en/articles/9312213-quick-start-guide-for-daysmart-pet) |
| Groomsoft | Home page describes online appointment requests; a customer review on the page mentions uploading pictures of dogs. No detail on client-submitted photos | [Groomsoft](https://www.groomsoft.com/) |
| PetLinx | Home page describes online booking where clients update pet details and detailed grooming notes; no photo feature described there | [PetLinx](https://www.petlinx.com/) |
| Pawfinity | Pet photos can be stored at no extra charge; client-submitted photos are not mentioned | [Pawfinity pricing](https://www.pawfinity.com/pricing/) |
| Gingr | The intake article retrieved covers portal pet profiles, vaccination uploads and agreements; photos are not mentioned | [Gingr](https://www.gingrapp.com/blog/5-ways-to-streamline-your-pet-care-client-intake-process-gingr) |

Practical reading: for a lead who is not yet in your system, the photo will usually arrive by text or DM, outside the grooming software. The software's job is storage after you book them. MoeGo's pet-image question is the one documented way found to collect the photo inside the booking flow itself.

## Three setups

### Solo or home-based: phone only

- One business number with picture messaging.
- Saved replies in the phone's text-replacement or keyboard shortcuts: type `;photo` to expand the request, `;good`, `;tangle`, `;matted` for the three replies ([photo-request scripts](photo-request-scripts.md)).
- A shared album called "Quotes" with the dog's name and date in the caption; move the picture to the pet profile when they book.
- Cost: nothing beyond the phone plan `(unsourced estimate)`.

### Salon with a front desk: shared inbox plus software

- A text-enabled business number that the desk and the groomers can all see (a business texting app or the grooming software's messaging, if it accepts inbound pictures).
- Instagram and Facebook inboxes with the same saved replies.
- Rule: whoever books the dog uploads the quote photos to the pet record and types the quote note before the conversation is closed.
- The groomer opens the pet record at check-in.

### Multi-location: routed and audited

- One number per location or a central team with location tags.
- Central range tables; photo quotes logged in a shared sheet with a link to the final ticket.
- Weekly sample audit by a manager ([playbook](playbook.md)).

## Form upload fields

If you use a general form builder for the quote-request form, check five things:

1. The upload works from a phone camera roll in one tap.
2. More than one image is allowed.
3. The file-size limit accepts a normal phone photo (often several megabytes).
4. You are notified immediately by text or email, with the image attached or linked.
5. The form and its thank-you screen say: "If your pet is hurt or unwell, call your vet now."

A form that accepts the photo and then sits unread until tomorrow is worse than a text number.

## Storage and retention

- Store photos on the pet record, not in a personal camera roll. Staff phones leave with staff.
- Name or caption each with the date and "quote" so it is not confused with an after photo.
- Photos of leads who never booked: delete on a schedule, for example after 90 days `(suggested practice, unsourced)`.
- Do not post a lead's photo publicly without permission ([limits and disclaimers](limits-and-disclaimers.md)).

## AI photo reading

Tools that estimate breed, size or coat condition from a picture, and AI receptionists that collect photos and draft quotes, are appearing. Evaluating them belongs to the AI domain (see the `04-ai` [taxonomy](../../../04-ai/_taxonomy.md) and Layer 1 [AI receptionist evaluation](../../general/conversion-automation-and-ai/ai-receptionist-evaluation.md)). Do not put a client's photos or details into an AI tool without the owner's permission. Two more cautions apply regardless of tool: no image model can see matting under the top coat any better than you can, and an automated quote is still your promise. Keep a human approving any quote outside the standard range. An AI receptionist must say at the start that it is an AI and that the call is recorded, send a hurt or ill pet to a vet now, and alert you at once. It must send sores, or a mat circling a leg, tail, ear or neck, to a vet with no quote, and ask about bites, health, age, vaccines and mats before any time. A person decides on any worrying answer.

## How a groomer makes money with this

1. Test your current number today: have a friend text it a dog photo. If it does not arrive where staff can see it within a minute, fix that first.
2. Create the four saved replies on every device that answers leads.
3. Turn on your software's pet photo question if it has one, and put photo upload on your quote-request form.
4. Make "photo and quote note on the pet record" a required step of booking a new client.
5. Before paying for any new tool, confirm in a trial that inbound picture messages from non-clients appear in the shared inbox.
