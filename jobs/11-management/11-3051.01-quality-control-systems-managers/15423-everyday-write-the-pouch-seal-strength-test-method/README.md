# Write the pouch seal strength test method

[All jobs](../../../README.md) › [Management](../../README.md) › [Quality Control Systems Managers](../README.md) › everyday assignment for O\*NET task 15423

> **O\*NET task:** Document testing procedures, methodologies, or criteria.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a flexible packaging plant's first formal test method for pouch seal strength, plus the one-page record sheet technicians will use with it. |
|:---|:---|
| Employer (invented) | Cermak Flexible Packaging, Chicago, IL |
| To hand over | Word test method (TM-027) and Excel record sheet (QF-027) with one blank and one filled-in tab |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 16) |
| Left for a person after the AI | **15 minutes**, so 98.3% of a person's time is saved (three judges: 12 minutes, 15 minutes, 20 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 20 minutes; GPT-6.1 Terra: 25 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order QA-2026-0418**  
> **Opened:** Tuesday, July 14, 2026  
> **From:** Sara Begay, Director of Quality  
> **Assigned to:** Pedro Stallworth, Quality Systems Manager  
> **Subject:** Write up our seal strength test (TM-027)  
> **Needed by:** Tuesday, July 21
>
> Hi Pedro,
>
> I have a good one for you. We have pulled seals in our lab for 31 years and never had a written method, because we had Roy. He retires on July 31, and Halsted Coffee wants to see the method when Peter Reyes visits on the 30th.
>
> Could you please write it? Two files:
>
> 1. **TM-027, Seal Strength of Pouches and Bags** (Word), on our test method template, complete and ready for Nadia's review and my signature. It should cover all our active pouch specs. Glenda and Luis will be running this test without Roy, so they need to be able to work straight from it.
> 2. **QF-027, the record sheet that goes with it** (Excel). One sheet per lot, printing on one page. They type in the strip results, and it works out the averages, the lowest strip, the N/15 mm figures for the certificate, and pass or fail against the spec. It has to work for weld seals and peel seals. Please give me a blank one, and a second tab filled in with lot 26-1874 so people can see how it should look. Glenda ran that lot at 72 °F and 48 % RH after three hours on the rack, and the check weight read 5.01.
>
> Roy wrote down how he works, and it's full of good sense, but a few of his habits are changing. Where his notes and my July 8 email differ, go with the email. Nadia's June study has the raw numbers for the precision section, and she hasn't done the statistics yet, so please work those out. The limits come from Sandra's spec sheet as they stand.
>
> Thank you so much for taking this on. I know Roy will be proud to see it in print.
>
> Warmly,  
> Sara
>
> **Attachments**
> - Roy_seal_test_notes.docx
> - 2026-07-08_Seal_strength_agreed_with_Halsted.eml
> - TM-000_test_method_template_rev3.docx
> - Finished_spec_seal_criteria.xlsx
> - QF-011_lab_equipment_register.xlsx
> - UT-02_seal_methods_export.txt
> - Seal_precision_study_June2026.xlsx
> - Lot_26-1874_tester_export.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-07-08\_Seal\_strength\_agreed\_with\_Halsted.eml](inputs/2026-07-08_Seal_strength_agreed_with_Halsted.eml) · email, 3 KB
- [Finished\_spec\_seal\_criteria.xlsx](inputs/Finished_spec_seal_criteria.xlsx) · Excel workbook, 7 KB
- [Lot\_26-1874\_tester\_export.csv](inputs/Lot_26-1874_tester_export.csv) · CSV table, 1 KB
- [QF-011\_lab\_equipment\_register.xlsx](inputs/QF-011_lab_equipment_register.xlsx) · Excel workbook, 8 KB
- [Roy\_seal\_test\_notes.docx](inputs/Roy_seal_test_notes.docx) · Word document, 106 KB
- [Seal\_precision\_study\_June2026.xlsx](inputs/Seal_precision_study_June2026.xlsx) · Excel workbook, 9 KB
- [TM-000\_test\_method\_template\_rev3.docx](inputs/TM-000_test_method_template_rev3.docx) · Word document, 39 KB
- [UT-02\_seal\_methods\_export.txt](inputs/UT-02_seal_methods_export.txt) · text, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [QF-027\_Seal\_Strength\_Record\_Sheet.xlsx](output/QF-027_Seal_Strength_Record_Sheet.xlsx) · Excel workbook, 23 KB
- [TM-027\_Seal\_Strength\_of\_Pouches\_and\_Bags.docx](output/TM-027_Seal_Strength_of_Pouches_and_Bags.docx) · Word document, 270 KB

