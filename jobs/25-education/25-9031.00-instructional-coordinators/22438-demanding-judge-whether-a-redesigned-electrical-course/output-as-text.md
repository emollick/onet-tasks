# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EL2\_analysis\_workbook.xlsx

[Open the file](output/EL2_analysis_workbook.xlsx) · Excel workbook, 379 KB

**Sheet: Read me**

| EL-2 results under the redesigned course: workbook behind the report |   |
|---|---|
| What this is | The analysis behind the report to the trustees' Education Committee for November 12, 2026. Start with sheet Report figures: it lists every figure in the report and the cell it comes from. |
| Keep in the office | This file holds apprentice numbers, answer keys and secure exam questions by number. Do not send it to the committee or to CircuitPath. |
| Colors | Blue text was typed from a source file or is a choice made here. Black text is a formula. Yellow cells are the results that matter most. |
| How the question was answered |   |
| 1. Who to compare | Weekday sections (main shop) moved to the redesigned course in 2025-26. Saturday sections (Bronx annex) stayed on the old course in both years, so they show what changed for reasons other than the course. |
| 2. Which questions to compare | The two finals differ. 23 bank numbers appear on both. One (EL-0527) was reworded, so it is left out. Five more appear word for word in the CircuitPath checkpoints, with answers, so they are left out. That leaves 17 clean questions. All unit and learning results rest on those 17. |
| 3. Wrong key | The key for Form D question 21 is wrong. It is a new question, so it does not touch the 17. Pass rates are shown as recorded, and again with the correct key. |
| 4. Equal starting point | Comparisons allow for the entry test, because more low-scoring apprentices left before the final in 2025-26. This is done with LINEST on the 16 weekday section averages (8 old, 8 new). |
| 5. Bench | An examiner who joined in September 2025 scores about 9 points higher than the second examiner on the same test. Bench comparisons use only the two examiners who scored in both years. Examiners are assigned by lot, so this is fair to both courses. |
| 6. January hours | Set from the unit results, then fitted to the limits in the course outlines: 72 hours in all, 32 bench hours in the main shop, 3 bench hours for the lockout sign-off, four licensed CircuitPath units. |
| Sheets |   |
| Report figures | Index of every figure in the report, with live values |
| Pass rates | Pass rates, sources of the extra marks, matching pass mark |
| Questions | Each question on both forms: type, key, percent right |
| Units | Change in each unit, with ranges |
| Section means | Averages for the 20 sections; feeds the ranges |
| Bench | Examiners, stations, double-scoring |
| Double-scored | The 60 tests with two scores |
| Withdrawals | Who left, why, and their entry scores |
| CircuitPath check | Their table rebuilt, then corrected for entry score; hours logged |
| Wrong key | Question 21 and the eight results that change |
| Published questions | The eight final questions found in CircuitPath |
| Hours | Old, redesigned and recommended hours, with checks |
| Data sheets | Data Apprentices, Data Form C, Data Form D, Data CP usage: the source records, joined by apprentice number |
| Checks made and limits |   |
| Records agree | All 344 answer sheets were rescored and match the roster. Roster, bench file, sections and usage export match on every apprentice number and section. Bench totals add up. |
| What was not in the files | August re-sit results, 2026-27 sections and results, CircuitPath prices. |
| Small numbers | Each unit rests on two or three questions. The Saturday groups are small (34 and 36). |
| People who left | Apprentices who withdrew have no final or bench scores. Allowing for entry score does not fully make up for that. If anything, it leaves the redesigned course looking slightly better than it was. |
| Likely range | The 95% range. It uses a t value with 13 degrees of freedom (16 sections, 3 estimated numbers). |
| Row order | Do not re-sort Section means or block F of CircuitPath check. The LINEST formulas depend on those blocks. |

**Sheet: Report figures**

| Every figure in the report, and where it comes from |   |   |   |   |
|---|---|---|---|---|
| The Value column is live. It reads the sheet named in the last column. Report sections are named as in the Word report. |   |   |   |   |
| No. | Where in the report | What it is | Value | Workbook sheet and cell |
| 1 | Summary and section 1 | First-sitting pass rate, all sections, 2024-25 | 0.5866 | Pass rates, cell B9 |
| 2 | Summary and section 1 | First-sitting pass rate, all sections, 2025-26 | 0.8424 | Pass rates, cell C9 |
| 3 | Figure 1 | Pass rate as recorded, weekday, 2024-25 (old course) | 0.6138 | Pass rates, cell D9 |
| 4 | Figure 1 | Pass rate as recorded, weekday, 2025-26 (redesign) | 0.8527 | Pass rates, cell E9 |
| 5 | Figure 1 | Pass rate as recorded, Saturday, 2024-25 (old course) | 0.4706 | Pass rates, cell F9 |
| 6 | Figure 1 | Pass rate as recorded, Saturday, 2025-26 (old course) | 0.8056 | Pass rates, cell G9 |
| 7 | Section 1 | Saturday average entry test, 2024-25 | 36.9412 | Pass rates, cell F12 |
| 8 | Section 1 | Saturday average entry test, 2025-26 | 40.5833 | Pass rates, cell G12 |
| 9 | Table 1 | Average marks, 17 repeated questions, weekday 2024-25 | 12.4828 | Pass rates, cell B19 |
| 10 | Table 1 | Average marks, 17 repeated questions, weekday 2025-26 | 12.4031 | Pass rates, cell C19 |
| 11 | Table 1 | Average marks, 17 repeated questions, weekday change | -0.0797 | Pass rates, cell D19 |
| 12 | Table 1 | Average marks, 17 repeated questions, Saturday 2024-25 | 11.6765 | Pass rates, cell E19 |
| 13 | Table 1 | Average marks, 17 repeated questions, Saturday 2025-26 | 12.1944 | Pass rates, cell F19 |
| 14 | Table 1 | Average marks, 17 repeated questions, Saturday change | 0.518 | Pass rates, cell G19 |
| 15 | Table 1 | Average marks, 5 repeated questions also in CircuitPath, weekday 2024-25 | 3.6828 | Pass rates, cell B20 |
| 16 | Table 1 | Average marks, 5 repeated questions also in CircuitPath, weekday 2025-26 | 4.3721 | Pass rates, cell C20 |
| 17 | Table 1 | Average marks, 5 repeated questions also in CircuitPath, weekday change | 0.6893 | Pass rates, cell D20 |
| 18 | Table 1 | Average marks, 5 repeated questions also in CircuitPath, Saturday 2024-25 | 3.7941 | Pass rates, cell E20 |
| 19 | Table 1 | Average marks, 5 repeated questions also in CircuitPath, Saturday 2025-26 | 3.4722 | Pass rates, cell F20 |
| 20 | Table 1 | Average marks, 5 repeated questions also in CircuitPath, Saturday change | -0.3219 | Pass rates, cell G20 |
| 21 | Table 1 | Average marks, 18 questions that changed, weekday 2024-25 | 12.6276 | Pass rates, cell B21 |
| 22 | Table 1 | Average marks, 18 questions that changed, weekday 2025-26 | 15.2868 | Pass rates, cell C21 |
| 23 | Table 1 | Average marks, 18 questions that changed, weekday change | 2.6592 | Pass rates, cell D21 |
| 24 | Table 1 | Average marks, 18 questions that changed, Saturday 2024-25 | 11.6765 | Pass rates, cell E21 |
| 25 | Table 1 | Average marks, 18 questions that changed, Saturday 2025-26 | 15.0556 | Pass rates, cell F21 |
| 26 | Table 1 | Average marks, 18 questions that changed, Saturday change | 3.3791 | Pass rates, cell G21 |
| 27 | Table 1 | Average marks, all 40 questions, weekday 2024-25 | 28.7931 | Pass rates, cell B22 |
| 28 | Table 1 | Average marks, all 40 questions, weekday 2025-26 | 32.062 | Pass rates, cell C22 |
| 29 | Table 1 | Average marks, all 40 questions, weekday change | 3.2689 | Pass rates, cell D22 |
| 30 | Table 1 | Average marks, all 40 questions, Saturday 2024-25 | 27.1471 | Pass rates, cell E22 |
| 31 | Table 1 | Average marks, all 40 questions, Saturday 2025-26 | 30.7222 | Pass rates, cell F22 |
| 32 | Table 1 | Average marks, all 40 questions, Saturday change | 3.5752 | Pass rates, cell G22 |
| 33 | Section 1 | Final exam questions that also appeared in CircuitPath | 8 | Published questions, cell B13 |
| 34 | Section 1 | Score on the 2025-26 form that matches 28 on the 2024-25 form | 32 | Pass rates, cell B40 |
| 35 | Section 1 | Weekday pass rate in 2025-26 at that matching score | 0.6279 | Pass rates, cell B43 |
| 36 | Section 1 | The same, if the matching score is one mark lower | 0.6899 | Pass rates, cell B42 |
| 37 | Section 1 | The same, if the matching score is one mark higher | 0.5581 | Pass rates, cell B44 |
| 38 | Section 2 | 17 repeated questions: weekday average, 2024-25 | 12.4828 | Units, cell C11 |
| 39 | Section 2 | 17 repeated questions: weekday average, 2025-26 | 12.4031 | Units, cell D11 |
| 40 | Section 2 | Likely range for the overall change, scaled to 40 marks: low | -2.5112 | Units, cell H12 |
| 41 | Section 2 | Likely range for the overall change, scaled to 40 marks: high | 1.3744 | Units, cell I12 |
| 42 | Section 2 | New bench examiner's average lead over the second examiner (points of 100) | 9.1667 | Bench, cell H25 |
| 43 | Section 2 | Double-scored tests behind that figure | 24 | Bench, cell B25 |
| 44 | Section 2 | Weekday bench pass rate as recorded, 2024-25 | 0.6828 | Bench, cell B8 |
| 45 | Section 2 | Weekday bench pass rate as recorded, 2025-26 | 0.7287 | Bench, cell C8 |
| 46 | Section 2 | Weekday bench pass rate, same two examiners, 2024-25 | 0.6828 | Bench, cell B40 |
| 47 | Section 2 | Weekday bench pass rate, same two examiners, 2025-26 | 0.5882 | Bench, cell C40 |
| 48 | Figure 2 and Table 3 | Station 1, same two examiners, old course | 15.4207 | Bench, cell B32 |
| 49 | Figure 2 and Table 3 | Station 1, same two examiners, redesign | 15.4853 | Bench, cell C32 |
| 50 | Figure 2 and Table 3 | Station 2, same two examiners, old course | 14.8483 | Bench, cell B33 |
| 51 | Figure 2 and Table 3 | Station 2, same two examiners, redesign | 14.0588 | Bench, cell C33 |
| 52 | Figure 2 and Table 3 | Station 3, same two examiners, old course | 14.5241 | Bench, cell B34 |
| 53 | Figure 2 and Table 3 | Station 3, same two examiners, redesign | 15.3088 | Bench, cell C34 |
| 54 | Figure 2 and Table 3 | Station 4, same two examiners, old course | 14.7172 | Bench, cell B35 |
| 55 | Figure 2 and Table 3 | Station 4, same two examiners, redesign | 14.8235 | Bench, cell C35 |
| 56 | Figure 2 and Table 3 | Station 5, same two examiners, old course | 14.0069 | Bench, cell B36 |
| 57 | Figure 2 and Table 3 | Station 5, same two examiners, redesign | 11.4265 | Bench, cell C36 |

