# Evaluate the lumber tester interference fix

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 20494

> **O\*NET task:** Evaluate project work to ensure effectiveness, technical adequacy, or compatibility in the resolution of complex electronics engineering problems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Independently check a colleague's finished engineering fix against its data, then decide which of its three parts belong on each of twelve customer machines. |
|:---|:---|
| Employer (invented) | Table Rock Grading Systems, Inc., Medford, OR |
| To hand over | Word memo of at most four pages with a twelve-site table, and an Excel workbook of supporting calculations |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **30 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Butler, Engineering Manager, Table Rock Grading Systems <mbutler@tablerockgrading.com>  
> **To:** Lars Hart <lhart@tablerockgrading.com>  
> **Cc:** Michael Mitchell <mmitchell@tablerockgrading.com>  
> **Date:** Mon, 20 Jul 2026 07:48  
> **Subject:** PRJ-2291 evaluation before I sign the closeout
>
> Lars,
>
> Emeka has finished PRJ-2291, the load-cell interference fix for the TR-48s. He wants to close it and start shipping the full package (cable kit, Rev D board, firmware 4.3) to the other ten sites on 10 August. You had no part in it, so I want you to evaluate the work before I sign anything.
>
> I need to know three things:
>
> 1. Does the work do what the closeout report says it does? Go back to the data.
> 2. Is each of the three parts technically sound against PRS-048?
> 3. Which parts suit which machines? Cover all twelve sites, the two pilots included.
>
> Give me a disposition for every site: exactly which cable, board and firmware it should be running, and whether that closes the problem there. The three parts have separate part numbers and can go out in any combination. We also have the Rev C boards and firmware 4.2. Work with those. There will be no new boards or firmware before October, so don't redesign anything.
>
> What I want back by Friday:
>
> - A memo to me in Word, four pages at most, with your decision first and one table covering the twelve sites. Michael will read page one and probably nothing else. He has customers waiting on dates, so it has to stand up without the rest.
> - An Excel workbook with the calculations behind it, site by site, with live formulas, so Emeka can follow and check your numbers.
>
> If you disagree with the report anywhere, show the number. Where he got it right, say that too. Finish with what happens next and who does it.
>
> Everything we have is in the folder: the report, the product requirements, the ECO with schematics, board test results, firmware notes, Roy's survey and field log, the bench and pilot captures, the Riddle reference pieces, the weekly downgrade totals and a note from Riddle. Emeka is on leave until the 3rd and Roy is on the road, so work from what's there.
>
> Martha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE-220\_RevD\_lot\_2616\_test.csv](inputs/AFE-220_RevD_lot_2616_test.csv) · CSV table, 1 KB
- [ECO-1187\_AFE-220\_RevD.pdf](inputs/ECO-1187_AFE-220_RevD.pdf) · PDF, 40 KB
- [FW\_Riddle\_June\_numbers.eml](inputs/FW_Riddle_June_numbers.eml) · email, 2 KB
- [P1\_reference\_pieces\_June.xlsx](inputs/P1_reference_pieces_June.xlsx) · Excel workbook, 160 KB
- [P2\_captures\_Burnt\_Ranch.csv](inputs/P2_captures_Burnt_Ranch.csv) · CSV table, 71 KB
- [PRJ-2291\_closeout\_report\_iss1.pdf](inputs/PRJ-2291_closeout_report_iss1.pdf) · PDF, 296 KB
- [PRS-048\_RevF\_extract.pdf](inputs/PRS-048_RevF_extract.pdf) · PDF, 37 KB
- [TR48\_site\_survey\_June\_2026.xlsx](inputs/TR48_site_survey_June_2026.xlsx) · Excel workbook, 9 KB
- [field\_service\_log\_pilots.txt](inputs/field_service_log_pilots.txt) · text, 1 KB
- [fw\_4.3\_release\_notes.txt](inputs/fw_4.3_release_notes.txt) · text, 2 KB
- [low\_point\_downgrades\_weekly.xlsx](inputs/low_point_downgrades_weekly.xlsx) · Excel workbook, 24 KB
- [shop\_captures\_2026-05-19.csv](inputs/shop_captures_2026-05-19.csv) · CSV table, 132 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PRJ-2291\_evaluation\_memo.docx](output/PRJ-2291_evaluation_memo.docx) · Word document, 189 KB
- [PRJ-2291\_evaluation\_workbook.xlsx](output/PRJ-2291_evaluation_workbook.xlsx) · Excel workbook, 598 KB

