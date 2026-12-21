# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PUR-07\_software\_purchase\_request.docx

[Open the file](inputs/PUR-07_software_purchase_request.docx) · Word document, 38 KB

#### Software Purchase Request

Cosumnes Valley Equipment Co. \| Form PUR-07, rev. 06/2025 \| Questions: Agnieszka Olson, Controller, aolson@cosumnesvalleyequip.com

##### 1. Request

| **Requester**        |     | **Department**           |     |
|----------------------|-----|--------------------------|-----|
| **Prepared by**      |     | **Date**                 |     |
| **Vendor**           |     | **Quote no. and expiry** |     |
| **Product and plan** |     | **GL account**           |     |

##### 2. What it is for

*What the business needs, and what happens if we do not buy.*

|     |
|-----|

##### 3. What we are ordering

*Every line, including options and one-time charges. Show estimated usage on its own line.*

| **Item** | **Quantity** | **Rate** | **First 12 months** |
|----------|--------------|----------|---------------------|
|          |              |          |                     |
|          |              |          |                     |
|          |              |          |                     |
|          |              |          |                     |
|          |              |          |                     |
|          |              |          |                     |
|          |              |          |                     |
|          |              |          |                     |
|          |              |          |                     |
| Total    |              |          |                     |

##### 4. Cost

| **One-time charges**                            |     |
|-------------------------------------------------|-----|
| **Monthly fees, per year**                      |     |
| **Estimated usage, per year**                   |     |
| **Total, first 12 months**                      |     |
| **Total commitment, initial term (see note A)** |     |
| **Total, 36 months**                            |     |
| **Charge to the 2026 budget (see note B)**      |     |
| **2026 budget for this item, and what is left** |     |

##### 5. Alternatives considered

| **Vendor** | **First 12 months** | **36 months** | **Meets every Must?** | **Why chosen or not** |
|------------|---------------------|---------------|-----------------------|-----------------------|
|            |                     |               |                       |                       |
|            |                     |               |                       |                       |
|            |                     |               |                       |                       |

##### 6. Contract terms

| **Start and end of initial term**          |     |
|--------------------------------------------|-----|
| **Renewal**                                |     |
| **Last day to give notice of non-renewal** |     |
| **Price increase limit**                   |     |
| **Payment terms**                          |     |
| **Leaving: our numbers and data**          |     |

##### 7. Data and security

| **What data the vendor will hold** |     |
|------------------------------------|-----|
| **Call recording and consent**     |     |
| **Card data**                      |     |
| **Vendor use of our data**         |     |
| **Single sign-on and SOC 2**       |     |

##### 8. Going live

*Working back from the date the old service ends.*

| **Step** | **Who** | **Date** |
|----------|---------|----------|
|          |         |          |
|          |         |          |
|          |         |          |
|          |         |          |
|          |         |          |
|          |         |          |
|          |         |          |

##### 9. To settle before signature

|     |
|-----|

##### 10. Approval

| **Role**                             | **Name** | **Signature** | **Date** |
|--------------------------------------|----------|---------------|----------|
| Department director                  |          |               |          |
| Controller                           |          |               |          |
| Chief Financial Officer, if required |          |               |          |

##### Notes

A. Commitment is everything we expect to pay over the initial term: one-time charges, fees and estimated usage. Under \$10,000 the department director approves. From \$10,000 to \$50,000 the director and the Controller approve. Over \$50,000 the CFO approves as well.

B. Charge costs to the month the service is used, whatever the invoice date. One-time charges go to the start month.

C. Three quotes are needed from \$10,000. Attach the quotes and the comparison.

D. Automatic renewal may not be for longer than 12 months.

E. Leave section 10 unsigned. Purchasing fills in the dates.

## call\_tracking\_requirements\_and\_answers.xlsx

[Open the file](inputs/call_tracking_requirements_and_answers.xlsx) · Excel workbook, 11 KB

**Sheet: Basis**

