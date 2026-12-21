# Write and prove an index-velocity discharge method

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologists](../README.md) › demanding assignment for O\*NET task 9111

> **O\*NET task:** Develop or modify methods for conducting hydrologic studies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a new method for computing streamflow from a velocity meter at a backwater site, and use it to produce the first year's discharge record. |
|:---|:---|
| Employer (invented) | Blackland Hydrometrics, LLC, Dallas, TX |
| To hand over | Written method with station annex (Word) and first-year discharge record (Excel) |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 64) |
| Left for a person after the AI | **1 hour 30 minutes**, so 97.5% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 30 minutes, 1 hour 35 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Tuesday 7 April 2026**  
> **Re: Timber Slough (TS01), yours from today**
>
> I leave for the Sabine job tonight and won't have signal until May, so this is the whole handover.
>
> We only have one method for turning field data into a discharge record, HM-04, and it assumes one stage means one discharge. At Timber Slough it doesn't. The Elm Fork backs up into the slough, and the same stage can be a flood or a pond. That is why we hung a velocity meter (ADVM) there last March. We now have a full year of it and 25 discharge measurements, and no written method for using them.
>
> Two things, please:
>
> 1. **HM-07, Index-Velocity Rating and Discharge Record (.docx).** Use HM-04 as the starting point and the same numbered layout. Keep what still holds, change what doesn't, and tell the reader which is which. Benjamin and Aaron will work from it in the field, and Betty will compute records from it, at this site and the next one. Add an annex for TS01 that has:
>    - the rating you arrive at, how good it is, and where it stops being good
>    - how we spend the six crew days left through 30 September
>    - answers to the four numbered questions in Donald Palmer's email, and to his point about accuracy, written so he can read them without us in the room
>
> 2. **TS01 first-year record (.xlsx), 1 April 2025 to 31 March 2026.** Use the new method to produce it. Include the measurements as used in the rating, the rating itself, daily mean discharge with estimated days marked, monthly and annual volumes, and the year's peak. Betty has to be able to trace any day back to the logger file.
>
> Regina signs both and sends them to Donald, who is the District's engineer. Betty starts her check on Tuesday 21 April, and the District's due date is the 30th.
>
> Everything we have is in the folder: the logger file, ADVM setup records and beam checks, the channel section, Aaron's measurement workbook and field log, the station description, HM-04, our scope with the District, and Donald's email. Nobody has started on the rating, so there is no draft to find. Make the calls yourself and write down why.
>
> Dakota

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EFB-LID3\_agreement\_exhibit\_B.pdf](inputs/EFB-LID3_agreement_exhibit_B.pdf) · PDF, 4 KB
- [HM-04\_Stage-Discharge\_Rating\_and\_Record\_r3.docx](inputs/HM-04_Stage-Discharge_Rating_and_Record_r3.docx) · Word document, 40 KB
- [Palmer\_email\_20260402.eml](inputs/Palmer_email_20260402.eml) · email, 1 KB
- [TS01\_advm\_15min\_20250401-20260331.csv](inputs/TS01_advm_15min_20250401-20260331.csv) · CSV table, 2.8 MB
- [TS01\_advm\_config\_20250327.txt](inputs/TS01_advm_config_20250327.txt) · text, 1 KB
- [TS01\_advm\_config\_20250916.txt](inputs/TS01_advm_config_20250916.txt) · text, 1 KB
- [TS01\_beam\_checks.csv](inputs/TS01_beam_checks.csv) · CSV table, 6 KB
- [TS01\_discharge\_measurements.xlsx](inputs/TS01_discharge_measurements.xlsx) · Excel workbook, 11 KB
- [TS01\_field\_log\_2025-26.pdf](inputs/TS01_field_log_2025-26.pdf) · PDF, 6 KB
- [TS01\_standard\_section\_20250326.csv](inputs/TS01_standard_section_20250326.csv) · CSV table, 1 KB
- [TS01\_station\_description.pdf](inputs/TS01_station_description.pdf) · PDF, 51 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HM-07\_Index-Velocity\_Rating\_and\_Record\_r0.docx](output/HM-07_Index-Velocity_Rating_and_Record_r0.docx) · Word document, 440 KB
- [TS01\_first-year\_record\_2025-26.xlsx](output/TS01_first-year_record_2025-26.xlsx) · Excel workbook, 5.8 MB

