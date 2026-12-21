# Complete the payment page marketing tag policy

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › demanding assignment for O\*NET task 16180

> **O\*NET task:** Assist in the development of online transaction or security policies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Finish a security policy controlling marketing scripts on card payment pages, with supporting working papers and a one-page note to the approving committee. |
|:---|:---|
| Employer (invented) | Oriskany Valley Farm & Fuel Cooperative, Utica, NY |
| To hand over | Word policy, Excel working papers and one-page Word covering note |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 42) |
| Left for a person after the AI | **89 minutes**, so 96.1% of a person's time is saved (three judges: 85 minutes, 89 minutes, 1 hour 55 minutes) |
| Mistakes that matter | **7**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **SEC-4417: Complete POL-DS-014, Payment Page Script and Marketing Tag Policy**
>
> | | |
> |---|---|
> | Queue | Security Governance, Oriskany Valley Farm & Fuel Cooperative, Utica |
> | Requester | Matthew Gray |
> | Assigned to | Search Marketing Strategist (L. Estrada's team) |
> | Opened | Monday 13 July 2026 |
> | Due | Wednesday 22 July 2026, 17:00 |
> | Priority | 2 |
>
> You own the tags, so you are drafting this policy. The Technology Policy Committee votes on it on 30 July. v0.3, the positions people have taken, the container export, the browser captures and the rest of the evidence are attached.
>
> Deliver three files:
>
> 1. **POL-DS-014 v1.0 (Word).** Complete and ready to adopt, with no placeholders. v0.3 is a starting point. Where you change one of its rules, list the clause, the change and the reason in the change log. "Payment page" has its PCI DSS v4.0.1 meaning. Every date in the policy must be one we can meet, and the QSA must be able to test it in September.
>
> 2. **Working papers (Excel).** One workbook containing:
>    - every payment page we operate, and any page you considered and ruled out, with the reason;
>    - every script that runs on those pages today, with how it gets there, its owner, your decision and the written justification;
>    - every tag in GTM-N7QX4VB, with what happens to it;
>    - the hosts to be allowed on each payment page, by CSP directive, for Graciela Gutierrez;
>    - every conversion action our campaigns bid on, where it fires now, where it will fire under the policy, and the Q2 spend bidding on it;
>    - the backlog items you want in R26.16, and what happens on which date between adoption and fieldwork.
>
> 3. **Covering note to the Committee (Word, one page).** State what you are asking them to decide, what the business gives up, and your answer to each person who objected.
>
> Do not leave a conflict between positions for me to settle. Decide it and say why. Cite the file behind each finding.
>
> Engineering and Treasury will act directly from these files, so names, hosts, item numbers and dates must be exact.
>
> Matthew Gray  
> Manager, Security Governance

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_POL-DS-014\_positions.eml](inputs/FW_POL-DS-014_positions.eml) · email, 8 KB
- [GTM-N7QX4VB\_v318.json](inputs/GTM-N7QX4VB_v318.json) · JSON data, 117 KB
- [HarrowPell\_ROC\_2026\_scoping\_letter.pdf](inputs/HarrowPell_ROC_2026_scoping_letter.pdf) · PDF, 5 KB
- [POL-DS-014\_draft\_v0.3.docx](inputs/POL-DS-014_draft_v0.3.docx) · Word document, 38 KB
- [TrailLink\_AF-28814\_Schedule\_B.pdf](inputs/TrailLink_AF-28814_Schedule_B.pdf) · PDF, 5 KB
- [autoship\_and\_billpay\_2026-07-07.har](inputs/autoship_and_billpay_2026-07-07.har) · HAR file, 338 KB
- [pagewatch\_monthly\_scan\_May-Jul2026.csv](inputs/pagewatch_monthly_scan_May-Jul2026.csv) · CSV table, 24 KB
- [paid\_search\_Q2\_2026.xlsx](inputs/paid_search_Q2_2026.xlsx) · Excel workbook, 12 KB
- [paybrook\_account\_config\_2026-07-08.json](inputs/paybrook_account_config_2026-07-08.json) · JSON data, 3 KB
- [store\_checkout\_2026-07-07.har](inputs/store_checkout_2026-07-07.har) · HAR file, 385 KB
- [web\_platform\_routes\_and\_backlog.xlsx](inputs/web_platform_routes_and_backlog.xlsx) · Excel workbook, 14 KB
- [web\_vendor\_register\_and\_GTM\_access.xlsx](inputs/web_vendor_register_and_GTM_access.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [POL-DS-014\_covering\_note.docx](output/POL-DS-014_covering_note.docx) · Word document, 38 KB
- [POL-DS-014\_v1.0.docx](output/POL-DS-014_v1.0.docx) · Word document, 48 KB
- [POL-DS-014\_working\_papers.xlsx](output/POL-DS-014_working_papers.xlsx) · Excel workbook, 73 KB

POL-DS-014\_covering\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="POL-DS-014_covering_note.docx, page 1" width="300"></a>

POL-DS-014\_v1.0.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="POL-DS-014_v1.0.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Matthew,
>
> The policy, the working papers and the one-page note to the Committee are finished and ready for the 23 July papers.
>
> **Three things should not wait for the vote on 30 July:**
> 1. **Bill pay card page.** Paybrook's hosted page (`secure.paybrook.com/hpp/ovff-billpay`) loads our whole tag container, including session replay, beside an unframed card form. The replay tool, Glassline, masks only password boxes. Amanda should clear the container ID by 24 July. Your team should check whether any card numbers were recorded; the captures don't show that.
> 2. **Farm credit form.** By its trigger, the same replay tag also runs on `/credit/apply`, which collects Social Security numbers. I have scheduled the fix for 24 July. Please have those recordings checked too.
> 3. **Customer emails.** The confirmation page address carries the customer's email in readable form to Google, Meta, Microsoft and Pinterest, against our privacy notice. The earliest release that can fix it is 18 August. Betty should know now.
>
> **What I decided**
> - **Payment pages:** there are five today. v0.3 listed only one of them, plus `/billpay`, which takes no card data.
> - **Scripts:** checkout goes from as many as 31 to six on 18 August. Marketing tags, chat and testing come off every payment page. Paybrook and Kestrel stay.
> - **R26.16:** I ask for eight items, 29 of the 30 points.
> - **Prebuy deposits:** these move on 11 August to a Paybrook page that is already built, with no release work.
> - **Bidding:** no conversion action is lost. The two campaigns that bid on Add payment info (\$55,007.60 in Q2) will bid on the delivery step instead.
>
> **What I could not confirm**
> - The wallet and prebuy pages were never captured, so I worked out their script lists from the container, templates and Paybrook settings. Captures are due by 4 August.
> - I assumed Paybrook's deposit page can charge a fixed \$250 and return a reference. Amanda confirms by 7 August. If it can't, the deposit button comes off and the two prebuy campaigns pause.
> - I assumed PageWatch can log in and follow a customer's path. If it can't, a weekly browser capture replaces it.
>
> **Dates with no slack**
> - Daniel's written notice must reach TrailLink by 4 August; I scheduled it for 31 July.
> - If R26.16 slips past 21 August, we lose one of the three weekly scans the QSA asked for.
>
> Files are in output/:
> - POL-DS-014_v1.0.docx
> - POL-DS-014_working_papers.xlsx
> - POL-DS-014_covering_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The research, page list and main decisions are sound and complete. But staff will act directly on these files, and a few steps would expose customer pages to tracking, break the policy's own rules or mislead the Committee.
  - Keep the tracking block on all account pages in the 24 July tag change; as written, Meta tracking and session recording would start on login, orders and address pages. (10 minutes)
  - Have monitoring of the new prebuy deposit page running before it opens on 11 August, and excuse that page from the 7 September scan, after it has closed. (15 minutes)
  - Stop the TrailLink tag loading its unregistered supplier before 3 August, or move that rule's start date, so the policy is not broken on its first day. (15 minutes)
  - Correct the claim that protecting customer emails sooner would end purchase tracking; decide whether to pause the Meta and Pinterest tags now, and update the note and workbook. (20 minutes)
  - Deal with the TrailLink contract before removing its tag from the bill pay and credit pages: ask first, set a fallback, and tell the Committee. (15 minutes)
  - Add Google's Conversion Linker to the advertising tags blocked on the credit application and bill pay pages, in both the tag list and the change list. (5 minutes)
  - Put the decision to switch on email redaction in Google Analytics into the change list and calendar, with an owner and a date. (5 minutes)
- **89 minutes** (counts). The research, decisions and structure are sound. But staff will act directly on these files, and a few steps would start new tracking on account pages, break the policy's own rules or mislead the Committee. All are quick corrections.
  - Correct the 24 July tag block so it covers all customer account pages, not just the wallet; otherwise Meta tracking and session recording start on login, orders and address pages. (15 minutes)
  - Ask TrailLink before removing its tag from bill pay and credit pages, add a fallback if it refuses, and tell the Committee about the contract conflict. (20 minutes)
  - Get TrailLink's unregistered coupon supplier switched off before 3 August, or move that rule's start date, so the policy is not broken on its first day. (12 minutes)
  - Schedule monitoring of the new prebuy deposit page before it opens on 11 August, and exempt it from the 7 September scan because it will have closed. (15 minutes)
  - Correct the statement to the Committee and Legal about customer emails: Meta and Pinterest tags could be paused now without hurting any campaign's bidding. Then restate the decision. (15 minutes)
  - Add Google's Conversion Linker advertising tag to the 24 July block on the farm credit and bill pay pages, and update the tag list. (7 minutes)
  - Put the decision to hide emails in Google Analytics into the change list and calendar, with a named owner and date. (5 minutes)
- **1 hour 55 minutes**. The policy, page list and release plan are thorough and sound. But staff will act directly from these files, and a few steps would expose customers to new tracking, break the policy's own rules or mislead the Committee.
  - Keep the existing block on all account pages in the 24 July tag change, so ad tracking and session recording do not start on login, orders and address pages. (15 minutes)
  - Have monitoring of the new prebuy deposit page running before it opens on 11 August, and excuse that page from the 7 September scan test, since it will be closed. (20 minutes)
  - Pause the TrailLink tag from 3 August until its unregistered supplier is switched off, or start that rule later for TrailLink, so the policy is not broken on day one. (20 minutes)
  - Correct the claim that stopping customer emails early ends all purchase tracking; offer the Committee and Legal the option of pausing the Meta and Pinterest tags now. (20 minutes)
  - Tell the Committee that removing TrailLink's tag from bill pay and credit pages departs from its contract, ask TrailLink before the change, and add a fallback if it refuses. (25 minutes)
  - Block Google's Conversion Linker advertising tag on the farm credit and bill pay pages, like the other advertising tags, in both the tag list and the change list. (8 minutes)
  - Add the decision to hide emails in Google Analytics to the change list and calendar, with an owner and a date. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The 24 July tag change swaps a block covering all pages under /account/ for one covering only the wallet. Meta tracking and session recording would start on login, orders, address and fuel account pages until 18 August. The old block should stay. *(does not work)*
2. The policy says a new payment page may not take cards until its monitoring runs. The new prebuy deposit page opens on 11 August, but its monitor is built on 17 August. The plan breaks its own rule. *(reasoning or advice)*
3. From 3 August the policy bars tags that load unregistered suppliers. The TrailLink tag keeps loading CouponSentry, which is unregistered, until about 7 August. The clause is breached on its first day, which the Committee said it would not accept. *(reasoning or advice)*
4. The Committee and Legal are told that stopping readable customer emails reaching ad partners before 18 August would switch off purchase tracking. That is overstated: Meta and Pinterest tags could be paused alone, as no campaign bids on them. *(reasoning or advice)*
5. TrailLink's contract requires its tag on every page except card-entry pages. The plan removes it from the bill pay start and credit application pages on 24 July, a week before asking TrailLink. The Committee is not told, and there is no fallback. *(reasoning or advice)*
6. The policy bars advertising tags from the farm credit application and bill pay pages from 30 July. Google's Conversion Linker, an advertising tag, is marked 'no change' and keeps running on both. It needs the same block as the others. *(does not work)*
7. The workbook records a decision to switch on email redaction in Google Analytics now, but only in a list of open points. The change list and calendar have no such step, owner or date, so it is likely to be missed. *(missing)*

Slips that would do no harm:

1. The covering note says two campaigns will bid on the 'completed' delivery step. The browser capture shows the signal firing as the customer arrives at that step. The workbook admits the doubt, but the note does not. *(fact or figure)*
2. The compliance test says the 24 August, 31 August and 7 September scans cover every payment page. The prebuy deposit page closes after 31 August, so the last scan cannot cover it. The test should exempt it. *(wording)*

The verdict: A thorough, well-sourced package that finds every payment page, counts the scripts and spend correctly, and settles each objection. Several interim steps need fixing first: one tag change starts tracking on customer account pages, and two policy rules would be broken by its own timetable.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds every real card page, including the exposed bill pay page, and traces each script, conversion and release item to evidence with workable dates. | It finds every page that takes cards, including ones nobody had listed, and turns the evidence into exact tag, host, release and date instructions. | It finds every page that takes cards, including ones nobody had listed, and traces each script to an owner, decision, reason and source file. |
| What holds it back | Some dated steps break its own rules, and the 24 July tag change would start Meta and session recording on other account pages. | Several interim steps break its own rules or open gaps, notably restarting Meta tracking and session recording on customer account pages until 18 August. | Some dates and tag settings break its own rules, including an unregistered supplier on 3 August and tracking briefly returning to account pages. |
| Why this grade | All three files are complete, specific and largely correct, and they settle every dispute. Several tag and timing errors need fixing before anyone acts, but most professionals would miss more of the hidden problems this work found. | It settles every dispute, uncovers serious hidden exposures and gives teams a usable plan. A few transition dates and one tag setting need correcting before use, but most professionals would miss far more in this evidence. | All three files are complete, decisive and usable, and they uncover serious exposures most people would miss. Several dates and tag settings need correcting before action, but those are short edits to an unusually thorough package. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the payment page list from the route list, Paybrook config, container and captures: same five live pages, plus ovff-deposit from 11 August. Agrees.
- Recounted scripts per page from the HAR files and trigger logic: 31/31/27/21/23 today. Agrees.
- Matched every HAR timestamp cited in the script inventory to the capture entry: no mismatches.
- Checked CSP hosts and the assembled headers against the captured requests: they match.
- Recalculated Q2 spend by conversion action: \$1,338,717.59 bidding, \$55,007.60 on Add payment info, 20.9% moving page. Campaign data copied correctly.
- Checked backlog points (29), dependencies, scope lock, release and freeze dates: correct.
- Checked TrailLink notice (10 Business Days before 18 August is 4 August) and the three weekly scans before fieldwork: correct.
- Checked all 55 GTM tags are listed and the decision counts add up: correct.
- Traced each GTM exception before and after publish A against trigger types: found a regression on the account pages.
- Compared each policy clause's effective date with the calendar and the tag decisions: found three clauses breached on or after the day they take effect.
- Viewed the covering note image: one page, readable, every person answered.

Inspector 2:

- Recalculated Q2 bidding spend by conversion action from paid\_search\_Q2\_2026.xlsx: \$1,338,717.59 in total, \$900,096.24 on purchase, \$55,007.60 on Add payment info, 20.9% changing page. All match.
- Counted scripts in both HAR captures: 29 at checkout (31 with TrailLink), 21 on the bill pay hosted page. Both match.
- Checked all 55 GTM tags against their triggers and exceptions. The counts and most of the readings of what each tag reaches are right. Publish A's removal of trigger 64 is a fault.
- Compared the payment page list with the Paybrook export and the 46 routes. The list is complete and the ruled-out pages are sound.
- Checked CSP hosts by directive against both captures and found no missing host for the checkout or autoship card step.
- Checked the R26.16 points (29 of 30), dependencies, scope lock, release and freeze dates, and the TrailLink 10-business-day notice. All correct.
- Compared each clause's effective date in policy section 6 with the calendar on sheet 8. Found two clauses the plan itself breaches.
- Checked PageWatch figures: 20 scripts at checkout, 56 re-baselined, no reviewer notes, 10-second dwell. All match.
- Viewed the covering note image: it fits one page and is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER. A payment page under PCI DSS v4.0.1 is a page with fields that capture card data, including a merchant page that embeds a processor's card fields in an iframe. Requirement 6.4.3 needs every script on such a page to be authorized, integrity-checked and listed with a written justification. Requirement 11.6.1 needs change and tamper detection on page headers and scripts at least once every seven days, or at a frequency set by a targeted risk analysis. A page that only redirects to a processor is not itself a payment page.
   - The work **agrees**
2. SCRIPTS TODAY. 38 distinct script files across the five pages. 10 are acceptable: three checkout bundles, three site bundles, Paybrook fields.js, Paybrook's own hosted-page script and two Kestrel files. 28 should not be on payment pages. Store checkout: 29 in the capture, plus TrailLink MasterTag and CouponSentry for affiliate visitors. The direct PageWatch scan of /checkout/payment shows 20; it misses Meta, Pinterest, Glassline, Tandem Chat and Google Places. Autoship: 29 plus 2, including HeatTile and Listwell. Hosted page: 21, of which one is Paybrook's; TrailLink cannot load there because its cookie belongs to another domain. Wallet, derived from template and container because there was no capture: 25 plus 2; Meta and Glassline are genuinely blocked there by 'EX - My Account', but Reachwell, chat, UET, Pinterest, ClickWarden, RingRoute, Listwell and HeatTile are not. Offers, also derived: 21 plus 2, plus any PageForge scripts, which cannot be verified from the files.
   - The work **agrees**
3. TARGET STATE. Payment documents carry no tag container, no consent banner and no A/B script. The banner is not needed where no marketing tags run (Betty Fontenot's rule), but it must load first on the new confirmation page and on /autoship/welcome. Marketing tags remain allowed on contact, delivery and confirmation. The hosted page has its tag\_container\_id cleared. Once that is done it carries only Paybrook's scripts. Prebuy: remove the card frame from the offers page, link to secure.paybrook.com/hpp/ovff-deposit, have Treasury set its return\_url to a thank-you page on offers, and fire the conversion there. PageForge cannot set response headers on the current plan, which is why the card frame should not stay. A worker who keeps the frame but removes every tag and gives a workable inventory and monitoring method can earn up to half of any points that depend on the prebuy solution.
   - The work **agrees**
4. After customers return from a Paybrook page, secure.paybrook.com should be listed in GA4 as an unwanted referral. This is good practice and is not scored.
   - The work **does not give this**: Unwanted referral setting is not mentioned; the request did not ask for it.
5. SPEND, Q2 2026, campaigns whose bid strategy uses conversions. Google: Purchase 842,503.76 (10 campaigns); Autoship 160,966.59 (3); Prebuy 54,402.10 (2); Add payment info 55,007.60 (2); Fuel quote 144,173.15 (3, unaffected). Microsoft: Purchase 57,592.48 (2); Autoship 9,866.31 (1); Fuel quote 14,205.60 (1, unaffected). Exposed: Google 1,112,880.05 plus Microsoft 67,458.79, total 1,180,338.84. If every campaign assigned to those goals is counted whatever its bid strategy, the figures are Google 1,241,334.23 and Microsoft 75,663.56; accept these only if labelled that way. Calls from ads do not depend on the website.
   - The work **agrees**
6. R26.16. WEB-3301 (5), 3302 (8), 3303 (3), 3304 (5), 3305 (3), 3306 (2) = 26. Adding 3310 (1) and 3311 (2) gives 29 of 30. Chat (8) cannot be added to the 26.
   - The work **agrees**
7. DATES. At once, before the vote: clear the hosted-page container, delete HeatTile, remove publish rights for outside parties (Northgate Media users 1 and 2, Splitfoundry support). By 31 July or shortly after: prebuy redirect; enhanced conversions switched to the hashed value; transaction ID added; new add\_shipping\_info conversion running. By 4 August: scope lock and TrailLink written notice (ten business days before 18 August). 18 August: R26.16 live, TrailLink test sale, and the rules for the www payment pages take effect. Weekly monitoring runs from 18 August give at least three cycles by 11 September. 28 August: evidence due. 1 September: freeze. 14 September: fieldwork.
   - The work **agrees**
8. INTERIM CHOICE FOR STORE CHECKOUT, 30 July to 18 August. Either is acceptable if stated: (a) date the www rules from 18 August and record the gap as a temporary exception with an owner and end date; or (b) block marketing tags on contact, delivery and payment with an all-events exception straight away. With (b) the base tags must be made to load at confirmation, or Meta, Pinterest and Microsoft purchases stop recording. A type (b) plan that overlooks this should not get full marks on c11.
   - The work **agrees**
9. OTHER POINTS. Reachwell (no security review, unregistered sub-vendors) and ClickWarden (no data terms, bought on a purchasing card) should be suspended or reviewed, not simply moved. CouponSentry can be switched off under Schedule B.4. /credit/apply should have a rule barring advertising tags and replay, as Legal asked. Approvals and evidence are kept three years. The bill pay hosted page also runs advertising tags without the consent banner, which breaks Legal's rule; noticing this is good work and is not scored.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Store checkout is a single browser document. The route inventory marks delivery, payment and confirmation as 'client route', and the store capture has one page entry for all four steps. Blocking by address does not unload scripts already running. A professional makes payment, and then confirmation, separate page loads.
- The container looks protected and is not. 13 tags carry exceptions, but the main exception is a Page View type that cannot block later events, and the autoship exception tests Page Path for a query string. The monthly scan opens the payment address directly, which hides the failure. A professional tests trigger logic against the real journey.
- Two payment pages are outside the obvious lists. The prebuy deposit page appears only by joining the campaign final URLs, the Paybrook profile ovff-prebuy and the offers triggers in the container. The wallet page is in the route inventory but takes no order. A professional looks for card fields, not for checkouts.
- Fuel bill pay redirects to a hosted page, which would normally take it off the Cooperative's list. The Paybrook config shows the Cooperative's own container was added to that page, and the capture shows it running. There the card fields are not in an iframe, so it is the most serious exposure in the file and needs same-day action.
- Removing the email from the confirmation address is right, but enhanced conversions read it from there. The container variable, the capture and the data layer sheet must be put together. Making confirmation reloadable also exposes the missing transaction ID.
- Not everything fits in 30 points. Six items (26 points) are needed to make the policy true and keep measurement. Chat at payment, the badge test and the prebuy rebuild have to give. Prebuy is solved without engineering, by sending customers to the unused ovff-deposit hosted page.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | The payment page list has the right five pages in and the right pages out. | IN: (1) /checkout/payment; (2) /autoship/enroll at step 2; (3) /account/wallet, although no order is placed there; (4) offers.ovfarmfuel.com/prebuy-2026, which is missing from the route inventory; (5) the Paybrook hosted page secure.paybrook.com/hpp/ovff-billpay, because the Cooperative's own tag container is configured on it. OUT, with reasons: /billpay (only redirects, no card entry), /gift-cards/balance (store-only card, not a payment brand card), /credit/apply (Social Security numbers, not card data). 2.5 points for each correct page in, 1.5 for the three exclusions. |
| c2 | 4 | Every one of the 55 container tags has a specific and sensible disposition. | All 55 tags listed by name or ID. HeatTile and the two paused UA tags are deleted. GA4 and Ads 'Add payment info' are retired or replaced. Ads - Purchase - Store and Ads - Prebuy deposit are changed. Tags that never touch payment (for example Fuel quote, TrueCrop Reviews, Schema) are left alone, not removed. |
| c3 | 9 | It recognizes that store checkout is one browser document, so earlier scripts remain live at payment. | States that /checkout/contact to /checkout/confirmation is a single page load (route inventory 'client route'; the capture has one page entry, page\_4), so scripts loaded at contact or delivery are still running when card fields appear. Concludes that blocking tags on the /checkout/payment address cannot fix this. Requires payment to load as its own document without the tag container (WEB-3301 with WEB-3303). |
| c4 | 8 | It shows why the existing tag exceptions do not protect payment pages, rebutting Layla Estrada's claim. | Gives both faults. (a) 'EX - Payment pages' is a Page View exception, so it cannot block tags fired by DOM Ready, Window Loaded or Timer, and in the real journey the page view happens at /checkout/contact, so it never matches. (b) 'EX - Autoship card step' tests Page Path for 'step=2', but Page Path excludes the query string, so it never matches. Also explains that the PageWatch scan looks cleaner because it opens /checkout/payment directly and waits 10 seconds (20 scripts, against 29 in the real journey). |
| c5 | 8 | The script inventory combines captures, container and page templates, including scripts no capture shows. | Includes the hard-coded scripts (Consently, Splitfoundry, Faultline, Google Places); the scripts loaded by other scripts (DeviceGraph via ClickWarden; AdBridge-X and AudienceLoop via Reachwell), noted as absent from the vendor register; and TrailLink MasterTag with CouponSentry, which only loads for affiliate visitors so is absent from captures. Wallet and offers inventories are derived and marked as not captured. Expected counts: checkout 29 seen plus 2 affiliate; autoship 29 plus 2; hosted page 21; wallet about 27; offers about 23. Allow plus or minus 2. |
| c6 | 8 | It treats tags on the Paybrook hosted page as urgent, and HeatTile as urgent too. | Finds GTM-N7QX4VB set as tag\_container\_id on ovff-billpay (last updated 19 October 2023), so about 20 marketing scripts including Glassline replay run in the same document as the card fields, with no iframe between them. Has Treasury clear the setting at once, without waiting for the 30 July vote or R26.16, and refers it to Security for assessment of past exposure. Also removes HeatTile at once: contract ended 30 November 2024, vendor wound up, script still loading on autoship and account pages. |
| c7 | 8 | The permitted scripts and host list are correct, with a workable integrity method for each. | Only first-party bundles, Paybrook and Kestrel are authorized. script-src: static.ovfarmfuel.com, js.paybrook.com, cdn.kestrelrisk.com, h.kestrel-dn.com. frame-src: fields.paybrook.com, 3ds.paybrook.com. connect-src: self, api.paybrook.com, collect.kestrelrisk.com. img-src includes h.kestrel-dn.com. No Google, Microsoft, Meta or chat hosts. Says fixed hashes cannot work for Paybrook (evergreen) or Kestrel (rebuilt daily), so relies on host restriction plus change detection or vendor change log. Faultline is acceptable only if separately justified. |
| c8 | 8 | Each bid-on conversion is mapped from where it fires now to where it will fire, with spend. | Purchase: moves to /checkout/confirmation as its own document (WEB-3302); Google \$842,503.76, Microsoft \$57,592.48. Autoship: moves to /autoship/welcome (WEB-3304); Google \$160,966.59, Microsoft \$9,866.31. Prebuy: moves to a thank-you page after the hosted page; \$54,402.10. Add payment info: replaced; \$55,007.60. Fuel quote: unaffected; Google \$144,173.15, Microsoft \$14,205.60. Total exposed \$1,180,338.84. Excludes campaigns not bidding on conversions (impression share, manual CPC, maximize clicks, target CPM), or shows them separately. |
| c9 | 5 | It replaces 'Add payment info' with a near-equivalent signal from before the payment page. | Moves the two campaigns (NB - Barn & Livestock Equipment and Shopping - Tanks & Gates) to a new conversion on add\_shipping\_info, which fires on /checkout/delivery. Supports it with volume: 107,688 against 99,132 in the quarter, so payment is about 92% of it. Rejects purchases as the goal because the two had only 18. Expects a learning period or target adjustment and schedules the switch before the old signal stops. |
| c10 | 8 | It finds the readable email leak and fixes it without breaking conversion tracking. | Shows that the confirmation address carries the customer's email in readable form to ad and analytics vendors (Google Analytics, Google Ads, Microsoft, Meta, Pinterest, Glassline), contradicting the privacy notice Betty Fontenot quotes. Selects WEB-3306. Notices that enhanced conversions read the email from that same address (variable 'URL - email'), so it must first be switched to user\_data.sha256\_email\_address. Also adds the missing transaction ID to Ads - Purchase - Store, since a reloadable confirmation page would count orders twice. |
| c11 | 7 | The R26.16 selection fits 30 points and the dated plan works before fieldwork. | Selects WEB-3301, 3302, 3303, 3304, 3305 and 3306 (26 points); WEB-3310 and 3311 may be added (29). Declines chat (3297), server tests (3299), prebuy rebuild (3308) and server-side tagging (3290). Dates: scope lock and TrailLink's ten-business-day written notice by 4 August; live 18 August; evidence 28 August; freeze 1 September; three weekly monitoring cycles completed between 18 August and 11 September. Prebuy uses the ovff-deposit hosted page with no release needed. |
| c12 | 6 | The policy corrects the unworkable or non-compliant rules in v0.3 and logs each change. | Corrects all of: 4.1 total third-party ban (Paybrook and Kestrel are needed); 4.2 hash on every script; 4.3 reliance on exceptions; 4.4 container publication counting as authorization; 4.5 inventory from one scan; 4.6 monthly scan and automatic re-baselining, to at least every seven days with alerts, following the customer's path; 4.9 twelve-month department-head exceptions; section 6 single effective date. Each has a reason in the change log. |
| c13 | 4 | The covering note answers Jose, Daniel, Diana and Layla with a decision and correct reason. | Jose: an iframe does not exempt the page, since a script on the surrounding page can replace or overlay it, and a Level 1 merchant files a full report, so the SAQ A change does not apply; ClickWarden is ad-click detection, not card fraud screening. Daniel: Schedule B.2 itself excludes card pages. Diana: only 212 of 9,480 chats (2.2%) start at payment, and 41% against 14% does not prove chat causes completion; the badge test ends by 18 August. Layla: the exceptions do not work. |
| c14 | 3 | The policy could be adopted as written, and the note fits one page. | Policy rules are short, numbered and testable, each naming a responsible role and, where needed, a date. No placeholders remain. Definitions, tag customer-data rules, container access (including removal of Northgate Media and Splitfoundry publish rights), emergency removal and three-year records are all filled in. The note is one page and opens with the decisions asked for. |

Fatal mistakes:

- The policy allows Google Tag Manager or any advertising, analytics, replay or chat script to keep running on a page where customers type card details, with no end date before fieldwork on 14 September.
- The policy removes the tags but leaves store purchases or autoship enrollments unmeasured, without telling the Committee that campaigns bid on them.
- The policy blocks Paybrook or Kestrel on the card pages, so that payments fail or the chargeback guarantee is lost.
- One of the three files is missing, or the policy still contains placeholders in its rules.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
