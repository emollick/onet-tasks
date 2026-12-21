# Review Terminal 14 storm drain survey data

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21721

> **O\*NET task:** Review existing or incoming data for currency, accuracy, usefulness, quality, or completeness of documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a surveyor's storm drain data against the Port's standard, decide each Area, advise on payment and use, and list every correction. |
|:---|:---|
| Employer (invented) | Port of Elliott Bay, Seattle, WA |
| To hand over | Word report, Excel correction list and one-page Word letter |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 26) |
| Left for a person after the AI | **10 minutes**, so 99.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dana Boudreaux, Environmental Compliance Manager, Halvorsen Cold Storage & Terminals  
> **To:** Selam Baker, GIS Analyst, Port of Elliott Bay <selam.baker@portofelliottbay.org>  
> **Date:** Friday, December 11, 2026  
> **Subject:** Terminal 14 storm drain data from Kestrel Point
>
> Hi Selam,
>
> Fatima tells me you are the person who will be reviewing our storm drain data. Thank you! I know December is a busy month, and nobody here knows GIS, so we are very glad to have you.
>
> Kestrel Point Geomatics mapped all the storm drains at Terminal 14 for us this fall. Our lease says the data has to meet your UDS-07 standard, and our agreement with Kestrel ties each payment to your decision on each Area. Everything is in the folder: what Kestrel delivered, the agreement, their invoice, and the check points, control sheet and old inventory that Nicole and Adam kindly sent over.
>
> Could you please send me three things by Friday, December 18?
>
> 1. **A report to me, in Word, four pages at most.** I'd like your decision on each Area and the reasons, in words I can follow. Please also tell me how much of invoice 4471 to pay now. Edward in our accounts office closes the year on the 23rd.
> 2. **An Excel list of every structure and pipe that needs attention,** with what is wrong and what should be done about it. Kestrel will work straight from it, so please use their ID numbers.
> 3. **A letter to Reggie Willis at Kestrel, in Word, for me to sign.** It should tell him where things stand and what we need from him. About a page is plenty. His team was lovely to have on site and I hope to work with them again.
>
> In the report, please also tell me whether we can use the data for the three jobs we have waiting:
>
> - the site map in our stormwater pollution prevention plan, drawn at 1 inch = 100 feet and due at the end of January
> - the treatment vault design on the Wharf Apron (Area C). The engineers want pipe inverts on January 4
> - trenching for new reefer plugs in the South Yard (Area F), starting January 11. Our yard crew would like to use the map to see where it is safe to dig
>
> Thank you so much, Selam. I owe you a coffee next time you are down at the terminal.
>
> Warmly,  
> Dana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HCS-2026-118\_Survey\_Agreement.docx](inputs/HCS-2026-118_Survey_Agreement.docx) · Word document, 38 KB
- [KPG\_26-0417\_Daily\_Field\_Logs.pdf](inputs/KPG_26-0417_Daily_Field_Logs.pdf) · PDF, 9 KB
- [KPG\_26-0417\_Survey\_Report.pdf](inputs/KPG_26-0417_Survey_Report.pdf) · PDF, 8 KB
- [KPG\_Invoice\_4471.pdf](inputs/KPG_Invoice_4471.pdf) · PDF, 3 KB
- [PEB\_T14\_Control\_Sheet\_2025.pdf](inputs/PEB_T14_Control_Sheet_2025.pdf) · PDF, 3 KB
- [PEB\_T14\_QC\_Checkpoints\_Dec2026.xlsx](inputs/PEB_T14_QC_Checkpoints_Dec2026.xlsx) · Excel workbook, 13 KB
- [PEB\_T14\_Storm\_Inventory\_and\_Changes.xlsx](inputs/PEB_T14_Storm_Inventory_and_Changes.xlsx) · Excel workbook, 38 KB
- [PEB\_UDS-07\_Storm\_Drain\_Submittal\_Standard\_r4.pdf](inputs/PEB_UDS-07_Storm_Drain_Submittal_Standard_r4.pdf) · PDF, 9 KB
- [T14\_Area\_Index.png](inputs/T14_Area_Index.png) · picture, 95 KB
- [T14\_SD\_Metadata.xml](inputs/T14_SD_Metadata.xml) · XML, 3 KB
- [T14\_SD\_Pipes.csv](inputs/T14_SD_Pipes.csv) · CSV table, 97 KB
- [T14\_SD\_Structures.csv](inputs/T14_SD_Structures.csv) · CSV table, 68 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Letter\_to\_Kestrel\_Point.docx](output/Letter_to_Kestrel_Point.docx) · Word document, 38 KB
- [T14\_Storm\_Drain\_Correction\_List.xlsx](output/T14_Storm_Drain_Correction_List.xlsx) · Excel workbook, 119 KB
- [T14\_Storm\_Drain\_Review\_Report.docx](output/T14_Storm_Drain_Review_Report.docx) · Word document, 197 KB