| Call tracking replacement - what we are pricing |   |
|---|---|
| Agreed at the 15 January meeting (Weber, Moretti, Matthews, Stone, Morales). Last edit 2026-02-06 KW |   |
| Item | Decision |
| Why now | LineMetric is shutting down. Service ends 30 April 2026, no extension. |
| Subscription start | 1 April 2026, so April overlaps with LineMetric. |
| Minutes | 2025 billable minutes by calendar month, plus 15% (paid search budget is up this year). Hold that level flat for all three years. Every call is recorded and transcribed at launch. |
| Static numbers | Everything marked Port in the LineMetric export. |
| Dynamic pool | One site-wide pool, visitor-level, for Google Ads, Microsoft Ads and organic search only. Direct, referral, social and email stay on one static number each (already in the Port list). |
| Pool size | Busiest single hour of 2025 for those three sources, plus 15%, then the vendor's own sizing rule. Round up. |
| Users | 14: nine branch managers, three in marketing, Lauren Matthews (rental operations), Vikram Stone (IT). |
| Cost horizon | First 12 months, and 36 months from 1 April 2026. Assume the largest renewal increase the quote allows. Leave out taxes and telecom surcharges; all three pass them through. |
| 2026 budget | GL 6420-310 Marketing software: \$24,000 set aside for the new tool, April-December 2026. LineMetric's last bills are budgeted separately. |
| Choosing | Any Must answered No puts the vendor out. Shoulds are scored 0-3 and weighted. Price is looked at next to the score, not inside it. |
| Score scale | 3 = included as standard.  2 = there, but costs extra or needs setup.  1 = partial, or a workaround.  0 = no. |

**Sheet: Requirements**

| ID | Requirement | Type | Weight | Asked for by |
|---|---|---|---|---|
| M1 | Visitor-level number swapping that captures source, medium, campaign, keyword, landing page, GCLID and MSCLKID | Must |   | Marketing |
| M2 | Native Google Ads conversion import. Send qualified calls only, not every call over 60 seconds | Must |   | Marketing |
| M3 | Same for Microsoft Ads | Must |   | Marketing |
| M4 | Sends call events to GA4 | Must |   | Marketing |
| M5 | Writes the call, its source and the recording link to the HubSpot contact | Must |   | L. Matthews |
| M6 | Local numbers in 916, 530, 209 and 707 | Must |   | Marketing |
| M7 | Ports our numbers in, and releases them on request if we leave | Must |   | Marketing |
| M8 | Plays a recording disclosure before recording starts; recording can be switched off number by number. California needs every party's consent | Must |   | C. Morales |
| M9 | Takes card numbers out of audio and transcripts automatically. Customers read cards out to hold a rental. Agent-pressed pause does not count, the counter forgets | Must |   | C. Morales |
| M10 | Contract bars the vendor from using our recordings or transcripts for its own purposes, model training included | Must |   | C. Morales |
| M11 | SAML single sign-on with Microsoft Entra ID | Must |   | V. Stone |
| M12 | SOC 2 Type II report, period ending within the last 12 months | Must |   | V. Stone |
| S1 | Scores lead quality automatically from the conversation | Should | 20 | Marketing |
| S2 | Filters spam and robocalls | Should | 10 | L. Matthews |
| S3 | Branch managers see their own branch only, in one account | Should | 15 | L. Matthews |
| S4 | Texts the branch when a call is missed | Should | 10 | L. Matthews |
| S5 | Swaps numbers correctly on the rent. storefront (single-page app, subdomain) | Should | 15 | Marketing |
| S6 | Raw call data export and API | Should | 10 | Marketing |
| S7 | Hands-on onboarding, finished well before 30 April | Should | 10 | Marketing |
| S8 | Commitment of 12 months or less | Should | 10 | A. Olson |

**Sheet: Vendor answers**

