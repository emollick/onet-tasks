# Review a contractor's valve and hydrant survey

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21721

> **O\*NET task:** Review existing or incoming data for currency, accuracy, usefulness, quality, or completeness of documentation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a contractor's GPS survey of water valves and hydrants against the district's standard, map and operations log, then write up the decision and a letter. |
|:---|:---|
| Employer (invented) | Sapphire Bench Water & Sewer District, Missoula, MT |
| To hand over | Excel review workbook and a one-page Word letter to the contractor |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** GIS Technician  
> **From:** Ann West, General Manager  
> **Date:** Tuesday, April 14, 2026  
> **Re:** Lost Horse Delivery 1, valves and hydrants
>
> Good morning, and thank you for getting the map set ready for Brittany last month. She told Hector it saved her a day of wandering.
>
> Lost Horse has sent the first delivery from the GNSS survey, covering Zones 1 and 2. Before any of it goes into our system, please review it against our survey standard (GS-2), our current map and Hector's operations log. I need to know whether we accept it, accept it with corrections, or send it back. Their progress invoice (No. 1187, \$14,350) is on my desk waiting for that answer.
>
> Please give me two things:
>
> 1. **A review workbook (.xlsx).** It should have the decision and the numbers behind it, the check-shot results, the findings list, the missing assets, and every delivered record marked LOAD or HOLD with the reason. Chris Ellis will work from the findings list row by row, so be specific about what each one needs. Put anything that is ours to handle, for Hector or for our own map, on a separate tab. I'll pull that tab before the workbook goes out.
>
> 2. **A one-page letter to Chris (.docx)** for my signature, dated Thursday, April 16. Give him our decision, the main reasons, what we need back and by when, and where the invoice stands. Keep it friendly. They are good people and we have Zone 3 with them next month.
>
> Please leave their files as they are. The fixes are theirs to make. Luz is checking the photos on the thumb drive, so you only need to look at the PHOTO field.
>
> I'd like to have both by end of day Wednesday. Thank you, as always. I know this one takes patience, and I'm glad it's you doing it.
>
> Ann
>
> ann.west@sapphirebenchwsd.org
>
> **Attached**
>
> - SBW_VALVE_D1_20260410.csv
> - SBW_HYDRANT_D1_20260410.csv
> - SBW_CHECKSHOTS_D1_20260410.csv
> - Lost_Horse_Delivery_1_notes.docx
> - SBWSD_GS-2_GNSS_asset_survey_standard.pdf
> - SBW_water_system.gpkg (our current map)
> - SBWSD_ops_log_2025-2026.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Lost\_Horse\_Delivery\_1\_notes.docx](inputs/Lost_Horse_Delivery_1_notes.docx) · Word document, 37 KB
- [SBWSD\_GS-2\_GNSS\_asset\_survey\_standard.pdf](inputs/SBWSD_GS-2_GNSS_asset_survey_standard.pdf) · PDF, 10 KB
- [SBWSD\_ops\_log\_2025-2026.xlsx](inputs/SBWSD_ops_log_2025-2026.xlsx) · Excel workbook, 8 KB
- [SBW\_CHECKSHOTS\_D1\_20260410.csv](inputs/SBW_CHECKSHOTS_D1_20260410.csv) · CSV table, 1 KB
- [SBW\_HYDRANT\_D1\_20260410.csv](inputs/SBW_HYDRANT_D1_20260410.csv) · CSV table, 7 KB
- [SBW\_VALVE\_D1\_20260410.csv](inputs/SBW_VALVE_D1_20260410.csv) · CSV table, 19 KB
- [SBW\_water\_system.gpkg](inputs/SBW_water_system.gpkg) · map data, 248 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Lost\_Horse\_D1\_letter\_2026-04-16.docx](output/Lost_Horse_D1_letter_2026-04-16.docx) · Word document, 37 KB
- [Lost\_Horse\_D1\_review\_workbook.xlsx](output/Lost_Horse_D1_review_workbook.xlsx) · Excel workbook, 44 KB