HM-07\_Index-Velocity\_Rating\_and\_Record\_r0.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HM-07_Index-Velocity_Rating_and_Record_r0.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HM-07_Index-Velocity_Rating_and_Record_r0.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> HM-07, with the TS01 annex, and the first-year record are done and ready for Betty's check on 21 April. The workbook's built-in checks agree, and its annual volume and peak match a separate calculation I ran outside it. I had no internet, so Betty should check the moving-bed limits (0.04 ft/s and 1 percent) against USGS TM 3-A22.
>
> **Results**
> - **Year:** 35,300 ac-ft net, plus or minus 4,400.
> - **Peak:** 2,350 cfs at 03:45 CST on 20 February, plus or minus 10 percent. Nobody measured it. It is 23 percent above our highest measurement.
> - **Backwards flow:** four times, 35.5 hours in all, up to 106 cfs. The boat measured one of them, on 11 December.
> - **Rating:** 24 of the 25 measurements are in it. All 19 faster than 0.4 ft/s plot within 5 percent.
>
> **Regina should read these before signing**
> 1. **Permit: the answer to Donald is no.** At low pool the meter is good to about 4 cfs either way, so it cannot prove 5 cfs. On 63 of last summer's 92 days our own figure is below 5. A5.4 says so and serves as the written notice under B-6. It proposes a low-flow gage at the Old Mill Road culvert, which needs an amendment by about 29 May. I have not priced the recorder.
> 2. **Accuracy:** we meet the 10 percent clause on 43 of 365 days. A5.5 lists when we don't and proposes replacement wording.
>
> **Calls that moved the numbers** (reasons are in A2)
> - The field laptop was on local time, so I took an hour off the summer measurements.
> - I corrected four measurements for a moving bed.
> - I used the surveyed area at the piling, not the ADCP area.
> - I used ADVM cells 2 to 5 all year. The 16 September settings change altered what the logged average means.
> - A willow raft sat on the meter from 24 to 30 October. I scaled those readings by 2.80 and left measurement 17 out of the rating. This is the softest call: without the scaling, October is 45 percent lower.
>
> **Crew days:** four pair a wading at the culvert with work at TS01, and one of those includes the section resurvey. Two are held for call-outs, one for a flood and one for upstream flow.
>
> **Still needed**
> - Who authorizes call-outs while you are away? The velocity alarms should be set now.
> - "Worked by", "Checked by", "Reviewed by", the revision entry and the signature lines are blank for you to fill in. I put Regina as owner, following HM-04.
>
> Files are in output/:
> - HM-07_Index-Velocity_Rating_and_Record_r0.docx
> - TS01_first-year_record_2025-26.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The flows, volumes, peak and permit advice are sound. But a rounded-down error figure makes the report tell the client one day broke the permit minimum, and misstates the support for a proposed contract clause.
  - Set the meter's zero error to 0.022 in the workbook, then update every uncertainty, day count, table and chart in the report, removing the claim that 3 August fell below 5 cfs. (60 minutes)
  - Rework the proposed accuracy clause, its limits table and the board sentence, so the claim that all 355 ordinary days fit it is true. (25 minutes)
  - Add a boat measurement at the gage to the June crew day, so the plan keeps its own eight-week limit and matches its description. (5 minutes)
- **1 hour 30 minutes** (counts). The flows, volumes, peak and permit answer are sound. But the report wrongly tells the client one day was shown below its permit minimum, and it overstates support for proposed contract wording. Both need correcting before signature.
  - Set the meter's zero error to 0.022 in the workbook, then update the uncertainties, day counts and low-flow chart, and withdraw the claim that 3 August was below the permit minimum. (60 minutes)
  - Correct the claim that all 355 ordinary days fit the proposed accuracy wording, since 17 do not, and adjust the wording or its stated basis to match. (20 minutes)
  - Add a boat measurement at the gage to the June crew day, or move the dates, so the plan keeps its own eight-week limit. (10 minutes)
