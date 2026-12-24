---
title: Workflow 5 - Social content pipeline, from before/after photo to caption to scheduled post
domain: ai
type: no-code-workflows
angle: social-content-pipeline
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [setup-and-tools.md, weekly-report.md, troubleshooting-and-maintenance.md, ../ai-x-pet-marketing/ai-pet-photo-and-video-content/, ../ai-x-marketing/ai-social-media-management/, ../ai-x-marketing/generative-copywriting/, ../ai-x-marketing/generative-images-and-design/, ../risks-and-compliance/, ../../03-pet-marketing/google-business-profile-local-seo/, ../../01-marketing/local-seo-google-business-profile/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 5 - Social content pipeline: before/after photo to caption to scheduled post

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

The groomer takes a before and an after photo and fills in a 30-second form on the shop tablet or phone. An AI writes the caption in your voice from the form details. The caption arrives as a Facebook draft and an email. Once a week you spend 20 minutes in Meta Business Suite checking the drafts and scheduling them to Facebook and Instagram. Nothing is published without you seeing it.

The part worth automating is the caption and the filing. The part to keep manual is the final look and the publish button: a wrong pet name or a photo of a dog whose owner said no is public the moment it posts.

## What you need

| Item | Cost (Dec 2026) | Notes |
|---|---|---|
| Google Form with file-upload questions | Free | Uploads save to your Google Drive; the person filling it in must be signed in to a Google account |
| Zapier Professional | $29.99/mo monthly ([Zapier pricing](https://zapier.com/pricing)) | Filter and AI step |
| Facebook Page + Instagram professional account, linked | Free | Third-party guides report that scheduling through Meta Business Suite works only for Facebook Pages and Instagram professional accounts (for example [Hootsuite](https://blog.hootsuite.com/how-to-schedule-facebook-posts/) and [Buffer](https://buffer.com/resources/how-to-use-meta-business-suite/)); not verified on Meta's own help pages |
| Meta Business Suite | Free | Web at business.facebook.com or the mobile app |
| Canva (optional, for side-by-side images) | Free plan works for manual use; Pro $18/mo or $144/year ([Canva pricing](https://www.canva.com/pricing/)) | |
| Photo permission from the client | - | A tick box on your intake form; see [../ai-x-pet-marketing/ai-pet-photo-and-video-content/](../ai-x-pet-marketing/ai-pet-photo-and-video-content/) |

## Step 1: the capture form (15 minutes)

1. forms.google.com > **Blank form**, title `Post a groom`.
2. Questions:
   - Before photo (**File upload**; allow images only, 1 file)
   - After photo (**File upload**; images only, 1 file)
   - Pet's name (Short answer, required)
   - Breed or mix (Short answer, required)
   - What we did (Checkboxes: Full groom / Bath and blowout / De-shed / Puppy first groom / Hand scissor / Nails / Teeth / Other)
   - One detail worth mentioning (Short answer; "first groom", "slept through the blow-dry", "came in after a lake weekend")
   - Groomer (Multiple choice with staff first names)
   - Owner said yes to photos (Checkboxes, one option: `Yes, photo permission is on file`, required)
3. **Responses > Link to Sheets > Select existing spreadsheet** > `Salon Automation`; rename the tab `Content`. Add columns at the right: `Caption | Status | Posted on`.
4. On the shop tablet or each groomer's phone, open the form link in the browser and use **Add to Home Screen** so it is one tap away.

Photo habit that makes the pictures usable: same spot, same background, dog at eye level, before shot taken before the bath. Capture details are in [../ai-x-pet-marketing/ai-pet-photo-and-video-content/](../ai-x-pet-marketing/ai-pet-photo-and-video-content/).

## Step 2: your voice card

Write this once and paste it into the prompt:

```
Business: [SALON], [salon / mobile / home-based] groomer in [NEIGHBORHOOD, CITY].
Voice: [e.g. warm, dry humor, never cutesy]. We say "pup" not "fur baby".
We never: shame an owner for a coat's condition, promise results, mention prices.
Booking line to end with: "Book at [LINK]" (use it on about 1 post in 3).
Local hashtags: [#CITYdogs #NEIGHBORHOODpets #CITYgroomer]
```

## Step 3: the Zap

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Forms**, **New Form Response**, form `Post a groom`.
3. **Action:** **Filter by Zapier**: the photo-permission answer **Exists**.
4. **Action:** **AI by Zapier**, **Analyze and Return Data**, standard tier. Prompt:

```
[PASTE VOICE CARD]

Write a social caption for a before/after grooming post.
Pet: [PET NAME], [BREED]
Service: [WHAT WE DID]
Detail: [DETAIL]
Groomer: [GROOMER]

Rules:
- 2 or 3 short sentences. First sentence must be about this dog, not
  about us.
- Use only the facts above. Do not describe the photo, the dog's color, or
  anything not given. Do not mention matting, fleas, skin, or health.
- No more than one emoji. No "transformation", "glow up", or "fur baby".
- Do not add a booking line; I add it myself on some posts.
- Then a blank line and 4 hashtags: 2 local from the voice card, 1 breed,
  1 general.
- Then a line starting "ALT:" with a 12-word plain description placeholder
  I will edit, in the form "Before and after of [PET NAME] the [BREED]".
Return only the caption, hashtags and ALT line.
```

5. **Action:** **Facebook Pages**, **Create Page Post as Draft**. Page = your Page. Message = the AI output. Zapier describes this action as saving to Meta Business Suite drafts instead of publishing ([Zapier Facebook Pages page](https://zapier.com/apps/facebook-pages/integrations)). Leave the photo field empty; you add the image when you review.
6. **Action:** **Gmail**, **Send Email** to yourself. Subject `Post ready: [PET NAME]`. Body: the caption, plus the two Drive file links from the form response.
7. **Action:** **Google Sheets**, **Lookup Spreadsheet Row** in `Content` (by pet name and timestamp) then **Update Spreadsheet Row**: `Caption` = AI output, `Status` = `Draft`. Optional; skip to save 2 tasks.
8. **Publish.**

Why the AI is given words and not the photo: it writes more accurately from "golden retriever, de-shed, first visit" than from guessing what is in a picture, and it cannot misdescribe the dog. Zapier's **ChatGPT (OpenAI)** app does list an **Analyze Images** action ([Zapier](https://zapier.com/apps/chatgpt/integrations)) if you want to experiment; whether it needs separate OpenAI API billing was not verified.

Why not publish straight to Instagram from the Zap: Zapier's **Instagram for Business** app has **Publish Photo(s)** and **Publish Video** actions and works only with Instagram Business accounts ([Zapier](https://zapier.com/apps/instagram-for-business/integrations)), but it publishes immediately with no draft stage, and photos uploaded through a Google Form sit in private Drive files rather than at a public image address. Drafting to Facebook and scheduling both networks from Meta Business Suite avoids both problems.

## Step 4: the side-by-side image (1 minute per post)

1. In Canva click **Create a design** > **Instagram Post (4:5)**, or custom size 1080 x 1350 px.
2. Add two photo frames side by side (**Elements > Frames**), small "Before" and "After" labels, and your logo in a corner. Name it `Before-After TEMPLATE`.
3. For each post: open the template, **File > Make a copy**, drag the two photos from the Drive folder (or the Canva mobile app's camera roll) into the frames, **Share > Download > PNG**.

Canva's Zapier app lists **Upload Asset**, **Autofill Design From Brand Template** and **Export Design** actions and requires a paid Canva plan ([Zapier Canva page](https://zapier.com/apps/canva/integrations)). Which Canva tier allows brand-template autofill was not verified, and the manual copy takes a minute, so automate this last if at all.

Do not use AI tools to alter the after photo (smoothing the coat, removing tear stains, changing the background to something that was not there). It misrepresents your work, and Meta labels some AI-edited realistic images. A crop and a brightness fix are fine. See [../ai-x-pet-marketing/ai-pet-photo-and-video-content/](../ai-x-pet-marketing/ai-pet-photo-and-video-content/).

## Step 5: the weekly scheduling session (20 minutes)

1. Open business.facebook.com on a computer. Go to **Content** (labelled **Posts and stories** in some accounts) and open **Drafts**.
2. Open a draft. Read the caption against the `Content` sheet row: pet name spelled right, service right, nothing embarrassing, and the pet has not died or been hurt since. Before paying to boost a post, get the owner's separate written yes to paid ads. Edit freely.
3. Add the side-by-side PNG. Under **Post to**, tick both the Facebook Page and the Instagram account.
4. Click the arrow next to **Publish**, choose **Schedule**, pick a date and time. Third-party guides report Meta accepts schedule times from about 20 minutes to 29 days ahead for Facebook Pages (see the guides linked in the table above; not verified on Meta's help pages).
5. Spread the week's posts: for example Tuesday, Thursday, Saturday mornings.
6. In the `Content` sheet set `Status` to `Scheduled`.

Menu labels in Meta Business Suite change often and differ between accounts; if you cannot find Drafts, use the search box at the top of Business Suite. Some Instagram features (collaborator posts, product tags) do not work on scheduled posts, per the same guides.

**Google Business Profile:** reuse the same photo and a shorter caption as a GBP update once a week. Zapier's Google Business Profile app has a **Create Post** action ([Zapier](https://zapier.com/apps/google-my-business/integrations)); posting by hand from the Google Maps app takes a minute and lets you check the result. Why GBP photos and posts matter: [../../01-marketing/local-seo-google-business-profile/fundamentals.md](../../01-marketing/local-seo-google-business-profile/fundamentals.md).

**Make / n8n:** the form-to-caption-to-email part is easy to copy in either. Draft creation in Meta Business Suite from Make or n8n was not verified; use the email as the hand-off.

## Test plan

1. Fill in the form with two photos of your own dog and the detail "first groom". Expect an email within 5 minutes and a draft in Business Suite.
2. Check the caption: pet name correct, no invented details, no banned words, 4 hashtags, ALT line.
3. Submit without ticking permission (make the question not required for this test). Expect the Zap run to show as filtered and no draft.
4. Submit with a silly detail ("ate a sock"). Confirm the caption does not turn it into a health claim.
5. Schedule one draft for 30 minutes ahead to both networks. Confirm it appears on the Page and on Instagram with the image uncropped.
6. Run the form five times with different breeds and read the five captions side by side. If they share the same opening, add "vary the first sentence structure" to the prompt.

## Cost per month

12 posts a month x 2-4 tasks = 24-48 tasks. No per-message fees. Marginal cost is zero if you already pay for Zapier.

## What it is worth

Time: writing 12 captions and hunting for photos typically takes 5-10 minutes each (unsourced estimate), so 1-2 hours a month, replaced by about 80 minutes of scheduling sessions that also cover the image step. The honest gain is consistency, not hours: the shop that posts three before/afters every week has a feed that looks alive when a prospect checks it.

Revenue is indirect. Track it by adding "How did you hear about us?" to the lead form ([lead-form-to-booking.md](lead-form-to-booking.md)) with Instagram and Facebook as options. If social produces 2 new clients a month at $75, with 60% becoming 8-visit regulars, that is about $140 kept from first visits and roughly $670 a year from follow-on visits per month of posting for an owner-groomer, less than half that for a commission salon (unsourced estimate). If three months of consistent posting shows zero attributed clients, cut back to one post a week and put the time into reviews.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Staff cannot upload photos | File-upload forms require a Google sign-in | Sign the tablet into a shared shop Google account |
| Draft does not appear in Business Suite | Facebook connection expired, or the Page role changed | Reconnect **Facebook Pages** in Zapier; the email in step 6 is your backup |
| Caption invents a detail | Prompt loosened over time | Keep "use only the facts above"; read every caption |
| Photo posted without permission | Box ticked out of habit | Make permission part of intake so the client record shows it; spot-check monthly |
| Owner sees "before" as shaming | Matted before-photo with a jokey caption | The voice card bans it; skip posting severe cases or ask the owner first |
| Drive fills up | Full-size photos | Clear the form's upload folder quarterly after downloading keepers |
| Posts stop for three weeks | Weekly session skipped | Put it on the calendar next to payroll |

## The no-automation manual version

1. Make a shared album on the shop phone called `To post`. Before and after photos go there only for pets whose owner has photo permission on file, and the groomer adds the pet's name in the photo caption.
2. Friday, 20 minutes: open ChatGPT, Claude or Gemini, paste the voice card and "Write captions for these posts: 1) Milo, cockapoo, first groom. 2) ..." Copy the results.
3. In the Meta Business Suite mobile app tap **Create**, choose **Post**, add photos, paste the caption, choose **Schedule**.

## How a groomer makes money with this

- Add photo permission to your intake form today. Without it the pipeline has nothing it can legally and safely publish.
- Build the form and take photos for one week before building the Zap. If staff will not fill in a 30-second form, the automation will not help.
- Schedule three posts a week for a month, then check the lead form's "how did you hear" answers.
- Reuse each approved post as a Google Business Profile update; that reaches people who are searching for a groomer right now.
- Tag the neighborhood and use local hashtags. Your buyers live within a few miles; reach outside that area is worth nothing.