… (183 more rows in the original file)

**Sheet: Pass rates**

| Written final: pass rates, where the extra marks came from, and an equal pass mark |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts first sittings only. Blue = typed from a source file. Black = formula. |   |   |   |   |   |   |
| A. Pass rates as recorded (pass = 28) |   |   |   |   |   |   |
|   | All 2024-25 | All 2025-26 | Weekday 2024-25 (old course) | Weekday 2025-26 (redesign) | Saturday 2024-25 (old course) | Saturday 2025-26 (old course) |
| Enrolled at first session | 192 | 195 | 155 | 158 | 37 | 37 |
| Sat the final | 179 | 165 | 145 | 129 | 34 | 36 |
| Passed, as recorded | 105 | 139 | 89 | 110 | 16 | 29 |
| Pass rate, as recorded | 0.5866 | 0.8424 | 0.6138 | 0.8527 | 0.4706 | 0.8056 |
| Passed, with the correct key for question 21 | 105 | 143 | 89 | 115 | 16 | 28 |
| Pass rate, correct key | 0.5866 | 0.8667 | 0.6138 | 0.8915 | 0.4706 | 0.7778 |
| Average entry test, those who sat the final | 38.6648 | 39.8303 | 39.069 | 39.6202 | 36.9412 | 40.5833 |
| Average sessions attended, those who sat the final | 21.5698 | 21.7515 | 21.6138 | 21.7287 | 21.3824 | 21.8333 |
| Roster scores that differ from the rescored answers (should be 0) | 0 | 0 |   |   |   |   |
| B. Where the extra marks came from (average marks out of 40, as scored) |   |   |   |   |   |   |
| Type of question | Weekday 2024-25 | Weekday 2025-26 | Weekday change | Saturday 2024-25 | Saturday 2025-26 | Saturday change |
| 17 repeated questions, not published | 12.4828 | 12.4031 | -0.0797 | 11.6765 | 12.1944 | 0.518 |
| 5 repeated questions published in CircuitPath | 3.6828 | 4.3721 | 0.6893 | 3.7941 | 3.4722 | -0.3219 |
| 18 questions that differ between the forms | 12.6276 | 15.2868 | 2.6592 | 11.6765 | 15.0556 | 3.3791 |
| All 40 | 28.7931 | 32.062 | 3.2689 | 27.1471 | 30.7222 | 3.5752 |
| The 18 include the reworded EL-0527, three new questions published in CircuitPath, and question 21 as keyed on file. |   |   |   |   |   |   |
| C. The same, as percent right (correct key for question 21) |   |   |   |   |   |   |
| Type of question | Weekday 2024-25 | Weekday 2025-26 | Weekday change (points) | Saturday 2024-25 | Saturday 2025-26 | Saturday change (points) |
| 17 repeated questions, not published | 0.7343 | 0.7296 | -0.4686 | 0.6869 | 0.7173 | 3.0469 |
| 5 repeated questions published in CircuitPath | 0.7366 | 0.8744 | 13.7867 | 0.7588 | 0.6944 | -6.4379 |
| 18 questions that differ between the forms | 0.7015 | 0.8885 | 18.6926 | 0.6487 | 0.858 | 20.9332 |
| D. What score on Form D matches 28 on Form C? |   |   |   |   |   |   |
| Step 1 finds the clean-17 score that goes with 28 on Form C. Step 2 finds the Form D score that goes with that clean-17 score. Both use averages and spreads (linear equating through the 17 clean questions). Weekday sections. |   |   |   |   |   |   |
|   | Average | Spread (standard deviation) | Number |   |   |   |
| Form C total, 2024-25 | 28.7931 | 7.7504 | 145 |   |   |   |
| Clean 17, 2024-25 | 12.4828 | 3.4703 | 145 |   |   |   |
| Clean 17, 2025-26 | 12.4031 | 3.0581 | 129 |   |   |   |
| Form D total, 2025-26, correct key | 32.7674 | 4.8934 | 129 |   |   |   |
| Clean-17 score that matches 28 on Form C | 12.1276 |   |   |   |   |   |
| Form D score that matches it | 32.3267 |   |   |   |   |   |
| Rounded to a whole mark | 32 |   |   |   |   |   |
| Form D pass mark (correct key) | Weekday 2025-26 pass rate | Saturday 2025-26 pass rate |   |   |   |   |
| 31 | 0.6899 | 0.6667 |   |   |   |   |
| 32 | 0.6279 | 0.5556 |   |   |   |   |
| 33 | 0.5581 | 0.4722 |   |   |   |   |
| Compare with the 2024-25 pass rates in part A. This is an estimate, good to about one mark either way. |   |   |   |   |   |   |

**Sheet: Questions**