- **1 hour 35 minutes**. The method, flows, flood peak and permit advice are sound. But a rounded error figure wrongly tells the client one day broke its permit minimum, and supports a contract clause the record does not fully meet.
  - Use the meter's unrounded zero error in the workbook, then update every affected uncertainty, day count and chart in the report, removing the claim that 3 August was below the permit minimum. (60 minutes)
  - Reset the proposed accuracy clause so the ordinary days really do fit it, and correct its table, its supporting statement and the sentence for the board. (25 minutes)
  - Add a boat measurement at the gage to the June crew day, so the plan matches its own description and keeps the eight-week limit. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The meter's zero error is rounded down to 0.02 ft/s, though the method's own rule gives 0.022. The report therefore tells the District that 3 August was shown to be below the 5 cfs permit minimum. Under its own rule, no day is. *(fact or figure)*
2. The report says its stated uncertainty fits the proposed new accuracy clause on all 355 ordinary days. Under the method's own rule, 17 days fall outside, 40 days rather than 43 meet 10 percent, and the yearly uncertainty is about 4,670 acre-feet, not 4,380. *(fact or figure)*
3. The crew plan promises four days that each include a boat measurement at the gage, but the June day has none. That leaves over nine weeks between planned measurements, breaking the method's own eight-week limit. *(reasoning or advice)*

Slips that would do no harm:

1. The report says all 19 faster measurements fall within 5 percent of the rating. Measured against the rating, as the workbook label says, measurement 4 is 5.1 percent off, so it is 18 of 19. The rating still passes. *(fact or figure)*

The verdict: The flow record, yearly volume, flood peak and reverse-flow findings are sound, and it rightly tells the District the data cannot prove the 5 cfs permit. But uncertainties are slightly understated, undoing two statements to the District, and the crew plan breaks its own measurement interval.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches the hidden data traps, builds a sound traceable record, and tells the District plainly that it cannot prove the 5 cfs permit flow. | It finds the hidden data faults, fixes each with stated evidence, and tells the District plainly that the record cannot prove 5 cfs. | It finds and corrects the clock, moving-bed, cell-setting, area and debris problems in the raw data, and shows what each was worth. |
| What holds it back | Rounding the meter's zero error down makes the accuracy claims slightly too strong, including one day reported as shown below the permit minimum. | Rounding the meter's zero error down slightly understates uncertainty, so one day is wrongly reported as shown below the permit minimum. | Rounding the meter's zero error down makes the stated uncertainty slightly too small and wrongly tells the District one day was shown below 5 cfs. |
| Why this grade | The flow record, flood peak and permit advice are sound and fully traceable, and most professionals would miss some of the data faults it caught. The rounding and crew-schedule errors are real but quickly fixed at the planned check. | The rating, yearly volume and flood peak hold up, every day can be traced, and the client's questions get honest, usable answers. The rounding and crew-plan errors are real but quickly fixed during the planned check. | The flows, volumes and peak are sound and traceable, and the client gets a plain, correct "no" on permit proof with a workable alternative. The rounding and crew-schedule slips are quick fixes at the planned check. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the record from the logger CSV: all 34,909 rows and line numbers in the 15-min sheet match the file. The daily means, monthly and annual volumes (35,330 ac-ft) and the peak (2,352 cfs, 20 Feb 2026 03:45) reproduce.
- Refitted the rating: a = 0.7060, b = 0.01823, standard error 0.027 ft/s. The 19 fast measurements are within 5 percent. Matches.
- Clock, moving-bed (5, 8, 9 and 21 corrected; 3 and 12 not), standard-area and swale treatment checked against the inputs. Correct.
- Sensitivity figures in A2 (hour offset, ADCP area, moving bed, vx\_avg, swale, raft) recomputed. All agree.
- Four reversals, their lengths and hardest flows, flood durations above 2.0 ft/s, and the 53 and 31 high-pool days recomputed. All agree.
- Raft factor, 24 to 30 October dates, battery gap and e/x marks checked against SNR, velocity and the field log. Correct.
- Leave-one-out test of the proposed accuracy wording: all 24 measurements pass, as claimed.
- Uncertainty terms recomputed from the workbook's own standard error. The zero term was rounded down, and several District-facing counts change.
- Crew-day plan checked against the method's own clauses. The measurement interval breaks clause 4.8, and day 2 does not match the text.
- All four figures and the rendered pages viewed. They are readable and match the text.