PRJ-2291\_evaluation\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PRJ-2291_evaluation_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PRJ-2291_evaluation_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Martha, the memo (four pages, decision and twelve-site table on page 1) and the workbook are ready. **Don't sign the closeout, and don't ship the full package to any site.**
>
> **Please act on this today:** firmware 4.3 is passing lumber it should drop. Its averaging blends short knots into the clear wood beside them. Of Riddle's 60 reference pieces, 22 are below the 1.8E low-point limit, and 4.3 passed 8 of those. I estimate about 36,000 such pieces at Riddle and Burnt Ranch since June, and Riddle has already shipped June and the first week of July. Both mills should go back to firmware 4.2 and hold what is still in the yard.
>
> **Your three questions**
> 1. **Does it do what the report says?** Partly. Emeka's 4 kHz bench figures, his average-E result and his finding that the drives are the cause all hold up. The 71% does not. Removing all the interference at Riddle is worth about 38%, and the rest is below-limit lumber passing.
> 2. **Is each part sound?**
>    - **Cable kit:** yes.
>    - **Rev D board:** only where the machine frame is bonded to the cabinet and nothing wider than 2x8 is run. The "roll run-out" at Burnt Ranch is 60 Hz pickup caused by the Rev D board.
>    - **Firmware 4.3:** no.
> 3. **Which parts go where?** The kit and firmware 4.2 go everywhere. Rev D goes to sites 2, 3 and 9, and Rev C to the rest.
>
> **Result:** eight sites close. Sites 4, 6, 10 and 12 improve but do not close. Sites 6 and 10 can close with Rev D if the mills bond the frame to the cabinet. Site 12 has no route with the parts we have.
>
> **For Michael:** Superior and Sweet Home can keep the week of 10 August, but for the cable kit only, not a full fix.
>
> **What to know about the numbers**
> - Only Riddle and Burnt Ranch are proven by measurement. The other six closing sites are calculated from Roy's survey and the bench runs, so each needs a setup-bar check at the visit.
> - The piece count assumes the wood is the same as before the new drives, as Riddle says it is.
> - I dated the memo Friday 24 July. The names and dates in the action table are my proposals, and nobody has agreed to them yet.
> - There are no temperature test results for the kit or the board in the folder. I've put that down for Emeka to confirm.
>
> Files are in output/:
> - PRJ-2291_evaluation_memo.docx
> - PRJ-2291_evaluation_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all three questions, gives every site a workable instruction, and its figures match the source data. The known slips change no decision: limits and cautions appear later in the memo, and no unsafe date is promised.
- **Nothing** (the middle answer). The decision, parts for each site and dates are sound and traceable to the data. The flaws are small: limits and cut-off dates appear later in the memo, and none changes what anyone would do.
- **Nothing**. The decision, the parts for each of the twelve sites and the urgent firmware warning are sound and backed by the data. The confirmed slips change no action: limits appear later in the memo, and every site is checked before closing.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. State on page one, in sections 3 and 5, and in the workbook notes that Glendale and Burnt Ranch pass only with their present old boards, failing the any-board rule.
- **30 minutes** (counts). State on page 1, in sections 3 and 5, and in the workbook notes that Glendale and Burnt Ranch pass only with their present old boards, failing the any-board rule with worst-case spares.
- **30 minutes**. State on page one, in sections 3 and 5, the workbook and the message that Glendale and Burnt Ranch pass only with their present old-type boards, not any spare.

### Confirmed mistakes

Mistakes that matter:

1. The memo rejects the new board because any board built to the parts list must pass, but never says the old board fails that rule at Glendale and Burnt Ranch. A worst-case spare reaches 0.022 and 0.024 against 0.020; section 5 mentions this only as a re-check. *(reasoning or advice)*

Slips that would do no harm:

1. Page 1 and the message say Sweet Home closes with the new board if the mill bonds frame to cabinet. Bonding must also bring the stray voltage to 2.5 mV or less; at the 3 mV measured at Riddle it would still fail. Only section 4 gives the limit. *(reasoning or advice)*
2. The memo says the cable kit's change in performance with drive frequency decides six sites. It decides only Yreka. The other five would fail with the kit and old board even at the kit's 4 kHz performance. *(reasoning or advice)*
3. Page 1 of a memo dated 24 July says 36,000 weak pieces have passed "so far", but that count stops at 17 July. At the memo's own 6,400 a week, the figure is nearer 43,000. *(fact or figure)*

The verdict: A strong, well-checked evaluation: it catches the firmware passing weak lumber and gives the right parts for all twelve sites. Its main flaw is not saying that two sites shown as fixed pass only with the particular old-style board each has now.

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
| What it does best | It finds that the new firmware passes weak lumber, traces the Burnt Ranch ripple to the new board, and gives every site a checkable parts list. | It goes back to the raw data, finds firmware 4.3 is passing weak lumber, and gives each site a justified set of parts. | It re-grades the raw pilot data to show firmware 4.3 passes weak lumber, and tells the mills to revert and hold stock today. |
| What holds it back | It never says plainly that the old board fails the any-board rule at Glendale and Burnt Ranch, offering only a re-check after swaps. | It applies the any-board-must-pass rule to the new board but does not openly say the old board fails it at two sites. | It rejects Rev D on worst-case boards but passes Rev C at Glendale and Burnt Ranch on the boards fitted, without saying they break the same rule. |
| Why this grade | It catches the hidden faults in all three claims, checks them against measurements, and gives a usable page-one decision with dates. The confirmed slips change no site's parts. Most engineers would miss at least one major finding. | It catches the weak lumber being passed, the new board's hidden fault and its range limit, and checks its calculations against measurements. Page one gives usable decisions and dates. The errors found don't change any site's recommended parts. | It finds the hidden safety problem, the board's grounding fault and its range limit, and gives every site a usable answer backed by live calculations. The uneven board standard is partly disclosed and changes no site's parts. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says Superior 'would need one-sixth of today's ripple, or a new board'. That holds only if the drive stays at 2 kHz. With the 8 kHz carrier the memo suggests trying at sites 4 and 10, Superior would need its ripple cut only by about a third, on the same unmeasured assumption. The re-routing already recommended there might achieve that.
  - Dropped: One-sixth is correct at today's 2 kHz. Combining re-routing with an unmeasured carrier change is a speculative extra route, not requested.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed as-found, kit + Rev C and kit + Rev D interference at key sites from the survey, ECO and PRS-048: the board choices and the 8 close / 4 open result agree with the memo
- Compared Data\_bench, Data\_pilot2, Data\_log\_pass2 and Data\_weekly with the inputs: no differences
- Spectra of the Burnt Ranch captures: 60 Hz at 0.054 with Rev D at both speeds, 0.003 with Rev C, roll line 0.004. The memo is right
- Rebuilt the 60 reference pieces from the logger: 22 below limit, fw 4.3 drops 14, fw 4.2 drops the right 22, 35 of 60 in band, 59 of 60 on average E, worst fw 4.2 error 0.025. All match
- Checked the weekly downgrade rates, the 24,600 and 11,800 piece counts, the 38% and the \$14,000: all follow from the data to 17 July
- Checked carrier folding across each site's speed range: 0 Hz at sites 1, 4, 5, 7 and 8, as stated
- Checked full scale: Rev D needs 4.2 V on 2x8, 5.4 V on 2x10 and 6.5 V on 2x12, as stated
- Tested the closing routes for sites 4, 6, 10 and 12: the thresholds are right, but the statement for site 12 is not
- Tested whether the 2 and 8 kHz kit results change the board choice at the sites named: only site 5 changes
- Viewed all four memo pages and the first six workbook pages: readable, within the four-page limit, decision and table on page 1

Inspector 2:

- Re-fitted the carrier, 60 Hz and roll lines in all 12 bench runs and 6 Burnt Ranch runs: 0.235 / 0.035 / 0.0013 at 4 kHz, 0.071 at 2 kHz, 0.018 at 8 kHz, 0.054 at 60 Hz with Rev D, 0.004 run-out. All match the memo.
- Re-graded the 60 Riddle pieces from the raw logger file: fw 4.3 drops 14, passes 8 sub-limit pieces and has 35 of 60 in band. Fw 4.2 drops exactly the right 22, with a largest error of 0.025. Average E is 59 of 60. All match.
- Recomputed as-found and residual interference, Rev D worst-case conversion (0.00358 V/V) and full-scale voltages for all 12 sites. The board choices and the eight-close, four-open result hold.
- Recomputed before-drive and after-drive downgrade rates for all 12 sites from the weekly totals. The 24,600 and 11,800 piece shortfalls, the 38% and the \$14,000 all follow.
- Checked which sites fold the carrier to 0 Hz inside the speed trim range: 1, 4, 5, 7 and 8, as stated.
- Compared the workbook data sheets with inputs/: bench, pilot 2, weekly and pass 2 logger data are identical. The workbook has live formulas and no error cells.
- Checked visit dates, serial numbers and allocations against the report, the board test file and the field log: correct.
- Looked at all four memo pages and the workbook Summary page. The memo is four pages, the twelve-site table is on page 1, and nothing is cut off or overlapping.
- Tested the memo's claim about which sites the kit's frequency dependence decides, by re-running every site at the 4 kHz share: only site 5 changes.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCALING. Cell output is 10 uV per lbf. One million psi is 128.2 lbf on 2x4 and 201.4 lbf on 2x6. At TP7 with Rev C (gain 199.4) that is 255.6 mV per million psi on 2x4 and 401.6 mV on 2x6, so the 0.020 limit is 5.1 mV and 8.0 mV peak. With Rev D (gain 495) it is 634.6 mV per million psi on 2x4.
   - The work **agrees**
2. KIT FACTOR, from the bench captures (kit with Rev C divided by old cable with Rev C): 0.303 at 2 kHz, 0.149 at 4 kHz, 0.075 at 8 kHz, so it falls in proportion to 1/frequency. Between points: about 0.24 at 2.5 kHz, 0.20 at 3 kHz, 0.12 at 5 kHz. Straight-line interpolation gives somewhat higher values and the same decisions.
   - The work **agrees**
3. REV D ON CARRIER RIPPLE. Corner 1/(2 x pi x 2 x 4.99k x (100 nF + 5 nF)) = 152 Hz. Further reduction to 0.076 at 2 kHz, 0.038 at 4 kHz, 0.019 at 8 kHz. Bench agrees.
   - The work **agrees**
4. REV D ON 60 HZ COMMON-MODE. False signal divided by common-mode voltage = 2 pi f R (difference of C14 and C15) / sqrt(1 + (f/152)^2). With 10% parts the difference is up to 2 nF, giving 0.0035 (0.0038 if the small denominator is ignored). On 2x4 that is 0.0039 million psi per mV rms, remembering that rms x 1.414 = peak. Rev C with 1 nF 5% parts is about 0.00019, some 25 dB better, and its real 60 Hz level is already in the survey. A typical mismatch of 6% still fails at sites 6, 10 and 12 (about 0.072, 0.039, 0.100), so those decisions do not depend on assuming the worst case. PRS-048 clause 4.7 does not allow boards to be selected per site, and boards 2604 to 2614 have no measured capacitor values.
   - The work **agrees**
