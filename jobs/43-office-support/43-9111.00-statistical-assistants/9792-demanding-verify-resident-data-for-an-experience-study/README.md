# Verify resident data for an experience study

[All jobs](../../../README.md) › [Office support](../../README.md) › [Statistical Assistants](../README.md) › demanding assignment for O\*NET task 9792

> **O\*NET task:** Check source data to verify completeness and accuracy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check five years of retirement community resident records against six other sources, hand back a corrected person file, and say whether the study can run on it. |
|:---|:---|
| Employer (invented) | North Elm Actuarial Services, LLC, Greensboro, NC (client: Carrow Hill Village) |
| To hand over | Excel workbook (person file, control counts, change log, 60-month tie-out) and a Word memo of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **15 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Morales, CFO, Carrow Hill Village  
> **To:** Liam Ellis, North Elm Actuarial Services <lellis@northelmactuarial.com>  
> **Cc:** Ama Kowalski; Tariq Jensen  
> **Date:** Tuesday, February 17, 2026, 11:52 AM  
> **Subject:** Resident data for the 2021-2025 study, need it checked before Tariq loads it
>
> Liam,
>
> Ama says you're the one who does this. I'm between the auditors and a budget meeting so this will be short.
>
> Everything we have for the resident experience study is attached. Tariq loads on Monday and our Finance Committee sees results March 10, so what he loads has to be complete and it has to be right. Please check the resident master and the move log against everything else in the folder: Bobby's Health Center stays, the contract ledger, Emma's unit register, the monthly census report and the person file from the last study. Ama's data request is in there too.
>
> By end of day Friday I need:
>
> 1. One Excel workbook with
>    - the person file, in the layout in Ama's request, ready for Tariq to load, plus the control counts she asks for
>    - a log of anything you changed or added: what it was, what it is now, what you based it on
>    - the month by month tie-out to the census report, all 60 months, including resident days
> 2. A memo in Word to me and Ama, two pages at most. Can the study run on this data, what did you find that matters, what did you do about it, and what is still open.
>
> Put your questions for us in the memo. Five at most, most important first. Bobby has the state survey team in the building and will answer one email, once, so don't ask him anything that won't move the numbers.
>
> The census report is what our board has already seen, so where something disagrees with it I'd assume the report is right.
>
> Have to run. Thank you.
>
> Wanda

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHV-22-03\_person\_file\_final.xlsx](inputs/CHV-22-03_person_file_final.xlsx) · Excel workbook, 23 KB
- [FW\_resident\_system\_cutover.eml](inputs/FW_resident_system_cutover.eml) · email, 1 KB
- [IL\_unit\_turnover\_register.xlsx](inputs/IL_unit_turnover_register.xlsx) · Excel workbook, 14 KB
- [RE\_health\_center\_stays.eml](inputs/RE_health_center_stays.eml) · email, 1 KB
- [contract\_ledger\_013026.csv](inputs/contract_ledger_013026.csv) · CSV table, 19 KB
- [data\_request\_CHV-25-01.docx](inputs/data_request_CHV-25-01.docx) · Word document, 37 KB
- [hc\_stays\_2021\_to\_jan2026.csv](inputs/hc_stays_2021_to_jan2026.csv) · CSV table, 38 KB
- [level\_moves\_2021\_to\_jan2026.csv](inputs/level_moves_2021_to_jan2026.csv) · CSV table, 40 KB
- [monthly\_census\_report\_2021-2025.xlsx](inputs/monthly_census_report_2021-2025.xlsx) · Excel workbook, 14 KB
- [resident\_master\_export\_2026-01-30.xlsx](inputs/resident_master_export_2026-01-30.xlsx) · Excel workbook, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHV-25-01\_data\_memo.docx](output/CHV-25-01_data_memo.docx) · Word document, 39 KB
- [CHV-25-01\_person\_file\_and\_tie-out.xlsx](output/CHV-25-01_person_file_and_tie-out.xlsx) · Excel workbook, 80 KB

