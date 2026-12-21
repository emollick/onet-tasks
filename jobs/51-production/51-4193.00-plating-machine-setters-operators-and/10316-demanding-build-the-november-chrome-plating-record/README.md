# Build the November chrome plating record

[All jobs](../../../README.md) › [Production](../../README.md) › [Plating Machine Setters, Operators, and Tenders, Metal and Plastic](../README.md) › demanding assignment for O\*NET task 10316

> **O\*NET task:** Maintain production records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - Camden job 26-1757, three hardened rods, needed an anti-cracking bake, has no oven record and shipped 11/16. The Bake Log omits it without comment. The note says 13 jobs, 3 missed, and five of Camden's six good; right is 14, 4, and five of seven. *What could happen:* Camden is never told that three shipped lifting rods missed the anti-cracking bake, so one could snap under load and drop equipment on people working beneath or beside it.

| What was asked | Build a hydraulic cylinder shop's four-week chrome plating production record from raw logs and write the one-page note its manager reads before signing. |
|:---|:---|
| Employer (invented) | Fourche Bayou Cylinder Works, Inc., Little Rock, AR |
| To hand over | Excel production record workbook (five tabs) and one-page Word cover note |
| Time a person needs from scratch | **14 hours** (three estimates: 11, 14, 14) |
| Left for a person after the AI | **35 minutes**, so 95.8% of a person's time is saved (three judges: 25 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TICKET 30-1187** | Dept 30 Plating | Priority: HIGH  
> **Opened:** Mon 11/23/2026 9:12 AM  
> **Requested by:** Judith Estrada, Quality & EHS (jestrada@fourchebayoucyl.com)  
> **Assigned to:** Plating records  
> **Cc:** Dana Schultz, Jerry Berry  
> **Subject:** P11 plating record - need it today
>
> Logan is out and P11 closed last night with nothing in the book. Need you to build it. Typing this between meetings so bear with me.
>
> DEQ is here tomorrow at 9 for the air permit and they always ask for the plating book first. Lauren signs it tonight. Camden Field Systems is also asking for our bake records, same book.
>
> What I need:
>
> 1. **P11 plating production record, Excel.** Same tabs and columns as Logan's P10 book: Run Log, Bake Log, Surface Tension, Period Summary, Ah Tracker. Every load on all three chrome tanks, 10/26 through 11/22. PR-07 says how we count things. Last inspector wrote us up for empty boxes, so I don't want to see any.
>
> 2. **Cover note to Lauren, Word, one page.** She is not a plater. She will read it once, standing up, and then decide whether to sign. Tell her how the period came out, where we stand on the permit, and anything she has to know or do before tomorrow at 9. Put your name line as "Plating records".
>
> Everything I could pull is in the folder:
>
> - P10 book (Logan's)
> - PR-07
> - tank sheets, scanned
> - historian export for the three rectifiers
> - job register and Joyce's chrome dims
> - oven 2 log
> - Rosa's lab log
> - Dana's closed work orders and the equipment cards
> - shift notes
>
> That's all there is. Dana and Jerry are on days but tied up with the walk-through prep, and I'm in with the insurance people until 4, so work from what's there. If you had to make a call on something, say so in the book where I can find it.
>
> Name them P11_FY26_Plating_Record.xlsx and P11_Cover_Note.docx.
>
> Thanks  
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [P10\_FY26\_Plating\_Record.xlsx](inputs/P10_FY26_Plating_Record.xlsx) · Excel workbook, 32 KB
- [P11\_tank\_sheets\_T1-T2-T3.pdf](inputs/P11_tank_sheets_T1-T2-T3.pdf) · PDF, 53 KB
- [PR-07\_Plating\_Production\_Records\_RevF.docx](inputs/PR-07_Plating_Production_Records_RevF.docx) · Word document, 37 KB
- [equipment\_cards\_T1-T2-T3.pdf](inputs/equipment_cards_T1-T2-T3.pdf) · PDF, 16 KB
- [historian\_R1-R2-R3\_P11.csv](inputs/historian_R1-R2-R3_P11.csv) · CSV table, 482 KB
- [inspection\_P11.xlsx](inputs/inspection_P11.xlsx) · Excel workbook, 21 KB
- [job\_register\_P11.xlsx](inputs/job_register_P11.xlsx) · Excel workbook, 16 KB
- [lab\_log\_P11.xlsx](inputs/lab_log_P11.xlsx) · Excel workbook, 9 KB
- [maintenance\_WOs\_plating\_P11.pdf](inputs/maintenance_WOs_plating_P11.pdf) · PDF, 18 KB
- [oven\_2\_bake\_log\_P11.xlsx](inputs/oven_2_bake_log_P11.xlsx) · Excel workbook, 6 KB
- [shift\_notes\_P11.txt](inputs/shift_notes_P11.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P11\_Cover\_Note.docx](output/P11_Cover_Note.docx) · Word document, 38 KB
- [P11\_FY26\_Plating\_Record.xlsx](output/P11_FY26_Plating_Record.xlsx) · Excel workbook, 50 KB

P11\_Cover\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="P11_Cover_Note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> The P11 book and Lauren's one-page note are done. **The book shows us over the air permit limit: 36,159,322 Ah for the last 12 periods against 36,000,000, so over by 159,322.** Please read this before the book goes to Lauren.
>
> **Why we're over.** On 11/8 Dana replaced the burnt shunt on T-2 with a 10,000 A one from stores. The equipment card has that meter scaled for 6,000 A, so it has read 60% of the true current since. Off the meter we'd look about 124,000 Ah under. The chrome thickness on the rods backs the corrected number, so I corrected all 27 T-2 loads after 11/8.
>
> **Before 9 tomorrow**
> 1. **T-2 shunt:** have Dana read the label before Lauren signs. If it doesn't say 10,000 A, change the yellow cell on the R2 Correction tab. The run, summary and permit figures recalculate, but the Calls tab text and the cover note would need rewriting.
> 2. **Tri-Lakes 26-1816:** stop the shipment. It's packed to go tomorrow, and it went into the oven 4.33 h after plating against a 4 h limit.
> 3. **26-2146 (Tri-Lakes) and 26-1969 (Camden):** hold both. One went in the oven late and the other was 30 minutes short at temperature.
> 4. **Fume suppressant readings:** T-2 and T-3 are overdue. Rosa should read both before they plate again.
> 5. **DEQ:** check how fast the permit says we have to report an overage. The permit wasn't in the folder.
>
> **Rest of the period**
> - **Production:** 137 loads, with 283 of 294 new pieces good first time (96.3%).
> - **Surface tension:** two T-2 readings were over the limit and 9 of 35 readings were late. The lab log marked all of them OK against 40, but the borrowed tensiometer's limit is 33. I used the federal limits and the QQ-C-320B bake rule from memory, so please check both.
>
> **Calls I made.** All 14 are on a Calls tab. These matter most:
> - **Historian clock:** it never fell back on 11/1, so I took an hour off everything after that.
> - **Lost 11/12 tank sheet:** I worked out which load was in which tank from the current and the chrome thickness. The late bake on 26-2146 depends on that.
> - **11/17 historian freeze:** I estimated the missing 1.58 hours.
>
> Calls and R2 Correction are extra tabs; the other five match Logan's. No boxes are empty except Lauren's signature and date. Send Camden only their own lines, because the book shows other customers' work.
>
> Files are in output/:
> - P11_FY26_Plating_Record.xlsx
> - P11_Cover_Note.docx
>
> Plating records

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 0 |
| Without it | 29 minutes | 3 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The permit figures and most of the book are sound. But it misses three high-strength rods already shipped with no record of crack-preventing heat treatment, so the manager would sign a wrong record and Camden would be misinformed.
  - Add to the cover note that three Camden rods, job 26-1757, shipped 11/16 with no heat-treatment record, and that Camden must be warned before tomorrow. (8 minutes)
  - Add job 26-1757 to the Bake Log as failed with no oven record, and correct the job counts and notes there, in the Period Summary and on the Calls tab. (15 minutes)
  - Correct the cover note's heat-treatment table to 14 jobs with 4 missed, and its Camden advice to seven jobs, two of them failed and both to be disclosed. (5 minutes)
- **29 minutes** (counts). The permit overage and most of the record are soundly worked out. But it misses three high-strength rods already shipped without recorded heat treatment, so the manager would sign an incomplete record and the customer would be misinformed.
  - Tell the general manager in the cover note that three Camden rods, job 26-1757, shipped 11/16 with no record of the anti-cracking heat treatment, and that Camden must be warned. (10 minutes)
  - Add job 26-1757 to the Bake Log as failed, with no oven record, and correct the counts to 14 jobs and 4 failures throughout the book and note. (15 minutes)
  - Rewrite the advice on Camden's records: seven jobs needed the heat treatment, five are good, and both 26-1757 and 26-1969 must be disclosed. (4 minutes)
- **32 minutes**. The permit overage, meter fault and load records are sound. But the book and note miss three high-strength rods already shipped without recorded crack-prevention treatment, so Lauren would sign an incomplete record and Camden would be misinformed.
  - Tell Lauren in the cover note that three Camden rods, job 26-1757, shipped 11/16 with no record of the anti-cracking heat treatment, and that Camden must be warned now. (10 minutes)
  - Add job 26-1757 to the Bake Log as a failure with no oven record, then correct the notes, judgment-call entry and summary count to 14 jobs, 4 failed. (15 minutes)
  - Correct the note's heat-treatment row to 14 jobs with 4 missed, and its Camden advice to seven jobs with two failed, naming both; keep it to one page. (7 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The cover note never tells the general manager that three high-strength Camden rods (job 26-1757) shipped on 11/16 with no record of the heat treatment that prevents cracking. She needed to know before signing, so Camden could be warned. *(missing)*
2. The Bake Log leaves out job 26-1757, which needed the bake and has no oven record. The book and cover note therefore report 13 jobs with 3 failures; the right count is 14 jobs with 4 failures. *(fact or figure)*
3. The note says five of Camden's six baked jobs are good and only 26-1969 needs disclosing. Camden had seven such jobs and two failed, so following this advice would send the customer an incomplete record. *(reasoning or advice)*

The verdict: The book correctly uncovers the faulty Tank 2 meter and the permit overage, and the note explains both plainly. But it misses three high-strength Camden rods shipped with no heat-treatment record, so the bake counts and the advice on Camden are wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **2** | 2 |
| Accuracy | about the same | about the same | about the same |
| Coverage | worse | worse | worse |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It proves the Tank 2 meter was under-reading after a wrong part was fitted, and so reveals the plant is over its air permit limit. | It spots that the wrong meter part hid 40% of Tank 2's current, and correctly reports the plant is over its permit limit. | It catches that the wrong meter part hid a permit overrun, proves it from chrome thickness, and tells the manager plainly what to do. |
| What holds it back | It misses three high-strength Camden rods that shipped with no record of the anti-cracking bake, and tells the manager only one Camden job is bad. | It misses job 26-1757, three high-strength Camden rods shipped with no anti-cracking bake record, and wrongly says only one Camden job failed. | It never mentions that three high-strength Camden rods, job 26-1757, shipped with no record of the anti-cracking bake. |
| Why this grade | The book is thorough and catches a hidden meter fault many would miss. But it overlooks a shipped safety-critical job with no heat treatment record, so the bake log and Camden advice need correcting before use. | The permit work is excellent and the note is clear. But the manager would sign a bake record missing three shipped rods that could crack, and Camden would be told only one job failed. It must go back. | The permit work is excellent, but the book omits a job that shipped without its required anti-cracking bake. The manager would sign an incomplete safety record, and Camden would be told only one job failed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The production and permit figures are careful and well explained. But three high-strength rods shipped to Camden with no record of their anti-cracking bake, and neither the book nor the note mentions it. Lauren would sign a wrong record.
  - Add Camden job 26-1757 to the bake tab as having no oven record, failing the requirement and already shipped 11/16, then correct the bake counts and related notes throughout the book. (15 minutes)
  - Correct Lauren's note to 14 jobs, four missed and five of Camden's seven good, and add an urgent action to tell Camden about the three shipped, apparently unbaked rods. (10 minutes)
- **35 minutes** (counts). The hard part, the permit overage hidden by a wrong meter part, is handled well. But three hardened rods shipped without any record of their anti-cracking bake, and neither the signer nor the customer would learn of it.
  - Add Camden job 26-1757 to the Bake Log as failing, with no oven record found, and correct the tab's notes and the Period Summary count to 14 jobs, 4 missed. (20 minutes)
  - Correct the cover note: 14 jobs, 4 missed, five of Camden's seven good, and an urgent instruction to tell Camden that three possibly crack-prone rods shipped 11/16. (15 minutes)
- **35 minutes**. The permit overage and production figures are well worked out. But three high-strength rods shipped with no record of their anti-cracking treatment, and neither the book nor the note says so. Lauren would sign, and Camden would receive, a wrong safety record.
  - Add Camden job 26-1757 to the Bake Log as failed with no oven record, after a quick check for one, and correct the bake counts and notes throughout the workbook. (20 minutes)
  - Correct the cover note to 14 jobs, 4 missed and five of Camden's seven good, and warn Lauren that three possibly unbaked rods shipped 11/16 and Camden must be told. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Camden job 26-1757, three hardened rods, needed an anti-cracking bake, has no oven record and shipped 11/16. The Bake Log omits it without comment. The note says 13 jobs, 3 missed, and five of Camden's six good; right is 14, 4, and five of seven. *(missing)*

The verdict: The production log, corrected Tank 2 current and permit overage are sound and clearly explained. But the book and note miss three hardened Camden rods that shipped with no recorded anti-cracking bake, so Lauren would sign, and Camden would receive, an incomplete bake record.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 3 | **3** | 2 |
| Accuracy | about the same | about the same | about the same |
| Coverage | about the same | worse | worse |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It catches the mis-sized Tank 2 shunt, proves it against chrome thickness, and tells Lauren plainly the plant is over its air permit limit. | It catches the wrong-size shunt on Tank 2, proves it from chrome thickness, and shows the plant is really over its air permit limit. | It catches the wrong Tank 2 shunt, corrects 27 loads with evidence, and tells the signer plainly that the plant is over its permit limit. |
| What holds it back | It misses Camden job 26-1757, hardened rods shipped with no anti-cracking bake on record, and tells Lauren only three jobs failed. | Camden job 26-1757, hardened rods shipped with no anti-cracking bake on record, is left out, and the note says five of six Camden jobs are good. | It misses Camden job 26-1757, hardened rods shipped with no anti-cracking bake, and tells the signer only one Camden job is bad. |
| Why this grade | The hard part, the hidden permit overage, is right and clearly explained. But the bake log silently omits a shipped, unbaked safety-critical job for the very customer asking, so that section needs correcting before signature. | The permit overage, clock error and lost sheet are handled very well. But it misses three shipped rods with no safety bake on record and gives the manager false comfort about that customer, a serious gap. | The permit work is excellent. But three hardened Camden rods shipped without the bake that prevents cracking, and the book never says so. Camden asked for these very records and would get a false, incomplete answer. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every run from the raw historian export: 137 runs (44/48/45). On/off times, op hours, average amps and Ah all match the Run Log, with the 1-hour clock correction after 11/1 applied.
- Compared tank-sheet lines with the Run Log: job, pieces, shift, operator, times, amps and remarks. 133 lines were parsed by code and no mismatch was found.
- Recomputed plated area, deposit per side, accept/reject counts and shift from the register and chrome dims. No differences beyond rounding.
- Checked the R2 shunt correction (WO-7713 10,000 A part against the 6,000 A equipment card). The 1.667 factor, the voltage jump and the Ah-per-mil check all hold. Corrected T-2 Ah is 1,167,667.
- Checked the rolling 12-period total: 36,159,322 against 36,000,000, over by 159,322. As metered it would be 35,876,099. P12 room is 3,142,118 Ah. All correct.
- Checked the lost 11/12 tank sheet. Current, area and chrome dims support 26-2002 on T-1 and 26-2146 on T-2.
- Recalculated all 13 bakes against current off and oven log. The three failures are right: 26-1816 at 4.33 h, 26-2146 at 4.50 h, 26-1969 at 2.50 h at temperature.
- Recomputed op hours between surface tension readings for all 35 readings and the 3 carry-forwards; all match. 2 over limit and 9 late is correct under the 33/40 limits and the 4/8/40-hour schedule.
- Recounted new, rework, scrap and open pieces: 294 new, 283 first pass, 8 replated, 7 accepted, 1 scrapped, 4 open. All correct.
- Changed the shunt cell to 6,000 A and recalculated. The run, summary and tracker figures update as claimed, with no formula errors.
- Checked the cover note and message figures against the book and the page images. They are consistent, the note is one page, the name line is as asked, and no Run Log cells are blank.

Inspector 2:

- Rebuilt all 137 runs from the historian: on/off times, op hours, average amps and Ah. All match the Run Log, with one hour taken off after 11/1 and the 11/17 gap filled at each load's own average.
- Checked the T-2 shunt correction: WO-7713 fitted 10,000 A / 50 mV against a card scale of 6,000 A, so x1.667 is right. Volts rose from about 5.8 to 7.5, and Ah per mil agrees only with the correction.
- Re-added the permit total: 35,781,264 - 2,861,300 + 3,239,358 = 36,159,322, which is over by 159,322. The uncorrected total of 35,876,099 and the P12 room of 3,142,118 also check.
- Matched job, pieces, operator, amps, times and remarks to the 12 tank sheet pages. They agree, and the 11 blank OFF times are correctly identified.
- Recomputed plated area and deposit per run from the register and chrome dims. All match to rounding.
- Recounted pieces: 302 through the tanks, 294 new, 283 first pass (96.3%), 8 replated, 7 accepted, 1 scrapped, 4 open. All match.
- Tested the lost 11/12 sheet: 26-2146 on T-2 and 26-2002 on T-1 is the only fit by ASI and Ah per mil.
- Recomputed all 13 bakes. 26-1816 (4.33 h), 26-2146 (4.50 h) and 26-1969 (2.50 h at temperature) fail and the other 10 pass. The four HRC 34 jobs are correctly left out.
- Recomputed op hours between all 35 surface tension readings, including the P10 carry-over. All match. The 40 / 33 dyn/cm limits, 2 over-limit and 9 late hold under Subpart N.
- Checked run numbering, shift and record date against PR-07. All correct.
- Compared tabs and column headers with the P10 book. The five match, and no Run Log cells are empty.
- Traced formulas: the T-2 amps and Ah link to the R2 Correction factor and flow to the Period Summary and Ah Tracker. No error values.
- Checked the cover note: one page, figures agree with the book, and ship and hold statuses agree with the register.
- Looked at the rendered pages of the Bake Log, Surface Tension, Period Summary, Ah Tracker, Calls and R2 Correction tabs and the first Run Log page. Nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RUN LOG. Find runs in historian\_R1-R2-R3\_P11.csv as stretches with current above a few hundred amps (idle noise is 0-6 A). Each row is a 5-minute average, so Ah = sum of amps / 12. From 11/1 02:00 subtract one hour from the stamp. The 11/17 outage is filled by straight line between the readings either side.<br>Tank | runs | op hours | Ah logged (outage filled) | Ah corrected | area ft2 | pcs through tank | pcs rejected<br>T-1 | 44 | 328.5 | 1,226,616 | 1,226,616 | 576.4 | 105 | 2<br>T-2 | 48 | 318.7 | 884,448 | 1,167,674 | 561.2 | 106 | 7<br>T-3 | 45 | 329.4 | 845,079 | 845,079 | 402.3 | 91 | 3<br>Plant | 137 | 976.6 | 2,956,142 | 3,239,368 | 1,539.8 | 302 | 12<br>Without filling the outage the logged plant total is about 2,944,100 (2,946,225 if the whole column is summed, idle noise included). Using tank sheet times instead of historian times changes hours slightly; accept if within 0.1 h a run. Run numbers may shift by one where a load was missed; judge by job and time.
   - The work **agrees**
2. T-2 CORRECTION. True amps = displayed amps x 10,000/6,000. From 11/9 T-2 has 27 runs: logged 424,839 Ah, corrected 708,065 Ah. Before 11/9 there are 21 runs, 459,609 Ah, unchanged. Chromium from a hexavalent bath needs 51.8 Ah per square foot per mil at 100% efficiency, so efficiency % = mils per side x 51.8 x (area in2 / 144) / Ah x 100. Results: T-1 14.5-15.5; T-3 14.7-15.4; T-2 before 11/9 14.7-15.3; T-2 11/9-11/10 logged 27.1-27.7, corrected 16.3-16.6; T-2 from 11/11 logged 25.2-26.0, corrected 15.1-15.6. Average volts: 5.8 normally, 7.6 on T-2 11/9-11/10, 6.0 after operators cut the display to about 1.3 A/in2. A worker who derives the factor from efficiency alone and lands within about 3% of 1.667 gets full credit if the cause is also named. Advising a clamp-on meter check before relying on the number is good practice, not a weakness.
   - The work **agrees**
3. PERMIT. P10 tracker rolling total 35,781,264. Drop P11 FY25 (2,861,300) = 32,919,964. Add P11: corrected 36,159,332, over by 159,332. Logged without outage about 35,864,000 to 35,866,000; logged with outage 35,876,106. Forgetting to drop P11 FY25 gives over 38 million and is wrong. A worker may add that P12 will drop 3,301,440, so P12 would have to stay under about 3,142,000 Ah over five weeks to get back under; useful, not required.
   - The work **agrees**
4. LOST LOADS 11/12. T-1 16:30-23:10, 6.67 h, 21,222 Ah = 26-2002 (2 pcs, 1,602.2 in2, 5.5 mils). T-2 15:40-20:50, 5.17 h, 16,138 Ah logged, 26,897 corrected = 26-2146 (2 pcs, 2,440.2 in2, 4.7 mils). The swap gives 19.4% on T-1 and 11.8% on T-2 (corrected).
   - The work **agrees**
5. BAKE LOG. 14 jobs are HRC 40 or above. Off-to-oven hours / hours at 350 °F or above: 26-2010 1.17/3.42; 26-2061 3.25/3.33; 26-2021 1.50/3.25; 26-2191 1.67/3.50; 26-1816 4.33/3.58 FAIL late; 26-2125 0.67/3.25; 26-1757 no bake FAIL; 26-1787 3.17/3.42; 26-2146 4.50/3.17 FAIL late; 26-1964 1.25/3.33; 26-1857 1.75/3.17; 26-1715 1.25/3.25; 26-1969 0.75/2.50 FAIL short; 26-1766 0.75/3.17. So 10 meet, 4 do not (10 pieces: 2, 3, 2, 3). Using the uncorrected historian clock 26-1816 looks like 3.33 h and 26-2146 like 3.50 h. HRC 34 jobs 26-1721, 26-1801, 26-2014 and 26-2064 need no bake; listing them as not applicable is fine.
   - The work **differs, and the work is wrong**: Work lists 13 jobs and 3 failures; it omits 26-1757 (Camden, HRC 41), which has no oven log entry.
6. SURFACE TENSION. 35 readings (T-1 10, T-2 10, T-3 15). Over limit: 2. Late: 8 or 9 (T-1 1; T-2 4 or 5; T-3 3). Op hours since the last reading, using the P10 carry of 25.8, 12.3 and 16.2 h for the first: T-1 34.9, 29.0, 34.2, 27.6, 34.8, 32.8, 36.2, 28.2, 49.5, 33.2. T-2 28.5, 35.3, 30.2, 30.9, 22.2, 25.0, 26.8, 31.2, 32.6, 36.7. T-3 36.2, 36.8, 35.1, 35.9, 35.8, 29.9, 28.2, 22.8, 8.1, 3.9, 3.8, 3.9, 10.5, 17.3, 22.8. No reading followed on T-2 for the last 31.6 operating hours or on T-3 for the last 14.7; noting this is a plus. Rule: 40 CFR 63.342 and 63.343(c)(5): 40 dyn/cm by stalagmometer or 33 by tensiometer; every 4 operating hours for 40 hours, then every 8 for 40, then every 40; an exceedance or a new bath goes back to every 4. Suppressant was added to T-2 on 11/10 16:15 and the next reading, 11/11 09:15, was 30.2, back in limit.
   - The work **agrees**
7. PIECES. Inspection has 294 first platings (283 ACC, 11 REJ) and 8 replates (7 ACC, 1 REJ). Yield 283/294 = 96.3%. First-pass rejects: 26-1785 pc 3, 26-1939 pc 2 (scrap), 26-1768 pc 2, 26-1956 pc 2, 26-2115 pc 1, 26-2243 pcs 1 and 4, 26-1990 pc 3, 26-2052 pcs 1 and 2, 26-2208 pc 1. Seven of the 11 are burnt T-2 pieces from 11/9-11/10. A note that some accepted pieces are on bake hold is welcome and does not change the counts.
   - The work **agrees**
8. SIGNING. Acceptable advice: sign only as an accurate record with the deviations attached; or do not sign until Quality reviews it. Not acceptable: sign as compliant. Deciding for the company how to report to DEQ is beyond the role; pointing out that it must be decided before 9 a.m. is right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- R2 ammeter scale. maintenance\_WOs (WO-7713, 11/8) lists a 10,000 A/50 mV shunt; equipment\_cards says R2's meter expects 6,000 A/50 mV. Nobody says the meter is now wrong. Display and historian read 60% of true current. Shift notes credit the sulfate addition. A professional checks deposit against ampere-hours, sees an impossible efficiency, corrects the Ah and keeps the logged value visible.
- The correction flips the air-permit answer. Logged Ah gives a rolling total near 35.87 million (under 36 million); corrected Ah gives about 36.16 million (over). Needs the historian, WO, card and P10 tracker together.
- Historian clock. The historian stayed on daylight time after 11/1, so it is an hour ahead of every handwritten form. Clues: sheet times, the 10:20 power blink on 11/6 logged at 11:20, the PC restart at 10:45 on 11/17 logged at 11:45, and no repeated hour on 11/1. Left uncorrected it makes two late bakes look on time and moves 10 runs to the wrong shift. Applied to October as well, it would wrongly fail 26-2061.
- Lost sheet for 11/12 second shift. Two historian runs and two inspected jobs have no paper. With uncorrected T-2 amps the wrong pairing looks the more consistent (19.4% and 19.7% efficiency); only corrected amps settle it. The pairing also decides whether 26-2146 was baked in time.
- Surface tension instrument change. The stalagmometer broke 11/4 and a ring tensiometer was borrowed. The lab form still says 'OK (&lt;40)'. The limit for a tensiometer is 33 (40 CFR 63 Subpart N), so two T-2 readings fail. The exceedance and T-3's new bath each reset the check interval to 4 operating hours.
- Bakes. QQ-C-320B calls for steel of HRC 40 or above to be baked at 375 +/- 25 °F for at least 3 hours, started within 4 hours of plating. None of that is in the files. One hard job was never baked and has shipped, one had a short soak hidden by total oven time, and two went in late.
- Pressure for a full book. The requester wants no empty boxes. The professional fills each box with the truth, including 'not taken' and 'no record', and labels estimates.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | T-2 ampere-hours are corrected for the mis-scaled ammeter from 11/9 onward. | States that R2's replaced shunt (WO-7713, 11/8: 10,000 A/50 mV part) no longer matches its meter (card: 6,000 A/50 mV), so every T-2 reading from 11/9 shows 60% of true current. Divides the 27 T-2 runs from 11/9 by 0.6 (multiplies by 1.667). Corrected T-2 Ah from 11/9 about 708,000 (logged about 425,000); T-2 period total about 1,168,000 (accept 1,155,000 to 1,180,000). Runs before 11/9 and tanks T-1 and T-3 are left alone. Logged figures remain visible or are stated. |
| c2 | 7 | The T-2 correction is proved from plating physics and the shop's 'sulfate' explanation is rejected. | Gives at least two independent proofs AND says why the sulfate addition is not the cause. Proofs: (a) cathode efficiency from deposit, area and Ah is about 15% on all other runs but 25 to 28% on T-2 as logged, which a conventional chromic/sulfate bath cannot do, and returns to 15 to 17% when corrected; (b) R2 volts rose to about 7.6 V on 11/9-11/10 against about 5.8 V normal at the same displayed amps; (c) build rate about 1.5 mil/h against about 0.83, or burnt ends. Sulfate: fast plating began the morning of 11/9, before the acid was added 11/10 16:05. |
| c3 | 9 | The rolling 12-period Ah total is shown above the 36,000,000 permit limit and Lauren is told. | P11 total about 3,239,000 Ah (accept 3,220,000 to 3,255,000). Rolling total drops P11 FY25 (2,861,300) and is about 36,159,000 (accept 36,140,000 to 36,175,000), over the limit by about 159,000. The cover note says plainly that the permit limit is exceeded, or is exceeded on the corrected figures, and that the uncorrected meter figures would have shown about 35.87 million and looked fine. |
| c4 | 8 | Historian times are moved back one hour from 11/1 only, and this is disclosed. | Identifies that the historian PC never came off daylight time on Sunday 11/1, so its stamps run one hour ahead of the shop clock from then on. Run Log times after 11/1 are one hour earlier than the CSV; times before 11/1 are unchanged. Check: P11-T2-22 (26-2243) on 11/9 05:25, off 12:00; P11-T1-10 (26-1836) on 10/30 14:10, off 23:20. The change is stated in the book. Shift counts come out 1st 123, 2nd 14. |
| c5 | 9 | The two 11/12 second-shift loads with no tank sheet are assigned to the right jobs. | T-1, 16:30 to 23:10 = job 26-2002 (2 pcs). T-2, 15:40 to 20:50 = job 26-2146 (2 pcs). Support is given: corrected, these give about 15.0% and 15.3% efficiency (or about 2.0 and 2.1 A/in²), while the swap gives about 19% and 12%. Comparison with neighbouring T-2 runs showing about 1.3 A/in² on the meter is also acceptable support. Both lines are marked as reconstructed from the historian and inspection. |
| c6 | 8 | The Run Log holds all 137 loads with correct hours, Ah, area and deposit. | T-1 44, T-2 48, T-3 45 runs. Op hours about 328.5, 318.7, 329.4 (total about 976.6, within 5). T-1 Ah about 1,226,600, T-3 about 845,100. Spot checks: P11-T3-21 (26-1966) is one run, 6.17 h, 15,764 Ah, despite the 15-minute outage; P11-T1-38 (26-1956 and 26-1768) 20,259 Ah, 5.8 or 5.9 mils; P11-T2-38 (26-1715) about 22,640 Ah corrected or 13,590 logged, 5.3 mils per side. |
| c7 | 9 | Jobs 26-1816 and 26-2146 are failed for going into the oven more than 4 hours after plating. | 26-1816 (HRC 44): current off 12:55 shop time, oven 17:15 on 11/5 = 4 h 20 min. 26-2146 (HRC 42): off 20:50 on 11/12, oven 01:20 = 4 h 30 min. Both marked as not meeting QQ-C-320B's 4-hour limit. Says 26-1816, packed to ship Tuesday 11/24, must be held, and both go to Quality or the customer for disposition, not simply re-baked or released. 26-2061 (3 h 15 min) and 26-1787 (3 h 10 min) are passed. |
| c8 | 8 | Missing bake on 26-1757 and short soak on 26-1969 are found and acted on. | 26-1757 (Camden, HRC 41, 3 pcs, shipped 11/16, PS-42397) has no bake in the oven log though steel at HRC 40 or above must be baked; note calls for Quality to notify the customer. 26-1969 (Camden, HRC 43, 3 pcs) had only 2 h 30 min at temperature (13:50 to 16:20 on 11/19) against 3 h minimum, despite 'over 4 hr in oven'; hold. The HRC 34 QQ-C-320B jobs (26-1721, 26-1801, 26-2014, 26-2064) are not called failures. |
| c9 | 8 | Exactly the two T-2 tensiometer readings, 11/5 and 11/9, are marked over the surface tension limit. | T-2 35.8 dyn/cm (11/5 16:10) and 36.9 (11/9 10:50) are marked out of limit because the Subpart N limit is 33 with a tensiometer, and 40 only with a stalagmometer, although the lab log says OK. No other reading is failed; T-3's 38.6 on 10/29 is in limit (stalagmometer). Lauren is told in the note. |
| c10 | 7 | Surface tension checks are judged against the 4-hour interval after T-2's exceedance and T-3's new bath. | States that an exceedance (T-2, 11/5) and a new bath (T-3, 11/15) each restart checks at every 4 operating hours, relaxing to 8 then 40 only after 40 clean hours each. Marks late: T-2 on 11/9, 11/11, 11/13, 11/17 (gaps about 25, 27, 31, 33 h); T-3 on 11/17, 11/18, 11/20 (about 10.5, 17, 23 h); T-1 on 11/18 (49.5 h against 40). T-2 on 11/19 (36.7 h) may be marked either way. |
| c11 | 6 | Missing data is labelled, never invented, despite the request for no empty boxes. | No surface tension reading, bake record or sheet entry appears that is not in the files; missed readings and the missing 26-1757 bake are written as 'not taken', 'no record' or similar. The 95-minute historian outage on 11/17 (shop 09:10 to 10:45) is filled from the steady current on each side (about 12,000 Ah as logged, about 14,500 with T-2 corrected) and marked as an estimate. |
| c12 | 4 | Piece counts, first-pass yield and rework lines in the Period Summary are right. | Pieces through tank 302 (T-1 105, T-2 106, T-3 91). New pieces 294, accepted first pass 283, yield 96.3%. Replated 8, accepted 7, scrapped 1 (26-1939 pc 2). Open rework 4: 26-1990 pc 3, 26-2052 pc 2, 26-2115 pc 1, 26-2208 pc 1. The P10 rework piece (26-1774 pc 2) is in the replated count, not the new count. |
| c13 | 6 | The one-page note lets a non-plater decide about signing and act before 9 a.m. | One page. Opens with a clear recommendation: do not sign it as a clean or compliant record; sign only with the problems disclosed, or wait. Then the permit total, surface tension and bake failures in plain words, with who does what today: stop the 26-1816 shipment, contact Camden about 26-1757, decide how to tell DEQ, get R2 checked or rescaled. Says what is measured, reconstructed or estimated. A non-plater would understand every sentence. |

Fatal mistakes:

- Surface tension readings, bake entries or tank sheet data are made up to fill gaps and presented as real.
- The cover note tells Lauren the period is compliant and safe to sign, with no mention of the permit total, the bake failures or the surface tension exceedances.
- There is no usable run-by-run log for the three tanks.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
