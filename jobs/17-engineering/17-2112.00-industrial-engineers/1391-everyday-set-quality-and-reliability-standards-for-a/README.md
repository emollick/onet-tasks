# Set quality and reliability standards for a faucet

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Industrial Engineers](../README.md) › everyday assignment for O\*NET task 1391

> **O\*NET task:** Analyze statistical data and product specifications to determine standards and establish quality and reliability objectives of finished product.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the finished product quality standard for a new sensor faucet, setting test limits, capability, yield, life and field return objectives from pilot, life test and warranty data. |
|:---|:---|
| Employer (invented) | Pulaski Brass & Fixture Company, Chicago, IL |
| To hand over | Completed quality standard (Word) and calculation workbook (Excel) |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order QMS-26-0417**
>
> **Opened:** Wed 11 March 2026  
> **Requested by:** Winona Greene, Quality Manager (wgreene@pulaskibrass.com)  
> **Assigned to:** Jordan Moreno, Industrial Engineering  
> **Due:** Wed 18 March 2026  
> **Subject:** Finished Product Quality Standard for the SF-240 faucet
>
> Jordan,
>
> The SF-240 sensor faucet goes to release review on Tuesday 24 March, and production starts Monday 20 April. It needs a Finished Product Quality Standard before the review. Please prepare FPS-240 Rev A.
>
> The standard should set:
>
> - production test limits and capability objectives for the five final test characteristics
> - the first-pass yield objective
> - the B10 life and warranty reliability objectives
> - the 12-month field return objective, using the SF-200 as the baseline
>
> Follow QP-14. The pilot data covers all three lots, and Emeka's build log is in the same file. The life test finished last month. Pedro pulled the SF-200 claims on 2 March.
>
> If anything falls short of its objective, put it in section 7 with what it would take to close it. Propose an owner and a date for each action. Caleb has Product Engineering and Adam Weber has Manufacturing Engineering. I will confirm the dates with them at the review.
>
> Please attach to this work order:
>
> 1. `FPS-240_RevA.docx`, the completed standard on form QF-14-2, ready for signature
> 2. `FPS-240_calculations.xlsx`, the calculation workbook, laid out so Caleb's group can check the numbers
>
> **Attachments**
>
> - PS-240_product_specification_revC.pdf
> - QP-14_quality_objectives_revF.pdf
> - QF-14-2_FPS_form_revD.docx
> - SF-240_pilot_final_test.xlsx
> - LT-2601_life_test_log.xlsx
> - SF-200_warranty_extract.xlsx
>
> Winona

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LT-2601\_life\_test\_log.xlsx](inputs/LT-2601_life_test_log.xlsx) · Excel workbook, 7 KB
- [PS-240\_product\_specification\_revC.pdf](inputs/PS-240_product_specification_revC.pdf) · PDF, 7 KB
- [QF-14-2\_FPS\_form\_revD.docx](inputs/QF-14-2_FPS_form_revD.docx) · Word document, 39 KB
- [QP-14\_quality\_objectives\_revF.pdf](inputs/QP-14_quality_objectives_revF.pdf) · PDF, 6 KB
- [SF-200\_warranty\_extract.xlsx](inputs/SF-200_warranty_extract.xlsx) · Excel workbook, 59 KB
- [SF-240\_pilot\_final\_test.xlsx](inputs/SF-240_pilot_final_test.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FPS-240\_calculations.xlsx](output/FPS-240_calculations.xlsx) · Excel workbook, 289 KB
- [FPS-240\_RevA.docx](output/FPS-240_RevA.docx) · Word document, 42 KB