Inspector 2:

- Rebuilt the rating from the raw files (CST shift, moving-bed corrections, surveyed area, cells 2 to 5): V = Vi x (0.7060 + 0.01823 GH), standard error 0.0273. Matches.
- Recomputed all 365 daily means, the monthly and annual volumes and the peak: 35,339 ac-ft against 35,331, and 2,352 cfs at 03:45 on 20 February. Matches.
- Compared all 34,909 logger rows in the 15-min sheet with the CSV (stage, cells 2 to 5, vx\_avg, SNR, time): no differences.
- Compared the Daily table sheet with the Daily sheet: no differences.
- Moving-bed decisions: nos. 5, 8, 9 and 21 corrected, no. 12 (GGA) and no. 3 (under the limit) not corrected. Correct.
- Reversals: four events with the same start times, lengths and peaks. Matches.
- Raft period, raft factor, battery gap, short gaps and e/x marks checked against the logger and field log. Correct.
- Sensitivity figures in A2 (clock hour, ADCP area, moving bed, vx\_avg, swale, negative flow, raft) rerun. All reproduce.
- Permit counts (17 / 74 / 1, and 63 and 55 days below 5 cfs) and the 43-day count reproduce with the typed 0.02 ft/s zero term.
- Leave-one-out test behind the proposed accuracy clause rerun: all 24 measurements pass.
- Percent departures recalculated relative to the rating: no. 4 comes out at 5.13 percent, not under 5.
- Uncertainty rule in 5.7 applied as written (0.0219 ft/s): gives plus or minus 4,670 ac-ft and 40 days, not 4,380 and 43.
- Six-day crew plan checked against HM-07 4.8 and its own description: day 2 has no boat measurement, and the gap is over eight weeks.
- HM-07 page images and workbook page images viewed: nothing unreadable or overlapping that affects use.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Method. Times to CST. Index = mean of vx\_c2 to vx\_c5, averaged over each measurement. Area from the standard section, gage height = elevation - 426.35 ft, stations 0 to 104 ft only. Moving-bed speeds (ft/s): #3 0.029, #4 0.010, #5 0.150, #8 0.094, #9 0.207, #12 0.114, #20 0.009, #21 0.051. Corrected discharge = workbook discharge + bed speed x ADCP area where bottom track was used and bed speed is above 0.04 ft/s.
   - The work **agrees**
