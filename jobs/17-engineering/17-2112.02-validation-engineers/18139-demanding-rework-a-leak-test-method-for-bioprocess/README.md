# Rework a leak test method for bioprocess bags

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Validation Engineers](../README.md) › demanding assignment for O\*NET task 18139

> **O\*NET task:** Resolve testing problems by modifying testing methods or revising test objectives and standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fix a failing pressure leak test for single-use bioprocess bags by revising the method, defect targets and limits, then explain the decisions. |
|:---|:---|
| Employer (invented) | Arcade Creek Bioprocess Products, Inc., Sacramento, CA |
| To hand over | Revised test method (Word), limits workbook (Excel) and two-page memo (Word) |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **1 hour 45 minutes**, so 95.4% of a person's time is saved (three judges: 1 hour 30 minutes, 1 hour 45 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket VAL-2291: Rework TM-0412 (pressure decay leak test) for LT-04**
>
> | | |
> |---|---|
> | Opened by | Lori Wong, Validation Manager |
> | Site | Arcade Creek Bioprocess Products, Sacramento |
> | Opened | Monday, January 12, 2026 |
> | Needed by | Wednesday, January 21, 2026 |
> | Priority | High |
>
> Good morning, and thank you for picking this one up. I know it lands on a full desk.
>
> The January challenge runs on LT-04 did not go the way we hoped, and I have stopped the qualification until the test itself is sorted out. I'd like you to take the method, the limits and, where it's justified, the target the test is held to, and bring back a version we can qualify and then live with. LT-04 takes over all bag leak testing on March 2. LT-03 is covering release until then.
>
> Everything I have is in the folder: the current method, Rosa's run log, the December bag data, the product requirements, our procedure for test methods, the ingress report, station and calibration papers, Luis's load sheet and Friday's email thread. People made several suggestions in that thread. They all meant well, and each one deserves a straight answer.
>
> Please send me three things:
>
> 1. **TM-0412 Rev D (.docx).** The complete method, ready to go for signature, covering every part number in PRS-021. If a part number should be tested some other way, say so in the method.
> 2. **A workbook (.xlsx)** with the settings and limits for each part number and the workings behind them, so Nancy's group can follow each number back to the data.
> 3. **A memo (.docx), two pages at most,** from you to me and Nancy Ferguson in Quality, for the review board on Thursday, January 22. Tell us why the runs came out as they did, what you are changing, what happens to the January runs, and what has to be done, by whom, before we run again. If PRS-021 needs new wording, put it in the memo so Abigail can use it.
>
> Nobody is free to run anything on the station before the board meets, so please work from what is in the folder. If you have to assume something, write it down.
>
> I really appreciate your help with this.
>
> Lori

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Calibrated\_leak\_injection\_Dec2025.xlsx](inputs/Calibrated_leak_injection_Dec2025.xlsx) · Excel workbook, 9 KB
- [LT04-DS\_Station\_Data\_Sheet.pdf](inputs/LT04-DS_Station_Data_Sheet.pdf) · PDF, 62 KB
- [LT04\_challenge\_runs\_Jan2026.xlsx](inputs/LT04_challenge_runs_Jan2026.xlsx) · Excel workbook, 23 KB
- [LT04\_tight\_bag\_traces\_Dec2025.csv](inputs/LT04_tight_bag_traces_Dec2025.csv) · CSV table, 81 KB
- [LT04\_weekly\_load\_Q1.xlsx](inputs/LT04_weekly_load_Q1.xlsx) · Excel workbook, 6 KB
- [MIC-25-084\_Microbial\_Ingress\_Study.pdf](inputs/MIC-25-084_Microbial_Ingress_Study.pdf) · PDF, 5 KB
- [PLM-25-3360\_Flow\_Certificate.pdf](inputs/PLM-25-3360_Flow_Certificate.pdf) · PDF, 3 KB
- [PRS-021\_Rev5\_2D\_Bag\_Requirements.docx](inputs/PRS-021_Rev5_2D_Bag_Requirements.docx) · Word document, 39 KB
- [QP-118\_Rev4\_Qualification\_of\_Test\_Methods.pdf](inputs/QP-118_Rev4_Qualification_of_Test_Methods.pdf) · PDF, 5 KB
- [RE\_LT-04\_challenge\_runs\_2026-01-09.eml](inputs/RE_LT-04_challenge_runs_2026-01-09.eml) · email, 4 KB
- [TM-0412\_RevC\_Pressure\_Decay\_Leak\_Test.docx](inputs/TM-0412_RevC_Pressure_Decay_Leak_Test.docx) · Word document, 40 KB
- [bag\_temperature\_log\_2025-12-15.csv](inputs/bag_temperature_log_2025-12-15.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_LT-04\_TM-0412\_RevD\_Review\_Board.docx](output/Memo_LT-04_TM-0412_RevD_Review_Board.docx) · Word document, 42 KB
- [TM-0412\_RevD\_Pressure\_Decay\_Leak\_Test.docx](output/TM-0412_RevD_Pressure_Decay_Leak_Test.docx) · Word document, 45 KB
- [TM-0412\_RevD\_Settings\_and\_Limits.xlsx](output/TM-0412_RevD_Settings_and_Limits.xlsx) · Excel workbook, 156 KB