| Question by question: what was repeated, what was published, and how each group did |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| "Clean" = same bank number, same revision and same text on both forms, and not in the CircuitPath checkpoint questions. |   |   |   |   |   |   |   |   |   |   |   |   |
| Percent right uses the correct answer for EL-0441 (see sheet Wrong key). |   |   |   |   |   |   |   |   |   |   |   |   |
| The 23 bank numbers on both forms |   |   |   |   |   |   |   |   |   |   |   |   |
| Bank no. | Rev. C | Rev. D | Form C question | Form D question | Unit | Type | Weekday 2024-25 | Weekday 2025-26 | Saturday 2024-25 | Saturday 2025-26 | Weekday change (points) | Saturday change (points) |
| EL-0104 | 0 | 0 | 3 | 4 | 1 | Repeated, clean | 0.7862 | 0.7054 | 0.8235 | 0.7222 | -8.0781 | -10.1307 |
| EL-0111 | 2 | 2 | 6 | 2 | 1 | Repeated, clean | 0.7862 | 0.8062 | 0.7353 | 0.75 | 1.9995 | 1.4706 |
| EL-0119 | 1 | 1 | 5 | 6 | 1 | Repeated, clean | 0.8 | 0.8372 | 0.8235 | 0.8056 | 3.7209 | -1.7974 |
| EL-0203 | 1 | 1 | 12 | 12 | 2 | Repeated, clean | 0.7862 | 0.8992 | 0.8235 | 0.8889 | 11.3018 | 6.5359 |
| EL-0209 | 0 | 0 | 8 | 10 | 2 | Repeated, clean | 0.5448 | 0.7519 | 0.5588 | 0.4444 | 20.711 | -11.4379 |
| EL-0214 | 0 | 0 | 10 | 9 | 2 | Repeated, clean | 0.8207 | 0.8217 | 0.7059 | 0.7778 | 0.1016 | 7.1895 |
| EL-0302 | 0 | 0 | 16 | 14 | 3 | Repeated, clean | 0.6828 | 0.6899 | 0.5588 | 0.5556 | 0.7164 | -0.3268 |
| EL-0307 | 1 | 1 | 15 | 15 | 3 | Repeated, clean | 0.7448 | 0.7752 | 0.7941 | 0.6944 | 3.0366 | -9.9673 |
| EL-0403 | 2 | 2 | 27 | 25 | 4 | Repeated, clean | 0.7241 | 0.845 | 0.4706 | 0.6944 | 12.0823 | 22.3856 |
| EL-0408 | 1 | 1 | 25 | 24 | 4 | Repeated, clean | 0.7517 | 0.814 | 0.7647 | 0.7222 | 6.2229 | -4.2484 |
| EL-0415 | 0 | 0 | 23 | 26 | 4 | Repeated, clean | 0.6621 | 0.7287 | 0.5882 | 0.6389 | 6.6613 | 5.0654 |
| EL-0504 | 1 | 1 | 29 | 28 | 5 | Repeated, clean | 0.7724 | 0.6822 | 0.7941 | 0.8056 | -9.0243 | 1.1438 |
| EL-0510 | 0 | 0 | 30 | 34 | 5 | Repeated, clean | 0.7103 | 0.6202 | 0.7941 | 0.8611 | -9.019 | 6.6993 |
| EL-0516 | 0 | 0 | 34 | 29 | 5 | Repeated, clean | 0.8414 | 0.7054 | 0.7353 | 0.7778 | -13.5953 | 4.2484 |
| EL-0602 | 0 | 0 | 40 | 39 | 6 | Repeated, clean | 0.7379 | 0.6202 | 0.5294 | 0.6667 | -11.7776 | 13.7255 |
| EL-0607 | 0 | 0 | 37 | 37 | 6 | Repeated, clean | 0.6897 | 0.5814 | 0.6471 | 0.7222 | -10.826 | 7.5163 |
| EL-0613 | 0 | 0 | 38 | 36 | 6 | Repeated, clean | 0.6414 | 0.5194 | 0.5294 | 0.6667 | -12.1999 | 13.7255 |
| EL-0218 | 0 | 0 | 7 | 13 | 2 | Repeated, published in CircuitPath | 0.6621 | 0.8837 | 0.7647 | 0.6389 | 22.1652 | -12.5817 |
| EL-0312 | 1 | 1 | 19 | 17 | 3 | Repeated, published in CircuitPath | 0.7862 | 0.845 | 0.7647 | 0.75 | 5.8754 | -1.4706 |
| EL-0419 | 1 | 1 | 21 | 27 | 4 | Repeated, published in CircuitPath | 0.7724 | 0.969 | 0.7353 | 0.7222 | 19.6578 | -1.3072 |
| EL-0521 | 1 | 1 | 33 | 30 | 5 | Repeated, published in CircuitPath | 0.7586 | 0.876 | 0.7353 | 0.7222 | 11.7348 | -1.3072 |
| EL-0618 | 0 | 0 | 35 | 40 | 6 | Repeated, published in CircuitPath | 0.7034 | 0.7984 | 0.7941 | 0.6389 | 9.5001 | -15.5229 |
| EL-0527 | 1 | 2 | 32 | 31 | 5 | Reworded | 0.6552 | 0.6822 | 0.5294 | 0.8333 | 2.6998 | 30.3922 |
| Form C: the 40 questions |   |   |   |   |   |   |   |   |   |   |   |   |
| Bank no. | Rev. | Question | Unit | Obj. | Key on file | Type | Weekday % right | Saturday % right | Correct answer | Clean = 1 | Published repeat = 1 | Other = 1 |
| EL-0127 | 1 | 1 | 1 | 1.2 | D | Dropped after 2024-25 | 0.7379 | 0.7059 | D | 0 | 0 | 1 |
| EL-0131 | 0 | 2 | 1 | 1.3 | C | Dropped after 2024-25 | 0.7103 | 0.6765 | C | 0 | 0 | 1 |
| EL-0104 | 0 | 3 | 1 | 1.1 | A | Repeated, clean | 0.7862 | 0.8235 | A | 1 | 0 | 0 |
| EL-0122 | 1 | 4 | 1 | 1.2 | A | Dropped after 2024-25 | 0.6828 | 0.6471 | A | 0 | 0 | 1 |
| EL-0119 | 1 | 5 | 1 | 1.1 | A | Repeated, clean | 0.8 | 0.8235 | A | 1 | 0 | 0 |
| EL-0111 | 2 | 6 | 1 | 1.3 | C | Repeated, clean | 0.7862 | 0.7353 | C | 1 | 0 | 0 |
| EL-0218 | 0 | 7 | 2 | 2.2 | B | Repeated, published in CircuitPath | 0.6621 | 0.7647 | B | 0 | 1 | 0 |
| EL-0209 | 0 | 8 | 2 | 2.3 | C | Repeated, clean | 0.5448 | 0.5588 | C | 1 | 0 | 0 |
| EL-0230 | 2 | 9 | 2 | 2.3 | B | Dropped after 2024-25 | 0.7034 | 0.7353 | B | 0 | 0 | 1 |
| EL-0214 | 0 | 10 | 2 | 2.3 | C | Repeated, clean | 0.8207 | 0.7059 | C | 1 | 0 | 0 |
| EL-0221 | 0 | 11 | 2 | 2.2 | C | Dropped after 2024-25 | 0.6414 | 0.4412 | C | 0 | 0 | 1 |
| EL-0203 | 1 | 12 | 2 | 2.1 | A | Repeated, clean | 0.7862 | 0.8235 | A | 1 | 0 | 0 |
| EL-0226 | 2 | 13 | 2 | 2.3 | A | Dropped after 2024-25 | 0.6828 | 0.7059 | A | 0 | 0 | 1 |
| EL-0320 | 2 | 14 | 3 | 3.3 | C | Dropped after 2024-25 | 0.6483 | 0.5588 | C | 0 | 0 | 1 |
| EL-0307 | 1 | 15 | 3 | 3.3 | C | Repeated, clean | 0.7448 | 0.7941 | C | 1 | 0 | 0 |
| EL-0302 | 0 | 16 | 3 | 3.2 | A | Repeated, clean | 0.6828 | 0.5588 | A | 1 | 0 | 0 |
| EL-0316 | 1 | 17 | 3 | 3.2 | C | Dropped after 2024-25 | 0.7172 | 0.7353 | C | 0 | 0 | 1 |
| EL-0325 | 0 | 18 | 3 | 3.3 | A | Dropped after 2024-25 | 0.7172 | 0.5 | A | 0 | 0 | 1 |
| EL-0312 | 1 | 19 | 3 | 3.1 | B | Repeated, published in CircuitPath | 0.7862 | 0.7647 | B | 0 | 1 | 0 |
| EL-0431 | 1 | 20 | 4 | 4.2 | D | Dropped after 2024-25 | 0.7724 | 0.6471 | D | 0 | 0 | 1 |
| EL-0419 | 1 | 21 | 4 | 4.1 | C | Repeated, published in CircuitPath | 0.7724 | 0.7353 | C | 0 | 1 | 0 |
| EL-0422 | 0 | 22 | 4 | 4.1 | B | Dropped after 2024-25 | 0.7379 | 0.6765 | B | 0 | 0 | 1 |
| EL-0415 | 0 | 23 | 4 | 4.2 | C | Repeated, clean | 0.6621 | 0.5882 | C | 1 | 0 | 0 |
| EL-0427 | 2 | 24 | 4 | 4.1 | B | Dropped after 2024-25 | 0.6621 | 0.6765 | B | 0 | 0 | 1 |
| EL-0408 | 1 | 25 | 4 | 4.2 | A | Repeated, clean | 0.7517 | 0.7647 | A | 1 | 0 | 0 |
| EL-0436 | 0 | 26 | 4 | 4.3 | B | Dropped after 2024-25 | 0.7379 | 0.7059 | B | 0 | 0 | 1 |
| EL-0403 | 2 | 27 | 4 | 4.1 | A | Repeated, clean | 0.7241 | 0.4706 | A | 1 | 0 | 0 |
| EL-0536 | 0 | 28 | 5 | 5.3 | A | Dropped after 2024-25 | 0.7034 | 0.6471 | A | 0 | 0 | 1 |
| EL-0504 | 1 | 29 | 5 | 5.1 | D | Repeated, clean | 0.7724 | 0.7941 | D | 1 | 0 | 0 |
| EL-0510 | 0 | 30 | 5 | 5.1 | A | Repeated, clean | 0.7103 | 0.7941 | A | 1 | 0 | 0 |

… (54 more rows in the original file)

**Sheet: Units**

| Results by unit on the 17 clean repeated questions |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Percent right, apprentices who sat the final. The range allows for entry score and treats each section as one result (8 old, 8 new), because apprentices in a section share an instructor and a class. |   |   |   |   |   |   |   |   |   |   |
| Unit | Clean questions | Weekday 2024-25 (old) | Weekday 2025-26 (redesign) | Weekday change (points) | Change allowing for entry score | Standard error | Range: low | Range: high | Saturday 2024-25 (old) | Saturday 2025-26 (old) |
| 1. Electrical safety and meters | 3 | 0.7908 | 0.7829 | -0.7859 | -1.4902 | 4.0045 | -10.1413 | 7.1609 | 0.7941 | 0.7593 |
| 2. Ohm's law and circuits | 3 | 0.7172 | 0.8243 | 10.7048 | 10.2836 | 2.8817 | 4.0581 | 16.509 | 0.6961 | 0.7037 |
| 3. Power supplies and transformers | 2 | 0.7138 | 0.7326 | 1.8765 | 0.9177 | 3.4601 | -6.5573 | 8.3928 | 0.6765 | 0.625 |
| 4. Motors and capacitors | 3 | 0.7126 | 0.7959 | 8.3222 | 6.7038 | 2.6971 | 0.877 | 12.5306 | 0.6078 | 0.6852 |
| 5. Controls and wiring diagrams | 3 | 0.7747 | 0.6693 | -10.5462 | -11.8033 | 3.6635 | -19.7178 | -3.8887 | 0.7745 | 0.8148 |
| 6. Troubleshooting sequence | 3 | 0.6897 | 0.5736 | -11.6012 | -12.3585 | 3.8377 | -20.6493 | -4.0677 | 0.5686 | 0.6852 |
| All 17 clean questions (marks of 17) | 17 | 12.4828 | 12.4031 | -0.0797 | -0.2416 | 0.3822 | -1.0673 | 0.5841 | 11.6765 | 12.1944 |
| The same, scaled to 40 marks |   |   |   | -0.1874 | -0.5684 |   | -2.5112 | 1.3744 |   |   |
| How to read the range: if the true effect were outside it, results like ours would be unusual (less than 1 chance in 20). A range that crosses zero means we cannot say better or worse. |   |   |   |   |   |   |   |   |   |   |
| Six units were tested at once. Units 2, 5 and 6 hold up under a stricter test that allows for this. Unit 4 does not quite, so the report calls it "probably better". |   |   |   |   |   |   |   |   |   |   |
| For contrast: all questions on each form, no adjustment (weekday) |   |   |   |   |   |   |   |   |   |   |
| Unit | Form C, 2024-25 | Form D, 2025-26 | Change (points) |   |   |   |   |   |   |   |
| 1. Electrical safety and meters | 0.7506 | 0.845 | 9.4387 |   |   |   |   |   |   |   |
| 2. Ohm's law and circuits | 0.6916 | 0.876 | 18.4343 |   |   |   |   |   |   |   |
| 3. Power supplies and transformers | 0.7161 | 0.8359 | 11.9825 |   |   |   |   |   |   |   |
| 4. Motors and capacitors | 0.7276 | 0.8702 | 14.2569 |   |   |   |   |   |   |   |
| 5. Controls and wiring diagrams | 0.7409 | 0.7597 | 1.8803 |   |   |   |   |   |   |   |
| 6. Troubleshooting sequence | 0.6908 | 0.7119 | 2.1082 |   |   |   |   |   |   |   |
| On the full forms every unit looks better. That is the easier form at work, not the course. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Section means**