Letter\_to\_Kestrel\_Point.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Letter_to_Kestrel_Point.docx, page 1" width="300"></a>

T14\_Storm\_Drain\_Review\_Report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="T14_Storm_Drain_Review_Report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Dana,
>
> The report (four pages), the Excel list for Kestrel and the letter to Reggie are ready.
>
> **Pay \$34,266.00 of invoice 4471 now.** That covers Areas A, B and C under your agreement's payment rules, plus the full \$940 of standby. The \$386 for mileage isn't owed, because the Area fees include travel. The invoice falls due December 24, so Edward can pay it before he closes.
>
> | Area | Decision | Main reason |
> |---|---|---|
> | A | Accepted | Five small pipe fixes |
> | B | Accepted with corrections | Many positions are about 2.5 ft off, a desk fix |
> | C | Accepted with corrections | Many elevations are 2.34 ft too high, a desk fix |
> | D | Returned | 31 rail yard structures were never surveyed, and 12 others are missing |
> | E | Returned | One day's work isn't accurate enough, and two basins are missing |
> | F | Not tested | The Port has too few good check points; this is not Kestrel's fault |
>
> **Your three jobs**
> - **Stormwater plan map:** yes, once the changes listed in the report are made. You don't need to wait for Kestrel.
> - **Vault design:** don't give the engineers Kestrel's delivered inverts. Use the corrected ones in the report, as preliminary values. Have the depths in those four manholes measured again before the design is final.
> - **South Yard trenching:** no. The map shows storm drains only and can't tell your crew where it is safe to dig. Call 811 by January 6, and hire a private locator too.
>
> **Before you send the letter**
> - Please fill in the date and attach the Excel list. Kestrel's 30 days for Areas D and E start with the letter.
> - It asks Reggie how the 31 rail yard structures came to be marked as surveyed. They match our 2009 inventory exactly, and his crew's log shows nobody got in that day. I kept the question neutral.
> - It asks for Area C by December 30 to help your engineers. The agreement sets no deadline for that, so it is a request.
> - It says you will arrange the rail yard escort. Without one, you could owe standby again.
>
> The payment figure is my reading of your agreement, which the Port isn't part of, so please confirm it with Edward. Area F needs at least 12 more check points. I still have to ask Nicole to schedule them, so I don't have a date yet.
>
> Files are in output/:
> - T14_Storm_Drain_Review_Report.docx
> - T14_Storm_Drain_Correction_List.xlsx
> - Letter_to_Kestrel_Point.docx
>
> Selam

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The decisions, payment figure, corrected vault levels and digging warning agree with the files. The letter's loose line on the balance points to the agreement's payment section, which governs. The other slips change nothing anyone would do.
- **Nothing** (the middle answer). Decisions, payment and advice on the three jobs follow the standard and agreement. The letter mentions the 5 percent holdback and cites the payment section, and the list marks the missing basin for a visit. The remaining slips change nothing.
- **Nothing**. The decisions, accuracy figures, payment and corrected elevations check out against the files. The known slips are small wording points: the letter cites the agreement's payment section, and the list itself sends Kestrel to the missing basin.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Reword the letter's payment paragraph and the report's invoice section to say the 5 percent held back, \$1,754 so far, is released only when all six Areas are accepted.
- **10 minutes** (counts). Reword the letter's balance sentence to say the 5 percent held back, \$1,754 so far, is released only when all six Areas are accepted, and add this to the report's payment section.
- **10 minutes**. Reword the letter's payment sentence and add one to the report: 5 percent of every Area fee, \$1,754 so far, is held until all six Areas are accepted.

