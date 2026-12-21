# Write performance requirements for a battery ventilator

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineers](../README.md) › everyday assignment for O\*NET task 1429

> **O\*NET task:** Write performance requirements for product development or engineering projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the performance requirements specification for a new battery-powered manhole ventilator, using customer letters, meeting decisions, field survey data and test results. |
|:---|:---|
| Employer (invented) | Aramingo Blower Works, Inc., Philadelphia, PA |
| To hand over | Performance requirements specification (Word document) |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **26 minutes**, so 98.2% of a person's time is saved (three judges: 25 minutes, 26 minutes, 27 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 55 minutes; GPT-6.1 Terra: 1 hour 38 minutes |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 10 minutes, in 2 goes: the first was broken off because the service did not answer |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Santos, Director of Engineering <j.santos@aramingoblower.com>  
> **To:** Christian Jensen, Project Engineer <c.jensen@aramingoblower.com>  
> **Date:** Monday, July 13, 2026, 8:42 a.m.  
> **Subject:** FW: Project 26-07, BV-8 battery ventilator: requirements specification
>
> Dear Mr. Jensen,
>
> Please see Mr. Hoffman's message below. I should be grateful if you would prepare the Performance Requirements Specification for the BV-8, Revision A, and let me have it by Monday, July 20.
>
> Please write it on Form F-07 and in accordance with EP-07, complete with both appendices, and send it as one Word document (.docx). It will go to everyone attending the design input review on July 24, and it will be the document we design and test against. It should therefore be ready to circulate as it stands.
>
> The kickoff minutes are signed, and you may treat the decisions in them as settled. The EV-8 data sheet is included for comparison only.
>
> Yours sincerely,  
> Jeanette Santos
>
> ---------- Forwarded message ----------  
> **From:** Russell Hoffman, Sales Manager <r.hoffman@aramingoblower.com>  
> **To:** Jeanette Santos <j.santos@aramingoblower.com>  
> **Date:** Friday, July 10, 2026, 4:15 p.m.  
> **Subject:** Project 26-07, BV-8 battery ventilator: requirements specification
>
> Dear Ms. Santos,
>
> Ms. Bergstrom approved the kickoff minutes this morning. I attach them with the two customer letters, Mr. Gibson's entry survey and warranty list, the duct loss report, Ms. Simpson's standards register, and the EV-8 data sheet. The procedure and the blank form are also enclosed.
>
> Both Ms. Anderson at Delaware Basin Power & Light and Ms. Richardson at Wissahickon Telecom have asked how we intend to answer their letters. I should like to be able to show each of them, item by item, where her request stands once the review is complete.
>
> Respectfully,  
> Russell Hoffman
>
> **Attachments:** 26-07_Kickoff_Minutes.docx, Customer_Letters_DBPL_WT.pdf, 26-07_Field_Data.xlsx, TR-0418_8in_Duct_Loss.pdf, QA-31_Standards_Register.xlsx, DS-EV8_Data_Sheet.pdf, EP-07_Rev_D.pdf, F-07_PRS_Form_Rev_C.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-07\_Field\_Data.xlsx](inputs/26-07_Field_Data.xlsx) · Excel workbook, 23 KB
- [26-07\_Kickoff\_Minutes.docx](inputs/26-07_Kickoff_Minutes.docx) · Word document, 38 KB
- [Customer\_Letters\_DBPL\_WT.pdf](inputs/Customer_Letters_DBPL_WT.pdf) · PDF, 6 KB
- [DS-EV8\_Data\_Sheet.pdf](inputs/DS-EV8_Data_Sheet.pdf) · PDF, 70 KB
- [EP-07\_Rev\_D.pdf](inputs/EP-07_Rev_D.pdf) · PDF, 5 KB
- [F-07\_PRS\_Form\_Rev\_C.docx](inputs/F-07_PRS_Form_Rev_C.docx) · Word document, 39 KB
- [QA-31\_Standards\_Register.xlsx](inputs/QA-31_Standards_Register.xlsx) · Excel workbook, 7 KB
- [TR-0418\_8in\_Duct\_Loss.pdf](inputs/TR-0418_8in_Duct_Loss.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PRS-26-07\_Rev\_A\_BV-8.docx](output/PRS-26-07_Rev_A_BV-8.docx) · Word document, 56 KB

