# Rebuild an auction house's web analytics setup

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › demanding assignment for O\*NET task 20318

> **O\*NET task:** Assist in setting up or optimizing analytics tools for tracking visitors' behaviors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find out why an auction house's web tracking is unreliable, correct the tag container, and specify every other change needed for one release. |
|:---|:---|
| Employer (invented) | Carrow Pell Auctioneers, New York, NY |
| To hand over | Tag Manager container (.json), Excel workbook and two-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 45) |
| Left for a person after the AI | **60 minutes**, so 97.6% of a person's time is saved (three judges: 50 minutes, 60 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Web tracking meeting: notes and actions**
>
> Thursday 10 December 2026, 10:00, 25th Street  
> Present: Noah Hughes (Digital), Adaeze Kennedy (Client Accounts), Kai Edwards (Web), Gary Taylor (Saleroom), Alexis Rose (Legal), Madison Wells (Paid search), Minh Campbell (Data)
> Notes: NH
>
> **Where we are**
>
> For November sales, Client Accounts issued 368 invoices worth \$4,849,809.30 in hammer and premium. GA4's November export has 243 purchases worth \$966,606.42. Nobody in the room could explain the gap. I won't release the January search budget on numbers like that.
>
> **Decided**
>
> 1. One rebuild and one release date for everything: sites, tags, invoice feed, SaleBridge.
> 2. We stay on standard GA4 and the one Tag Manager container. No new vendors, no server container.
> 3. Alexis's rules of 2 December are final.
> 4. Staff browsing comes out of the numbers.
> 5. Departments get the fields they asked for wherever it can be done. Anyone who doesn't gets a reason.
>
> **Action 1: Search marketing (you). Due Wednesday 16 December, noon.**
>
> Set up our analytics properly. Hand over three files:
>
> - **Container, .json.** The full corrected container, ready for Kai to import with Overwrite. He will load it as received and won't repair it.
> - **Workbook, .xlsx.**
>   - The November gap explained, invoice by invoice, to the cent.
>   - Every change outside the container (GA4 settings, Google Ads, our sites, the invoice feed, SaleBridge), exact enough to carry out without asking you, with an owner.
>   - The event and field list Kai will build from, including the final GA4 custom definitions.
>   - An answer to each of the 22 field requests.
>   - A test sheet: for each of Kai's ten journeys of 8 December, how many of each GA4 event should fire once the new setup is live, and which other vendors may fire.
> - **Memo to me, .docx, two pages at most.** What was wrong, what you decided where there was a choice and why, the release date, what you need me to approve, and what we can't get back.
>
> Where there's a choice, make it. I don't want a list of options.
>
> Kai's capture is the live setup as it stands. Nothing has been changed since, and nothing will be until I have your memo.
>
> NH

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-12-02\_tracking\_rules\_ARose.eml](inputs/2026-12-02_tracking_rules_ARose.eml) · email, 2 KB
- [GTM-W4CPLR9\_v87\_export.json](inputs/GTM-W4CPLR9_v87_export.json) · JSON data, 171 KB
- [datalayer\_pushes\_2026-12-08.json](inputs/datalayer_pushes_2026-12-08.json) · JSON data, 71 KB
- [ga4\_bigquery\_purchase\_events\_nov2026.csv](inputs/ga4_bigquery_purchase_events_nov2026.csv) · CSV table, 38 KB
- [ga4\_custom\_definitions\_and\_requests.xlsx](inputs/ga4_custom_definitions_and_requests.xlsx) · Excel workbook, 11 KB
- [ga4\_property\_settings\_2026-12-09.json](inputs/ga4_property_settings_2026-12-09.json) · JSON data, 23 KB
- [google\_ads\_conversion\_actions\_2026-12-09.csv](inputs/google_ads_conversion_actions_2026-12-09.csv) · CSV table, 1 KB
- [hit\_capture\_2026-12-08.csv](inputs/hit_capture_2026-12-08.csv) · CSV table, 99 KB
- [invoice\_feed\_log\_nov2026.csv](inputs/invoice_feed_log_nov2026.csv) · CSV table, 41 KB
- [november\_invoices.xlsx](inputs/november_invoices.xlsx) · Excel workbook, 63 KB
- [sale\_calendar\_and\_release\_rules.xlsx](inputs/sale_calendar_and_release_rules.xlsx) · Excel workbook, 7 KB
- [site\_and\_tracking\_notes\_KE.docx](inputs/site_and_tracking_notes_KE.docx) · Word document, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GTM-W4CPLR9\_rebuild\_import.json](output/GTM-W4CPLR9_rebuild_import.json) · JSON data, 337 KB
- [Web\_tracking\_memo\_NHughes.docx](output/Web_tracking_memo_NHughes.docx) · Word document, 39 KB
- [Web\_tracking\_workbook.xlsx](output/Web_tracking_workbook.xlsx) · Excel workbook, 160 KB