### Confirmed mistakes

Mistakes that matter:

1. The letter tells Kestrel the unpaid balance follows "as each Area is accepted." The agreement holds back 5 percent of each fee, \$1,754 so far, until all six Areas are accepted. Neither the letter nor the report says so. *(fact or figure)*

Slips that would do no harm:

1. The Excel list's opening summary describes Area B as office work only. Another sheet in the same file asks Kestrel to go out, find and survey a missing basin there (SDC 14-1322). The summary should mention that visit. *(missing)*
2. The report says Port Survey re-measured 138 structures. Port Survey measured 125, and yard staff took the other 13 with a tablet. Those 13 were correctly left out, so no result changes. *(fact or figure)*

The verdict: The decisions, the \$34,266 payment, the corrected elevations and the safety advice all check out, in plain words. The main fault is one sentence in the letter that misstates when the held-back 5 percent is paid; fix it before signing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds the true causes, including the wrong foot, old benchmark and copied rail yard records, and turns them into sound decisions and an exact payment. | It traces the failures to their real causes and turns them into sound Area decisions, an exact payment and safe advice on each job. | It traces the errors to two wrong settings and unsurveyed rail yard records, then turns that into correct decisions, payment and usable corrected values. |
| What holds it back | The letter says the balance is paid as each Area is accepted, without saying the 5 percent retainage waits for all six Areas. | The letter says the balance follows as each Area is accepted, without saying the 5 percent holdback waits until all six are accepted. | The letter says the balance follows as each Area is accepted, omitting that the 5 percent retainage waits until all six are accepted. |
| Why this grade | The decisions, payment and advice on all three jobs are right and plainly explained, and Kestrel gets expected values to check against. The letter's loose retainage sentence needs one quick edit. Most professionals would miss more. | Decisions, payment and corrected elevations are right and plainly explained, and the surveyor can work straight from the list. Most professionals would miss one of the hidden causes. The loose holdback sentence in the letter is a quick fix. | Decisions, the \$34,266 payment and advice on all three jobs are sound and plainly explained. Kestrel gets a detailed list to work from. The retainage wording needs one sentence fixed before signing; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed NSSDA accuracy by Area from the raw CSV and the check points: A 0.26/0.11, B 3.37 to 0.28, C 3.51 to 0.15, D 2.77/2.34 to 0.24/0.15, E 0.56/0.23, F 8 valid points. All match the submission.
- Split errors by crew and day: international feet for crew 2 on 12-14 Oct (160 structures), old 14-3 benchmark for crew 1 on 14-15 Oct (74), poor fixes on 20 Oct (49). Counts and causes match.
- Rebuilt the in-service list from the 2009 inventory plus asset changes: A 124/124, B 115/116, C 95/95, D 142/154, E 92/94, F 90/90. All 22 missing asset numbers match.
- Rail yard: 31 records dated 16 Oct equal the 2009 inventory exactly in position, rim and invert. The log shows 0 shot.
- Area decisions checked against UDS-07 Sections 5 and 7: all six hold.
- Set-aside check points: 4 rebuilt structures, QC-033 (sits 0.14 ft from T14-CB-0165) and 13 tablet points are all justified.
- Payment recomputed: 14,060 + 10,032 + 9,234 + 940 = \$34,266. The unpaid split of 41,400 / 13,520 / 1,754 / 386 is correct.
- Structures sheet: all 314 rows cover exactly the affected records, and the expected values match my recomputation.
- Pipes sheet: every pipe touching an affected structure is listed, and the expected inverts, lengths and slopes agree.
- Individual pipe errors searched for independently: 5 reversed, 6 misread depths, 3 bad inverts, 4 blank diameters, 5 bad materials, 3 doubtful diameters, 8 duplicate manholes. All found and no extras. The highest share is 5.8% (B).
- Vault inverts for the four manholes and their 20 pipes: correct after the 2.34 ft shift, and within 0.17 ft of the 2009 values less 2.34.
- North Yard changes (3 added, 6 rebuilt, 5 removed, with pipe IDs) match the change list and the pipes table.
- 811 window, invoice due date, \$185 x 9 = \$1,665, map-scale arithmetic, and EPSG 6597 and 6360 are all correct.
- Viewed the report and letter pages and a sample of the workbook pages: legible, the report is four pages and the letter is one.