Lost\_Horse\_D1\_letter\_2026-04-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Lost_Horse_D1_letter_2026-04-16.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ann,
>
> The review workbook and the letter to Chris are ready. **Under GS-2 the answer is to return the delivery.** Invoice 1187 (\$14,350) is held until we accept the corrected delivery, which is due Thursday, May 7.
>
> **Please have Hector check V-1053 today.** Lost Horse found it closed on March 18. His log shows it was shut for the February 11 main break on Lupine St and doesn't show it reopened. By the map, that leaves Lupine east of Meadowlark, including hydrants H-122 and H-123, fed only through the 6-inch main on Magpie.
>
> **Why it goes back**
> - **March 24:** both check shots missed by about 5.1 ft, so none of that day's 24 points can be used. The cause looks like a datum setting in the commercial corrections they used that day. Chris needs to confirm it, but it may be fixable from the office.
> - **March 19:** there is no end-of-day check shot, so that day's 25 points are held.
> - **Position or identity problems:** 66 of the 169 records (39 percent) have one, and the limit for accepting with corrections is 5 percent. Leaving out the two bad days, it is still 10.7 percent.
> - **Attribute errors:** 22 records (13 percent) have one, and the limit is 10 percent.
> - **Missing assets:** V-1010, V-1044, V-2009, V-2051 and H-216 were neither delivered nor explained.
>
> 83 records are marked LOAD and 86 HOLD. Three of the holds are waiting only on us: H-210 and V-2028, which were replaced after the survey, and NEW-01, which needs a number. I haven't loaded anything or changed their files or our map.
>
> **Before it goes out**
> - Delete the last tab, DISTRICT ONLY. No other tab links to it or mentions it.
> - The workbook tells Chris that NEW-02 is our V-2068, the valve Hector cut in last September. The location and size match his log, but a quick yes from him would be good.
> - It also tells Chris we will send numbers for NEW-01 and NEW-03, and follow up on the four valves they couldn't locate. I suggest getting him the numbers by April 24.
> - V-1023 is not counted as missing. Hector abandoned it in November, but our map still shows it active.
>
> Luz's photo questions are on the DISTRICT ONLY tab too.
>
> Files are in output/:
> - Lost_Horse_D1_review_workbook.xlsx
> - Lost_Horse_D1_letter_2026-04-16.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the checks on all 169 records, and the decision, counts, holds, dates and letter agree with the survey standard. The two known slips, a tenth of a foot and "a 8 in.", change nothing anyone would do.
- **Nothing** (counts). The decision, counts, deadline and record-by-record results hold up against the survey rules, map and log. The letter is ready to sign. The two known slips, a tenth of a foot and "a 8 in.", change nothing anyone does.
- **Nothing**. The decision, counts, findings, deadline and invoice position all agree with the source files and the standard. The two confirmed slips, a tenth of a foot and "a 8 in.", change nothing anyone would do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The District-only tab says valve V-2031 is 18.7 ft from its map position once the March 24 shift is removed. The correct figure is 18.8 ft. The advice to move the map point later is unaffected. *(fact or figure)*
2. Two lines of the findings list that goes to the contractor (F-28 and F-41) say a valve sits on "a 8 in. main". It should read "an 8 in. main". *(wording)*

The verdict: The decision to return the delivery is right, and the counts, findings, hold list, due date and invoice position all check out against the files. The letter is clear and friendly. Only a tiny rounding slip and a grammar slip were found, neither harmful.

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
| What it does best | It reaches the right decision, traces the March 24 failure to a likely datum setting, and spots a main valve probably left closed since February. | It reaches the right decision, diagnoses the March 24 shift as a likely datum error, and gives Chris a specific fix for every finding. | Gives a correct, fully evidenced return decision, with a row-by-row findings list telling the contractor exactly what each record needs. |
| What holds it back | The findings list is dense and prints small, with a couple of trivial wording and rounding slips. | The findings tab is dense, with small wording slips and one distance on the internal tab off by a tenth of a foot. | The findings list is wide and dense, prints very small, and carries a couple of trivial wording and rounding slips. |
| Why this grade | The decision, counts, deadline and invoice position are right, and each finding tells the contractor what to do. It also catches problems most reviewers would miss. The confirmed slips are trivial, so the manager could sign and send it. | The decision, counts, due date and invoice position are right, and the letter is friendly and ready to sign. It also catches a valve probably left closed since February. Most professionals would miss some of this; the slips are trivial. | The decision, counts and due date are right. It traces the bad survey day to a likely cause, catches swapped asset numbers and a valve probably left closed, and the letter is ready to sign. Slips are trivial. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The decision, deadline, invoice position and row-by-row list hold up against the standard and the delivered files. The slips are a loosely worded percentage in the cover message and "a 8 in."; neither changes what anyone does.
- **Nothing** (counts). My recheck of the contractor's files gave the same holds and the same decision. The letter is ready to sign. The loosely worded percentage and two small grammar slips change nothing anyone would do.
- **Nothing**. Rechecking the contractor's files against the standard, map and log gave the same decision, problem records and missing assets. The loose percentage in the cover message and two "a 8 in." slips change nothing anyone would do.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message says that leaving out the two bad days, 10.7 percent of records still have position or identity problems. That figure still counts those days' records. Truly leaving them out gives 17 of 120, or 14.2 percent. The decision is unchanged. *(fact or figure)*
2. Two rows of the findings list that goes to the contractor (F-28 and F-41) say the valve "sits on a 8 in. main". It should read "an 8 in. main". *(wording)*