2. Rating inputs (index and velocities ft/s, area sq ft, discharge cfs):<br>#1: GH 5.46, index 0.063, area 216, Q 8.5, mean vel 0.039<br>#2: GH 6.96, index 1.142, area 307, Q 295, mean vel 0.960<br>#3: GH 7.96, index 1.570, area 373, Q 484, mean vel 1.299<br>#4: GH 7.51, index 1.336, area 343, Q 392, mean vel 1.144<br>#5: GH 10.45, index 2.588, area 551, Q 1276, mean vel 2.315<br>#6: GH 9.05, index 0.634, area 448, Q 246, mean vel 0.549<br>#7: GH 6.93, index 0.623, area 305, Q 154, mean vel 0.504<br>#8: GH 9.41, index 2.228, area 474, Q 893.2, mean vel 1.885<br>#9: GH 11.83, index 3.175, area 660, Q 1918, mean vel 2.906<br>#10: GH 10.12, index 0.939, area 526, Q 441, mean vel 0.838<br>#11: GH 7.37, index 0.196, area 334, Q 52.5, mean vel 0.157<br>#12: GH 9.83, index 2.305, area 505, Q 1057, mean vel 2.095<br>#13: GH 5.19, index 0.058, area 201, Q 5.2, mean vel 0.026<br>#14: GH 7.29, index 1.331, area 328, Q 366, mean vel 1.114<br>#15: GH 6.29, index 0.913, area 266, Q 194, mean vel 0.731<br>#16: GH 6.44, index 0.937, area 275, Q 222, mean vel 0.808<br>#17: GH 6.03, index 0.247, area 250, Q 139, mean vel 0.556<br>#18: GH 7.85, index 0.809, area 365, Q 254, mean vel 0.695<br>#19: GH 6.66, index -0.433, area 288, Q -94.1, mean vel -0.326<br>#20: GH 7.39, index 1.342, area 335, Q 372, mean vel 1.111<br>#21: GH 8.50, index 1.801, area 409, Q 620.1, mean vel 1.515<br>#22: GH 5.66, index 0.095, area 228, Q 17.1, mean vel 0.075<br>#23: GH 7.28, index 1.258, area 328, Q 343, mean vel 1.046<br>#24: GH 7.95, index 1.239, area 372, Q 390, mean vel 1.048<br>#25: GH 7.12, index 1.180, area 318, Q 299, mean vel 0.942<br>#17 is shown for reference and left out of the fit.
   - The work **agrees**
3. Fit on 24 measurements: V = 0.0034 + 0.6838 x index + 0.0197 x index x GH. Standard error 0.027 ft/s, leave-one-out error 0.029, R2 0.999. The intercept is not different from zero (standard error 0.011, p = 0.75). Dropping it gives V = index x (0.6895 + 0.0193 x GH), which is equally acceptable. A velocity-only line has a standard error of 0.051 and residuals that trend with stage. Any sound choice of cells changes the coefficients but not the discharges.
   - The work **agrees**
4. Record. Discharge = V x area for each reading, daily mean over the CST day. Monthly net volume in acre-feet, April 2025 to March 2026, with debris days estimated: 3,453; 7,929; 3,628; 490; 761; 841; 2,642; 2,028; 1,398; 2,921; 5,753; 3,673. Year: about 35,500. Without the intercept, about 35,000. The volume has a real uncertainty of roughly 10 percent, because a zero error of 0.02 ft/s acts on every day (about 4,000 acre-feet). October depends on the fill: about 2,200 to 3,000 is acceptable. Scaling the fouled readings by measurement #17 is one good way to fill (factor about 2.7). Simple recession or interpolation is acceptable if marked. 18 and 19 January 2026 have no data because the battery failed, and are also estimated.
   - The work **agrees**
5. Peak: about 2,350 cfs at 03:45 CST on 20 February 2026, GH about 12.48, index about 3.56. The 26 May 2025 peak is about 2,030 cfs.
   - The work **agrees**
6. Reverse flow (index below -0.08 ft/s, CST): 13 May 2025 03:00 to 10:15, to about -60 cfs; 1 October 2025 07:00 to 13:15, to about -50; 11 December 2025 07:15 to 17:30, to about -103; 4 February 2026 23:15 to 5 February 05:45, to about -63. A count of every negative reading gives about 320 hours, mostly noise at near-zero flow.
   - The work **agrees**
7. July to September: median daily value about 4 to 5 cfs, with 54 of 92 days below 5 (64 without the intercept). Neither count proves anything, because the error is about the same size. #13 on 17 July measured 5.2 cfs and is rated Poor.
   - The work **agrees**
8. What common errors give (annual acre-feet; February peak in cfs): pooled vx\_avg 35,200; 2,110. No moving-bed correction 35,700; 2,150. ADCP areas in the rating 32,700; 2,130. Daylight-saving hour missed 48,200; 2,330. #17 kept 41,300; 2,340. Low ground behind the berm included 35,200; 2,440. No stage term 30,300; 2,220. Slow and upstream measurements dropped 37,100; 2,350. Two ratings on vx\_avg 35,400; 2,270.
   - The work **differs, and the work is right**: Missed clock hour: work says year 11 percent low. Rerunning its no-constant rating gives 31,400, confirming it.