| Averages for each section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Weekday sections come first because the ranges on sheets Units and Bench are worked out from those 16 rows. Keep the row order. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bench columns marked 2X use only the two examiners who scored in both years. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Year | Group | Instructor | New course = 1 | Average entry test | Sat final | Clean 17 (of 17) | Unit 1 | Unit 2 | Unit 3 | Unit 4 | Unit 5 | Unit 6 | Published 5 | 2X tests |
| EL2-F24-A | 2024-25 | Weekday | Brandon Hansen | 0 | 42.3125 | 16 | 13.3125 | 0.8125 | 0.75 | 0.7812 | 0.8125 | 0.8333 | 0.7083 | 4.125 | 16 |
| EL2-F24-B | 2024-25 | Weekday | Victoria Wallace | 0 | 38.4211 | 19 | 12 | 0.807 | 0.6316 | 0.6842 | 0.6491 | 0.8246 | 0.6316 | 3.3158 | 19 |
| EL2-F24-C | 2024-25 | Weekday | Folake Williamson | 0 | 37.5882 | 17 | 12.2353 | 0.7451 | 0.7059 | 0.7059 | 0.6863 | 0.7451 | 0.7255 | 3.7059 | 17 |
| EL2-F24-D | 2024-25 | Weekday | Brandon Hansen | 0 | 37.8421 | 19 | 12.5789 | 0.7719 | 0.807 | 0.7368 | 0.7895 | 0.7368 | 0.5965 | 3.4737 | 19 |
| EL2-S25-A | 2024-25 | Weekday | Victoria Wallace | 0 | 37.1176 | 17 | 12.1176 | 0.8431 | 0.7647 | 0.6765 | 0.6471 | 0.6863 | 0.6471 | 3.3529 | 17 |
| EL2-S25-B | 2024-25 | Weekday | Folake Williamson | 0 | 40.8947 | 19 | 12.2105 | 0.7018 | 0.7018 | 0.6842 | 0.7018 | 0.8246 | 0.6842 | 3.8421 | 19 |
| EL2-S25-C | 2024-25 | Weekday | Brandon Hansen | 0 | 39.75 | 20 | 13.15 | 0.8833 | 0.7 | 0.75 | 0.7333 | 0.75 | 0.8167 | 3.9 | 20 |
| EL2-S25-D | 2024-25 | Weekday | Victoria Wallace | 0 | 38.7222 | 18 | 12.2778 | 0.7593 | 0.6852 | 0.6944 | 0.6852 | 0.7963 | 0.7037 | 3.7778 | 18 |
| EL2-F25-A | 2025-26 | Weekday | Brandon Hansen | 1 | 41.6667 | 18 | 14.7222 | 0.9815 | 0.9074 | 0.8333 | 0.9444 | 0.7963 | 0.7222 | 4.5 | 10 |
| EL2-F25-B | 2025-26 | Weekday | Victoria Wallace | 1 | 40.8333 | 12 | 13.25 | 0.8056 | 0.8333 | 0.875 | 0.8056 | 0.7778 | 0.6111 | 4.5833 | 6 |
| EL2-F25-C | 2025-26 | Weekday | Folake Williamson | 1 | 40.1111 | 18 | 11.6667 | 0.7407 | 0.8148 | 0.6944 | 0.7593 | 0.6296 | 0.4815 | 4.5 | 10 |
| EL2-F25-D | 2025-26 | Weekday | Brandon Hansen | 1 | 39.4 | 15 | 13.0667 | 0.7778 | 0.8889 | 0.7667 | 0.8222 | 0.7556 | 0.6 | 4.5333 | 8 |
| EL2-S26-A | 2025-26 | Weekday | Victoria Wallace | 1 | 38.8824 | 17 | 11.4118 | 0.8235 | 0.8235 | 0.7059 | 0.7059 | 0.4902 | 0.4902 | 4.2353 | 9 |
| EL2-S26-B | 2025-26 | Weekday | Folake Williamson | 1 | 38.8125 | 16 | 12.375 | 0.7292 | 0.8333 | 0.8125 | 0.7917 | 0.5625 | 0.6667 | 4.5625 | 8 |
| EL2-S26-C | 2025-26 | Weekday | Brandon Hansen | 1 | 36.75 | 16 | 11.1875 | 0.7292 | 0.75 | 0.5625 | 0.7083 | 0.6458 | 0.5208 | 4.125 | 8 |
| EL2-S26-D | 2025-26 | Weekday | Victoria Wallace | 1 | 40.4706 | 17 | 11.7059 | 0.6667 | 0.7451 | 0.6471 | 0.8235 | 0.7255 | 0.5098 | 4 | 9 |
| EL2-F24-E | 2024-25 | Saturday | Steven Simpson | 0 | 35.5294 | 17 | 10.9412 | 0.8235 | 0.6471 | 0.6176 | 0.549 | 0.7647 | 0.451 | 3.8824 | 17 |
| EL2-S25-E | 2024-25 | Saturday | Steven Simpson | 0 | 38.3529 | 17 | 12.4118 | 0.7647 | 0.7451 | 0.7353 | 0.6667 | 0.7843 | 0.6863 | 3.7059 | 17 |
| EL2-F25-E | 2025-26 | Saturday | Steven Simpson | 0 | 41.8235 | 17 | 12.3529 | 0.8039 | 0.7255 | 0.5882 | 0.7059 | 0.8235 | 0.6667 | 3.6471 | 11 |
| EL2-S26-E | 2025-26 | Saturday | Steven Simpson | 0 | 39.4737 | 19 | 12.0526 | 0.7193 | 0.6842 | 0.6579 | 0.6667 | 0.807 | 0.7018 | 3.3158 | 12 |

… (more columns in the original file)

**Sheet: Bench**

| Bench practical: by station, by examiner, and against the second examiner |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Records give station scores out of 20 and a total out of 100. Pass = 70. |   |   |   |   |   |   |   |   |   |
| A. Pass rates as recorded, all examiners |   |   |   |   |   |   |   |   |   |
|   | Weekday 2024-25 | Weekday 2025-26 | Saturday 2024-25 | Saturday 2025-26 |   |   |   |   |   |
| Tested | 145 | 129 | 34 | 36 |   |   |   |   |   |
| Passed | 99 | 94 | 21 | 32 |   |   |   |   |   |
| Pass rate, as recorded | 0.6828 | 0.7287 | 0.6176 | 0.8889 |   |   |   |   |   |
| B. By examiner, all sections |   |   |   |   |   |   |   |   |   |
| Examiner and year | Tests | Average total | Passed | Pass rate | Average entry test |   |   |   |   |
| Logan George, 2024-25 | 86 | 72.4884 | 60 | 0.6977 | 38.0349 |   |   |   |   |
| Chidi Romero, 2024-25 | 93 | 73.8602 | 60 | 0.6452 | 39.2473 |   |   |   |   |
| Logan George, 2025-26 | 44 | 71.75 | 26 | 0.5909 | 39.9091 |   |   |   |   |
| Chidi Romero, 2025-26 | 47 | 73.1489 | 33 | 0.7021 | 40.8511 |   |   |   |   |
| Jack Lewis, 2025-26 | 74 | 79.7162 | 67 | 0.9054 | 39.1351 |   |   |   |   |
| Apprentices are assigned to examiners by lot within each section, so the groups should be alike. |   |   |   |   |   |   |   |   |   |
| C. First examiner minus second examiner on the same test |   |   |   |   |   |   |   |   |   |
| First examiner and year | Tests | St 1 | St 2 | St 3 | St 4 | St 5 | Total |   |   |
| Logan George, 2024-25 | 6 | 0.5 | -0.3333 | -0.1667 | 0.1667 | -0.1667 | 0 |   |   |
| Chidi Romero, 2024-25 | 16 | -0.125 | -0.1875 | 0 | 0.0625 | -0.3125 | -0.5625 |   |   |
| Logan George, 2025-26 | 8 | 0.25 | -0.75 | 0 | 0.5 | 0.125 | 0.125 |   |   |
| Chidi Romero, 2025-26 | 6 | 0 | 1.1667 | 0.5 | -0.3333 | 0.1667 | 1.5 |   |   |
| Jack Lewis, 2025-26 | 24 | 0.875 | 1.7917 | 1.8333 | 1.4167 | 3.25 | 9.1667 |   |   |
| Lewis passes that the second examiner scored below 70 | 8 |   |   |   |   |   |   |   |   |
| Lewis passes among the double-scored tests | 23 |   |   |   |   |   |   |   |   |
| Lewis passes, all tests, that fall below 70 if his average lead is taken off | 30 |   |   |   |   |   |   |   |   |
| D. By station, using only the two examiners who scored in both years |   |   |   |   |   |   |   |   |   |
| Station | Weekday 2024-25 (old) | Weekday 2025-26 (redesign) | Weekday change | Change allowing for entry score | Standard error | Range: low | Range: high | Saturday 2024-25 (old) | Saturday 2025-26 (old) |
| 1. Meter use and lockout (Unit 1) | 15.4207 | 15.4853 | 0.0646 | 0.0129 | 0.2229 | -0.4687 | 0.4945 | 15.0588 | 16 |
| 2. Build a 24 V control circuit (Units 2, 5) | 14.8483 | 14.0588 | -0.7895 | -0.8941 | 0.3257 | -1.5978 | -0.1903 | 14.7941 | 15.2174 |
| 3. Motor and capacitor checks (Unit 4) | 14.5241 | 15.3088 | 0.7847 | 0.7096 | 0.2464 | 0.1773 | 1.242 | 13.7353 | 15.4348 |
| 4. Transformer, relay, contactor tests (Units 3, 5) | 14.7172 | 14.8235 | 0.1063 | -0.066 | 0.2006 | -0.4994 | 0.3673 | 14.7059 | 15.087 |
| 5. Find the fault (Unit 6) | 14.0069 | 11.4265 | -2.5804 | -2.6432 | 0.315 | -3.3236 | -1.9628 | 13.5588 | 14.7826 |
| Total (100) | 73.5172 | 71.1029 | -2.4143 | -2.8808 | 0.8665 | -4.7527 | -1.0088 | 71.8529 | 76.5217 |
| Tests | 145 | 68 |   |   |   |   |   | 34 | 23 |
| Passed | 99 | 40 |   |   |   |   |   | 21 | 19 |
| Pass rate, two long-serving examiners only | 0.6828 | 0.5882 |   |   |   |   |   | 0.6176 | 0.8261 |
| E. Cross-check: all examiners, with Lewis's average lead taken off his totals |   |   |   |   |   |   |   |   |   |
|   | Weekday 2024-25 | Weekday 2025-26 | Saturday 2024-25 | Saturday 2025-26 |   |   |   |   |   |
| Pass rate | 0.6828 | 0.5271 | 0.6176 | 0.7778 |   |   |   |   |   |
| Both methods show the weekday bench pass rate going down, not up. |   |   |   |   |   |   |   |   |   |
| F. Station 5 by section, same two examiners |   |   |   |   |   |   |   |   |   |
| Highest section average, redesigned weekday sections | 13 |   |   |   |   |   |   |   |   |
| Lowest section average, old-course sections (weekday both terms, Saturday both years) | 13.1176 |   |   |   |   |   |   |   |   |
| Every redesigned section averaged below every old-course section if the first number is lower. |   |   |   |   |   |   |   |   |   |

**Sheet: Double-scored**