The verdict: The review reaches the right decision, catches every error in the survey files, and gives the contractor and the District clear, usable lists and a good one-page letter. The only faults are one misdescribed percentage in the cover message and a small grammar slip.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It reaches the right return decision, traces the March 24 shift to its likely datum cause, and gives the contractor a specific fix for every finding. | It reaches the right decision, traces the March 24 failure to a likely datum setting, and spots a valve probably left closed since February. | It reaches the right decision, backs it with a complete row-by-row list, and spots a valve probably left shut since February's main break. |
| What holds it back | The 10.7 percent said to leave out the two bad days still counts their records, though the decision is unaffected. | The 10.7 percent said to leave out the two bad days still counts their records, and two contractor-facing rows have a small grammar slip. | The cover message misstates one side figure: 10.7 percent should be 14.2 percent once the two bad days are truly left out. |
| Why this grade | The decision, counts, due date and invoice status are right. It catches the hidden traps, flags a main valve probably left shut, and keeps internal matters separate. Only a loosely worded percentage and small grammar slips remain. | The decision is correct and well supported, every record is sorted, and the contractor gets specific instructions for each fix. It also catches a likely closed water valve many reviewers would miss. The slips change nothing. | The decision, deadline and invoice status follow the district's own standard. The contractor can act on every line, internal matters are kept separate, and the letter is friendly and fits one page. The slips are trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran every GS-2 section 3 limit, map-distance, ID, size, turns, nut-depth, blank and code check on all 169 records: same 18 individual Class 1 and 22 Class 2 findings as the workbook.
- Recomputed the check shots against Appendix A: March 24 misses of 5.10 and 5.12 ft horizontal and -1.67 and -1.66 ft vertical, March 19 has no closing shot, all others pass. This matches the workbook.
- Computed the ITRF2014 (March 2026) to NAD83(2011) epoch 2010.00 shift at SB-3: 4.84 ft west, 1.65 ft north, 1.65 ft low. This matches the stated cause.
- Matched the map's active Zone 1 and 2 assets to the delivery: V-1010, V-1044, V-2009, V-2051 and H-216 are missing, V-1023 is abandoned in the log, V-1043 was delivered as V-1034. The 174 reconciliation holds.
- Checked the Records tab: all 169 PT\_NO, ID, file and day values match the source files, 83 LOAD and 86 HOLD, day-by-day counts correct, no LOAD record carries a finding.
- Checked the decision rule, invoice status and due date: Return, invoice held, 15 working days from April 16 is May 7. All correct.
- Checked operations log items: H-210, V-2028, H-107, V-2068 and V-1053. The statement that Lupine St is fed only through the 6 in. Magpie main agrees with the map.
- Checked the DISTRICT ONLY tab: no formulas link to it, no other tab names it, and its lists of POOR condition and RIGHT-opening assets match the data.
- Viewed the letter and sample workbook pages: the letter fits one page, is readable, and its figures agree with the workbook.

Inspector 2:

- Recomputed all 13 check shots against GS-2 Appendix A: March 24 fails twice (5.10 ft and 5.12 ft H, about -1.67 ft V), March 19 has no closing shot, the other days pass. Matches the workbook.
- Ran every valve and hydrant record through the GS-2 section 3, 4 and 5 rules with my own code: 66 Class 1 records and 22 Class 2 records, same records as submitted.
- Compared delivered points with the geopackage: distances match the Records tab. The V-1048/V-1050 swap, V-1043 delivered as V-1034, and V-1031 at 31 ft are all confirmed.
- Reconciled missing assets: V-1010, V-1044, V-2009, V-2051 and H-216 are the only unexplained ones. V-1023 is rightly excluded, and the 174 and 169 totals tie out.
- LOAD 83 and HOLD 86 confirmed, including H-210 and V-2028 (replaced after the survey), NEW-01 waiting for a number, and H-107 rightly LOAD.
- Decision rule and dates: Return is correct under section 7.1, 15 working days from April 16 is Thursday May 7, and holding the invoice is correct.
- Datum explanation: pyproj ITRF2014 at 2026.23 against NAD83(2011) gives 4.84 ft W, 1.65 ft N, 1.65 ft low, as the workbook states.
- V-1053 closed-valve warning: traced the mains, and Lupine St east of Meadowlark is fed only through the 6 in. Magpie Ln main, as stated.
- DISTRICT ONLY tab: checked against the ops log and map (RIGHT-opening valves, POOR lists, next free numbers, log values). All correct, and no other tab's formulas depend on it.
- Letter: one page, dated April 16, with decision, reasons, what is needed, due date and invoice status all present and consistent with the workbook.
- Rendered the workbook and looked at the Decision, Check shots, Missing assets, part of the Findings and the first DISTRICT ONLY pages: no clipped or overlapping text seen.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Decision is RETURN, and invoice 1187 (\$14,350) is held until the corrected delivery is accepted (GS-2 section 7). A field day failed its check shots, 66 of 169 records (39%) carry a Class 1 finding once the March 19 and 24 points are counted, and 22 of 169 (13%) carry a Class 2 finding. A letter dated April 16, 2026 plus 15 working days makes the corrected delivery due Thursday, May 7, 2026.
   - The work **agrees**