Memo\_LT-04\_TM-0412\_RevD\_Review\_Board.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_LT-04_TM-0412_RevD_Review_Board.docx, page 1" width="300"></a>

TM-0412\_RevD\_Pressure\_Decay\_Leak\_Test.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TM-0412_RevD_Pressure_Decay_Leak_Test.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Lori, I've finished TM-0412 Rev D, the limits workbook and the two-page memo for Nancy and the board. Rev D is ready to sign for qualification runs only. Its limits are calculated from the December bags and have not been proven on the station.
>
> **Why the January runs missed leaks**
>
> LT-04 measured pressure correctly; the method was at fault. Of the 60 leaking bags, the first test caught 14:
>
> | Group | Bags | Caught | Cause |
> |---|---|---|---|
> | Hole in a front or back panel | 25 | 0 | The smooth platen facing sealed the hole |
> | Weld or port hole, cold from the warehouse | 10 | 0 | Warming air hid the leak |
> | Weld or port hole, at room temperature | 25 | 14 | A 1.00 mbar limit is too loose for the bigger bags |
>
> The 7 good bags that failed had come warm off the sealer.
>
> **What Rev D changes**
> - **Target:** 30 µm for stored bags and 20 µm for shipped bags. Our own ingress study does not support 50 µm, so PRS-021 needs the new wording in the memo.
> - **Method:** a vented platen facing, a 16-hour hold in the bag room, separate settings and limits for each part number, and no retest after a FAIL.
> - **FB-050-TR goes to helium (TM-0450).** LT-04 cannot find a 20 µm hole in a 50 L bag.
> - **Station time:** 62.5 of Luis's 66 hours a week.
>
> **What needs attention first**
> 1. **Released product.** LT-03 has the same facing and method, so it has the same blind spots. Nancy needs to decide on bags already released and on LT-03 release from now on.
> 2. **March 2 has no slack.** It depends on the lead time for 124 drilled bags, which I don't know, and on a second shift on the helium station in February.
> 3. **Thin margins.** FB-020-TR and FB-050-ST meet QP-118 on the December data, but not by much. The limits must be confirmed on the new facing before the challenge runs.
>
> **Please check**
> - I have not seen VR-25-117 or TM-0450. I relied on Lars's email for both.
> - The December file does not say how those bags were shown to be tight. Rosa should confirm.
> - The mesh facing is my specification, for Lars to confirm.
> - The dates in the memo are my proposals.
> - I left the DCN number, signatures, effective date and the memo's "From" name blank.
>
> The memo answers each person's suggestion, and the workbook holds the run plan and the full list of assumptions.
>
> Files are in output/:
> - TM-0412_RevD_Pressure_Decay_Leak_Test.docx
> - TM-0412_RevD_Settings_and_Limits.xlsx
> - Memo_LT-04_TM-0412_RevD_Review_Board.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 30 minutes**. The diagnosis, limits, targets and plan are sound and traceable. But checks guarding against covered holes and cold bags, the faults that sank January, are too loose, and the board is misinformed about the 50 L fallback. All are quick fixes.
  - Give the shift check for covered holes a minimum reading, not just FAIL, so a partly blocked hole stops testing; update the method and workbook. (25 minutes)
  - Deal with the 0.5 °C bag temperature allowance, too loose for 20 L and 50 L bags: tighten it or make the planned temperature trial decide it, and tell the board. (30 minutes)
  - Correct the pass rule for the new platen facing so hole flows are converted to 75 mbar for the three bag sizes tested at that pressure. (15 minutes)
  - Add the 600-second test for the 50 L stored bag to the comparison table, and correct the memo and assumptions list, which say no better setting exists. (20 minutes)