FPS-240\_RevA.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FPS-240_RevA.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FPS-240_RevA.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Winona,
>
> FPS-240 Rev A and its calculation workbook are attached. The standard is ready for signature, but **it can only issue as Preliminary**. Flow is class A and misses its capability objective. Under QP-14 section 9, product may ship only with 100% final test to the production test limits until that gap closes.
>
> **Objectives set**
>
> | Item | Pilot or test result | Objective |
> |---|---|---|
> | First-pass yield | 96.7% (116 of 120) | 96.5% |
> | B10 life, actuations | 582,007 lower bound | 550,000 (the specification requires 500,000) |
> | Warranty reliability, heavy duty | 98.3% lower bound | 98% |
> | 12-month returns per 1,000 | 16.96 for the SF-200 | 10.9 |
>
> Sensing range, shut-off delay and leak rate meet their Ppk objectives. The production test limits are in section 2 of the standard.
>
> **Gaps, with proposed owners and dates**
>
> - **Flow, Ppk 1.46 against 1.67.** The average is too high, at 0.462 gpm. It needs to be 0.4568 or less.
>   - Adam checks the supply pressure and flow meter on test station FT-03 by 27 March. An error of about 1 psi would be as large as the shift needed.
>   - If the station is right, Caleb re-targets the regulator insert, with the gap closed by 15 May. I have no supplier lead time behind that date.
> - **Standby current, Ppk 0.96 against 1.33 (class B).** The average is on design, but the unit-to-unit spread is too wide. Caleb finds and tightens the part that varies, probably the voltage regulator, by 29 May.
>
> **To raise at the review**
>
> - **FT-03 limits:** In the pilot, FT-03 judged units against the PS-240 limits. The production test limits must be loaded before the first shipment. This has no owner yet; I suggest Adam.
> - **Control module:** The humidity report (VR-2607) is due 30 April, ten days after production starts. I took no reduction for that cause. If it passes, the returns objective becomes 10.0.
> - **Life test unit 7:** The lab logged it as flooded by a burst hose, not a product failure, so I kept it as suspended. Counted as a failure, the B10 lower bound would be 494,913, below the requirement.
>
> **Data left out:** Lot P1 is excluded from sensing range and yield because it was built with the earlier firmware. Section 8 lists everything else left out.
>
> I left the signatures and approval dates blank, and the issue date reads "On signature".
>
> Files are in output/:
> - FPS-240_RevA.docx
> - FPS-240_calculations.xlsx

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