TM-027\_Seal\_Strength\_of\_Pouches\_and\_Bags.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TM-027_Seal_Strength_of_Pouches_and_Bags.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TM-027_Seal_Strength_of_Pouches_and_Bags.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Sara,
>
> TM-027 and QF-027 are ready for Nadia's review. Both are marked Rev 0, DRAFT, with signatures, dates and the effective date left blank.
>
> **Lot 26-1874 passes** on the filled-in tab:
>
> | Seal | Average | Lowest strip |
> |---|---|---|
> | Side | 10.04 lbf/in (26.4 N/15 mm) | 9.47 lbf/in (24.9 N/15 mm) |
> | Bottom gusset | 8.94 lbf/in (23.5 N/15 mm) | 8.52 lbf/in (22.4 N/15 mm) |
>
> The strip that slipped at 4.06 is logged as a no-test and not counted.
>
> **Precision from Nadia's study**, single strips, in lbf/in:
>
> | | Weld | Peel |
> |---|---|---|
> | Standard deviation, one technician | 0.423 | 0.089 |
> | 95 % limit, one technician | 1.18 | 0.25 |
> | Standard deviation, between technicians | 0.505 | 0.105 |
> | 95 % limit, between technicians | 1.41 | 0.29 |
>
> **For you**
> 1. **Are you happy for Peter to see every customer's limits?** The method covers all five active specs, so Halsted's copy shows the limits for the other three customers too. I left customer names out. You may want to send him a copy with only FS-325 and FS-326.
> 2. **Roy reads higher than Glenda and Luis.** On the weld seal he averaged 10.96, against 10.42 and 10.44, and the gap is more than chance. Averages may drop a little after he leaves without the seals changing. The method calls the three of them Technicians A, B and C.
>
> **For Glenda**
> - What was the scrap strip width for lot 26-1874? It wasn't in the records, so that box is empty and marked "Not recorded". The sheet still gives PASS without it, but any other missing check shows INCOMPLETE.
>
> **For Nadia to confirm**
> - **Air pressure:** 60 psi has no tolerance in the equipment register, and the method says so.
> - **Stretching strips:** TorqView has no automatic stop for a strip that only stretches (EL). I wrote "press stop once the load stops rising".
> - **Peel seals, FS-415:** the spec says "AP or CF only", so I treated DL, EL and EP as failures too.
> - **Steps I added:**
>   - Zero the empty cell before hanging the check weight.
>   - Check strip width on every lot.
>   - Restart the 2 hours if the rack drifts out of range.
>   - Cut the pillow bag's bottom strip before slitting the front.
>   - Take side strips from either side.
> - **ASTM F88:** I didn't have the standard itself, so please check the wording against our copy.
>
> FS-360 is left out because it is obsolete. QF-027 also has a third tab, Limits, which feeds the pass or fail. Sandra will need to update it whenever a spec is revised. The sheets are locked without a password, except for the yellow cells.
>
> Files are in output/:
> - TM-027_Seal_Strength_of_Pouches_and_Bags.docx
> - QF-027_Seal_Strength_Record_Sheet.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | 15 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The method is complete and its limits, settings and statistics match the source files. But the record sheet can show a green PASS for release when a required check was never done, and its example teaches that.
  - Make the record sheet's lot result show INCOMPLETE when the strip width is blank, on the blank and example tabs, and update the example, adding Glenda's reading if she has it. (15 minutes)
