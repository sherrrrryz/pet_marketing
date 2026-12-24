---
title: Privacy law and client data - what a groomer may put into AI tools
domain: ai
type: risks-and-compliance
angle: privacy-and-client-data
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, compliance-checklist.md, call-recording-consent.md, hallucination-and-brand-risk.md, ../foundations/, ../data-and-integrations/, ../tools-landscape/, ../adoption-roadmap/, ../ai-x-marketing/ai-personalization-and-segmentation/, ../ai-x-pet-grooming/grooming-software-ai-features/, ../../01-marketing/legal-compliance/privacy-laws-by-state.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Privacy law and client data

General information, not legal advice.

A grooming client list holds names, mobile numbers, emails, home addresses, payment history and, for mobile groomers, gate codes and notes on when nobody is home. AI tools are most useful when you feed them exactly that data. Two separate questions follow: which privacy laws apply to you, and what your AI vendors do with what you paste in.

## Do the state privacy laws apply to a grooming business?

Mostly no, by size. But check, because the thresholds are per state.

**California (CCPA / CPRA).** A for-profit business doing business in California is covered only if it meets one of these ([California Privacy Protection Agency FAQ](https://cppa.ca.gov/faq.html), checked Dec 2026):

- gross annual revenue of $26.625 million or more (figure effective Jan 1, 2025; $28,488,750 from Jan 1, 2027, per the [agency](https://www.cppa.ca.gov/regulations/cpi_adjustment.html)), or
- buys, sells or shares personal information of 100,000 or more California residents or households, or
- earns 50% or more of revenue from selling or sharing personal information.

An independent salon is far below all three. A franchise system or a chain with common branding and control should check whether the group as a whole crosses a threshold. California's new rules on automated decision-making, risk assessments and cybersecurity audits took effect Jan 1, 2026 with compliance dates phased through 2027-2028 (same FAQ), and again apply only to covered businesses.

**Other states.** Roughly 20 comprehensive state privacy laws are in effect and 23 to 24 enacted, depending on the source and date; Indiana, Kentucky and Rhode Island started Jan 1, 2026, and more start in 2027 ([Future of Privacy Forum, Dec 2026 report](https://fpf.org/wp-content/uploads/2026/12/FPF-2026-Anatomy-of-a-State-Comprehensive-Privacy-Law-Report-R2.pdf); [BakerHostetler Q2 2026 brief](https://www.bakerlaw.com/insights/state-privacy-in-brief-q2-2026/)). The common trigger is processing data of 100,000 residents, or 25,000 plus a large share of revenue from selling data, with lower counts in some small states. Two outliers have no consumer-count threshold: Texas and Nebraska apply to businesses of any size but exempt "small businesses" as the Small Business Administration defines them, except that even a small business needs consent before selling sensitive personal data (model knowledge, check locally).

**Laws that apply to every groomer regardless of size:**

- **Data breach notification.** All 50 states require telling affected residents if certain data (for example a name plus a card or account number) is exposed (model knowledge).
- **FTC Act and state consumer-protection law.** If your website privacy policy says "we never share your information" and you upload the client list to an ad platform or an AI tool, the statement is false. That mismatch, not the upload, is the usual violation.
- **Payment card rules (PCI DSS).** Contractual, through your card processor. Never store or paste card numbers.
- **Texting and recording rules.** See [tcpa-and-ai-calls-texts.md](tcpa-and-ai-calls-texts.md) and [call-recording-consent.md](call-recording-consent.md).
- **Canada.** If you serve Canadian clients, the federal privacy law (PIPEDA) and anti-spam law (CASL) apply with no small-business threshold (model knowledge). Details, including Quebec's Law 25 and call recording, are in [canada.md](canada.md).

Pet records are not health records in the human sense. HIPAA does not cover a dog's vaccination certificate. Notes about the owner ("recovering from surgery, cannot lift the dog") are a different matter and deserve care.

## What your AI vendor does with your data

Settings change often. Verified against vendor help pages in Dec 2026 unless marked.

| Tool | Default on personal plans | How to turn training off | Business plans |
|---|---|---|---|
| ChatGPT | Chats may be used for training | Settings > Data controls > turn off "Improve the model for everyone". Temporary Chats are not used for training and may be kept up to 30 days ([OpenAI Data Controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)) | Business, Enterprise and Edu workspace content is not used for training by default; same for the API (same page) |
| Claude | Since a 2025 policy change, Free, Pro and Max users choose whether chats are used; check your current setting | Privacy settings > "Model Improvement" toggle. Incognito chats are never used. Chats you rate with thumbs up or down may be stored up to 5 years ([Anthropic privacy center](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training)) | Commercial plans are covered by separate terms; not verified here |
| Gemini | Activity may be reviewed and used unless turned off | Via the Gemini activity setting; reviewers report chats are still held about 72 hours with it off ([Tom's Guide comparison](https://www.tomsguide.com/ai/how-to-opt-out-ai-model-data-collection)). Exact menu names not verified | Workspace settings are controlled by the account admin |
| Grooming software, AI receptionists, CRMs | Varies | Ask the vendor: see the four questions in [call-recording-consent.md](call-recording-consent.md) | Get the answer in writing |

Note the trap in the first two rows: clicking thumbs up or down on a response can send that whole conversation for training or long retention even with training off. Do not rate chats that contain client data.

## A three-tier rule for staff

| Tier | Data | Where it may go |
|---|---|---|
| Green | Your service menu, prices, policies, public reviews, anonymized totals ("312 clients, 41% doodles") | Any AI tool |
| Yellow | Client list rows: names, pets, visit dates, spend, phone, email | Only a paid business-tier tool or a tool with training turned off, and only what the task needs. Strip phone and email if the task is analysis |
| Red | Card numbers, bank details, gate or alarm codes, lockbox locations, home-access notes, staff Social Security numbers or medical details, client complaints naming third parties | Never into a general AI assistant |

**Minimize before you paste.** For a churn or rebooking analysis the model needs a client ID, breed, last visit date, visit count and spend. It does not need a surname, phone or address. Export, delete those columns, then upload. Prompt to do the analysis on a stripped file:

```
Attached is an export of my grooming clients with these columns only: client_id, pet_breed, coat_type, first_visit, last_visit, visit_count, spend_last_12_months. There is no contact information in this file and I do not want you to ask for any. Group clients into: on schedule, overdue 2-4 weeks, overdue 5-12 weeks, lapsed 13+ weeks, using a typical rebooking interval for the coat type. Return counts, total spend_last_12_months per group, and the client_ids in each group so I can match them back in my own software.
```

## Setup steps

1. List every tool that touches client data: grooming software, SMS tool, AI receptionist, chat widget, AI assistant accounts, review tool, ad platforms. Ten minutes.
2. For each, record: who owns the account, whether training is off, retention period, whether two-factor login is on.
3. Move staff off personal free AI accounts. One shared business-tier workspace with training off is the simplest control.
4. Turn on two-factor authentication for grooming software and email. Account takeover, not AI, is the most likely way a client list leaks (unsourced estimate).
5. Update the website privacy policy so it says, truthfully, that you use service providers including AI tools to handle bookings and messages, and that calls and chats may be recorded and transcribed. Wording in [compliance-checklist.md](compliance-checklist.md).
6. Remove ex-employees' logins the day they leave.
7. Know your state's breach-notice rule before you need it; your state attorney general's site has it.
8. Mobile groomers: keep gate codes and access notes in the grooming software's secure notes field, not in text threads, AI chats or route-planning prompts.

State privacy rules in general are tracked in [privacy laws by state](../../01-marketing/legal-compliance/privacy-laws-by-state.md).

## How a groomer makes money with this

- The point of the rules is to let you use the data, not lock it away. Stripped exports analyzed in a business-tier tool are how you find the overdue clients worth roughly $2,000 to $8,000 a year in contribution from recovered grooms (see [../ai-x-pet-marketing/ai-rebooking-and-winback/](../ai-x-pet-marketing/ai-rebooking-and-winback/)); range is an unsourced estimate that depends on list size.
- A paid team plan for an AI assistant costs tens of dollars per user per month (see [../tools-landscape/](../tools-landscape/) for dated prices). That is cheap insurance against a groomer pasting the full client list into a free account.
- Pet parents hand you house keys and gate codes. Saying on your site "we never sell your information and our AI tools are set not to train on it" is a trust signal mobile competitors rarely offer, provided it is true.
- A multi-location group approaching a state threshold should budget for a privacy review before the next acquisition, not after.