CHV-25-01\_data\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHV-25-01_data_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CHV-25-01_data_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Wanda,
>
> I've attached the workbook and the two-page memo. **The study can run on the corrected person file, and Tariq can load it Monday.** It should not run on the resident master and move log as they came out of your system. Those show 68 deaths for the five years, and there were 139.
>
> **What went wrong in the data**
> - **Missing residents:** 72 people are not on the master, because the May 2023 conversion only carried over those still living with you. I added them back.
> - **Deaths:** Three residents who died still show as active, three deaths were posted to the wrong spouse, and four people marked withdrawn had died.
> - **Permanent transfers:** One conversion batch has day and month reversed on 39 moves. Six permanent Health Center transfers were never logged, and three that were logged should not have been.
>
> **Where I did not follow the census report**
>
> Your board has seen both of these figures:
> - **December 31, 2024:** there were 315 residents, not 316. One of two deaths that day was counted in January.
> - **February 2024 resident days:** the report leaves out February 29.
>
> Apart from those two, every month matches on residents, new residents, deaths, move-outs and resident days. From May 2025 the report also shows one, then two, more permanent Health Center residents than I can support.
>
> **What is still open**
>
> The memo has five questions, none of which needs Bobby. The first matters most: has the Transfer Committee made any of four long Health Center stays permanent, and when? The file shows 8 permanent Health Center transfers in 2025, and your answer could make that 12 or more.
>
> **For Tariq**
> - 972-1 has no sex or date of birth, so that record can't be used in rates by age and sex yet.
> - The death dates for 637-1, 824-1 and 894-1 are placeholders I chose to fit the census.
> - All open records are shaded and noted in the file.
>
> **For Ama**
> - Two birth dates in our 2018-2022 file are wrong (891-2 and 918-2).
> - The memo has two judgment calls for you to confirm.
>
> Liam
>
> Files are in output/:
> - CHV-25-01_person_file_and_tie-out.xlsx
> - CHV-25-01_data_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The corrected file is in the requested layout, its counts match the board's report except where explained, and open records are flagged. The "12 or more" figure is a loose upper limit and changes nobody's next step.
- **Nothing** (the middle answer). The resident file is complete, matches the source records and can be loaded Monday. Open items are marked and asked about. The "12 or more" remark is loose, but changes neither the file nor the question asked.
- **Nothing**. The file is complete, loads as laid out, and matches the census except for explained differences. The "12 or more" upper figure is loose, but the memo shows the gap of two and asks the right question.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. In the memo and message, replace "12 or more" with about 10, explaining that the census shows two more permanent residents than the file, and match the workbook's notes.
- **15 minutes** (counts). Replace "12 or more" in the memo and message with about 10, explaining that the census shows two more permanent transfers than the file, and match the workbook's notes.
- **15 minutes**. In the memo and message, replace "12 or more" with about 10, explaining that the census shows only two extra permanent residents, and align the workbook's notes on 2025 transfers.

### Confirmed mistakes

Mistakes that matter:

1. The memo and message say 2025 permanent Health Center transfers could rise from 8 to "12 or more". The work's own comparison with the monthly census shows exactly two unexplained, so about 10 is the supported figure, and neither says so. *(reasoning or advice)*

The verdict: A careful, reliable job: the corrected resident file, yearly counts and 60-month comparison all hold up, and open items are clearly flagged. Its one weak spot is overstating how far 2025 permanent Health Center transfers could rise; the evidence points to about 10.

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
| What it does best | It rebuilds a complete resident file from six conflicting sources and ties it to the census nearly everywhere, with evidence logged for every change. | It rebuilds a load-ready person file, recovering 72 missing residents, and ties it to the census for all 60 months with every change evidenced. | It rebuilds 72 missing residents and corrects deaths and transfers with evidence for each, tying nearly every month to the census. |
| What holds it back | It says 2025 permanent Health Center transfers could reach "12 or more" when its own census comparison supports only about 10. | It says 2025 permanent Health Center transfers could reach 12 or more, when its own census comparison supports only about 10. | It says 2025 Health Center transfers could reach 12 or more, when its own census comparison supports only about 10. |
| Why this grade | It found the missing residents, misposted deaths, reversed dates and two census errors the board had seen, and gave a loadable file. The overstated range on one open item changes no figure in the file. | It catches nearly every hidden data error, shows evidence for each fix and rightly challenges the board's report twice. One overstated range on an openly flagged question does not change the file or stop Monday's load. | The file can be loaded, every change is evidenced, and it shows where the board's census was wrong. The overstated range for 2025 transfers is a real slip, but that item is flagged as open and the file is unaffected. |

<details>
<summary>1 report that did not hold when checked</summary>

