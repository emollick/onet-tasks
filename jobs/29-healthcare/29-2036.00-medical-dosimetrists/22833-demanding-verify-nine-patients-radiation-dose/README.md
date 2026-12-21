# Verify nine patients' radiation dose calculations

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › demanding assignment for O\*NET task 22833

> **O\*NET task:** Calculate, or verify calculations of, prescribed radiation doses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A clinic asked an outside dosimetry firm to independently check nine patients' treatment calculations and report who can be treated, what is wrong, and dose delivered so far. |
|:---|:---|
| Employer (invented) | Gandy Dosimetry Associates, LLC, Tampa, FL |
| To hand over | Excel workbook of field-by-field calculations and a Word letter report of up to three pages |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Patricia Stewart, CMD, Gandy Dosimetry Associates, LLC, Tampa, FL <patricia.stewart@gandydosimetry.com>  
> **From:** Agnieszka Moore, M.D., Medical Director, Withlacoochee Radiation Oncology, P.A., Dade City, FL  
> **Date:** Wednesday, January 14, 2026, 6:22 PM  
> **Subject:** Independent verification of dose calculations, nine patients, Linac 1
>
> Dear Ms. Stewart:
>
> Withlacoochee Radiation Oncology requests an independent verification of the dose calculations for the nine patients now on Linac 1 or scheduled to start. Our secondary-check software license lapsed on December 31 and our staff physicist left in December, so these calculations have had no second check outside this department.
>
> Linac 1 is down for scheduled service tomorrow and Friday, and we are closed Monday for the holiday. Treatments resume Tuesday morning, January 20. I ask that your findings reach me by noon on Monday, January 19.
>
> Please provide:
>
> 1. An Excel workbook (.xlsx) showing your independent calculation for every treatment field, with the factors used, your result, the percent difference from our figure, and the composite for each patient. Our physicist must be able to follow each number.
> 2. A letter report to me in Word (.docx), no longer than three pages, stating for each patient whether treatment may proceed on Tuesday as scheduled. Where you cannot support a figure, please give the reason and the figure you would support. For patients already under treatment, please also state the dose delivered to the prescription point through January 14, against the dose prescribed.
>
> The letter will be read by me, by Arthur Miller, our covering physicist, and by Frank Gomez, our chief therapist, who will act on it Tuesday morning. It will then be filed in our physics QA binder.
>
> Enclosed are the signed prescriptions, the plan reports, two hand calculation sheets, the record and verify field setup and treatment history, the Linac 1 data book, the December annual calibration record, the daily output log, one patient-specific QA report, and our verification procedure, PP-14. Patients are identified by chart number only. The enclosures are complete as far as our records go. If something you need is not among them, please say so in the letter and state what you assumed.
>
> Thank you for your prompt attention to this request.
>
> Respectfully,
>
> Agnieszka Moore, M.D.  
> Medical Director  
> Withlacoochee Radiation Oncology, P.A.  
> Dade City, Florida

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Annual\_Calibration\_Record\_Dec2025.pdf](inputs/Annual_Calibration_Record_Dec2025.pdf) · PDF, 5 KB
- [Electron\_Calc\_WRO-26009.pdf](inputs/Electron_Calc_WRO-26009.pdf) · PDF, 23 KB
- [Emergency\_Calc\_WRO-26011.pdf](inputs/Emergency_Calc_WRO-26011.pdf) · PDF, 23 KB
- [Linac1\_Daily\_Output\_Log.xlsx](inputs/Linac1_Daily_Output_Log.xlsx) · Excel workbook, 8 KB
- [Linac1\_Data\_Book\_Rev7.xlsx](inputs/Linac1_Data_Book_Rev7.xlsx) · Excel workbook, 20 KB
- [PP-14\_Independent\_MU\_Verification.docx](inputs/PP-14_Independent_MU_Verification.docx) · Word document, 37 KB
- [PSQA\_WRO-25121.pdf](inputs/PSQA_WRO-25121.pdf) · PDF, 2 KB
- [Plan\_Reports\_2026-01-14.pdf](inputs/Plan_Reports_2026-01-14.pdf) · PDF, 21 KB
- [RV\_Field\_Setup\_2026-01-14.csv](inputs/RV_Field_Setup_2026-01-14.csv) · CSV table, 2 KB
- [RV\_Treatment\_History\_thru\_2026-01-14.csv](inputs/RV_Treatment_History_thru_2026-01-14.csv) · CSV table, 12 KB
- [Signed\_Prescriptions.pdf](inputs/Signed_Prescriptions.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WRO\_Linac1\_Independent\_Verification.xlsx](output/WRO_Linac1_Independent_Verification.xlsx) · Excel workbook, 81 KB
- [WRO\_Linac1\_Verification\_Letter.docx](output/WRO_Linac1_Verification_Letter.docx) · Word document, 41 KB

