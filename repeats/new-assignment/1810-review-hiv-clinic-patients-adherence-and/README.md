# Review HIV clinic patients' adherence and drug use

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 1810 of [Pharmacists](../../../jobs/29-healthcare/29-1051.00-pharmacists/README.md)

> **O\*NET task:** Analyze prescribing trends to monitor patient compliance and to prevent excessive usage or harmful interactions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/29-healthcare/29-1051.00-pharmacists/1810-everyday-complete-the-january-panel-utilization/README.md).

| What was asked | Analyze six months of pharmacy fills for 43 HIV clinic patients, flag poor adherence, overuse and interactions, and write notes to their prescribers. |
|:---|:---|
| Employer (invented) | Hanover Point Specialty Pharmacy, New York, NY |
| To hand over | Excel review workbook and Word document of prescriber notes |
| Time a person needs from scratch | **21 hours** (three estimates: 19, 21, 21) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Julia Cooper, MD, Medical Director, Cherry Street Community Health Center <jcooper@cherrystreetchc.org>  
> **To:** Brian Lindqvist, PharmD, Clinical Pharmacist, Hanover Point Specialty Pharmacy  
> **Cc:** Layla Fernandez, Client Services, Hanover Point Specialty Pharmacy  
> **Date:** Wednesday, September 9, 2026  
> **Subject:** Adherence and drug utilization review, March to August 2026
>
> Dear Dr. Lindqvist,
>
> I am writing to request the semiannual review of our patients on antiretroviral therapy, as provided in Schedule C of our agreement. The review period is March 1 through August 31, 2026.
>
> Please send the following by Friday, September 18:
>
> 1. **The review workbook (.xlsx).** It should show each patient's adherence result and any excess use, duplication or interaction you find. It should also show totals by prescriber compared with the last review.
> 2. **The prescriber notes (one .docx).** Please complete one note on your standard form for each patient who requires one, grouped by prescriber. Dr. Papadakis, Ms. Long, Dr. Hamilton and Ms. Clark will each receive their own section, so every note should be complete on its own.
>
> Our patient list, dated September 8, is enclosed. It includes the latest viral loads and the over-the-counter products patients have told us about. Ms. Fernandez has confirmed that your dispensing records, refill call log, last review, protocol and note form are in the same folder.
>
> Our quality committee meets on Thursday, September 24. I will present the totals there, and the prescribers will act on the notes before that date. Several patients have had medicines added by outside specialists since the spring, and I would be grateful for particular care with those.
>
> Please use clinic ID numbers only in both documents.
>
> Thank you for your attention to this matter.
>
> Sincerely,
>
> Julia Cooper, MD  
> Medical Director  
> Cherry Street Community Health Center  
> New York, NY

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CSCHC\_ART\_patient\_list\_2026-09-08.xlsx](inputs/CSCHC_ART_patient_list_2026-09-08.xlsx) · Excel workbook, 9 KB
- [HPSP-CS-014\_review\_protocol.pdf](inputs/HPSP-CS-014_review_protocol.pdf) · PDF, 6 KB
- [HPSP-CS-021\_prescriber\_note\_form.docx](inputs/HPSP-CS-021_prescriber_note_form.docx) · Word document, 37 KB
- [HPSP\_dispensing\_2026-03-01\_to\_2026-08-31.csv](inputs/HPSP_dispensing_2026-03-01_to_2026-08-31.csv) · CSV table, 67 KB
- [HPSP\_prior\_review\_2025-09\_to\_2026-02.xlsx](inputs/HPSP_prior_review_2025-09_to_2026-02.xlsx) · Excel workbook, 9 KB
- [HPSP\_refill\_call\_log\_2026-03\_to\_2026-08.xlsx](inputs/HPSP_refill_call_log_2026-03_to_2026-08.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CSCHC\_adherence\_DUR\_review\_2026-03\_to\_2026-08.xlsx](output/CSCHC_adherence_DUR_review_2026-03_to_2026-08.xlsx) · Excel workbook, 66 KB
- [CSCHC\_prescriber\_notes\_2026-03\_to\_2026-08.docx](output/CSCHC_prescriber_notes_2026-03_to_2026-08.docx) · Word document, 53 KB

