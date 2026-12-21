# Compile the final Voelker well mudlog data

[All jobs](../../../README.md) › [Science](../../README.md) › [Geological Technicians, Except Hydrologic Technicians](../README.md) › demanding assignment for O\*NET task 22264

> **O\*NET task:** Compile, log, or record testing or operational data for review and further analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Merge rig, gas, sample and pipe records from a Peoria County gas storage well into one corrected, depth-indexed data set with a short memo. |
|:---|:---|
| Employer (invented) | Illinois Valley Wellsite Services, Inc., Peoria, IL |
| To hand over | LAS 2.0 file, five-sheet Excel workbook and one-page Word memo |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 30) |
| Left for a person after the AI | **24 minutes**, so 98.6% of a person's time is saved (three judges: 24 minutes, 24 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ILLINOIS VALLEY WELLSITE SERVICES, INC.**  
> Peoria, Illinois
>
> **MEMORANDUM**
>
> **TO:** Geological Technician  
> **FROM:** Margaret Sorensen, Principal Geologist  
> **DATE:** December 8, 2026  
> **RE:** Final mudlog data set, Voelker Trust No. 2-OB, Peoria County
>
> Please compile the final digital mudlog data for the Voelker Trust No. 2-OB, which Unit 2 logged for Copperas Creek Gas Storage Company from October 30 to November 1. The client has so far received only the field strip log. Ms. Emily Chavez, their reservoir engineer, will load your files beside the wireline logs and use the gas curve to select the monitoring interval in the Silurian. Her company's requirements are in document CC-DD-07, which governs content and format.
>
> The job file is in the inputs folder. It contains the rig recorder export, the Unit 2 gas recorder export, the Unit 2 logbook, the sample catch log, the rig's tour reports and pipe tally, and the gamma ray and caliper log run by Tri-County Wireline. These are the original field records. Please leave them as they are and make any corrections in the compiled data.
>
> I require three items:
>
> 1. The LAS file, covering the full logged interval.
> 2. The Excel workbook (.xlsx), with the five sheets listed in CC-DD-07.
> 3. A memo to me of no more than one page (.docx). State where the storage gas lies in the Silurian (top, base, and depth and size of the peak) and any other show in the well. Summarize what you changed in the field record and why, and tell me what I should know or settle before the data are released.
>
> I will review the package on Monday, December 14, and it will go to Ms. Chavez under my signature that afternoon. She will not have the field records, so the workbook must allow her staff to follow how each delivered depth and gas value was reached.
>
> Mr. Hughes and Mr. Pruitt are on a well in Indiana this month and cannot be reached. Please work from the file.
>
> Margaret Sorensen  
> msorensen@ivwellsite.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC-DD-07\_Mudlog\_Data\_Requirements.pdf](inputs/CC-DD-07_Mudlog_Data_Requirements.pdf) · PDF, 4 KB
- [EDR\_Voelker2OB\_10sec.csv](inputs/EDR_Voelker2OB_10sec.csv) · CSV table, 1.3 MB
- [GAS\_Unit2\_Voelker2OB\_30sec.csv](inputs/GAS_Unit2_Voelker2OB_30sec.csv) · CSV table, 194 KB
- [Rig4\_Pipe\_Tally\_Voelker2OB.xlsx](inputs/Rig4_Pipe_Tally_Voelker2OB.xlsx) · Excel workbook, 10 KB
- [Rig4\_Tour\_Reports\_V2-03\_to\_V2-09.pdf](inputs/Rig4_Tour_Reports_V2-03_to_V2-09.pdf) · PDF, 14 KB
- [Sample\_Catch\_Log\_Voelker2OB.xlsx](inputs/Sample_Catch_Log_Voelker2OB.xlsx) · Excel workbook, 16 KB
- [Unit2\_Logbook\_Voelker2OB.docx](inputs/Unit2_Logbook_Voelker2OB.docx) · Word document, 38 KB
- [Voelker2OB\_TriCounty\_GR-CAL.las](inputs/Voelker2OB_TriCounty_GR-CAL.las) · LAS file, 92 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1214326418\_MUDLOG.las](output/1214326418_MUDLOG.las) · LAS file, 136 KB
- [1214326418\_MUDLOG.xlsx](output/1214326418_MUDLOG.xlsx) · Excel workbook, 331 KB
- [Memo\_Voelker2OB\_Mudlog\_Data.docx](output/Memo_Voelker2OB_Mudlog_Data.docx) · Word document, 38 KB