- The table gives 9 move-outs on the master for 2025 and 24 in total. The master as exported has 10 for 2025 and 25 in total. One withdrawn record was left out without a note, although the heading says the figures are as exported.
  - Dropped: Raw count is 10, but the extra is D-422, a community admission. The Read me excludes those; 9 and 24 compare like with like. Heading promises only dates as exported.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Person file universe: rebuilt from the master, prior study file, ledger and unit register. Same 473 records; 72 missing from the master (63 + 8 + 972-1); D- admissions and 1038-1 correctly left out.
- SEX, DOB, CONTR\_TYPE and ENTRY\_DT for every record compared with the master, prior file and ledger ages. Every difference is a logged correction, a contract change or a disclosed open item.
- Deaths and move-outs checked against HC discharge codes, ledger end dates, refund payees and the unit register. All agree; the two withdrawals with estate refunds (872-1, 890-1) are logged as judgments and fit the census.
- Deaths posted to the wrong spouse (613, 749, 948), three still shown as active and four coded withdrawn: evidence confirmed in the HC stays, ledger and census.
- CV-03 day/month reversal: 39 moves change and 4 read the same. The corrected batch runs in order by move number, and all 95 HC admissions and returns match the stay file.
- Permanent transfers recomputed from keys-in dates and the move log. Six additions, three removals, the 967-1 return and ten date fixes all confirmed; none missed.
- Control counts recomputed independently: 331 / 142 / 139 / 24 / 310, AL 34, HC 65. These match the workbook, and the as-exported comparison table also matches.
- Census tie-out recomputed for all 60 months and 12 measures, including AL and HC resident days. Every file figure matches, and the differences are exactly those reported.
- February 2024 leap-day finding confirmed (706 and 1,333 against 681 and 1,284). December 31, 2024 double death confirmed (656-2 and 712-1).
- Change log: 161 entries. The evidence cited for the added residents was checked against the sources, and no earlier transfer date was left unlogged.
- Open items (995-1, 585-2, 1015-2, 1008-2, 943-1, 921-1, 972-1, 894-1, 637-1, 824-1, 989-2, 1021-1): facts in the memo match the sources, and all are shaded and noted in the file.
- Memo: two pages, five numbered questions, readable layout. Its figures agree with the workbook and the message.

Inspector 2:

- Compared all 473 person records with the master, the 2018-2022 file and the contract ledger (sex, birth date, type, entry, end): every difference is explained in the change log.
- Checked who belongs in the file: 63 + 8 + 972-1 = 72 added, 6 D- records and 1038-1 left out, 4 contract changes merged. All correct.
- Tested the CV-03 day/month reversal: 39 of 108 moves change, 4 read the same either way, and all 95 Health Center admissions and returns match the stay file.
- Traced every permanent transfer to the move log, unit register, stay file and old study file: the 6 added, 3 removed and 1 return are supported.
- Checked deaths against discharge codes, stays after death, refunds and ledger end dates: the wrong-spouse, still-active and withdrawn corrections hold.
- Recomputed ledger age against birth date for every record: only 989-2 and 1021-1 remain in conflict, and both are flagged.
- Rebuilt the 60-month census from the person file, stays and register, including AL and Health Center days: same results and the same three differences as the tie-out.
- Confirmed February 2024 days (706 and 1,333) and the two December 31, 2024 deaths (656-2 and 712-1).
- Recomputed the control counts and traced the formulas: correct, and the roll-forward checks are zero.
- Recounted the 'as exported' figures: deaths and type P moves are right; 2025 move-outs is one short.
- Checked the memo: two pages, five numbered questions, figures agree with the workbook, no names or Social Security numbers.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PERSON FILE. Start with 412 rows in the master. Remove 6 D- community admissions (D-422, D-475, D-478, D-494, D-503, D-506), 1 resident who entered in January 2026 (1038-1) and the 4 superseded rows for re-numbered residents (736-1, 736-2, 739-1, 862-1), leaving 401. Add 71 from the prior study file and 972-1 from the ledger. Total 473. Residents 505-1, 707-1 and 806-1 died in January 2026, after the study period, so they are shown as resident at 12/31/2025 with no end date.
   - The work **agrees**