- **15 minutes** (counts). The method is complete, and its limits, settings and statistics match the source files. But the record sheet can show a green PASS for a lot when a required check was skipped, and the example teaches that.
  - Change the lot result formula on the blank and example tabs so a missing strip width reading shows INCOMPLETE, then get Glenda's reading or explain the gap in the example. (15 minutes)
- **15 minutes**. The method is complete, and its limits, statistics and worked example are right. But the record sheet can show a green PASS for a lot when a required check was never done, which matters for releasing product.
  - Change the record sheet's result formula, on the blank and example tabs, so a lot with no strip width reading shows INCOMPLETE instead of PASS, then test it. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The record sheet shows a green PASS for a lot when the strip width check was never recorded, and the filled-in example shows this too. The method requires that check for every lot, so the result should read INCOMPLETE. *(does not work)*

Slips that would do no harm:

1. The method says not to pull a badly cut strip, then says to mark every rejected strip invalid in the tester software. A strip never pulled has no software record to mark; that step should cover pulled strips only. *(reasoning or advice)*

The verdict: The written method is complete and clear, and its settings, limits, precision figures and worked example are all correct. The record sheet calculates correctly but can pass a lot when the required strip width check is missing, which needs fixing before use.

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
| What it does best | A complete, correct method that technicians can follow step by step, with every limit converted properly and the precision statistics worked out right. | New technicians can work straight from it: agreed settings replace Roy's old habits, limits are converted beside the originals, and the precision statistics are correct. | A complete, template-true method a new technician could follow, with correct limits, conversions and precision statistics, and every superseded habit of Roy's replaced. |
| What holds it back | The record sheet gives a green PASS even when the required strip width check is blank, and the filled-in example shows exactly that. | The record sheet gives a green PASS when the required strip width check was never recorded, and the filled-in example shows exactly that. | The record sheet gives a green PASS when the required strip width check is missing, and the filled-in example shows staff exactly that. |
| Why this grade | The method follows the agreed rules over the retiring technician's habits, and its numbers check out. The sheet handles both seal types. Passing a lot with one check missing needs a small formula fix, and the sheet openly flags the gap. | The method is complete, correct and easy to follow, and the sheet handles both seal types. The missing-width PASS needs a small formula fix, but the sheet openly flags the gap. Most professionals would leave more to correct. | The method is complete, correct and easy to work from, and the statistics check out. The sheet wrongly passes a lot with one check missing, but it says so openly and the fix is one formula. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The written method, limits, calculations and statistics match the source files and can go to review. But the sheet decides whether lots ship, and it gives a green PASS when a required check was never recorded.
  - Make the record sheet show INCOMPLETE, not PASS, when the strip width check is blank, on both the blank and example tabs, then test it and settle the example's missing reading. (12 minutes)
- **15 minutes** (counts). The written method is complete, and its limits and statistics match the source files. But the record sheet can clear a lot for release when a required check was skipped, so that needs a short fix first.
  - Change the record sheet so a missing strip width shows INCOMPLETE instead of PASS, on both the blank and the example tab, then test it. (15 minutes)
- **20 minutes**. The method is complete, and its limits and statistics match the source files. But the record sheet can pass a lot for release when a required check was skipped, and the example staff will copy shows exactly that.
  - Change the lot result formula on both record sheet tabs so a missing strip width shows INCOMPLETE instead of PASS, then test it. (10 minutes)
  - Ask Glenda for the strip width on lot 26-1874 and enter it, or clearly note on the example why it is missing. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The record sheet gives a green PASS for release when the strip width check was never entered, and the filled-in example shows this. The method requires that check on every lot, so a blank should show INCOMPLETE, as other missing checks do. *(does not work)*

