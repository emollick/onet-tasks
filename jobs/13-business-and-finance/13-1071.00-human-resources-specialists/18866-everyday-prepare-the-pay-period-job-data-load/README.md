# Prepare the pay-period job data load

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Human Resources Specialists](../README.md) › everyday assignment for O\*NET task 18866

> **O\*NET task:** Prepare or maintain employment records related to events, such as hiring, termination, leaves, transfers, or promotions, using human resources management system software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 31 personnel action forms and 16 new starters into a complete, balanced HR system load file covering hires, separations, leaves, transfers and promotions. |
|:---|:---|
| Employer (invented) | Cumbre Customer Solutions, Inc. (contact center operator, about 7,400 employees), El Paso, TX |
| To hand over | Completed HR system load workbook (Excel) |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **PP2615 job data batch: handover**
>
> Monday, July 20, 2026, 12:20 pm
>
> I move to the benefits conversion project this afternoon, so the records desk is yours. The first thing due is the PP2615 batch (July 5–18). Cut-off was noon today and everything that counts is in the folder: 31 PAFs, 16 starters on the ATS export and the two class rosters. I have not started keying any of it.
>
> I need one file: the load template filled in completely and saved as `PP2615_HCM_load.xlsx`. That means PERSON, JOB_ACTION, NOT_LOADED and BATCH_CONTROL. Mei Howard runs it into HCM at 10:00 Tuesday, straight from your workbook. Nobody re-keys or tidies it after you, and payroll for the 24th runs off the result.
>
> Please hold to the following:
>
> - SOP-114 rev. 9 governs. Where a manager's form and the SOP disagree on a date or a rate, load what the SOP says.
> - Every row is a full row. A blank in a required field wipes that field in HCM.
> - The job extract was run at 7:15 this morning. The July 5 step increases are already in it. Nothing from this packet is.
> - Every PAF and every starter ends up either loaded or on NOT_LOADED. For anything held, say exactly what is missing and who it goes back to, because Mei sends those back from your list.
> - BATCH_CONTROL has to agree with the sheets. Mei checks the row counts, totals and department headcounts against HCM after the load, and she will reject the batch if one figure is off.
> - IDs keep their leading zeros. Dates are real dates.
>
> The reference tables are the July set and are current.
>
> Natalie Brown  
> HR Records, Cumbre Customer Solutions

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ATS\_starters\_export\_2026-07-20.csv](inputs/ATS_starters_export_2026-07-20.csv) · CSV table, 4 KB
- [HCM\_current\_job\_extract\_2026-07-20.xlsx](inputs/HCM_current_job_extract_2026-07-20.xlsx) · Excel workbook, 74 KB
- [HCM\_load\_template\_v9.xlsx](inputs/HCM_load_template_v9.xlsx) · Excel workbook, 25 KB
- [HCM\_reference\_tables\_2026-07.xlsx](inputs/HCM_reference_tables_2026-07.xlsx) · Excel workbook, 13 KB
- [HR-SOP-114\_Employment\_Records\_Processing.docx](inputs/HR-SOP-114_Employment_Records_Processing.docx) · Word document, 39 KB
- [New\_hire\_class\_rosters\_2026-07.pdf](inputs/New_hire_class_rosters_2026-07.pdf) · PDF, 5 KB
- [PAF\_packet\_PP2615.pdf](inputs/PAF_packet_PP2615.pdf) · PDF, 74 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PP2615\_HCM\_load.xlsx](output/PP2615_HCM_load.xlsx) · Excel workbook, 33 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> **PP2615 job data batch: ready for Mei's 10:00 load**
>
> Natalie, the load file is done: `PP2615_HCM_load.xlsx`. **"Prepared by" on BATCH_CONTROL is blank** and needs a name before it goes to Mei.
>
> | | PAFs | Starters | Total |
> |---|---|---|---|
> | Received | 31 | 16 | 47 |
> | Loaded | 28 | 14 | 42 |
> | Not loaded | 3 | 2 | 5 |
>
> There are 59 JOB_ACTION rows and 14 PERSON rows. Active headcount goes from 355 to 361. I recounted closing headcount by department from the finished rows, and it matches BATCH_CONTROL.
>
> **Not loaded**
> - **Montoya, Susana (PAF-26-01344):** the raise is 16%, so it needs Compensation approval from Kathryn Green. It goes back to Nathan Ibarra, who asked for July 19.
> - **Nevarez, Darnell (PAF-26-01348):** the receiving manager's approval from Alma Tarango is missing. It goes back to Olivia Silva.
> - **Chavez, Valeria (PAF-26-01335):** this duplicates PAF-26-01303, which is loaded. Closed.
> - **Lerma, Ismael and Saldaña, Brayan:** both were class no-shows. Closed.
>
> If the two missing approvals arrive by the August 3 cut-off, both forms can load in PP2616, still dated July 19 and with no retro.
>
> **Where the load differs from the form or ATS export**
> - **Espinoza, Alfredo and Salas, Benjamin:** both forms asked for July 13, which is mid-period. They load July 19.
> - **Salas, Benjamin:** a 4% raise gives \$15.34, below the new grade's minimum, so he loads at \$15.75.
> - **Natividad, Rodrigo:** his hire date is July 7, his first day in class, not July 6.
> - **Ortega, Maribel:** she is former employee Maribel Valles, rehired under 0061346. Her service date is adjusted to 11/01/2023.
> - **Saucedo, Edgar:** he left "worked here before" blank but matches 0063273. He is a rehire, and his service date restarts July 13.
> - **Anderson, Janet and Ruiz, Karina:** their bilingual differential ends because their new departments are not designated. Neither form mentions it, so their managers may want to tell them.
>
> **For Mei**
> - **Supervisor changes:** 15 rows have no form of their own. Eight move Janet Villalobos's team to Brianna Williams on July 18, and seven move Joshua Enriquez's team to Brandon Lucero on July 19.
> - **Retro:** the only retro row is Oscar Quezada, who separated July 3.
> - **Future-dated:** Felipe Sanchez's unpaid leave row is dated August 3, when his paid leave ends.
>
> **One judgment call**
> - **Quintana, Ricardo (PAF-26-01264):** he moves from Northeast to Las Cruces, and only the Las Cruces Site HR, Lorraine Ramirez, signed. The SOP asks for "Site HR" without saying which site, so I loaded it. If you need Hector Pierce's signature too, tell Mei before 10:00. Pulling the row changes the BATCH_CONTROL figures, so the file would have to be redone.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every form and starter is correctly loaded or held with a clear reason. Dates, pay rates and supervisors follow the rules, and the control totals agree. The blank "Prepared by" line changes nothing in the load.
- **Nothing** (counts). All 47 items are loaded or held correctly; dates, pay, supervisors and control totals agree with the rules and source records. Only the preparer's name is blank, which changes no record or figure.
- **Nothing**. Every form and starter is accounted for. Dates, pay rates, supervisors, held items and control totals matched the source files and rules when rechecked. The blank "Prepared by" line affects no record or figure.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by" line on the batch control sheet is blank, though the request was for the template filled in completely. It should name the preparer or be marked for signature. No employee record or total is affected. *(missing)*