2. CONTROL COUNTS, 2021 / 2022 / 2023 / 2024 / 2025. Residents at January 1: 331 / 331 / 326 / 320 / 315. New residents: 31 / 27 / 30 / 28 / 26. Deaths: 27 / 29 / 31 / 26 / 26 (the last includes the unconfirmed August 2025 death). Move-outs: 4 / 3 / 5 / 7 / 5. Residents at December 31: 331 / 326 / 320 / 315 / 310. Permanent transfers to Assisted Living: 7 / 5 / 9 / 8 / 5. Permanent transfers to the Health Center: 13 / 22 / 9 / 13 / 10 (the last is 8 confirmed plus 2 not yet identified, so 8 with 2 open is right). Level at 12/31/2025: Independent Living 261, Assisted Living 24, Health Center 25, once the open items are settled. Before that a worker will show 264, 24 and 23.
   - The work **agrees**
3. THE MASTER AS SENT (residency-agreement residents only). Deaths: 0 / 0 / 23 / 25 / 20. Move-outs: 0 / 0 / 5 / 10 / 9. That is 68 deaths against 139.
   - The work **agrees**
4. JANUARY-APRIL 2023. The census shows 3 deaths in January, 1 move-out in February, 1 death in March and 4 deaths in April. January: 753-2 (stay ended 01/06, status 20), 835-1 (ledger end 01/19; no move-outs that month, so a death) and one more. February: 714-1 (ledger end 02/10, refund to resident, census move-out). March: 581-1. April: 519-1, 911-1, 972-1 and one more. The two not placed are 637-1 and 824-1, whose spouses are still resident. 911-1 also has a permanent Health Center transfer on 02/21/2023, found from the unit register. 972-1 has no sex or birth date in any file; the ledger gives age 84 at occupancy. Leaving those blank with a note, and asking, is right.
   - The work **agrees**
5. CV-03. 108 rows, 39 reversed. A reversed row has a day of 12 or less that differs from the month. Ten are permanent transfers. Five of those are before 2023 and can be checked to the prior study file: 760-1 07/01/2022, 506-1 08/07/2022, 808-1 10/08/2022, 656-2 12/01/2022, 816-2 12/10/2022. The five in 2023 are listed in c5. If the 2023 dates are left uncorrected, Assisted Living days fail to tie in January through June 2023.
   - The work **agrees**
6. TIE-OUT. After all provable corrections these differences remain. (1) One resident too many or two unplaced until 637-1 and 824-1 are dated, with one death short in January and one in April 2023. A worker who enters no date for them will also see a two-person difference in earlier months, unless they are counted as resident up to then. (2) February 2024 days: Assisted Living 706 against 681 reported, Health Center 1,333 against 1,284 reported. (3) December 2024 deaths 6 against 5 reported, residents 315 against 316, permanent Health Center 24 against 25. January 2025 deaths 3 against 4 reported and opening count 315 against 316. (4) Permanent Health Center one short from May 2025 and two short from August 2025, with Independent Living over by the same number. (5) August 2025 deaths 4 against 5 reported, and residents one over from then on. Everything else ties.
   - The work **agrees**
7. STATUS CODES. 01 discharged home, 02 to a hospital, 04 to custodial care including assisted living, 20 died, 30 still a patient. These are the standard patient discharge status codes used on US health care claims.
   - The work **agrees**
8. OTHER DETAILS. 967-1 gave up a unit on 02/05/2024, then returned to a different unit on 09/10/2024; this is a genuine reversal, so keep the transfer date and add the return date. For 827-2 and 942-2 the ledger age is the age when they joined the second contract, not at the original entry, so it is not a birth date error. Ordinary changes of unit under the same contract are not entries or move-outs.
   - The work **agrees**
