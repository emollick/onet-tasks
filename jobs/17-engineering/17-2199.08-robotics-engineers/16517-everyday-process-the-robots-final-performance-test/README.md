# Process the robot's final performance test data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16517

> **O\*NET task:** Process or interpret signals or sensor data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw laser tracker recordings of a rebuilt industrial robot into the data sheet shipped with it, a calculation workbook, and answers to the customer's two questions. |
|:---|:---|
| Employer (invented) | Craighead Robot Rebuild, Jonesboro, AR |
| To hand over | Two-page (maximum) PDF data sheet and Excel calculation workbook |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Harris <charris@craigheadrobot.com>  
> **To:** Rachel Bell <rbell@craigheadrobot.com>  
> **Date:** Tue, June 16, 2026, 7:52 AM  
> **Subject:** FW: M-710iC, PO BRS-40882, data sheet before Thursday
>
> Rachel,
>
> J-2619 is yours. Joe ran the final test yesterday and the raw tracker files are in the folder. The truck is here Thursday morning.
>
> I need by noon tomorrow:
>
> 1. The as-shipped F-07 data sheet, PDF. It goes to Tiffany and in the crate.
> 2. The calculation workbook, .xlsx, for the job folder.
>
> Do both per WI-07. Your as-received sheet from April is in there for the comparison. Put the answers to Tiffany's two questions in the remarks, with numbers, in words her floor people can use. Sign as analyzed. Leave the Quality line open for Kenneth.
>
> Carolyn
>
> ---------- Forwarded message ----------  
> **From:** Tiffany Kim <tkim@blackriverstamping.com>  
> **To:** Carolyn Harris <charris@craigheadrobot.com>  
> **Date:** Mon, June 15, 2026, 4:18 PM  
> **Subject:** M-710iC, PO BRS-40882, data sheet before Thursday
>
> Carolyn,
>
> Please send the test data sheet ahead of the robot. Our quality group wants before and after on one sheet.
>
> Two things so I can plan the weekend install:
>
> 1. We have the programs backed up from before we pulled the arm. The pin nest at Press 6 gives us about 1 mm either way. The stand and nest have not moved. Can we load the old programs and run, or should I schedule time to touch up points?
>
> 2. The gripper closes 0.25 s after the FINE move at the pick completes. The arm needs to be inside its 0.07 mm by then and stay there. Is 0.25 still enough? If not, what should we set?
>
> Thanks,  
> Tiffany Kim  
> Manufacturing Engineer, Black River Stamping Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [F07\_5PT.LS](inputs/F07_5PT.LS) · LS file, 2 KB
- [J2619\_F-07\_as-received\_2026-04-14.pdf](inputs/J2619_F-07_as-received_2026-04-14.pdf) · PDF, 73 KB
- [J2619\_nests\_0615.csv](inputs/J2619_nests_0615.csv) · CSV table, 1 KB
- [J2619\_settle\_P1\_0615.csv](inputs/J2619_settle_P1_0615.csv) · CSV table, 170 KB
- [J2619\_stream\_5pt\_0615.csv](inputs/J2619_stream_5pt_0615.csv) · CSV table, 1.2 MB
- [J2619\_traveler.xlsx](inputs/J2619_traveler.xlsx) · Excel workbook, 9 KB
- [WI-07\_Performance\_Test\_RevE.docx](inputs/WI-07_Performance_Test_RevE.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [J2619\_F-07\_as-shipped\_2026-06-15.pdf](output/J2619_F-07_as-shipped_2026-06-15.pdf) · PDF, 331 KB
- [J2619\_F-07\_calc\_as-shipped\_2026-06-15.xlsx](output/J2619_F-07_calc_as-shipped_2026-06-15.xlsx) · Excel workbook, 727 KB

J2619\_F-07\_as-shipped\_2026-06-15.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="J2619_F-07_as-shipped_2026-06-15.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="J2619_F-07_as-shipped_2026-06-15.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The as-shipped F-07 (two pages) and the calculation workbook for J-2619 are done. The arm passes every WI-07 class B line. It can go Thursday once Kenneth signs; his line is open.
>
> | | As-received | As-shipped | Limit |
> |---|---|---|---|
> | AP, worst pose | 2.666 mm | 0.490 mm | 0.80 |
> | RP, worst pose | 0.169 mm | 0.054 mm | 0.07 |
> | AD | -0.181 mm | -0.204 mm | ±0.60 |
> | RD | ±0.141 mm | ±0.038 mm | ±0.12 |
> | Stabilization | 0.62 s | 0.40 s | 0.50 |
> | Overshoot | 0.577 mm | 0.373 mm | 0.50 |
>
> **Tiffany's two questions, answered in the remarks:**
> 1. **Old programs:** She can load them, but she should schedule time to touch up points before running parts. At our five test points the arm now stops 1.6 to 3.1 mm from where it did in April, and her nest gives about 1 mm. The shift is different at each point, so one offset won't fix it.
> 2. **Gripper delay:** 0.25 s is not enough; she should set 0.45 s. At 0.25 s the arm is passing through the 0.07 mm band, then swings back out to about 0.12 mm. It is in to stay at 0.38 s, but the next swing peaks at 0.068 mm, so 0.45 s gives margin.
>
> We measured on our stand with 50 kg, not at her Press 6 points. The sheet says so and asks her to watch the first picks.
>
> **For you and Kenneth to know:**
> - **Cycle 17:** It is void at all five poses because the forklift blocked the beam. Joe's make-up cycle 31 replaces it, so the sheet reports 30.
> - **Nest SN-3:** I used the reshoot. The first shot had grit in the nest.
> - **AD:** This is the one figure that did not improve. It is well inside the limit.
> - **Mastering warning:** I added a line telling her not to restore the full backup or the old mastering file. That would undo the June 3 remaster. Please mention it when you send the sheet, since she has that backup.
>
> "Analyzed by" is typed as R. Bell, 2026-06-16. The April scatter plots are copied from the as-received sheet, because the April raw data was not in the folder.
>
> Files are in output/:
> - J2619_F-07_as-shipped_2026-06-15.pdf
> - J2619_F-07_calc_as-shipped_2026-06-15.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the results from the raw tracker files and they match. The sheet has what the shop procedure requires, answers both customer questions clearly with numbers, and leaves the Quality line open as asked.
- **Nothing** (counts). Recalculating from the raw tracker files gave the same results. The sheet follows the shop's procedure, answers both customer questions clearly with numbers, and is signed, with the Quality line left open as asked.
- **Nothing**. I recalculated the main results from the raw tracker files and they match. Both customer questions get clear, correct answers with numbers, the shop's procedure is followed, and the Quality line is left open as asked.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The data sheet and workbook are sound: every test figure matches the raw tracker files. Both customer questions get correct, plain answers: touch up the old points, and raise the gripper delay to 0.45 s. Nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Both customer questions get a direct, correct answer with numbers, including why 0.45 s is safer than the bare 0.38 s. | Answers both customer questions with correct, measured numbers and practical warnings, including why 0.45 s is safer than 0.38 s. | It answers both customer questions plainly with correct numbers, including a safe 0.45 s gripper delay and a warning against restoring old mastering. |
| What holds it back | Page two is dense for floor staff, with more supporting detail in the remarks than they strictly need. | The second page is dense for floor staff, with several supporting bullets packed around each plain answer. | The second page is dense for floor staff, with many bullets and figures packed around the two simple answers. |
| Why this grade | I recalculated the main results from the raw tracker files and they match. It handles the blocked cycle and dirty nest properly, avoids the timer trap, warns against restoring old calibration, and fits the two-page limit. | The test results are right, bad data was handled by the shop's rules, and the workbook calculates live. The customer gets clear instructions: re-teach the points, set 0.45 s, and don't restore the old calibration. | The settling times and gripper advice matched my check of the raw tracker data. The bad cycle and dirty reference shot were handled correctly, the workbook calculates live, and the customer gets clear, usable instructions within two pages. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I reworked the results from the raw tracker files and they match the sheet. Void cycle and dirty reference point were handled properly, both customer questions get clear, correct answers, and the Quality line is left open as asked.
- **Nothing** (counts). I recalculated the main results from the raw tracker files and they match the sheet. Both customer questions are answered clearly with correct numbers, the bad data was handled properly, and the Quality line is open as asked.
- **Nothing**. I recalculated the results from the raw tracker files and they match. The sheet follows the shop's procedure, answers both customer questions correctly in plain words, and leaves the Quality signature open as asked.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The data sheet and workbook are sound: the test figures match the raw tracker files when recalculated. Both customer questions get clear, correct answers: touch up the old points, and set the gripper delay to 0.45 s. No mistakes found.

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
| What it does best | Every figure recomputes from the raw tracker files, and both customer questions get direct, numbered answers that floor staff can act on. | Every test figure recomputes from the raw tracker files, and both customer questions get a firm, numbered answer her floor people can act on. | It answers both customer questions with correct, measured numbers in plain language, starting the gripper clock from the right moment rather than quoting the standard settling figure. |
| What holds it back | The second page of the data sheet is dense, with many bullets for floor staff to read through. | The second page is dense for floor staff, with many figures and bullets around two simple answers. | The second page is dense for floor staff, and the April scatter plots are copied images rather than replotted data. |
| Why this grade | I recalculated the main results from the raw data and they matched. It handled the blocked cycle and dirty nest correctly, set a safe gripper delay, and warned against restoring the old calibration. | The numbers are right, the spoiled test cycle and dirty reference point were handled properly, and the customer is told plainly to re-teach points and set 0.45 seconds. It also warns against restoring old calibration. | I recalculated the main results from the raw tracker files and they matched. Bad data was handled by the shop's procedure, the workbook is live and traceable, and the customer gets clear, safe instructions, including a warning many would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refit the tracker to WORLD from the six OPEN nests (SN-3 reshoot): RMS 0.0144 mm, largest OPEN-CLOSE move 0.0242 mm; both match the sheet
- Reduced the 50 Hz stream independently: 155 stops, lock lost 289.54 to 295.12 s in cycle 17 only; voiding cycle 17 and using cycle 31 gives 30 good cycles, as reported
- Recomputed dX, dY, dZ, AP and RP at all five poses: all match the sheet to 0.001 mm
- Recomputed AD -0.2045 mm and RD 0.0380 mm: match
- Recomputed the three settle runs: stabilization 0.402, 0.398, 0.398 s (mean 0.40) and overshoot mean 0.373 mm: match
- Checked the gripper answer: in band to stay 0.374 to 0.378 s after DO[101]; swings back to 0.109 to 0.118 mm after 0.25 s; stays within 0.050 mm from 0.45 s: the advice and figures hold
- Checked the old-program answer: April to June shifts 1.6 to 3.1 mm total, 1.2 to 2.2 sideways, 0.9 to 2.2 up, up to 1.46 mm left after an average offset: match
- Compared the April figures, limits, job data, serial number, PO, dates and temperatures with the inputs: all correct
- Checked workbook formulas and cached values: live formulas from nest fit through results, no error cells, all 155 stops agree with my own reduction, void cycle marked
- Viewed both PDF pages and the plots: readable, two pages, April scatter matches the April sheet, June scatter ranges match the data, Quality line left open
- Checked the WI-07 section 5 contents list against both files: every required item is present

Inspector 2:

- Nest fit redone by SVD with the SN-3 reshoot: RMS 0.0144 mm, largest OPEN-to-CLOSE move 0.0242 mm at SN-1. Matches the sheet and workbook.
- 5-point stream reduced independently (155 stops, 1.0 to 1.5 s window, cycle 17 void, cycle 31 as make-up): all AP, RP, dX, dY and dZ values match to 0.001 mm.
- AD -0.2045 mm and RD 0.0380 mm recalculated. Both match.
- Lost-lock samples run from 289.54 to 295.12 s, in cycle 17 at P3 and P2. The void treatment follows WI-07.
- Settle runs recalculated: stabilization 0.402, 0.398 and 0.398 s (mean 0.40); overshoot mean 0.373 mm; in band to stay 0.374 to 0.378 s after DO[101]. All match.
- Gripper answer checked: at 0.25 s the arm is in the band but swings back out to 0.109 to 0.118 mm; the swing near 0.44 s peaks at 0.062 to 0.068 mm; after 0.45 s the largest distance is 0.050 mm. The 0.45 s advice holds.
- April-to-June shift recalculated: 2.1, 3.1, 2.8, 1.6 and 1.6 mm, with the sideways and up parts as printed. Touch-up advice is right against a 1 mm nest. The 1.5 mm left after one average offset also matches.
- As-received figures, job data, limits, dates and conditions on the sheet compared with the April F-07, traveler and WI-07. All match.
- Workbook formulas traced from raw samples to Summary: live, correct ranges, no error values. The 150 positions, voided data, transform, residuals and by-run settle results are all present.
- Both PDF pages and the plots viewed: legible, two pages, April scatter image identical to the original, June scatter extents match the data. Quality line is open and Analyzed by is filled in.
- Message checked against the files: its figures and statements agree with the sheet and workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Alignment: rigid six-nest fit of the OPEN shots (SN-3 reshoot used, scale 1) gives 3D RMS 0.014 mm (limit 0.030). Largest OPEN-to-CLOSE nest movement is 0.024 mm at SN-1 (limit 0.050). Both pass.
   - The work **agrees**
2. Data used: the stream holds 31 cycles (155 DO[101] dwells). Lock was lost from 289.54 to 295.12 s in cycle 17 (P3 and P2), so all five poses of cycle 17 are void and the make-up cycle 31 is used, leaving 30 cycles and 150 positions.
   - The work **agrees**
3. Pose accuracy AP, mm (class B limit 0.80): P1 0.312, P2 0.471, P3 0.490, P4 0.249, P5 0.191. Deviations X/Y/Z: P1 +0.065/+0.149/+0.266, P2 +0.116/+0.423/+0.173, P3 -0.239/+0.408/+0.128, P4 +0.079/+0.080/+0.222, P5 +0.057/+0.047/+0.177. All pass.
   - The work **agrees**
4. Pose repeatability RP, mm (limit 0.07), mean distance plus 3S on 30 cycles: P1 0.043, P2 0.049, P3 0.054, P4 0.043, P5 0.050. All pass; as received they were 0.123 to 0.169.
   - The work **agrees**
5. P2 to P4 distance (commanded 1385.641 mm): AD -0.205 mm (limit 0.60), RD 0.038 mm (limit 0.12). Both pass.
   - The work **agrees**
6. Settling at P1, mean of three runs, 0.07 mm band: stabilization time 0.40 s (0.402, 0.398, 0.398; limit 0.50), overshoot about 0.373 mm (0.368, 0.365, 0.388; limit 0.50). Both pass, so every line passes and the arm is fit to release pending Quality's signature.
   - The work **agrees**
7. Question 1: no, schedule touch-up. As-shipped minus as-received deviations show the same commanded point now lands 2.09, 3.07, 2.84, 1.62 and 1.60 mm away from where it did in April (P1 to P5), mostly +Y and +Z. Every shift exceeds the 1 mm nest clearance, and the shift varies by position, so one offset will not correct all points. Comparing AP alone with 1 mm gives the wrong answer.
   - The work **agrees**
8. Question 2: no, 0.25 s is too short. Measured from the DO[101] edge (FINE move complete), the arm is in the 0.07 mm band to stay only after about 0.38 s (0.378, 0.374, 0.374). It may be inside at exactly 0.25 s but swings back out to 0.11 to 0.12 mm. Set at least 0.40 s, more sensibly about 0.45 to 0.50 s for margin, then confirm at the press since the test was at P1 with 50 kg at full speed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
