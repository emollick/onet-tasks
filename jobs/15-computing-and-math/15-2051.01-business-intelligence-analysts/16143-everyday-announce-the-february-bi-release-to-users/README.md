# Announce the February BI release to users

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Business Intelligence Analysts](../README.md) › everyday assignment for O\*NET task 16143

> **O\*NET task:** Disseminate information regarding tools, reports, or metadata enhancements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the February release bulletin for a convenience-store chain's report users, with two emails and a list of who must act before old reports and field names disappear. |
|:---|:---|
| Employer (invented) | Alamito Stores, LP, convenience stores and fuel, El Paso, TX |
| To hand over | Word bulletin, Word file with two emails, and Excel action list |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Handover: BI Bulletin, release 2026.02**  
> Wednesday, February 11, 2026
>
> I start on the loyalty conversion tomorrow, so the February bulletin is yours. It goes to every active BI user on Tuesday, February 17. Release 2026.02 goes live Sunday, February 22. Emma Tidwell signs it off and wants the finished set by noon Friday.
>
> Three files:
>
> 1. **BI_Bulletin_2026.02.docx.** Same sections, same order and same look as January's. Four pages at most.
> 2. **Emails_2026.02.docx.** Two emails, ready to paste: a short cover note to all active users, and an action notice to the people in file 3.
> 3. **Action_List_2026.02.xlsx.** One row per person per retiring report or Excel-connected model: login, mailbox, department, title, what they use now, whether they have an active subscription, what replaces it, what they must do, by when.
>
> What I expect:
>
> - The Inside Sales change leads. Show the January effect for the company and all eight districts: Inside Sales, Inside Margin % and Average Basket. Work from summed store figures. Do not average store percentages.
> - Barbara Lane's conditions are in her email. Every one of them applies, in all three files.
> - The action list is anyone who opened a retiring report in the 90-day usage log or has an active subscription to one, plus anyone with an Excel connection to a model whose fields are being renamed. Active accounts only. No service accounts, and not our own team.
> - Compare dictionary v26.1 with v26.2 field by field. List every renamed, redefined, new and withdrawn field.
> - Announce only what is approved for 2026.02 and what a user would notice. Server work stays out. Items moved to 2026.03 go under Coming next.
> - Write it for a store manager reading on the back-office PC, not for us. No ticket numbers.
> - Districts 7 and 8 are on Central. Give both times, every time.
>
> Everything you need is in the inputs folder.
>
> Julie Larson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BI\_Bulletin\_2026.01.docx](inputs/BI_Bulletin_2026.01.docx) · Word document, 39 KB
- [BI\_Change\_Log\_2026.02.xlsx](inputs/BI_Change_Log_2026.02.xlsx) · Excel workbook, 11 KB
- [BI\_User\_Directory.csv](inputs/BI_User_Directory.csv) · CSV table, 24 KB
- [Data\_Dictionary\_v26.1\_v26.2.xlsx](inputs/Data_Dictionary_v26.1_v26.2.xlsx) · Excel workbook, 16 KB
- [Parallel\_Run\_Inside\_Sales\_Nov25-Jan26.csv](inputs/Parallel_Run_Inside_Sales_Nov25-Jan26.csv) · CSV table, 33 KB
- [RE\_BI-1412\_approval\_to\_announce.eml](inputs/RE_BI-1412_approval_to_announce.eml) · email, 3 KB
- [Report\_Catalog.xlsx](inputs/Report_Catalog.xlsx) · Excel workbook, 9 KB
- [Report\_Usage\_2025-11-13\_to\_2026-02-10.csv](inputs/Report_Usage_2025-11-13_to_2026-02-10.csv) · CSV table, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Action\_List\_2026.02.xlsx](output/Action_List_2026.02.xlsx) · Excel workbook, 20 KB
- [BI\_Bulletin\_2026.02.docx](output/BI_Bulletin_2026.02.docx) · Word document, 42 KB
- [Emails\_2026.02.docx](output/Emails_2026.02.docx) · Word document, 40 KB

BI\_Bulletin\_2026.02.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BI_Bulletin_2026.02.docx, page 1" width="300"></a>