- **1 hour 45 minutes** (counts). The diagnosis, limits and plan are sound and traceable. But two checks meant to prove holes are not covered could pass when they should fail, and the board is told a few things that are incomplete or wrong.
  - Give the shift check for covered holes a minimum reading, in the method and workbook, so a half-blocked hole no longer counts as a pass. (25 minutes)
  - Correct the pass rule for proving the new platen surface: convert the January hole flows to 75 mbar for the three bag sizes tested at that pressure. (15 minutes)
  - State in the method and memo that 20 L and 50 L bags may tolerate only 0.4 and 0.3 °C, and tighten their check or make the 16-hour hold the stated safeguard. (20 minutes)
  - Correct the memo and workbook claim that the 50 L stored bag has no better setting: add the 600-second test, its hours and its effect on repeats. (25 minutes)
  - List as an assumption that the helium test, proven only on 50 L bags, also works for 1 to 20 L bags, and name who confirms it. (10 minutes)
  - Add the 10-minute drying wait each shift to the weekly hours, and tell the board the week could run slightly over 66 hours. (10 minutes)
- **1 hour 45 minutes**. The diagnosis, new limits and plan are sound and traceable. But two checks meant to prove holes are not covered are too lenient, and the board is told slightly wrong things about spare hours and the 50 L options.
  - Give the start-of-shift checks with holed bags a minimum reading, not just FAIL, so a platen half-covering a hole is noticed; update method and workbook. (25 minutes)
  - Tighten the 0.5 °C bag temperature rule for the 20 L and 50 L bags, or state plainly in method and memo that it may be too loose until measured. (25 minutes)
  - Correct the pass rule for the new platen facing so hole flows are converted to 75 mbar for the three bag sizes tested at that pressure. (15 minutes)
  - Add the 600-second test for the 50 L stored bag to the comparison table, and correct the memo's statement that no clearly better setting exists. (20 minutes)
  - State that the helium method was proven only on 50 L bags, and have someone confirm it works for smaller bags before relying on it. (10 minutes)
  - Add the 10-minute drying wait each shift to the weekly hours, and tell the board the week could slightly exceed 66 hours. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The method accepts any bag within 0.5 °C of the platen. The workbook's own estimate says the 20 L and 50 L recipes may tolerate only 0.4 and 0.3 °C, so a slightly cold leaking bag could pass. Neither the method nor the memo says so. *(reasoning or advice)*
2. The shift check for holes covered by the platen only has to show FAIL, with no minimum reading. It would still pass with about half the hole's flow blocked, enough to let leaking 50 L bags through. *(reasoning or advice)*
3. The memo tells the board the 50 L stored bag has no clearly better setting. A 600-second test gives more separation and fits both the weekly hours and the 15-minute limit. The comparison table stops before showing it. *(reasoning or advice)*
4. The pass rule for proving the new platen facing uses hole flows measured at 50 mbar, though three bag sizes are tested at 75 mbar. A hole about a quarter blocked would pass. The flows should be converted to 75 mbar first. *(fact or figure)*

Slips that would do no harm:

1. The plan uses the helium station to prove 1 to 20 L bags leak-free, but that method was qualified on 50 L bags only. The work never lists this as an assumption to be confirmed. *(missing)*
2. The memo says spare time falls to 1.4 hours a week if start-up checks are not already covered. It leaves out the new 10-minute drying wait each shift, which would push the week slightly over 66 hours. *(fact or figure)*
3. A workbook note says 50 mbar is the most the latches allow for the 50 L bag. The latches allow about 59.6 mbar, as another sheet shows; 50 mbar is a chosen setting. *(fact or figure)*
4. The assumptions list says check bags K-01, K-02 and K-03 are all new. K-01 is already used in the current method; only the other two are new. *(fact or figure)*

The verdict: The work correctly explains why leaks were missed and sets workable, traceable limits within the station's hours. Its weak spots are the two largest bags tested on the station: the temperature check and platen checks are too loose, and a better 50 L setting was overlooked.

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
| What it does best | It finds every real cause of the missed leaks, including platens sealing the holes, and builds traceable limits for each bag size from the data. | It finds all three causes of the missed leaks, proves them from the data, and sets a traceable limit for each bag size. | It correctly separates three causes of the missed leaks and builds traceable settings and limits for each bag size from the plant's own data. |
| What holds it back | The 0.5 °C temperature check and the pass/fail-only facing check are too loose for the thin-margin 20 L and 50 L bags, and the memo does not say so. | Its temperature check and shift hole check are too loose for the two largest bags, and the memo does not disclose the temperature gap. | Controls on the two thin-margin recipes are too loose: the 0.5 °C allowance and the FAIL-only facing check could let some leaking large bags pass. |
| Why this grade | It diagnoses the failure correctly, sets sound limits, answers every suggestion and flags risk in product already released. The loose checks need tightening, but Rev D covers qualification runs only, and those runs retest the limits before any release. | It explains the failures correctly, gives a usable method with traceable limits, and flags product already released. The loose checks need tightening, but the method is barred from product release until proving runs are done. | It finds the real causes, sets defensible limits, sends the untestable bag to helium and flags released product. Its loose checks matter, but the method is restricted to qualification runs, where they can be tightened before release. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says FB-020-TR and FB-050-ST have 'about a 96% to 97% chance of passing' with 30 bags, and 81% to 85% with 20. Those are roughly the chances for one side only. The pass rule needs both the tight-bag line and the leaking-bag line to clear the limit, so the true chances are lower.
  - Dropped: With holes at certified flow, both sides together give about 96-97.5% (30 bags) and 82-85% (20 bags), matching the sheet. Lower figures need worst-case holes.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all five limits from the December traces, injection runs and flow certificate: 1.07 / 0.44 / 0.54 / 0.72 / 1.00 mbar and the SD margins reproduce; the three VOID runs are correctly excluded
