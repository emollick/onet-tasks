# Write a lab toxicity grading program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › everyday assignment for O\*NET task 16271

> **O\*NET task:** Develop or select specific software programs for various research scenarios.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a reusable program that grades a cancer trial's monthly lab results for toxicity, and run it on the March files to produce the safety review workbook. |
|:---|:---|
| Employer (invented) | Jordan Creek Laboratories (central laboratory, clinical trials data services), Allentown, PA |
| To hand over | Python or R program, Excel workbook of graded results, and short README |
| Time a person needs from scratch | **18 hours** (three estimates: 15, 18, 20) |
| Left for a person after the AI | **15 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 10 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Helen Jacobs, Associate Director, Biostatistics, Wynmere Oncology  
> **To:** Sean Choi, Clinical Data Manager, Jordan Creek Laboratories (sean.choi@jordancreeklabs.com)  
> **Cc:** Cynthia Lucas  
> **Date:** Tuesday, March 10, 2026  
> **Subject:** WYN-204-201: lab toxicity grading program
>
> Hi Sean,
>
> Friday's transfer loaded without a hitch, thank you. You and Diane make that part of my month very easy.
>
> Cynthia tells me we have programming hours left on the work order, and I'd love to use them on this. Every month Alice grades the lab results by hand before our safety review, and with 38 patients now dosed it has outgrown her spreadsheet. Could you write us a program that does it?
>
> It should read your lab transfer and our exposure export, grade everything to CTCAE v5.0 following Alice's rules, and write the four-sheet workbook laid out in section 7. We'll run it ourselves each month on the new pair of files, so please let us point it at them without editing the code. Python or R is fine, whichever you prefer. We have pandas and openpyxl on one side and tidyverse and openxlsx on the other, but no SAS license.
>
> I've attached the grading rules, your transfer spec, and the February and March file pairs. February is there so you have a second month to try it on.
>
> Please send back:
>
> - the program, as one .py or .R file
> - the workbook it produces from the March 6 files (.xlsx)
> - a short README, a page at most, on how to run it and what to check if it stops
>
> Alan Rodriguez, our medical monitor, will be working from the March workbook at the safety review on Thursday the 19th, so having everything by Tuesday the 17th would be wonderful.
>
> Thank you so much. Alice is already planning what to do with her free afternoon!
>
> Warmly,  
> Helen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [JCL\_Data\_Transfer\_Spec\_WYN204201\_v2.0.pdf](inputs/JCL_Data_Transfer_Spec_WYN204201_v2.0.pdf) · PDF, 7 KB
- [JCL\_WYN204201\_LAB\_20260206.csv](inputs/JCL_WYN204201_LAB_20260206.csv) · CSV table, 558 KB
- [JCL\_WYN204201\_LAB\_20260306.csv](inputs/JCL_WYN204201_LAB_20260306.csv) · CSV table, 666 KB
- [WYN204201\_EXPOSURE\_20260206.csv](inputs/WYN204201_EXPOSURE_20260206.csv) · CSV table, 4 KB
- [WYN204201\_EXPOSURE\_20260306.csv](inputs/WYN204201_EXPOSURE_20260306.csv) · CSV table, 4 KB
- [WYN204201\_Lab\_Grading\_Rules\_v1.1.docx](inputs/WYN204201_Lab_Grading_Rules_v1.1.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [README.txt](output/README.txt) · text, 2 KB
- [wyn204201\_labtox.py](output/wyn204201_labtox.py) · Python code, 32 KB
- [WYN204201\_LABTOX\_20260306.xlsx](output/WYN204201_LABTOX_20260306.xlsx) · Excel workbook, 507 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Subject: RE: WYN-204-201: lab toxicity grading program
>
> Hi Helen,
>
> The program (Python), the March 6 workbook and the README are ready. To check it, I graded both months again with separately written code. Every grade and every count matched, for February and March.
>
> In March, 38 subjects are dosed and 36 have on-treatment results, so the percentages use 36. Subjects 105-005 and 201-007 only have pre-dose draws so far.
>
> **For Alan before the 19th**
> - **105-001, ALT:** it was 494 U/L on Feb 25, or 9.88 × ULN, with bilirubin at 2.00 × ULN. SUBJECT shows only grade 2, because the abnormal baseline (105 U/L) makes the grade a multiple of baseline. This draw is new on LIVER this month, and the subject is still on treatment.
> - **101-006, liver values after treatment:** the Feb 10 follow-up draw had AST 4.60 × ULN and bilirubin 2.25 × ULN. It was 34 days after last dose, so the rules keep it off LIVER. The January 7 draw is listed.
> - **Two isolated values driving severe grades:** both are final in our file with no comment code, but they look out of line with the draws around them.
>   - 201-006: platelets were 22 on Feb 6 (grade 4) and 213 three days later.
>   - 101-007: hemoglobin was 7.6 on Feb 10 (grade 3), between 11.2 and 12.0.
>
> **If Alice compares with February**
> - **103-004:** the grade 3 hyperkalemia is gone. The potassium of 6.8 was corrected to 3.9.
> - **105-004:** the whole Feb 2 draw was withdrawn for a sample identification discrepancy, which removes a grade 1 lymphocyte finding.
> - Her February grades are a good test of the program. Calcium may differ if she used rules v1.0.
>
> **Please check with the site**
> - **104-001:** the C1D1 draw is timed 13:40, after the 10:15 first dose. It therefore counts as on treatment, and baseline falls back to screening. There is no potassium baseline because the screening sample was hemolyzed. If the time is wrong, some baselines and first-reached dates change, but the worst grades do not.
>
> The few places where the rules left me a choice are listed in the README. Alice should confirm she agrees with them.
>
> I ran it on Python 3.13 with pandas 3.0 and openpyxl 3.1. Please try the March pair on your own setup first; the README gives the row counts to expect.
>
> Best,  
> Sean
>
> Files are in output/:
> - wyn204201_labtox.py
> - WYN204201_LABTOX_20260306.xlsx
> - README.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program ran on both months and recreated the March workbook exactly. My separate recalculation matched every grade, worst grade and liver warning. It stops clearly on an unknown test, and the instructions are short and accurate.
- **Nothing** (counts). The program ran on both months without edits. An independent regrading matched every grade, worst grade and liver-screen draw. The workbook has the four sheets requested, and the one-page instructions are clear and accurate.
- **Nothing**. The program runs on both months' files and reproduces the March workbook exactly. A separate recalculation matched every grade and worst grade. It stops clearly on mismatched files, and the instructions are short and usable.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program runs unedited on both months, and its grades match a separate regrading of every result. The March workbook follows the requested layout, unknown tests or units stop it with a clear message, and the instructions are short and accurate. Nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It applies every fiddly grading rule correctly; an independent regrade matched every worst grade and date for both the March and February files. | It applies every grading rule correctly, runs cleanly on both months, and stops with clear, line-numbered messages when a file is wrong. | Every grade, period and baseline flag in the March workbook matched an independent recalculation from the written rules, including the awkward exceptions. |
| What holds it back | It does not point out notable March findings or explain why two dosed patients are missing from the summary counts. | Interpretive choices sit in a brief README list, and nothing points the medical monitor to the notable March findings. | It never explains why only 36 of 38 dosed subjects are counted, and no note points the medical monitor to the key findings. |
| Why this grade | The program runs on both months without editing, and its worst grades matched an independent recalculation exactly. It stops clearly on bad data, and the one-page guide is practical. Most professionals would slip on at least one rule. | The program runs unedited on both months and reproduces the delivered workbook exactly. Tricky rules on baselines, withdrawn results and unit conversion are handled correctly. Most professionals would slip on at least one of these. | The program runs on both months without editing, stops clearly on unknown units, and its grades matched an independent check exactly. The workbook follows the requested layout and the one-page guide is practical. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The program runs on both months, and my independent regrade matched all 6,266 March grades. The message omits one odd platelet value, but the workbook grades and highlights it correctly, so the reviewer will still see it.
- **Nothing** (the middle answer). The program runs on both months, and my separate regrading matched all 216 March worst grades. The message omits one odd platelet value, but the workbook shows that patient's grade 3 and later recovery.
- **Nothing**. The program runs on both months, and my separate regrading matched all 216 worst grades for March. The one odd platelet value missing from the cover message is graded correctly and highlighted in the workbook.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Check patient 103-004's platelet results in the lab file, add the isolated 41 and its grade 3 to the message's list, and change "two" values to "three".
- **15 minutes** (counts). Add patient 103-004's platelet drop to the message's list of isolated values, change "two" to "three", and check the other severe grades for similar one-off results.
- **15 minutes**. Add patient 103-004's platelet drop to the message's list of odd isolated values, correct the count of two, and recheck the other severe grades for similar one-off results.

### Confirmed mistakes

Mistakes that matter:

1. The message tells the medical monitor that two isolated, odd-looking values drive severe grades. Patient 103-004 fits the same description and is left out: platelets were 41 on January 27, between 174 and 166, and that one value is the whole basis for a grade 3. *(missing)*

The verdict: The program runs on both months without editing, and every grade, count and liver listing matched an independent regrade. The one fault is in the cover message, which flags two suspicious one-off results for the medical monitor but misses a third, patient 103-004's platelets.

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
| What it does best | The program applies every grading rule correctly; my separately written check reproduced all the March summary counts and all 216 subject findings. | The program follows the written grading rules closely, runs cleanly on both months, and stops with clear messages when a file is wrong. | The program runs unedited on both months, follows the detailed grading rules closely, and reproduces the delivered four-sheet workbook exactly. |
| What holds it back | The message tells the medical monitor about two suspicious isolated values but misses a third, patient 103-004's platelet count of 41. | The note to the medical monitor names two odd isolated values but omits a third, patient 103-004's platelet count of 41. | The message names two isolated odd values driving severe grades but misses a third, patient 103-004's platelet count of 41. |
| Why this grade | The program runs on both months, stops clearly on bad data, and its grades are right. The message raises real safety points most would not mention. One similar odd value was missed there, but the workbook shows it. | The program runs without editing, the workbook has the four sheets requested, and the message points out real safety signals. One suspicious platelet value goes unmentioned, but it is graded correctly and visible in the workbook. | The program works on both months, the grades follow the rules, and bad input stops it with clear messages. The cover note misses one suspicious platelet value, but the workbook still shows it correctly as grade 3. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran the program on the March 6 pair: all four sheets match the submitted workbook cell for cell (216 SUBJECT, 6,353 RESULTS, 8 LIVER rows).
- Wrote independent grading code from rules v1.1. All RESULTS grades, periods, study days, baseline flags and graded values matched for both months (6,353 and 5,307 rows, 0 differences).
- Recomputed SUBJECT worst grades, first-reached dates and latest grades, SUMMARY counts and Ns, and the LIVER draws and qualifying bilirubin: all match for both months.
- Ran February: it finishes cleanly with 184 SUBJECT and 7 LIVER rows.
- Tried an unknown test code, unknown unit, non-numeric result, missing subject, missing dose time and CRLF file: each gives a clear stop or a CHECK line.
- Checked the message on 105-001, 101-006, 201-006, 101-007, the 103-004 potassium, 105-004 and the 38/36 subject counts: all correct against the files.
- Changed the 104-001 C1D1 time to before first dose and re-ran: baselines and some first dates move and worst grades do not, as the message says.
- Scanned every grade 3-4 result against its neighbouring draws and the rest of its panel: 103-004 platelets fit the 'isolated value' pattern but are not in the message.
- Looked at page images of SUMMARY, SUBJECT and RESULTS: readable, no overlaps.

Inspector 2:

- Wrote my own grader from rules v1.1 and compared every RESULTS row (6,353 March; 5,307 February) on grade, emergent flag, period, study day, baseline flag, value used and ranges: no differences.
- Compared every SUBJECT row (216 March, 184 February), all 18 SUMMARY terms with percentages, and the March LIVER draws (8 rows): all agree.
- Re-ran the submitted program on the March pair: the workbook it wrote has the same cell values as the one handed in, and the README row counts are right.
- Ran it on pandas 3.0.5 and 2.3.3: the same row counts on both.
- Ran faulty inputs: unknown unit, Excel-style date, text result, swapped files, mismatched dates, wrong file name, missing output folder. Each stopped with a clear message and wrote no workbook.
- Ran a missing first dose time, a subject missing from exposure and an unknown comment code: each gave a CHECK line as described.
- Unknown test code: read the check in the code and it looks right, but I did not get a completed run of that case.
- Checked the message's facts on 105-001, 101-006, 201-006, 101-007, 103-004 and 105-004 against the lab files: all correct.
- Moved the 104-001 C1D1 draw to before first dose and regraded: baselines and some first-reached dates change, worst grades do not, as the message says.
- Looked at sample page images of SUMMARY, SUBJECT and RESULTS: readable, with no cut-off values.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. March population: 38 subjects have a first dose date; 36 have on-treatment results, so N = 36 for all 18 terms. 105-005 and 201-007 have only pre-dose labs so far. 7 screen failures are excluded.
   - The work **agrees**
2. March current results after keeping the highest revision per accession and test: 5,300 for dosed subjects; 60 are cancelled (15 of them the withdrawn 105-004 C2D15 draw), 8 potassium results are ungraded for moderate hemolysis, and 2 calcium results are ungraded for lack of albumin. RESULTS has 6,266 graded result-by-term rows plus the ungraded ones.
   - The work **agrees**
3. March worst treatment-emergent grades, subjects at grade 1/2/3/4: anemia 14/7/1/0; WBC 9/13/3/0; neutrophils 4/9/6/4; lymphocytes 12/8/0/0; platelets 17/6/2/1; hypokalemia 3/0/1/0; hyperkalemia 0/1/0/0; hyponatremia 4/0/1/0; hypernatremia none; hypoalbuminemia 15/3/0/0; hypocalcemia 2/0/0/0; hypercalcemia 1/0/0/0; hypomagnesemia 7/1/0/0.
   - The work **agrees**
4. March chemistry terms relative to ULN or baseline, grade 1/2/3/4: ALT 13/3/2/0; AST 16/1/2/0; ALP 6/0/0/0; bilirubin 12/4/0/0; creatinine 1/1/0/0. SUBJECT therefore has 216 rows.
   - The work **agrees**
5. March: 15 subjects have any grade 3 or higher result. Neutropenia is the most frequent at 10 of 36 (27.8%). Grade 4 occurs in five subjects: neutrophils in 101-002, 101-008, 103-001 and 202-005, and platelets in 201-006.
   - The work **agrees**
6. March LIVER lists 8 draws in 5 subjects: 101-006 (7 Jan 2026), 102-004 (15 Dec 2025, 12 Jan 2026), 102-005 (19 Dec with bilirubin 2.58 x ULN on 24 Dec; 24 Dec 2025), 105-001 (15 Jan, 25 Feb 2026), 201-004 (9 Jan 2026). 103-002 has ALT above 3 x ULN but no qualifying bilirubin.
   - The work **agrees**
7. Special baselines: 104-001 C1D1 was drawn at 13:40 after a 10:15 dose, so it is on treatment and screening is baseline; its screening potassium is hemolyzed, so potassium has no baseline. 105-003 has no magnesium baseline. 103-001 C1D1 has no time and counts as pre-dose.
   - The work **agrees**
8. Same program, unedited, on February: 35 dosed, N = 34 for the five hematology terms and 35 for the rest; neutrophils 4/6/6/3; 12 subjects with grade 3 or higher; LIVER has 7 draws in the same 5 subjects (no 25 Feb draw for 105-001).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