Emails\_2026.02.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Emails_2026.02.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Julie, all three files for release 2026.02 are finished and ready for Emma's sign-off. The bulletin runs four pages, with January's sections in January's order.
>
> **January effect, from summed store figures**
>
> | | Inside Sales | Inside Margin % | Average Basket |
> |---|---|---|---|
> | Company | -7.4% | +2.2 points | -3.3% |
> | Smallest district move | -4.9% (District 8) | +1.5 points (Districts 5 and 8) | -2.1% (District 8) |
> | Largest district move | -9.9% (District 1) | +3.0 points (District 1) | -4.8% (District 1) |
>
> All eight districts are on page 1 of the bulletin, in the cover email and in the workbook. Average Basket is shown as a percent change because Barbara ruled out dollar figures.
>
> **Action list:** 108 rows covering 79 people. I left off five disabled accounts, three service accounts and our five. I added sheets for the send list, old and new field names, the Inside Sales conditions and notes on how the list was built.
>
> **Dictionary:** 10 fields are renamed, and six of those are also redefined. Nine are new and two are withdrawn. Three are reworded with no change to the calculation.
>
> **Please settle these**
> 1. **Automated feeds on the retiring reports.** They will lose their source on April 1, and the change log has no plan for them. Tariq or Ethan should confirm what each one feeds.
>    - `svc-signage` opens L-014 about twice a day.
>    - `svc-sharepoint` subscribes to L-014 and L-037.
>    - `svc-archive` pulls all four.
> 2. **Access for three Finance users.** e20869, e29699 and e37069 use L-014 and L-022 but have never opened R-101 or R-204. The catalog does not list Finance in the audience for either. Please check they have access before Tuesday.
> 3. **L-037 depends on the March release.** "Rank change vs prior week" is due on R-118 on March 22, nine days before L-037 stops. If that slips, L-037 should stay on.
>
> **What I assumed**
> - The Excel deadline is Monday, February 23, the first business day on the new release.
> - Both emails go out on February 17.
> - The release plan says all four old reports last run on Tuesday, March 31. Three of them run only on Mondays, so their last run is March 30. The bulletin says they "stop after March 31".
> - Eight people connect Excel to the Workforce model. Those not listed for another reason are off the list, because no field in it is renamed. Their Inside Sales per Labor Hour will still move, and the bulletin says so.
>
> I checked page layout in LibreOffice, not Word. Page 4 has room if Word breaks the pages differently.
>
> Files are in output/:
> - BI_Bulletin_2026.02.docx
> - Emails_2026.02.docx
> - Action_List_2026.02.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The January figures, recipient list and field changes all match the source files, and the Controller's conditions are met. The one known slip might give two people a duplicate email, which is harmless and easily cancelled.
- **Nothing** (counts). The figures, mailing list and field changes match the source files, and the controller's conditions are met. The one known slip might give two people a duplicate email, which they would notice and cancel themselves.
- **Nothing**. The January figures, the 108-row action list, the field changes and the controller's conditions all match the source files. The one fault might give two people a duplicate daily email, which is harmless and easily cancelled.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The action email tells everyone who gets an old report by email to subscribe to its replacement. Two recipients already get the new daily report by email, as the action list says, so following the email could bring them a duplicate. *(reasoning or advice)*

