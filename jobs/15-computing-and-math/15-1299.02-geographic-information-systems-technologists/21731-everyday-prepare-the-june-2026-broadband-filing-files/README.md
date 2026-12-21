# Prepare the June 2026 broadband filing files

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21731

> **O\*NET task:** Create, analyze, report, convert, or transfer data, using specialized applications program software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Convert location, service area, exception, billing and plan extracts for one cable system into two load-ready federal broadband filing files and a completed control sheet. |
|:---|:---|
| Employer (invented) | Crosstimber Communications, Inc. (regional cable and fiber operator), Tulsa, OK |
| To hand over | Availability CSV, subscription CSV and completed Excel control sheet |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **1 minute**, so 99.8% of a person's time is saved (three judges: 1 minute, 1 minute, 1 minute) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Begay, Manager, Geospatial Data Services <joan.begay@crosstimbercomm.com>  
> **To:** Lucas Welch, GIS Technician <lucas.welch@crosstimbercomm.com>  
> **Cc:** Guadalupe Gordon, Regulatory Affairs; Rachel Rivera, Outside Plant Engineering  
> **Date:** Thursday, July 9, 2026, 2:40 PM  
> **Subject:** BDC system files for Broken Arrow East, data as of June 30, 2026
>
> Lucas,
>
> Please prepare the Broadband Data Collection files for the Broken Arrow East system (BAE) for the June 30, 2026 filing. All of the extracts are now in, and they are attached with the current work instruction, GDS-WI-27 Rev. 7. Please follow it for the reporting rules, field layouts and file names.
>
> I need three items:
>
> 1. The fixed broadband availability file (.csv)
> 2. The fixed broadband subscription file (.csv)
> 3. The completed control sheet (.xlsx), using the attached form
>
> Guadalupe will merge your two files with the other Oklahoma systems and load them, so they must be ready to load without further editing. She will check her load counts against your control sheet. Rachel will use the sheet when she certifies the filing. The prior filing counts are already entered in part A. Several service areas have been released or retired since December, so please make sure the reasons you give there name the areas concerned.
>
> Please send all three to Guadalupe, with a copy to me, by the close of business on Wednesday, July 15.
>
> Attachments:
>
> - GDS-WI-27_BDC_System_Files_Rev7.docx
> - Fabric_BAE_rel06302026.csv
> - Service_Areas_BAE.zip
> - Serviceability_Exceptions_BAE_2026-07-08.csv
> - Billing_Accounts_BAE_2026-07-08.csv
> - Internet_Plan_Table_2026-07.xlsx
> - BDC_Control_Sheet_BAE_20260630.xlsx
>
> Thank you,
>
> Joan Begay  
> Manager, Geospatial Data Services  
> Crosstimber Communications, Inc.  
> Tulsa, Oklahoma

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BDC\_Control\_Sheet\_BAE\_20260630.xlsx](inputs/BDC_Control_Sheet_BAE_20260630.xlsx) · Excel workbook, 7 KB
- [Billing\_Accounts\_BAE\_2026-07-08.csv](inputs/Billing_Accounts_BAE_2026-07-08.csv) · CSV table, 216 KB
- [Fabric\_BAE\_rel06302026.csv](inputs/Fabric_BAE_rel06302026.csv) · CSV table, 707 KB
- [GDS-WI-27\_BDC\_System\_Files\_Rev7.docx](inputs/GDS-WI-27_BDC_System_Files_Rev7.docx) · Word document, 40 KB
- [Internet\_Plan\_Table\_2026-07.xlsx](inputs/Internet_Plan_Table_2026-07.xlsx) · Excel workbook, 7 KB
- [Service\_Areas\_BAE.zip](inputs/Service_Areas_BAE.zip) · ZIP archive, 6 KB
- [Serviceability\_Exceptions\_BAE\_2026-07-08.csv](inputs/Serviceability_Exceptions_BAE_2026-07-08.csv) · CSV table, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BDC\_20260630\_BAE\_availability.csv](output/BDC_20260630_BAE_availability.csv) · CSV table, 268 KB
- [BDC\_20260630\_BAE\_subscription.csv](output/BDC_20260630_BAE_subscription.csv) · CSV table, 3 KB
- [BDC\_Control\_Sheet\_BAE\_20260630.xlsx](output/BDC_Control_Sheet_BAE_20260630.xlsx) · Excel workbook, 8 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **To:** Guadalupe Gordon  
> **Cc:** Joan Begay, Rachel Rivera  
> **Subject:** BAE system files, data as of June 30, 2026
>
> Guadalupe,
>
> The three Broken Arrow East files are ready. The two CSVs can be loaded without further editing. I recalculated both from the source extracts by a second method, and the results matched.
>
> **Load counts**
>
> | File | Rows, excluding header | Check |
> |---|---|---|
> | Availability | 5,959 | 4,052 on technology 40 and 1,907 on technology 50, covering 5,387 locations |
> | Subscription | 89 | 2,336 subscriptions, of which 2,259 are residential |
>
> **Change from the December filing (Rachel, for your certification)**
>
> | County and technology | Prior | This filing | Change | Reason |
> |---|---|---|---|---|
> | Tulsa, HFC | 1,346 | 1,344 | -0.1% | None required |
> | Tulsa, fiber | 339 | 613 | +80.8% | FS304 released 05/11/2026 |
> | Wagoner, HFC | 2,943 | 2,708 | -8.0% | BA210 retired 03/20/2026, replaced by FS305 |
> | Wagoner, fiber | 658 | 1,294 | +96.7% | FS305 released 01/26/2026 and FS303 released 02/16/2026 |
>
> - **BA210 figure:** The "about 244 records" in the control sheet is the number of serviceable locations inside BA210 on the current Fabric. I did not have the December file by area. If you need the exact number removed, it has to come from that file.
>
> **How I treated some items**
>
> - **Not reported:** FS307, FS308 and FS309 were not released by June 30. FS309 is forecast for July 20 and already has pending orders, so it falls in the next filing.
> - **HFC top speed:** Connect 2 Gig is in the plan table but does not launch until August 3, so it does not set any reported speed.
> - **Exceptions:** 92 were open at June 30, and 54 of those withhold a record. Seven locations with open CX or EZ exceptions are reported because they have an active Internet customer on that technology.
> - **Billing:** 13 accounts had no LOCATION_ID. I matched all 13 to the Fabric by service address.
>
> **Before it is filed:** the "Prepared by" line on the control sheet has Lucas's name, but the date is blank and needs to be filled in.
>
> Lucas Welch  
> GIS Technician
>
> Files are in output/:
> - BDC_20260630_BAE_availability.csv
> - BDC_20260630_BAE_subscription.csv
> - BDC_Control_Sheet_BAE_20260630.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 minute | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt both data files from the source extracts and they matched exactly. The control sheet counts agree and the reasons name the right service areas. Only the preparer's date is blank, which affects nothing.
- **Nothing** (counts). Rebuilding both data files from the source extracts gave identical results, and every count on the control sheet agrees. The reasons name the right service areas. The blank preparation date affects nothing anyone does with the files.
- **Nothing**. Both data files matched, row for row, a rebuild from the source extracts. The control sheet's counts agree, and its reasons name the right service areas. Only the preparer's date is blank, which changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The control sheet's "Prepared by / date" box gives the preparer's name but leaves the date as a blank line. A completed form should carry the date; no figure depends on it. *(missing)*