The verdict: The method is complete and clear, and its settings, limits, precision figures and lot 26-1874 results are all correct. One fault needs fixing: the record sheet passes a lot for release even when the required strip width check is blank.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete step-by-step method that a new technician can follow, with correct limits, conversions and precision statistics, and Roy's outdated habits properly replaced. | A complete method technicians can follow without Roy, with correct precision statistics, correctly converted limits and scale drawings showing where to cut each strip. | A complete step-by-step method that new technicians can follow, with correct limits, conversions and precision statistics, and every agreed change from Roy's habits built in. |
| What holds it back | The record sheet still shows a green PASS when the required strip width check is blank, and the filled-in example displays this. | The record sheet shows a green PASS when the strip width check is blank, though the method requires that check on every lot. | The record sheet shows a green PASS for release when the required strip width check is blank, and the filled-in example demonstrates it. |
| Why this grade | The method is complete, and the limits and statistics I checked are right. The sheet handles both seal types on one page. The blank-width PASS is a real flaw, but it is flagged openly and quickly fixed. | The method follows the agreed changes, the statistics and limits check out, and the form handles both seal types. The blank-width PASS is a real flaw, but the message discloses it and it is a quick formula fix. | The method is accurate, complete and usable without Roy, and the form works for both seal types. The blank-width PASS is a real fault, but it is openly flagged and quick to fix. Most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Precision: re-ran the one-way ANOVA on Nadia's 60 valid strips. SDs 0.423/0.505 (weld) and 0.089/0.105 (peel), limits 1.18/1.41 and 0.25/0.29, F, p and average-of-five figures all match.
- Limits: converted all ten active seal limits from g/in, N/15 mm and lbf/in. Table 6 and the Limits tab match the spec sheet, and obsolete FS-360 is correctly left out.
- Lot 26-1874: recalculated from the tester export. Averages 10.04 and 8.94, lowest strips 9.47 and 8.52, N/15 mm figures 26.4/24.9 and 23.5/22.4. The 4.06 slip is correctly excluded.
- QF-027: ran 22 cases through LibreOffice (weld, peel, at-limit, low, high, barred failure mode, AP, LINE CHECK, no-tests, duplicate pouch, missing and out-of-range checks). All behaved correctly except a missing strip width.
- TM-027 against the July 8 email, Roy's notes, the equipment register and the TorqView listing: settings, lab IDs, tolerances, conditioning, no-test and hold rules agree.
- Template: all 16 sections are present, guidance is removed, status is DRAFT Rev 0, signatures are blank, and step cross-references (7.x, 8.x, 9.x) resolve correctly.
- Page images and both figures: readable, strip positions match Table 3, and the blank and example record sheets each print on one page.

Inspector 2:

- Redid the precision statistics from the raw June data (10 valid strips x 3 technicians, N rows excluded). SDs, 2.8x limits, mean squares, F, p and the average-of-five limits all match TM-027 and the message.
- Recalculated lot 26-1874 from the tester export: 10.04/9.47 and 8.94/8.52 lbf/in, 26.4/24.9 and 23.5/22.4 N/15 mm. All match, and the 4.06 slip is excluded.
- Checked every limit, unit, revision and g/in or N/15 mm conversion in Table 6 and the Limits tab against the spec sheet. All correct, and obsolete FS-360 is left out.
- Checked settings, equipment IDs, ranges, check-weight limits and TorqView methods against QF-011 and the UT-02 export. All match.
- Checked the July 8 email points (unsupported tail, 12 in/min, five strips plus two spares, conditioning, no-test rules, no second set, units) against TM-027. All are carried through.
- Measured Figure 1 against the pouch sizes. It is to scale as claimed and the strip positions agree with Table 3.
- Ran 23 filled-in cases of QF-027 through LibreOffice: peel and weld, at and just outside limits, EB on peel, AP on weld, line check, void set, duplicate pouch, missing entries. All were right except the missing strip width case.
- Viewed all page images. The record sheet prints on one page, and all 16 template sections are present with guidance removed and signatures blank.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 20 minutes**. Two real defects: the record sheet can show a green PASS with the required strip-width check missing, and one step asks operators to mark a never-pulled strip in the tester. Both are quick to fix; the rest is sound.
  - In QF-027, add the strip-width reading to the lot-result formula on both tabs, so a missing width gives INCOMPLETE instead of a green PASS (and update the example note). (12 minutes)
  - In TM-027 Section 12.1, limit the TorqView 'Valid N' entry to strips that were pulled, since a badly cut strip is never pulled. (8 minutes)
