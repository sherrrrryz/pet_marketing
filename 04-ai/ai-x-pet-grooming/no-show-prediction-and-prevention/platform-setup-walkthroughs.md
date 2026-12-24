---
title: Platform setup walkthroughs — reminders, card on file, cancellation policy and waitlist
domain: ai
type: no-show-prediction-and-prevention
angle: platform-setup-walkthroughs
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./tools-and-vendors.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./backfill-workflow.md, ./playbook.md, ./difficult-cases-and-scripts.md, ./examples-and-case-studies.md, ../grooming-software-ai-features/, ../ai-booking-and-scheduling/, ../../tools-landscape/, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../02-pet-grooming/no-shows-deposits/software-implementation.md, ../../../02-pet-grooming/no-shows-deposits/policy-design.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Platform setup walkthroughs

Click paths for the four no-show settings (reminders, card on file or deposit, cancellation policy and fee, waitlist) in MoeGo, Square Appointments, Vagaro, Gingr and DaySmart Pet. Checked 24 December 2026.

**How to read the marks**

- **[V]** read first-hand on the vendor's own help center on the check date.
- **[S]** taken from search-engine summaries of the vendor's help articles; the article itself would not open for an automated reader. Menu names are probably right, the order of clicks may not be.
- **[?]** could not be confirmed at all. Ask support or look in your own account.

Vendors rename menus often. If a label below is missing, search the help center for the article title given. Prices and plan tiers are in [tools-and-vendors.md](./tools-and-vendors.md); what to put in each field (fee size, window, wording) is in [deposit-and-policy-automation.md](./deposit-and-policy-automation.md) and [reminder-sequences.md](./reminder-sequences.md).

| | MoeGo | Square Appointments | Vagaro | Gingr | DaySmart Pet |
|---|---|---|---|---|---|
| Reminders | V | V | S | S | V |
| Card on file / deposit | V | V | S | S | V |
| Cancellation policy and fee | V (policy path partly ?) | V | S | S | V in part |
| Waitlist | V | V | S | S | V |

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## MoeGo