| ID | Requirement | Dialmark | Tallyline | Callwright |
|---|---|---|---|---|
| M1 | Visitor-level number swapping that captures source, medium, campaign, keyword, landing page, GCLID and MSCLKID | Yes. | Yes. | Yes. |
| M2 | Native Google Ads conversion import. Send qualified calls only, not every call over 60 seconds | Yes. Native. Sends calls marked qualified by rule or by Conversation AI. | Yes. Native. Sends calls that match a tag or keyword rule. | Yes. Native, with call value. |
| M3 | Same for Microsoft Ads | Yes. Native. | Yes. Native. | Yes. Native. |
| M4 | Sends call events to GA4 | Yes. Measurement Protocol. | Yes. | Yes. |
| M5 | Writes the call, its source and the recording link to the HubSpot contact | Yes. HubSpot app, two-way. | Yes. HubSpot app, one-way (call to contact). | Yes. HubSpot app, two-way. |
| M6 | Local numbers in 916, 530, 209 and 707 | Yes, all four in stock. 279 also. | Yes. 916 stock is low, 279 offered instead for pool numbers. | Yes, all four. |
| M7 | Ports our numbers in, and releases them on request if we leave | Yes. 10-15 business days in. Out at no charge. | Yes. 10-20 business days in. Out at no charge. | Yes. 10-15 business days in. Out at no charge. |
| M8 | Plays a recording disclosure before recording starts; recording can be switched off number by number. California needs every party's consent | Yes. Greeting per number, recording starts after it. On/off per number. | Yes. Greeting per number. On/off per number. | Yes. Greeting per number or per call flow. On/off per number. |
| M9 | Takes card numbers out of audio and transcripts automatically. Customers read cards out to hold a rental. Agent-pressed pause does not count, the counter forgets | Yes, audio and transcript. Part of Conversation AI. | No. Agent can press \*7 to pause recording. Automatic redaction is on the roadmap for Q4 2026. | Yes, audio and transcript. Included. |
| M10 | Contract bars the vendor from using our recordings or transcripts for its own purposes, model training included | Yes, by signing our Data Use Addendum (no charge). Without it the standard terms allow de-identified transcripts to be used for product improvement. | Yes. Standard terms. | Yes. Standard terms. |
| M11 | SAML single sign-on with Microsoft Entra ID | Yes, with the Security Pack. | Yes. Included. | Yes. Included. |
| M12 | SOC 2 Type II report, period ending within the last 12 months | Yes. Period ended 31 Oct 2025. Report released under NDA. | Yes. Period ended 30 Sep 2025. | Yes. Period ended 30 Jun 2025. |
| S1 | Scores lead quality automatically from the conversation | Yes, with Conversation AI. Four outcome labels, adjustable. | Keyword spotting only. No lead score. | Yes. Included. Custom model trained on your calls, used for you only. |
| S2 | Filters spam and robocalls | Included. | Basic block list included. Screening menu has to be built per number. | Included. |
| S3 | Branch managers see their own branch only, in one account | Included. Roles by branch. | Separate sub-account per branch, each with its own login. | Included. Roles by branch, region or team. |
| S4 | Texts the branch when a call is missed | Included. Text or email. | Included. Text. | Email included. Text through a third-party connector. |
| S5 | Swaps numbers correctly on the rent. storefront (single-page app, subdomain) | Yes. Needs the single-page setting turned on and the subdomain listed. | Your developer calls our swap function on each page change. | Yes. Detected automatically. |
| S6 | Raw call data export and API | Included. API, CSV, webhooks. | Included. API, CSV, webhooks. | Included. API, CSV, warehouse sync. |
| S7 | Hands-on onboarding, finished well before 30 April | Included in onboarding fee. Named specialist. 3-4 weeks from signature. | Self-serve. Help center and email support. Most accounts are live in 2 weeks. | Named project manager. 7-9 weeks from signature. |
| S8 | Commitment of 12 months or less | 12 months. | Month to month. | 24 months minimum. |

## demo\_notes\_kw.txt

[Open the file](inputs/demo_notes_kw.txt) · text, 2 KB

```
CALL TRACKING DEMOS - KW rough notes

DIALMARK   Wed 1/28, Frances Ross   (me, Lauren, Vikram on for first half)
- showed pool live on a dummy site, keyword + gclid landed in call record in under a min
- they put a test snippet on our staging site 2/5. rent. storefront wrong at first, kept the same
  number when you moved between equipment pages. Frances had me turn on the single-page setting, fine after that.
  tested 11 page changes desktop + phone, all good
- Lauren liked branch roles. asked if Modesto can listen to Stockton's calls, no
- redaction: read out a fake card, beeped in audio, XXXX in transcript. a few secs behind, ok
- Vikram: SSO is in the Security Pack, not the base plan. wants it on before any user is added
- data use addendum: Clyde has read it, happy with it, has to be signed WITH the order not after
- Frances said verbally they'd drop the onboarding fee if signed by 2/27. not on the quote. price it as quoted

TALLYLINE   Thu 1/29, Douglas Dixon   (me, Lauren)
- simple, quick, reporting is clean. cheap
- no redaction. Douglas straight about it, "Q4, maybe". showed *7. Lauren laughed
- nine branches = nine sub-accounts, I'd be logging in and out all day for a combined view (there is a roll-up csv)
- rent. storefront: would need dev time from Vikram's side. he says not before May
- pool sizing rule is tighter than Dialmark's because they hold a number longer after the visit

CALLWRIGHT   Tue 2/3, Andrea Gonzales   (me, Beverly, Vikram)
- best product of the three, no question. lead model is very good
- built for bigger call centers. Andrea said smallest current client is about 400 seats
- storefront swap worked straight away on staging 2/9
- 24 months, no movement. asked twice
- onboarding slot: earliest kickoff is the week of 3/9

GENERAL
- all three quoted off my December guess (40 numbers, 12,000 min a month). guess was low. the rate lines are
  good, the totals at the bottom aren't
- GA4 file: Wed 7/9 1-3 am is a bot, Vikram confirmed. all in direct
- number porting needs a signed letter of authorization + latest LineMetric bill. Vikram is authorized on the account
- leave truck wrap number till last when porting. do it on a weekday so someone can test
```