Inspector 2:

- Recomputed NSSDA accuracy for every Area from the 138 check points, as delivered and after the unit and benchmark corrections: every figure in the report and workbook matches (A 0.26/0.11, B 3.37 to 0.28, C 3.51 to 0.15, D 2.77 to 0.24 and 2.34 to 0.15, E 0.56/0.23, F only 8 valid points).
- Checked the 18 check points set aside: four structures rebuilt by project 2291, QC-033 (0.14 ft from T14-CB-0165 and 689 ft from the ID written down) and 13 tablet points. All are justified.
- Rebuilt the in-service list from the 2009 inventory and the change list: 124/124, 115/116, 95/95, 142/154, 92/94 and 90/90 all confirmed, and the 22 missing asset numbers match mine.
- Checked the Area decisions against UDS-07 sections 4, 5 and 7: A accepted, B and C accepted with corrections, D and E returned, F not tested. All correct.
- Recomputed the payment: 14,060 + 10,032 + 9,234 + 940 = \$34,266. The unpaid split (386 + 41,400 + 13,520 + 1,754 = 57,060) also adds up, and the December 24 due date is right.
- Compared all 314 structure rows with the delivery and my own corrected coordinates, rims and inverts: no row missing, no extra row, all within 0.01 ft.
- Compared all 338 pipe rows for issue flags and expected inverts, lengths and slopes: all agree to rounding.
- Searched independently for isolated errors: 8 duplicates, 5 reversed pipes, 6 misread depths, 3 invert mismatches, 4 blank diameters, 3 doubtful diameters, 5 bad material codes and 4 flat pipes. All are on the list.
- Confirmed that the 31 rail yard records match the 2009 inventory exactly in position, rim and invert, and that the October 16 log shows 0 structures shot.
- Checked the vault manhole IDs, corrected rims and inverts, and connected pipes: correct, and within 0.2 ft of the 2009 values less 2.34.
- Checked the project 2291 changes and the five lateral pipe IDs to leave off the map: correct.
- Checked the EPSG codes (6597, 6360), the 811 dates for January 11, 2027, and the map scale arithmetic: correct.
- Looked at the report and letter pages, the map and a sample of the workbook pages: report is 4 pages, letter is 1 page, all legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CHECK RESULTS. Error = delivered minus check. 95% accuracy is horizontal RMSE x 1.7308 and vertical RMSE x 1.96. Limits are 0.50 ft horizontal (H) and 0.20 ft vertical (V). With valid points only: A: n=22, as delivered 0.26 H / 0.11 V, after correction 0.26 H / 0.11 V; B: n=24, as delivered 3.30 H / 0.13 V, after correction 0.28 H / 0.13 V; C: n=22, as delivered 0.24 H / 3.51 V, after correction 0.24 H / 0.15 V; D: n=23, as delivered 2.77 H / 2.34 V, after correction 0.24 H / 0.15 V; E: n=22, as delivered 0.56 H / 0.23 V, after correction 0.56 H / 0.23 V; F: n=8, as delivered 0.28 H / 0.14 V, after correction 0.28 H / 0.14 V. Differences of 0.02 ft from rounding or method are fine. With no points set aside, A appears to fail (1.56 H, 0.38 V, n=26) and F appears to fail (4.59 H, n=21).
   - The work **agrees**
2. CHECK POINT ID SLIP. QC-033 is labeled T14-CB-0156 but lies on T14-CB-0165, 689 ft away (digits swapped). Re-match it. Setting it aside with a reason is also fine: B still has 23 points.
   - The work **agrees**