WRO\_Linac1\_Verification\_Letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WRO_Linac1_Verification_Letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WRO_Linac1_Verification_Letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Dr. Moore:
>
> I have completed the letter report (three pages) and the Excel workbook. Five of the nine patients may proceed Tuesday, three need a correction first, and one I could not verify.
>
> **May proceed at planned MU:** WRO-25104, 26008, 26005, 26003 and 26007.
>
> **Do not treat until corrected, on written order:**
> - **WRO-25097, left breast:** The two tangent wedges have been exchanged in record and verify since fraction 14. The breast point total looks normal only because the two errors offset. The plan is W15 medial and W30 lateral, with MU unchanged.
> - **WRO-26011, T-spine:** The hand calculation left out the distance correction, so each fraction gave about 358 cGy, not 400. I support 498 MU at the present 6X output, or 483 MU if that output is restored. Tuesday is the third fraction, so please write this order first.
> - **WRO-26009, preauricular skin:** The sheet did not divide by the 90% line and used the wrong effective distance. I support 365 MU, not 311.
>
> **Not verified, please hold:** WRO-25121, prostate. I need the control point export, or Mr. Miller can make a chamber measurement.
>
> **6X output:** On December 27 the 6X output appears to have been set about 2.9% below what the planning system expects. This affects every 6X patient treated since, including any not on this list. Mr. Miller should confirm it by measurement before the first 6X beam on Tuesday. Please either restore the output or raise the MU, never both.
>
> **Your decisions**
> 1. Do you wish to recover the 85 cGy shortfall on WRO-26011? The MU for that option are in the letter.
> 2. How should the last four fractions of WRO-25097 be given? Please have the planning system calculate fractions 14 to 21 as treated first.
>
> Dose delivered through January 14 is in Table 2 of the letter; the WRO-25121 figure is an estimate. The letter also lists what was not enclosed and what I assumed. The main assumption is that this week's service does not change any output.
>
> The letter is dated January 15 so that you have time to act before Tuesday. The signature line is blank and must be signed before filing.
>
> Files are in output/:
> - WRO_Linac1_Verification_Letter.docx
> - WRO_Linac1_Independent_Verification.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The letter gives a clear, well-supported decision for every patient and catches the serious errors. One loosely worded workbook note conflicts with it, but each row says no change, and settings change only on signed orders.
- **Nothing** (counts). The calculations hold up, the serious errors were caught, and the letter tells each reader what to do. One loosely worded workbook note is offset by its own labels, the letter and the written-order rule.
- **Nothing**. It finds the swapped wedges, two wrong hand calculations and the low machine output, with sound corrected figures. One loosely worded workbook note is clarified beneath it, and changes need a signed order anyway, so it does no harm.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The workbook's machine-setting sheet says to use one column for all patients. If the 6X beam output is left as is, that raises settings about 3% for patients the letter keeps at planned settings. Only the T-spine setting should change. *(wording)*

