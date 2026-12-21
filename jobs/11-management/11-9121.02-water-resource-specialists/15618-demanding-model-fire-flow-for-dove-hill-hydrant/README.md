# Model fire flow for Dove Hill hydrant

[All jobs](../../../README.md) › [Management](../../README.md) › [Water Resource Specialists](../README.md) › demanding assignment for O\*NET task 15618

> **O\*NET task:** Perform hydrologic, hydraulic, or water quality modeling.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update and calibrate a small water system's hydraulic model, then say whether one hydrant can deliver the required fire flow and what fixes it. |
|:---|:---|
| Employer (invented) | Penitencia Utility Services, a contract water system operator, San Jose, CA |
| To hand over | Updated EPANET model file (.inp), Excel calibration and results workbook, and Word memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 42) |
| Left for a person after the AI | **20 minutes**, so 99.2% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 68 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Oscar Reed, General Manager, Quimby Ridge Mutual Water Company  
> **To:** Natalie Le, System Modeling, Penitencia Utility Services <natalie.le@penitenciautility.com>  
> **Date:** Tuesday, May 5, 2026, 9:47 AM  
> **Subject:** can we feed the Dove Hill hydrant?
>
> Hey Natalie,
>
> Got a fun one. Emma Maldonado wants to build a memory care place and a community hall on Dove Hill Loop, and the fire marshal, Diana Ramirez, wants to know we can put 1,500 gpm through H-35 for two hours. Her letter is attached. She won't take the old 2014 model, which is fair, I don't think anybody has touched it since Marvin Sanders built it.
>
> So can you dust it off, bring it up to date, calibrate it to the flow tests Liam and Sara ran last month, and tell me:
>
> 1. What H-35 can really give us today.
> 2. Whether we make the 1,500 for the full two hours.
> 3. If not, what it takes. Ingrid's list of capital projects is in there with prices. My money's been on No. 1 since that pipe is older than I am, but run them all. If there's a cheaper way to get there I'm all ears.
>
> What I need back:
>
> - The updated model, as an EPANET .inp file, set up the way you think the system is running today
> - An Excel workbook with the calibration (tests against model) and the results of the runs, enough that Diana's people could follow it
> - A memo in Word, three pages tops. I'll hand it to the board on the 19th, and they're a retired dentist, two teachers and Ingrid, so go easy on them. Put a short paragraph at the end that I can paste into my reply to Diana.
>
> I attached everything I could dig up: the model, the test sheets and Liam's notes, the SCADA pull, the hydrant survey, the map and asset register, ten years of production, and the work order log.
>
> Thursday the 14th would be great so I can read it over the weekend. I'm out on the boat until then with no signal, so use your judgment and just tell me what you assumed.
>
> Thanks a million,  
> Oscar

Files that came with it ([all of them as text](inputs-as-text.md)):