The verdict: Both data files match an independent rebuild from the source extracts row for row, and every control sheet count and stated reason holds up. The only flaw is that the preparation date on the control sheet was left blank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Both data files matched an independent rebuild from the source extracts on every row, and the control sheet totals agree with them. | Both load files match an independent rebuild from the source extracts row for row, so Guadalupe can load them without editing. | Both data files match an independent rebuild from the source extracts, record for record, so they can be loaded without editing. |
| What holds it back | The preparer's date on the control sheet is left as a blank line, so someone must fill it in before certification. | The preparer's date on the control sheet is left as a blank line, so the form is not quite complete. | The preparation date on the control sheet is left as a blank line for someone to fill in. |
| Why this grade | The rules hide many traps, such as future plans, retired areas and missing location IDs, and this work handles them all. The files load as they are, and the reasons name the right areas with counts. Only a date is missing. | The rules hide many traps: overlapping areas, unreleased plans, post-deadline changes and missing location numbers. Both files handle all of them correctly, the control sheet balances, and its reasons name the right areas. Only a date is missing. | Every record and count checked out, including the tricky rules on overlaps, open exceptions, launch dates and missing location numbers. The reasons name each service area with its count. Most professionals would slip somewhere; only a date is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 minute**. Both data files matched an independent rebuild from the source records, row for row, and can be loaded now. The control sheet's counts and reasons hold up; only its sign-off date is blank.
  - Type the preparation date into the blank on the "Prepared by / date" line of the control sheet before it goes on file. (1 minute)