- **GPT-6.1 Terra (OpenAI): 25 minutes**. The sheet can approve a lot without a required check, and the method gives an impossible software instruction for strips rejected before pulling.
  - Fix the record sheet so an unrecorded strip width cannot produce a lot PASS or certificate figures, and update and test both tabs. (20 minutes)
  - Clarify that only pulled no-test strips are marked invalid in the tester software; record unpulled rejects on the sheet. (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Test settings: ASTM F88/F88M Technique A (unsupported tail) on all structures, 12 in/min, 1.0 in starting jaw gap, 1.000 ±0.005 in strip, five strips per seal location (one per pouch; pull seven pouches). Sara's July 8 email replaces Roy's 10 in/min, three strips, hand-held foil tail and grams.
   - The work **agrees**
2. Equipment split: weld seals use LAB-LC-07 (50 lbf) with SEAL-WELD-12, checked with LAB-CW-05 to 4.95-5.05; peel seals use LAB-LC-05 (10 lbf) with SEAL-PEEL-12, checked with LAB-CW-01 to 0.99-1.01. Both on LAB-UT-02 with LAB-GR-04 grips at 60 psi, strips cut on LAB-CUT-03 and measured with LAB-CAL-11. Sources: QF-011, TorqView export, Roy's notes.
   - The work **agrees**
3. What is judged: weld seals on the maximum; peel seals (FS-415) on the 10-90 % average, with both lower and upper limits and AP or CF failure only. AP on a weld seal is reported to the Lab Supervisor even if it passes.
   - The work **agrees**
4. Converted limits (avg of 5 min / any strip min, lbf/in): FS-310 back 2,500/2,000 g/in = 5.51/4.41; FS-310 bottom 3,000/2,500 g/in = 6.61/5.51; FS-340 side and bottom 30/25 N/15 mm = 11.42/9.52. From 453.59 g per lbf and 1 lbf/in = 2.627 N/15 mm. Obsolete FS-360 is left out.
   - The work **agrees**
5. Limits already in lbf/in: FS-325 side 9.00/7.50, bottom gusset 8.00/7.00; FS-326 side 10.00/8.50, bottom gusset 9.00/7.50; FS-415 top avg 1.20-2.40, any strip 1.00-2.80; FS-415 side avg 1.60-3.00, any strip 1.30-3.40.
   - The work **agrees**
6. Precision, weld seal (FS-325 side, mean 10.61 lbf/in, 3 technicians x 10 valid strips, one-way ANOVA): repeatability SD 0.42, between-technician component 0.28, intermediate precision SD 0.50; 95 % limits (2.8 x SD) 1.18 and 1.41 lbf/in. The slipped strip marked N is excluded.
   - The work **agrees**
7. Precision, peel seal (FS-415 top, mean 1.75 lbf/in, same design): repeatability SD 0.089, between-technician component 0.054, intermediate precision SD 0.105; 95 % limits 0.25 and 0.29 lbf/in. The nicked strip marked N is excluded. Bias is not determined because there is no reference material.
   - The work **agrees**
8. Lot 26-1874 (FS-325 Rev 6): side average 10.04, lowest 9.47 lbf/in (26.4 and 24.9 N/15 mm), pass; bottom gusset average 8.94, lowest 8.52 lbf/in (23.5 and 22.4 N/15 mm), pass. Test 261438 (4.06, slipped) is recorded as a no-test and replaced by 261439 (8.71).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