## ga4\_sessions\_by\_hour\_2025.csv

[Open the file](inputs/ga4_sessions_by_hour_2025.csv) · CSV table, 241 KB

| # ---------------------------------------- |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| # CVE main site + rent. storefront - GA4 |   |   |   |   |   |   |   |   |
| # Free form: sessions by date | hour | session source / medium |   |   |   |   |   |   |
| # 20250101-20251231 (property time zone America/Los\_Angeles) |   |   |   |   |   |   |   |   |
| # ---------------------------------------- |   |   |   |   |   |   |   |   |
| Date | Hour | google / cpc | bing / cpc | organic search | direct | referral | social | email |
| 20250101 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 20250101 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 20250101 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20250101 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20250101 | 4 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 20250101 | 5 | 3 | 0 | 3 | 0 | 0 | 2 | 0 |
| 20250101 | 6 | 4 | 1 | 6 | 3 | 1 | 0 | 0 |
| 20250101 | 7 | 7 | 0 | 15 | 7 | 0 | 2 | 0 |
| 20250101 | 8 | 10 | 3 | 9 | 10 | 0 | 1 | 0 |
| 20250101 | 9 | 14 | 0 | 19 | 5 | 1 | 2 | 0 |
| 20250101 | 10 | 9 | 2 | 14 | 7 | 0 | 0 | 0 |
| 20250101 | 11 | 5 | 0 | 7 | 7 | 2 | 2 | 1 |
| 20250101 | 12 | 5 | 1 | 13 | 7 | 0 | 1 | 0 |
| 20250101 | 13 | 12 | 0 | 10 | 8 | 2 | 4 | 0 |
| 20250101 | 14 | 15 | 0 | 10 | 5 | 1 | 2 | 1 |
| 20250101 | 15 | 7 | 1 | 10 | 6 | 2 | 2 | 0 |
| 20250101 | 16 | 2 | 1 | 6 | 3 | 1 | 0 | 1 |
| 20250101 | 17 | 5 | 0 | 2 | 1 | 0 | 0 | 0 |
| 20250101 | 18 | 3 | 2 | 3 | 2 | 1 | 1 | 0 |
| 20250101 | 19 | 0 | 1 | 3 | 1 | 1 | 0 | 1 |
| 20250101 | 20 | 4 | 0 | 1 | 4 | 0 | 1 | 0 |
| 20250101 | 21 | 3 | 1 | 2 | 3 | 0 | 0 | 0 |
| 20250101 | 22 | 1 | 0 | 1 | 2 | 1 | 0 | 0 |
| 20250101 | 23 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20250102 | 0 | 5 | 0 | 4 | 1 | 0 | 0 | 0 |
| 20250102 | 1 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| 20250102 | 2 | 3 | 0 | 0 | 2 | 0 | 0 | 0 |
| 20250102 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20250102 | 4 | 0 | 0 | 3 | 2 | 0 | 0 | 0 |
| 20250102 | 5 | 3 | 0 | 7 | 1 | 1 | 0 | 1 |
| 20250102 | 6 | 10 | 2 | 15 | 8 | 3 | 2 | 0 |
| 20250102 | 7 | 13 | 3 | 17 | 10 | 0 | 3 | 1 |
| 20250102 | 8 | 25 | 3 | 21 | 11 | 3 | 4 | 0 |
| 20250102 | 9 | 20 | 3 | 29 | 15 | 6 | 7 | 0 |
| 20250102 | 10 | 17 | 4 | 32 | 21 | 5 | 2 | 2 |
| 20250102 | 11 | 26 | 4 | 42 | 17 | 4 | 3 | 1 |
| 20250102 | 12 | 18 | 1 | 21 | 15 | 4 | 2 | 3 |
| 20250102 | 13 | 19 | 8 | 20 | 23 | 2 | 4 | 2 |
| 20250102 | 14 | 19 | 0 | 23 | 17 | 5 | 3 | 4 |
| 20250102 | 15 | 21 | 3 | 29 | 16 | 1 | 5 | 1 |
| 20250102 | 16 | 19 | 2 | 16 | 13 | 2 | 5 | 1 |
| 20250102 | 17 | 7 | 1 | 9 | 7 | 0 | 3 | 0 |
| 20250102 | 18 | 12 | 1 | 7 | 11 | 3 | 1 | 0 |
| 20250102 | 19 | 7 | 2 | 6 | 4 | 1 | 3 | 3 |
| 20250102 | 20 | 5 | 0 | 5 | 4 | 0 | 1 | 0 |
| 20250102 | 21 | 5 | 0 | 9 | 3 | 1 | 0 | 1 |
| 20250102 | 22 | 4 | 1 | 5 | 1 | 1 | 1 | 0 |
| 20250102 | 23 | 6 | 1 | 3 | 4 | 1 | 0 | 0 |
| 20250103 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 |
| 20250103 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20250103 | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 20250103 | 3 | 2 | 0 | 0 | 1 | 0 | 0 | 0 |
| 20250103 | 4 | 3 | 0 | 2 | 1 | 0 | 0 | 0 |
| 20250103 | 5 | 2 | 1 | 5 | 0 | 2 | 1 | 0 |