PRS-26-07\_Rev\_A\_BV-8.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PRS-26-07_Rev_A_BV-8.docx, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PRS-26-07_Rev_A_BV-8.docx, page 2" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Santos,
>
> The Performance Requirements Specification for the BV-8, PRS-26-07 Revision A, is ready to circulate. It is one Word document of 17 pages on Form F-07, with 46 requirements and both appendices. The signature blocks are blank for July 24, and nothing is marked TBD.
>
> **Main figures**
>
> | Subject | Requirement |
> |---|---|
> | Design structure and occupied time | 1,050 cu ft; 150 min |
> | Purge, 25 ft duct set | 740 cfm at 1.02 in. w.g. |
> | Purge, 50 ft duct set | 620 cfm at 0.98 in. w.g. |
> | Occupied structure, either set | 350 cfm, at up to 0.31 in. w.g. |
> | Run time at 0 °F, aged battery | 160 min, then 20 min of warning |
> | Weight with battery; size | 40 lb; 20 × 18 × 19 in. high |
> | Noise | 80 dBA at 3 ft (also meets Wissahickon's 72 dBA at 10 ft) |
> | Operating temperature | 0 °F to 110 °F |
>
> **For confirmation at the review**
> 1. **Figures I set by judgment.** Where no source gave a number, I chose one. Table A-5 lists them with reasons. The most important are the collar, handle and guard loads, the 1,800 W generator or inverter size, and recharging at 40 °F to 110 °F.
> 2. **Run time.** The minutes do not name the duct set for the occupied period. I took the 50 ft set, which is the harder case.
> 3. **Purge timer.** Delaware Basin calls this a feature its crews would value. I made it a firm requirement because the minutes do not exclude it.
> 4. **Size.** The limit assumes the unit faces the same way in both vehicles. If it may be turned in the Wissahickon van, the footprint could grow to 22 × 18 in.
>
> **Points you may be asked about**
> - The required purge air is below what the EV-8 delivers: 740 against 850 cfm on 25 ft of duct, and 620 against 770 on 50 ft. It still meets both customers' requests for the design structure.
> - The BV-8 must be 3 lb lighter than the EV-8 with its battery in, and 4 dBA quieter. I expect these to be the hardest limits to meet.
> - The minutes do not say how long a battery must last before replacement. I added no requirement, but the review may wish to.
> - The standards register gives no edition dates, so standards are cited as "in force July 20, 2026." Ms. Simpson should confirm the editions.
>
> **For Mr. Hoffman:** Appendix B answers each customer item by item, on a separate page that does not mention the other customer. Please send only those pages, because the rest of the document quotes both letters. Three requests are not met in full:
> - **Delaware Basin's 8-hour shift** is an objective only.
> - **Wissahickon's 12-volt charging** is not in this release.
> - **Wissahickon's telephone run log** is not in this release.
>
> Yours sincerely,  
> Christian Jensen
>
> File: output/PRS-26-07_Rev_A_BV-8.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 26 minutes | 3 | 1 |
| Without it | 35 minutes | 3 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The specification is complete, its figures are sound and it follows the company's procedure. But one customer page gives unsafe advice and overstates the battery backup, and one power requirement cannot be tested fairly. All are short wording fixes.
  - On the power company's page, remove "a longer purge" as an answer for larger structures and send them to the bigger GV-12 blower, because occupied airflow would be too low. (5 minutes)
  - Require battery takeover and low-battery warning in every running condition, including a low battery on outside power and during purge, or state the limits plainly on the power company's page. (20 minutes)
  - Replace "1,800 W or less" with the smallest generator or inverter the unit must run from, in the requirement and its supporting table. (8 minutes)
- **35 minutes** (counts). The specification is thorough, its key figures follow from the source files, and every customer request is answered. But one safety statement to a customer is wrong, one promise is overstated, and the generator requirement cannot be tested as written.
  - On the power company's page, delete "a longer purge" as an option for larger structures and say they must use the bigger GV-12 blower. (5 minutes)
  - Require battery takeover at low charge too, with a warning on outside power when the battery is low, or tell the power company plainly about this limit. (20 minutes)
  - Replace "1,800 W or less" with the smallest generator or inverter the unit must run from, in the requirement and in the table of judgments. (10 minutes)
- **40 minutes**. The calculations, sources and layout are sound and nearly everything can be used. But one safety statement meant for a customer is wrong, a promised battery takeover has an undisclosed gap, and one power requirement cannot be met as written.
  - On the power company's page, remove the advice that a longer purge suits larger structures, and send those jobs to the bigger GV-12 machine. (5 minutes)
  - Settle what happens when outside power fails with the battery already low, add a warning for it, cover the purge too, and correct the power company's page to match. (25 minutes)
  - Replace "1,800 W or less" with the smallest generator or inverter the unit must run from, in the requirement and in the table of judgment figures. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The page for the power company says structures above 1,050 cu ft need "a longer purge or the GV-12". A longer purge does not help once people are inside: airflow falls below the required 20 changes an hour. Larger structures must go to the GV-12. *(reasoning or advice)*
2. Battery takeover is not required when the battery is already low, and no warning of this is required while on outside power. The customer wanted takeover without exception, yet its page says "Carried. Automatic". The gap should be closed or disclosed. *(missing)*
3. The unit must run from a generator or inverter "rated 1,800 W or less", which includes sources far too small for its permitted draw of about 1,440 W. The requirement should name the smallest source the unit must work from. *(reasoning or advice)*

Slips that would do no harm:

1. The 20-minute low-battery warning is required only in ventilation mode, not during the purge. The power company's letter makes no such exception, yet its page says all five warning points are met. *(missing)*
2. The duct connection need only hold for 10 minutes at purge airflow, though the check covers both duct sets. The long-duct purge is allowed 12 minutes, so the hold should be at least 12. *(fact or figure)*
3. The rating plate must show airflow at the "rated duct set", but the document never says whether that is the standard or the long set. Their purge airflows differ, 740 and 620 cfm, so one should be named. *(wording)*

The verdict: The specification is thorough, and its main design figures are correct and traceable to their sources. Before it circulates, it needs fixes to the advice on larger structures, the undisclosed gap in battery backup, and the generator size limit.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Derives every key figure correctly from the survey, letters and duct data, and traces each customer item to a testable requirement. | Every key design figure is correctly derived from the survey, letters and minutes, and each requirement is testable and traced to its source. | Every key design figure is correctly derived from the survey, letters and duct report, then traced to a testable requirement and a separate answer page for each customer. |
| What holds it back | The power company's page wrongly suggests a longer purge suits larger structures, and overstates the battery takeover commitment. | The power company's page wrongly offers a longer purge for oversized structures and overstates how completely battery takeover is covered. | The power company's page wrongly suggests a longer purge suits larger structures, and claims full battery takeover when a low battery is quietly excepted. |
| Why this grade | The core numbers are right, every decision and customer request is answered, and judgment calls are openly listed for review. A few wording errors need correcting, but most engineers would leave more and larger gaps. | The core numbers check out against the source data, the company form is followed, and each customer gets a separate answer page. The few wrong or loose lines are quick fixes at the review meeting. | The core numbers are right, nothing requested is missing, and it could go to the review. Two statements to the power company need correcting first, but these are short edits and most engineers would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The calculations match the source data and every customer request is answered. But two lines on a safety customer's page mislead, and one power requirement cannot be tested as written. All are quick corrections before circulation.
  - Make automatic switch-over to battery apply at any usable charge, or tell Delaware Basin plainly that it is not promised once the low-battery warning level is reached. (12 minutes)
  - Replace the generator and inverter size "1,800 W or less" with one definite rating the laboratory can test, in the requirement and the table of judgment figures. (10 minutes)
  - On the Delaware Basin page, delete "a longer purge" so that larger structures are sent only to the bigger GV-12 blower. (3 minutes)
- **26 minutes** (counts). The calculations match the survey data and the document is complete. But one safety condition is narrowed while the customer is told it is met, another customer statement is unsafe, and one power requirement cannot be tested.
  - Make automatic switch-over to battery apply during the low-battery warning period too, or openly state the exception on Delaware Basin's page instead of calling the item met. (12 minutes)
  - Correct the Delaware Basin page so larger structures are sent to the bigger GV-12 blower, because a longer purge does not fix low airflow while people are below. (4 minutes)
  - Replace "1,800 W or less" with a definite generator and inverter size that can supply the permitted 12 amps, in the requirement, its test and the table of judgments. (10 minutes)
- **27 minutes**. The sizing figures match the source data and every customer item is answered. But one safety requirement falls short of a customer's condition, one customer statement is misleading, and the generator size cannot be tested. All are quick corrections.
  - Require automatic switch-over to battery whenever outside power fails, including when the battery is already low, so the specification matches Delaware Basin's condition of approval. (10 minutes)
  - Replace "1,800 W or less" with a definite generator and inverter size that the unit must work on, and use it in the test and reasons table. (12 minutes)
  - Correct the Delaware Basin page to send larger structures to the bigger GV-12 blower, because a longer purge does not give enough air while people are below. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Automatic switch-over to battery when outside power fails is required only above the low-battery warning level. Delaware Basin's condition of approval has no such exception, yet the page written for that customer says the item is simply "Carried". *(reasoning or advice)*
2. The Delaware Basin page says larger structures need "a longer purge or the GV-12". A longer purge does not fix the airflow while people are below, which falls short of 20 changes an hour. Larger structures should go to the GV-12. *(reasoning or advice)*
3. The unit must run and charge from a generator or inverter "rated 1,800 W or less". With no minimum, this includes sources too small for the permitted 12-amp draw, and the laboratory has no test size. A definite rating is needed. *(reasoning or advice)*

Slips that would do no harm:

1. Outside standards are listed only as "In force July 20, 2026", with no edition. The cover message says the editions still need confirming, but the specification does not mark this as open or name who will settle it. *(missing)*

The verdict: A thorough, well-organized specification whose main figures all check out against the source files. Before it circulates, correct the gap in battery backup, the misleading advice to Delaware Basin on larger structures, and the generator size that has no minimum.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every design figure is correctly derived from the survey, duct report and minutes, and each traces to a testable requirement and a customer item. | Every design figure is correctly derived from the survey, duct tests and letters, and traced to a numbered, testable requirement. | Every derived figure traces correctly from survey, duct report and letters to a numbered, testable requirement, with separate answer pages for each customer. |
| What holds it back | The Delaware Basin page calls battery switch-over simply "Carried", though the requirement excludes low battery charge, and it wrongly suggests longer purging suits larger structures. | The Delaware Basin page hides a low-battery exception to automatic switch-over and wrongly suggests a longer purge suits larger structures. | The Delaware Basin page glosses over a low-battery exception to automatic switch-over and wrongly suggests longer purging suits larger structures. |
| Why this grade | The key numbers are right, every customer request and meeting decision is answered, and judgment calls are openly listed. Three wordings need correcting at the review, but most engineers would leave more gaps than this. | The key numbers check out against the source files, and every customer request and meeting decision is answered. A few wordings on backup power and large structures need fixing, which the review meeting can do quickly. | The main numbers check out against the source data, every decision and customer item is answered, and judgment calls are flagged. A few wording faults need fixing at review, but most engineers would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed volumes for all 132 visits: 1,050 cu ft covers 127 (96.2%). Correct.
- Recomputed occupied times for 129 completed entries: 150 min covers 124 (96.1%). Correct.
- Recalculated purge and ventilation rates (735 to 740, 612.5 to 620, 350 cfm) and outlet pressures (1.02, 0.98, 0.23, 0.31 in. w.g.) from TR-0418. Correct.
- Recounted 146 warranty claims: collar 37, switch 30, handle 24, guard 18. All four causes over 10% are answered.
- Checked temperature range, stowage envelope, noise conversion, run time, service hours and air-energy figures. All correct.
- Checked customer and survey counts (63 of 67 DBPL, 44 of 44 WT, 32 inverter, 11 three-bend entries). Correct.
- Checked Appendix B against D1-D14, DBPL 1-11 and WT 1-11. Every item is listed, and each customer page omits the other customer.
- Counted 46 requirements and rendered the file at 17 pages, as the message says. Layout is readable.
- Calculated air changes at 350 cfm in surveyed structures above the design volume: 13.1 to 18.8 an hour, below the 20 required.
- Compared PWR-02 generator wording with the PWR-03 current limit. They conflict.
- Compared PWR-05 conditions with DBPL item 2 and AIR-03. PWR-05 is narrower than the request.
- Checked the standards citations against QA-31 and EP-07. No editions are given and there is no TBD entry.

Inspector 2:

- Recomputed the survey: the 95 percent volume is 1,050 cu ft (127 of 132 visits) and the 95 percent occupied time is 150 min (124 of 129 entries). Both match.
- Recomputed purge and ventilation rates: 735 rounds to 740 cfm, 612.5 rounds to 620 cfm, and ventilation is 350 cfm. All match.
- Recomputed outlet static pressures from the TR-0418 curve fits: 1.014, 0.971, 0.227 and 0.310 in. w.g. They are correctly rounded up.
- Recounted warranty claims: 146 in total; DC 25.3%, SW 20.5%, HD 16.4%, IG 12.3%, CD 8.2%. All match, and all four qualifying causes have requirements.
- Checked temperature range, noise conversion, stowage envelope, run time, service hours, timer range and air energy. All are correct.
- Checked the counts quoted in the document: 63 of 67 DBPL visits, 44 WT visits, 32 truck inverter entries, 11 three-bend entries, 119 joint coverage. All are correct.
- Checked Appendix B against every letter item and every decision D1 to D14. All are listed, but the DBPL 2 entry overstates what PWR-05 gives.
- Checked the message: 46 requirements, 17 pages when rendered, and the EV-8 comparisons are correct. The two customer parts stand on separate pages and neither names the other customer.
- Checked standards and titles against QA-31, and the collar dimensions against TR-0418. They match.
- Read each requirement for a limit that can be verified and for agreement with its source. Problems found in PWR-02 and PWR-05.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 55 minutes**. A thorough, well-traced specification whose calculations hold up, but six small corrections are needed before it is circulated: two customer-facing statements overstate compliance, one names a source rating backwards, and two test limits are wrong or undefined.
  - Appendix B, power company item 1: state that larger structures must go to the GV-12; a longer purge cannot hold the air rate once people are inside. (5 minutes)
  - PWR-02 and Table A-5: say any generator or inverter rated at least 1,800 W; '1,800 W or less' wrongly admits sources too small for its 12 A draw. (10 minutes)
  - Raise the duct-retention time in INT-03 from 10 to 12 minutes so it covers the 12-minute long-duct purge. (5 minutes)
  - Reconcile CTL-01 with the power company warning item: the 20-minute warning covers ventilation only, so extend it to the purge or stop claiming all five points. (10 minutes)
  - Close or disclose the battery-takeover gap: PWR-05 stops at the low-battery level, no warning is required on outside power, but Appendix B says 'Carried. Automatic'. (15 minutes)
  - Define the rated duct set, the standard set at 740 cfm, so the airflow on the rating plate required by SAF-08 is unambiguous. (10 minutes)
- **GPT-6.1 Terra (OpenAI): 1 hour 38 minutes**. The specification is substantially complete, but safety-related customer claims and several design or test requirements need correction before it is circulated as the design basis.
  - Correct the power company's page to send structures over 1,050 cubic feet to the GV-12, rather than suggesting a longer purge. (10 minutes)
  - Resolve the low-battery takeover exception, including warning on outside power, and make the power company's page accurately describe the protection provided. (25 minutes)
  - Require the 20-minute battery warning during purge as well as ventilation, or disclose the exception, and update the test and customer traceability. (20 minutes)
  - Specify the smallest generator and inverter the unit must work from, and update the supporting rationale and verification. (15 minutes)
  - Extend the duct-connection hold test to cover the full 12-minute long-duct purge. (8 minutes)
  - Identify the rated duct set and airflow for the rating plate and its inspection. (10 minutes)
  - Remove or substantiate the claim that a long-duct entry is covered by the battery; comparing air energy alone does not establish battery consumption. (10 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Design structure volume is 1,050 cu ft: the 95th percentile of 132 surveyed visits (L x W x H, or pi/4 x D^2 x H for round). 5 visits are larger and 9 equal 1,050. The 129 completed entries and all common percentile methods give the same result.
   - The work **agrees**
2. Purge airflow delivered at the duct discharge is at least 735 cfm on the standard set (7 air changes x 1,050 / 10 min) and at least 612.5 cfm on the long set (7 x 1,050 / 12 min). Rounding is upward, for example 740 or 750, and 615 or 625. DBPL's 7 changes governs over WT's 5.
   - The work **agrees**
3. Ventilation rate for an occupied structure is at least 350 cfm on either duct set (20 changes/h x 1,050 / 60). DBPL's 20 governs over WT's 15.
   - The work **agrees**
4. Static pressure at the blower outlet from TR-0418: 1.00 in. w.g. at 735 cfm, standard set; 0.95 at 612.5 cfm, long set; 0.23 at 350 cfm, standard set; 0.31 at 350 cfm, long set. If airflow is rounded up, pressure rises with its square (750 cfm gives 1.04).
   - The work **agrees**
5. Run time on one charge: 10 min purge + 150 min occupied (95th percentile of 129 completed entries) = 160 min before the low-battery warning, plus 20 min of warning = 180 min in all, at 0 F and with the battery aged to 80% of rated capacity. The objective is an 8-hour shift.
   - The work **agrees**
6. Operating temperature is 0 F to 110 F (survey extremes 12 F and 97 F, 10 F margin, rounded outward to the next 5 F). Storage is -10 F to 140 F.
   - The work **agrees**
7. Weight is 40 lb maximum with battery and without duct (WT governs over DBPL's 45). Upright envelope is at most 20 in. W x 18 in. D x 19 in. H (tightest of 24x20x24 and 22x24x20, less 1 in. each side and at the top). Noise of 80 dBA at 3 ft at any setting governs, since WT's 72 dBA at 10 ft is about 82.5 dBA at 3 ft (20 log(10/3) = 10.5 dB). Service life is 1,250 design entries, at least 3,333 h.
   - The work **agrees**
8. Four EV-8 warranty causes reach 10% of 146 claims and need requirements: duct collar 37 (25.3%), switch 30 (20.5%), handle or frame 24 (16.4%), inlet guard 18 (12.3%). Cord damage, 12 (8.2%), does not. Drop height is 34 in. (DBPL governs over WT's 26). Not carried: 12 V charging and the phone run log (D7), and cost and launch date (D14).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