| Tests scored by two examiners |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The first examiner's score is the score of record (TR-04, section 3). Difference = first minus second. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Apprentice no. | Year | First examiner | Second examiner | 1st St 1 | 1st St 2 | 1st St 3 | 1st St 4 | 1st St 5 | 1st total | 2nd St 1 | 2nd St 2 | 2nd St 3 | 2nd St 4 | 2nd St 5 | 2nd total |
| 24-0126 | 2024-25 | Chidi Romero | Logan George | 17 | 18 | 12 | 14 | 16 | 77 | 16 | 18 | 12 | 12 | 16 | 74 |
| 24-0156 | 2024-25 | Chidi Romero | Logan George | 17 | 18 | 16 | 19 | 18 | 88 | 17 | 18 | 16 | 20 | 17 | 88 |
| 24-0177 | 2024-25 | Chidi Romero | Logan George | 15 | 16 | 16 | 14 | 13 | 74 | 14 | 16 | 17 | 14 | 14 | 75 |
| 24-0181 | 2024-25 | Chidi Romero | Logan George | 15 | 17 | 17 | 17 | 16 | 82 | 15 | 17 | 16 | 16 | 17 | 81 |
| 24-0201 | 2024-25 | Chidi Romero | Logan George | 17 | 17 | 13 | 14 | 16 | 77 | 18 | 17 | 13 | 16 | 17 | 81 |
| 24-0215 | 2024-25 | Chidi Romero | Logan George | 20 | 14 | 17 | 16 | 14 | 81 | 19 | 14 | 18 | 17 | 15 | 83 |
| 24-0217 | 2024-25 | Chidi Romero | Logan George | 18 | 17 | 14 | 17 | 17 | 83 | 18 | 17 | 14 | 17 | 17 | 83 |
| 24-0242 | 2024-25 | Chidi Romero | Logan George | 11 | 13 | 14 | 11 | 11 | 60 | 12 | 13 | 15 | 11 | 9 | 60 |
| 24-0249 | 2024-25 | Chidi Romero | Logan George | 15 | 13 | 11 | 11 | 12 | 62 | 14 | 13 | 11 | 8 | 13 | 59 |
| 24-0254 | 2024-25 | Chidi Romero | Logan George | 16 | 18 | 14 | 16 | 16 | 80 | 16 | 18 | 14 | 15 | 16 | 79 |
| 24-0259 | 2024-25 | Chidi Romero | Logan George | 17 | 17 | 17 | 19 | 15 | 85 | 18 | 18 | 17 | 19 | 16 | 88 |
| 24-0264 | 2024-25 | Chidi Romero | Logan George | 13 | 14 | 10 | 14 | 10 | 61 | 13 | 15 | 9 | 14 | 11 | 62 |
| 24-0266 | 2024-25 | Chidi Romero | Logan George | 17 | 16 | 18 | 19 | 16 | 86 | 19 | 16 | 18 | 20 | 15 | 88 |
| 24-0267 | 2024-25 | Chidi Romero | Logan George | 15 | 17 | 16 | 15 | 19 | 82 | 17 | 17 | 17 | 16 | 18 | 85 |
| 24-0274 | 2024-25 | Chidi Romero | Logan George | 17 | 16 | 15 | 15 | 15 | 78 | 17 | 17 | 15 | 15 | 16 | 80 |
| 24-0281 | 2024-25 | Chidi Romero | Logan George | 17 | 16 | 16 | 17 | 14 | 80 | 16 | 16 | 14 | 17 | 16 | 79 |
| 24-0129 | 2024-25 | Logan George | Chidi Romero | 17 | 15 | 13 | 15 | 17 | 77 | 17 | 16 | 14 | 14 | 17 | 78 |
| 24-0190 | 2024-25 | Logan George | Chidi Romero | 14 | 13 | 12 | 14 | 13 | 66 | 13 | 12 | 13 | 14 | 14 | 66 |
| 24-0200 | 2024-25 | Logan George | Chidi Romero | 17 | 12 | 15 | 13 | 14 | 71 | 16 | 13 | 16 | 14 | 14 | 73 |
| 24-0239 | 2024-25 | Logan George | Chidi Romero | 18 | 18 | 19 | 16 | 12 | 83 | 18 | 19 | 17 | 15 | 12 | 81 |
| 24-0251 | 2024-25 | Logan George | Chidi Romero | 16 | 12 | 13 | 14 | 12 | 67 | 15 | 11 | 14 | 14 | 12 | 66 |
| 24-0268 | 2024-25 | Logan George | Chidi Romero | 13 | 17 | 14 | 14 | 14 | 72 | 13 | 18 | 13 | 14 | 14 | 72 |
| 25-0174 | 2025-26 | Chidi Romero | Logan George | 13 | 15 | 13 | 16 | 10 | 67 | 13 | 14 | 13 | 16 | 10 | 66 |
| 25-0188 | 2025-26 | Chidi Romero | Logan George | 16 | 12 | 16 | 14 | 13 | 71 | 17 | 11 | 15 | 15 | 13 | 71 |
| 25-0216 | 2025-26 | Chidi Romero | Logan George | 13 | 11 | 11 | 15 | 6 | 56 | 12 | 10 | 11 | 14 | 6 | 53 |
| 25-0223 | 2025-26 | Chidi Romero | Logan George | 12 | 11 | 15 | 16 | 9 | 63 | 11 | 9 | 14 | 16 | 9 | 59 |
| 25-0277 | 2025-26 | Chidi Romero | Logan George | 14 | 12 | 16 | 13 | 15 | 70 | 14 | 11 | 15 | 14 | 13 | 67 |
| 25-0287 | 2025-26 | Chidi Romero | Logan George | 18 | 17 | 14 | 15 | 14 | 78 | 19 | 16 | 14 | 16 | 15 | 80 |
| 25-0115 | 2025-26 | Logan George | Chidi Romero | 15 | 11 | 16 | 16 | 10 | 68 | 14 | 13 | 16 | 16 | 9 | 68 |
| 25-0140 | 2025-26 | Logan George | Chidi Romero | 18 | 15 | 17 | 18 | 13 | 81 | 19 | 17 | 17 | 18 | 13 | 84 |
| 25-0165 | 2025-26 | Logan George | Chidi Romero | 17 | 17 | 19 | 16 | 13 | 82 | 17 | 16 | 18 | 16 | 13 | 80 |
| 25-0178 | 2025-26 | Logan George | Chidi Romero | 17 | 14 | 15 | 13 | 11 | 70 | 17 | 14 | 15 | 13 | 10 | 69 |
| 25-0199 | 2025-26 | Logan George | Chidi Romero | 19 | 16 | 20 | 16 | 15 | 86 | 17 | 17 | 20 | 15 | 16 | 85 |
| 25-0215 | 2025-26 | Logan George | Chidi Romero | 9 | 7 | 8 | 13 | 7 | 44 | 9 | 9 | 9 | 12 | 7 | 46 |
| 25-0271 | 2025-26 | Logan George | Chidi Romero | 14 | 13 | 18 | 12 | 12 | 69 | 14 | 13 | 18 | 11 | 12 | 68 |
| 25-0284 | 2025-26 | Logan George | Chidi Romero | 17 | 14 | 15 | 17 | 15 | 78 | 17 | 14 | 15 | 16 | 15 | 77 |
| 25-0111 | 2025-26 | Jack Lewis | Logan George | 18 | 15 | 16 | 15 | 16 | 80 | 17 | 13 | 16 | 15 | 12 | 73 |
| 25-0113 | 2025-26 | Jack Lewis | Chidi Romero | 17 | 15 | 19 | 15 | 15 | 81 | 15 | 13 | 17 | 15 | 11 | 71 |
| 25-0126 | 2025-26 | Jack Lewis | Chidi Romero | 18 | 15 | 19 | 17 | 15 | 84 | 15 | 13 | 18 | 16 | 11 | 73 |
| 25-0127 | 2025-26 | Jack Lewis | Logan George | 13 | 17 | 18 | 15 | 13 | 76 | 14 | 14 | 16 | 13 | 9 | 66 |
| 25-0132 | 2025-26 | Jack Lewis | Chidi Romero | 15 | 14 | 11 | 17 | 13 | 70 | 14 | 12 | 11 | 17 | 9 | 63 |
| 25-0146 | 2025-26 | Jack Lewis | Logan George | 19 | 18 | 16 | 15 | 10 | 78 | 17 | 15 | 14 | 14 | 6 | 66 |
| 25-0160 | 2025-26 | Jack Lewis | Logan George | 16 | 17 | 18 | 15 | 14 | 80 | 14 | 16 | 17 | 13 | 10 | 70 |
| 25-0161 | 2025-26 | Jack Lewis | Logan George | 20 | 20 | 18 | 19 | 14 | 91 | 18 | 18 | 17 | 16 | 11 | 80 |
| 25-0162 | 2025-26 | Jack Lewis | Chidi Romero | 17 | 16 | 17 | 15 | 13 | 78 | 17 | 14 | 15 | 13 | 10 | 69 |
| 25-0176 | 2025-26 | Jack Lewis | Chidi Romero | 18 | 18 | 17 | 20 | 16 | 89 | 17 | 14 | 15 | 20 | 13 | 79 |
| 25-0177 | 2025-26 | Jack Lewis | Chidi Romero | 16 | 17 | 18 | 19 | 14 | 84 | 17 | 15 | 16 | 16 | 11 | 75 |
| 25-0182 | 2025-26 | Jack Lewis | Logan George | 16 | 13 | 14 | 17 | 16 | 76 | 15 | 12 | 12 | 15 | 15 | 69 |
| 25-0198 | 2025-26 | Jack Lewis | Logan George | 19 | 16 | 19 | 17 | 14 | 85 | 19 | 16 | 16 | 15 | 11 | 77 |
| 25-0203 | 2025-26 | Jack Lewis | Chidi Romero | 18 | 12 | 13 | 17 | 12 | 72 | 17 | 11 | 11 | 15 | 11 | 65 |
| 25-0206 | 2025-26 | Jack Lewis | Chidi Romero | 16 | 16 | 19 | 14 | 14 | 79 | 16 | 14 | 16 | 14 | 10 | 70 |
| 25-0224 | 2025-26 | Jack Lewis | Logan George | 18 | 17 | 16 | 19 | 19 | 89 | 17 | 15 | 14 | 19 | 15 | 80 |
| 25-0230 | 2025-26 | Jack Lewis | Logan George | 18 | 18 | 17 | 14 | 15 | 82 | 17 | 16 | 15 | 13 | 12 | 73 |
| 25-0232 | 2025-26 | Jack Lewis | Logan George | 18 | 15 | 16 | 18 | 15 | 82 | 16 | 14 | 14 | 17 | 13 | 74 |
| 25-0243 | 2025-26 | Jack Lewis | Chidi Romero | 17 | 17 | 16 | 19 | 16 | 85 | 17 | 15 | 14 | 17 | 12 | 75 |
| 25-0248 | 2025-26 | Jack Lewis | Logan George | 16 | 10 | 15 | 14 | 13 | 68 | 15 | 9 | 13 | 11 | 10 | 58 |
| 25-0256 | 2025-26 | Jack Lewis | Chidi Romero | 13 | 15 | 18 | 15 | 15 | 76 | 12 | 13 | 15 | 12 | 12 | 64 |