… (8,705 more rows in the original file)

## linemetric\_numbers\_and\_usage\_2025.xlsx

[Open the file](inputs/linemetric_numbers_and_usage_2025.xlsx) · Excel workbook, 23 KB

**Sheet: Numbers**

| LineMetric - tracking numbers on account CVE-20417 (exported 2026-02-03) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| "Plan" and "Notes" columns added by K. Weber. Port = moves to the new tool as a static number. Pool replaces = calls move to the dynamic pool. Release = drop it and its stray calls. |   |   |   |   |   |   |
| Tracking number | Label | Source | Rings to | Active since | Plan | Notes |
| (916) 555-0101 | GBP - Sacramento | Google Business Profile | Sacramento | 2021-03-15 | Port |   |
| (916) 555-0104 | GBP - Roseville | Google Business Profile | Roseville | 2021-03-15 | Port |   |
| (916) 555-0105 | GBP - Elk Grove | Google Business Profile | Elk Grove | 2021-03-15 | Port |   |
| (530) 555-0101 | GBP - Woodland | Google Business Profile | Woodland | 2021-03-15 | Port |   |
| (530) 555-0103 | GBP - Yuba City | Google Business Profile | Yuba City | 2021-03-15 | Port |   |
| (209) 555-0101 | GBP - Lodi | Google Business Profile | Lodi | 2021-03-15 | Port |   |
| (209) 555-0104 | GBP - Stockton | Google Business Profile | Stockton | 2021-03-15 | Port |   |
| (209) 555-0105 | GBP - Modesto | Google Business Profile | Modesto | 2021-03-15 | Port |   |
| (707) 555-0101 | GBP - Fairfield | Google Business Profile | Fairfield | 2023-08-01 | Port |   |
| (916) 555-0107 | GAds call asset - Sacramento | Google Ads (call assets) | Sacramento | 2021-04-02 | Port |   |
| (916) 555-0110 | GAds call asset - Roseville | Google Ads (call assets) | Roseville | 2021-04-02 | Port |   |
| (916) 555-0112 | GAds call asset - Elk Grove | Google Ads (call assets) | Elk Grove | 2021-04-02 | Port |   |
| (530) 555-0104 | GAds call asset - Woodland | Google Ads (call assets) | Woodland | 2021-04-02 | Port |   |
| (530) 555-0106 | GAds call asset - Yuba City | Google Ads (call assets) | Yuba City | 2021-04-02 | Port |   |
| (209) 555-0108 | GAds call asset - Lodi | Google Ads (call assets) | Lodi | 2021-04-02 | Port |   |
| (209) 555-0109 | GAds call asset - Stockton | Google Ads (call assets) | Stockton | 2021-04-02 | Port |   |
| (209) 555-0112 | GAds call asset - Modesto | Google Ads (call assets) | Modesto | 2021-04-02 | Port |   |
| (707) 555-0104 | GAds call asset - Fairfield | Google Ads (call assets) | Fairfield | 2023-08-01 | Port |   |
| (916) 555-0113 | MSAds call ext | Microsoft Ads (call extensions) | All / routes by menu | 2022-02-10 | Port |   |
| (916) 555-0115 | Apple Maps | Apple Business Connect | All / routes by menu | 2023-02-20 | Port |   |
| (916) 555-0117 | Yelp all locs | Yelp | All / routes by menu | 2021-03-15 | Port |   |
| (916) 555-0119 | Mktplace - rental | Equipment marketplace listing, rentals | All / routes by menu | 2021-06-01 | Port |   |
| (916) 555-0121 | Mktplace - used | Equipment marketplace listing, used sales | Sacramento | 2021-06-01 | Port |   |
| (916) 555-0122 | Assoc directory | Contractors association directory (print + web) | All / routes by menu | 2022-01-05 | Port |   |
| (916) 555-0124 | Truck wraps | Offline - delivery trucks | All / routes by menu | 2021-03-15 | Port | Painted on 22 trucks. Do NOT lose this one |
| (916) 555-0125 | KFRM radio | Offline - radio | All / routes by menu | 2024-03-01 | Port |   |
| (916) 555-0127 | Spring catalog | Offline - catalog mailer | All / routes by menu | 2022-02-28 | Port |   |
| (916) 555-0128 | Trade show | Offline - booth and handouts | All / routes by menu | 2024-01-12 | Port |   |
| (916) 555-0130 | Web - direct | Website, source-level swap: direct | All / routes by menu | 2021-03-15 | Port |   |
| (916) 555-0133 | Web - referral | Website, source-level swap: referral | All / routes by menu | 2021-03-15 | Port |   |
| (916) 555-0135 | Web - social | Website, source-level swap: social | All / routes by menu | 2021-03-15 | Port |   |
| (916) 555-0136 | Web - email | Website, source-level swap: email | All / routes by menu | 2021-05-20 | Port |   |
| (916) 555-0137 | Web - GAds | Website, source-level swap: Google Ads | All / routes by menu | 2021-03-15 | Pool replaces | Carrier forwards for 6 mo, no charge to us |
| (916) 555-0138 | Web - MSAds | Website, source-level swap: Microsoft Ads | All / routes by menu | 2022-02-10 | Pool replaces | Carrier forwards for 6 mo, no charge to us |
| (916) 555-0141 | Web - organic | Website, source-level swap: organic search | All / routes by menu | 2021-03-15 | Pool replaces | Carrier forwards for 6 mo, no charge to us |
| (209) 555-0115 | GBP - Galt yard | Google Business Profile | Galt (closed 11/2023) | 2021-03-15 | Release | Yard closed |
| (530) 555-0108 | Yolo fair 2022 | Offline - fair booth | Woodland | 2022-07-18 | Release |   |
| (916) 555-0144 | Postcard F22 | Offline - postcard | All / routes by menu | 2022-09-06 | Release |   |
| (916) 555-0146 | KZRT radio (old) | Offline - radio | All / routes by menu | 2021-08-09 | Release | Replaced by KFRM |

