# Update website tracking for a new site launch

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Search Marketing Strategists](../README.md) › everyday assignment for O\*NET task 20318

> **O\*NET task:** Assist in setting up or optimizing analytics tools for tracking visitors' behaviors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a company's Tag Manager container and tracking plan so visitor behavior is measured correctly when its new website goes live. |
|:---|:---|
| Employer (invented) | Buffalo Bend Hose & Gasket, Houston, TX |
| To hand over | Import-ready Tag Manager container (.json) and updated tracking plan workbook (.xlsx) |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 15) |
| Left for a person after the AI | **30 minutes**, so 96.4% of a person's time is saved (three judges: 30 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Banks <mbanks@buffalobendhose.com>  
> **To:** Abebe Ward <award@buffalobendhose.com>  
> **Date:** Wednesday, October 14, 2026, 8:52 AM  
> **Subject:** FW: Tracking for the new site
>
> Abebe,
>
> Omar's note is below. The new site goes live Monday, November 2, and tracking has to be ready before then. I need two files from you by Wednesday, October 21:
>
> 1. **The Tag Manager container as a .json file Omar can import.** He will import it with Overwrite, so it has to be the whole container, not only the new pieces.
> 2. **Our tracking plan (.xlsx), updated to match.** Keep the same tabs. Omar tests from the Events tab, and I will make the GA4 changes myself from the GA4 Settings tab, so fill in the last two columns where something has to change.
>
> Cover everything on the Reporting Needs tab. Keep the names generate_lead, phone_click and file_download so we can compare with past months. Take out what is dead: Universal Analytics, Hotjar and chat. The Google Ads and LinkedIn tags stay.
>
> One more thing to fix in this round. Page views nearly doubled in March and file downloads did the same in June, with no more visits than usual. The monthly counts are attached.
>
> Thanks,  
> Monique
>
> ---
>
> **From:** Omar Le <ole@buffalobendhose.com>  
> **To:** Monique Banks <mbanks@buffalobendhose.com>  
> **Date:** Tuesday, October 13, 2026, 3:31 PM  
> **Subject:** Tracking for the new site
>
> Monique,
>
> The new site is finished on staging and the front-end code is frozen. I wrote up what the pages send to Tag Manager and how the links are built, and saved three staging pages. Today's export of our container is attached too.
>
> The quote form no longer goes to a thank-you page, so the current quote tracking will stop at launch unless it is changed.
>
> Once I have the import file I will load it into a new workspace, test it on staging, and publish on launch morning.
>
> Omar

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BBH\_tracking\_plan.xlsx](inputs/BBH_tracking_plan.xlsx) · Excel workbook, 14 KB
- [GA4\_event\_counts\_Jan-Sep\_2026.csv](inputs/GA4_event_counts_Jan-Sep_2026.csv) · CSV table, 4 KB
- [GTM-WK7B4NQ\_workspace\_export.json](inputs/GTM-WK7B4NQ_workspace_export.json) · JSON data, 63 KB
- [New\_site\_data\_layer\_notes.docx](inputs/New_site_data_layer_notes.docx) · Word document, 39 KB
- [staging\_branches\_page.html](inputs/staging_branches_page.html) · web page, 7 KB
- [staging\_product\_page.html](inputs/staging_product_page.html) · web page, 6 KB
- [staging\_quote\_page.html](inputs/staging_quote_page.html) · web page, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BBH\_tracking\_plan.xlsx](output/BBH_tracking_plan.xlsx) · Excel workbook, 19 KB
- [GTM-WK7B4NQ\_container\_import.json](output/GTM-WK7B4NQ_container_import.json) · JSON data, 95 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Monique,
>
> The Tag Manager import file and the updated tracking plan are ready. I checked the import file offline against the sample events in Omar's notes and every link on his three saved pages. Each one set off the right tags once, with the right branch, product line and document type. I couldn't load it into Tag Manager itself, so Omar's staging test is the first real run.
>
> **Why the counts doubled**
> - **Page views:** Lamplight's LinkedIn work on March 10 added a second page view tag. I removed it.
> - **File downloads:** our PDF tag, added June 2, counts the same clicks GA4 already counts by itself. I kept ours, and you turn off GA4's automatic one.
> - **After launch:** expect about 27,000 page views and 675 downloads a month at current traffic. That is the true level, not a drop. To compare with past months, halve page views for April to September and downloads for June to September. March is only partly doubled.
>
> **What you need to do in GA4** (details are in the GA4 Settings tab)
> 1. **By Friday, October 30:** create the seven new custom dimensions. GA4 won't fill them in for earlier dates.
> 2. **Launch morning, right after Omar publishes:**
>    - Turn off the automatic Site search and File downloads.
>    - Unmark `chat_open` as a key event.
>    - Archive Chat agent.
> 3. **Before Omar tests:** turn off automatic File downloads in the dev property too, if it is on there. Otherwise he will see every download twice.
>
> **For Omar**
> - Overwrite wipes out anything changed in the container since his October 13 export, so nobody should edit it before he imports.
> - He should publish at the same moment the site switches over. The new quote tracking doesn't work on the old site, and the old tracking doesn't work on the new one. A gap would cost Wanda conversions.
> - The Google Ads and LinkedIn tags use their live IDs on staging too. He should test in a private window that didn't come from an ad.
>
> **What the reports won't show**
> - **Builder opens by hose type:** the site sends no hose type until an assembly is finished. Homer will get total opens, then finishes and quote requests by hose type.
> - **New or existing customer:** that question isn't marked required on the saved quote page, so some quotes may show "(not set)". Please ask Omar whether the form enforces it.
> - **Quotes with several items:** they count under the first item's product line.
> - **Past calls by branch:** the old setup didn't have Baytown's new number, Freeport or the after-hours line. Any clicks on those were counted as "Other".
>
> I made two small additions. Reporting Needs has a new column showing where to find each answer in GA4. There is also an extra event for Add to quote in the builder. The plan uses November 2 as the change date, so update it if launch moves.
>
> Files are in output/:
> - GTM-WK7B4NQ_container_import.json
> - BBH_tracking_plan.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 0 |
| Without it | 37 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The import file is complete, keeps the ad tracking running and stops the double counting. The settings and test steps are clear. The slips are in side notes about reading reports, and the plan itself says doubling lasts until launch.
- **Nothing** (the middle answer). The import file is complete, removes the dead tags, fixes both double counts and keeps ad conversions running. The settings list matches it. The faults are small wording slips in guidance notes; no data is lost.
- **23 minutes**. The import file is complete and sound, and the dead tags are gone. But a few lines in the plan would give people wrong figures, and one requested breakdown is wrongly called impossible. All are quick to fix.
  - Record the hose type on builder opens when the link carries it, and correct the plan where it says this cannot be done. (15 minutes)
  - Tell the product manager to count quote requests from the builder by number of events, not by number of people. (3 minutes)
  - Extend the notes on doubled page views and downloads to cover October and the first day of November, and say how to treat March. (5 minutes)

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **29 minutes**
  - Rewrite both notes on the Events tab: halve page views April to October and downloads June to October, and halve only the days from March 10 and November 1. (6 minutes)
  - On the Reporting Needs tab, tell the product manager to use event count for builder quote requests, keeping total users only for people who open the builder or finish an assembly. (3 minutes)
  - Make the builder-open tag in the import file send the hose type from the page address, then correct the plan's notes, parameters and test steps, saying plain links show none. (20 minutes)