- **1 minute** (counts). Rebuilding both data files from the source records gave exactly the same rows, so they can be loaded. The control sheet's counts and reasons hold up; only its preparation date is blank, as the message admits.
  - Type the preparation date into the blank left beside Lucas Welch's name on the control sheet, before the filing is certified. (1 minute)
- **1 minute**. Rebuilding both data files from the source extracts gave identical results, and the control sheet's counts and reasons hold up. Only the preparer's date is missing from the form, and the message says so.
  - Fill in the blank date next to Lucas Welch's name on the "Prepared by / date" line of the control sheet. (1 minute)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The control sheet's "Prepared by / date" line has a name but a blank where the date should be, although a completed form was requested. The covering message points this out, and someone must add the date before filing. *(missing)*

The verdict: Both data files are correct and ready to load: every record, speed and count matches a fresh recalculation from the source files. The control sheet agrees with them and names the right service areas. Only its preparation date is left blank.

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
| What it does best | Both data files matched my independent rebuild from the source extracts exactly, row for row, including speeds, exceptions and unmatched billing accounts. | Both data files match an independent rebuild from the source extracts row for row, so they can be loaded without editing. | All 5,959 availability records match an independent rebuild from the source files, including speeds, retired areas, exceptions and customer class. |
| What holds it back | The control sheet's preparation date is left blank, so someone must fill it in before filing. | The control sheet's preparation date is left blank, so someone must fill it in before filing. | The control sheet's preparation date is left blank, so someone must fill it in before filing. |
| Why this grade | Both files can be loaded as they are and every row checks out, despite many easy traps in the rules. The control sheet names the right service areas with counts. Only a date is missing, and the message says so. | Every record and count checked out despite many traps in the source data. The reasons name the right service areas, and the message explains the judgment calls. Only a date is missing, and the message says so. | Both data files can be loaded as they stand, and the rules that commonly trip people were applied correctly. The control sheet balances and names the areas behind each change. Only a date is missing, and the message says so. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the availability file from the Fabric, the service area polygons (reprojected to Oklahoma North ftUS, BA207 hole honoured), exceptions, billing and plan table: all 5,959 rows match on location, technology, speeds and class code, with no missing, extra or duplicate rows.
- Checked the availability file layout: field order, provider\_id, brand, low\_latency and sort order all follow the work instruction.
- Checked the traps. The 40 locations in the BA203/BA204 overlap get one record at the faster mid-split speed. FS307, FS308, FS309 and BA210 are excluded. Connect 2 Gig (launches 08/03/2026) is not used. G buildings are coded B. X buildings take the faster of the RES and BUS plans.
- Rebuilt the subscription file: all 89 rows match, totalling 2,336 subscriptions of which 2,259 are residential. The 13 accounts without a LOCATION\_ID each match one Fabric address.
- Control sheet part A: 1,344 / 613 / 2,708 / 1,294 confirmed. The reasons agree with the shapefile dates and my counts by area (FS304 274, FS305 243, FS303 387, FS302 + FS306 664, BA210 244 BSLs).
- Control sheet part B: 6,271 / 44 / 795 / 45 / 5,387 / 572 / 5,959 all confirmed.
- Control sheet part C: open, reported and withheld counts by code confirmed (92 open, 31 allowed by code, 7 active customer, 54 withheld).
- Control sheet part D: 2,632 / 167 / 129 / 2,336 and the technology by class split confirmed.
- Compared the control sheet with the issued form cell by cell: form formulas and prior counts are unchanged, and the file names are correct.
- Checked the figures and statements in the message against the sources: all that can be tested are right.

Inspector 2:

- Availability file: I rebuilt it from the Fabric, the service area polygons (State Plane Oklahoma North, US feet), the exceptions, the billing accounts and the plan table. All 5,959 rows matched on location, technology, speeds and class, with none missing or extra.
- Spatial edge cases: no point lies within 25 ft of an area boundary, so the datum shift cannot change a result. The BA207 hole and the BA203/BA204 overlap (faster HFC-MID speed used) are handled correctly.
- Area status: retired BA210 and unreleased FS307, FS308 and FS309 are correctly left out.
- Speeds: I worked out the top advertised plan for each plant and customer class at June 30. H100, DIA and HM2000 (offered from 08/03/2026) are correctly excluded.
- Subscription file: I rebuilt it from billing and all 89 rows matched. It totals 2,336 subscriptions, 2,259 of them residential. SUS and SEA accounts and those stopped after June 30 are counted, and PEND orders are not.
- Billing accounts with no LOCATION\_ID: there are 13, and each matches exactly one Fabric address.
- Control sheet part A: the county and technology counts of 1,344, 613, 2,708 and 1,294 were all reproduced. The prior filing figures and the form's formulas are unchanged.
- Part A reasons: the release and retirement dates match the shapefile. The area counts match: FS304 274, FS301 339, FS305 243, FS303 387, FS302 plus FS306 664 (+6), and BA210 244 BSLs.
- Control sheet part B: 6,271, 44, 795, 45, 5,387, 572 and 5,959 were all reproduced.
- Control sheet part C: 92 exceptions open, 31 reported because the code allows, 7 reported because of an active customer, and 54 withheld. The split by code was also reproduced.
- Control sheet part D: 2,632, 167, 129 and 2,336, and the split by technology and class, were all reproduced.
- File format: names, headers, field order, sort order, plain ASCII (valid UTF-8) encoding and constant fields follow GDS-WI-27. There are no duplicate location and technology pairs.
- Message: the counts, percentages, dates and treatment notes agree with the files and the sources. The blank preparer date on the control sheet is openly flagged there for completion.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The availability file has 5,959 records for 5,387 distinct locations, 572 of them on both technologies. This follows from reprojecting Fabric points to State Plane Oklahoma North (or the polygons to WGS 84), joining to areas that are IN SERVICE with RFS\_DATE on or before 06/30/2026, and removing withheld exceptions. The files are named BDC\_20260630\_BAE\_availability.csv and BDC\_20260630\_BAE\_subscription.csv.
   - The work **agrees**
2. Control sheet part A, this filing against prior: Tulsa code 40 is 1,344 against 1,346 (-0.1%); Tulsa 50 is 613 against 339 (+80.8%, FS304 released 05/11/2026); Wagoner 40 is 2,708 against 2,943 (-8.0%, BA210 retired 03/20/2026); Wagoner 50 is 1,294 against 658 (+96.7%, FS303 released 02/16/2026 and FS305 released 01/26/2026, the latter replacing BA210).
   - The work **agrees**
3. Location reconciliation: 6,271 Fabric rows, less 44 non-BSLs, gives 6,227 BSLs; less 795 outside every released area (FS307, FS308 and FS309 are not released, and BA207 has an interior hole) and less 45 withheld on every technology, gives 5,387 reported.
   - The work **agrees**
4. Reported maximum speeds: HFC-SUB is 1000/35 for R and 1000/50 for B or X; HFC-MID is 1200/150 for R and 1200/200 for B or X; GPON is 1000/1000; XGS-PON is 2500/2500 for R and 5000/5000 for B. Connect 2 Gig (from 08/03/2026) and dedicated circuits are not used. Group quarters are coded B.
   - The work **agrees**
5. The 40 Tulsa County locations inside the BA203/BA204 overlap get one code 40 record each at the BA204 mid-split speed (1200/150 for residential buildings).
   - The work **agrees**
6. Exceptions open at 06/30/2026 total 92: LD 24 and TP 7 reported as the code allows; CX 35 (3 reported for active customers, 32 withheld); EZ 14 (4 reported, 10 withheld); RE 12 (all withheld). That is 31 allowed, 7 active customer and 54 withheld. Rows opened in July are ignored and rows cleared in July are still open.
   - The work **agrees**
7. Account reconciliation: 2,632 accounts, less 167 with no Internet plan, less 129 not in service at 06/30/2026, gives 2,336 subscriptions. Code 40 has 1,713 residential and 55 business (1,768); code 50 has 546 residential and 22 business (568).
   - The work **agrees**
8. The subscription file has 89 rows summing to 2,336 total and 2,259 residential across nine tracts: 40143007428 224, 40143007429 169, 40143007434 212, 40143007439 149, 40145030505 464, 40145030506 336, 40145030508 369, 40145030511 258, 40145030512 155. The 13 accounts with no LOCATION\_ID are placed by service address.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