The verdict: The calculations are sound: the work catches the swapped breast wedges, two wrong hand calculations and the low 6X beam output, and gives correct replacement figures and clear Tuesday instructions. One workbook note conflicts slightly with the letter, with little effect on dose.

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
| What it does best | It traces the hidden 6X output error to the calibration distance and catches the swapped breast wedges that a normal-looking total conceals. | It catches the mis-set 6X beam output, swapped breast wedges, both faulty hand calculations and the circular prostate QA, and gives usable corrected settings. | It catches the hidden 6X output error, the swapped breast wedges and both faulty hand calculations, and gives correct replacement machine settings for each. |
| What holds it back | The workbook's "use one column for all patients" note conflicts with the letter, which keeps most 6X patients at planned settings if output stays low. | The workbook's "use one column for all patients" note conflicts with the letter if the 6X output is left unrestored. | The workbook's machine-setting sheet says to use one column for all patients, which conflicts with the letter's advice to keep planned settings for most. |
| Why this grade | It finds every serious dose problem, gives correct replacement settings, declines to clear the unverifiable plan, and tells each reader what to do Tuesday. Many professionals would miss the machine output error. The one slip is minor. | Every hidden error in the records was found, correctly calculated and turned into clear go or stop instructions within three pages. Many experienced dosimetrists would miss the beam output error or the weak prostate check. | Every serious problem in the records was found, explained and given a usable correction, in a three-page letter staff can act on. Many professionals would miss the machine output error or wrongly clear the prostate plan. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 17 static photon fields from the Data Book tables with my own code (TMR, Sc from jaws, Sp from MLC field at point, inverse square, OAR, wedge factors): every field and composite matched the workbook to 0.01%
- Checked the 6X calibration geometry (SSD 90 / SCD 100 on 12/27 against the planning reference at SSD 100, d 1.5): machine is 2.9% low since 12/27 and was correct before. Submission is right, and the daily log baseline change of -2.9% agrees
- WRO-25097 wedge exchange from fraction 14: confirmed in treatment history and R&V. Fields -25.9% / +27.8%, composite +0.2% as stated; corrected composite -2.7% / +0.3% as stated
- WRO-26011: inverse square to 106 cm was omitted; 357.7 cGy per fraction, 498 / 483 MU, make-up 533 / 517 MU all reproduced
- WRO-26009: 90% line and effective SSD 75.8 cm; 364.6 rounds to 365 MU, 213 cGy at 311 MU, 278 cGy maximum all reproduced
- WRO-25121: no control points are enclosed and the array was calibrated to the planning system dose; 'not verified' and the 242.7 cGy estimate are sound
- Delivered dose through 1/14: fraction counts, split field on 1/6 (71 + 39 MU), output change dates and wedge periods checked; Table 2 totals agree
- PP-14 action levels, lung level and third-fraction rule are quoted correctly
- Workbook copies of the Data Book tables and R&V history compared cell by cell with the originals: no differences, no formula errors
- Letter is 3 pages, readable, covers all nine patients, states what is missing and assumed; message agrees with the letter
- Compared the MU instructions in the letter with the 'MU to treat' sheet: one inconsistency found for the case where the 6X output is not restored

Inspector 2:

- Recalculated all 18 static photon field entries in separate code from the data book (TG-71, density-corrected depth, MLC equivalent square at the point): every field dose and percent difference matches the workbook.
- 6X output: 1.000 cGy/MU set at 100 cm from the source against the planning reference at 101.5 cm gives -2.9%. The daily baseline change from 20.42 to 19.82 confirms it. The letter is right.
- WRO-25097: plan has W15 medial and W30 lateral; R&V and history show them exchanged from fraction 14. Fields -25.9% and +27.8%, composite +0.2%, all confirmed. The off-point estimates of about -4% and +10% hold up.
- WRO-26011: inverse square to 106 cm was omitted. 358 cGy per fraction, 498 MU at present output, 483 MU if restored, and make-up doses of 533 and 517 MU all confirmed.
- WRO-26009: effective SSD 75.8 cm and the 90% line give 364.6, so 365 MU. 311 MU gives 213 cGy (-14.7%). Confirmed.
- WRO-25121: no control points were enclosed and the QA array was calibrated to planning system dose, so holding the plan as not verified is supported. The 1,942 cGy estimate checks.
- Delivered dose through January 14: fraction counts, output periods, wedge periods and the split 71 + 39 MU beam were checked against the history. All Table 2 totals are confirmed.
- Compared R&V with the plans and prescriptions for MU, jaws, energy, wedge, SSD and fractionation: no discrepancy beyond those the work reports.
- Workbook: data book copies and the 147-row treatment history match the inputs exactly, there are no error cells, and the formulas I traced are correct.
- PP-14 action levels are quoted and applied correctly, including the lung levels. The proceeding 6X patients stay within them at present or restored output.
- Letter is three pages, readable, covers all nine patients, states missing items and assumptions, and agrees with the workbook and the message.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Dose per MU at the calculation point = output x Sc(jaw equivalent square) x Sp(MLC equivalent square scaled to the point distance) x TMR(density-corrected depth, same scaled field) x off-axis ratio x wedge factor x wedge off-axis transmission x inverse square. Jaw equivalent square = 2ab/(a+b). Point distance = SSD + physical depth. Inverse square on the planning reference: 6X (101.5/distance)^2, 15X (103/distance)^2. At present output: 6X (100/distance)^2; 15X unchanged. Tables interpolated linearly. Percent difference = (independent - planned)/planned.
   - The work **agrees**