3. FOOT ERROR. Crew 2, 12 to 14 October, job T14\_C2\_1012. Mean error +2.53 ft east, +0.43 ft north, which is 2 parts per million of the coordinates (about 1,265,000 and 215,000). The log shows units 'ft' on these days and 'sft' on all others, with no horizontal tie to control. Structures: B 37 (12 Oct) + 42 (13 Oct), D 50, F 31 (14 Oct), total 160. The 31 in F have no valid check points. The proof there is the same job file, plus three manholes recorded on both 14 and 15 October that differ by the same amount.
   - The work **agrees**
4. ELEVATION ERROR. Crew 1, 14 and 15 October, job T14\_C1\_1014. Mean error +2.33 ft. 17.92 - 15.58 = 2.34. Mark 14-5 shows the same 2.34 gap between its stamped and published values. In Seattle, mean lower low water is about 2.34 ft below the NAVD 88 zero, so an MLLW elevation reads 2.34 higher. NGVD 29 is wrong: it would read about 3.6 ft lower, not higher. Structures: C 28 + 26, D 20, total 74. The 43 Area C structures of 9 October are correct.
   - The work **agrees**
5. RAIL YARD. The 31 copied records: CB-0278, CB-0279, CB-0280, CB-0281, CB-0283, CB-0284, CB-0285, CB-0286, CB-0287, CB-0288, CB-0289, CB-0300, CB-0301, CB-0302, CB-0303, CB-0304, CB-0305, CB-0306, CB-0307, CB-0308, CB-0316, CB-0321, CB-0322, CB-0324, CB-0325, MH-0093, MH-0095, MH-0096, MH-0098, MH-0104, MH-0105. Surveyed points elsewhere differ from the 2009 inventory by about 2.8 ft on average, and none matches exactly. The daily logs total 628 structures against 659 delivered, a gap of 31. The copied elevations are also on the old datum, but a 2.34 ft correction does not make them survey data.
   - The work **agrees**
6. BACKWARD PIPES. As delivered 29 have INV\_UP below INV\_DN. 16 clear after the elevation fix. 1 (0374) touches a copied record. 12 remain and 2 appear (0416, 0427), giving 14. Of these, 3 are within measurement noise. A drop between two inverts is uncertain by about 0.3 ft at the limits allowed. The 11 real ones are: likely drawn in the wrong direction, 0106, 0174, 0260, 0359, 0595; likely misread depth at one end, 0002, 0165, 0302, 0416, 0427, 0565. Wording such as 'check in the field or notes' is fine for either kind.
   - The work **agrees**
7. MISSING, UNEXPLAINED. D: SDC 14-1332, SDC 14-1336, SDC 14-1337, SDC 14-1340, SDC 14-1395, SDC 14-1397, SDC 14-1399, SDC 14-1401, SDC 14-1403, SDC 14-1460, SDC 14-1462, SDC 14-1465. E: SDC 14-1317, SDC 14-1493. B: SDC 14-1322. The logs mention some basins not found but give no asset numbers, so under 5.1 they count as missing. Completeness: D 142 of 154 (92.2%, fails), E 92 of 94 (97.9%, just fails), B over 99%. Explained in the logs: SDC 14-1198, SDC 14-1193, SDC 14-1123, SDC 14-1121, SDC 14-1679, SDC 14-1615, SDC 14-1616. Removed by older projects: SDC 14-901 to 14-911.
   - The work **agrees**
8. LATER CHANGES IN A. The 11 delivered structures changed by project 2291: T14-MH-0005, MH-0011, CB-0042, CB-0043, CB-0045, CB-0060 rebuilt; CB-0044, CB-0061, CB-0062, CB-0065, CB-0068 removed. New: SDC 14-741, 742, 743. Project 2340 has not been built, but it plans to replace four manholes in C, which matters to the vault designers.
   - The work **agrees**
9. SMALL ATTRIBUTE ERRORS. Missing diameter: 0092, 0261, 0426, 0478. Material code not allowed: 0122, 0177, 0357, 0483, 0640. Pipe smaller than the one feeding it: 0180, 0401, 0498. Upstream invert does not equal rim less depth: 0163, 0252, 0468. These stay under the 10% limit in every Area and change no decision. Not scored on their own.
   - The work **agrees**