The verdict: The workbook is ready to load: all 47 forms and starters are accounted for, and the dates, pay rates, supervisor changes, held items and control totals match the source files and procedure. The only gap is a blank \"Prepared by\" line on the control sheet.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | All 59 job rows follow the procedure's date, pay, rehire and supervisor rules, and every control total agrees with the sheets. | Every rule-driven trap is handled correctly, from moved effective dates and rehire service dates to leave splits, and the control totals match the rows. | All 59 job rows follow the procedure, including the hard cases, and every control total agrees with the sheets. |
| What holds it back | The "Prepared by" line on the batch control sheet was left blank, although the template was to be filled in completely. | The "Prepared by" line on the batch control sheet was left blank although the template was to be filled in completely. | The "Prepared by" line on the batch control sheet was left blank, though the template was to be filled in completely. |
| Why this grade | The file can be loaded as it stands. I checked rates, dates, rehires, held forms and headcounts against the sources and found no errors. Most experienced people would slip on at least one of these many rules. | All 47 source items are accounted for, and my checks of rates, dates, supervisors and totals found no errors. The file can be loaded as is. Most experienced clerks would slip on at least one record. | The file can be loaded as it stands. Dates, pay, rehires, leaves and supervisor changes follow the rules, and held items say what is missing and from whom. Most professionals would slip somewhere in this many traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every form and starter is accounted for, and the dates, pay rates, supervisor changes and control totals match the rules and source records. The blank "Prepared by" name and one approval question are clearly flagged.
- **Nothing** (counts). Every form and starter is accounted for, and dates, pay rates, supervisors and control totals match the rules and source records when recalculated. The only blank is the preparer's name, openly flagged and filled in at sign-off.
- **Nothing**. Every form and starter is accounted for. Dates, pay rates, supervisor moves and control totals matched when recomputed from the source files. The blank "prepared by" name is flagged and does not affect the load.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The load file is correct: every form and starter is loaded or held for the right reason, dates and pay follow the procedure, and the control totals match. Only the "Prepared by" name is left blank, which the covering message clearly points out.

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
| What it does best | Every loaded row follows the procedure, including the hidden rehires, rate minimums, stacked leave and supervisor rows, and the control totals agree exactly. | All 59 job rows follow the procedure on dates, rates, rehires, split leave and supervisor changes, and the control figures agree with the sheets. | Every job row I checked matches the forms, the SOP and the extract, and the control totals and headcounts agree exactly. |
| What holds it back | "Prepared by" is left blank, and the one-site-signature transfer is left for Natalie to settle before the load. | "Prepared by" on the control sheet is left blank, so someone must fill it in before the load. | "Prepared by" on the control sheet is left blank, so someone must fill it in before the file goes to Mei. |
| Why this grade | One wrong figure would get this batch rejected, and none was found. It catches traps most clerks would partly miss, holds the right forms with clear reasons, and briefly explains every departure from the managers' requests. | The file can be loaded as it stands. It avoids the many traps in the forms, where most experienced clerks would miss at least one and have the batch rejected. Only a name is missing, and that is flagged. | The file can be loaded as it stands. It handles the traps most people slip on: hidden rehires, supervisor changes, minimum pay, split leave and missing approvals. The message clearly flags the one doubtful case. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 31 PAF page images (tick boxes, approvals, dates, rates) against JOB\_ACTION and NOT\_LOADED: every form is accounted for. Holds 01344 and 01348 and duplicate 01335 are correct.
- Compared all 59 JOB\_ACTION rows field by field with the job extract: only the fields each action should change have changed, and no required field is blank.
- Checked location, tax location, grade, FLSA, pay frequency, pay range, FTE and full/part-time, HR status and employee status on every row against the reference tables: no exceptions.
- Recalculated pay: Reyes 16.12, Salas 15.75 (raised to minimum), Enriquez 53,425, Lucero 20.57, Ruiz 18.92. All match.
- Checked effective dates against SOP section 2: mid-period requests moved to 07/19, separations dated the day after last day worked, Ledesma 07/13, Natividad 07/07. All correct.
- Checked EFFSEQ, sort order and retro flag: Reyes is sequence 1 after the 07/05 step increase, NEW rows sort last, and only Quezada is retro. All correct.
- Ran search/match on all 16 starters by birthdate and last four of SSN: only Ortega (0061346) and Saucedo (0063273) match. Ortega's 233-day gap gives 11/01/2023; Saucedo's gap is over 365 days, so his service date restarts. Both correct.
- Rebuilt the direct reports of Villalobos and Enriquez from the extract: 8 and 7 DTA/SUP rows are needed and present. Limon keeps her leave status and dates.
- Checked bilingual and shift codes for starters, transfers and the exempt promotion against SOP 3.6 and 3.7: correct.
- Checked rehire eligibility from notice days: Thompson 15 days Y, Villalobos J. 15 days Y, Hinojos 3 days N. Others follow the table.
- Compared the PERSON sheet with the ATS export: 14 rows, proper case, phone format, leading zeros, former name and I-9 dates are all correct.
- Recalculated BATCH\_CONTROL: 59 rows by action, 2,312 hours, 964.56 hourly, 111,925 annual, 1 retro row, and opening and closing headcount by department (355 to 361). All match.
- Checked the file structure: template sheets and headers unchanged, no formulas, IDs stored as text, dates stored as real dates.
- Checked the message's counts and statements against the workbook and source files: they hold. The blank 'Prepared by' field and the Quintana Site HR question are both disclosed.