**Reminders** [V] ([3 types of appointment reminders](https://help.moego.pet/en/articles/11403244-communication-3-types-of-appointment-reminders))

1. Desktop: **Settings > Auto Message**. In the app: **Settings > Auto reminders**.
2. Under **Appointment Reminder**, open the first reminder and toggle it on.
3. Set **when to send** (a date offset and a time of day).
4. Choose the service type for the template (**Grooming**).
5. Edit the text. Insert **{ReplyYConfirm}** so a reply of y, yes or confirm marks the appointment confirmed, and **{ReplyNCancel}** so n, no or cancel cancels it. Do not edit the variables themselves. A reply with extra words does not register.
6. Open the second reminder and repeat. It goes only to clients who did not confirm after the first, and can only be scheduled after the first.
7. The general reminder goes to everyone, confirmed or not; use it for the day-before or morning-of message.
8. For a client who has agreed to automated calls and should get a call and not a text: **Clients & pets > [client] > Client details > Message/Email preference > Call**. Automated calls take 1 to confirm and 2 to cancel and leave no voicemail.
9. Optional: in **Settings > Auto Message**, turn on **When an appointment is confirmed by client** and **When an appointment is cancelled by client** so the client gets an acknowledgment ([auto messages](https://help.moego.pet/en/articles/11394911-communication-set-up-auto-messages-reminders-and-replies)).

**Card on file, deposit, pre-authorization** [V] ([online booking payment settings](https://help.moego.pet/en/articles/13779228-online-booking-payment-settings))

1. **Online Booking > Settings > Payment**.
2. Under the general option click **Edit**, choose **Card on File**, **Prepayment / Deposit**, **MoeGo Pay Pre-auth** or **No Payment Required**, configure, then **Update**. This rule covers every client not caught by a customized rule.
3. To treat one group differently, click **Add Additional Payment Options**.
4. Step 1, pick the group: **New visitors** (people with no profile), or **Existing clients with filters**, then **Edit** to set filters. Available filters include **Has no-show appointments**, **Has cancelled appointments** and **Has unpaid invoice**.
5. Step 2, pick the method and **Update**.

Notes from the same article: everything except "No Payment Required" needs MoeGo Pay. Prepayment can be full, a fixed amount or a percentage; processing fees come out of the prepaid amount and the card is **not** saved. Pre-auth holds the full amount 24 hours before the appointment. Only one customized rule is allowed in addition to the general one, and multiple filters combine with AND. A practical setup: general rule "Card on File", customized rule "New visitors: Prepayment / Deposit". Because a prepaying client has no saved card, set that deposit at 50% of the service if you want it to cover the whole missed-appointment fee. This answers a question left open elsewhere in this folder: deposit-for-new-clients-only is supported natively.

**Cancellation policy and charging a fee** [V, except where marked] ([cancel and no-show](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show))

1. The policy text is customized inside the Prepayment and Pre-auth options in the payment settings above, and can be added to your intake form. The exact field names were not shown in the articles read [?].
2. A fee can be charged only if the client has a card on file **and** has signed the cancellation policy. Cards can be added manually at **Clients & Pets > Client Profile > Credit Cards > + Add Card**.
3. To record a no-show: open the appointment, set status to **Cancelled**, tick **Mark as No-Show**, enter a reason, optionally add the fee, **Confirm**.
4. To charge later: **Clients & Pets > Client Profile > Bookings**, find the cancelled appointment, click the settings icon, choose **Mark as No-Show and Charge No-Show Fee**.
5. Cancelling a paid appointment does not refund automatically; refunds are under **Client Profile > Payments**. A cancellation cannot be undone.

**Waitlist** [V] ([create a waitlist request](https://help.moego.pet/en/articles/14020139-scheduling-create-a-waitlist-request); [calendar waitlist](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist))

1. Click **+** in the top bar > **New Waitlist**.
2. Choose client, pet and service; set **Expected Date** (ASAP, a weekday, or a date), **Expected Time**, **Staff Preference** and **Valid Until**.
3. **Add to Waitlist**.
4. To move a cancelling client onto it: open the appointment > three-dot menu > **To Waitlist**.
5. To use it: **Calendar > Waitlist > View Request List**. Requests with a matching open slot show as **Available**; up to 4 are recommended per slot (by drive time for mobile, by request date for salons). Click **Book Now**.
6. The articles do not describe any automatic notice to the client when a slot opens, so assume you contact them yourself [?]. Plan requirement is not stated in the help article; the pricing page lists the waitlist from the Growth plan.

## Square Appointments

**Reminders** [V] ([confirmations and reminders](https://squareup.com/help/us/en/article/6729))

1. Square Dashboard > **Appointments > Settings > Communications**.
2. In **Confirmations and Reminders**, switch on text, email or both.
3. Choose the lead time in the drop-down. **Save**.
4. If a client has not confirmed when the reminder is due, the confirmation request is sent again with it. Confirmed appointments show a checkmark on the calendar, unconfirmed a question mark; staff can resend or confirm manually from the appointment's **Details**.
5. Whether a client can confirm or cancel by replying with a keyword is not stated [?]. Test with your own phone.

**Card hold or prepayment** [V] ([custom cancellation policy](https://squareup.com/help/us/en/article/5493-set-a-custom-cancellation-policy-for-square-appointments))

1. **Appointments > Settings > Payments & cancellations**.
2. Under **Payments** choose **No requirements to book**, **Require full prepayment** or **Hold card in case of no-show**. **Next**.
3. For the card hold, pick the fee type: **Flat fee per appointment**, **Flat fee per service** (every service needs a fee entered) or **Percentage of each service price**. **Save**.

The card hold needs a Plus or Premium plan; full prepayment is available on Free. The held card covers that one appointment unless the client chooses **Save Card**. There is no partial-deposit option described; the choices are full prepay or a hold.

**Cancellation window and fee** [V] (same article)

1. Same screen, under **Cancellation Policy** click **Edit**.
2. Choose a cut-off from one hour to two weeks. **Save**.
3. Optionally switch on **Clients may reschedule or cancel their own appointments before the cut-off time**.
4. A fee is charged when you choose to enforce the policy on a late cancel or no-show, up to 14 days after the appointment. The exact button was not shown in the article [?]. A declined card means contacting the client.

**Waitlist** [V] ([waitlist](https://squareup.com/help/us/en/article/7923-waitlist-with-square-appointments))

1. **Appointments > Online Booking > Settings**.
2. Under **Waitlist**, switch on **Enable Waitlist on your online booking site**.
3. Switch on **Send my clients a notification when an opening occurs**. **Save**.
4. To add someone yourself: **Appointments > Waitlist > Add request**.
5. Clients are not notified again if they were notified in the previous six hours. Needs Plus or Premium.

## Vagaro

All steps **[S]**: support.vagaro.com returned an access-denied page to direct reading on the check date. Labels below come from search summaries of the named articles.

**Reminders** ("Vagaro Notifications"; "Examples of Appointment Notifications and Reminders")

1. A confirmation request (typically 72 hours ahead) and a reminder (typically 24 hours ahead) are separate notifications; clients confirm from the text or email, and staff can confirm on their behalf from the calendar.
2. The settings path was not captured [?].
3. If a client gets no texts: check that Appointment Reminders on their profile includes SMS Text; they may need to text START to Vagaro's short code.

**Card on file** ("Require a Credit Card on File to Book")

1. Prerequisites: Vagaro's card processing and the Online Shopping Cart add-on.
2. In the Online Shopping Cart settings, enable **Capture Credit Card**.
3. Set the minimum booking price that triggers it and which customer types (new, existing) must give a card.

**Deposit** ("Require a Customer Deposit for Online Booking")

1. Same area; choose a percentage or a flat amount.
2. A cancellation fee cannot be charged on an appointment that was prepaid or carries a deposit; the kept deposit is the fee.

**Cancellation policy and automatic fee** ("Write Your Business Policies"; "Automatically Charge a Cancellation or No-Show Fee")

1. Policy text: **Settings > Online Appointment Rules**, field **Appointment or Class Cancellation Policy**. It shows at every online booking and on your listing page.
2. Fee: percentage or flat; set the **Cancellation Fee Cut-Off Time** in hours. Before setting it: the captured card is then charged automatically for a cancel inside the cut-off or a no-show, with no warning message, even if the pet was ill. Use the manual version below if your policy promises notice first.
3. Manual versions exist as separate articles ("Mark Your Customer's Appointment as No-Show and Charge a Fee"). Vagaro's own guidance notes that these fees can be charged back and recommends a deposit for that reason.

Leave the automatic charge off and use the manual route, so that a person checks every charge first: did the client accept the policy, was the pet ill, has it died, was the slot refilled? Cases to watch for: [difficult-cases-and-scripts.md](./difficult-cases-and-scripts.md).

**Waitlist** ("Set Up the Waitlist Feature")

1. **Settings (gear) > Online Appointment Rules**, choose a waitlist type.
2. **You Pick** (default: you accept each one), **First in Line** (first on the list is notified), **Instant Book** (everyone is notified; first to book gets it), **Money Maker** (highest-priced waiting appointment is notified first).

## Gingr

All steps **[S]**: support.gingrapp.com returned an access-denied page to direct reading. Gingr is built around "reservations"; grooming appointments follow the same settings.

**Reminders** ("Notifications Field Guide")

1. Admin settings, **Communications** area: **Send Reservation Reminder Email** (under System Email) and **Send Reservation Reminder SMS** (under System SMS).
2. Timing fields and reply-to-confirm behavior were not captured [?]. Two-way SMS is a paid add-on.

**Card on file** ("Enable Cards on File"; "Save a Credit Card to the Owner Profile")

1. Requires Gingr's integrated card processing.
2. Add a **Credit Card** field to the owner form so cards are collected at sign-up, or tick **Save Card on File?** at checkout.
3. Tap-to-pay wallet payments cannot be saved; the card must be keyed, dipped or swiped.

**Deposits** ("Collect Deposits"; "Deposit Management Overview")

1. **Admin > Deposits**: choose location, start and end dates, a flat amount or a percentage, and the reservation types it applies to. For a permanent rule set the end date far in the future.
2. One-off deposits: the **Deposit** tab on a new reservation, with **Allow Deposits on Any Reservation** switched on.
3. To let clients pay it themselves: **Customer Portal > Payment and Purchase Options > Allow Customers Pay Deposits**.
4. Separate how-tos exist for "Refund a Deposit" and "Forfeit a Deposit".

**Cancellation fee** ("Set Up a Cancellation Fee")

1. On the reservation type, set the **Self-Cancellation Window** (in minutes) so late cancellations must go through you.
2. Staff cancel the reservation and add the fee as an **Open Line Item** in the cart, charging the card on file or leaving it owed.
3. Gingr's convenience fee, if you use it, applies to card-on-file payments and is not refunded.

**Waitlist**

1. **Customer Portal > Customer Interaction Settings > Allow Customers Add to Wait List**.
2. Staff notifications can fire when a client joins the waitlist and when a cancellation opens matching dates. Automatic client notification was not confirmed [?].

## DaySmart Pet (cloud)

**Reminders** [V] ([reminders and notifications](https://help.daysmartpet.com/en/articles/12451730-reminders-notifications))

1. Website: **More > Settings > E-mail & Texting > Reminders & Notifications > Get Started**.
2. Complete every company field, including a website, and **Save Company Info**. Texting also needs the Messaging Service on your account, Twilio verification and client opt-in.
3. In **Reminders and Notifications**, toggle on **Confirmations** (clients reply C to confirm) and **Cancellations** (reply X to cancel; staff alerts optional).
4. Set **Days in Advance**, 1 to 7 whole days. Same-day reminders are not available. Reminders go out in roughly hourly batches inside the **Delivery Time Window**; an exact send time cannot be set.
5. Edit templates with the pencil icon (website only). Company Name and Company Phone placeholders are required.
6. App path: **More > Settings > Business Messaging > Text/E-mail Settings**, toggle **Accept Confirmations by Text**.

**Deposits and card requirement** [V] ([managing deposits](https://help.daysmartpet.com/en/articles/9302020-managing-deposits); [booking start guide, new cloud](https://help.daysmartpet.com/en/articles/12553378-daysmart-booking-start-guide-new-cloud))

1. Deposits are set per service: **Services > [service] > Deposits > On**, enter a percentage or fixed amount, **Save**.
2. Card at booking: **Online Booking > Online Booking Settings > Appointment Settings > Require Card to Book**. Needs DaySmart Payments and **Allow Client Online Account Access**.
3. For an online request with a deposit: Appointment Book > **Online Requests** > three dots > **Collect Deposit and Accept**.
4. Once collected, a deposit's amount cannot be edited. Bulk voiding does not refund deposits.

**Cancellation policy and fee** [V in part]

1. Policy text: **Online Booking Settings > Display Options > Cancellation Policy**.
2. Client self-cancel: **Allow Client Online Account Access > Allow Cancellation** (on by default).
3. Marking a no-show: **Appt Details > Action > No Show**, where you choose whether to refund the deposit.
4. A cancellation-window field and a way to charge a separate fee to a stored card were not found in the articles read [?]. The help center says stored cards can be used for no-shows where the client agreed; ask support for the steps.

**Waitlist** [V] ([waitlist management](https://help.daysmartpet.com/en/articles/9301907-waitlist-management))

1. Appointment Book > **Waitlist** section (left, under the quick-search calendar) > **Add to Waitlist**.
2. Pick the client, employee or **First Available**, one or more preferred dates and time frames, services. **Save**.
3. To book: drag the entry onto the calendar and click **Convert Entry**, or pencil icon > **Create Appointment > Schedule**.
4. Pending online requests can also be sent to the waitlist from **Online Requests > Waitlist**.
5. Automatic client notification is not described; treat the waitlist as your list to work. A separate article says the waitlist exists in the new cloud site and not in Cloud Classic.

## Test before you trust it (30 minutes, any platform)

1. Create a test client with your own mobile number and a second email.
2. Book online as that client. Confirm the policy is shown and the card or deposit step appears. Screenshot it; that screenshot is chargeback evidence.
3. Wait for the reminder. Reply with the confirm keyword; check the calendar. Book again and reply with the cancel keyword. Then reply "Yes see you then!" and see whether it registers.
4. Mark a test appointment as a no-show and walk through the fee screen without charging a real client.
5. Add the test client to the waitlist, cancel another appointment in a matching slot, and see what happens and who is told.
6. Write down what did not work as described here and ask support about those items only.

## Where AI helps with setup

```
Here is my cancellation policy: [PASTE]. Here are the settings my
booking software offers: [PASTE THE OPTION NAMES FROM THE SCREEN].

1. Map each sentence of my policy to the setting that enforces it, and
   list any sentence that no setting enforces (I will have to do those
   by hand).
2. List any setting whose behavior contradicts my policy, for example an
   automatic charge where my policy promises a warning first.
3. Rewrite my reminder template to under 300 characters, keeping these
   variables exactly as written: [PASTE VARIABLES]. Tell the client to
   confirm with the single letter only. Ask "Any change in health, or any bite,
   since last time?" and say to call the vet and tell us if the pet is ill; no fee.
```

The assistant does not know your software's current screens. Give it the option names you see, and treat its answer as a checklist to verify, not as documentation.

## How a groomer makes money with this

1. Spend one evening on the four settings for your platform. In the worked example in [no-show-economics.md](./no-show-economics.md) the combined effect is worth roughly $850 a month in revenue per chair, about $370 of it kept by a commission salon.
2. MoeGo users: set the general rule to Card on File and add a "New visitors" deposit rule. It takes five clicks.
3. Square users: the card hold needs Plus or Premium; decide whether the monthly fee is covered by two recovered appointments.
4. Vagaro users: charge fees by hand, so a person sends the heads-up and checks for illness, an emergency or a refilled slot first.
5. DaySmart users: check that the C-to-confirm and X-to-cancel toggles are switched on.
6. Run the 30-minute test with your own phone before announcing the policy to clients.