2. March 24 fails both check shots against Appendix A: CHK-0324A is off by -4.84 ft E, +1.60 ft N, -1.67 ft elevation (5.10 ft horizontal) and CHK-0324B by -4.85, +1.63, -1.66 (5.12 ft horizontal). All 24 points that day are held. The shift is constant, H-118 shot on March 18 and again on March 24 shows the same shift, and the notes say a commercial correction service was used that day. This fits ITRF/WGS84 current-epoch coordinates labelled as NAD83(2011), so reprocessing to the right datum, proved against the check shots, may fix it without a full re-shoot.
   - The work **agrees**
3. March 19 has only an opening check shot (passes at 0.05 ft horizontal, -0.06 ft vertical). Its 25 points are held until the closing shot is supplied from the raw file or 3 points (10%) are re-observed. The other five days pass at both ends, at no more than 0.06 ft horizontal and 0.07 ft vertical, which also confirms the delivery is in international feet. The notes' claim that every day was checked at both ends and within tolerance is wrong.
   - The work **agrees**
4. Other Class 1 findings on delivered records. Precision limits: H-102, V-1016, V-1037, V-2020, H-213, V-2030, H-222, V-2066. Offset with no distance or direction: V-2018. Antenna height 2.000 entered in feet for a 6.562 ft pole, so elevations are 4.56 ft too high: V-2060, V-2061, NEW-03, V-2062 (PT 1159 to 1162). Swapped IDs: V-1048 and V-1050 (PT 1067 and 1065). PT 1059 labelled V-1034 is really V-1043. V-1031 is 31 ft from the map with no comment. H-118 was delivered twice (PT 1057 and 1138).
   - The work **agrees**
5. Completeness: 175 active assets on the map in Zones 1 and 2, with 11 IDs absent from the delivery. Four are explained in the notes (V-1012, V-2022, V-2036, V-2053). V-1023 was abandoned November 4, 2025 per the operations log. V-1043 was delivered under the wrong number. Five are truly missing: H-216, V-1010, V-1044, V-2009, V-2051.
   - The work **agrees**
6. Class 2 findings on 22 records. Size does not match main: V-1013 (6, should be 8), V-1015 (8, should be 6), V-2016 (6, should be 8). Turns: V-1022 (12), V-1046 (62), V-2061 (blank with no reason). OPEN\_DIR blank: V-1018, V-2032. Type GV: V-1007, V-2064. Nut depth apparently in inches: V-1030 (62), V-2055 (58). POS\_FOUND blank: V-1038. BOX\_COND 'OK': V-2029. PHOTO blank: H-205, V-2038. Make misspelled: H-104, H-110. MFR\_YEAR: H-109 (1878), H-206 (blank). COND blank: H-117. AUX\_ID: H-112 gives V-1126, should be V-1026. Class 3: notes omit the NAD83 realization and epoch, which foot, the geoid model, and check-shot results by day.
   - The work **agrees**
7. Record status: 83 LOAD and 86 HOLD of 169. Holds are 49 on March 19 and 24, 17 others with a Class 1 finding, 17 with only Class 2 findings, NEW-01 awaiting a District number, and 2 replaced after the survey (H-210 on April 2 and V-2028 on April 7). The good shots PT 1057 (H-118) and PT 1046 (V-1034) stand as LOAD.
   - The work **agrees**
8. District items for the separate tab: V-1053 was found CLOSED though normally open, and the log shows it was shut for the February 11, 2026 main break with no reopening recorded, so Hector should check it. NEW-02 matches V-2068 (installed September 16, 2025). NEW-01 and NEW-03 need to be verified and numbered. H-210 and V-2028 need new shots. The map needs V-1023 marked abandoned, V-2068 added, and H-107 updated (moved, now a 2025 Waterous).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