… (3 more rows and more columns in the original file)

**Sheet: Withdrawals**

| Who left before the final |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts are from the roster. Enrolled = on the roster at the first session. |   |   |   |   |   |   |
|   | Weekday 2024-25 | Weekday 2025-26 | Saturday 2024-25 | Saturday 2025-26 |   |   |
| Enrolled | 155 | 158 | 37 | 37 |   |   |
| Withdrew | 10 | 29 | 3 | 1 |   |   |
| Share who withdrew | 0.0645 | 0.1835 | 0.0811 | 0.027 |   |   |
| Reason on the roster |   |   |   |   |   |   |
| Behind in coursework | 2 | 15 | 1 | 0 |   |   |
| Job hours / shift change | 4 | 5 | 0 | 0 |   |   |
| Personal | 2 | 5 | 1 | 0 |   |   |
| Left the trade | 2 | 3 | 1 | 1 |   |   |
| Moved out of area | 0 | 1 | 0 | 0 |   |   |
| Weekday sections, by entry test score |   |   |   |   |   |   |
| Entry test | 2024-25 enrolled | 2024-25 withdrew | 2024-25 share | 2025-26 enrolled | 2025-26 withdrew | 2025-26 share |
| Below 35 | 48 | 1 | 0.0208 | 44 | 14 | 0.3182 |
| 35 to 44 | 69 | 8 | 0.1159 | 82 | 14 | 0.1707 |
| 45 and up | 38 | 1 | 0.0263 | 32 | 1 | 0.0312 |
| Of those who enrolled, how many got through (as recorded) |   |   |   |   |   |   |
|   | Weekday 2024-25 | Weekday 2025-26 | Saturday 2024-25 | Saturday 2025-26 |   |   |
| Passed both written and bench at first sitting | 76 | 86 | 12 | 27 |   |   |
| Share of those enrolled | 0.4903 | 0.5443 | 0.3243 | 0.7297 |   |   |
| These shares use the 2025-26 written form (easier) and all bench examiners, so they flatter 2025-26. |   |   |   |   |   |   |
| Sessions attended by weekday apprentices who withdrew in 2025-26 |   |   |   |   |   |   |
| Number who had attended 10 sessions or fewer | 16 |   |   |   |   |   |
| Number who had attended fewer than 6 sessions | 1 |   |   |   |   |   |

**Sheet: CircuitPath check**

| CircuitPath's results summary, checked against our records |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Completion = average of the six unit percentages for each apprentice, as CircuitPath defines it. Apprentices are the 129 in redesigned sections who sat the final. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Their table, from our records |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Checkpoints completed | Apprentices | Average written final | Passed first sitting | Average entry test | Clean 17 | Station 5 |   |   |   |   |   |   |   |   |   |
| 80% or more | 58 | 33.6897 | 0.931 | 44.2759 | 13.2931 | 13.5345 |   |   |   |   |   |   |   |   |   |
| Under 80% | 71 | 30.7324 | 0.7887 | 35.8169 | 11.6761 | 12.1972 |   |   |   |   |   |   |   |   |   |
| Difference |   | 2.9573 |   | 8.459 | 1.617 | 1.3373 |   |   |   |   |   |   |   |   |   |
| Their table reproduces. The two groups did not start level: see the entry test column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. The gap once entry score is allowed for (80% or more, against under 80%) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | Gap before | Gap allowing for entry score | Standard error | Range: low | Range: high |   |   |   |   |   |   |   |   |   |   |
| Written final, as scored (40) | 2.9573 | 0.3918 | 0.9323 | -1.4531 | 2.2368 |   |   |   |   |   |   |   |   |   |   |
| Clean 17 questions | 1.617 | 0.0131 | 0.6095 | -1.193 | 1.2192 |   |   |   |   |   |   |   |   |   |   |
| C. Same comparison within entry-score bands |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entry test | 80% or more: number | 80% or more: average final | Under 80%: number | Under 80%: average final | Gap |   |   |   |   |   |   |   |   |   |   |
| 33 or below | 2 | 36.5 | 22 | 29.3182 | 7.1818 |   |   |   |   |   |   |   |   |   |   |
| 34 to 39 | 5 | 27.6 | 31 | 30.7742 | -3.1742 |   |   |   |   |   |   |   |   |   |   |
| 40 to 45 | 29 | 32.6897 | 14 | 32.0714 | 0.6182 |   |   |   |   |   |   |   |   |   |   |
| 46 and up | 22 | 36.1364 | 4 | 33.5 | 2.6364 |   |   |   |   |   |   |   |   |   |   |
| Some bands have very few apprentices. Read them with part B, not alone. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| D. CircuitPath use by unit, those who sat the final |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Average completion % | Average hours logged (any place) | CircuitPath hours scheduled in class | Logged as share of scheduled |   |   |   |   |   |   |   |   |   |   |   |
| 1. Electrical safety and meters | 81.4496 | 3.022 | 4 | 0.7555 |   |   |   |   |   |   |   |   |   |   |   |
| 2. Ohm's law and circuits | 78.155 | 4.5324 | 6 | 0.7554 |   |   |   |   |   |   |   |   |   |   |   |
| 3. Power supplies and transformers | 76.8372 | 3.6302 | 5 | 0.726 |   |   |   |   |   |   |   |   |   |   |   |
| 4. Motors and capacitors | 73.6202 | 4.1514 | 6 | 0.6919 |   |   |   |   |   |   |   |   |   |   |   |
| 5. Controls and wiring diagrams | 72.8217 | 4.8245 | 7 | 0.6892 |   |   |   |   |   |   |   |   |   |   |   |
| 6. Troubleshooting sequence | 69.6434 | 2.5939 | 4 | 0.6485 |   |   |   |   |   |   |   |   |   |   |   |
| E. Who the 84% counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sat the final in 2025-26 | 165 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Of these, in Saturday sections without CircuitPath | 36 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Enrolled in CircuitPath sections but withdrew before the final | 29 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| F. Data for parts A to D (keep the columns together) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Apprentice no. | Average completion % | 80% or more = 1 | Entry test | Written final, as scored | Clean 17 | Station 5 | Unit 1 completion % | Unit 2 completion % | Unit 3 completion % | Unit 4 completion % | Unit 5 completion % | Unit 6 completion % | Unit 1 minutes | Unit 2 minutes | Unit 3 minutes |
| 25-0101 | 79 | 0 | 34 | 37 | 17 | 16 | 80 | 83 | 74 | 91 | 92 | 54 | 224 | 202 | 276 |
| 25-0102 | 75.6667 | 0 | 53 | 35 | 16 | 17 | 84 | 77 | 69 | 74 | 65 | 85 | 194 | 232 | 174 |
| 25-0104 | 58.6667 | 0 | 42 | 36 | 15 | 14 | 88 | 74 | 50 | 41 | 46 | 53 | 171 | 270 | 144 |
| 25-0105 | 65 | 0 | 37 | 27 | 11 | 12 | 70 | 74 | 71 | 64 | 71 | 40 | 183 | 199 | 180 |
| 25-0106 | 100 | 1 | 54 | 37 | 16 | 19 | 100 | 100 | 100 | 100 | 100 | 100 | 228 | 452 | 294 |
| 25-0107 | 97.6667 | 1 | 51 | 37 | 16 | 10 | 96 | 100 | 100 | 94 | 100 | 96 | 201 | 340 | 322 |
| 25-0108 | 73.5 | 0 | 37 | 35 | 15 | 12 | 77 | 100 | 70 | 60 | 80 | 54 | 179 | 315 | 169 |
| 25-0109 | 50.5 | 0 | 34 | 31 | 12 | 9 | 60 | 57 | 46 | 38 | 50 | 52 | 144 | 174 | 110 |
| 25-0110 | 60 | 0 | 36 | 34 | 14 | 14 | 78 | 52 | 62 | 58 | 63 | 47 | 243 | 204 | 185 |
| 25-0111 | 88.8333 | 1 | 45 | 38 | 15 | 16 | 100 | 85 | 86 | 84 | 97 | 81 | 174 | 246 | 280 |
| 25-0112 | 54.6667 | 0 | 29 | 31 | 13 | 9 | 64 | 55 | 59 | 37 | 53 | 60 | 151 | 198 | 109 |
| 25-0113 | 62.5 | 0 | 33 | 34 | 14 | 15 | 62 | 67 | 83 | 45 | 64 | 54 | 152 | 244 | 206 |
| 25-0115 | 91.8333 | 1 | 43 | 36 | 14 | 10 | 98 | 91 | 94 | 90 | 81 | 97 | 243 | 359 | 220 |
| 25-0116 | 97.1667 | 1 | 42 | 37 | 15 | 19 | 100 | 100 | 100 | 93 | 90 | 100 | 217 | 403 | 318 |
| 25-0117 | 89.3333 | 1 | 32 | 37 | 17 | 15 | 100 | 88 | 82 | 93 | 97 | 76 | 213 | 301 | 192 |
| 25-0118 | 99.8333 | 1 | 59 | 36 | 15 | 18 | 100 | 100 | 100 | 100 | 100 | 99 | 275 | 359 | 299 |
| 25-0119 | 100 | 1 | 48 | 35 | 14 | 14 | 100 | 100 | 100 | 100 | 100 | 100 | 242 | 303 | 268 |
| 25-0120 | 85 | 1 | 41 | 35 | 16 | 10 | 97 | 83 | 83 | 87 | 86 | 74 | 222 | 317 | 185 |
| 25-0121 | 59.3333 | 0 | 46 | 36 | 15 | 12 | 72 | 64 | 54 | 57 | 45 | 64 | 153 | 257 | 117 |
| 25-0122 | 100 | 1 | 57 | 39 | 17 | 15 | 100 | 100 | 100 | 100 | 100 | 100 | 226 | 351 | 211 |
| 25-0123 | 91.6667 | 1 | 48 | 28 | 8 | 16 | 99 | 100 | 100 | 86 | 87 | 78 | 246 | 384 | 275 |
| 25-0124 | 68.6667 | 0 | 42 | 32 | 13 | 16 | 70 | 76 | 62 | 68 | 75 | 61 | 170 | 270 | 150 |
| 25-0126 | 84 | 1 | 41 | 32 | 12 | 15 | 100 | 74 | 76 | 88 | 90 | 76 | 206 | 205 | 259 |
| 25-0127 | 87.8333 | 1 | 32 | 36 | 15 | 13 | 100 | 88 | 89 | 92 | 83 | 75 | 269 | 304 | 216 |
| 25-0128 | 70.5 | 0 | 40 | 33 | 13 | 12 | 67 | 72 | 71 | 70 | 66 | 77 | 147 | 309 | 205 |
| 25-0130 | 96.1667 | 1 | 46 | 39 | 17 | 15 | 100 | 94 | 100 | 92 | 97 | 94 | 222 | 268 | 336 |
| 25-0132 | 69.5 | 0 | 30 | 31 | 14 | 13 | 65 | 68 | 78 | 57 | 80 | 69 | 142 | 179 | 221 |