**Sheet: Usage by month**

| Month | Tracking number | Label | Calls | Answered | Billable minutes |
|---|---|---|---|---|---|
| 2025-01 | (916) 555-0101 | GBP - Sacramento | 175 | 154 | 588 |
| 2025-01 | (916) 555-0104 | GBP - Roseville | 126 | 110 | 418 |
| 2025-01 | (916) 555-0105 | GBP - Elk Grove | 100 | 90 | 315 |
| 2025-01 | (530) 555-0101 | GBP - Woodland | 77 | 68 | 275 |
| 2025-01 | (530) 555-0103 | GBP - Yuba City | 68 | 58 | 248 |
| 2025-01 | (209) 555-0101 | GBP - Lodi | 74 | 64 | 266 |
| 2025-01 | (209) 555-0104 | GBP - Stockton | 134 | 112 | 464 |
| 2025-01 | (209) 555-0105 | GBP - Modesto | 114 | 99 | 383 |
| 2025-01 | (707) 555-0101 | GBP - Fairfield | 108 | 90 | 373 |
| 2025-01 | (916) 555-0107 | GAds call asset - Sacramento | 83 | 71 | 280 |
| 2025-01 | (916) 555-0110 | GAds call asset - Roseville | 65 | 56 | 213 |
| 2025-01 | (916) 555-0112 | GAds call asset - Elk Grove | 50 | 44 | 155 |
| 2025-01 | (530) 555-0104 | GAds call asset - Woodland | 52 | 44 | 190 |
| 2025-01 | (530) 555-0106 | GAds call asset - Yuba City | 31 | 27 | 104 |
| 2025-01 | (209) 555-0108 | GAds call asset - Lodi | 34 | 30 | 112 |
| 2025-01 | (209) 555-0109 | GAds call asset - Stockton | 62 | 50 | 216 |
| 2025-01 | (209) 555-0112 | GAds call asset - Modesto | 56 | 50 | 204 |
| 2025-01 | (707) 555-0104 | GAds call asset - Fairfield | 45 | 38 | 146 |
| 2025-01 | (916) 555-0113 | MSAds call ext | 41 | 36 | 142 |
| 2025-01 | (916) 555-0115 | Apple Maps | 50 | 42 | 175 |
| 2025-01 | (916) 555-0117 | Yelp all locs | 40 | 34 | 134 |
| 2025-01 | (916) 555-0119 | Mktplace - rental | 64 | 55 | 223 |
| 2025-01 | (916) 555-0121 | Mktplace - used | 36 | 31 | 119 |
| 2025-01 | (916) 555-0122 | Assoc directory | 18 | 16 | 65 |
| 2025-01 | (916) 555-0124 | Truck wraps | 31 | 27 | 101 |
| 2025-01 | (916) 555-0125 | KFRM radio | 19 | 16 | 64 |
| 2025-01 | (916) 555-0127 | Spring catalog | 8 | 7 | 28 |
| 2025-01 | (916) 555-0128 | Trade show | 28 | 24 | 92 |
| 2025-01 | (916) 555-0130 | Web - direct | 205 | 185 | 723 |
| 2025-01 | (916) 555-0133 | Web - referral | 44 | 39 | 152 |
| 2025-01 | (916) 555-0135 | Web - social | 16 | 14 | 56 |
| 2025-01 | (916) 555-0136 | Web - email | 32 | 28 | 108 |
| 2025-01 | (916) 555-0137 | Web - GAds | 489 | 436 | 1645 |
| 2025-01 | (916) 555-0138 | Web - MSAds | 79 | 70 | 257 |
| 2025-01 | (916) 555-0141 | Web - organic | 472 | 403 | 1760 |
| 2025-01 | (209) 555-0115 | GBP - Galt yard | 1 | 1 | 1 |
| 2025-01 | (530) 555-0108 | Yolo fair 2022 | 3 | 3 | 4 |
| 2025-01 | (916) 555-0144 | Postcard F22 | 0 | 0 | 0 |
| 2025-01 | (916) 555-0146 | KZRT radio (old) | 4 | 3 | 5 |
| 2025-02 | (916) 555-0101 | GBP - Sacramento | 187 | 163 | 632 |
| 2025-02 | (916) 555-0104 | GBP - Roseville | 123 | 109 | 377 |
| 2025-02 | (916) 555-0105 | GBP - Elk Grove | 113 | 102 | 391 |
| 2025-02 | (530) 555-0101 | GBP - Woodland | 84 | 73 | 295 |
| 2025-02 | (530) 555-0103 | GBP - Yuba City | 75 | 64 | 259 |
| 2025-02 | (209) 555-0101 | GBP - Lodi | 87 | 74 | 297 |
| 2025-02 | (209) 555-0104 | GBP - Stockton | 128 | 111 | 411 |
| 2025-02 | (209) 555-0105 | GBP - Modesto | 141 | 124 | 515 |
| 2025-02 | (707) 555-0101 | GBP - Fairfield | 78 | 67 | 271 |
| 2025-02 | (916) 555-0107 | GAds call asset - Sacramento | 90 | 76 | 289 |
| 2025-02 | (916) 555-0110 | GAds call asset - Roseville | 77 | 69 | 255 |
| 2025-02 | (916) 555-0112 | GAds call asset - Elk Grove | 52 | 45 | 175 |
| 2025-02 | (530) 555-0104 | GAds call asset - Woodland | 63 | 53 | 211 |
| 2025-02 | (530) 555-0106 | GAds call asset - Yuba City | 42 | 36 | 138 |
| 2025-02 | (209) 555-0108 | GAds call asset - Lodi | 44 | 37 | 135 |
| 2025-02 | (209) 555-0109 | GAds call asset - Stockton | 57 | 50 | 185 |
| 2025-02 | (209) 555-0112 | GAds call asset - Modesto | 49 | 43 | 163 |
| 2025-02 | (707) 555-0104 | GAds call asset - Fairfield | 48 | 42 | 163 |
| 2025-02 | (916) 555-0113 | MSAds call ext | 46 | 41 | 169 |
| 2025-02 | (916) 555-0115 | Apple Maps | 37 | 32 | 129 |