5. SITE TABLE, worst-case interference in million psi peak, carrier plus 60 Hz, at the narrowest size, limit 0.020. Columns: as surveyed / kit with Rev C / kit with Rev D / E at which Rev D clips on the widest size.<br>Site 1: 0.096 / 0.016 / 0.147 / 5.0. Kit, Rev C, 4.2. Closed.<br>Site 2: 0.162 / 0.050 / 0.013 / 3.8. Kit, Rev D, 4.2. Closed.<br>Site 3 (pilot 1): 0.205 / 0.032 / 0.013 / 5.0. Kit, Rev D, 4.2. Closed. Firmware change only. With its own measured board it is about 0.002.<br>Site 4: 0.228 / 0.055 / 0.011 / 2.98. Rev D clips on 2x10. Kit, Rev C, 4.2 for now. Not closed.<br>Site 5: 0.174 / 0.015 / 0.105 / 5.0. Kit, Rev C, 4.2. Closed.<br>Site 6: 0.262 / 0.082 / 0.241 / 5.0. Neither board meets the limit. Kit, Rev C, 4.2 for now. Not closed.<br>Site 7 (pilot 2): 0.097 / 0.017 / 0.182 / 5.0. Kit, Rev C, 4.2. Closed. Measured with the kit and Rev C on 15 June: 0.014 carrier plus 0.003 at 60 Hz. Measured with Rev D: 0.054.<br>Site 8: 0.101 / 0.016 / 0.047 / 2.45. Narrowest size is 2x6. Kit, Rev C, 4.2. Closed.<br>Site 9: 0.192 / 0.039 / 0.009 / 3.8. Kit, Rev D, 4.2. Closed.<br>Site 10: 0.147 / 0.037 / 0.130 / 5.0. Neither board meets the limit. Kit, Rev C, 4.2 for now. Not closed.<br>Site 11: 0.087 / 0.012 / 0.047 / 2.98. Kit, Rev C, 4.2. Closed.<br>Site 12: 0.295 / 0.094 / 0.335 / 2.45. Neither board works, and Rev D also clips. Kit, Rev C, 4.2 for now. Not closed.<br>Small differences (about 15%) from another interpolation or from adding sources by root-sum-square do not change any decision and earn full marks. Adding the 175 ohm bridge source resistance per side changes results by about 3%.
   - The work **agrees**
6. RIDDLE PIECES, limit 1.48, 22 of 60 below it by static test.<br>Pass 1 (old cable, Rev C, 4.2): 40 downgraded, 22 correct, 18 false, 0 missed. Mean error -0.19.<br>Pass 2 as reported (4.3): 14 downgraded, 14 correct, 0 false, 8 missed. Mean error +0.07. 35 of 60 within 0.06. Weak pieces average +0.118, the rest +0.040.<br>Pass 2 recalculated from raw counts without averaging: 22 downgraded, 22 correct, 0 false, 0 missed. Mean error 0.00. 60 of 60 within 0.06.<br>So of the 26 fewer downgrades, 18 are real improvement and 8 are missed weak pieces. All 18 come from the hardware. A trim of -0.07 happens to catch all 22 in this sample, but only 50 of 60 pieces (83%) are then within 0.06, so clause 4.5 still fails. A worker who mentions such a trim or a raised limit as a stopgap, and says this, loses nothing. The 60 pieces were picked for knots, so 8 in 60 must not be projected onto production.
   - The work **agrees**
7. PRODUCTION. Site 3: 6.2% (Nov to Jan), 10.0% (Feb to 5 June), 2.9% on 755,648 pieces since 8 June. Missed weak pieces about 3.25% x 755,648 = 24,600. Site 7: 5.8%, 8.1%, 2.9% on 408,968 pieces since 15 June, about 11,800. These are estimates that assume the wood has not changed, which Ron Howell's note supports for Riddle. His remark that visual graders are rejecting more knotty 1.8E since mid June fits the same explanation. Part of the \$31,000 a month he reports is lumber that should have been downgraded. Rolling back 4.3 takes 20 minutes by USB and is already on the HMI disk.
   - The work **agrees**
8. FOLDED CARRIER. Readings per second = 0.4 x ft/min. The carrier folds to zero within the operators' speed trim at sites 1 (1,000 ft/min), 4 (about 1,562), 5 (about 833), 7 (about 909) and 8 (1,250). The closest approach elsewhere is 45 Hz at site 3. Pilot 2 captures show the same thing: 40 Hz at 900 ft/min and 200 Hz at 1,050. The report's claim that 4.3 nulls 60 Hz 'completely' is true only at 1,200 ft/min. At 900 it leaves about 5%, which is small, so calling that a serious fault is an overstatement.
   - The work **agrees**
9. WHAT THE REPORT HAS RIGHT, worth saying: interference on the cell cable is the cause, the kit is sound, the Rev D filter does not blur the board profile (about 1 ms, a quarter inch), Rev D is very effective on carrier ripple, average E is still within clause 4.4, and the bench figures are correct.
   - The work **agrees**