- **37 minutes** (counts)
  - Rewrite both notes on the Events tab to halve page views and downloads through November 1, and for March halve only page views from the 10th onward. (8 minutes)
  - In the product manager's row on Reporting Needs, keep total users for opens and finishes, but tell him to read event count for builder quote requests. (4 minutes)
  - Make the builder-open tag in the import file send the hose type from the page address, then correct the plan's notes, parameters and test steps, noting plain links lack it. (25 minutes)
- **39 minutes**
  - In the page view and download notes on the Events tab, extend the halving through October, and say to halve March page views from the 10th onward only. (10 minutes)
  - In the hose builder row of the Reporting Needs tab, tell the product manager to use event count for quote requests, keeping total users for people opening and finishing. (4 minutes)
  - Make the builder-open tag in the import file send the hose type from the page address, then correct the plan's notes, parameters and test steps, noting plain links show none. (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The notes on doubled page views and downloads say to halve the counts only through September. Both stay doubled until the November 2 launch, so October needs halving too. March, doubled from the 10th, gets no instruction. November would look like a false drop. *(reasoning or advice)*
2. For quote requests coming out of the hose builder, the plan tells the product manager to read total users. That counts a person who sends several requests once. The number of requests is the event count, so his figure would be too low. *(reasoning or advice)*
3. The plan says builder opens cannot be split by hose type. The product page's builder link carries the hose type in its address, so opens from such links could be split. Only opens from plain links, such as the header menu, lack it. *(fact or figure)*