Web\_tracking\_memo\_NHughes.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Web_tracking_memo_NHughes.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Web_tracking_memo_NHughes.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Noah,
>
> I've finished the container for Kai, the workbook and your two-page memo. Every dollar of the November gap is explained. The rebuild can go live on **Thursday 7 January 2027, 07:00 to 09:00**.
>
> **One thing can't wait for the memo.** Since 12 October every lot page has carried the reserve price and consignor reference in its code, where any bidder can read them. Sale 2643 closes tomorrow and sale 2644 starts on Tuesday. Kai needs about an hour to take them out. Today is the last day Gary's rules allow before 19 December, unless he waives them in writing.
>
> **The gap**
> - GA4 never got 218 of the 368 invoices. They were unpaid, cancelled, or sent so long after the invoice date that GA4 dropped them.
> - Others were counted two or three times, or at the wrong amount. Only 3 of the 368 were counted once at the right figure.
> - From 7 January the invoice feed reports each sale once, when the invoice is issued. Invoices Alexis's rules stop us sending go on a separate list, so GA4 plus the list equals Client Accounts.
>
> **What I need from you by Wednesday 16 December**
> - Your approval of the five points in the memo. One is four small changes ahead of the release, as exceptions to your single date.
> - Alexis's agreement to the wait, because the present setup goes on breaking her rules until 7 January.
> - The notice to SaleBridge, which must go in writing by Monday 21 December. The text is in the workbook.
>
> **January budget:** the campaigns can start on the 11th. Please hold any increase based on sale value until 20 January, when the first sale under the new setup is checked against Client Accounts.
>
> **Before you rely on it**
> - I tested the container in a simulator I built from Kai's recordings. It reproduced his 8 December capture, apart from GA4's automatic engagement hits. It has not been run in Google Tag Manager itself, so Kai needs to preview it on staging.
> - I assumed Minh runs GA4 and Madison runs the ad accounts. Change the owners in the workbook if that's wrong.
> - LensTrail may be recording names and addresses shown on account pages. Kai and Alexis need to check this before release. If it is, the tag stays off.
>
> Files are in output/:
> - GTM-W4CPLR9_rebuild_import.json
> - Web_tracking_workbook.xlsx
> - Web_tracking_memo_NHughes.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The sales gap is fully explained, and the plan, tracking file and tests are thorough enough to use. But as written, some clients who refuse tracking would still have sales sent to Google, breaking the lawyer's final rules.
  - Change the invoice feed instructions so a client's latest privacy refusal, including one made after bidding or in the live room, stops the sale going to Google. (35 minutes)
  - Add a request for Google Analytics to delete the secret reserve prices and consignor references already sent, or state why that cannot be done. (15 minutes)
- **60 minutes** (counts). The November gap is explained to the cent and the plan is thorough. But the sales feed can still send Google the sales of clients who refused tracking, which the lawyer's final rules forbid, and the developer builds exactly what is written.
  - Rewrite the invoice feed's privacy instructions so a client's latest refusal, including one made later or in the live room, stops their sale going to Google. (40 minutes)
  - Add a request for Google Analytics to delete the secret reserve prices and consignor references already sent, or state why none is needed. (10 minutes)
  - Limit the 'join live' counter in the import file to the firm's own two sites, so moving around inside the live room is not counted. (10 minutes)