Inspector 2:

- Accounted for all 31 PAFs and 16 starters: 28 + 14 loaded and 3 + 2 on NOT\_LOADED. Each appears once, with the correct hold code and return-to.
- Read the PAF checkboxes from page images and checked every approval block against SOP 8.1. Only Montoya (Compensation) and Nevarez (receiving manager) lack a required signature.
- Quintana's form has only the Las Cruces Site HR signature. The SOP does not say which site must sign, and the message discloses the choice, so this is not an error.
- Compared all JOB\_ACTION rows for existing staff with the extract, field by field. Only the intended fields changed, and EFFSEQ 1 is correct for Reyes and for Ruiz's second row.
- Recalculated pay: Reyes 16.12, Salas 15.75 (grade minimum), Ruiz 18.92, Lucero 20.57, Enriquez 53,425. All match.
- Checked effective dates: mid-period requests moved to 07/19, separations dated the day after last day worked, Ledesma 07/13, Natividad 07/07. All correct.
- Ran search/match on birthdate and SSN last four. Only Ortega (0061346) and Saucedo (0063273) match, and service dates 11/01/2023 (233 days) and 07/13/2026 are correct.
- Checked bilingual differential, shift, benefit program, FTE, rehire eligibility and retro flags against the SOP and reference tables. All correct.
- Checked supervisor changes: 8 Villalobos and 7 Enriquez reports, with Thompson, Lucero and Anderson correctly excluded and Limon kept on leave status.
- Recomputed BATCH\_CONTROL: 59 rows, hours 2,312, hourly sum 964.56, annual sum 111,925, 1 retro row, and department headcounts 355 to 361. All match.
- Checked PERSON names, addresses, phones, birthdates and I-9 dates against the ATS export. All match and are in the required format.
- Checked file structure: columns match the template, there are no formulas, IDs are text with leading zeros, dates are real dates, and the sort order follows SOP 1.4.
- Checked the message's claims against the workbook and sources. They hold, and it openly flags that 'Prepared by' is blank.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. JOB\_ACTION has 59 rows: HIR 12, REH 2, PRO 5, XFR 5, PAY 1, DTA 18 (15 supervisor, 2 hours, 1 conversion), LOA 4, PLA 1, RFL 3, TER 7, RET 1. PERSON has 14 rows. Of 47 source documents 42 are loaded (28 PAFs, 14 starters).
   - The work **agrees**