The verdict: The import file is complete and sound: quote, phone, document and ad tracking are rebuilt correctly, dead tags are gone and both double counts are fixed. The plan's reading advice has gaps, chiefly leaving October's doubled counts uncorrected.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The container file is complete and clean: every new event, phone number and document link is handled, dead tags are gone, and ad conversions carry over. | The container is complete and importable, removes the dead tags, fixes both double counts, and keeps the ad conversions firing on the new quote form. | The full container looks ready to import, with correct triggers, lookups and conversion tags for the new site, and both double-counting causes found and fixed. |
| What holds it back | Notes on reading the numbers slip: October is left out of the halving advice, and builder quote requests are read as people rather than requests. | It wrongly says builder opens cannot be split by hose type, and its reporting notes would leave October doubled and undercount builder quotes. | Some reporting notes mislead: October and March are left out of the halving advice, and builder quote requests are read as people, not requests. |
| Why this grade | The import file should work at launch, both double-counting causes are found and fixed, and the test and settings steps are clear. The mistakes sit in reporting notes that take minutes to correct. | Both files can be used as delivered: tracking works on the new site, test steps are specific, and settings changes are dated. The confirmed mistakes sit in reporting notes and one partial breakdown, and are quickly corrected. | The tracking file handles the new phone formats, document links, quote form and ad conversions correctly, and the plan gives clear tests and dated settings. The errors sit in reading notes and can be fixed in minutes. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The import file is sound and covers nearly everything asked. But one requested breakdown, builder opens by hose type, is wrongly called impossible, and the advice on past counts skips October, which would make November look like a collapse.
  - Make the builder-open tag record the hose type carried in the product page link, and correct the plan and message, which tell Homer this cannot be done. (25 minutes)
  - Add October to the months whose page views and downloads must be halved, in the two plan notes and the message, since double counting runs until launch. (5 minutes)
- **30 minutes** (counts). The import file is complete and sound, and nearly every need is covered. But Homer is wrongly told a breakdown he asked for is impossible, and the advice on past months leaves out October.
  - Record the hose type from the product page link when the hose builder opens, and correct the plan and message, which say this cannot be done. (25 minutes)
  - Tell Monique that October's page views and downloads must be halved too, correcting the message and two notes in the plan. (5 minutes)
- **30 minutes**. The import file is complete, and the double counting is fixed. But one requested breakdown, builder opens by hose type, is wrongly called impossible, and the advice on correcting past months leaves out October.
  - Record the hose type from the product page's builder link when the builder opens, and correct the plan and Homer's note, which say this cannot be done. (25 minutes)
  - Add October to the months whose page views and downloads must be halved, in the plan's two notes and the message. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message and plan say to halve past page views and downloads only through September. Double counting continues until the November 2 launch, so October must be halved too. Otherwise November will look like a false drop of about 50%. *(reasoning or advice)*
2. The work says hose builder opens cannot be split by hose type. The product page's "Build an Assembly" link carries the hose type in its web address, so those opens could be split. The tag does not capture it, and Homer is not told. *(missing)*

The verdict: The import file and plan are thorough: quote, phone, download and ad tracking are correctly rebuilt, and both double counts are fixed. But the advice on past months leaves out October, and it wrongly says builder opens can never be split by hose type.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | The import file is complete and correctly rebuilt: right triggers, branch lookups and document types, dead tags gone, ad conversions kept, both double counts fixed. | The import file is complete and clean: every new event, phone number and document link is tracked correctly, and the causes of both double counts are fixed. | The whole container is rebuilt correctly for the new site, with dead tags gone, both double counts fixed and ad conversions kept running. |
| What holds it back | It says hose builder opens cannot be split by hose type, though product page links carry it, and it leaves October out of the halving advice. | It wrongly says builder opens cannot be split by hose type, though the product page link carries the type, so Homer loses that breakdown. | It wrongly says builder opens cannot be split by hose type, and leaves October out of the advice to halve past counts. |
| Why this grade | Both files can be used as delivered, and the launch-day steps and test instructions are clear and specific. The two confirmed mistakes affect one report breakdown and one month's comparison, not the tracking itself. | Both files can be used as delivered, ad conversions carry on through launch, and the settings steps are dated and clear. The missed hose type split and the omitted October correction are real but small and easily fixed. | Both files can be used as they are, with exact tests for Omar and clear, timed settings changes for Monique. The October slip and the missed hose-type split are real but small and easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Container JSON parses. Every {{variable}} reference, trigger ID and folder ID resolves, with no duplicate IDs or names and nothing left unused.
- Compared with the Oct 13 export: UA, Hotjar, chat, the 30-second timer and the Lamplight page\_view tag are gone. Google Ads and LinkedIn IDs and labels are unchanged.
- Ran the document trigger and the file-name and product-line patterns against every /docs/ link on the three saved pages: all matched with correct values.
- Phone lookup checked against the Branches tab and all seven tel: links: all correct. Branch codes also correct.
- Data layer variable names and custom event names checked against Omar's notes: all match. No contact.\* data is sent.
- Recalculated traffic from the CSV: Apr-Sep page views halve to about 27,095 a month and Jun-Sep downloads to about 675. Both match the message.
- Dates checked: Oct 30, 2026 is a Friday and Nov 2 is a Monday. The seven new custom dimensions match the new parameters.
- Error field list checked against the name attributes on the quote form: all 14 are right.
- Checked coverage of all eight Reporting Needs: all covered except builder opens by hose type.
- Workbook tabs, frozen panes and existing rows are preserved. Viewed the page images for three tabs (Reporting Needs, Events, GA4 Settings) and found no unreadable content.