CSCHC\_prescriber\_notes\_2026-03\_to\_2026-08.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CSCHC_prescriber_notes_2026-03_to_2026-08.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CSCHC_prescriber_notes_2026-03_to_2026-08.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Dear Dr. Cooper,
>
> I have completed the review workbook and the prescriber notes for March to August 2026. Of the 43 patients on your list, 15 need a note, and 6 of those notes are Urgent. The notes are not yet signed, and the same-day phone calls for the Urgent ones have not been made.
>
> **Urgent notes, best handled before the 18th if possible**
>
> | Clinic ID | Prescriber | Finding |
> |---|---|---|
> | CS-22818 | Dr. Papadakis | Simvastatin with Prezcobix; low adherence; viral load 265 |
> | CS-21967 | Dr. Hamilton | Omeprazole with Odefsey; viral load 310 |
> | CS-22669 | Ms. Long | Rifampin with Biktarvy; viral load 460 |
> | CS-21815 | Ms. Long | Fluticasone-salmeterol with Symtuza |
> | CS-20781 | Ms. Long | No antiretrovirals on hand since May 2; cannot be reached |
> | CS-20539 | Ms. Clark | Over-the-counter esomeprazole with Juluca |
>
> Outside specialists ordered the added drug in four of these six. Our pharmacy dispensed all four, and our call log shows no call to your clinic about them.
>
> **Three Prompt notes should not wait the full 10 business days**
> - **CS-24093** appears to be taking Genvoya and Biktarvy together. Our pharmacy kept refilling Genvoya after the May 12 change, and the next fill is due about September 26.
> - **CS-24281** ran out of Symtuza on August 18. If there has been no fill since, she reached 30 days without treatment on September 17. I did not have September sales to check.
> - **CS-22277** used 12 albuterol inhalers with no controller. Our March note about this has no reply on file.
>
> **Totals for September 24**
>
> | Measured patients | Last review | This review |
> |---|---|---|
> | Number measured | 42 | 41 |
> | On target (90% or higher) | 33 (78.6%) | 31 (75.6%) |
> | Watch (80% to under 90%) | 7 | 5 |
> | Low (under 80%) | 2 | 5 |
> | Average days covered | 92.9% | 92.5% |
>
> - **Viral load:** six patients are at 200 or higher. Three of them collected their refills on time, so the adherence totals alone understate the problem.
> - **Patient changes:** two patients left and two joined since the last review. The workbook also compares the 40 patients measured both times.
>
> **Before the notes go out**
> - **Drug references:** I could not open the current FDA labeling or DHHS guidelines while preparing this. The interaction findings and the doses recommended in the notes should be checked against them before signing.
> - **Signature and date:** the pharmacist line is blank on every note. I dated them September 18, so please change the date on any sent earlier.
> - **Reply dates:** ten business days from September 18 is October 2, after your meeting. Each section therefore asks for replies by September 24 where possible.
>
> Both documents use clinic ID numbers only. The workbook also lists our own follow-up calls and refill holds, none of them done yet.
>
> Files are in output/:
> - CSCHC_adherence_DUR_review_2026-03_to_2026-08.xlsx
> - CSCHC_prescriber_notes_2026-03_to_2026-08.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The adherence figures match the sales records, the serious drug conflicts are caught, and the advice is specific. One note gives a refill date already past, but its urgent instructions stay the same.
- **Nothing** (counts). Every adherence figure I recalculated matches the records, and no patient or drug conflict was missed. The slightly stale rifampin refill date sits in a note already marked Urgent, telling the prescriber to act at once.
- **Nothing**. The adherence figures match the sales records, every patient needing a note has one, and the drug advice is sound. One note gives a refill date already past, but its urgent instructions stay the same.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note for patient CS-22669, dated September 18, says the next rifampin fill "falls due about 9/14", a date already past. It should say the fill may already have been collected and ask whether she is still taking rifampin. *(wording)*