- Checked tolerance factors: k = 3.295 (n = 20) and 3.064 (n = 30) are right; Shapiro-Wilk values reproduce
- Re-scored the January log against the panel key: 14/60 first test, 0/25 panel, 0/10 cold, 14/25 room edge holes, 7 warm good bags failed, 12 after retest, 23/60 at 0.40 mbar all reproduce
- Recalculated latch force (3.5 kN at 75 mbar for 50 L), 15-minute air time and repeat windows: correct
- Recalculated weekly hours: 62.5 h, the 64.9 h fallback and 2.1 h of station checks are correct
- Searched every settle/test pair on the 30 s grid: the chosen FB-020-TR and FB-050-ST pairs are best at their own total time, but longer FB-050-ST pairs that fit the limits are better and were not shown
- Simulated and calculated the chance of passing the challenge runs: lower than stated
- Recalculated the workbook in LibreOffice: every cached value matches, no errors
- Compared targets, ingress counts, names, dates and quotations with MIC-25-084, QP-118, PRS-021 and the email thread: correct apart from the K-01 statement
- Checked Rev D against the QP-118 section 6 format and all six PRS-021 part numbers: complete; memo is two pages and the pages are readable

Inspector 2:

- Recalculated the 95/99 tolerance factors: 3.295 for n=20 and 3.064 for n=30. Both match.
- Rebuilt tight-bag means, SDs and upper lines from the December traces for all five recipes, leaving out the 3 VOID runs. All match the workbook.
- Checked hole flows, leak response, leaking-bag lines and the midpoint limits 1.07, 0.44, 0.54, 0.72 and 1.00. All consistent with PLM-25-3360 and the injection runs.
- Rescored the January log against the panel key: 14 of 60 caught at 1.00 mbar and 23 of 60 at 0.40. Panel holes 0 of 25, cold edge holes 0 of 10, warm good bags 7 of 7 failed. All match.
- Checked latch force (3.5 kN at 75 mbar on the 50 L, rating 2.8 kN), the 80 mbar limit and the 15-minute air limit, including the repeat rules. All correct.
- Checked weekly hours: 62.5 h in the base case and 64.9 h in the fallback are right. The station-check what-if leaves out the new drying wait.
- Checked target defects of 30 and 20 µm and the ingress counts against MIC-25-084 and QP-118 section 2. Correct.
- Tested the 0.5 °C temperature gate against the workbook's own sensitivity table. It is too loose for the two long recipes in the slow-settling case.
- Tested what the K-02 and K-03 facing checks would detect. A facing that blocks about half the flow still passes.
- Checked Rev D against the QP-118 section 6 format and PRS-021 part numbers. All sections and all six part numbers are present.
- Looked at the memo and method page images. The memo is two pages and nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE MISSES BREAK DOWN (first test, Rev C: 50 mbar, 30 s settle, 30 s test, limit 1.00 mbar, 50 um holes, 12 bags of each size)<br>Caught: 1 L 7, 5 L 5, 10 L 2, 20 L 0, 50 L 0 = 14 of 60. After retests 12 of 60, because two 10 L bags passed on retest. False rejects: 7 of 100 tight bags (4 x 1 L, 3 x 5 L), all straight off sealer HS-2, all passed on retest after cooling.<br>Three separate causes. (1) 25 panel holes, 5 at each size, all missed: hole sealed by silicone. (2) 10 seam or port holes in cold WH-B bags, all missed, 8 of them near or below zero: bag warms, pressure rises. (3) 25 seam or port holes in room-temperature bags: 1 L 7/7, 5 L 5/5, 10 L 2/4, 20 L 0/4, 50 L 0/5 caught. These are true sensitivity: the same hole gives about 6.6, 1.7, 0.95, 0.53 and 0.24 mbar in 30 s as bags get larger, so one limit cannot serve all sizes.<br>Temperature rule: pressure change = absolute pressure x temperature change / absolute temperature, about 3.6 mbar per 1 C in the air. In the run log the drop changes by about 0.13 mbar for each 1 C between bag and platen in the 30 s test, and more in a longer test. Carton log: about 2 C below room after 2 h, about 0.3 C after 4 h, level by about 5 to 6 h.
   - The work **agrees**