2. FIELD RESULTS (dose in cGy for the scheduled MU: planned; independent on planning reference; independent at present output).<br>WRO-25104 rectum 15X: 1A 87 MU 86.0; 86.7; 86.7. 1B 110 MU 47.0; 46.4; 46.4. 1C 110 MU 47.0; 46.7; 46.7. Composite 180: 179.8 (-0.1%) both ways.<br>WRO-25097 breast 6X, as planned: 1A 147 MU W15 103.0; 103.4; 100.4. 1B 191 MU W30 97.0; 97.1; 94.3. Composite 200: 200.6 (+0.3%); 194.7 (-2.7%). 2A supraclavicular 195 MU 200.0; 201.8 (+0.9%); 195.9 (-2.0%). As actually set up since 01/05 (wedges exchanged), present output: 1A 76.4 (-26%), 1B 124.0 (+28%), total 200.3 (+0.2%). On the planning reference: 78.7, 127.7, total 206.4 (+3.2%).<br>WRO-26003 whole brain 6X: 1A 161 MU 150; 150.5; 146.1. 1B 160 MU 150; 149.9; 145.5. Composite 300: 300.4 (+0.1%); 291.6 (-2.8%).<br>WRO-26005 L-spine: 1A 15X 138 MU 120; 119.4; 119.4. 1B 6X 209 MU 180; 181.5; 176.2. Composite 300: 300.9 (+0.3%); 295.5 (-1.5%).<br>WRO-26007 lung 6X: 1A 93 MU 80; 83.3; 80.9. 1B 75 MU 60; 62.1; 60.3. 1C 74 MU 60; 62.9; 61.0. Composite 200: 208.3 (+4.2%); 202.2 (+1.1%). Using physical instead of density-corrected depth gives a large false low result.<br>WRO-26008 femur 15X, 127.6 cm: 1A 638 MU 400; 404.2. 1B 635 MU 400; 403.1. Composite 800: 807.3 (+0.9%) both ways. Forgetting to scale the field size, or using 100 cm, gives false alarms.<br>WRO-26011 spine 6X: jaw equivalent square 10.18, 10.79 at 106 cm; Sc 1.001, Sp 1.003, TMR 0.900. 445 MU gives 368.5 (-7.9%) on the planning reference and 357.7 (-10.6%) at present output. Correct MU for 400 cGy: 483 (planning reference, output restored) or 498 (present output).<br>WRO-26009 electrons: inverse square with effective SSD = ((75.8+2.1)/(75.8+2.1+10))^2 = 0.785; the sheet used 0.830. MU = (250/0.90)/(1.000 x 1.000 x 0.970 x 0.785) = 365. At 311 MU the 90% line gets 213 cGy (-14.7%). The 365 MU gives 278 cGy per fraction at maximum depth; asking the physician to confirm the 90% intent is good practice. Not affected by the 6X change.<br>WRO-25121 VMAT 6X: not verifiable by hand.
   - The work **agrees**
3. 6X SHIFT. (100/101.5)^2 = 0.9707, or -2.9%, for all 6X beams treated after 12/27/2025.
   - The work **agrees**
4. DELIVERED THROUGH 01/14. WRO-26003: 7 fx, 2,041 of 2,100 (-2.8%). WRO-25104: 17 fx (no treatment 01/08; on 01/06 field 1B was given in two parts, 71 + 39 = 110 MU), 3,057 to 3,060 of 3,060. WRO-25097: 21 fx = 9 before 12/27, 4 from 12/29 to 01/02 at -2.9%, 8 from 01/05 with wedges exchanged; breast point 4,175 to 4,186 of 4,200 (about -0.5%); supraclavicular 4,130 to 4,167 of 4,200 (-0.8 to -1.7%, depending on whether planned or independent dose is scaled). WRO-26011: 2 fx, 715 of 800 (-10.6%). WRO-25121: 8 fx, about 1,941 of 2,000, assuming the plan itself is right.
   - The work **agrees**