… (409 more rows in the original file)

## quote\_callwright\_CW-40772.pdf

[Open the file](inputs/quote_callwright_CW-40772.pdf) · PDF, 4 KB

```
Callwright Corporation
100 Summer Street, 18th Floor, Boston, MA 02110
Proposal
CW-40772
Date
February 6, 2026
Expires
March 20, 2026
Contact
Andrea Gonzales, Enterprise Accounts
(617) 555-0119
Prepared for
Keoni Weber, Search Marketing
Cosumnes Valley Equipment Co.
8140 Elder Creek Road
Sacramento, CA 95828
Callwright Enterprise, sized at the entry band. Your estimate of 40 numbers and 12,000 minutes a month falls inside it.
Fees
Item
Basis
Amount
Callwright Enterprise, entry band
$2,350.00 per month x 24 months
$56,400.00
Implementation and model training
One time
$6,000.00
Total for the 24-month term
$62,400.00
Included in the entry band
Item
Included
Beyond that
Local numbers
150
$2.00 per number per month
Minutes
240,000 per contract year, pooled
$0.030 per minute
Users
25
$20.00 per user per month
Transcripts, lead scoring, card redaction
All minutes
Single sign-on, audit log
Yes
Port-in
Up to 100 numbers
$8.00 per number
Pool sizing
Plan on one pool number for every 5 sessions in the busiest hour.
Terms
Initial term. 24 months from the subscription start date. The fee is fixed for the initial term.
Renewal. Renews for 12 months at a time unless notice is given at least 90 days before the term ends. The monthly fee may rise by up to
7% at each renewal.
Payment. Each contract year is invoiced in advance, net 45. Implementation is invoiced at signature.
Early termination. Remaining fees for the initial term fall due.
Taxes. Taxes and telecom surcharges are additional.
```

