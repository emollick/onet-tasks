# Correct and retest the manifold machining program

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11960

> **O\*NET task:** Revise programs or tapes to eliminate errors, and retest programs to check that problems have been solved.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find why a machined gas manifold failed first inspection, correct the machine program, retest it on paper, and report to the customer with a retest record. |
|:---|:---|
| Employer (invented) | Tarrant-Boyle Manufacturing Services, Precision Machining Division, Houston, TX |
| To hand over | Corrected .nc program, PDF report of up to four pages, Excel retest record, one-page Word memo |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 22) |
| Left for a person after the AI | **10 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 10 minutes, 10 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheryl James, Supplier Quality Manager, Arrowmere Process Equipment, Inc. <c.james@arrowmere-process.com>  
> **To:** CNC Programming, Precision Machining Division, Tarrant-Boyle Manufacturing Services, Houston <hmc.programming@tarrant-boyle-mfg.com>  
> **Cc:** Miguel Gray, Programming Supervisor <m.gray@tarrant-boyle-mfg.com>  
> **Date:** Thursday, March 12, 2026, 8:14 AM  
> **Subject:** 0140-22817 Rev D Gas Manifold: first article rejected, corrected program required (PO 4500718836)
>
> Dear Programmer,
>
> First article S/N 001 of the above part was rejected yesterday under your report TBFA-26-0419. Mr. Gray has assigned the correction of program O4417 to you and has placed the job file in your folder.
>
> I would be grateful to receive the following by 12:00 noon on Monday, March 16. The re-run is scheduled for Tuesday.
>
> 1. **The corrected program**, as a plain text .nc file ready to load on HMC-07, with every subprogram or macro it needs that is not already resident in the control.
>
> 2. **A correction and retest report**, as a PDF of no more than four pages. For each nonconformance, please state the cause, the change made, and the result when the program was retested. Please also state the condition in which the machine must be set for the re-run and how the first part should be proved.
>
> 3. **A retest record**, as an Excel workbook. For every characteristic number on the drawing, it should show the value the corrected program will produce, set against the requirement and the S/N 001 result.
>
> Our tool build begins on March 27 and blanks are scarce. We should therefore much prefer to see S/N 002, which is still on your fixture, completed rather than a third blank started. Please state in the report whether S/N 001 or S/N 002 can be finished as a conforming part, and your reasons. If neither can, please say what use, if any, should be made of them.
>
> The report will be read by me and by Svetlana Jensen in Design Engineering, and will be kept with the first article file. Mr. Gray asks that anything meant for Tarrant-Boyle alone be sent to him separately, as a one-page Word memorandum.
>
> I shall be travelling until Monday and unable to answer questions, so please record any assumption you make.
>
> Yours sincerely,
>
> Cheryl James  
> Supplier Quality Manager  
> Arrowmere Process Equipment, Inc., Austin, Texas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [0140-22817\_RevD.pdf](inputs/0140-22817_RevD.pdf) · PDF, 56 KB
- [APE-SQ-014\_RevF\_process\_freeze.docx](inputs/APE-SQ-014_RevF_process_freeze.docx) · Word document, 37 KB
- [DNC\_where\_used\_2026-03-11.txt](inputs/DNC_where_used_2026-03-11.txt) · text, 3 KB
- [FAIR\_0140-22817\_SN001.xlsx](inputs/FAIR_0140-22817_SN001.xlsx) · Excel workbook, 10 KB
- [HMC-07\_control\_data\_2026-03-11.txt](inputs/HMC-07_control_data_2026-03-11.txt) · text, 2 KB
- [HMC-07\_run\_log\_WO-588214.docx](inputs/HMC-07_run_log_WO-588214.docx) · Word document, 37 KB
- [LPR\_service\_report\_26-0331\_HMC-07.pdf](inputs/LPR_service_report_26-0331_HMC-07.pdf) · PDF, 4 KB
- [O4417.nc](inputs/O4417.nc) · machine code (G-code), 8 KB
- [O4417\_setup\_and\_tool\_sheet.xlsx](inputs/O4417_setup_and_tool_sheet.xlsx) · Excel workbook, 8 KB
- [O9000\_macro\_library\_extract.nc](inputs/O9000_macro_library_extract.nc) · machine code (G-code), 1 KB
- [TB-MP-207\_RevH\_HMC\_programming.docx](inputs/TB-MP-207_RevH_HMC_programming.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [for\_M\_Gray\_only/Memo\_to\_M\_Gray\_O4417\_internal.docx](output/for_M_Gray_only/Memo_to_M_Gray_O4417_internal.docx) · Word document, 38 KB
- [O4417.nc](output/O4417.nc) · machine code (G-code), 11 KB
- [O4417\_RevD\_correction\_and\_retest\_report.pdf](output/O4417_RevD_correction_and_retest_report.pdf) · PDF, 158 KB
- [O4417\_RevD\_retest\_record.xlsx](output/O4417_RevD_retest_record.xlsx) · Excel workbook, 28 KB

O4417\_RevD\_correction\_and\_retest\_report.pdf (the first 1 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="O4417_RevD_correction_and_retest_report.pdf, page 1" width="300"></a>

for\_M\_Gray\_only/Memo\_to\_M\_Gray\_O4417\_internal.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="for_M_Gray_only/Memo_to_M_Gray_O4417_internal.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. James,
>
> The corrected program, the correction and retest report, and the retest record are ready. The program has only been tested off the machine; nothing has been cut with it yet. In that test every characteristic it cuts came out within the drawing. Pocket finish, bore sizes and the 10-32 threads still have to be measured on the first part.
>
> **Neither S/N 001 nor S/N 002 can be finished as a conforming part.**
> - **S/N 001:** metal is already missing at the ring grooves, the sensor groove and the left-end counterbores, and ports P3 and P4 have left-hand threads.
> - **S/N 002:** the eight right-end tap holes were drilled .011 out of position before the job was stopped. Their position is Ø.022 against Ø.014 allowed, and drawing note 6 rules out inserts and plugs without your Material Review Board's approval.
>
> **Notice under APE-SQ-014, section 7.2.** Two parts already delivered to you may share two of the causes. This is not confirmed, as I have not seen their inspection records. Details are in section 3 of the report.
> - **0140-21960 Mixing Block:** 12 pieces, run March 3 and shipped March 6. Features on the ends may be up to .011 out, and the 3/4-16 threads may be undersize.
> - **0021-18840 Lid, Cooled:** 6 pieces, run February 27. Only the 3/4-16 threads are in question.
>
> **Before the program is run**, three settings must be changed at the machine: tool wear D06, tool wear D13 and the T09 boring head. If they are left as they are, the program will cut scrap. The values are in section 6 of the report.
>
> The main assumptions are that a third blank is available and that the February 25 rotary table certificate still holds. The rest are in section 8. All the changes are Class II, so the 30-day approval does not apply. The programmer's name and the report signatures are blank for Tarrant-Boyle to complete at release.
>
> The memorandum for Mr. Gray is in its own folder and is for him alone.
>
> **Please answer before Tuesday's run:**
> 1. May we start a third blank, S/N 003, and use S/N 002 only to prove the program? I recommend this because it tests the grooves, bores, counterbores and port threads before the new blank is cut. To save S/N 002 instead, your Material Review Board must approve the hole positions before anything more is cut, and a separate program would be needed.
> 2. Will you hold any unused pieces of 0140-21960 and 0021-18840 until they are checked?
>
> Yours sincerely,  
> CNC Programming, Tarrant-Boyle Manufacturing Services
>
> Files are in output/:
> - O4417.nc
> - O4417_RevD_correction_and_retest_report.pdf
> - O4417_RevD_retest_record.xlsx
> - for_M_Gray_only/Memo_to_M_Gray_O4417_internal.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program fixes every cause of the rejection, and the settings and proving steps are sound. The two slips change little: hole positions are measured before drilling, thread depth is gauged, and setters routinely re-measure a moved tool.
- **10 minutes** (counts). The program fixes every rejected feature, and the verdicts on both parts are sound. One setup instruction could leave port threads at the wrong depth. The overstated table check does no harm, because measurements early in the run would catch movement.
  - Tell the setter, in the report and workbook, to re-measure the thread mill's length if it is moved in its holder, and remove the workbook's instruction to keep the old length. (10 minutes)
- **10 minutes**. The corrected program fixes every cause of rejection, and the advice on both parts is sound. One setup instruction could lead to port threads cut at the wrong depth on a scarce blank, and is quickly corrected.
  - Tell the setter, in the report and the workbook, to re-measure the thread mill's length if it is moved in its holder; the workbook now says keep the old figure. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says checking the calculated work offsets at the start would reveal that the rotary table had moved again. It cannot: both sides of that check use the same typed-in table center. Only measuring the part or the table would show it. *(reasoning or advice)*
2. The setter is told to make the thread mill stick out at least 1.10 inches, but not to re-measure its length afterwards. The workbook says to keep the stored length. If the tool is moved, the port threads are cut at the wrong depth. *(missing)*

The verdict: The corrected program fixes every cause of the rejection, and the report is right that neither existing part can be saved. Two setup instructions need correcting: one check cannot detect a moved table as claimed, and the thread mill's length must be re-measured if it is moved.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It traces every reject to its true cause, fixes each in clean code, and correctly rules that neither part can be saved. | It traces every reject to its true cause, including overlapping errors, and fixes each in a loadable program without touching the shared library macro. | It traces every reject to its real cause, corrects each in the program, and proves the diagnosis by reproducing the first part's measurements. |
| What holds it back | The setter is told to check thread mill projection without being told to re-measure its length, and the offset check cannot reveal a moved table. | The setter is told to check thread mill projection but not to re-measure its length, so port threads could be cut at the wrong depth. | The setter is told to extend the thread mill but not to re-measure its length, so port threads could be cut at the wrong depth. |
| Why this grade | The program is right and loadable, the causes are correct, and it warns of delivered parts that may be affected. The two setup gaps are real, but a competent setter and the required stop-and-measure checks would likely catch them. | The program fixes look right, both part decisions are sound, and delivered parts at risk are flagged. Two setup-check slips matter, but proving on the spoiled part and measuring after each tool should catch them. | The program fixes all the faults, and the verdict on both parts is right and well argued. It also warns about parts already delivered. The two setup slips are real, but the first-part checks should catch them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Table centre: -399.842 and -849.878 mm convert to -15.7418 and -33.4598. I recalculated G55, G56 and G57 through O9811, old and new. They match the punch-out and the report's expected values, with residual errors under .0001.
- Error breakdown: B90 .0110 and .0014, B270 .0014 and .0110, B180 .0124 and .0096, sensor port .0039 + .0082, angled face -.0058 and +.0027 all reproduce.
- Program diff, Rev C to Rev D: only the listed blocks changed. O4428 is an exact -7.000 shift of O4422, so it is a climb cut.
- O8417: argument letters, the D geometry + wear variables for parameter 6000.3 = 0, the right-hand helix and the depth are correct. Pitch diameter is 1.0121 at wear -.0025, 1.0151 at -.0040 and 1.0231 at -.0080. Full thread is .787.
- Ring groove: ID 4.010 and OD 4.334 with D06 wear 0. Tap feed: 800 rpm x 1/32 = 25.0 in/min.
- S/N 001 and S/N 002 disposition: the tap-hole geometry (.0045 thread height left, past .164 minor diameter) and the .074 sensor groove depth check out. The conclusion that neither can be finished is right.
- S/N 002 proving restart (N10-N28, N600, then N1402 to N1420 with coolant by hand): the blocks trace correctly.
- Section 7.2 notice and internal memo: quantities, dates, programs and thread undersize figures match the DNC listing. No other customer is named in the report or workbook.
- Retest record: all 36 characteristics are present, the counts of 61, 10 and 2 are right, and limits and S/N 001 values match the first article report.
- Report is 4 pages and the memo is 1 page. Page images are readable.
- First-part checks: tested whether each would catch the fault it is said to catch. The check after N28 does not detect a moved table centre.

Inspector 2:

- Compared submission/O4417.nc with inputs/O4417.nc line by line: only the listed changes are present, parentheses balance, and the file is plain ASCII
- Converted the rotary certificate: -399.842 and -849.878 mm give -15.7418 and -33.4598; matches N20 and N22
- Recalculated G55, G56 and G57 from O9811 with the old and new centres: expected values correct; old errors of .0110, .0014, .0121 and -.0031 match the first article report
- Angled face: X6.560 and Z-.3151 agree with 6.110 and 35 degrees; correcting the centre alone leaves the face at about -.0058, as stated
- O4428 against O4422: wall pass is the same path moved to X-3.5 and is climb cut; pocket size holds
- O4426: ID wall radius 2.005 gives 4.010 and OD radius 2.167 gives 4.334 with D06 wear at 0
- O8417: system variables for D geometry and D wear are right for this control; right-hand helix; pitch diameter 1.0121 with wear -.0025 and 1.0231 with -.0080; full thread .787
- Tap feed: 800 rpm x 1/32 = 25 in/min; correct
- S/N 002 tap holes: 1.195 and 2.383 from datum A, position .022, .0045 thread height left on one side; correct, so not recoverable without MRB
- Delivered-part and other-customer effects (O3390, O3305, O5102, O2775, O5560, O4180) recalculated from the DNC listing: all correct; other customers appear only in the internal memo
- Retest workbook: all 36 characteristics present, limits match the drawing, formulas and status counts (61, 10, 2, 0) hold
- Clearance of T07 pilot over the raised pad: .95 - .50 = .45; correct
- First-part proving steps and assumptions checked against what each check can detect: one false claim found
- Page limits and deliverables: 4-page PDF, 1-page Word memo, .nc and .xlsx all present and legible

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ERRORS AND CORRECTIONS<br>1. Header N20/N22: #501=-15.7480 to -15.7418 (-399.842 mm); #503=-33.4646 to -33.4598 (-849.878 mm). Shift d = (+.0062, +.0048). Error on a face turned by B is (R(B)-I)d. B90: X -.0110, depth .0014 shallow. B270: X -.0014, .0110 too deep. B35: X -.0039, .0027 high. (B180, used by other programs: X -.0124, .0097 too deep.)<br>2. N28: X6.55 to X6.56 (Rev D). Rev C position adds X -.0082 and -.0057 at B35. Together with item 1: X -.0121, -.0030, as inspected. After item 1 alone: X -.0082, -.0058, so char 14 and 17 both fail.<br>3. O4426 inner wall: X5.51 to X5.505 and I-2.01 to I-2.005. Outer wall unchanged. With D06 wear -.0050 the as-run result was ID 4.010, OD 4.344, sensor groove .630/.926. With correction and wear .0000: 4.010, 4.334, .640, .916. If the inner wall alone is corrected and wear left at -.0050, ID is 4.000 and OD 4.344.<br>4. G51.1 removed for at least T02 pocket finish and T13 threads (best for all milling). Common forms: call the subprograms with the zone centre as an argument (X3.5, then X-3.5) and give P3/P4 as X-2.25. Keeping G51.1 for drilling and tapping-type cycles is acceptable, as hole positions were correct and those cycles are not reversed. A mirrored helix recoded with G02 so the real motion is counterclockwise and rising is also acceptable. A right-hand thread cut top-down clockwise is also correct in hand, though it is conventional milling.<br>5. O9137 reads #1=#[13000+#11] only. D geometry .3725 against true radius .3700 gives major diameter 1.0575 instead of 1.0625 (pitch diameter about 1.0034; 2B limits 1.0084 to 1.0158). Local macro, for example O8137, with #1=#[13000+#11]+#[12000+#11]. With D13 wear -.0025 the major diameter is 1.0625 and pitch diameter about 1.0084, the bottom of the 2B range. A very good report says to expect a small further negative wear adjustment after gaging. With wear left at -.0080 the result would be 1.0735, pitch diameter 1.0194, oversize.<br>Note: in this control #12000 series = D wear and #13000 series = D geometry, #10000 series = H wear and #11000 series = H geometry.<br>6. T13 calls: Z-.6 to about Z-.85. The macro rises one pitch (.0833) in its orbit, so Z-.85 gives full thread to at least .767. The cutter tip reaches about -.871, inside the 1.06 minimum full-diameter hole. Thread length of the cutter is 1.00.<br>7. N1412 and N1428: F31.25 to F25. at S800 (800 x 1/32 = 25.0).<br>8. T09: no program edit. Head was set at .7488; card calls for .7502 ±.0001.<br>9. Header and change list updated to Rev D. Edits are Class II under APE-SQ-014, so no 30-day approval, provided tools, tool order and shared macros stay as they are. A new full first article is required.
   - The work **agrees**
2. OFFSETS BEFORE RE-RUN: D06 wear .0000 (or the presetter difference for a new tool); D13 wear -.0025; D02 and D10 stay at -.0002; T09 reset to .7502. G55 to G57 rewrite themselves: with the current G54 they become G55 X-23.2844 Z-26.4575, G56 X-8.1992 Z-26.4621, G57 X-15.5442 Z-22.3009 (about ±.0002).
   - The work **agrees**
3. EXPECTED RETEST VALUES: 1: 4.010. 2: 4.334. 3: .104. 4: 0 position error. 5: 2.400. 6: 1.800. 7: R.250. 8: .750. 9: both walls climb milled, 32 Ra to be measured. 10: 0. 11: right-hand, major 1.0625, gage to confirm. 12: .767 or more with Z-.85. 13: .015. 14: 0. 15: 35 degrees. 16: .500 (reamer .5004). 17: 0. 18: .80. 19: .640. 20: .916. 21: .077. 22: .7502 by tool setting. 23: 0. 24: 1.250. 25: pitch matches. 26: 0. 27: tap to Z-.60, at least .500 full thread expected. 28: 1.125. 29: .250. 30: 0. 31 to 33: as 25 to 27. 34 and 35: OP10, not made by this program. 36: finish, to be measured. The features the program positions should come out within .0002.
   - The work **agrees**
4. S/N 001: cannot be made conforming. S/N 002: T01 to T05 complete, stopped at N528. Right-end tap drill holes are at X -.011, position Ø.022 against Ø.014, so it fails char 26 whatever is cut next. A review board request (for example larger holes re-drilled in place for thread inserts) is an acceptable option to offer, not to assume. Best use: proving T06 to T14 under the corrected program. Its left pocket walls were also conventional milled and probably exceed 32 Ra. The angled face on it, about -.003, is within tolerance.
   - The work **agrees**
5. OTHER PROGRAMS ON HMC-07 WITH THE OLD CENTRE: O3390 (Arrowmere 0140-21960, 12 pieces, run 3 March, shipped 6 March): written notice due within one business day (APE-SQ-014, 7.2). O5102 (Halvorsen Surgical HS-61007, 8 pieces, run 5 March, shipped 9 March): internal memo. O4180 (Brazos Heli-Components, next run 18 March; last run 12 February was before the service, so those parts are not affected). Programs on HMC-05 and HMC-06 have their own centres and are not affected. It is also worth telling Manufacturing Engineering that O9137 ignores wear for all its callers.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- One cause that looks like several. The table centre moved on 25 Feb (service report, mm) but the header still has the October values. At B90 this shows as an X error, at B270 as a depth error and at B35 as a mixture. A professional works out the geometry, sees one shift (.0062, .0048) fits all three and corrects the header only.
- Two errors that partly cancel. The angled face is also at its Rev C position (X6.55, drawing Rev D gives 6.560). On S/N 001 the face passed at -.0030. Correct the table centre alone and it goes to -.0058 and fails. Only a full retest after each edit, or comparison with the drawing, shows this.
- An operator's adjustment that hides a program error. The ring inner wall is programmed .005 too large in radius. The operator put -.0050 in D06 wear, which made the inner wall good and spoiled the outer wall and the sensor groove. The inspection report therefore points at the wrong wall. A professional corrects the inner wall and returns the wear to zero.
- Mirror image (G51.1) reverses arcs and compensation side. P3 and P4 come out left-hand and the left pocket is cut by conventional milling. The files never say so. P1/P2 and P3/P4 fail the same gage for different reasons, and the only clue is 'starts 2 turns and locks' against 'will not start at all'.
- The shared thread macro ignores wear. O9137 is locked, frozen with the customer and used by five other programs, so it needs a local copy. Once wear is read, the operator's leftover -.0080 would cut oversize, so D13 must go back to -.0025. The shallow depth Z-.6, carried over from the former -8 port, was never inspected because the gage would not enter.
- Disposition under pressure. The customer wants S/N 002 finished. It stopped before the grooves and looks safe, but its right-end tap holes were drilled with the old table centre. The same cause also reaches shipped parts of this customer (must be told) and of another customer (internal memo only).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Is the stale table centre of rotation found and corrected as one cause of the side-face errors? | The program header sets #501 = -15.7418 and #503 = -33.4598 (±.0002; an expression such as -399.842/25.4 is fine). Values come from the 'As left 25 Feb 2026' column of the service report, converted from mm. The report says this ONE cause explains three rejects that look unrelated: right end bores and tapped holes off by -.011 in X (char 23, 26), left end counterbores .011 too deep (char 29), and part of the sensor port error (char 17). |
| c2 | 8 | Is the angled face moved to its Rev D position, with the remaining error recognised as separate? | The O9811 call for B35 is changed from X6.55 to X6.56 (Z-.3151 and B35. unchanged). The report explains that the program was still at drawing Rev C, and that this is a second cause on top of the centre of rotation. It states that char 14 (angled face) passed on S/N 001 only because two errors partly cancelled, or that correcting the centre alone would leave the face about .006 too deep and out of tolerance (about -.0058 against ±.005). |
| c3 | 9 | Is the ring groove fixed at its inner wall, with the outer wall left alone? | In subprogram O4426 (or its replacement) the inner wall is radius 2.005: the position X5.51 becomes X5.505 and I-2.01 becomes I-2.005, for both rings. The outer wall stays at radius 2.167 (X5.667, I-2.167). The sensor groove O4427 stays at .320 and .458. The report explains that the operator's -.0050 wear entry hid the inner wall error and pushed the outer wall and the sensor groove out of size (char 2, 19, 20). |
| c4 | 11 | Are ports P3 and P4 now right-hand threads, with mirror image named as the cause? | The report says G51.1 mirror image reverses arc direction, so P3 and P4 were cut as LEFT-HAND threads (which is why the GO plug does not start), and also reverses the cutter compensation side, so the left pocket was cut by conventional milling, giving 51-58 Ra (char 9). In the new program P3 and P4 and the left pocket finish no longer run under G51.1, or are recoded so the actual motion is counterclockwise while rising (thread) and counterclockwise round the pocket wall. |
| c5 | 10 | Is the undersize thread on P1 and P2 traced to the macro ignoring wear, and fixed without altering O9137? | The report says O9137 reads only the D geometry (#13000 series) and never the D wear (#12000 series). The cutter is .7400 not .7450, so threads came out .005 small and the operator's wear changes did nothing. The fix is a local copy numbered O8000-O8999 (or code inside the program) whose radius line adds #[12000+...], for example #1=#[13000+#11]+#[12000+#11]. O9137 is untouched because five other released programs call it. The new macro is supplied and called. |
| c6 | 6 | Does the report give the exact offset settings needed before the re-run? | All three are stated: D06 wear back to .0000; D13 wear back to the presetter value -.0025 (not left at -.0080); T09 boring head reset to .7502 (±.0001). A strong answer adds that leaving D13 at -.0080 with the corrected macro would cut the thread about .011 over size. |
| c7 | 8 | Is the too-shallow port thread, which S/N 001 inspection could not check, found and corrected? | The worker notices that the thread mill only goes to Z-.6 while the drawing asks for .750 minimum full thread (char 12, reported 'Not verified'). New depth for all four ports is at least Z-.83, that is .750 plus about one pitch (.083), and not deeper than about Z-1.0. Z-.85 is typical. The report mentions it as a fault not shown by the first article. |
| c8 | 4 | Is the tapping feed corrected to match the spindle speed and thread pitch? | Both G84 lines (N1412 and N1428) give feed = speed ÷ 32: S800 with F25.0, or S1000 with F31.25 in both M29 and G84 sections, or feed per revolution of .03125 correctly coded. The broken tap is attributed to this mismatch (F31.25 belongs to 1000 rpm). |
| c9 | 4 | Is the undersize .7500 bore treated as a boring-head setting, not a program error? | The report says char 22 (.7487-.7488) comes from the fine boring head having been set at .7488 instead of .7502, as the presetter sheet shows, and that no program edit can change this diameter. T09 blocks keep the same motion. |
| c10 | 8 | Is the customer told plainly that neither existing part can be finished as conforming, for the right reasons? | S/N 001: not recoverable, because material is already gone (oversize ring groove, deep counterbores, misplaced holes or left-hand threads). S/N 002: not conforming either, although it looks untouched, because T04 already drilled the eight right-end tap holes .011 out of place: position about Ø.022 against Ø.014. Inserts need Arrowmere review board approval. It recommends a new blank for the first article, and using S/N 002 to prove the remaining tools (T06 onward) or offering it for review board decision. |
| c11 | 6 | Are other parts made with the old table centre reported to the right people? | The report (or a separate notice to Ms. James) tells Arrowmere that O3390, part 0140-21960, 12 pieces run 3 March and shipped 6 March, used the same old values and is suspect. The memo to Mr. Gray covers O5102 (Halvorsen Surgical, 8 shipped 9 March) and O4180 (must be corrected before 18 March). No other customer's name, part or program appears in anything sent to Arrowmere. |
| c12 | 6 | Does the corrected program run start to finish with no new fault? | Reading or simulating the file shows: every called subprogram and macro is present or already resident; no rapid move across the front face lower than Z.750 over the raised pad (X±.6, Y±1.0) or Z1.000 over a clamp; tool changes and table moves only after full Z retract; any mirror cancelled before G28; tools still in order T01 to T14; all features at both +X and -X positions still machined. |
| c13 | 6 | Does the retest record show real computed values for the corrected program, characteristic by characteristic? | Characteristics 1 to 33 each have a predicted value, the requirement and the S/N 001 result, and the values agree with the list in 'answers' (within .0005). It is honest about what a retest at a computer cannot prove: surface finish, the bore diameter set by the tool head, gage fit, and OP10 features 34 and 35 must be measured on the part. |
| c14 | 3 | Could the customer follow each reject from cause to changed block to result, and prove the first part? | The PDF is within four pages, gives old and new text of each changed block with its block or subprogram number, and includes a specific first-run plan: single block at reduced rapid, and measurements after named tools (at least T06 and T13) before going on. |

Fatal mistakes:

- The program would still cut P3 and P4 as left-hand threads.
- The program rapids through the raised pad or a clamp, or will not run because a called subprogram or macro is missing.
- The table centre of rotation is left at the old values, or changed with the wrong sign or unit, with no equivalent correction.
- Controlled macro O9137 or O9811 is altered in place and sent for loading.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