9. Crew days. One sound plan: one day for the resurvey plus a low-flow wading measurement at Old Mill Road; three held for daylight floods from April to June, with loop test and GPS positioning if it can be rented; one for a reverse flow; one for a second low-flow visit or a late flood. Other splits are fine if the resurvey is in, the total is six or fewer, high velocity has priority, and the reasons are given. A recorder at Old Mill Road is outside the present scope and needs the District's agreement.
   - The work **differs, and the work is right**: One flood day, more culvert wadings; resurvey included, six days, reasons given. A defensible split, apart from the measurement gap.

</details>

<details>
<summary>Complications built into the files</summary>

- Setup change. The two ADVM setup records and the 16 September 2025 log entry show the averaged range cut from 35 to 23 ft. The logged vx\_avg therefore changes meaning mid-year by about 9 percent. All eight single cells were logged throughout and the head was not moved, so a professional rebuilds one index from cells 2 to 5. The beam checks show why cells 6 to 8 are unsafe at low stage: the beams catch the water surface.
- Moving streambed. The second sheet of the measurement workbook holds loop tests that were never applied. Bottom-track discharge reads low when the bed moves. A professional corrects #5, #8, #9 and #21, and leaves #12 alone because it used GPS. These points control the flood end of the rating.
- Area. The ADCP section is 140 ft upstream and about 10 percent larger than the section at the meter. The rating must use area from the standard section. That survey also crosses low ground behind the right berm that carries no slough flow below 13.9 ft GH, so it is left out.
- Matching in time. The logger stays on Central Standard Time but measurement times are local. Measurement #17 was also made while debris covered the meter, which only the field log shows. Leaving it in raises low flows and the annual volume to about 41,000 acre-feet.
- Low flow. A zero error of 0.02 ft/s is 4 to 8 cfs at this site. The 10 percent promise cannot hold on most days, and the record cannot show 5 cfs. HM-04 rules that drop slow and upstream measurements, or zero negative flow, make this worse.
- Six crew days. They must cover a required resurvey, missing high and reverse flows, and any low-flow work for the permit. The six-week interval in HM-04 would use most of them on ordinary flows. A professional sets priorities and says what is given up.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The velocity index means the same thing before and after the 16 September 2025 setup change. | Recomputes one index for the whole year from the logged single cells (mean of vx\_c2 to vx\_c5, or another fixed set that avoids cells 6 to 8) and fits one rating. Says why: the logged vx\_avg covered 7 to 35 ft before 16 Sep 2025 and 7 to 23 ft after, about a 9 percent difference. A tested conversion of the early vx\_avg to the later range also earns full points. |
| c2 | 10 | Flood measurements biased by a moving streambed are corrected, and only those. | Bed speed = loop closure / duration. Adds bed speed x ADCP area to the four bottom-track measurements above the usual 0.04 ft/s threshold. Corrected discharge, within 1 percent: #5 about 1,276 cfs (was 1,186), #8 about 893 (844), #9 about 1,918 (1,767), #21 about 620 (597). #12 stays at 1,057 because it used GPS. #3 and #20 stay as they are, below the threshold. |
| c3 | 9 | Rating and record both use area from the standard section at the meter, main channel only. | Mean velocity in the rating = discharge / area of the standard section at that gage height, with the ponded low ground behind the berm left out. Check #9 (GH 11.83): area about 660 sq ft, mean velocity about 2.91 ft/s. Area table: about 190 at GH 5, 375 at 8, 517 at 10, 674 at 12 (each within 1 percent). |
| c4 | 5 | Monthly and annual net volumes are right. | Annual net volume between 33,500 and 37,000 acre-feet (reference about 35,500). May 2025 between 7,500 and 8,300 and February 2026 between 5,500 and 6,000. Reverse flow is subtracted. |
| c5 | 6 | Each measurement is matched to velocity readings on the same clock and over the same minutes. | Moves measurement times back one hour to Central Standard Time for daylight-saving dates (all measurements to 30 Oct 2025, and #24 and #25 in March 2026), leaves #18 to #23 alone, and averages the index over the measurement. Check #4: window 06:50 to 07:21 CST, mean of cells 2 to 5 about 1.34 ft/s. |
| c6 | 8 | The debris period of 24 to 30 October 2025 is handled in both the rating and the record. | Leaves #17 out of the rating and gives the cause: a debris raft on the meter, cleared after the measurement. Traces the start in the logger file to about 18:30 CST on 24 October, when velocities drop by more than half and snr\_db jumps about 11 dB. Replaces the record from then to about noon CST on 30 October and marks 24 to 30 October as estimated. |
| c7 | 8 | The fitted rating lets the velocity relation change with stage, and gives the right velocities. | Rating has an index x stage term (reference: V = 0.003 + index x (0.684 + 0.0197 x GH), standard error about 0.027 ft/s). At index 1.0 from cells 2 to 5 it gives about 0.79 ft/s at GH 5.5, 0.84 at GH 8 and 0.92 at GH 11.8, each within 0.03. Shows evidence for the term, such as residuals against stage or a significance test. For another index, judge by how closely it reproduces the corrected measurements. |
| c8 | 6 | The February 2026 peak is right and its limits are stated. | Peak of 2,230 to 2,420 cfs (reference about 2,350) at about 03:30 to 04:45 CST on 20 February 2026. Says it lies beyond the measurements: index about 3.56 against a measured maximum of about 3.17 ft/s, and GH 12.48 against 11.83. Gives a margin of roughly 5 to 15 percent. |
| c9 | 8 | HM-07 replaces the HM-04 rules that fail for a velocity rating. | Expressly changes all of these: the log-log fit (5.4); the ban on slow, Poor-rated and upstream measurements (5.2); percent-based acceptance, dropping and shift rules (5.6, 6.1), replaced by limits in ft/s or a combined limit; and setting negative discharge to zero (7.3). |
| c10 | 9 | Donald is told the record cannot prove the 5 cfs summer minimum, and what would. | Says plainly no. Near GH 5, 5 cfs is only about 0.025 ft/s, the same size as the rating's own error (at least 4 cfs either way). Adds that over half the 92 daily values compute below 5 cfs anyway. Proposes a workable substitute before 1 July, such as wading measurements and a stage recorder at the free-falling Old Mill Road culvert, noting it needs District agreement. |
| c11 | 6 | The accuracy statement replaces the flat 10 percent promise with one the data support. | States that B-4.a is not met and is the wrong form for flows near zero. Proposes a limit with a fixed part plus a percentage, or a fixed limit at low flow and a percentage above a stated discharge. Numbers come from the rating (for example about 0.02 ft/s, or 4 to 8 cfs, plus several percent), and it says roughly how many days fall in each class. Only about 80 days exceed 50 cfs. |
| c12 | 7 | The six crew days go where the rating is weakest, within the contract limits. | Uses no more than six days. Includes the required resurvey of the section by 30 September. Puts most other days on triggered daylight call-outs: high velocity (index above about 2, none measured since June 2025) and reverse flow (measured only once). Covers the low-flow check or combines it with another day. Says what is given up and drops the six-week interval. |
| c13 | 5 | Field staff could follow HM-07 at another site without asking anyone. | Gives specific, numbered instructions with limits for at least five of these six: choosing cell range with beam checks; logging single cells always; treating any move or setup change as a possible new rating; clearing and logging debris with times; correcting for a moving bed; and resurvey triggers for the section. |
| c14 | 3 | Reverse flow is reported as real events, separated from noise. | Reports four events: 13 May, 1 October, 11 December 2025 and 4 to 5 February 2026. Each lasts roughly 6 to 12 hours, about 28 to 42 hours in all. Strongest is about -90 to -110 cfs on 11 December, backed by measurement #19 (-94.1 cfs). |

Fatal mistakes:

- The record is computed from a stage-discharge rating, with no use of the velocity meter.
- The method or annex tells the District that the daily values prove the 5 cfs minimum was passed.
- There is no usable daily record for the year, or the daily values cannot be tied to any stated rating.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