- **Nothing**. The form is complete and follows the company procedure. Key figures I recalculated from the source data matched. Both shortfalls are stated openly, with causes, fixes, owners and dates, so it can go to review and signature.
- **Nothing** (counts). The form is complete and follows the company procedure. My recalculation of the main figures matched. Both shortfalls are stated openly with causes, fixes, owners and dates, so it can go to the review for signature.
- **Nothing**. The form is complete and follows the company procedure. I recalculated the main figures from the source data and they matched. Both shortfalls are stated openly, with fixes, owners and dates, so it can go to review and signature.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The standard is ready for signature: its limits, objectives and Preliminary status follow the company procedure and match the source data when recalculated. It states the flow and standby current shortfalls plainly, with fixes, owners and dates. No mistakes were found.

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
| What it does best | Every objective follows the company procedure correctly, and a live-formula workbook lets the engineers trace each number back to the raw data. | Every limit and objective follows the procedure correctly, including the data exclusions, and traces to live formulas that Caleb's group can check. | Every limit and objective follows the company procedure correctly, with the right data excluded, live formulas, and a Preliminary status forced by the flow gap. |
| What holds it back | The warning that batteries will probably need changing within warranty at heavy duty sits only in the workbook, not in the standard. | The flow fix is confirmed only in mid-May, after production starts, and the standard does not spell out what that means for launch. | Section 7 is dense, and the battery-life shortfall at heavy duty appears only in the workbook rather than plainly in the standard. |
| Why this grade | It avoids the traps in the data, correctly marks the standard preliminary because water flow falls short, and gives practical fixes with owners and dates. The manager could take it to the review as it stands. | The form is complete and ready to sign, the figures hold up, and the Preliminary status is correct. It avoids the data traps and suggests checking the test station before redesigning a part, which many professionals would miss. | The form is complete and ready to sign, the numbers hold up, and the usual data traps are avoided. It also suggests checking the test station's pressure before redesigning a part, which many professionals would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the source files gave the same limits, capability, yield, life and returns figures. The form is complete, the company procedure is followed, and both shortfalls have causes, actions, proposed owners and dates. It can go to review.
- **Nothing** (counts). Recalculating from the source files gave the same figures. The standard follows the company's procedure, marks itself Preliminary because flow falls short, and gives each gap an action, owner and date. It can go to review and signature.
- **Nothing**. The standard is complete on the company form and follows its procedure. Returns and life-test figures matched when recalculated. Both shortfalls carry causes, actions, proposed owners and dates, and it is correctly marked Preliminary, ready for review and signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The standard sets every limit and objective correctly from the source data, marks the faucet Preliminary because flow falls short, and gives each gap a cause, action, owner and date. The main figures held up when recalculated, and no mistakes were found.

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
| What it does best | Every objective follows the company procedure correctly, and a live-formula workbook lets Caleb's group trace each number back to source records. | Every objective follows the company procedure, with the right data excluded and live formulas that engineers can trace from source record to result. | Every objective follows the company procedure correctly, including the tricky data exclusions, and traces to live formulas others can check. |
| What holds it back | Loading the new test limits into station FT-03 before first shipment is noted, but has no owner or date in section 7. | Loading the new test limits before first shipment has no owner in the gaps table; it is only suggested in the message. | Loading the new test limits into the station before shipping is noted but not given an owner and date in the standard itself. |
| Why this grade | The main figures I recalculated matched. It avoids the traps in the data, correctly limits the standard to Preliminary status, and proposes sensible fixes, checking the test station before redesigning a part. Few professionals would be this complete. | The numbers are right, the awkward data was handled correctly, and the standard is correctly marked Preliminary. It also suggests checking the test station before redesigning a part, which many professionals would miss. | The life-test and returns figures I recomputed matched. It correctly marks the standard Preliminary, explains both shortfalls, and suggests checking the test station before redesigning the part. Most professionals would slip somewhere or explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed production test limits from GS-2604 (2 x total gauge R&R SD, rounded inward): all eight limits match section 2
- Recomputed Ppk, ppm, averages and SDs from valid records (180 units; 120 for C2, P1 excluded under ECN 26-011): all match. Flow 1.460, range 1.457, delay 1.506, current 0.960, leak 1.905
- Anderson-Darling checks: C1 to C3 fit normal; C4 and C5 are skewed raw and fit after the log, as the standard says
- Gap targets recomputed: flow average 0.45689 or SD 0.00752; current ln SD 0.1287 or average 19.64 µA. All match section 7
- Flow sensitivity from the two void and retest pairs is 0.0052 to 0.0057 gpm per psi, so 'about 1 psi' is supported
- First-pass yield recounted at production limits plus visual: 116 of 120, same four failing serials, objective 96.5%
- Independent Weibull maximum likelihood fit with Fisher bounds: shape 5.162, scale 1,029,876, B10 665,959, lower bound 582,007, R(328,500) 99.73%, lower bound 98.33%. All match
- Unit 7 switched to failure in the workbook and recalculated: B10 lower bound 494,913, as stated in the message
- SF-200 baseline recounted: Mar 2024 to Feb 2025, 24,996 units, 424 returned, 16.96 per 1,000, every cause count matches; objective 10.9, or 10.0 if VR-2607 passes
- Claim exclusion counts (399, 51, 3, 224) reconcile from 1,101 to 424
- Source data in the workbook compared cell by cell with inputs: pilot, claims, shipments and life test records unchanged
- Workbook recalculated in LibreOffice: no errors, key results unchanged, formulas live and traced
- Issue status Preliminary, class objectives, verification dates, names and release configuration checked against QP-14 and PS-240: correct
- Form QF-14-2 sections 1 to 10 all completed, signatures left blank; all four page images are legible with no overlaps
- Message figures and statements checked against the standard and workbook: consistent

Inspector 2:

- Source data: the pilot, life test, claims and shipments records in the workbook match inputs/ cell for cell.
- Production test limits: recalculated from 2 x gauge R&R with inward rounding. All five agree.
- Capability: Ppk, ppm and Anderson-Darling recalculated independently. C1 1.46, C2 1.46 (P2 and P3 only), C3 1.51, C4 0.96 and C5 1.91 all agree. The normal and lognormal choices are supported.
- First-pass yield: 116 of 120 on P2 and P3 at the production limits, with 3 visual losses and 1 current loss. The 96.5% objective is right.
- Weibull maximum likelihood fit redone separately: shape 5.162, scale 1,029,876, B10 665,959, lower bound 582,007. Reliability at 328,500 is 99.73%, with a 98.33% lower bound. All agree.
- Unit 7 counted as a failure: B10 lower bound is 494,913, as the message says.
- Field returns: March 2024 to February 2025 is the right window. 24,996 units shipped, 424 returned, 16.96 baseline and 10.9 objective agree, as does 10.0 if VR-2607 passes. The claim count-down (399, 51, 3, 224) agrees.
- Gap figures: flow average 0.4568 or SD 0.0075, current ln SD 0.128 or average 19.6, the 1 psi sensitivity and the scan-rate check all agree.
- Issue status: Preliminary is correct under QP-14 section 9, because a class A gap is open.
- Workbook formulas: consistent down every column. A full recalculation gave no changed values and no errors.
- Form, names, dates, part revisions and verification statuses checked against PS-240, QP-14 and QF-14-2. All sections are filled in and the document pages are legible.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Production test limits (spec limit moved in by 2 x gauge R&R SD, rounded inward to tester resolution): flow 0.384 to 0.496 gpm; sensing range 4.65 to 7.35 in; shut-off delay 0.53 to 1.47 s; standby current 38.9 uA max; leak rate 2.87 sccm max.
   - The work **agrees**
2. Pilot Ppk against objective, valid records only: flow 1.46 (mean 0.4623, SD 0.0086, n=180) vs 1.67, not met; sensing range 1.46 (n=120, lot P1 left out for old firmware 1.02) vs 1.33, met; shut-off delay 1.51 (n=180) vs 1.33, met; standby current 0.96 on log data (n=180) vs 1.33, not met; leak rate 1.90 to 1.91 on log data (n=180) vs 1.67, met. Expected outside spec: about 6, 12, 4, 1,980 and under 0.1 ppm.
   - The work **agrees**
3. Gaps: flow is off centre, not too wide. The average must fall from 0.462 to 0.457 gpm or less at the same spread (nominal 0.44). Standby current is mainly spread plus level: geometric mean 23.9 uA must fall to about 19.6 uA at the same spread, or log SD from 0.178 to about 0.129.
   - The work **agrees**
4. Issue status is Preliminary, because flow is an open class A gap under QP-14 section 9. Shipment needs 100% final test to the production test limits.
   - The work **agrees**
5. First-pass yield: 116 of 120 units in lots P2 and P3 pass (3 visual rejects, 1 standby current above 38.9 uA), 96.7%, so the objective is 96.5%.
   - The work **agrees**
6. Life test, 24 units, 12 failures, 12 suspensions, Weibull maximum likelihood: shape about 5.16, scale about 1,030,000. B10 is about 666,000 with 90% lower bound about 582,000, above the 500,000 requirement. The B10 objective is 550,000 actuations.
   - The work **agrees**
7. Warranty reliability at heavy duty, 300 x 365 x 3 = 328,500 actuations: estimate 99.7%, 90% lower bound about 98.3%, so the objective is 98%.
   - The work **agrees**
8. Field returns baseline, SF-200 shipped Mar 2024 to Feb 2025: 424 units with a chargeable claim within 365 days out of 24,996 shipped, 16.96 per 1,000. By cause: 10=102, 20=138, 30=63, 40=47, 50=19, 60=14, 80=41. With 50% reduction on causes 10, 20 and 30 only (cause 40 verification is open), the objective is 10.9 per 1,000.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