The verdict: The adherence figures, prescriber totals, drug interaction findings and all 15 notes match the pharmacy records, and the advice is specific and sound. The one slip is a note that treats a refill date four days past as still ahead; the urgent advice still holds.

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
| What it does best | Catches every dangerous drug combination, including one bought over the counter, and gives each prescriber specific, workable steps on a one-page form. | It catches every dangerous drug combination, including the over-the-counter one, and gives each prescriber specific, workable steps that can be accepted or declined. | It catches every dangerous drug combination and refill problem, and gives each prescriber a one-page note with specific steps they can act on. |
| What holds it back | The rifampin note treats a September 14 refill as still to come, though the note is dated September 18. | The urgent rifampin note speaks of a September 14 refill as still to come, though the note is dated September 18. | The rifampin note treats a September 14 refill as still to come, though the note is dated September 18. |
| Why this grade | All 43 patients are measured by the agreed rules, the 15 who need notes get clear and safe advice, and the totals are ready for committee. The only confirmed slip is one outdated refill date. | All 43 patients are accounted for, adherence figures follow the protocol's difficult rules, and the 15 notes give safe, practical advice. The one confirmed slip is a stale refill date that would not change what the prescriber does. | All 43 patients are covered, the adherence figures follow the agreed protocol, and all 15 notes give safe, specific advice. Few pharmacists would be this thorough in the usual time, and the only confirmed slip is minor. |

<details>
<summary>1 report that did not hold when checked</summary>

- The workbook admits that current FDA labeling and the DHHS guidelines were not opened and that class 1 and 2 entries still need confirming before signing. The notes state label contraindications and dose limits as settled and carry no such caveat. The protocol requires the check against current references, so it should have been done or flagged in the notes too.
  - Dropped: The workbook openly tells the pharmacist to confirm classes before signing. The notes are unsigned, and their interaction statements are correct. No error shown.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed PDC day by day for every patient from sold dates (carry-forward, two-product regimens, ART changes, the 5/19 to 5/28 hospital stay, the Tampa fill, the 6/30 transfer). All 41 measured results, days and tiers match.
- Recomputed the prescriber totals, means, comparison with the last review and the 40-patient same-patient table. All match.
- Checked prescriber, ART, VL, VL date and last PDC on the Patient results sheet against the clinic list and last review. No differences.
- Checked the ART fills and Interaction check sheets against the dispensing file for sold dates, counts, RTS fills and first and last sales. No unexplained differences.
- Recomputed the excess supply ratio for drugs with three or more sales. Only albuterol (1.63) and zolpidem (1.26) reach 1.20.
- Checked the opioid with benzodiazepine overlap (169 days, 60 MME), the Genvoya and Biktarvy overlap (112 days) and albuterol (6 canisters in a 90-day window). All correct.
- Screened every ART and co-medication pair from trade knowledge. The five class 1 and two class 2 interactions are right, and I found none missed.
- Read all 15 notes against the fills, call log, clinic list and protocol. Patients, priorities, repeat marks, dates and quantities are right. The drug alternatives and doses are sound.
- Rendered both files. The 19 note pages fit one note per page. The workbook pages I viewed (1, 2 and 4) are readable with no overlaps.

Inspector 2:

- Recalculated PDC for all 42 patients with oral ART day by day from the dispensing file (carry-forward, two-product regimens, RTS fills, Tampa fill, hospital stay, transfer, regimen changes): every days-measured, days-covered and PDC figure matches.
- Checked prescriber, ART, VL, VL date and last PDC for all 43 patients against the clinic list and the last review: no differences.
- Traced the totals by prescriber, the last-review figures, the same-patient table and the finding and note counts: correct.
- Ran the excess-supply ratio for every drug with 3 or more sales: only albuterol (1.63) and zolpidem (1.26) reach 1.20. The maximum of 6 albuterol canisters in 90 days is confirmed.
- Opioid with benzodiazepine overlap of 169 days at 60 MME, and duplicate ART overlap of 112 days: both confirmed.
- Screened every ART and co-medication pair, including OTC products: all class 1, 2 and 3 findings are present and correctly classed.
- Checked the 15 notes against the protocol triggers: no patient missing or extra. Urgent, Prompt and Repeat marks follow the protocol; the CS-24093 judgement call is disclosed in the workbook.
- Checked the fill dates, quantities, call-log quotations and clinical recommendations in the notes: dates and quotations match the inputs and the drug advice is sound. One date is out of step with the note date.
- Looked at the page images of the notes and the workbook: form fields complete, one note per page, nothing clipped or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PDC by tier, 41 measured patients: 31 on target, 5 watch, 5 low. CS-20742 is not measured (49 days) and CS-23731 is not measured (Cabenuva). 75.6% on target and mean PDC 92.5%, against 78.6% and 92.9% last review (42 measured).
   - The work **agrees**
2. Low PDC: CS-20781 60/182 = 33.0%; CS-24281 120/174 = 69.0%; CS-21595 128/176 = 72.7%; CS-22634 140/183 = 76.5% (repeat finding, 78.9% last time); CS-22818 139/179 = 77.7% (Prezcobix and Descovy both on hand).
   - The work **agrees**
3. Watch PDC: CS-20129 86.1%, CS-22574 86.2%, CS-20399 86.3%, CS-21236 87.4%, CS-23322 88.1%. These get counseling calls, not prescriber notes. CS-22959 is 160/170 = 94.1% after removing 10 inpatient days; CS-21822 is 170/177 = 96.0% with the verified Tampa fill; CS-21620 is 117/119 = 98.3% through 6/30.
   - The work **agrees**
4. Percent on target by prescriber, now vs last: Papadakis 66.7 (6/9) vs 70.0; Long 81.8 (9/11) vs 81.8; Hamilton 81.8 (9/11) vs 81.8; Clark 70.0 (7/10) vs 80.0.
   - The work **agrees**
5. Excess use and duplication: CS-24601 zolpidem 210/167 = 1.26; CS-22277 albuterol 12 canisters, ratio 275/169 = 1.63, up to 6 in 90 days, no controller, repeat finding; CS-24147 oxycodone with clonazepam, 169 days overlap, 60 MME/day, no naloxone dispensed; CS-24093 Genvoya sold 4 more times (120 tablets) after the 5/12 change to Biktarvy.
   - The work **agrees**
6. Interactions needing a note: CS-21967 Odefsey with omeprazole; CS-20539 Juluca with OTC esomeprazole; CS-22669 Biktarvy with rifampin; CS-22818 Prezcobix with simvastatin; CS-21815 Symtuza with fluticasone-salmeterol (all class 1); CS-20231 Symtuza with apixaban 5 mg twice daily (reduce to 2.5 mg or change ART); CS-21595 Dovato with metformin 2,000 mg a day (limit 1,000 mg).
   - The work **agrees**
7. Class 3 only, workbook but no note: CS-22672 Tivicay with metformin 500 mg twice daily; CS-21431 Biktarvy with metformin; CS-22018 Biktarvy with calcium; CS-22221 Dovato with iron; CS-23649 Odefsey with famotidine; CS-21451 Symtuza with atorvastatin 20 mg.
   - The work **agrees**
8. 15 prescriber notes: Papadakis 3 (22552, 22818, 24093); Long 4 (20231, 20781, 21815, 22669); Hamilton 4 (21967, 24147, 24281, 24601); Clark 4 (20539, 21595, 22277, 22634). Six are Urgent: the five class 1 patients and CS-20781 (no ART since early May). CS-22552 has VL 2,900 despite PDC 98.9%, so check actual intake and order resistance testing.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