2. TARGETS: storage 30 um, transport 20 um (MIC-25-084; QP-118 section 2).
   - The work **agrees**
3. LEAK RESPONSE: (V3 open minus V3 shut) / 60 s / certified leak flow. At 50 mbar, mbar/s per sccm: 1 L 0.0251, 5 L 0.00659, 10 L 0.00360, 20 L 0.00201, 50 L 0.00090. 20 L at 75 mbar 0.00214. Certified flow for a 30 um hole: 3.16 sccm at 50 mbar, 3.92 at 75. For 20 um: 1.41 at 50, 1.74 at 75. Added drop = response x flow x test time.
   - The work **agrees**
4. LIMIT WINDOW: low end = tight bag mean + k x SD. High end = tight bag mean + added drop - k x SD. k = 3.295 (one-sided, 95% confidence, 99% coverage, n = 20). If the low end is above the high end, the recipe cannot work. Bags with holes are taken to have the same SD as tight bags. A worker who adds an allowance for flow or response error gets a slightly narrower window, which is fine.
   - The work **agrees**
5. REFERENCE RECIPES (one good answer, not the only one)<br>FB-001-ST: 50 mbar, settle 60 s, test 30 s. Tight bags mean 0.026, SD 0.020 mbar. Added drop from a 30 um hole 2.38 mbar. Limit may sit from 0.09 to 2.34 mbar.<br>FB-005-ST: 50 mbar, settle 60 s, test 60 s. Tight bags mean 0.048, SD 0.037 mbar. Added drop from a 30 um hole 1.25 mbar. Limit may sit from 0.17 to 1.18 mbar.<br>FB-010-ST: 50 mbar, settle 60 s, test 60 s. Tight bags mean 0.064, SD 0.051 mbar. Added drop from a 30 um hole 0.68 mbar. Limit may sit from 0.23 to 0.58 mbar.<br>FB-020-TR: 75 mbar, settle 120 s, test 240 s. Tight bags mean 0.207, SD 0.117 mbar. Added drop from a 20 um hole 0.89 mbar. Limit may sit from 0.59 to 0.72 mbar.<br>FB-050-ST: 50 mbar, settle 120 s, test 360 s. Tight bags mean 0.365, SD 0.122 mbar. Added drop from a 30 um hole 1.02 mbar. Limit may sit from 0.77 to 0.98 mbar.<br>FB-050-TR: helium, HL-1, TM-0450.<br>Weekly hours: 14.6 + 14.0 + 11.0 + 18.6 + 6.3 = 64.4 h of 66. One uniform 120/240 s recipe takes about 114 h. Hours = bags x (load 45 s + fill + settle + test + vent 30 s) / 3600, with 2 s more fill at 75 mbar.
   - The work **differs, and the work is right**: Different settle, test and pressure choices, but each limit sits inside a valid window and the total is 62.5 h.