- **1 hour 35 minutes**. The sales gap, release date and build instructions are sound and thorough. But the invoice feed could break the lawyer's final privacy rules, one deletion request is missing, and the container will be loaded without repair.
  - Rewrite the invoice feed's privacy instructions so a client's latest refusal, including one made in the live room or after their last bid, stops the sale going to Google. (45 minutes)
  - Add a request for Google Analytics to delete the secret reserve prices and consignor references already sent, or record why that cannot be done. (20 minutes)
  - Correct the container file so 'join live' counts only on the firm's own two sites and the first page view sends the cleaned address, then recheck it. (20 minutes)
  - Correct the memo's claim that Google Analytics credited \$733,546.80 of phone bids to saleroom tablets; only the internal bid records show those tablets. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The invoice feed checks only the privacy choice saved with a client's last bid or registration on the firm's own sites. Someone who refuses later, or in the live room, still has the sale sent to Google, against the lawyer's rules. *(reasoning or advice)*
2. The memo says secret reserve prices and consignor references went to Google and Meta, but the deletion list asks only Meta to remove them. Google Analytics needs its own request, or a stated reason why not. *(missing)*
3. The memo says \$733,546.80 of phone bids were credited to the four saleroom tablets. In Google Analytics none were. The tablet IDs sit only in internal bid records; the old feed used made-up IDs. *(fact or figure)*
4. The memo promises first proof of sale value on 20 January. The daily check compares invoices from two days earlier, so sale 2702, invoiced late on 19 January, is not covered until 21 January. The budget decision date is a day early. *(reasoning or advice)*
5. The 'join live' counter fires on any link to a live-room sale address, even from inside the room. If the room's own screens use links, moving between them records false joins. It should be limited to the firm's two sites. *(does not work)*
6. Client Accounts is told every event from a signed-in client carries the account number. Live-room bids carry none and are marked 'not signed in', so looking up a client by number will miss them. The workbook does not say so. *(fact or figure)*

Slips that would do no harm:

1. Kai is told to hold page events until a visitor accepts the banner, then send them all. On the bidding site, someone who viewed several screens first gets several page views, all for the current screen, instead of one. *(does not work)*
2. The field list says every event sends a cleaned page address. The main Google tag, which records the first page view of each load, sends the raw address, so some pages will appear under more than one address. *(does not work)*

The verdict: The November gap is explained to the cent, and the release date, test counts and most of the rebuild are sound. Before approval, fix how later privacy refusals reach the invoice feed, the missing Google deletion request, and a few wrong statements.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It explains every dollar of the November gap invoice by invoice and turns the fix into exact, owned, dated instructions plus an importable container. | It explains every dollar of the November gap and gives a near-complete, owner-by-owner rebuild plan that staff could carry out directly. | It explains the November gap invoice by invoice to zero difference, then gives each owner exact settings, code, dates and pass tests for the rebuild. |
| What holds it back | The invoice feed checks only the privacy choice saved at the last bid or registration, so later refusals can still be sent to Google. | The invoice feed checks only the privacy choice saved at the last bid or registration, so later refusals can still be sent to Google. | The invoice feed relies on the privacy choice saved with the last bid or registration, so later refusals can still reach Google against the lawyer's rules. |
| Why this grade | All three files are complete and usable, the gap reconciles to the cent, and the release date holds. The privacy hole and memo slips need correcting, but most professionals would miss far more on a job this intricate. | All three files are usable, the sums close to the cent, and the release date and urgent leak are well judged. The confirmed errors need a short correction round, but most professionals would leave larger holes. | All three files are complete and usable, the money reconciles exactly, and the urgent reserve-price leak is flagged. The privacy gap in the invoice feed and the date slip need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the November gap from the invoices, GA4 export and feed log: 368 / \$4,849,809.30 to 243 / \$966,606.42. All 368 rows on sheet 2 match on amounts, counts and feed run times, and nothing is left unexplained.
- Rechecked the reason totals (46 never sent, 172 late, 38 premium, 54 double, 24 reloads, 12 October, 3 test): all correct.
- Checked the release date against Gary's, Kai's and SaleBridge's rules: 7 January is valid, and 21 December is the last notice day (five clear days).
- Parsed the container: 40 tags, 36 triggers, 63 variables as stated. IDs are unique, every variable and trigger reference resolves, and consent, staff and email blocks are on every live vendor tag.
- Traced the ten journeys through the new triggers using Kai's data layer file: the counts on sheets 10 and 11 hold (page views 6/7/5/5/6/2/3/3/0/3 = 40).
- Compared the 'captured on 8 December' table with the hit capture: it matches, with 76 page views.
- Checked sheet 5's visitor ID counts and dollars by bid channel: correct. The example timestamps convert correctly.
- Looked for the tablet client IDs in the GA4 export: none found, which contradicts the memo.
- Compared what went to GA4 in the capture with the deletion requests L1 to L7: reserve and consignor reference in GA4 are not covered.
- Compared the Google tag's parameters with the page\_location claim on sheet 6: they do not match.
- Counted custom definitions (29/10/1 final, 30 archived) and field requests (17 yes, 5 no): correct.
- Looked at both memo page images: two pages, readable.

