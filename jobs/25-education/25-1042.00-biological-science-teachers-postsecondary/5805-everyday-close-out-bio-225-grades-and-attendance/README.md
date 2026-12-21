# Close out BIO 225 grades and attendance

[All jobs](../../../README.md) › [Education](../../README.md) › [Biological Science Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 5805

> **O\*NET task:** Maintain student attendance records, grades, and other required records.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine a microbiology course's attendance, lab and exam records into a final gradebook, and prepare the grade file the Registrar needs. |
|:---|:---|
| Employer (invented) | Ruggles College of Health Sciences, Boston, MA |
| To hand over | Excel gradebook and CSV grade upload file |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Whitfield <k.whitfield@rugglescollege.edu>  
> **To:** Opal Graham <o.graham@rugglescollege.edu>  
> **Date:** Friday, December 18, 2026, 8:42 AM  
> **Subject:** BIO 225: final gradebook and grade file
>
> Opal,
>
> The BIO 225 final exam scores are posted and all three lab instructors have turned in their sheets, so the course can be closed. Grades are due to the Registrar at noon on Monday. Please get the following to me by 9:00 Monday so I can sign off first.
>
> 1. **The final gradebook, as an Excel workbook** (BIO225_F26_Final_Gradebook.xlsx). This is the copy the department keeps on file.
>    - One row for each student on the roster, including the withdrawals and the auditor. Count attendance for withdrawn students through their withdrawal date.
>    - For each student: lecture and lab attendance totals (present, excused, unexcused, late, made up), the score for each component in the syllabus, the lab average, the course average and the final grade.
>    - The attendance and scores behind those totals, on their own sheets. Leave the formulas live so I can trace a grade.
>    - One sheet listing every student whose grade is not simply the letter that goes with the average (lab rule, FN, Incomplete), with a line on the reason. Those are the ones I get asked about.
>
> 2. **The grade upload file, as a CSV**, in the layout in Regina Burton's memo.
>
> Attached are the syllabus, the memo, the roster, the LMS export, the PollDesk lecture attendance, the lab records for all three sections, and David Chapman's absence and make-up log. David brought the log up to date yesterday. Where it differs from an instructor's sheet, PollDesk or the LMS, use the log.
>
> All the grading is done, so no scores should change apart from the corrections in the log.
>
> Thanks,  
> Kathryn
>
> Kathryn Whitfield  
> Chair, Department of Biological Sciences  
> Ruggles College of Health Sciences, Boston

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BIO225\_Absence\_Makeup\_Log\_F26.xlsx](inputs/BIO225_Absence_Makeup_Log_F26.xlsx) · Excel workbook, 10 KB
- [BIO225\_Lab\_Records\_F26.xlsx](inputs/BIO225_Lab_Records_F26.xlsx) · Excel workbook, 19 KB
- [BIO225\_Syllabus\_F26.docx](inputs/BIO225_Syllabus_F26.docx) · Word document, 40 KB
- [LMS\_Gradebook\_Export\_BIO225\_2026-12-17.csv](inputs/LMS_Gradebook_Export_BIO225_2026-12-17.csv) · CSV table, 6 KB
- [Lecture\_Attendance\_PollDesk\_F26.csv](inputs/Lecture_Attendance_PollDesk_F26.csv) · CSV table, 5 KB
- [Registrar\_Memo\_Final\_Grades\_F26.pdf](inputs/Registrar_Memo_Final_Grades_F26.pdf) · PDF, 4 KB
- [Roster\_CRN10847\_202710.xlsx](inputs/Roster_CRN10847_202710.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [202710\_10847\_grades.csv](output/202710_10847_grades.csv) · CSV table, 3 KB
- [BIO225\_F26\_Final\_Gradebook.xlsx](output/BIO225_F26_Final_Gradebook.xlsx) · Excel workbook, 88 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The BIO 225 final gradebook and the Registrar's upload file are ready for your sign-off. The workbook has all 62 students on the roster. The upload file has 59 rows, because the three withdrawals are left out as the memo requires. I recalculated every grade separately from the workbook's formulas, and the two agree.
>
> **Please confirm before you sign: Anthony Pellegrino.** The LMS has no final exam score for him, and the log has no excuse. I counted the final as zero, which gives an average of 55.27 and an F. He attended lecture on 12/10, so it is an F and not an FN. If he did sit the exam, 36 out of 150 would bring him to a D, so a missing score could change the grade.
>
> **Grades that are not the letter for the average**
>
> | Student | Average | Grade | Reason |
> |---|---|---|---|
> | Desrosiers | 25.64 (F) | FN | Last attended 10/29 |
> | Fofana | 33.03 (F) | FN | Last attended 11/16 |
> | Hurtado | 74.17 (C) | F | Two unexcused labs, plus two late arrivals that count as a third |
> | Nadeau | 64.28 (D) | F | Lab average is 52.07; the minimum is 60 |
> | Mbeki | 72.32 (C-) | I, default C- | Excused from the final; the default counts it as zero |
>
> - **Desrosiers's last date:** the lab sheet says "not seen since 10/21", but he has a score for Exam 2 on 10/29, so I used the later date.
> - **Grades decided by David's log:** Rinaldi (C-) and McGonagle (C) would each have failed on lab absences without it. Haddad's rescored practical moved her from B+ to A-.
> - **Withdrawn students and the auditor:** their attendance totals are in the gradebook, but I calculated no component scores or averages. The withdrawn students' scores up to their withdrawal dates are on the score sheets.
> - **Owen Farrell:** he is in PollDesk and on the L02 sheet, marked "dropped 9/17", but not on the roster. I left him out of both files.
>
> Please don't open the upload file in Excel and save it, because that strips the leading zeros from the student IDs. Also, don't sort individual sheets in the workbook, because the formulas match students by row.
>
> Files are in output/:
> - BIO225_F26_Final_Gradebook.xlsx
> - 202710_10847_grades.csv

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

- **Nothing**. I recalculated every student's attendance, averages and grade from the original records and log, and all matched. The special cases are explained correctly, and the upload file follows the Registrar's layout.
- **Nothing** (counts). I recalculated every student's attendance, averages, grade and last attendance date from the source records, and they matched. The log corrections are applied, unusual grades are explained, and the upload file follows the Registrar's layout.
- **Nothing**. I recalculated every student's attendance, scores, average and grade from the original records, and all matched. The upload file follows the Registrar's layout, formulas are live, and the unusual grades are clearly explained.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The gradebook and upload file are ready to sign off. Recalculating every attendance total, average, grade and last date from the source records matched throughout. Formulas are live, special cases are clearly explained, and the upload file follows the Registrar's layout.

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
| What it does best | Every log correction, lab rule and special grade is applied correctly, with live formulas and a plain reason given for each unusual grade. | Every log correction, syllabus rule and Registrar requirement is applied correctly, with live formulas that let the chair trace any grade. | Every grade, lab-rule failure, FN and Incomplete is right, with live formulas tracing each one back to marked log corrections. |
| What holds it back | The main sheet is very wide, and sorting any single sheet would break the row-by-row links between sheets. | Pellegrino's missing final, the one grade worth a question before sign-off, sits in a secondary table rather than being flagged up front. | The Gradebook sheet is 31 columns wide, and the missing final exam for Pellegrino is only noted in a table, not raised with the chair. |
| Why this grade | Grades, attendance and upload file match the records and rules, including easily missed cases such as late arrivals adding up to a lab failure. The chair can trace any grade and sign off without rework. | My recalculation of every course average matched, and the upload file agrees with the gradebook and memo. The tricky cases are right and clearly explained. Most experienced instructors would slip on at least one or document less. | The chair could sign this off as it stands. It applies every log correction and tricky rule correctly, explains each unusual grade, and the upload file follows the Registrar's layout. Most instructors would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every grade from the original records and all matched. The log's corrections are applied, the upload file follows the Registrar's layout, and the one uncertain student is clearly flagged for the chair at sign-off.
- **Nothing** (counts). I recalculated every student's attendance, averages and grade from the source records, and all matched. The upload file follows the Registrar's layout, the exceptions are explained, and the one missing exam score is clearly flagged for sign-off.
- **Nothing**. I recalculated every student's attendance, averages and grade from the source records, and all matched. The upload file follows the Registrar's layout, the special cases are explained, and the one missing exam score is clearly flagged for sign-off.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The gradebook and upload file are correct and ready to sign: every attendance total, average, grade and last-attended date matches the source records, rules and absence log. The one open question, a student's missing final exam score, is clearly flagged.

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
| What it does best | Every log correction, late registration, lab rule and special grade is applied correctly, with live formulas that trace each grade to its source records. | Every grade traces through live formulas to the attendance and scores, with each log correction applied, highlighted and commented on the cell. | Every log correction, syllabus rule and Registrar rule is applied correctly, with live formulas and an exceptions sheet giving a clear reason for each student. |
| What holds it back | Withdrawn students show dashes instead of component scores, and formulas match students by row, so sorting a single sheet would break them. | Sheets are linked by row position, so sorting any one sheet would break the grades, though the author warns of this. | Student rows are linked by position across sheets, so sorting one sheet would break the grades, though both the message and workbook warn of this. |
| Why this grade | Grades and upload file are right and ready to sign. It flags the one student whose missing exam score could change his grade, and documents every correction. Most instructors would miss a rule or explain less. | All 62 students are handled correctly, including the awkward cases most people would trip on. The upload file follows the Registrar's layout, and the one doubtful grade is raised clearly before sign-off. | Grades, attendance and the upload file follow the rules with no significant error found. It catches the easily missed cases, flags the one missing exam score for a decision, and lets the chair trace any grade. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 62 students independently from the roster, LMS, PollDesk, lab sheets and log: every attendance total, component score, lab average, course average, rounded grade and last attendance date matches the Gradebook
- Checked each absence log entry, all seven make-up labs and every correction: all are applied correctly and noted in cell comments
- Edge cases (Osei's late registration, Yilmaz's section change, Oct 20 left out for everyone, withdrawals counted to their withdrawal date, auditor, Farrell not on the roster): all handled per the syllabus and brief
- Lab rule, FN and I decisions (Hurtado, Nadeau, Desrosiers, Fofana, Mbeki, Pellegrino, Pacheco): grades, default grade and dates are correct under the syllabus and memo
- Recalculated the workbook in LibreOffice: about 2,800 formulas, no errors and no differences from the stored values; formulas are consistent down every column
- CSV against the memo: header, 59 rows, leading zeros, sort order, no W rows, dates only for F/FN/I, and grades matching the Gradebook are all correct
- Message claims (36 of 150 gives Pellegrino a D; Rinaldi and McGonagle would fail without the log; Haddad moves from B+ to A-): all confirmed
- Viewed the first Gradebook page and the Exceptions page: legible, with reasons that match the data

Inspector 2:

- Rebuilt all 62 students independently from the roster, PollDesk, the LMS export, the lab sheets and the log. Every lecture and lab attendance total in the Gradebook matches.
- Recomputed every component score, lab average, course average and letter with exact fractions. All 58 graded students match, including the quiz drops, final exam replacement, excused labs, make-ups and Osei's late registration.
- Applied every entry in the log (22 excused absences, 7 make-up labs, 10 corrections). All are reflected correctly, with matching source and used values.
- Tested the special grades: Desrosiers FN 10/29, Fofana FN 11/16, Hurtado F, Nadeau F, Mbeki I with default C-, Pacheco F, Pellegrino F 12/10, Whelan AU. All agree with the syllabus and the memo.
- Checked the upload CSV: file name, header, 59 rows, leading zeros, roster spelling and order, withdrawals left out, and dates only on F, FN and I. All correct, and it matches the workbook.
- Recalculated the workbook in LibreOffice: no errors and the same values. The formula pattern is consistent down every column, and the check cells hold.
- Checked the message's claims: a Pellegrino final of 36/150 gives a D and 35 does not; Haddad goes from B+ to A- with the rescored practical; Rinaldi and McGonagle would fail the lab rule without the log. All true.
- Read the Exceptions reasons, the log sheet, the rules and the notes against the inputs. All accurate.
- Viewed page images of the Gradebook, Exceptions, Lecture Attendance, Lab Attendance, Lab Scores and Notes sheets. They are legible, with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Roster and file size: the gradebook has 62 rows (58 RE, 3 WD, 1 AU). The upload file 202710\_10847\_grades.csv has 59 rows: no W rows (Amaral, Janssen, Lindqvist), no Owen Farrell (dropped 9/17) and no LMS test student. Whelan is AU. IDs are 8 digits with leading zeros.
   - The work **agrees**
2. Grade distribution over the 62 roster rows: A 5, A- 6, B+ 8, B 7, B- 7, C+ 7, C 6, C- 3, D+ 2, F 4, FN 2, I 1, AU 1, W 3.
   - The work **agrees**
3. F under the lab rules: Hurtado, average 74.17 (would be C), has 2 unmade absences plus 2 lates = 3 unexcused. Nadeau, average 64.27 (would be D), has a lab average of 52.1%, below 60%. Last attendance date for both is 12/15/2026 (final exam).
   - The work **agrees**
4. FN: Desrosiers, last date 10/29/2026 (sat Exam 2 after his last lecture 10/15 and last lab 10/21). Fofana, last date 11/16/2026 (Lab 9, after last lecture 11/10).
   - The work **agrees**
5. Incomplete: Mbeki, I with default grade C- (average 72.31 with the final exam as zero), last date 12/10/2026.
   - The work **agrees**
6. F on the average: Pacheco 58.67, last date 12/15/2026. Pellegrino 55.27, F and not FN because he attended through 12/10/2026; missed final counts as zero.
   - The work **agrees**
7. Log entries that decide a grade: Rinaldi passes with C- (71.61) because the late-approved excusal for Lab 10 leaves 2 unexcused absences, not 3. McGonagle passes with C (74.88) because the Lab 6 make-up leaves 2. Haddad is A- (89.90) with Practical 1 corrected from 38 to 42; B+ without it. Osei's 4 lectures, 2 labs and Quiz 1 before 9/18 are not counted. Yilmaz keeps Labs 1-2 from L01. Lecture 10/20 is not counted for anyone.
   - The work **agrees**
8. Course averages and grades by student, from the syllabus weights with two lowest quizzes dropped and the final replacing the lowest lecture exam where higher: Abate, Selam 87.26 B+; Adeyemi, Folake 88.86 B+; Arsenault, Megan 81.89 B-; Barros, Edson 74.73 C; Bhatt, Rohan 94.36 A; Bouchard, Elise 82.96 B; Cardoso, Luciana 74.47 C; Castellano, Gianna 81.47 B-; Cho, Minjae 88.58 B+; Chukwu, Adaeze 93.19 A; Cordeiro, Vanessa 74.01 C; Dang, Kimberly 91.62 A-; Delgado, Marisol 79.81 B-; Desrosiers, Marc 25.64 FN; Doherty, Liam 78.16 C+; Dorsey, Terrence 69.42 D+; Eliasson, Greta 92.39 A-; Espinal, Yudelka 80.98 B-; Feng, Weilin 91.66 A-; Ferreira, Beatriz 85.39 B; Fofana, Ibrahima 33.02 FN; Gauthier, Noah 68.89 D+; Geller, Naomi 91.36 A-; Gilchrist, Aidan 70.38 C-; Haddad, Layla 89.90 A-; Hashemi, Parisa 86.91 B+; Hurtado, Nicolas 74.17 F; Iverson, Kayla 76.46 C; Jean-Baptiste, Roselaure 78.13 C+; Kaczmarek, Julia 88.34 B+; Keane, Patrick 74.92 C; Kuznetsova, Darya 86.97 B+; Lam, Vivian 92.61 A; Lopes, Mateus 82.61 B; Mahoney, Caitlin 85.39 B; McGonagle, Sean 74.88 C; Nadeau, Christopher 64.27 F; Nguyen, Tuyet 86.95 B+; Noor, Hodan 82.92 B; O'Dowd, Fiona 80.82 B-; Okafor, Chidinma 91.62 A-; Osei, Kwabena 85.75 B; Pacheco, Rafael 58.67 F; Pellegrino, Anthony 55.27 F; Prakash, Anjali 96.87 A; Quigley, Shannon 79.17 C+; Rahman, Tasnim 93.66 A; Rezende, Thiago 77.33 C+; Rinaldi, Dominic 71.61 C-; Saint-Louis, Widline 79.03 C+; Sandoval, Cristina 78.00 C+; Teixeira, Bruno 72.42 C-; Toussaint, Fabiola 82.31 B-; Tran, Bao 87.37 B+; Vasquez, Andrea 80.88 B-; Yilmaz, Deniz 85.92 B; Zielinski, Mark 78.53 C+.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