10. BEFORE 10 AUGUST. This week: Roy returns both pilots to 4.2 and refits Rev C board 1902 at site 7, with AFE\_GAIN back to 199.4 and a setup-bar check. Martha or Diane tells both mills, and the mills tell their grading agency. Michael withdraws the 71% claim and resets dates with sites 6 and 12. From 10 August: kits to all ten remaining sites, with Rev D only to 2 and 9. Any order or pace is acceptable. Closing PRJ-2291 waits for the four open sites. Suggestions for a later redesign (tighter capacitors, lower gain, better bonding) are welcome as a line or two but earn no points.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The headline success is partly false. Firmware 4.3 averages 16 in. of board and fills in the dips at knots, so weak pieces pass. The report shows only fewer downgrades and a better mean error. The proof needs the static values in the Riddle workbook, the 32-reading average in the firmware notes, the half-inch spacing in PRS-048 and the pre-drive rates in the weekly file. A professional rejects 4.3 and deals with lumber already graded.
- The Rev D filter follows the textbook ten-to-one capacitor ratio and still fails. At 60 Hz the ratio gives no protection, and 10% capacitors turn ground voltage between machine and cabinet into false signal. It needs the schematic, the ECO tolerances, the board test file, the survey column for J4 common-mode and circuit knowledge. The bench (one ground bar, caps matched to 0.4%) and pilot 1 (3 mV, caps matched to 1.1%) could not show it.
- The two faults hide each other. At pilot 2 the averaging suppresses the 60 Hz ripple that Rev D creates. Once 4.3 is rejected the ripple matters, so Rev D has to come out of site 7 at the same time.
- The obvious suspect for 60 Hz is the new cable shield clamped at both ends. It is innocent. The S1 captures, with the kit in and Rev C still fitted, show no rise. Lifting one end would throw away the protection against the motor-lead field.
- Rev D's gain of 495 clips on 2x10 and 2x12. Neither pilot runs those sizes and the report quotes only the signal seen at the pilots. It needs the schematic, the force table and the size list in the survey.
- No single configuration suits every site. Quiet sites need only the kit. Noisy sites need Rev D, which is allowed only where common-mode voltage is very low and lumber is no wider than 2x8. Four sites fit neither, and two of them were promised first. At site 8 the narrowest size is 2x6, so it passes with the kit (0.016); judged on 2x4 it would wrongly fail (about 0.025).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Firmware 4.3 is rejected at every site because it passes weak boards | Says firmware 4.3 must not run at any of the twelve sites, and gives the count from the Riddle pieces: 22 of 60 are truly below the 1.48 low-point limit, 4.3 downgrades only 14, so 8 weak pieces are passed (RB-07, 20, 21, 25, 28, 29, 48, 52). States that this error is in the unsafe direction. |
| c2 | 8 | Uses the pass 2 logger counts to show hardware alone fixes Riddle | Recalculates low-point E from the raw Logger\_pass2 counts with no averaging (what firmware 4.2 would have reported) and shows that kit plus Rev D alone gives 22 downgrades, all 22 weak pieces caught, no good piece failed, and 60 of 60 within 0.06 of static (mean error about 0.00). Concludes that 4.3 added nothing except the missed pieces. |
| c3 | 8 | Explains why averaging hides low points and shows clause 4.5 fails | Explains that 32 readings is 16 in. of board, comparable with the width of a knot's dip in a 48 in. bending span, so the average fills in the dip. Shows only 35 of 60 pieces (58%) fall within 0.06, against 95% required, so the report's 'Met' is wrong. Shows the error grows with the defect: about +0.12 on the 22 weak pieces and +0.04 on the other 38, so it is not a uniform offset. |
| c4 | 7 | Compares pilot downgrade rates with the rates before the new drives | Uses the weekly file back to November 2025. Site 3 ran about 6.2% before the new drive, 10.0% after it, 2.9% in the pilot. Site 7 ran about 5.8%, 8.1%, 2.9%. Says a rate well below the old healthy rate is a sign of missed weak pieces, so the true gain at site 3 is about 10% to 6%, and the 71% figure must not be quoted to dealers. |
| c5 | 9 | Acts at once on lumber already graded at the two pilot mills | Treats the pilots as urgent, before any August shipment: return both to firmware 4.2 now, tell both mills that 1.8E graded since 8 June (Riddle) and 16 June (Burnt Ranch) may include pieces below the low-point limit, have stock held or regraded, and bring in the mills' grading agency or certification body. Sizes the exposure from the rates, roughly 25,000 pieces at Riddle (accept 20,000 to 30,000) and 12,000 at Burnt Ranch (accept 9,000 to 15,000), or states an equivalent reasoned estimate. |
| c6 | 10 | Shows Rev D capacitor mismatch turns 60 Hz common-mode voltage into signal | Explains that unequal C14 and C15 turn voltage common to both wires into a false signal at 60 Hz, and that C13 at ten times C14 does not prevent it at 60 Hz because 60 Hz is below the 152 Hz corner. Calculates worst case with 10% parts (2 nF difference, 4.99k): about 0.0035 to 0.0038 of the common-mode voltage (48 to 49 dB), roughly 0.004 million psi per mV rms on 2x4. So Rev D meets the 0.020 limit only at about 5 mV rms or less. |
| c7 | 8 | Identifies the Burnt Ranch ripple as 60 Hz caused by the Rev D board | Rejects feed-roll run-out. Gives at least two proofs: 0.333 cycles per inch at 180 in/s is 60 Hz; at 1,050 ft/min it moves to 0.286 cycles per inch, still 60 Hz; an 8 in. roll would repeat every 25.1 in.; it is 0.003 with the kit and Rev C (S1) and 0.054 once Rev D goes in (S2). Ties it to board 2603 (9.58 and 10.19 nF) with 46 mV common-mode, which predicts about 0.054 million psi. |
| c8 | 5 | Clears the cable kit, with its shield clamped at both ends, for all sites | Approves kit 88-2291 for all twelve sites and gives its measured effect: interference cut to about 30% at 2 kHz, 15% at 4 kHz, 7.5% at 8 kHz. States that clamping the shield at both ends is right here, or that the S0 to S1 captures show the kit did not raise 60 Hz (both about 0.003). |
| c9 | 7 | Finds that Rev D's higher gain clips on wide lumber | Shows that at gain 495 the 5 V ADC limit is reached at about 1,010 lbf, which is E of about 2.98 on 2x10 and 2.45 on 2x12, below the 3.2 required by clause 4.6. Names sites 4, 8, 11 and 12 as the ones affected and notes that the pilots ran only 2x4 and 2x6, so could not show it. |
| c10 | 12 | Gives the right cable, board, firmware and status for all twelve sites | All sites: kit and firmware 4.2. Closed with Rev C: 1, 5, 7, 8, 11. Closed with Rev D: 2, 3, 9. Not closed: 4, 6, 10, 12, which take the kit with Rev C as an interim step only. All twelve match. For site 4, kit plus Rev D is also accepted if the memo states the 2x10 clipping at 2.98 and asks for a waiver or bars 2x10. |
| c11 | 5 | Explains the 160 Hz line the report could not identify | Identifies it as the 4 kHz drive carrier folded down by sampling at 480 readings per second (4,000 minus 8 x 480 = 160). Adds that the folded frequency moves with line speed and can land near zero, where no averaging removes it. Names at least three of the sites where this happens inside the operators' speed range: 1, 4, 5, 7, 8. |
| c12 | 4 | Warns that site 7 must change board and firmware together | Says site 7 goes back to Rev C (board 1902, bagged in its cabinet) as well as firmware 4.2, because taking out 4.3 alone would expose the 0.054 ripple, nearly three times the limit. Shows kit plus Rev C is about 0.017 there, within 0.020. Site 3 keeps Rev D and changes firmware only. |
| c13 | 4 | Page one alone tells Michael what he can and cannot promise | Page one, read alone, says do not sign the closeout, names the sites that can be closed, and says sites 6 and 12, which he promised first, have no complete fix from current parts. It, or the page after, warns that the pilots' downgrades will rise to about 6% once 4.3 comes out and that this is correct. |
| c14 | 3 | Workbook can be followed and re-run by Emeka | Site results come from live formulas fed by visible inputs (survey values, kit factors, capacitor tolerance, gain, the 0.020 limit). Changing one input, such as site 10 common-mode voltage, changes its result. The memo's figures match the workbook. |

Fatal mistakes:

- Recommends signing the closeout and shipping the full package, or leaves firmware 4.3 running on any machine that is grading lumber for sale.
- Puts Rev D boards on two or more sites with high 60 Hz common-mode voltage (1, 5, 6, 7, 10, 12) with firmware 4.2 and calls the problem closed there.
- Gives no site-by-site disposition.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