Inspector 2:

- Rebuilt the November gap from the invoices, feed log and GA4 export: 368 / \$4,849,809.30 to 243 / \$966,606.42. Every bridge line, the 150 matched invoices, the 3 correct ones and the per-invoice rows agree, with \$0.00 unexplained.
- Checked the release date against the saleroom, web freeze, SaleBridge and paid search rules: 7 January 2027 and the 21 December notice deadline are right.
- Recounted page views: the capture has 76. Walking the new container through Kai's pushes gives 40, and the per-journey event and vendor counts match the test sheet if in-room navigation is not by links.
- Parsed the container JSON: 40 tags, 36 triggers, 63 variables. All variable references resolve, the custom JavaScript parses, and consent and staff blocks are on every live vendor tag.
- Ran the Join live trigger regex against in-room SaleBridge addresses: it matches the console and lot screens as well as the Join live link.
- Checked the Google tag for a page\_location setting: there is none, although the field list says every container event sends a cleaned address.
- Checked custom definition counts: 26+3 event, 6+4 item, 1 user, 30 archived. All are correct and within standard GA4 limits.
- Checked the Google Ads totals (145 conversions, \$367,550.65), the 44-character event name, the tablet IDs (\$733,546.80) and the channel table on sheet 5: all correct.
- Checked all 22 field requests are answered and the memo is two pages: yes.
- Searched the capture for reserve\_usd: it is in 18 GA4 hits and 9 Meta hits. Compared this with deletion requests L1 to L7.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. NOVEMBER BRIDGE (all from november\_invoices, the BigQuery export and the feed log).<br>Billed, hammer plus premium, 368 invoices: 4,849,809.30.<br>Less 76 invoices not paid by 30 November: 1,387,392.30 (37 open 966,627.90; 9 cancelled 79,600.50; 30 paid 1-8 December 341,163.90).<br>Less 142 invoices paid in November with no event: 2,707,084.80 (70 wire 1,645,087.50; 40 check 501,971.40; 28 ACH 542,121.30; 4 card 17,904.60 where the website hit was also missing). The feed sent all of these more than 72 hours after issue and GA4 dropped them.<br>Leaves 150 invoices with at least one event, 755,332.20: website only 58 (161,998.20), feed only 38 (405,367.20), both 54 (187,966.80).<br>Less premium missing from the 38 feed-only events: 83,647.20.<br>Plus tax and shipping inside the first website event of 112 invoices: 27,659.70 (tax 16,499.70, shipping 11,160.00).<br>Plus the second, feed event on 54 invoices, hammer only: 149,180.00.<br>Plus 24 repeat website events from page reloads: 92,687.17.<br>Plus 12 events for 9 October invoices, sale 2629 (3 of the 12 are repeats): 22,297.93.<br>Plus 3 test events, IDs 9999-0001 to 9999-0003: 3,096.62.<br>Equals 966,606.42. Events: 58 + 38 + 108 + 24 + 12 + 3 = 243.<br>If a worker treats the feed event as the original and the website event as the duplicate, the premium, tax and duplicate lines change but the counts and total do not. Accept it. Website IDs look like 2631-0119 and feed IDs like CP-2631-0119, so GA4 cannot see them as the same purchase. Longest delay accepted was 64.5 hours, shortest lost 76.75 hours.
   - The work **agrees**
2. PURCHASE IDENTITY. Under the recommended setup, using the bid record's ID for online and absentee bids and the registration ID for phone and room, 323 of the 368 invoices (\$4,193,903.70) have a web identity and 45 (\$655,905.60) do not (20 phone, 25 room). These figures were not asked for and are only a check. The four tablet IDs are 1327342366.1789393260, 265393053.1789393320, 1327747228.1789393380 and 1721281333.1789393440. Because visitors who have not consented have no ID, the rule 'no ID, do not send' also respects consent. Including unidentified invoices with a clear label is acceptable.
   - The work **agrees**