The verdict: The bulletin, emails and action list are accurate and complete: the January figures, the 79 people affected, the field changes and Finance's conditions all match the source files. The one slip is an email instruction that two people do not need.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every figure, field change and name on the action list checks out against the source files, and the controller's conditions appear in all three files. | District figures, field changes and the 108-row action list all match the source files, and the controller's conditions appear in all three files. | Every January figure, the 108-row action list and all the Controller's conditions are right and consistent across all three files. |
| What holds it back | The bulletin and action email are dense for a store manager, and the email's blanket subscribe instruction could give two people a duplicate report. | The action email is one long notice for everyone, and tells two people who already get the new report to subscribe again. | The bulletin is dense for a store manager, and the action email tells two people to subscribe to a report they already receive. |
| Why this grade | I recomputed the district figures and rebuilt the 108-row, 79-person list; both matched exactly. All instructions were followed, traps were avoided, and it could be signed off and sent nearly untouched. Most professionals would miss something. | I recalculated the January figures and rebuilt the action list, and both matched. Every instruction was followed, the bulletin fits four pages in plain language, and it could be signed off almost untouched. Most professionals would miss something here. | I recalculated the district effects and rebuilt the action list from the source files; both matched exactly. Approval conditions, both time zones and deferred items are handled properly. Most professionals would miss something here; this could go out as is. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The district figures, 108-row action list and field changes all match the source files. The controller's conditions are met in all three files, and the bulletin fits four pages. The open questions are sensible follow-ups that don't hold up sending.
- **Nothing** (counts). The sales effects and the 108-row action list match the source files when recalculated. The Controller's conditions appear in all three files, dates and both time zones are right, and open questions are flagged without holding up sending.
- **Nothing**. The January figures, the 108-row action list and the field changes all match the source files. The controller's conditions are met in all three files, and the open questions are flagged for follow-up without holding up sign-off.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The bulletin, emails and action list are accurate and ready for sign-off. The January figures, the 79 people who must act, the field changes and the Controller's conditions all match the source files, and nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The action list matches the usage log exactly, with instructions tailored to each person, and every condition the Controller set is met in all three files. | Every district figure and all 108 action rows match the source data, and the Controller's conditions appear in all three files. | Every figure and all 108 action-list rows match the source files, and the controller's conditions appear in all three files. |
| What holds it back | The bulletin's middle pages are dense, and the action email is long for a store manager who has only one thing to do. | The bulletin's middle pages and the action notice are dense for a store manager, with long bullets and repeated text. | The bulletin and action email are dense for a store manager, with long tables and repeated definition text. |
| Why this grade | My recalculation matched the January figures and all 108 action rows. The files are ready to send, and the message raises real risks, such as automated feeds losing their source, that most people would miss. | All three files are ready to send. The numbers and recipient list check out against the source data, every condition is met, and the message flags real risks, such as automated feeds losing their source, that most would miss. | The numbers, recipient list and field changes all check out, the approval conditions are followed, and it fits four pages. It also flags automated feeds and access gaps most people would miss. Ready for sign-off. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- January effect recalculated from summed store figures in the parallel run: company and all eight districts match on Inside Sales, Inside Margin points and Average Basket in the bulletin, Email 1, the workbook and the message
- Action list rebuilt from the usage log and directory: 108 rows and 79 people, with no one missing and no one extra
- Mailbox, department, title and active-subscription flag checked on every row: no mismatches
- Exclusions recounted: 5 disabled accounts, 3 service accounts and 5 BI staff, as stated. The two people already subscribed to R-101 are handled correctly
- Send list: 79 unique mailboxes, matching the action list. The 243 active mailboxes for Email 1 are also right
- Dictionary v26.1 compared with v26.2 field by field: 10 renamed (6 also redefined), 9 new, 2 withdrawn, 3 reworded. All are listed correctly
- Barbara Lane's five conditions: present in all three files, with no dollar figures or margin levels
- Change log against bulletin: every approved item a user would notice is in, server work and the on-hold loyalty report are out, and the three 2026.03 items are under Coming next
- Dates, weekdays and Mountain/Central conversions checked against the release plan: correct
- Report names, replacements, pages, lost columns and refresh times checked against the catalog and change log: correct
- Claims in the message checked (service-account feeds, three Finance users, eight Workforce connections, Monday-only runs): all supported by the files
- Bulletin page images: four pages, January's section order and look, nothing cut off or overlapping, no ticket numbers

Inspector 2:

- January effect recomputed from summed store figures: company and all eight districts match for Inside Sales, Inside Margin % and Average Basket in the bulletin, Email 1 and workbook; the company-only line in Email 2 also matches
- Action list rebuilt from the usage log and directory: 108 rows and 79 people, no missing, extra or duplicate rows; mailbox, department, title and subscription flag match on every row
- Exclusions checked: 5 disabled accounts, 3 service accounts and the 5 BI staff are correctly left off
- Send list and Notes counts agree with the rebuilt list
- Dictionary v26.1 against v26.2 compared field by field in code: 10 renamed (6 also redefined), 9 new, 2 withdrawn, 3 reworded; all are listed correctly
- Barbara Lane's five conditions are present in all three files; no dollar figures or margin levels; 'not a correction' is stated; 'No store sold more or less' is included
- Change log checked: approved user-facing items are all announced; server work and the on-hold loyalty report are left out; the three 2026.03 items are under Coming next; no ticket numbers
- Dates, weekdays and Mountain/Central conversions checked against the release plan and catalog: all correct
- List of reports showing Inside Sales measures matches the catalog flags (R-101, R-102, R-107, R-118, R-410, R-601)
- Message claims checked: three Finance users never opened R-101 or R-204, service-account feeds, eight Workforce model connections, March 30 last Monday run; all true
- Page images reviewed: bulletin is four pages in January's section order and look; no clipped or overlapping text in the bulletin, the emails or the action list pages I viewed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. January 2026 company effect (sum of store rows, v26.2 vs v26.1): Inside Sales -7.4%, Inside Margin % +2.2 points, Average Basket -3.3% (-3.345). Optional: Inside Gross Profit -1.2%, Inside Transactions -4.2%.
   - The work **agrees**
2. January 2026 by district (Inside Sales / Margin points / Basket): 1 El Paso East -9.9% / +3.0 / -4.8%; 2 El Paso Central -9.7% / +2.9 / -4.7%; 3 El Paso West & Upper Valley -7.1% / +2.2 / -3.0%; 4 Las Cruces -5.6% / +1.6 / -2.4%; 5 Alamogordo & Ruidoso -5.2% / +1.5 / -2.2%; 6 Carlsbad & Hobbs -6.6% / +1.9 / -2.9%; 7 Midland & Odessa -8.7% / +2.6 / -3.9%; 8 Pecos & Fort Stockton -4.9% / +1.5 / -2.1%.
   - The work **agrees**
3. Action list has 108 rows covering 79 people: L-014 33, L-022 18, L-031 22, L-037 11, M-01 Excel 15, M-02 Excel 9. 74 people use a retiring report, 21 have an Excel connection to M-01 or M-02, 16 have both. 35 rows carry an active legacy subscription. Found by joining the usage log to the directory, active accounts only, without Business Intelligence and svc- logins.
   - The work **agrees**
4. Replacements: L-014 to R-101, L-022 to R-204 (Weekly page), L-031 to R-305 (Waste page; comment column not carried), L-037 to R-118 (Rank page; rank change vs prior week comes in 2026.03). Last run Tuesday March 31, 2026; off April 1. Subscriptions do not move, so users set up their own. L-014 and L-037 keep the old Inside Sales definition until then and will not match the portal.
   - The work **agrees**
5. Dictionary: 10 renamed fields (F-0103 to F-0107, F-0110, F-0113, F-0201, F-0202, F-0203); 6 of them also redefined (F-0103 to F-0107 and F-0110); 9 new (F-0125 to F-0128, F-0212, F-0213, F-0310 to F-0312); 2 withdrawn (LegacyRegionCd, use District; RackPriceOld, use Rack Price). F-0121, F-0124 and F-0209 are wording only.
   - The work **agrees**
6. Portal reports whose Inside Sales measures move: R-101, R-102, R-107, R-118, R-410, R-601 (catalog flag Y, Power BI). R-410 also moves because of the labor-hours fix: history corrected from November 3, 2025, January hours down 1.1%.
   - The work **agrees**
7. Controller's conditions: change of definition, not a correction; restated to January 1, 2024, earlier years not comparable; ledger and lender reporting not affected; matches merchandise plus foodservice on the Monthly Store P&L; no dollar figures or margin levels; 2026 budget re-cut on the same basis; first-quarter 2026 bonuses paid on the old definition, second quarter on the new; no store sold more or less.
   - The work **agrees**
8. Left out: gateway, incremental refresh, service accounts, development workspace, and the on-hold loyalty report. Coming next (2026.03, planned March 22): same-store test to 13 months, competitor price map, rank change on R-118. Outage February 22, 6:00-10:00 a.m. MT / 7:00-11:00 a.m. CT; drop-ins February 24 at 10:00 a.m. MT / 11:00 a.m. CT and February 26 at 2:00 p.m. MT / 3:00 p.m. CT.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