Inspector 2:

- Import JSON structure: valid, full container, no duplicate IDs or names, no unresolved {{variable}} references, and only valid trigger links.
- Dead items: UA, Hotjar, chat, the Lamplight page\_view tag and their triggers, variables and folder are all gone. The Google Ads and LinkedIn tags are kept with unchanged IDs and labels.
- Data layer events: all 8 events in Omar's notes have an exact-match trigger and the right variable paths. No contact.\* field is sent anywhere.
- Document links on the 3 staging pages, run through the trigger and lookup regexes: every one matches, with the right type, product line and file name, and ?v= stripped.
- Phone and branch lookups against the Branches tab and staging links: all 7 numbers and 6 branch codes are correct, including the new Baytown number, Freeport and After Hours.
- Expected monthly levels: April to September page views halved average 27,095, and June to September downloads halved average 675. Both match the message.
- Tracking plan against container: tag names, trigger names, parameters and the 7 new custom dimensions agree. The original tabs and 'Set to now' values are intact.
- error\_field list against the saved quote form: all 14 field names are present.
- Advice on comparing with past months: it leaves out October, which is also double-counted.
- Claim that builder opens carry no hose type: contradicted by the builder link on the saved product page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Quote tracking: generate\_lead must move from the /thank-you-quote/ page trigger to a Custom Event trigger on quoteSuccess. The Google Ads quote conversion and the LinkedIn quote conversion use the same old trigger (ID 21), so both must move too. generate\_lead carries branch, product\_line, customer\_type and quote\_source, read from quote.\* with dot notation.
   - The work **agrees**
2. Doubled page views: the tag 'LDM - GA4 Pageview - All Pages' (added 3/10/26) sends a second page\_view on top of the Google Tag, which already has send\_page\_view true. Page views per session go from 2.89 in February to 5.73 in April. Fix: delete that tag.
   - The work **agrees**
3. Doubled file downloads: the GTM PDF tag (added 6/2/26) runs alongside GA4 enhanced measurement File downloads, which is On. Counts go from 657 in May to 1,354 in June. Need 4 requires document type and product line, so keep the GTM tag and set the enhanced measurement setting to Off.
   - The work **agrees**
4. Document trigger: every new link ends in ?v=N, so 'Click URL ends with .pdf' matches none of them. The trigger must match /docs/ links with a query string and include the .xlsx RFQ template. Document type (spec, sds, catalog, forms) and product line come from the folder path; catalogs and forms have no product line.
   - The work **agrees**
5. Phone lookup: none of the 5 old keys match the new tel:+1 format. The new table needs 7 rows: +17135550142 Houston, +12815550117 Pasadena, +12815550163 Baytown (new number), +19795550108 Freeport, +14095550135 Beaumont, +18005550199 Toll-Free, +17135550186 After Hours.
   - The work **agrees**
6. Branch on quotes: a second lookup turns quote.branch\_code into the same names used by phone\_click: HOU Houston, PAS Pasadena, BAY Baytown, FRE Freeport, BMT Beaumont, ANY No Preference.
   - The work **agrees**
7. Removed: four UA tags, the Hotjar tag, the chat\_open tag and the duplicate page\_view tag, with their leftover triggers and variables (GA Settings, quote\_type, chat\_agent, quote button, Hotjar pages, 30-second timer). Kept: Google Tag, Conversion Linker, both Google Ads conversions, both LinkedIn tags, phone\_click and email\_click. No contact.\* value is sent anywhere.
   - The work **agrees**
8. New events cover quote form start, step and error; builder open, complete and send to quote; search with results\_count; and credit application clicks to apply.tradelinecredit.com. GA4 settings: site search either adds kw or is turned Off if GTM sends view\_search\_results (not both), form interactions Off is sensible, chat\_open is no longer a key event, chat\_agent is archived, and each new reporting parameter is registered as an event-scoped custom dimension.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