… (102 more rows and more columns in the original file)

**Sheet: Wrong key**

| Form D question 21 (bank no. EL-0441 rev. 2): the key is wrong |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The question asks for the total of two equal 30 µF capacitors in series. The answer is 15 µF, choice C. The key on file is B (60 µF), which is the parallel answer. |   |   |   |   |   |   |   |   |
| Answer given | Apprentices | Share | Average of the other 39 questions |   |   |   |   |   |
| A | 4 | 0.0242 | 29.5 |   |   |   |   |   |
| B | 25 | 0.1515 | 27.56 |   |   |   |   |   |
| C | 130 | 0.7879 | 32.6154 |   |   |   |   |   |
| D | 6 | 0.0364 | 28.3333 |   |   |   |   |   |
| The strongest apprentices chose C. That is the usual sign of a wrong key, and the arithmetic confirms it: 1 / (1/30 + 1/30) = 15. |   |   |   |   |   |   |   |   |
| Results that change when the key is corrected |   |   |   |   |   |   |   |   |
| Apprentice no. | Section | Answer to Q21 | Score on roster | Score, correct key | Written result changes | Bench total | Bench result | What it means |
| 25-0162 | EL2-F25-D | C | 27 | 28 | Fail to pass | 78 | P | Has now met both parts. Course completion and wage step are affected. |
| 25-0241 | EL2-S26-C | C | 27 | 28 | Fail to pass | 74 | P | Has now met both parts. Course completion and wage step are affected. |
| 25-0255 | EL2-S26-C | C | 27 | 28 | Fail to pass | 74 | P | Has now met both parts. Course completion and wage step are affected. |
| 25-0137 | EL2-F25-B | C | 27 | 28 | Fail to pass | 65 | F | Written pass due. Bench still to pass. |
| 25-0173 | EL2-F25-D | C | 27 | 28 | Fail to pass | 54 | F | Written pass due. Bench still to pass. |
| 25-0217 | EL2-S26-B | C | 27 | 28 | Fail to pass | 69 | F | Written pass due. Bench still to pass. |
| 25-0277 | EL2-S26-E | B | 28 | 27 | Pass to fail | 70 | P | Recorded as passing both parts. Recommend leaving the pass in place. |
| 25-0247 | EL2-S26-C | B | 28 | 27 | Pass to fail | 62 | F | Written pass recorded, bench failed. Recommend leaving the written pass in place. |
| August 2026 re-sit results were not in the files. Check whether any of the six re-sat, and whether the re-sit used the same key. |   |   |   |   |   |   |   |   |

**Sheet: Published questions**

| Final exam questions that also appear in the CircuitPath checkpoints |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Matched by comparing the text of all 72 checkpoint questions with both finals. All eight match word for word in the question and the four choices. The choices are in a different order. |   |   |   |   |   |   |
| Bank no. | Rev. | Form C question | Form D question | Checkpoint module and question | Unit | Type |
| EL-0218 | 0 | 7 | 13 | 2.2, question 1 | 2 | Repeated, published in CircuitPath |
| EL-0312 | 1 | 19 | 17 | 3.1, question 1 | 3 | Repeated, published in CircuitPath |
| EL-0445 | 0 | not on form | 22 | 4.2, question 3 | 4 | New, published in CircuitPath |
| EL-0419 | 1 | 21 | 27 | 4.1, question 2 | 4 | Repeated, published in CircuitPath |
| EL-0521 | 1 | 33 | 30 | 5.2, question 2 | 5 | Repeated, published in CircuitPath |
| EL-0545 | 1 | not on form | 32 | 5.2, question 4 | 5 | New, published in CircuitPath |
| EL-0641 | 0 | not on form | 35 | 6.1, question 4 | 6 | New, published in CircuitPath |
| EL-0618 | 0 | 35 | 40 | 6.2, question 1 | 6 | Repeated, published in CircuitPath |
| Count | 8 |   |   |   |   |   |
| The checkpoints show the right answer after every attempt and can be repeated without limit. The published version ran from September 2025 to June 2026. |   |   |   |   |   |   |

… (5 more sheets in the original file: Hours, Data Apprentices, Data Form C, Data Form D, Data CP usage)

## EL2\_cover\_note\_to\_Training\_Director.docx

[Open the file](output/EL2_cover_note_to_Training_Director.docx) · Word document, 38 KB

**MEMO**

**To:** Roger Walsh, Training Director

**From:** Instructional Coordinator

**Date:** November 5, 2026

**Re:** EL-2 results: what needs your action before November 12

The report tells the committee that the redesigned course did not cause the jump in passes. Learning on paper is about the same, and fault finding is weaker. It recommends keeping CircuitPath in Units 1 to 4 only. Four things need you.

##### 1. Eight recorded results rest on a wrong answer key

Form D question 21 (EL-0441, rev. 2) asks for two 30 µF capacitors in series. The answer is 15 µF, choice C. The key says B. With the right key:

| **Apprentices**           | **Written score**   | **Bench** | **What it means**                                     |
|---------------------------|---------------------|-----------|-------------------------------------------------------|
| 25-0162, 25-0241, 25-0255 | 27 → 28, now a pass | Passed    | Both parts met. Completion and the wage step are due. |
| 25-0137, 25-0173, 25-0217 | 27 → 28, now a pass | Failed    | Written pass due. Bench still to pass.                |
| 25-0277                   | 28 → 27             | Passed    | Let the pass stand. The error was ours.               |
| 25-0247                   | 28 → 27             | Failed    | Same: let the written pass stand.                     |

**Please sign the six changes** and send them to the employers and the State office (TR-04, section 4). Decide whether the wage step is backdated for the first three: 25-0162 tested in December, the other two in May. I had no August re-sit results, so check whether any of the six re-sat and whether that form used the same key.

##### 2. Exam questions are in CircuitPath

Eight Form D questions (13, 17, 22, 27, 30, 32, 35 and 40) are in the checkpoints word for word, with answers. Five were also on Form C. **Please ask CircuitPath to take them down and say where it got them,** and check our side too. Retire all eight and do not reuse Form D. Before the December finals, check the current form against the checkpoints, and check its key if EL-0441 is on it. I would not reopen any pass because of this.

##### 3. Jack Lewis scores higher than the other two bench examiners

On his 24 double-scored tests he averaged 9 points above the second examiner. Logan George and Chidi Romero average within 2 points. He passed 67 of 74. On eight of those passes the second score was below 70 (25-0162 is one; he also scored 25-0241), and about 30 of the 67 would fall below 70 if his scores came down by 9. The first score is the score of record, so I changed nothing. **Please have the three examiners score together before the December practicals.** The report says "an examiner who started in September 2025" and gives no name, but members may work it out. Speak to him before the 12th.

##### 4. CircuitPath needs an answer by December 1

That is 19 days after the committee meets. If it approves, confirm **Units 1, 2, 3 and 4**, which is the minimum of four. I had no prices. Expect CircuitPath to object: its figures are correct, but its 84% includes 36 Saturday apprentices who never used it.

##### Also worth knowing

- **The bench hours use all 32 the main shop can give,** with nothing left for make-ups. Confirm that with the shop. The last hour I cut came from Unit 4. It could come from Unit 3 instead.

- **A fixed pass mark of 28 let this happen.** I suggest changing TR-04 so the mark is matched from form to form.

- **Fifteen of the 29 weekday withdrawals are marked "Behind in coursework".** The numbers do not say why. A few phone calls might.

- **Keep the workbook in the office.** It has apprentice numbers and answer keys. I had nothing on this fall's sections.

## EL2\_report\_to\_Education\_Committee.docx

[Open the file](output/EL2_report_to_Education_Committee.docx) · Word document, 227 KB

Tri-Harbor Refrigeration & Air Conditioning Joint Apprenticeship Fund

**EL-2 under the redesigned course: first-year results, and what to run in January 2027**

Report to the trustees' Education Committee for the meeting of November 12, 2026

[TABLE]

#### 1. Why the pass rate went up

In September 2025 the eight weekday sections a year at the main shop moved to the redesigned course. The Saturday sections at the Bronx annex kept the old one. That gives us a check: whatever happened on Saturdays was not caused by CircuitPath.

Figure 1. First-sitting pass rate on the written final

(picture: Bar chart. Weekday sections went from 61 percent on the old course to 85 percent on the redesigned course. Saturday sections, on the old course both years, went from 47 percent to 81 percent.)

Results as recorded. Saturday groups are small: 34 and 36 apprentices. The 2025-26 Saturday group also had higher entry test scores (average 41, against 37), which accounts for some of its rise. Weekday entry scores hardly moved.

**The final changed.** Twenty-two of the 40 questions were the same in both years. The other 18 were different, and the new ones were easier. Many ask for a name or a definition where the old ones asked for a calculation or a diagnosis. Almost all the extra marks came from those 18, in both groups.

Table 1. Where the extra marks came from (average marks out of 40)

| **Questions**                                | **Weekday 2024-25** | **Weekday 2025-26** | **Change** | **Saturday 2024-25** | **Saturday 2025-26** | **Change** |
|----------------------------------------------|---------------------|---------------------|------------|----------------------|----------------------|------------|
| 17 the same in both years                    | 12.5                | 12.4                | **−0.1**   | 11.7                 | 12.2                 | **+0.5**   |
| 5 the same, but also in CircuitPath practice | 3.7                 | 4.4                 | **+0.7**   | 3.8                  | 3.5                  | **−0.3**   |
| 18 that changed                              | 12.6                | 15.3                | **+2.7**   | 11.7                 | 15.1                 | **+3.4**   |
| **All 40**                                   | **28.8**            | **32.1**            | **+3.3**   | **27.1**             | **30.7**             | **+3.6**   |