2. NOT\_LOADED has 5 entries: PAF-26-01344 Montoya (16.0% promotion increase, Compensation/Kathryn Green approval missing, back to Nathan Ibarra); PAF-26-01348 Nevarez (Receiving manager/Alma Tarango approval missing, back to Olivia Silva); PAF-26-01335 Chavez (duplicate of the abandonment form received first); no-shows C-119571 Lerma and C-119706 Saldaña.
   - The work **agrees**
3. Two starters are rehires by birthdate + SSN last four: Maribel Ortega (formerly Valles) keeps 0061346, 233-day break, SERVICE\_DT 11/01/2023; Edgar Saucedo keeps 0063273, 653-day break, SERVICE\_DT 07/13/2026. Rodrigo Natividad is hired 07/07/2026, his first day actually in class. Tessa Hollis has no BSP.
   - The work **agrees**
4. New rates: Reyes \$16.12 (07/05, EFFSEQ 1 after the existing step row); Salas \$15.75 (4% gives 15.34, raised to N11 minimum; date moves 07/13 to 07/19); Lucero \$20.57; Enriquez \$53,425 annual, exempt (23.35 x 2,080 x 1.10); Ruiz \$18.92, as two rows on 07/19 (XFR seq 0 at 17.85, PRO seq 1), BSP ends.
   - The work **agrees**
5. Other dates: Espinoza's transfer moves from 07/13 to 07/19; Quezada's separation is 07/03/2026 and is the only RETRO\_FLAG Y; Ledesma separates 07/13/2026 with last day worked 04/17/2026; Sanchez has PLA/PAR 07/06 and LOA/FML 08/03, both with expected return 09/28/2026.
   - The work **agrees**
6. Separation REHIRE\_ELIG: Y for Thompson, Villalobos (Janet), Garcia, Quezada, Ledesma; N for Hinojos (3 days' notice), Chavez (abandonment), Villalobos (Carlos, attendance).
   - The work **agrees**
7. Supervisor cascade: 8 DTA/SUP rows dated 07/18 move Janet Villalobos's team to Brianna Williams 0055332 (including Rocio Limon, who stays on leave status L with her leave dates); 7 rows dated 07/19 move Joshua Enriquez's team to Brandon Lucero 0054248. Thompson, Lucero and Anderson need none.
   - The work **agrees**
8. Control totals: STD\_HOURS 2,312; hourly COMPRATE 964.56; annual COMPRATE 111,925. Headcount 355 + 14 - 8 = 361; closing by department: 410210 39, 410220 44, 410225 49, 410310 46, 410330 44, 410410 37, 410420 32, 410900 32, 420100 16, 420200 11, 430100 11.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