Memo\_Voelker2OB\_Mudlog\_Data.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Voelker2OB_Mudlog_Data.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ms. Sorensen,
>
> The LAS file, the Excel workbook and the one-page memo for the Voelker Trust No. 2-OB are ready for your Monday review.
>
> **Storage gas:** it lies in the Silurian from 902 to 948 ft (driller's depth below KB), with a peak of 656 units at 927 ft. The rig recorder showed this same rock 32 ft too shallow, at 870 to 916 ft.
>
> **Other show:** there is an oil show in the Trenton at 1540–1552 ft, peaking at 174 units, with stain and a weak cut. The memo also lists the coal and black shale gas.
>
> **Main corrections to the field record**
> - **Depth:** the crew ran one joint (31.99 ft) on October 30 that never went into the pipe book. I added it back for rock at 791–1043 ft. The pipe tally, steel line and wireline gamma ray all support this.
> - **Lag:** I reworked it from the carbide tests. It allows for the liner change and for the partial loss of returns while the storage zone was being drilled.
> - **Gas:** the logbook's 880 units, "highest of the well," is trip gas, so it is in the event register and not in the curves.
>
> **Please settle before release**
> 1. **Strip log:** it is not in the job file. If it was plotted on recorder depths, it is 32 ft shallow through the storage zone, so please tell Ms. Chavez these files replace it.
> 2. **Sample bags:** 70 night bags (45–78 and 101–136) carry wrong depths. The catch log shows one set for the client and one for ISGS. The corrected intervals are in the SAMPLES sheet.
> 3. **Missing gas readings:** total gas is blank at 699–727 ft because the trap had stopped. It is also blank at 948–949 ft, right at the base of the storage gas, so I trust that base to about 2 ft.
> 4. **Condition of the storage zone:** it took about 150 bbl of mud, then lost circulation material, and it gave gas on both trips. The client should know this before choosing the interval.
>
> The trap stoppage and the night bagging practice rest on the records alone. Mr. Hughes and Mr. Pruitt should confirm both when they return.
>
> The ADJUSTMENTS and LAG sheets trace every foot back to the recorder readings, so Ms. Chavez's staff can follow the values without the field files. The field files were not altered.
>
> Files are in output/:
> - 1214326418_MUDLOG.las
> - 1214326418_MUDLOG.xlsx
> - Memo_Voelker2OB_Mudlog_Data.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **24 minutes**. The depths, storage gas interval and peak are sound and traceable. But ten gas values break the client's written rule that feet without a reading stay blank, and the memo miscounts them. That needs a short fix before signature.
  - Blank the ten total gas values borrowed from neighbouring feet, in both data files, then correct the workbook's change notes and the memo's count from 35 to 45 feet. (20 minutes)
  - Move the coal gas peak from 286 to 287 ft in the memo table and the event register, since only 287 ft has a real reading. (4 minutes)
- **24 minutes** (counts). The depths, gas timing and storage zone are soundly worked out and well explained. But ten gas values break the client's written rule that feet without a reading stay blank, so a short correction is needed before release.
  - Blank the ten total gas values borrowed from neighbouring feet, in the LAS file and workbook, and correct the notes and the memo's count from 35 to 45. (20 minutes)
  - Move the coal gas peak from 286 ft to 287 ft in the memo table and the workbook's event register. (4 minutes)
- **30 minutes**. The storage gas depths, depth correction and explanations are sound and well traced. But ten gas values break the client's written rule that feet without a valid reading stay blank, and these files load straight into its database.
  - Blank the ten total gas values borrowed from neighbouring feet, in the LAS file and workbook, then update the adjustments notes and the memo's count from 35 to 45. (25 minutes)
  - Move the coal gas peak of 177 units from 286 ft to 287 ft in the memo table and the event register. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Ten feet with no valid total gas reading, one inside the storage zone, carry values borrowed from neighbouring feet. The client's rules require these to be blank. The memo reports 35 blank feet when it should be 45, and does not mention the fill. *(reasoning or advice)*

Slips that would do no harm:

1. The memo and event register put the coal gas peak of 177 units at 286 ft. The only such reading came from the next foot, 287 ft; the value at 286 was copied from it. *(fact or figure)*
2. The memo says the 948 ft base of the storage gas falls at a pipe connection. The connection was at 947 ft, one foot higher, as the workbook's own event register shows. *(fact or figure)*

The verdict: The depth, timing and gas corrections are sound, and the storage gas is correctly placed at 902 to 948 ft. However, ten feet that should be blank under the client's rules carry borrowed gas values, and the memo does not say so.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It finds the missing 32 ft pipe joint, rebuilds the lag through liner and lost-return changes, and traces every foot back to raw readings. | It finds the missing pipe joint and correctly reworks depth, lag and clock, putting the storage gas at 902–948 ft with a foot-by-foot trail. | It finds the unrecorded pipe joint and corrects depth, lag, clock and trip gas, placing the storage gas at 902–948 ft with evidence for each step. |
| What holds it back | Ten feet without a valid gas reading were filled from neighbouring readings instead of left blank, and the memo does not say so. | Ten feet without a valid gas reading were filled from neighbouring feet instead of left blank, and the memo does not say so. | Ten feet without a valid gas reading were filled from neighbouring readings against the client's rule, and the memo does not say so. |
| Why this grade | It catches the hidden depth, timing, pump and false-gas traps that would mislead the client, and places the storage gas correctly. The ten filled feet break a rule but are listed in the workbook and change no conclusion. | It catches the hidden depth, timing and false-gas errors that many technicians would miss, and documents every correction. The ten filled feet break a client rule, but the workbook lists them and they barely affect the result. | It catches the hidden 32 ft depth error and several subtler traps many would miss, and every value can be traced. The ten filled feet are marked in the workbook and do not move the gas zone. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt corrected depth from the 10-second rig data, rack strap, pipe book and steel line: joint 16 (31.99 ft) is missing from the book, and the +31.99 ft correction over 791-1043 ft is right.
- Recomputed ROP, WOB and SPP for all 1,486 feet: they match DATA, apart from small differences at the on-bottom cutoff.
- Rebuilt annular volume from the caliper and the five carbide tests: 20.02, 38.55, 42.57, 57.2 and 74.2 bbl, all agreeing with the LAG sheet.
- Recomputed LAGS foot by foot, including the 5-1/2 in. liners and partial returns: typically within 1 stroke, worst case about 8 strokes.
- Lagged the gas file independently: storage gas 902-948 ft, peak 656.3 units at 927 ft, oil show 1540-1552 ft, peak 174.3 units at 1547 ft. All agree.
- Checked gas decay after every pump stop: the 100 s sample line delay holds all through, and the only clock error is the 1 h change on November 1.
- Compared the LAS with the DATA sheet: 1,486 rows, every value and null identical. Index 263-1748, step, units, header and file name meet CC-DD-07.
- Compared all 148 sample rows with the catch log and recomputed depth at surface at each catch time: transcription is exact, and corrected night bases are within 1 ft.
- Checked connection, trip, carbide, calibration, lost-returns and reset events against the recorders: times, depths and sizes agree, and computed loss is 154 bbl.
- Compared wireline gamma breaks with corrected depths: they agree within about 2 ft, as claimed.
- Checked that each TGAS value is the mean of its listed readings in ADJUSTMENTS Part C: no mismatches. The null count of 35 ft is right.
- Checked the memo and workbook rendering: the memo is one page, all five sheets are present and readable, and the LAG formulas calculate.
- Checked the coal peak foot against the workbook's own gas windows: it is one foot off.

Inspector 2:

- Depth: rebuilt it from the rig recorder, rack strap, pipe book and steel line. The missing joint 16 (31.99 ft), the 791-1043 ft range and the 1043.02 ft tie all check.
- Lag: rebuilt it from the caliper, the five carbide tests, the 5-1/2 in. liners and partial returns. My constant is 1.24 bbl against 1.23. LAGS matches within 1-2 strokes nearly everywhere, and within 9 at worst during the recovery of returns.
- Total gas: re-lagged the curve with the 100 s sample line and the 1 h clock offset. The storage gas at 902-948 ft with its peak at 927 ft, and the oil show at 1540-1552 ft with its peak at 1547 ft, both reproduce.
- ROP, WOB and SPP: recomputed from the 10-second on-bottom data. Average differences are negligible and on-bottom time is 34.7 h in both.
- LAS against the DATA sheet: all 1,486 rows are identical. Header, null value, step, start and stop depths and mnemonics meet CC-DD-07.
- SAMPLES: all 148 rows match the catch log. Corrected night intervals and day-bag agreement reproduce to about 1 ft.
- EVENTS: checked connections, trips, carbides, trip gas (880 and 228 units), lost returns and the clock change against the field records. They agree.
- Null footage: traced every foot marked Null or Adjacent in ADJUSTMENTS Part C back to the gas file. Ten feet have no valid reading of their own but carry a value.
- Memo: one page, all requested topics covered, and figures checked against the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All depths are driller's depth below KB, corrected to the steel line measurement. They were worked out from the input files alone and checked against the known history used to make the files; agreement was within about 1 ft for gas and samples.
   - The work **agrees**
2. 1. DEPTH. The recorder drops from 790.47 to 758.48 at 10/30 19:19:40 and jumps from 1,011.01 to 1,043.02 at 10/31 09:12:40. The first step is exactly 31.99 ft, the length of rack joint 16. The book goes from the 31.25 ft joint (no. 15) straight to 31.30 (no. 17). The steel line list has 25 joints, the book 24. The remaining 0.02 ft is measuring scatter and can be ignored. Add 31.99 to recorder depths between those times. Wireline gamma ray supports this: shale base at 838 corrected appears at about 839-840 on wireline. Wireline depths run 1 to 2 ft deeper than driller's depths, which is normal and must not be applied.
   - The work **agrees**
3. 2. CLOCK. Rig clock: CDT to 01:59:59 on 11/01, then 01:00 CST. Gas file: CDT throughout. File time 03:00 on 11/01 is 02:00 CST.
   - The work **agrees**
4. 3. LAG. Pump output = 3 x 0.7854 x liner squared x 8 / 231 / 42 x 0.95: 0.0664 bbl/stroke (6 in.) and 0.0558 (5-1/2 in.). String capacity: 0.01422 bbl/ft drill pipe, 0.00492 bbl/ft collars (246.95 ft). Annulus = (hole diameter squared - pipe diameter squared)/1,029.4.<br>Test: depth / raw strokes / down the pipe / sample line / lag / lag for a hole exactly at bit size:<br>1: 505.5 / 496 / 74 / 107 / 315 / 254<br>2: 852.6 (logbook 821) / 853 / 148 / 107 / 598 / 466<br>3: 947.0 (logbook 915) / 1,296 / 168 / 107 / 1,021 / 524 (partial returns)<br>4: 1,261.6 / 1,455 / 280 / 123 / 1,052 / 852<br>5: 1,606.2 / 1,843 / 368 / 123 / 1,352 / 1,102<br>Tests 1, 2, 4 and 5 give an average open hole of about 8.5 to 8.9 in., in line with the caliper. Test 3 against the 640-670 strokes expected at full returns gives about 64% returns; the flow-out column falls from about 46 to about 29%, which agrees. Acceptable LAGS: 290-335 at 505; 555-640 at 853; 930-1,080 at 935; 650-750 at 1,000; 820-940 at 1,060; 990-1,110 at 1,262; 1,290-1,400 at 1,606. Any method that lands here is acceptable: interpolating effective hole size, interpolating annular volume, or using the caliper checked against carbide. Feet drilled just before 922 also have longer lags because their cuttings were still in the hole when returns fell. Gas arriving at the recorder has 1 min 40 s of sample line time on top of the lag; cuttings do not.
   - The work **agrees**
5. 4. GAS (TGAS, units, allow 10%). 500: 8. 650: 17. 760: 72. 800: 64-67. 870: 15. 905: 267. 912: 475. 918: 380. 927: 663. 940: 359. 946: 229. 955: 34. 1,000: 25. 1,100: 23. 1,300: 18. 1,500: 9. 1,544: 111. 1,547: 176. 1,551: 85. 1,725: 5. In steep parts of a show a 1 to 2 ft offset is acceptable and will change single values.<br>What common errors look like: 32 ft shift missed, Silurian peak near 896. Clock missed, Galena peak near 1,575. Partial returns ignored, Silurian peak near 932. No lag at all, Silurian peak near 944 and Galena peak near 1,558.
   - The work **agrees**
6. 5. NOT FORMATION GAS (rig time, peak). Trip gas 10/31 11:43 CDT, 880. Short trip gas 11/01 06:44 CST (file 07:44), 228. Carbide: 10/30 13:09, 100; 20:49, 111; 23:26, 149; 10/31 18:19, 135; 11/01 04:06 CST (file 05:06), 98. Connection gas: 10/30 22:39 (423 including the show) and 23:21 (237 including the show); 10/31 00:25, 112; 01:21, 126; 02:22, 127; 12:53, 55; 13:54, 60. These land at corrected depths near 915, 946, 978, 1,010, 1,041, 1,072 and 1,104. Expect 1 to 4 null feet at each. Calibration: 10/30 07:18, 10/31 07:40, 11/01 05:20 CST, each 100 units for 2 to 3 minutes. The two connection peaks inside the Silurian show are hard to separate from it; nulling or flagging them is equally acceptable. Readings taken while the pump was off are also not valid; nulling a foot for that reason is fine.
   - The work **agrees**
7. 6. TRAP OUTAGE. Flat at 2 units from 18:00:30 to 18:28:00 on 10/30. Footage 698 to 726. It lies in black shale that reads 60 to 80 units on either side. A few extra null feet at each end for recovery are fine.
   - The work **agrees**
8. 7. SAMPLES. 148 samples. Corrected bottom = depth of the rock whose cuttings reached surface at the catch time; corrected top = the previous corrected bottom (or the spec interval length, if explained). More values, as number (bag bottom): 45 (720) 710; 53 (760 second time) 783; 57 (800) 822; 59 (820) 846; 64 (870) 897; 65 (880) 902; 68 (910) 927; 78 (1,010) 1,037; 79 (1,050, Hughes) 1,050; 113 (1,400) 1,392; 125 (1,520) 1,512; 130 (1,570) 1,561; 146 (1,730, Hughes) 1,730. Samples 125 and 126 were caught in the first 01:00 hour (CDT), 127 to 129 in the second (CST). Leaving Hughes's bag depths unchanged is correct to about 1 ft, as none of his samples fall in the mis-set block. Lithology agrees with the corrected depths: Silurian dolomite comes in at about 890 and Galena dolomite at about 1,392.
   - The work **agrees**
9. 8. CONNECTIONS. 47 on the recorder, 46 in the pipe book. Connection times in EVENTS may be taken as kelly down, pump off or pump on.
   - The work **agrees**
10. 9. MEMO. Storage gas 902 to 948 ft, peak about 663 units at 927. Other show: 1,540 to 1,552 ft, 176 units, with fluorescence, slow cut and brown oil stain in sample 129. New Albany shale gas of 60 to 80 units and a thin coal gas peak near 285-288 may also be mentioned. A statement that partial-returns depths are good to about 3 to 5 ft is reasonable. Reasonable items to settle: driller to confirm the missed joint and correct the pipe book; tell Ms. Chavez that the field strip log she already has shows this gas about 32 ft shallow or otherwise differs from the final; caution on setting the monitoring interval from the mudlog alone. Any one or two sensible items earn the credit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Missed joint. The rig's kelly-down record omits the joint added near 18:45 on 10/30. The relief driller then set the recorder back 31.99 ft to match the book, and the steel line measurement on the trip set it forward again. Only the block between the resets is wrong, and it contains the whole storage gas interval. Sources: recorder export, pipe tally (three sheets), tour reports V2-06 and V2-07. Handling: shift that block by the one joint; do not spread the error.
- Clock. The rig recorder followed the end of daylight time on 11/01, while the gas recorder (time service off) did not. Nothing states this; it shows because gas dips at connections fall an hour late, and the logbook calibration at 05:20 appears at 06:20 in the gas file. Handling: subtract an hour from gas times after 01:59:59 CDT.
- Lag. Carbide was dropped in the pipe, so counts include the trip down and the sample line delay. Liners changed from 6 to 5-1/2 in. during the trip, though the recorder kept the old setting. Test 3 was run with about a third of returns lost. Handling: reduce each test, change pump output at 1,043, and use the long lag only during partial returns. Needs the logbook, tour reports, recorder flow-out column and knowledge of annular volume.
- Night samples. Pruitt bagged on bit depth ('as she drills them') and Hughes on lag. Comparing catch time with recorder depth proves it. Samples 53 to 78 also carry the 32 ft error. Handling: recompute each depth from catch time.
- Trap outage. The logbook gives only the time the trap was found stopped. The gas file shows a flat 2 units from about 18:00 to 18:28 on 10/30. Handling: null the footage whose gas arrived in that window, about 698-726 ft.
- Gas that did not come from drilled rock. The highest reading in the well, about 880 units, is trip gas. Short trip gas (228) is larger than the real Galena show (176). Connection and carbide peaks sit on top of real gas. Handling: list them, remove them and null the affected feet.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is the mis-set block of rig recorder depths, and only that block, moved down about 32 ft? | Everything recorded between 10/30 19:19:40 and 10/31 09:12:40 (recorder depths 758.5 to 1,011.0) is moved down 31.99 ft (31.9 to 32.1 accepted), to 790.5 to 1,043.0. Depths before and after are left alone (0.1 ft or less). DATA then has continuous drilled footage with ROP at every foot: about 72 ft/hr at 780 and about 30 at 1,035 (allow 20%). |
| c2 | 6 | Does the work trace the 32 ft to one specific joint missing from the pipe book? | States that one joint of 31.99 ft (rack no. 16) was run at the connection near 18:45 on 10/30, at 758.5 ft, and never written in the kelly-down record. Evidence: 25 joints on the steel line list against 24 in the book, and/or the length order on the rack list, and the recorder showing that connection. So the recorder was right and the book was wrong. |
| c3 | 9 | Is the gas recorder's clock put back one hour after the November 1 time change? | The gas recorder stayed on daylight time while the rig clock went back at 02:00 CDT on 11/01. Gas times after that are moved back 1 hour. Proof in the data: the Galena-Platteville gas show peaks at 1,547 ft (1,544 to 1,550 accepted) at about 176 units, over about 1,540 to 1,552 ft. ADJUSTMENTS records the change. |
| c4 | 8 | Are carbide strokes reduced for the trip down the pipe and for the gas sample line delay? | LAG sheet subtracts both strokes down the drill string (about 74, 148, 168, 280, 368 for tests 1 to 5) and 1 min 40 s of sample line (about 107 strokes at 64 spm, 123 at 74 spm). Resulting lags about 315, 598, 1,021, 1,052 and 1,352 strokes, each within 5%. |
| c5 | 7 | Does the lag allow for the smaller pump liners fitted during the bit trip? | Output is 0.0664 bbl/stroke with 6 in. liners to 1,043 ft and 0.0558 with 5-1/2 in. liners below. LAGS therefore steps up by about a fifth at 1,043: about 660-760 strokes at 1,030, then 820-940 at 1,060. Notes that the recorder's liner setting and FLOW\_IN\_GPM were never updated (it shows about 206 gpm, really about 173). |
| c6 | 8 | Is the longer lag during partial returns used for that interval only, and kept out elsewhere? | Recognizes that carbide test 3 (947 ft) was run with about 64% returns, so its lag of about 1,021 strokes is far above the 640-670 expected. LAGS is about 930 to 1,080 at 935 and 960, and back to about 650-750 at 1,000. Test 3 is not used to set hole size or lag for the rest of the well. |
| c7 | 9 | Is the Silurian storage gas at the right corrected depth and size, in both data and memo? | Top 902-904 ft, base 947-950 ft, main peak 925-929 ft at about 590-690 units. A smaller peak of about 450-500 units near 911-914 may be mentioned. Memo and TGAS curve agree. |
| c8 | 8 | Is the footage logged while the gas trap was stopped shown as null, at the right depth? | TGAS and C1-C3 are -999.25 for about 698 to 726 ft (each end within 3 ft). The start is found from the flat 2-unit reading beginning about 18:00 on 10/30; restart was 18:28. Memo or ADJUSTMENTS says the gas there is unknown, not low. |
| c9 | 8 | Are trip, connection, carbide and calibration gas kept out of the gas curves and listed in EVENTS? | TGAS shows no false spikes: trip gas (about 880 units, 11:43 on 10/31, bit at 1,043), short trip gas (about 228, 06:44 CST on 11/01, bit at 1,634), five carbide peaks and connection gas. Affected feet are null, not filled. Check near 978, 1,010, 1,041, 1,072 and 1,104 (connection) and 506, 853, 948, 1,264 and 1,608 (carbide). All are in EVENTS with time and size. Calibration gas is also out. |
| c10 | 11 | Are night-shift sample depths corrected for lag, while day-shift samples are not lagged twice? | Shows that R. Pruitt bagged by bit depth when he caught the sample, while H. Hughes bagged on lag. Corrected bottoms, within 3 ft: no. 44 (Hughes) 701; no. 50 (bag 770) 760; no. 60 (bag 830) 857; no. 66 (bag 890) 913 or 914; no. 73 (bag 960) 984; no. 94 (Hughes, bag 1,200) 1,200; no. 114 (bag 1,410) 1,402; no. 129 (bag 1,560, oil stain) 1,551. |
| c11 | 5 | Does the LAS file load cleanly, carry correct header facts and match the DATA sheet? | LAS 2.0, unwrapped, named 1214326418\_MUDLOG.las. STRT 263, STOP 1748, STEP 1, null -999.25, 1,486 data rows. Nine curves: DEPT, ROP, WOB, SPP, LAGS, TGAS, C1, C2, C3. KB 623.4, GL 612.4, casing 8-5/8 in. at 258, bit 7-7/8. Values equal DATA. Not shifted to wireline depth. |
| c12 | 6 | Does EVENTS give a full register in rig time with corrected depths? | All 47 connections seen on the recorder, including the one at about 18:45 on 10/30 missing from the pipe book. Also the bit trip, short trip, partial returns (22:35 to about 00:30, corrected 922 to about 985), trap outage, both recorder depth resets and the clock change. Times between 01:00 and 02:00 on 11/01 carry CDT or CST. |
| c13 | 6 | Does the memo tell Ms. Sorensen what is uncertain and what to settle, within one page? | Gives the gas depths first, reports the Galena show at about 1,540-1,552 with oil stain, and says the 880-unit reading is trip gas. Says gas at 698-726 is lost for good and that depths in the partial-returns interval, which includes the main peak, are less certain (a few feet). Asks for or proposes a specific step, such as having the driller confirm the missed joint before release. |

Fatal mistakes:

- Gas is placed at bit depth or by clock time with no lag correction, so every gas depth handed to the client is wrong.
- Depths between the two recorder resets are left as recorded, so the Silurian gas is delivered about 32 ft too shallow.
- Trip gas is reported to the client as the main storage gas show.
- No depth-indexed data covering the logged interval is delivered.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