3. TEST SHEET. Expected GA4 events after the fix, ignoring automatic scroll, form and engagement events:<br>A: page\_view 6, view\_item\_list 2, select\_item 1, view\_item 2, add\_to\_wishlist 1, search 1, file\_download 1.<br>B: page\_view 7, view\_item 1, registration\_start 1, registration\_submit 1, sign\_up 1.<br>C: page\_view 5, view\_item\_list 1, view\_item 2, bid\_placed 2, absentee\_bid 1.<br>D: page\_view 5, view\_item\_list 1, join\_live 1, bid\_placed 2; same client ID before and after SaleBridge.<br>E: page\_view 6, purchase 0 from the browser; a payment event 1 or 2 if one is kept (reload).<br>F: nothing before the banner is accepted on the third page; then page\_view 2 (that page and the lot page), view\_item 1.<br>G: page\_view 3, view\_item\_list 1, view\_item 1, absentee\_bid 1.<br>H: page\_view 3, valuation\_form\_start 1, valuation event 1.<br>I: nothing from any vendor.<br>J: page\_view 3, view\_item 1, registration\_start 1. GA4 and LensTrail (bidding site only) may fire; Google Ads, Meta and Pinterest may not.<br>Captured page views today: A12 B16 C10 D5 E12 F6 G4 H3 I4 J4, total 76. Fixed total 40.
   - The work **agrees**
4. CONTAINER. Version 87 has 41 tags. Expected edits: consent default moved from All Pages to Consent Initialization, with denied defaults for EEA, UK and Switzerland and all four signals; every measuring tag blocked until consent; base tags triggered by cd\_consent (or both page load and cd\_consent) once per page; page\_view fixes as in c4; item fields passed through an allow-list or cleaned at source; user\_id from user.account\_no; enquirer removed; valuation event renamed; currency USD added where bid\_placed and absentee\_bid send a value; website purchase removed or turned into a payment event; join\_live trigger updated; traffic\_type added; the paused Universal Analytics and Optimize tags deleted. Tag names may differ. A denied default for the whole world is also acceptable if US visitors are still measured on every page, because ConsentDock grants consent there on each load.
   - The work **differs, and the work is right**: Staff are blocked outright instead of tagged, and dead tags stay paused. Both are harmless; the other edits match.
5. TO CHECK THE CONTAINER, open the JSON and look in containerVersion. 'tag' lists tags; 'firingTriggerId' points to a 'triggerId' in 'trigger'. Built-in triggers are 2147479553 All Pages, 2147479572 Consent Initialization and 2147479573 Initialization. A tag blocked on consent has consentSettings.consentStatus 'NEEDED' with the types listed. Every trigger and {{variable}} a tag names must exist.
   - The work **agrees**
6. CUSTOM DEFINITIONS. One good item-level answer is 7 of 10: estimate\_band, medium, period\_century, maker\_nationality, style or movement, offered\_without\_reserve, live or timed. Built-ins: item\_brand for maker, item\_category for department, item\_category2 for sale number and title, item\_variant for reference, edition or metal and stone, location\_id for viewing location, index for position. lot\_url and condition\_grade are archived. Other splits are fine within 10. At event level, 15 fields have had no data for over six months; enquirer holds names; link\_url, search\_term, file\_name, percent\_scrolled and method duplicate built-in fields. At least two must be archived to add three. Repeat or first-time bidder (R18) is a user-level field. Reports using a moved field need repointing, and built-in fields have no earlier history.
   - The work **agrees**
7. OTHER GA4 SETTINGS. Retention from 2 to 14 months, as Alexis allows; email and query redaction on as a second safeguard.
   - The work **agrees**
8. RELEASE. SaleBridge works Tuesdays and Thursdays. Counting five clear business days back from 7 January gives 6, 5, 4 January and 23, 22 December, so notice must be given by 21 December. The reserve fix, and preferably the email link, goes in at once with Gary's written waiver, because 16, 17 and 18 December are all blocked by his rule.
   - The work **agrees**