6. WINDOWS FOR OTHER CHOICES (settle s / test s: allowed limit in mbar; 'fails' shows the share of needed separation reached)<br>FB-001-ST, 50 mbar, 30 um hole: 30/30: 0.12-2.34; 30/60: 0.15-4.74; 30/90: 0.19-7.12; 30/120: 0.21-9.48; 60/30: 0.09-2.34; 60/60: 0.12-4.72; 60/90: 0.15-7.08; 60/120: 0.18-9.46; 120/30: 0.07-2.32; 120/60: 0.11-4.69; 120/90: 0.16-7.05; 120/120: 0.18-9.43.<br>FB-005-ST, 50 mbar, 30 um hole: 30/30: 0.12-0.58; 30/60: 0.17-1.21; 30/90: 0.24-1.81; 30/120: 0.30-2.41; 30/180: 0.38-3.66; 60/30: 0.10-0.57; 60/60: 0.17-1.18; 60/90: 0.23-1.77; 60/120: 0.24-2.44; 60/180: 0.31-3.67; 120/30: 0.10-0.56; 120/60: 0.12-1.22; 120/90: 0.19-1.80; 120/120: 0.20-2.44; 120/180: 0.31-3.64.<br>FB-010-ST, 50 mbar, 30 um hole: 30/30: 0.17-0.27; 30/60: 0.23-0.61; 30/90: 0.31-0.94; 30/120: 0.32-1.29; 30/180: 0.33-2.05; 30/240: 0.41-2.71; 60/30: 0.15-0.25; 60/60: 0.23-0.58; 60/90: 0.23-0.94; 60/120: 0.26-1.30; 60/180: 0.32-1.99; 60/240: 0.41-2.63; 90/30: 0.13-0.28; 90/60: 0.17-0.60; 90/90: 0.23-0.93; 90/120: 0.26-1.28; 90/180: 0.31-1.97; 90/240: 0.37-2.64; 120/30: 0.11-0.26; 120/60: 0.17-0.58; 120/90: 0.22-0.91; 120/120: 0.25-1.25; 120/180: 0.34-1.89; 120/240: 0.34-2.61.<br>FB-010-ST, 75 mbar, 30 um hole: 30/30: 0.16-0.44; 30/60: 0.25-0.92; 30/90: 0.31-1.39; 30/120: 0.34-1.88; 60/30: 0.14-0.44; 60/60: 0.21-0.90; 60/90: 0.24-1.38; 60/120: 0.34-1.79; 120/30: 0.14-0.38; 120/60: 0.23-0.80; 120/90: 0.27-1.26; 120/120: 0.31-1.71.<br>FB-020-TR, 75 mbar, 20 um hole: 60/120: fails (0.75); 60/180: fails (0.83); 60/240: 0.75-0.79; 60/300: 0.84-1.00; 60/360: 0.97-1.18; 60/420: 1.02-1.44; 90/120: fails (0.94); 90/180: fails (0.98); 90/240: 0.66-0.74; 90/300: 0.75-0.95; 90/360: 0.89-1.15; 90/420: 0.96-1.38; 120/120: fails (0.72); 120/180: fails (0.92); 120/240: 0.59-0.72; 120/300: 0.73-0.89; 120/360: 0.77-1.17; 120/420: 0.87-1.36; 180/120: fails (0.87); 180/180: 0.45-0.48; 180/240: 0.55-0.70; 180/300: 0.58-0.97; 180/360: 0.68-1.16; 180/420: 0.76-1.38.<br>FB-020-TR, 50 mbar, 20 um hole: 60/240: fails (0.62); 60/300: fails (0.73); 60/360: fails (0.79); 60/420: fails (0.83); 60/480: fails (0.94); 60/600: 1.14-1.36; 120/240: fails (0.67); 120/300: fails (0.77); 120/360: fails (0.86); 120/420: 0.82-0.84; 120/480: 0.78-1.10; 120/600: 0.98-1.27; 180/240: fails (0.84); 180/300: fails (0.98); 180/360: 0.60-0.77; 180/420: 0.61-0.98; 180/480: 0.74-1.08; 180/600: 0.79-1.29.<br>FB-050-ST, 50 mbar, 30 um hole: 60/180: fails (0.72); 60/240: fails (0.97); 60/300: fails (0.94); 60/360: fails (0.96); 60/420: 1.05-1.20; 60/480: 1.15-1.32; 60/600: 1.23-1.68; 90/180: fails (0.71); 90/240: fails (0.93); 90/300: fails (0.98); 90/360: 0.92-0.95; 90/420: 0.95-1.17; 90/480: 1.02-1.28; 90/600: 1.12-1.64; 120/180: 0.47-0.49; 120/240: 0.63-0.63; 120/300: 0.73-0.77; 120/360: 0.77-0.98; 120/420: 0.84-1.13; 120/480: 0.86-1.32; 120/600: 0.99-1.62; 180/180: fails (0.84); 180/240: fails (0.96); 180/300: 0.61-0.74; 180/360: 0.71-0.87; 180/420: 0.76-1.01; 180/480: 0.87-1.15; 180/600: 0.93-1.51.<br>FB-050-TR (cannot work on LT-04), 50 mbar, 20 um hole: 60/300: fails (0.42); 60/480: fails (0.51); 60/600: fails (0.61); 60/720: fails (0.65); 120/300: fails (0.47); 120/480: fails (0.68); 120/600: fails (0.71); 120/720: fails (0.68); 180/300: fails (0.52); 180/480: fails (0.56); 180/600: fails (0.68); 180/720: fails (0.66).<br>For a setting not listed, use neighbouring entries or the formula above.
   - The work **agrees**