**A 28 on the 2024-25 final was worth about a 32 on the 2025-26 final.** Held to that mark, about 63% of weekday apprentices would have passed, against 61% the year before. If our match is off by one mark either way, the 63% could be as low as 56% or as high as 69%.

**Some questions were seen in advance.** Eight of the 40 questions on the 2025-26 final were in the CircuitPath practice checkpoints, word for word, with the answers shown. We do not know how that happened. The Training Director has the list.

**One answer key was wrong.** It slightly lowered the 2025-26 scores. With it corrected, the overall pass rate would be 87%, not 84%. A few recorded results need correcting, and the Training Director has the details. It does not affect the comparisons in sections 2 and 3.

#### 2. Are apprentices learning more?

**On paper: about the same.** The fair test is the 17 questions that were the same in both years and were not in CircuitPath. Weekday apprentices averaged 12.5 right on the old course and 12.4 on the new one. After allowing for entry test scores and for chance, the true change on a 40-question final is likely somewhere between 2½ marks worse and 1½ marks better. That rules out a gain anywhere near what the pass rate suggests.

**On the bench: weaker at finding faults.** The recorded weekday bench pass rate rose from 68% to 73%, but the scoring was not the same in both years. An examiner who started in September 2025 scored higher than the others. On 24 tests that a second examiner also scored, the new examiner averaged 9 points more out of 100. So we compared only the tests scored by the two examiners who worked both years. On those, the weekday bench pass rate fell from 68% to 59%.

Figure 2. Bench practical, weekday sections, average score out of 20 (same two examiners)

(picture: Bar chart of five bench stations, old course against redesigned. Station 1: 15.4 and 15.5. Station 2: 14.8 and 14.1. Station 3: 14.5 and 15.3. Station 4: 14.7 and 14.8. Station 5, find the fault: 14.0 and 11.4.)

Based on 145 tests in 2024-25 and 68 in 2025-26. Stations, set faults and score sheet did not change.

Station 5 is a live unit that does not run. It fell from 14.0 to 11.4. On Saturdays, where the course did not change, it rose from 13.6 to 14.8. Every redesigned section averaged lower on this station than every section on the old course.

Table 2. How sure we are

| **Finding**                                     | **How sure** | **Why**                                                                                    |
|-------------------------------------------------|--------------|--------------------------------------------------------------------------------------------|
| The new course did not cause the jump in passes | Very sure    | Saturday rose too. Scores on repeated questions did not move.                              |
| Fault finding is weaker                         | Very sure    | The written questions and the bench agree, and the bench drop shows in all eight sections. |
| Written knowledge overall is about the same     | Fairly sure  | We can rule out a large change, but not a small one either way.                            |
| Unit 2 is better, Unit 5 is worse               | Fairly sure  | Too large to be chance, but each rests on three questions.                                 |
| Unit 4 is better                                | Less sure    | A smaller gain. The unit also had three more hours.                                        |
| The new course caused more people to leave      | Less sure    | The rise is real. The roster gives reasons, but not what lay behind them.                  |

#### 3. Unit by unit

Figure 3. Change in each unit under the redesigned course (repeated questions, weekday sections)

(picture: Dot chart of change in percent right, with likely ranges. Unit 1 down 1, range crosses zero. Unit 2 up 10. Unit 3 up 1, range crosses zero. Unit 4 up 7. Unit 5 down 12. Unit 6 down 12.)

The dot is our best estimate after allowing for entry test scores. The bar is the likely range. A bar that crosses the center line means we cannot say better or worse.

Table 3. Hours and results side by side

| **Unit**                            | **Bench hours, old → new** | **All hours, old → new** | **Written: % right, old → new** | **Bench station for this unit**          | **Verdict**         |
|-------------------------------------|----------------------------|--------------------------|---------------------------------|------------------------------------------|---------------------|
| 1\. Electrical safety and meters    | 4 → 3                      | 8 → 9                    | 79 → 78                         | Station 1: no change                     | Same                |
| 2\. Ohm's law and circuits          | 4 → 2                      | 12 → 12                  | 72 → 82                         | Station 2 (shared with Unit 5): down 0.8 | **Better**          |
| 3\. Power supplies and transformers | 4 → 3                      | 10 → 11                  | 71 → 73                         | Station 4: no change                     | Same                |
| 4\. Motors and capacitors           | 6 → 5                      | 12 → 15                  | 71 → 80                         | Station 3: up 0.8                        | **Probably better** |
| 5\. Controls and wiring diagrams    | 8 → 4                      | 14 → 15                  | 78 → 67                         | Station 2 (shared with Unit 2): down 0.8 | **Worse**           |
| 6\. Troubleshooting sequence        | 12 → 3                     | 16 → 10                  | 69 → 57                         | Station 5: down 2.6                      | **Worse**           |

Each unit rests on two or three repeated questions, so read the direction, not the exact figure.

**Units 5 and 6 lost the most bench time, and they are the two that got worse.** Unit 5 gained an hour overall but lost half its bench time. Screen time did not make up for time on live equipment. Unit 2 is mostly calculation. It gave up bench time and improved, so online practice seems to suit it. The one caution is Station 2, building a control circuit, which Units 2 and 5 share. It slipped, and the extra Unit 5 bench time should help. In Unit 4 we cannot separate the effect of CircuitPath from the three extra hours.

#### 4. Who left before the final

Pass rates count only those who sat the final. In weekday sections, 29 of 158 apprentices withdrew in 2025-26, against 10 of 155 the year before. On Saturdays it was 1, against 3. The roster gives "Behind in coursework" as the reason for 15 of the 29, up from 2.

The losses were heaviest among apprentices with low entry test scores. Of those who scored below 35 out of 60, 14 of 44 left the redesigned course. In the old course it was 1 of 48. These are people we admitted and then lost, so the January plan includes an early check. They also never sat the final, so the results in sections 2 and 3 may flatter the new course slightly.

#### 5. What to run in January

**Weekday sections: keep what worked and put back what did not.** Units 5 and 6 return to their old hours, with no CircuitPath. Units 1 to 4 keep CircuitPath.

Table 4. Recommended hours for weekday sections (CP = CircuitPath, in class time)

| **Unit**                         | **Old course** |           |           | **2025-26 redesign** |        |           |           | **January 2027** |        |           |           |
|----------------------------------|----------------|-----------|-----------|----------------------|--------|-----------|-----------|------------------|--------|-----------|-----------|
|                                  | **Class**      | **Bench** | **Total** | **Class**            | **CP** | **Bench** | **Total** | **Class**        | **CP** | **Bench** | **Total** |
| 1\. Electrical safety and meters | 4              | 4         | 8         | 2                    | 4      | 3         | 9         | 2                | 3      | 3         | **8**     |
| 2\. Ohm's law and circuits       | 8              | 4         | 12        | 4                    | 6      | 2         | 12        | 4                | 6      | 2         | **12**    |
| 3\. Power supplies, transformers | 6              | 4         | 10        | 3                    | 5      | 3         | 11        | 3                | 4      | 3         | **10**    |
| 4\. Motors and capacitors        | 6              | 6         | 12        | 4                    | 6      | 5         | 15        | 4                | 4      | 4         | **12**    |
| 5\. Controls, wiring diagrams    | 6              | 8         | 14        | 4                    | 7      | 4         | 15        | 6                | 0      | 8         | **14**    |
| 6\. Troubleshooting sequence     | 4              | 12        | 16        | 3                    | 4      | 3         | 10        | 4                | 0      | 12        | **16**    |
| **Total**                        | **34**         | **38**    | **72**    | **20**               | **32** | **20**    | **72**    | **23**           | **17** | **32**    | **72**    |

The plan fits the limits: 72 hours in all, 32 bench hours in the main shop, 3 bench hours for the Unit 1 lockout sign-off, and at least four licensed CircuitPath units.

**Why Units 1 to 4 had to give up five hours.** Putting Units 5 and 6 back and leaving the rest alone would take 77 hours and 33 on the bench. Four of the five hours come from CircuitPath time that mostly went unused. Apprentices logged about 3.0 hours in Unit 1, 3.6 in Unit 3 and 4.2 in Unit 4, home use included, against 4, 5 and 6 scheduled. The fifth is one bench hour from Unit 4. Every unit ends up with the total it had in the old course.

**The risk.** This mix has not been run before. Unit 4 is the one to watch, because it did better last year with more time than it will have in January.

**Saturday sections: stay on the old course.** Their scores have held up on it. The annex has its own bench room and no computer room.

**Alongside the new hours:**

- **Check every apprentice at session 5.** Offer help to anyone who is behind or who entered with a score below 35. Last year, 28 of the 29 who left were still attending at session 5.

- **Make each year's final match the last one.** Repeat more questions, keep them out of practice material, and adjust the pass mark when a form is easier or harder.

- **Bring the bench examiners into line** before they score, and keep double-scoring some of each examiner's tests.

- **Review the January results this same way.**

#### 6. Where we agree and disagree with CircuitPath

Table 5. CircuitPath's August summary against our records

| **CircuitPath says**                                                                 | **Our view**                                    | **Why**                                                                                                                                                                                                                                       |
|--------------------------------------------------------------------------------------|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Passes rose from 59% to 84%.                                                         | **Agree on the numbers,** not on the cause      | Both match our records. But the final was easier, and 36 of the 165 apprentices counted in the 84% were in Saturday sections that never used CircuitPath.                                                                                     |
| Apprentices who completed 80% or more of their checkpoints scored 3.0 points higher. | **Agree on the numbers,** not on what they mean | The heavy users started ahead. Their entry test average was 44, against 36. Compare apprentices with similar entry scores and the gap shrinks to 0.4 of a point, which could easily be chance. The table also leaves out the 29 who withdrew. |
| Require 80% completion in every section.                                             | **Disagree**                                    | We found no clear benefit from completion itself, and it would press hardest on the apprentices we are already losing.                                                                                                                        |
| Extend CircuitPath to Saturday sections.                                             | **Disagree**                                    | The annex has no computer room, and Saturday results are holding up without it.                                                                                                                                                               |
| License at least four units. Confirm by December 1.                                  | **Agree**                                       | License Units 1, 2, 3 and 4.                                                                                                                                                                                                                  |