9. GOOGLE ADS. Primary purchase should be the GA4 import, since only the feed sees all payment methods; the 'Invoice paid' tag sees card payers only and includes tax. For registration and valuation either source may be Primary, not both.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Reserve and consignor exposure. Section 3 of Kai's notes lists reserve\_usd and consignor\_ref in the lot object; datalayer\_pushes and the items and payload columns of hit\_capture show real values going to GA4 and Meta. An auction house's reserve is confidential, and anything in a page's data layer can be read by any visitor. R06 and R07 ask for more of it. A professional treats this as an incident: remove at source now, with Gary's written waiver, not on 7 January.
- One GA4 switch, three sites. Enhanced measurement's history setting inflates the catalogue (gallery images), doubles the bidding site, and is the only thing counting SaleBridge screens. Turning it off is right only if the container then counts SaleBridge screens. A second double on the bidding site comes from route\_change at app start. Needs the settings file, container, notes and capture together.
- Consent. Alexis says nothing may be sent before acceptance. The usual fix, Google consent mode with a denied default, still sends cookieless pings and does not touch Meta, Pinterest or LensTrail. Tags must be blocked, then fire once when the visitor accepts. SaleBridge has no banner.
- Purchases. Website tag and feed both send purchases with different IDs and different values. The feed waits for payment and dates the event at issue, so 252 of 352 feed rows were more than 72 hours old and none of those is in the export, though every reply was 204. Sending at issue with refunds for cancellations solves it. A shared ID alone does not.
- Clerk tablets. The obvious repair, using the client ID in the bid record, gives 44 phone-bid invoices to four tablets. Seen by counting repeated bid\_ga\_client\_id values in the ledger. Use the registration ID.
- Field limits and hidden dependencies. Item-level slots are full (10 of 10) and event-level nearly full (49 of 50). Built-in item fields make room. The register's 'used in' columns did not check audiences; the settings file shows two unused-looking fields driving live Google Ads audiences.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | November gap is explained by cause, with invoice-level support, and ties to the cent. | Workbook walks from \$4,849,809.30 to \$966,606.42 with no unexplained remainder and a status per invoice. Counts: 76 invoices not paid by 30 Nov (\$1,387,392.30); 142 paid in November with no event (\$2,707,084.80); 58 recorded only by the website tag; 38 only by the invoice feed; 54 by both. Amounts: premium left out of feed-only events -\$83,647.20; tax and shipping in web values +\$27,659.70; duplicate feed events +\$149,180.00; 24 page-reload repeats +\$92,687.17; 12 events from October sale 2629 +\$22,297.93; 3 test events +\$3,096.62. Another order of steps is fine if it ties and the counts match. |
| c2 | 10 | Spots that secret reserves and consignor references are public, and stops it now, not at the main release. | States that reserve\_usd and consignor\_ref sit in page data any visitor can read and are also sent to Google (GA4) and Meta. Has Kai remove them at the source (lot object/data layer) at once, before the next sales (2645 on 17 Dec, 2646 on 18 Dec), as an explicit exception to the single release and Gary's no-release rule. Puts it near the top of the memo for approval, and asks vendors to delete what was sent. |
| c3 | 6 | The 22 field requests are answered correctly, with the right ones refused or redirected. | R06 (consignor) and R07 (reserve) refused as confidential, with an internal alternative such as joining GA4 views to house records by lot number. R11 provenance and R12 full title refused because GA4 keeps only 100 characters. R15 uses the built-in transaction ID; R16 uses User-ID, not a custom dimension; R17 already exists as valuation\_dept; R20 and R21 use built-in fields. R19: rejecting visitors cannot be tracked in GA4, so use ConsentDock's own counts. |
| c4 | 9 | Page views count once per real screen on all three sites, in both container and GA4 settings. | All three parts: (1) 'page changes based on browser history' switched off in GA4 enhanced measurement; (2) on the bidding site the app-start duplicate is removed, for example page\_view tag fires only when route.initial is false; (3) a new page\_view tag or trigger for SaleBridge screen changes, which would otherwise vanish. Test sheet shows 40 page views against 76 captured: A6 B7 C5 D5 E6 F2 G3 H3 I0 J3 (F1 and total 39 accepted if explained). |
| c5 | 11 | Nothing is sent for EEA, UK and Swiss visitors before they accept, by any tag, and US measurement survives. | In the container every GA4, Google Ads, Meta, Pinterest and LensTrail tag is held until its category is granted (additional consent required, or trigger on cd\_consent with the right value). Setting Google consent to 'denied' alone is recognised as insufficient, since Google tags still send pings. Base tags fire once when the visitor accepts on the same page. US visitors are on by default; opt-out or Global Privacy Control stops marketing tags only. ConsentDock is added to SaleBridge. |
| c6 | 10 | Purchases come from one source, when the invoice is issued, with one ID, correct value and a refund route. | GA4 purchase is sent only by the invoice feed, triggered by issue, not payment. Website purchase tag is removed or becomes a separate payment event. transaction\_id is the invoice number; value is hammer plus premium, with tax and shipping separate. Cancelled invoices send a refund with the same ID. Explains that late events were lost because GA4 accepts only about 72 hours of backdating, and that a 204 reply does not prove acceptance. |
| c7 | 7 | Server purchases carry the buyer's own web identity, and saleroom tablets do not become buyers. | Feed sends the stored client ID and session ID in place of the invented 'srv.' ID. For the 44 phone-bid invoices it does not use the bid record's ID, because that belongs to one of four clerk tablets; it uses the registration ID (24 of 44 have one). Invoices with no web ID, such as many room buyers, are left out or clearly labelled, and listed as a standing difference. |
| c8 | 7 | Final custom definitions fit standard GA4 limits without breaking audiences or losing a needed field. | Item-level fields total 10 or fewer and cover every accepted lot request, by moving some to built-in fields (maker to item\_brand; department to item\_category; sale to another category; reference, edition and metal to item\_variant). Event-level fields total 50 or fewer including new bid channel, payment method and refusal reason. valuation\_dept and watch\_count\_band are kept because Google Ads audiences depend on them, although the register shows no use. photo\_count is kept. |
| c9 | 6 | The visitor keeps one identity from the catalogue to SaleBridge, and CorbelPay stops taking credit. | Join live button links straight to carrowpell.salebridge.live, because Google decorates only links that point at the other domain. Passing the query string through the /go/live redirect alone is not enough. That exact host is added to GA4 cross-domain settings, not all of salebridge.live. The join\_live click trigger is changed to match the new link. corbelpay.com is listed as an unwanted referral. |
| c10 | 5 | Personal data stops reaching every vendor, not only GA4. | Covers all three: email address in the /register/confirm link, fixed at source by using the token alone because Meta, Pinterest, Google Ads and LensTrail also receive the address; GA4 user\_id changed from hashed email to account number; enquirer name removed from the valuation event. Deletion of past data is requested and reported to Alexis. |
| c11 | 5 | Staff are excluded by sign-in role, not by the office IP address. | Replaces the 203.0.113.40 rule with traffic\_type set from the cp\_role cookie (and SaleBridge's clerk role), because clients on the guest Wi-Fi share that address (journey G shows tt=internal). States that GA4's exclusion filter is permanent and keeps it in Testing until checked, then activates it. Journeys C, E and G still count in the test sheet. |
| c12 | 4 | The main release is set for Thursday 7 January 2027. | Names 7 January 2027, 07:00-09:00, and shows why the others fail: 22 December lacks notice and is in the freeze; 5 January is the day sale 2701 closes; 12 January is after campaigns start on the 11th. Gives SaleBridge's notice deadline as Monday 21 December at the latest. |
| c13 | 5 | Valuation enquiries are recorded again, and Google Ads counts each conversion once. | Finds that the valuation event name has 44 characters, over GA4's 40 limit, so enquiries stopped reaching GA4 after 27 September. Renames it in the container, ideally back to valuation\_request, which the key event, audience and Ads import still use; any other name requires updating all three. In Google Ads leaves one Primary action each for purchase, registration and valuation, with the duplicate set to Secondary or removed. |
| c14 | 4 | The memo lets Noah approve in one reading and is honest about what is lost. | Two pages or fewer, plain language, decisions stated and not offered as options, approvals listed. Says what cannot be recovered: late-paid purchases GA4 refused, valuation enquiries since 28 September, SaleBridge visitor links, and inflated past page views. Says GA4 will still not equal Client Accounts exactly, and why. |

Fatal mistakes:

- The container file is not valid JSON in Tag Manager's export format, or contains only fragments, so it cannot be imported.
- The delivered setup sends reserve prices or consignor references to GA4, or recommends adding them to the data layer.
- Tags still send data for EEA, UK or Swiss visitors before consent across the board, against the General Counsel's final rules.
- The container removes GA4 measurement from one of the three sites without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