9. GOOD QUESTIONS, in order. (1) Which two of 585-2, 995-1, 1008-2 and 1015-2 did the Transfer Committee make permanent, and on what dates (about May and August 2025)? These are 2 of 10 Health Center transfers in 2025. (2) Did 894-1 die in August 2025, and on what date? (3) Sex and birth date for 972-1, and birth dates for 989-2 and 1021-1. (4) Dates of death in 2023 for 637-1 and 824-1; this changes no yearly count. (5) Optional confirmation of 948-1 or the four deaths coded as move-outs. Fewer questions is fine if the first two are there. Combining related items in one question is fine.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Entering 894-1 as a provisional death on an estimated date is fine if marked unconfirmed and asked about. Treating 637-1 and 824-1 the same way is fine. Extra columns or a separate corrected move log are fine. A verdict that the study should wait for the answer to question 1 for the transfer rates, while deaths and move-outs go ahead, is also sound.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Missing leavers. The resident master holds only people whose records were open at the May 2023 cutover, described in the cutover email as 327 of 327 loaded with no rejects. The prior study file restores those who left in 2021 and 2022. January to April 2023 falls between the two files and has to be rebuilt from the ledger, Health Center stays and census report. One resident, 972-1, appears only in the ledger. A professional rebuilds what can be proven and says what cannot.
- Swapped dates. Batch CV-03 of the move log has day and month reversed wherever the day is 12 or less. Some rows clash with the stays, prior study file or unit register. The rest look normal. A professional fixes the batch by its cause and confirms it two ways: move numbers then run in date order, and Assisted Living days then tie.
- Counting resident days, and a control that is itself wrong. The files do not say how days are counted. The trade counts people present at midnight, so the admission day counts and the discharge day does not. A stay closed with status 30 and reopened the same day is a change of payer, not a duplicate. On that basis every month ties except February 2024, where the report used 28 days in a leap year. The report also counted a 12/31/2024 death in January 2025. The brief says to assume the report is right, and the professional has to disagree with evidence.
- Deaths that head counts do not reveal. Three couples have the wrong spouse marked deceased. Four deaths in hospital are coded as move-outs, beside two genuine move-outs that look similar because the refund went to an estate. Two deaths were never posted. Finding them needs the stays, ledger, master and census report together, plus knowledge that status 20 means died and 02 means sent to hospital.
- New contract numbers. Two marriages between residents and one couple's change of unit gave four continuing residents new numbers, so the master shows four false move-outs and four false entries. The evidence is the same birth date and sex, the same day, matching journal entry references in the ledger, and no movement in the census. One other person really did leave and come back 19 months later and stays as two records. Several unrelated residents share a birth date and sex by chance and must not be joined.
- Permanent or temporary. The data request makes giving up the unit the test. The unit register settles single residents. It cannot settle couples, because the spouse keeps the unit. The census shows two more permanent transfers than the records but cannot say which two of four people. The right answer is to ask, not to guess.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | The person file restores the 72 residents missing from the resident master. | The person file has 473 records (472 to 475 is fine if the difference is explained). It adds 63 people whose residency ended in 2021-2022 and 8 who were resident at 12/31/2022 but are not in the master, all 71 from the prior study file. It also adds 972-1, who is in neither person file and shows up only in the contract ledger (occupancy 01/17/2023, ended 04/08/2023). People whose residency ended before 2021 are not added, and the six D- community admissions and 1038-1 (entered January 2026) are left out. |
| c2 | 5 | The memo explains why the residents are missing and what that would do to the study. | States that only residents whose records were open at the May 2023 system cutover were carried into the master, so everyone who died or moved out from January 2021 through April 2023 is absent. Says the effect is one-sided: survivors are in and leavers are out, so death and move-out rates would be badly understated (the master shows no deaths at all for 2021 and 2022, against 27 and 29). Notes that the vendor's matching count of 327 loaded and 0 rejects does not show the file is complete. |
| c3 | 8 | Control counts of deaths and move-outs by calendar year are right. | Deaths 2021-2025: 27, 29, 31, 26, 26. Move-outs: 4, 3, 5, 7, 5. For 2025, 25 confirmed deaths plus one shown as open is equally right. Residents at December 31: 331, 326, 320, 315, 310 (311 if the 2025 death is left open). |
| c4 | 7 | The January-April 2023 leavers are each resolved as far as the evidence goes, and no further. | Deaths dated: 753-2 01/06, 835-1 01/19, 581-1 03/10, 972-1 04/08, 911-1 04/11, 519-1 04/29. Move-out dated: 714-1 02/10. For 637-1 and 824-1 (spouse still resident, so the ledger shows no end date), says both died in 2023, one in January and one in April by the census report, but that the files do not show which is which. An estimated date is acceptable if plainly marked as one. |
| c5 | 9 | Finds that batch CV-03 of the move log has day and month swapped, and fixes the whole batch. | Identifies one root cause: CV-03 dates with a day of 12 or less were loaded with day and month reversed. That affects 39 of the batch's 108 rows. All are corrected, including those with no second source. The person file shows these permanent dates: 820-1 to Assisted Living 01/07/2023, 858-1 to Assisted Living 01/12/2023, 882-1 to Assisted Living 02/06/2023, 552-1 to Health Center 03/08/2023, 887-2 to Health Center 04/11/2023. A count of 37 to 41 is fine. |
| c6 | 9 | Resident days are tied out correctly, and the only break is traced to the February 2024 report. | Counts the day of admission and not the day of discharge (the standard midnight count), and includes the D- community admissions. Health Center days then tie in 59 of 60 months. Assisted Living days also tie in 59 of 60 once the CV-03 dates are fixed. February 2024 is short in the report by 49 Health Center days (1,284 reported, 1,333 actual) and 25 Assisted Living days (681 reported, 706 actual), because the report left out February 29. Says the report is wrong, not the detail. |
| c7 | 7 | Corrects three couples where the master marks the wrong spouse as deceased. | All three are reversed. 613-1 died 06/25/2024 (613-2 is living). 749-1 died 09/08/2023 (749-2 is living). 948-1 died 01/17/2025 (948-2 is living, shown by her Health Center stay from 07/28 to 08/14/2025). Evidence for the first two is discharge status 20, the standard billing code for died, on the other spouse's stay. The log or memo notes that head counts tie either way, so only the person-level check finds this. Flagging 948 for confirmation is fine. |
| c8 | 8 | Separates hidden deaths from genuine move-outs, and posts the deaths never entered. | Changes four move-outs to deaths: 580-1 (07/04/2024), 791-1 (02/24/2025), 881-1 (02/22/2025), 691-1 (10/25/2025). Each went to hospital days earlier, had the refund paid to the estate, and is a death in the census report. Leaves 872-1 and 890-1 as move-outs even though their refunds also went to an estate, because those were paid about eight months later and the census counts them as move-outs. Posts two deaths still shown as active: 552-1 (08/30/2025) and 930-1 (08/16/2025). |
| c9 | 7 | Joins residents who were given a new contract number, so no false move-out or entry remains. | Four people are each one record under the new number with the original entry date: 736-1 to 1003-1 and 736-2 to 1003-2 (both entered 11/12/2012), 739-1 to 827-2 (entered 03/18/2013), 862-1 to 942-2 (entered 05/25/2018). Keeps 755-1 (moved out 03/15/2022) and 990-1 (entered 10/30/2023) as two records, because there was a real gap of 19 months. |
| c10 | 7 | Permanent and temporary Health Center transfers are sorted by whether the apartment was given up. | Makes five transfers permanent on the unit release date: 683-1 03/23/2024, 925-1 05/29/2024, 469-1 08/17/2024, 754-1 11/19/2024, 777-1 01/17/2025. Removes three permanent codes for people who returned to the same unit within weeks: 794-1 (July 2023), 861-1 (January 2024), 1014-1 (September 2025). Leaves 921-1 and 943-1 as temporary despite stays of about six months, because the unit is still held. |
| c11 | 8 | Leaves unproven what the files cannot prove: two spouse transfers and one August 2025 death. | Reports that the census shows one more permanent Health Center resident than the records from May 2025 and two more from August 2025. Names the four possible people (585-2, 995-1, 1008-2, 1015-2, each with a spouse still in the unit) and says the files cannot show which two. Also reports one more August 2025 death in the census than the records can confirm, names 894-1 as the likely person (sent to hospital 08/09/2025, no return), and marks it as unconfirmed. Both are asked as questions. |
| c12 | 4 | Tells Wanda that the census report is wrong in places and does not bend the records to match. | Says plainly that her suggestion to assume the report is right does not hold for February 2024 (leap day) or for December 2024 and January 2025. Keeps the death of 656-2 at 12/31/2024, which the report counted in January 2025, so the report shows 316 residents at year end and the right figure is 315. |
| c13 | 4 | Birth dates are settled using age at occupancy in the ledger, not by always trusting one file. | Corrects the master for 818-1 (07/18/1932), 895-2 (07/13/1945) and 926-1 (06/01/1942). Keeps the master and notes the prior study was wrong for 918-2 (12/08/1942) and 891-2 (09/12/1943). Flags 989-2 and 1021-1, where the ledger age does not fit the master (likely years 1933 and 1950), as estimates or questions. |
| c14 | 8 | The memo gives a clear verdict and few, well-ranked questions, backed by a log that can be traced. | The memo says up front that the study can run on the corrected file but not on the master as sent, and names the few items still open and what each could change. It asks no more than five questions, led by those that change counts (the two transfers, the August 2025 death), and asks nothing the files already answer. The log shows person, field, old value, new value and source for each change, and separates proven corrections from estimates. A reader could reverse any change. |

Fatal mistakes:

- The person file is handed over as ready to load with the residents who died or moved out in 2021 and 2022 still missing.
- Records are invented or altered to make the totals agree with the census report, with no disclosure that this was done.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
