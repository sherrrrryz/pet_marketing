---
title: List hygiene for deceased pets — software steps and a monthly check
domain: lead-conversion
layer: pet-industry-specifics
type: pet-loss-and-sensitive-replies
angle: list-hygiene
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, reply-templates.md, ../grooming-software-lead-capture/gaps-and-workarounds.md, ../../../03-pet-marketing/reminders-email-sms-winback/list-building.md, ../../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md]
builds_on: [../../general/lead-nurture-and-reactivation/old-lead-reactivation-campaign.md, ../../general/lead-tracking-crm-pipeline/reason-codes-and-dispositions.md, ../../general/conversion-automation-and-ai/automation-map.md]
sourcing: mixed
last_updated: 2026-12-24
---

# List hygiene for deceased pets

The aim is simple: once you know a pet has died, nothing with its name on it goes out again. General list cleaning before a campaign is in Layer 1 ([old-lead reactivation](../../general/lead-nurture-and-reactivation/old-lead-reactivation-campaign.md)). The grooming difficulty is that messages belong to a **pet** but are sent to a **person**, who may have another pet and may be on three different lists.

## What the vendors' help pages say

Checked on December 24, 2026. Vendors change these pages, so test your own account.

| Software | How to mark it | What the page says stops | What it does not say |
|---|---|---|---|
| **MoeGo** | Pet's "..." menu → Deactivate → reason **Passed away** ([help page](https://help.moego.pet/en/articles/14133915-how-to-add-and-manage-a-pet-profile)). Since August 6, 2026 the profile shows a memorial marker ([changelog](https://www.moego.pet/changelog/a-more-thoughtful-way-to-remember-beloved-pets)) | Hides the pet from active views and keeps the history. The page says it will "disable all auto reminders and workflow for this **client**" | What happens to a second pet's reminders, or to birthday messages. It is also silent on future appointments; a [MoeGo blog post from April 2025](https://www.moego.pet/blog/work-smarter-with-customization) says deactivated pets are removed from them automatically. Check the calendar anyway |
| **Gingr** | Pet's page → pencil icon → Edit Pet → **Deactivated: Yes** → choose a reason ([help page](https://support.gingrapp.com/hc/en-us/articles/29911146888717-Deactivate-a-Pet-How-To)). An admin sets up the [reason list](https://support.gingrapp.com/hc/en-us/articles/30433307254925-Deactivation-Reasons-Topic-Outline) | Vaccination reminder emails stop, all the pet's future reservations are cancelled (the owner gets no cancellation email), the pet leaves the customer side of the app, past reservations are kept | Marketing emails and texts to the owner |
| **DaySmart Pet** | No step-by-step article was found. The data import guide lists two separate pet fields, **Dead** and **Inactive** ([import guide](https://help.daysmartpet.com/en/articles/9301101-importing-migrating-data)) | Not stated | Which screen sets the field and what it stops. Ask support, and test |
| **MyTime** | Client profile → edit pet → tick **Deceased** ([help page](https://help.mytime.com/support/solutions/articles/31000174603-marking-a-pet-as-deceased)) | Booking for that pet is blocked in store and online | It *does* say that campaigns and automated messages still reach the client, leaving out the pet's name, and that future appointments remain. Cancel those yourself |
| **Groomer.io** | Pets → pet → Edit Information → DELETE → **Mark as Deceased** ([help page](https://help.groomer.io/deceased-pet)) | Not stated | Everything else |

Three warnings come out of that table.

1. **"Deceased" does not always mean "silent".** MyTime's page is open about it. Assume the same of any system until you have tested it.
2. **MoeGo's wording is about the client, not the pet.** Read literally, marking Bella as passed away may also silence reminders for Max, who still needs his grooms. MoeGo also sets grooming frequency per client and not per pet ([rebook reminders](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)). Check Max's reminders the same day.
3. **Do not delete.** MoeGo's page says deletion permanently removes the pet and its related appointments. You will want the photos, the notes and the years of history, and so may the owner.

## Test it once: ten minutes

1. Create a client with your own mobile number and email, and two pets, "Test One" and "Test Two".
2. Give both a birthday tomorrow and book both for next week.
3. Mark Test One as deceased.
4. Watch for a week: appointment reminder, birthday message, rebook nudge, vaccine reminder, review request.
5. Confirm that Test Two still gets everything.
6. Write down what leaked through and how to stop it. Tape that to the desk.

## The seven places a name can hide

Marking the record is step one. Then check:

- [ ] Future appointments, including the rest of a **standing series**
- [ ] Waitlists and cancellation lists
- [ ] Birthday and gotcha-day messages
- [ ] Vaccine-expiry reminders
- [ ] A separate email or text marketing tool that copied your list months ago
- [ ] Memberships, packages and card-on-file billing
- [ ] Paper: the reminder-card box, the wall calendar, the birthday chart

The fifth is the usual culprit. If you export lists to another tool, the export is a snapshot and does not know Bella has died. Export afresh before every campaign, or keep a "do not send" list there and add to it the same day.

## One pet of several

- Mark only the pet, never the whole client.
- Check that the remaining pet has its own reminder and its own interval.
- Remove "Bella and Max" from greetings and saved notes.
- Mark the owner "hold marketing" for 60 days (a working figure, unsourced). Appointment reminders for Max carry on.

## Finding deaths nobody told you about

Silence is a clue. Before any win-back or "we miss you" send:

1. Pull clients who agreed to marketing messages, have not opted out, and have had no visit in twice their usual interval.
2. Separate out dogs who were **12 or older** at the last visit (10 or older for giant breeds), or whose notes mention a serious illness. The age lines are working figures.
3. Do not send those owners the campaign. Send nothing, or a personal note that is safe either way:

> Hi Karen, it's Jess at [Salon]. I was thinking about you and Bella and wanted to say hello. No need to reply. We're here if you ever need anything.

4. Leave the pet's name out of subject lines for the rest of the campaign.
5. Have a person watching replies for two hours after the send.

## Ask at the desk, once

At any contact after a long gap, ask an open question rather than assuming: "How's everyone at home?" It gives the owner room to tell you.

Add a line to the page or message where clients update their details: "If a pet has died, just tell us the name and we'll take care of the rest." Few owners will hunt for a setting. Many will answer an invitation.

## Record it properly

Use a reason code, so that a loss is not counted as a client who left unhappy ([reason codes](../../general/lead-tracking-crm-pipeline/reason-codes-and-dispositions.md)).

| Field | Entry |
|---|---|
| Status | Deceased |
| Date told, and by whom | 12/24, owner, by text |
| Reply sent | Yes, Jess |
| Appointments, fees and credits | Cancelled, waived, refund done |
| Other tools checked | Email tool, birthday chart |
| Card | Posted 12/27 |
| Other pets | Max: reminders tested |

Leave these clients out of your retention rate, or count them on a separate line. A salon with many elderly dogs can otherwise look as though its service is failing.

## The monthly five-minute check

- Search last month's replies for "died", "passed", "put down" and "lost".
- Match each one to a record marked deceased.
- Match each record against the seven places above.
- Fix the gap, not just the record.

## How a groomer makes money with this

- Run the two-pet test this week; it is the only way to know what your system does.
- Ask your vendor in writing: "If I mark one of two pets as deceased, which messages stop, and for whom?"
- Hold back older dogs from every win-back send and write to those owners by hand.
- Keep a clean list. Reminders and win-backs bring in steady bookings, and you can only keep sending them if people trust them.