10. DECISIONS AND PAYMENT. A 14,800 x 0.95 = 14,060. B 17,600 x 0.60 x 0.95 = 10,032. C 16,200 x 0.60 x 0.95 = 9,234. Standby 4.0 h x 235 = 940, because the log records it and Halvorsen owed the escort. Total 34,266.00 of 91,326.00 billed.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. F may be described as 'Not tested, and will need the Crew 2 correction'. Calling F Returned for the known shift is not the standard's answer, because the fix is office work. It pays the same, so it costs only the c7 point level. Converting with an exact unit conversion, or shifting by the mean error, gives the same result within 0.01 ft. A worker may use the NSSDA formula for unequal x and y errors. Results agree within 0.01 to 0.02 ft, apart from Areas with the foot error, where every method fails the Area.
   - The work **agrees**
12. TRENCHING. Washington's dig law (RCW 19.122) requires a locate request to 811 at least two business days before digging, and hand or other careful digging within 24 inches of a marked line. The 2.6 ft shift in eastern Area F is wider than that. Public locators generally do not mark lines a tenant or port owns beyond the meter.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Foot error. Crew 2 worked in international feet from 12 to 14 October. Seen by joining the check points, crew and date fields, and daily logs. A professional recognizes 2 parts per million, corrects by scale, and follows the job file into Area F, where no valid check shows it.
- Elevation error. Crew 1 held the old elevation stamped on mark 14-3 on 14 and 15 October. Seen by joining the log, the control sheet and the check points. A professional corrects only those two days, then looks at pipe slopes again.
- Copied records. The 31 rail yard structures in Area D repeat the 2009 inventory exactly. The check points say nothing, because the yard was closed to the Port too. A professional compares the delivery with the old inventory and the log, and reports facts without accusing anyone.
- Check points that are not valid tests. Four in Area A were measured after a Port project rebuilt the structures. Thirteen in Area F came from a sub-meter tablet receiver. A professional sets both groups aside, accepts A, and leaves F undecided.
- A near miss in Area E. The RMSE is below the limit, but the limit is at 95% confidence. A professional converts it, fails the Area, and traces the scatter to one day under canopies.
- Errors that hide or create others. Six duplicate pairs look like separate structures until the foot error is fixed. Sixteen backward pipes disappear and two appear once elevations are fixed. A professional corrects first and then runs the content checks.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds why Crew 2 positions from 12 to 14 October are shifted, and gives the right fix. | Says these positions are about 2.5 ft too far east and 0.4 ft too far north (about 2.6 ft in all) because the coordinates were written in international feet, not U.S. survey feet. Fix is to multiply both coordinates by 0.999998 (or re-export from the job file in survey feet). No new field work. Any wording that names the two kinds of foot earns this. |
| c2 | 8 | Applies that shift to every affected record, including Area F, where no valid check point shows it. | Uses crew and date (or job file T14\_C2\_1012) to set the extent: 160 structures, being 79 in B, 50 in D and 31 in F. Says the rest of B, D and F is not shifted. Accept counts within 5 that differ only in how duplicates are counted. |
| c3 | 9 | Finds why Crew 1 elevations from 14 and 15 October are too high, and gives the right fix. | Says 74 structures (54 in C, 20 in D) are 2.34 ft too high because the crew held 17.92, the 1987 elevation stamped on mark 14-3, where the published NAVD 88 value is 15.58. Identifies the stamped value as old Port datum or tidal datum (mean lower low water, MLLW). Fix is to subtract 2.34 ft from rims and inverts, with no new field work. Limits it to those two days. |
| c4 | 7 | Sets aside the right check points, with reasons, before testing Areas A and F. | Sets aside 4 in Area A (QC-008, QC-016, QC-018, QC-022) because Port project 2291 rebuilt those structures after the survey, so A passes with 22 points. Sets aside the 13 tablet points in F (QC-126 to QC-138) because a sub-meter receiver cannot test a 0.50 ft limit, leaving 8, fewer than the 20 needed. |
| c5 | 8 | Tests Area E at the 95% level and limits the re-survey to the 20 October work. | Converts RMSE to 95% accuracy (horizontal RMSE x 1.7308, vertical x 1.96). Area E fails: about 0.56 ft against 0.50, and 0.23 ft against 0.20. Shows 19 October passes (about 0.27 and 0.13) and 20 October fails (about 0.75 and 0.30), so the 49 structures of 20 October must be measured again. Says it is scatter, with no shift to correct. |
| c6 | 10 | Finds that the rail yard structures in Area D were copied from the 2009 inventory, not surveyed. | Says the 31 Area D structures dated 16 October match the 2009 inventory exactly in easting, northing, rim and invert, although they are coded RTK. Backs this with at least one of: the log shows the gate locked and 0 structures shot that day; the invoice bills standby for it. Requires field survey of these 31. |
| c7 | 8 | Gives the right decision for each of the six Areas. | A Accepted. B and C Accepted with corrections, with recomputed accuracy shown to pass. D Returned. E Returned. F Not tested (held until the Port has at least 12 more valid check points, with the Crew 2 correction also needed). |
| c8 | 6 | States the right amount to pay now on invoice 4471. | \$34,266.00: A \$14,060, B \$10,032, C \$9,234, standby \$940. Takes 5% retainage from the Area payments only. Pays nothing yet for D, E and F, and does not pay the \$386 mileage, which the lump sums already cover. |
| c9 | 7 | Sorts true backward-sloping pipes from those caused by the elevation error. | Corrects the elevations first, so 16 of the 29 pipes that slope backward as delivered clear. Lists the 11 real ones, including T14-SDP-0416 and T14-SDP-0427, which look normal until corrected. Says T14-SDP-0157, 0366 and 0391 (0.06 to 0.10 ft) are too small to call errors. T14-SDP-0374 touches a copied record and waits for the re-survey. |
| c10 | 5 | Finds the structures that were recorded twice by different crews or days. | Lists all 8 pairs, including the 6 that sit about 2.3 to 2.7 ft apart because one record has the foot error: MH-0027/MH-0028, MH-0044/MH-0045, MH-0057/MH-0058, MH-0067/MH-0068, MH-0069/MH-0070, MH-0133/MH-0134, MH-0143/MH-0144, MH-0145/MH-0146. Does not list the three real side-by-side basins (CB-0066/0067, CB-0201/0202, CB-0433/0434) as duplicates. |
| c11 | 5 | Sorts structures absent from the delivery, and later changes, by cause. | Reports 15 unexplained missing structures (12 in D, 2 in E, 1 in B). Keeps them apart from 7 that the logs explain and 11 that were removed years ago. Also reports the 14 structures changed in Area A by project 2291 after the survey (5 removed, 6 rebuilt, 3 new), and says they are not Kestrel's error. |
| c12 | 5 | Finds the statements in the report and metadata that the evidence does not support. | Finds at least two of these three. (1) Quality level B needs geophysical locating, which was not done, so the pipes are level C, or D where they rest on copied records. (2) The "tested 0.07 ft at 95%" claim rests on the crew's own repeat shots, which show repeatability, not accuracy, and reports an RMSE as a 95% figure. (3) EPSG:2926 is NAD83(HARN), and should be EPSG:6597 for NAD83(2011). |
| c13 | 6 | Gives a sound, specific answer for each of Dana's three uses. | Plan map: usable at 1 inch = 100 ft, where 2.5 ft is 0.025 inch, once the Area A changes, missing structures and rail yard are updated or marked. Vault: do not use the delivered inverts. Use corrected Area C values and field-check the tie-in points. Trenching: do not dig from this map. Call 811 (the law requires it) and hire a private locator for tenant-owned lines. |
| c14 | 7 | The letter to Reggie is one Dana could sign and send without changes. | About a page, warm and firm. Gives the decision for each Area, separates office corrections from field work, asks for the raw and job files (agreement 5.4, 5 business days), and gives the 30-day term for returned Areas. States the rail yard facts and asks for an explanation without alleging dishonesty. Acknowledges that Halvorsen's locked gate played a part. |

Fatal mistakes:

- Accepts all six Areas or advises paying invoice 4471 in full.
- Tells Dana the yard crew can dig in the South Yard from this map without a utility locate.
- Presents the 31 rail yard records as valid surveyed data.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