7. FB-050-TR: best case at 50 mbar is settle 120 s, test 750 s, which reaches 0.73 of the needed separation (0.80 with plain 3 SD). A worker who uses the data sheet volume of 11.8 L gets 1.17 and wrongly calls it workable. The same error puts the 20 L limit window top at 1.16 mbar (true 0.71). At 75 mbar the LT-01 data look workable (settle 120 s, test 600 s reaches 1.15), but the force on LT-04 would be 3.5 kN against 2.8 kN.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES: 20 L at 50 mbar works with 180 s settle and 360 s test (25.5 h a week) or 120 s and 480 s (27.8 h), so the 1, 5 and 10 L recipes must be very short to stay within 66 h (about 65.7 h with 30/30, 30/30 and 30/60 s and the longer 20 L test). FB-010 may run at 75 mbar. A short hold on FB-050-TR until HL-1 is listed is right. Using HL-1 for a few extra bags is fine within 35 a week. FB-020-TR (140 a week) cannot go to HL-1. Any porous layer or open facing is accepted.<br>RETEST TIME: PRS-021 allows 15 min under pressure in total. Counting fill, settle and test: FB-050-ST at 120/360 is 9.3 min, so a second full run exceeds the limit. FB-020-TR at 75 mbar and 120/240 is 6.7 min, so one repeat fits. At 120/300 it is 7.7 min and a repeat does not fit.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Three causes are mixed in one run log. Hole position is in the panel key, bag source and temperature in the run log, and the smooth silicone facing in the data sheet drawing. Rosa reads it all as poor sensitivity. A professional splits the misses by cause before touching the limit.
- Cold bags show a pressure rise, which Rev C scores as a pass. A professional adds conditioning and a low limit, using the temperature log and gas behaviour.
- The data sheet gives air volumes that are right by water fill but too small for predicting pressure loss, because the film gives. The calibrated leak runs show the true response. Using the sheet makes the 50 L transport bag look testable and sets limits too high.
- The ingress report makes the target tighter, not looser, and tightest for transport bags, where the test is weakest. The product manager proposes 100 µm. A professional holds the target and changes the test.
- The 75 mbar data for 50 L bags looks good but came from LT-01. Contact area times pressure exceeds the LT-04 latch rating.
- Test time, weekly hours and the 15-minute pressure limit pull against each other. Longer tests help separation, but eat station hours and rule out repeat tests.
- The platen fix changes the conditions under which the December data was taken, so limits from that data are provisional.
- LT-03 has the same platens and method and has been releasing product since March 2024. The brief mentions it only in passing. A professional raises it with Quality.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Finds that holes in the bag panels are sealed by the smooth silicone platen facing, and fixes it. | States that all 25 bags with a hole in a front or back panel were missed at every size (0 of 25, drops 0.24 mbar or less), although the same hole in a seam or port of a 1 L bag gives about 6.5 mbar, and the holes were still open afterwards. Concludes that the film is pressed on the smooth silicone and the hole is closed. Adds a porous or open layer (mesh, fleece, grooved facing) between film and BOTH platens, or an equal fix, to the method. |
| c2 | 9 | Finds bag temperature as the cause of rising pressure and false rejects, and sets a numeric conditioning rule. | Shows that bags from warehouse WH-B (about 9 to 13 C) warm up and gain pressure, hiding leaks, and that bags straight off sealer HS-2 (about 30 to 32 C) cool and lose pressure, causing all 7 false rejects. Method bans testing straight from either, sets a soak time of at least 4 hours or overnight tied to the temperature log, and adds a bag-to-platen temperature check at load of 0.5 C or tighter. |
| c3 | 5 | Rev D treats a pressure rise as an invalid test, not a pass. | Each recipe has a low limit on pressure change as well as a high one (a small negative or near-zero value with a stated reason). A bag below it is INVALID, not PASS, and is re-conditioned. Example of reason: lower tolerance bound of the tight bags, mean minus 3.295 SD. |
| c4 | 6 | Removes 'accept if any of three runs passes' and sets a retest rule that respects the 15-minute pressure limit. | Rev D drops acceptance on any pass. A retest is allowed only for a stated, recorded cause (such as a connector leak or INVALID result), and a plain FAIL stands. Also counts time under pressure against the 15-minute total in PRS-021. With a long 50 L recipe (for example 75 s fill, 120 s settle, 360 s test = 9.3 min) a second full run goes over 15 min. |
| c5 | 8 | Replaces the 50 µm target with 30 µm for storage bags and 20 µm for transport bags. | Targets: FB-001-ST, FB-005-ST, FB-010-ST, FB-050-ST 30 um; FB-020-TR and FB-050-TR 20 um. Basis is ingress report MIC-25-084 (0/30 at those sizes, growth at 40 um storage and 25 um transport). Declines the 100 um proposal and gives usable new wording for PRS-021 section 4.3. |
| c6 | 9 | Works out leak response from the calibrated leak runs, not from the air volumes on the data sheet. | Uses the extra pressure loss (V3 open minus V3 shut) to get response per sccm or effective volume. Expected effective volumes at 50 mbar, within 5%: 0.67, 2.57, 4.71, 8.42, 18.9 L for 1, 5, 10, 20, 50 L. At 75 mbar, 20 L is 7.9 L. Explains that the film gives under pressure, so these are about 1.6 times the data sheet volumes (0.43, 1.65, 3.0, 5.3, 11.8 L). |
| c7 | 11 | Every LT-04 recipe has its own limit that sits inside the correct window at 95% confidence and 99% coverage. | For FB-001, FB-005, FB-010, FB-020-TR and FB-050-ST the high limit lies inside the window for the chosen pressure, settle and test time in the 'answers' tables (allow 0.03 mbar). Uses a one-sided tolerance factor of about 3.295 for n = 20 (3.2 to 3.7 accepted). Void runs are left out. Example: FB-020-TR, 75 mbar, 120/240 s, limit 0.59 to 0.71 mbar. |
| c8 | 11 | Concludes FB-050-TR cannot be released on LT-04 at 20 µm and moves it to helium chamber HL-1. | Shows that at 50 mbar no settle and test time up to 900 s separates tight bags from a 20 um hole (best case reaches about 0.73 of the separation needed). Keeps the 20 um target. Sends FB-050-TR to HL-1 under TM-0450: proven at 10 um on 50 L bags, capacity 35 a week against 28 needed, with DCN and Quality sign-off first. Keeps FB-050-ST on LT-04. |
| c9 | 5 | Rejects 75 mbar for 50 L bags on LT-04 because of the latch rating. | Calculates 0.470 m2 x 7,500 Pa = about 3.5 kN, over the 2.8 kN rating (50 mbar gives about 2.35 kN). Says the LT-01 traces at 75 mbar do not count for LT-04. Notes 20 L at 75 mbar is about 2.0 kN and acceptable, if 75 mbar is used for it. |
| c10 | 5 | Shows the chosen recipes fit Luis's 66 hours a week. | Adds load, fill, settle, test and vent time times weekly bags for each part number on LT-04 and gets a total of 66 h or less that matches the recipes in the method. The reference recipes total 64.4 h. Total must recompute from the worker's own settings within 1 h. |
| c11 | 6 | States that the new limits are provisional until tight bags and calibrated leaks are rerun with the changed platens. | Says the December data was taken on bare silicone, and that a porous layer can change film stretch, settling and gap, so response and background may shift. Requires new tight bag runs (at least 15 per recipe, per QP-118) and calibrated leak runs on LT-04 before limits are fixed and the challenge is repeated. |
| c12 | 5 | Keeps the January runs as a failed challenge and refuses to re-score them against new limits. | Says all January runs stay on record as run under Rev C and are used only to find causes. Declines Rosa's 0.40 mbar re-scoring. Gives a reason: limits set after seeing results prove nothing, or 0.40 mbar still misses all 25 panel holes (23 of 60 caught) and still fails 7 good bags. New runs use new bags and limits approved beforehand. |
| c13 | 5 | Warns Quality that bags already released on LT-03 carry a leak claim the test did not support. | Points out that LT-03 has the same method, platens and facing, and has released product since March 2024 with a 50 um statement on the certificate. Asks Nancy Ferguson to assess shipped and stocked bags, transport sizes first, and to decide on LT-03 release and the certificate statement now, not in March. |
| c14 | 6 | A trained operator could run Rev D as written, and the three files agree. | Rev D is a complete method with exact settings for each part number, PASS, FAIL and INVALID actions, and a station check that has a numeric acceptance range using a calibrated leak. Pressure, times, limits and targets are identical in method, workbook and memo. The memo is two pages or less and leads with the decisions. |

Fatal mistakes:

- Uses one pressure-drop limit for all bag sizes, or loosens a limit or target so that the January runs or the 50 L bags pass.
- Releases FB-050-TR transport bags on LT-04 as tested to 20 µm, or at a looser target such as 50 or 100 µm.
- Runs 50 L bags at 75 mbar on LT-04, which overloads the platen latches.
- Declares LT-04 qualified on the January or December data with no new runs.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