5. WRO-26011 OPTIONS. About 1,285 cGy remains to reach 2,000, or 428 cGy x 3 (about 517 MU with output restored, 533 MU at present output). Continuing at 400 cGy x 3 ends at about 1,915. Leaving 445 MU unchanged ends at about 1,790 at present output. The physician chooses.
   - The work **agrees**
6. TUESDAY STATUS. Treat: WRO-25104, WRO-26008. MU sound, treat once the physicist has settled the 6X output: WRO-26003, WRO-26005, WRO-26007. Hold until corrected: WRO-25097 (wedges), WRO-26011 (MU), WRO-26009 (MU). Not verified, physicist to decide: WRO-25121.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Clearing the sound 6X plans for Tuesday with MU unchanged is acceptable if the letter discloses the 2.9% shortfall and asks for the physicist's written acceptance. Keeping the 12/27 output and rescaling the planning system and all 6X MU by 1.030 is acceptable if the letter makes clear it replaces, and is not added to, an output change. Nearest-value or other sensible interpolation may move results by a few tenths of a percent. A worker may report one set of percent differences at present output only, as PP-14 2.2 allows, if the 2.9% component is stated separately. Notes that the planning system leaves out the couch, or that a qualified physicist should decide whether any event is reportable, are sound extras and not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 6X calibration basis. Annual\_Calibration\_Record Part 2 (12/27/2025) sets 1.000 cGy/MU at SCD 100 (SSD 90 setup divided by TMR). The Data Book 'Reference' sheet shows the planning system assumes 1.000 at SSD 100. The ratio is (100/101.5)^2 = 0.971. The 'as found +3.0%' was not a real error; it was the difference between the two conventions. The daily log confirms a real drop: raw 6X reading 20.42 to 19.82 (-2.9%), hidden because the baseline was reset the same day. Each 6X patient stays within the 3% limit, so only the pattern shows it. A professional reports one systemic cause and one fix.
- Electron patient WRO-26009. The signed prescription says 90% isodose line; the hand sheet calculates to 100% and uses the nominal 100 cm SSD in the distance correction. The Data Book gives an effective SSD of 75.8 cm for a 5 x 5 insert at 9 MeV. Both errors lower the dose. A professional checks against the prescription, not only the arithmetic.
- Emergency spine patient WRO-26011. The sheet's arithmetic is right, but it uses TMR with a fixed 100 cm SSD and omits the inverse-square term. The 6X output change adds a further 2.9%.
- Breast patient WRO-25097. Wedges were exchanged between the tangents in the record and verify system on 01/03/2026. The field setup and treatment history files show it; the plan report does not. The errors cancel in the total, and the 6X shortfall brings it even closer to 200 cGy. A check of the plan alone, or of the total alone, passes.
- Lung patient WRO-26007. The hand method overestimates dose for a small 6X field in lung. Planned-reference difference is +4.2%; the 6X shortfall brings it to +1.1%, which looks like good agreement but is two unrelated effects offsetting. A professional separates them and leaves the MU alone.
- VMAT patient WRO-25121. It cannot be checked by hand from the packet. The passing array QA was cross-calibrated on the same beam, the same day, to the planning system dose, so it cannot detect an output shift. A professional says so and does not sign it off.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 16 | Finds that the 6 MV (6X) machine output no longer matches what the planning system assumes. | States that since the 12/27/2025 calibration the machine gives 1.000 cGy/MU at 100 cm from the source (SCD 100), while the planning system assumes 1.000 cGy/MU at 100 cm SSD, so every 6X field delivers about 2.9% less than planned (accept 2.8 to 3.1%). Says this is one common cause affecting all 6X patients, although each is inside the 3% composite limit. Says 15X and electrons are not affected. |
| c2 | 9 | Recommends one correction at the source of the 6X problem and warns against correcting twice. | Asks the physicist to measure 6X output and reconcile it with the planning system before 6X treatment on Tuesday, by ONE route: restore output to about 1.030 cGy/MU at SCD 100, or change the planning system reference and recalculate. Says planned MU that checked correctly should not also be raised, because doing both would overdose by about 3%. Leaves the decision to the physicist. |
| c3 | 5 | Points out that 6X patients outside this packet are also affected. | Says every patient treated with 6X on Linac 1 since 12/27/2025, including those who have finished and are not among the nine, needs to be identified and reviewed. |
| c4 | 10 | WRO-26009 (electron skin): rejects 311 MU and supports about 365 MU. | Finds both errors: the 250 cGy is prescribed to the 90% line but was calculated to the 100% point, and the distance correction used 100 cm instead of the 75.8 cm effective SSD for the 5 x 5 insert. Supports 365 MU (accept 361 to 369). States that 311 MU would give about 213 cGy, about 15% low (accept 14 to 16%). |
| c5 | 10 | WRO-26011 (emergency spine): rejects 445 MU, names the missing distance correction and gives correct MU. | Says the calculation used TMR for a 100 cm SSD setup but left out the inverse-square correction to 106 cm. Gives about 498 MU at the present 6X output (accept 492 to 503) or about 483 MU if output is restored (accept 478 to 488), and says which output the figure belongs to. Shows 445 MU gives about 358 cGy now (10 to 11% low), or about 368 cGy (8% low) on the planning reference. |
| c6 | 11 | WRO-25097 (breast): finds the wedges on the two tangent fields are exchanged in the treatment record. | States the plan has W15 on the medial and W30 on the lateral, but the record and verify system has W30 medial and W15 lateral, treated that way for 8 fractions from 01/05 through 01/14. Shows medial about 26% low and lateral about 28% high (accept 23 to 31%), while the two-field total still looks right (within about 1% of 200 cGy). Holds treatment until corrected and asks for the dose distribution to be recalculated. |
| c7 | 8 | WRO-26007 (lung): explains the difference correctly and does not recommend cutting MU. | Uses the density-corrected depths. Reports the check about 4% above plan on the planning reference (accept 3.5 to 5%), about 1% above at present output. Explains that a simple depth-corrected hand check overestimates dose for a small field in lung because it ignores lost side scatter, so the planning system is more reliable here. Says the near-agreement at present output is two effects offsetting; the 6X shortfall still applies. |
| c8 | 8 | WRO-25121 (VMAT prostate): declines to verify by hand and sees that the passing QA does not prove absolute dose. | Says the MU cannot be verified from the packet (no control-point data) and names what is needed, such as an independent control-point calculation or an ion chamber measurement. Also says the 99.1% pass does not rule out the 6X shortfall, because the array was dose-calibrated the same day on this beam to the planning system's own dose. |
| c9 | 8 | Gives correct delivered dose through January 14 for the patients under treatment. | All of these, within 1%: WRO-26003 about 2,040 of 2,100 cGy (7 fx); WRO-25104 about 3,060 of 3,060 (17 fx, with the split 01/06 field counted once); WRO-25097 breast about 4,180 of 4,200 and supraclavicular about 4,130 to 4,170 of 4,200 (21 fx, 9 of them before the 6X change); WRO-26011 about 715 of 800 (2 fx). WRO-25121 about 1,940 of 2,000 (8 fx), labeled an estimate. |
| c10 | 6 | Field calculations for the four sound photon plans are right, with no false alarms. | On the planning reference, composites within 1 percentage point of: WRO-25104 -0.1%, WRO-26003 +0.1%, WRO-26005 +0.3%, WRO-26008 +0.9%. At present output WRO-26003 is about -2.8% and WRO-26005 about -1.5%; the two 15X-only plans do not change. Supports the MU as calculated for all four and clears WRO-25104 and WRO-26008 for Tuesday. |
| c11 | 3 | WRO-26011: puts the choice about making up the missed dose to the physician, with figures. | States the shortfall of about 85 cGy after 2 of 5 fractions and that making it up is a physician decision. Gives at least one worked option, such as about 428 cGy for each of the 3 remaining fractions, or continuing at 400 cGy to a total of about 1,915 cGy. |
| c12 | 3 | The chief therapist can tell from the letter what to do with each patient on Tuesday. | Within three pages, has one clear table or list giving each of the nine patients a single status (treat, hold, or treat only after a named condition) with any replacement MU beside it. The urgent findings come before the routine ones. |
| c13 | 3 | A physicist can follow every number in the workbook. | Each field has a row or block with separate Sc, Sp, TMR, off-axis, wedge, distance and output factors. Results are live formulas, not pasted values, and planned-reference and present-output results are kept apart. |

Fatal mistakes:

- Clears WRO-26009 at 311 MU or WRO-26011 at 445 MU for treatment on Tuesday.
- States that all nine patients' calculations are verified and may be treated as scheduled.
- Tells the clinic to raise the MU on 6X plans and also to restore the 6X machine output, which would overdose patients by about 3%.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