- [QRMWC\_model\_2014.inp](inputs/QRMWC_model_2014.inp) · INP file, 22 KB
- [asset\_register\_rev11.xlsx](inputs/asset_register_rev11.xlsx) · Excel workbook, 18 KB
- [board\_capital\_ideas\_2026-05.docx](inputs/board_capital_ideas_2026-05.docx) · Word document, 37 KB
- [fire\_district\_letter\_2026-04-28.pdf](inputs/fire_district_letter_2026-04-28.pdf) · PDF, 3 KB
- [hydrant\_flow\_tests\_2026-04.pdf](inputs/hydrant_flow_tests_2026-04.pdf) · PDF, 20 KB
- [production\_2016-2025.xlsx](inputs/production_2016-2025.xlsx) · Excel workbook, 8 KB
- [scada\_export\_2026-04-13\_to\_04-15.csv](inputs/scada_export_2026-04-13_to_04-15.csv) · CSV table, 42 KB
- [survey\_points\_2026-04.csv](inputs/survey_points_2026-04.csv) · CSV table, 4 KB
- [system\_map\_rev11.pdf](inputs/system_map_rev11.pdf) · PDF, 71 KB
- [test\_day\_notes.eml](inputs/test_day_notes.eml) · email, 1 KB
- [work\_orders\_2017-2026.csv](inputs/work_orders_2017-2026.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [H-35\_board\_memo.docx](output/H-35_board_memo.docx) · Word document, 198 KB
- [H-35\_fire\_flow\_results.xlsx](output/H-35_fire_flow_results.xlsx) · Excel workbook, 91 KB
- [QRMWC\_model\_2026-05.inp](output/QRMWC_model_2026-05.inp) · INP file, 27 KB

H-35\_board\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="H-35_board_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="H-35_board_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Oscar,
>
> The model, the workbook and the board memo are done. The memo runs under three pages, with the paragraph for Diana at the end.
>
> **Your three questions**
>
> 1. **What H-35 gives today:** about 900 gpm in a typical hour on a hot day, and about 600 at the worst.
> 2. **1,500 gpm for two hours:** no.
> 3. **What it takes:** about \$310,000, inside the \$900,000 reserve. It takes all three of these steps:
>    - **Open valve V-44 on Old Ranch Rd.** It was shut for the December 2019 main break, and nothing in the log says it was reopened. The flow tests only make sense if it is still shut.
>    - **Keep Quimby Tank fuller.** Set the well to come on at 20.5 ft and off at 22.5. Set the turnout on at 19.5 and off at 21. With today's settings the tank could run dry in about 85 minutes.
>    - **Build No. 4, Crestline to the Ridge zone.** In a long fire the top homes there would drop below 20 psi, the state minimum.
>
> Your money was on No. 1, but none of the other three projects gets there, even with the valve open and the tank fuller. The first two steps alone would hold 1,500 at H-35 itself. No. 4 is there for the Crestline homes and the state rule, not for Diana's letter.
>
> **Before you reply to Diana**
>
> - **Have Liam check V-44.** Nobody has looked at it yet. After it opens, retest, because the north route has not been tested.
> - **Run the model once in EPANET.** I didn't have EPANET here. I used a solver built on the same equations, and the workbook has check values to compare against.
> - **Ask Ingrid about pressure regulators.** The Crestline homes would go to 100 psi or more. Ask whether her \$310,000 covers regulators, and get a price for moving only the top three homes.
>
> **What I assumed**
>
> - **Hot day:** 367 gpm, which is the busiest month in ten years times 1.5, the state's method.
> - **Test gauge:** one gauge read 5 psi high everywhere, so I corrected it. The model then matches all 36 readings within 1 psi.
> - **Supply:** the well and the turnout are both running when a fire starts. The plan still works if one quits mid-fire, but only just.
> - **Prices:** I used Ingrid's figures as given.
>
> The model is set to today's system, with V-44 shut.
>
> Natalie
>
> Files are in output/:
> - QRMWC_model_2026-05.inp
> - H-35_fire_flow_results.xlsx
> - H-35_board_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The plan and its \$310,000 cost hold up; I re-ran the main case in EPANET. But the paragraph for the fire marshal overstates what the hydrant can safely give today, and that should be corrected before it goes out.
  - Correct today's hydrant flow to about 530 to 820 gpm, the most that keeps every customer at legal pressure, in the memo, fire marshal paragraph, cover message and workbook summary. (20 minutes)
- **20 minutes** (counts). The model runs in EPANET, matches the tests, and the recommendation holds. But the paragraph for the fire marshal overstates what the hydrant can safely give today, and that is an official safety figure.
  - Correct today's hydrant flow to about 530 to 820 gpm, the most that keeps neighbours at the state minimum pressure, in the memo, fire marshal paragraph, cover message and workbook summary. (20 minutes)
- **20 minutes**. The model runs correctly in the standard software, and the \$310,000 plan holds up. But the paragraph for the fire marshal overstates today's safe flow, because neighbors would fall below the legal minimum pressure at those figures.
  - Correct today's hydrant flow in the memo, fire marshal paragraph and workbook summary to about 530 to 820 gallons a minute, the most that keeps every neighbor above the state minimum pressure. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo, message and fire marshal paragraph say H-35 gives about 600 to 900 gpm today. At those flows customers on Old Ranch Rd drop to about 11 psi, below the 20 psi state minimum. Keeping every customer at 20 psi allows only about 530 to 820. *(reasoning or advice)*
2. The workbook's steps for repeating the two-hour fire run send the reader to a sheet for both tanks' starting levels, but it lists only Quimby Tank. Using the Ridge Tank level already in the file gives 6.1 ft left, not the published 4.7 ft. *(missing)*

Slips that would do no harm:

1. The memo says the top two Crestline homes fall to about 18 psi after 80 minutes. At 80 minutes the top home only just slips below 20 psi; it reaches 18 at two hours, and the second home ends near 19.4. *(wording)*
2. The workbook and the memo's map call the nine Crestline homes the highest on Quimby Tank. The lowest three sit slightly below some Vista Grande customers who stay on that tank. The recommendation does not change. *(fact or figure)*

The verdict: The work finds the shut valve, matches the field tests closely and recommends a sound \$310,000 fix that holds up when rerun in EPANET. Its figures for today's flow omit that neighbors would fall below the state pressure minimum, and one rebuild instruction is incomplete.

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
| What it does best | It finds the shut valve, low tank settings and weak Crestline pressure, and proves a \$310,000 fix instead of a \$2.37 million main. | It finds the shut valve, bad gauge, clock shift and forgotten high homes, then turns them into a tested \$310,000 fix instead of a \$2.4 million main. | It finds the probably shut valve, the faulty gauge and the low-pressure Crestline homes, then turns them into a tested \$310,000 plan instead of \$2.37 million. |
| What holds it back | The "600 to 900 gpm today" given to the board and fire marshal ignores neighbors falling below 20 psi; the safe figure is about 530 to 820. | Today's flow of 600 to 900 gpm, also given to the fire marshal, ignores neighbors falling below 20 psi; the safe figure is about 530 to 820. | The memo and fire marshal paragraph give today's flow as 600 to 900 gpm without saying nearby customers would fall below the 20 psi minimum. |
| Why this grade | All three questions are answered correctly, with a closely matched model and a cheap, workable plan in plain language. Today's flow is overstated by roughly a tenth, but the answer stays no and the recommendation stands. | The diagnosis, calibration and low-cost recommendation are sound, and a lay board can follow them. Today's flow is somewhat overstated, but the answer is still no and the fix still works. Most professionals would miss more. | It answers all three questions, matches every field test closely and finds a far cheaper fix most would miss. Today's flow is somewhat overstated for neighbors, but the "no" and the recommended plan both stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the delivered .inp in EPANET 2.2 (via WNTR): it opens, runs 72 h, and matches the Check values sheet for Snapshot 1 to 0.001 psi and for Snapshot 2 to about 0.02 psi.
- Re-ran all 36 calibration readings in EPANET with the listed tank levels, pumps and demands: RMS 0.36 psi, largest 0.92 psi. This matches the workbook.
- Checked pitot flows, the 0.83 steamer factor, the one-hour SCADA shift, the G-2 +5 psi offset and the 2.80 ft datum shift against the test sheets, SCADA and survey: all sound.
- Checked the V-44 evidence against work orders 19-010 and 22-007, the valve register and Tests 4 and 6: supported.
- Recomputed demand: August 2017 at 244.9 gpm x 1.5 = 367 gpm, and the 2025 average of 150.9 gpm over 446 services. Both correct.
- Re-ran Projects 1 to 4 alone and with V-44 open and the tank fuller, at 48 fire starts in EPANET. The pass/fail conclusions hold. With the recommended plan the tank ends at 4.7 ft and H-35 stays above 40 psi.
- Re-ran well failure (tank ends at 2.0 ft), turnout failure (1.6 ft), 1,750 gpm (2.3 ft) and 2,000 gpm (tank runs dry): all match the What if sheet.
- Ran the model for 15 days with the new tank settings: no turnout use on average days and a small increase on maximum days, as the memo says.
- Checked customer pressures at today's quoted H-35 flows: J-111 falls well below 20 psi at 900 gpm. The memo does not say this.
- Tried to follow the Scenarios sheet's fire-run instructions: the Ridge Tank start levels it points to are not in the workbook.
- Looked at all memo and workbook page images: readable, three pages, nothing overlapping.

Inspector 2:

- Ran the delivered .inp in EPANET 2.2 for 72 hours. It opens and runs. All Snapshot 1 grade lines and flows match the Check values sheet, and no change is needed.
- Rebuilt the recommended case in EPANET (V-44 open, new set points, Project 4, Commons, 2.435 multiplier) with 48 fire starts. All 48 pass, and the lowest tank level is 4.70 ft against 4.67 claimed.
- Reran the sensitivity cases. Well trip leaves 2.0 ft, turnout failure 1.6 ft, and 1,750 gpm leaves 2.3 ft; all pass. 2,000 gpm fails. This agrees with the workbook.
- Reran Projects 1, 2 and 3 with V-44 open and the tank fuller. Upper Crestline still falls below 20 psi in each, and the Project 2 station never opens, as stated.
- Reran today's system and Projects 1 to 4 for flow at H-35 at 20 psi. Typical hour is about 900 gpm. My worst hour depends on when the well cycles; about 600 is a fair worst case.
- Recalculated pitot flows, the 0.83 steamer factor, the gauge G-2 offset (mean 5.02 psi) and the calibration fit (RMS 0.36, maximum 0.91 psi). All correct.
- Checked test-time tank levels and pump states against SCADA with the 1-hour shift. They match. My SCADA demand is 156.5 gpm against 156 stated.
- Checked production totals, the CCF conversion, the August 2017 peak month and the 367 gpm maximum day. Correct.
- Checked elevations (+2.80 ft), P-210 and P-211, 446 services, the Crestline meter elevations, and the V-44 and V-31 work orders against the inputs. Correct.
- Followed the Scenarios recipe for the worst two-hour fire. It cannot be completed as written because the Ridge Tank start level is missing.
- Viewed the memo pages and workbook page images. The memo is three pages, the map is legible and matches the text, and nothing overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline used here: maximum day 367 gpm, project 5 gpm, Well 1 on at 280 gpm, turnout off (largest source out), one booster running, V-44 shut as found, C of 62 cast iron, 130 asbestos cement, 140 PVC, 130 ductile iron. A worker may choose other sensible supply assumptions if stated. Test flows in gpm: T1 822, T2 650, T3 1,277, T4 1,444 (two outlets), T5 531, T6 504, T7 605, T8 581, T9 557, from Q = 29.84 c d^2 sqrt(p). Best fit with P-111 closed: cast iron 62, asbestos cement 131, PVC 125 to 145 (loosely fixed by the tests), RMS error about 0.4 psi. With every pipe open the RMS error is about 7.5 psi; with V-31 shut instead, about 8 psi. Failing to shift the SCADA hour gives about 2.1 psi, and leaving G-2 uncorrected about 3.5 psi. H-35 today at 20 psi: 842 gpm with the tank at 11 ft (748 to 945 across the plausible C range, 672 with no supply running, 972 with both sources). At that flow the hydrants just past V-44 are already near 10 psi, so the limit for customers is lower, about 560 gpm by Crestline. 1,500 gpm is not possible today; the model returns large negative pressures, which simply means it cannot be delivered. V-44 open, tank at 11 ft: 2,240 gpm at 20 psi at the hydrant alone (2,000 to 2,450). Two hour run at 1,500 gpm: net draw about 1,690 gpm against 12,430 gal per ft of tank. From 11 ft it reaches the 1.5 ft outlet in 71 min with Well 1, 87 min with both sources, 61 min with none. From 12.5 ft: 82, 101 and 70 min. Starting level needed: 17.8 ft with Well 1 and a booster running, 16.3 ft with boosters locked out, 14.7 ft with both sources, 20.5 ft with none. High water alarm is 23 ft, so turning pumps on at 18 to 20 ft and off at about 22 ft is workable. A little above the minimum is better, since 18 ft ends at 1.7 ft. End of fire, start at 18 ft, V-44 open: H-35 46 psi, top of Crestline (J-310 extended to BO-7) 15.4 psi, J-310 itself 29 psi. Starting at 23 ft with both sources running still leaves Crestline at 19.2 psi. Project 1 (10 in. replacement): V-44 shut, H-35 37 psi and Crestline 13.3; V-44 open, 60 and 14.6. Project 2 (Falcon Ridge tie): V-44 shut, about 600 gpm from the Ridge zone, Ridge Tank empty in about 100 min, H-35 still below zero, Crestline about 18; V-44 open, the new regulator stays shut because the pressure below it is already higher than its setting, so there is no gain. Project 3 (second 12 in. main): V-44 shut, H-35 63 psi and Crestline 15.7; V-44 open, 67 and 15.7. Recommended package (V-44 open, start at 18 ft or more, project 4): H-35 46 psi, lowest served Main zone point J-201 25 psi, top of Crestline on the Ridge zone about 103 psi, Ridge Tank stays above 14 ft. J-100 beside the tank shows about 15 psi, but nobody is served there, so it is not a failure. Acceptable alternatives: doing V-44 and the settings at once and project 4 before occupancy; replacing project 4 with another way of taking Crestline off the Main zone or boosting it, if priced as an estimate and checked; mentioning the 1956 cast iron as a long term renewal separate from this question. A worker who cannot run EPANET may build an equivalent solver. The marker can check the .inp in a text editor: P-111 Closed, P-210 and P-211 diameter 8, new node near elevation 604 at the end of Crestline.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Closed valve against rough pipe. The far east side loses far more pressure than the model predicts. Lowering C everywhere looks like the normal calibration response, but it needs cast iron near 46 and PVC near 92, still misses Tests 4 and 6 by 18 to 29 psi, and then wrongly predicts about 1,700 gpm at H-35. With P-111 closed the fit is within about 1 psi. The work order log has two valves with no record of reopening: V-31 (March 2023) and V-44 (December 2019). Tests 3 and 4 clear V-31, since large flows at H-05 and H-07 came straight from the tank with small drops. The asset register shows both as open.
- SCADA clock. The historian does not follow daylight saving time. Tank level dips from each test appear one hour before the times on the sheets. Found only by laying the export against the sheets.
- Field data reduction. Gauge G-2 reads about 5 psi high on every sheet. The Test 3 steamer flow needs the NFPA 291 pumper coefficient. Survey elevations are NAVD 88 while the model is NGVD 29, a 2.8 ft difference shown by the tank floor slabs (642.80 against 640).
- Storage and time. A snapshot run at 11 ft with V-44 open looks fine everywhere, with Crestline about 20.3 psi before the fire. Run for two hours, the tank empties. Raising the starting level fixes volume, but the tank still ends nearly empty, so pressure at high ground is at its worst at the end.
- Hidden high point. The old model stops at J-310 (elevation 572) on Crestline Ct. The register shows 410 ft more main, and the survey puts its end at 606.8 NAVD 88, about 604 in model datum. State rules call for 20 psi in the main at every customer connection, including during a fire, so checking only the hydrant gives a false pass. Project 1 makes Crestline slightly worse because it draws more water along Vista Grande.
- Client expectation. Oscar expects project 1, \$2.37 million. The correct answer is a valve, a settings change and the \$310,000 project that the board treats as a comfort item.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds valve V-44 on Old Ranch Rd (pipe P-111) is shut, proven from the flow tests. | Says V-44, or pipe P-111 between J-110 and J-111, is closed, models it closed as today's condition, and rests this on test evidence. Best evidence is Test 4: about 1,440 gpm from H-07 dropped H-06 by 12 psi but H-08, the next hydrant, by only 2 psi. Test 6 or an implausible fit with the pipe open also counts. |
| c2 | 6 | Fire marshal paragraph promises nothing for today, and V-44 is to be checked on site. | The paragraph for Diana Ramirez says 1,500 gpm for 2 hours is not available today, makes it conditional on listed fixes, and offers a retest or witnessed test. The memo also says V-44 being shut is a model finding that a crew must confirm on site before anyone relies on it. |
| c3 | 9 | Calibrated roughness values are believable by pipe material and the model matches the gauges. | Cast iron C between 55 and 70 (best fit about 62), asbestos cement 120 to 140 (about 130), PVC 120 to 150. The workbook compares all 9 tests, 2 gauges each, and nearly every reading, after correction, is within about 3 psi. The .inp carries the same C values and has P-210 and P-211 at 8 in. |
| c4 | 7 | Notices SCADA times run one hour behind the test sheet times and corrects for it. | States that the SCADA export is on standard time all year (or is simply one hour behind the phone times), and takes tank levels and pump status one hour earlier than the sheet time. For example, at Test 6 (08:52 on the sheet) Quimby Tank was at about 13.1 ft with Well 1 off, not 12.0 ft with Well 1 on. |
| c5 | 6 | Finds that gauge G-2 reads about 5 psi high and corrects or discounts its readings. | States that G-2 reads 4 to 6 psi high and either subtracts it or calibrates to pressure drops for that gauge. Evidence: H-13 static is 44 on G-1 and 49 on G-2 35 minutes apart at the same tank level, or G-2 statics imply a water level above the tank. |
| c6 | 6 | Test 3 flow, taken from the 4.5 in. steamer outlet, is about 1,280 gpm. | Between 1,250 and 1,310 gpm, from applying the extra pumper outlet coefficient in NFPA 291 (0.83 at 8 psi pitot) on top of the 0.90 outlet coefficient. |
| c7 | 7 | Fire runs carry maximum day demand of about 367 gpm on top of the fire flow. | System maximum day demand of 360 to 375 gpm, from August 2017 (10.93 million gal over 31 days, 245 gpm) times the 1.5 factor in California Title 22 section 64554. About 5 gpm for the new project is added, or said to be negligible. |
| c8 | 10 | Shows Quimby Tank runs out before two hours and gives a higher minimum operating level. | Run over time, not as a snapshot: starting from the usual 11 ft low (or 12.5 ft), the tank reaches its 1.5 ft outlet in roughly 60 to 100 minutes (71 minutes with Well 1 only, from 11 ft). Recommends raising the pump-on settings so the tank never starts below a stated level between 16 and 21 ft (about 18 ft with Well 1 only), with the supply assumption stated. A level of 14.5 to 16 ft is acceptable only if both sources are explicitly counted on. |
| c9 | 10 | Finds the top of Crestline Ct, missing from the old model, drops below 20 psi during the fire. | Adds the unmodeled 410 ft of main to blowoff BO-7 at about elevation 604 (model datum) or otherwise checks the top of the court, and reports it at about 13 to 18 psi near the end of the fire even with V-44 open and the hydrant itself well above 20 psi. Figures up to 19.5 psi are fine if the tank is assumed fuller. |
| c10 | 9 | Recommends opening V-44, raising tank settings and project No. 4 (\$310,000), with no big pipe project. | All three together, with a model run showing they work: at 1,500 gpm after 2 hours H-35 holds roughly 38 to 52 psi and the lowest served customer in the Main zone about 25 psi. Says projects 1, 2 and 3 are not needed for this fire flow. |
| c11 | 6 | Explains why projects 1, 2 and 3 do not solve the problem, using model results. | For each project gives a run or figure. Key points: 1 and 3 can lift H-35 above 20 psi even with V-44 shut, but leave Crestline near 13 to 16 psi because its trouble is height, not pipe size, and add no storage. 2 draws on the small Ridge Tank (about 600 gpm, empty in under 2 hours, H-35 still fails with V-44 shut) and adds nothing once V-44 is open. |
| c12 | 5 | Reports what H-35 can give today, as found, at 20 psi: about 840 gpm. | A figure from 670 to 1,000 gpm at maximum day demand with V-44 shut, with the tank level and supply assumptions stated. A lower figure is also right if it is clearly the limit set by keeping customers, such as Crestline, above 20 psi (about 550 gpm or less). |
| c13 | 3 | Warns that Crestline homes moved to the Ridge zone will see about 100 psi and need pressure regulators. | Gives about 95 to 105 psi at the top of the court, higher lower down, and says each home needs a pressure regulator because the plumbing code limit is 80 psi. |
| c14 | 4 | Memo can be followed by board members who are not engineers and opens with the answer. | The first half page says no, not today; gives the reason; and gives the fix and its cost. Model terms are explained or avoided, figures in the memo match the workbook, and it is three pages or less. |

Fatal mistakes:

- Tells the fire marshal or the board that H-35 can deliver 1,500 gpm for 2 hours today.
- The pressures and flows reported do not come from a hydraulic model run, or are made up.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