## quote\_dialmark\_Q-26-0318.pdf

[Open the file](inputs/quote_dialmark_Q-26-0318.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Dialmark
2200 Barton Skyway, Suite 310, Austin, TX 78704
Quote
Q-26-0318
Date
February 4, 2026
Valid to
March 6, 2026
Contact
Frances Ross, Account Executive
(512) 555-0142
Prepared for
Keoni Weber, Search Marketing
Cosumnes Valley Equipment Co.
8140 Elder Creek Road
Sacramento, CA 95828
Dialmark Pro for nine branches. Quantities follow your estimate of 40 numbers and 12,000 minutes a month.
Dialmark Pro, 12-month term
Item
Basis
Qty
Rate
Per month
Dialmark Pro platform
Includes 50 local numbers, 15,000 minutes a
month and 10 users
Monthly fee
1
$795.00
$795.00
Onboarding and tag setup
One time
1
$1,500.00
First-year total
12 x $795.00 +
$1,500.00
$11,040.00
Rates beyond the included amounts
Item
Rate
Additional local number
$3.00 per number per month
Additional user
$15.00 per user per month
Additional minutes (above 15,000 in a calendar month)
$0.045 per minute
Port-in of an existing number
$10.00 per number, one time
Options, not in the total above
Item
Rate
Conversation AI: transcripts, lead labels, card number redaction
$0.015 per minute, all recorded minutes
Security Pack: SAML single sign-on, audit log, SOC 2 report access
$150.00 per month
Number pool sizing
Visitor-level tracking needs one pool number for every 4 sessions in your busiest hour. Pool numbers count toward the
included 50.
Terms
Term. 12 months from the subscription start date. Onboarding may begin at signature.
Renewal. Renews for 12 months at a time unless either party gives written notice at least 60 days before the term ends.
Renewal pricing. Monthly fees (platform, numbers, users, Security Pack) may rise by up to 5% at each renewal. Per-minute
rates are held for 36 months.

--- page 2 of 2 ---
Billing. Monthly fees for the term are invoiced in advance at the start date, net 30. Per-minute charges are invoiced monthly
in arrears. Included minutes do not roll over.
Leaving. Numbers are released at no charge. Recordings can be exported for 60 days after the term ends.
Taxes. Taxes and telecom surcharges are extra and passed through at cost.
```

## quote\_tallyline\_26-1107.pdf

[Open the file](inputs/quote_tallyline_26-1107.pdf) · PDF, 3 KB

```
Tallyline LLC
815 West Idaho Street, Boise, ID 83702
Customer
Keoni Weber, Search Marketing
Cosumnes Valley Equipment Co.
8140 Elder Creek Road
Sacramento, CA 95828
Estimate
26-1107
Date
February 2, 2026
Good for
60 days
Contact
Douglas Dixon, Sales
(208) 555-0167
Usage-based plan. You pay for what you use and can stop at the end of any month.
Monthly estimate
Item
Qty
Rate
Monthly
Account fee (unlimited users, single sign-on included)
1
$149.00
$149.00
Local numbers
40
$2.50
$100.00
Minutes
12,000
$0.038
$456.00
Estimated monthly total
$705.00
Estimated annual total
$8,460.00
Other rates
Item
Rate
Recording
Included
Transcripts with keyword spotting (optional)
$0.015 per minute
Port-in
$5.00 per number, one time
Setup
No charge, self-serve
How many pool numbers?
Divide the sessions in your busiest hour by 3. Pool numbers are charged at the local number rate.
Terms
Month to month. Cancel with 30 days' written notice. No minimum spend.
Invoiced monthly in arrears by card or ACH.
Rates can change with 60 days' notice. No change is planned, and this estimate assumes none.
Taxes and telecom surcharges are extra.
```
