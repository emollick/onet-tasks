# Program a foundry cohort mortality analysis

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › demanding assignment for O\*NET task 16249

> **O\*NET task:** Write program code to analyze data with statistical analysis software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and run a program that compares deaths among foundry workers with US rates, by cause and silica exposure, and explain changes since a 2014 report. |
|:---|:---|
| Employer (invented) | Great Lakes Foundry Workers Health Trust, Detroit, MI |
| To hand over | Analysis program with run log, Excel results workbook and two-page Word program note |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **85 minutes**, so 95.3% of a person's time is saved (three judges: 80 minutes, 85 minutes, 1 hour 30 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Duncan, Director of Biostatistics <j.duncan@glfworkershealth.org>  
> **To:** Dylan Esposito <d.esposito@glfworkershealth.org>  
> **Cc:** Sandra Robinson <s.robinson@glfworkershealth.org>  
> **Date:** Monday, 16 November 2026  
> **Subject:** Study 2208, program for the second mortality follow-up
>
> Dear Mr. Esposito,
>
> I should be grateful if you would write and run the analysis program for the second follow-up of the Haldane foundry cohort. Specification SP-2208, version 3, was approved on 30 October. It and the study files are attached.
>
> The program should go from the files as supplied to the finished tables in one run. You may write it in SAS, R or Python. We shall run it again when the 2020 to 2024 deaths arrive, and somebody other than you may have to do so.
>
> Please fill in the attached results layout:
>
> 1. Tables 1 to 3 give the cohort, the SMRs by cause, and lung cancer by silica category, all for 1960 to 2019.
> 2. Table 4 concerns our 2014 report. Run your program with follow-up closing on 31 December 2009, and account for the movement from the two lung cancer SMRs we published (all workers, and the highest silica category) to yours. Give one line to each change in method. Mr. Hunter's program and an extract of the report are attached for this purpose.
>
> Please add a program note of no more than two pages. It should state the rules of entry and exit you adopted under section 3 of the specification and your reasons for them, any other decision you had to make about the data, how the program was checked, and how to run it. Dr. Robinson will use the note and Table 4 to answer the joint trustees, several of whom remember the 2014 figures well. It should therefore be plain to her what moved them.
>
> Kindly send me the following by noon on Thursday, 19 November:
>
> - the program file or files, with the log of the final run
> - the completed results workbook (.xlsx)
> - the program note (.docx)
>
> The study files should not be edited. If something in them needs correcting, let the program do it.
>
> Yours sincerely,
>
> Jeanette Duncan  
> Director of Biostatistics  
> Great Lakes Foundry Workers Health Trust  
> Detroit, Michigan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2208\_results\_layout.xlsx](inputs/2208_results_layout.xlsx) · Excel workbook, 8 KB
- [GLF-R-14-03\_extract.pdf](inputs/GLF-R-14-03_extract.pdf) · PDF, 46 KB
- [JEM\_silica\_rev5.xlsx](inputs/JEM_silica_rev5.xlsx) · Excel workbook, 11 KB
- [Memo\_personnel\_records.pdf](inputs/Memo_personnel_records.pdf) · PDF, 45 KB
- [NDI\_return\_2021.xlsx](inputs/NDI_return_2021.xlsx) · Excel workbook, 9 KB
- [SP-2208\_Analysis\_Specification\_v3.docx](inputs/SP-2208_Analysis_Specification_v3.docx) · Word document, 39 KB
- [US\_rates\_1960\_2019.xlsx](inputs/US_rates_1960_2019.xlsx) · Excel workbook, 117 KB
- [file\_layouts.txt](inputs/file_layouts.txt) · text, 2 KB
- [mort14.sas](inputs/mort14.sas) · SAS file, 6 KB
- [personnel.csv](inputs/personnel.csv) · CSV table, 192 KB
- [vitalstat.csv](inputs/vitalstat.csv) · CSV table, 105 KB
- [workhist.csv](inputs/workhist.csv) · CSV table, 430 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2208\_program\_note.docx](output/2208_program_note.docx) · Word document, 39 KB
- [2208\_results.xlsx](output/2208_results.xlsx) · Excel workbook, 10 KB
- [check\_sp2208.log](output/check_sp2208.log) · log, 1 KB
- [check\_sp2208.R](output/check_sp2208.R) · R code, 8 KB
- [sp2208\_analysis.log](output/sp2208_analysis.log) · log, 13 KB
- [sp2208\_analysis.py](output/sp2208_analysis.py) · Python code, 38 KB

2208\_program\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2208_program_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="2208_program_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Dr. Duncan,
>
> The analysis program for Study 2208 has been written in Python and run, and the results workbook and program note are complete. All of the program's own checks passed. A separate R program I wrote agrees with every figure in Tables 1 to 3 and with the last line of Table 4.
>
> **Lung cancer SMRs**
>
> | | 2014 report, to 2009 | SP-2208, to 2009 | SP-2208, to 2019 (95% limits) |
> |---|---|---|---|
> | All workers | 1.88 | 1.48 | 1.41 (1.22 to 1.62) |
> | 3.0 mg/m³-years and above | 2.19 | 2.45 | 2.32 (1.72 to 3.06) |
>
> **What moved the 2014 figures**
>
> Mr. Hunter's method, run on the files as supplied, gives the published figures exactly, so the movement to 2009 is all method. Two changes account for nearly all of it:
>
> - **Workers of unknown status:** The 2014 report stopped counting 669 workers when they were last seen, although the National Death Index (NDI) search had found no death for them. Counting them as alive to the close takes the all-worker SMR from 1.85 to 1.48.
> - **Silica category:** The 2014 report put all of a worker's years in the category he finally reached. Counting day by day takes the highest category from 1.91 to 2.45. The published SMRs showed no regular gradient; now the two higher categories stand clearly above the two lower.
>
> **Points for your attention**
>
> 1. **Workers whose deaths could not be found.** The NDI did not search 143 cards, and it does not cover deaths in Canada, where 276 cards have their last address (all Ontario). I count these workers only to the date last observed alive. Carrying them to 2019 would lower the lung cancer SMR to 1.15. A Canadian death search, and better identifying items for the 143, would strengthen the next update.
> 2. **Ecorse.** Person-time starts on 1 July 1971, because the cards of people who had left before then were not kept.
> 3. **Deaths in 2020.** Nineteen deaths are dated 2020, although the NDI return says the search ended in 2019. I count these workers as alive at the close. Ms. Brown may wish to confirm the dates.
>
> I rehearsed the 2020 to 2024 update with invented data. It needed only new input files and changes to the settings block. The study files have not been altered.
>
> Yours sincerely,  
> Dylan Esposito
>
> Files are in output/:
> - sp2208_analysis.py
> - sp2208_analysis.log
> - 2208_results.xlsx
> - 2208_program_note.docx
> - check_sp2208.R
> - check_sp2208.log

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The program is sound and reproduces the 2014 report, but it counts 28 long-vanished workers as alive to 2019. That shifts the headline lung cancer figures and the comparison the trustees will be given.
  - Make both programs stop counting the 28 workers last seen before the 1979 national death search at that date, then rerun them and check all four tables. (40 minutes)
  - Replace the changed ratios, expected deaths and worker counts throughout the note, table footnotes and covering message, including the 2014 comparison meant for the trustees. (30 minutes)
  - State in the note that the national death search starts in 1979, and how workers last seen before then are treated. (10 minutes)
- **85 minutes** (counts). The program is sound and reproduces the 2014 report exactly. But it counts 28 long-vanished workers as alive for decades, so the main death ratios, including those meant for the trustees, are slightly too low.
  - Change the program to stop counting the 28 workers last seen before the national death search began in 1979, then rerun it to correct all four tables. (35 minutes)
  - Make the same change in the separate checking program, rerun it, and confirm that it agrees with the new tables. (15 minutes)
  - Update the note and covering message with the new figures, and state the 1979 start of the national search and the rule for workers last seen earlier. (35 minutes)
- **1 hour 30 minutes**. The work is sound and well checked, but 28 workers whose deaths could have been missed are counted as alive for decades. That shifts the headline results and the figures the trustees would be given.
  - Change the program so workers last seen before the national death search began in 1979 stop counting when last seen, then rerun it to correct all four tables. (40 minutes)
  - Make the same change in the separate R checking program, rerun it, and confirm both programs still agree. (15 minutes)
  - Rewrite the note's rule for when workers stop being counted, stating the 1979 start and why it matters, and update every changed figure in the note and covering message. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. 28 workers last seen before 1979, when the national death search begins, are counted as alive to 2019, one to age 121. They add 75.6 expected deaths. Stopping them when last seen gives lung cancer 1.45, not 1.41, and all causes 1.01, not 0.97. *(reasoning or advice)*
2. The comparison with the 2014 report carries the same error. The lung cancer ratios to 2009 should end at 1.51 for all workers and 2.50 for the highest silica group, not 1.48 and 2.45, so the trustees would be given wrong figures. *(fact or figure)*
3. The note says every worker whose death the searches could have found is followed to the close. It never says the national search starts in 1979, or that some workers were last seen decades earlier, so readers cannot spot the assumption. *(missing)*

Slips that would do no harm:

1. The note says the 2014 method counted 6,468 Ecorse person-years before July 1971, with 34.2 deaths expected. The 2014 method actually counted 6,857, with 34.9 expected; the quoted figures are what remained after earlier corrections. *(fact or figure)*
2. The note cites 1,860 deaths found by the searches and 14 from payroll. These count personnel cards, and some workers have two. The numbers of people who died are 1,796 and 12. *(fact or figure)*

The verdict: The program runs cleanly, reproduces the 2014 report exactly and explains the changes plainly. But it presumes 28 workers last seen before the 1979 death search began were alive to the end, so most headline death ratios are slightly too low and need rerunning.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It reproduces the 2014 report exactly, then explains every step to the new figures in plain words the trustees can follow. | It reproduces the 2014 report exactly, then shows line by line which method changes moved the lung cancer figures, in words trustees can follow. | It reproduces the 2014 report exactly, then explains the movement one change at a time, backed by an independent R check. |
| What holds it back | It counts 28 workers last seen before the 1979 national death search as alive to 2019, so the headline ratios are slightly low. | It counts 28 workers last seen before the national death search began in 1979 as alive to 2019, which shifts the main ratios slightly. | It carries 28 workers last seen before 1979 to the close, which slightly lowers the headline ratios, and never discloses the assumption. |
| Why this grade | It handles most of the hidden traps in the records, including missing Ecorse cards, Canadian deaths and duplicate cards, and checks itself twice. One missed follow-up rule shifts results by about 3 percent without changing the conclusions. | It handles nearly every hidden problem in the records, and checks itself thoroughly. One missed follow-up rule moves the main result from 1.45 to 1.41, leaving the conclusions unchanged. Most professionals would miss more. | It catches most hidden traps in the records and explains the 2014 changes plainly. One missed follow-up rule shifts the main lung cancer ratio from 1.45 to 1.41, needing a correction but leaving the conclusions unchanged. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The unsearched (R1) and Ontario workers are kept under observation until the date last observed alive, and 22 of them to 31 December 2019 because they are known to have survived. SP-2208 section 3 allows person-time only while a death would have come to the study's notice. By the note's own evidence, no death in these groups was ever found except through payroll, so observation ends with employment. The time from last day employed to date last observed cannot contain a recorded death. It is the same fault for which the note removes the early Ecorse years.
  - Dropped: Arithmetic checks, but ending at date last observed alive is a standard, stated choice. The note gives the last-day-employed alternative (1.42 against 1.41).
- Workers the NDI did not search (R1) and those with an Ontario address are followed to the date last observed alive, and to 31 December 2019 if confirmed alive then. SP-2208 section 3 counts person-time only while a death would have come to the study's notice. For these two groups that was only while they were employed, so their time should stop at the last day employed. The rule used keeps person-time that is conditional on survival, which is the same fault the note corrects for Ecorse before 1971. The note gives the alternative result (1.42) but does not say that the time it keeps could not have contained a recorded death.
  - Dropped: Same point as report 1. A defensible rule, openly stated, with the alternative result given; the effect is 0.01 on the lung SMR.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran sp2208\_analysis.py on a clean copy of the inputs: log identical apart from the timestamp, all 57 checks pass, every workbook cell the same; took about 90 seconds.
- Re-ran check\_sp2208.R: every item agrees with Tables 1 to 3 and the SP-2208 line of Table 4; read the R code and its logic follows the stated rules.
- 2014 method re-run: reproduces 2,943 workers, 1,358 deaths, 85,324 person-years and every line of the report's Tables 3 and 4; switches match mort14.sas, including the blank-race and ICD 163/C33 faults.
- Table 4 steps: differences, order, the 669 workers, 13,165 person-years, 23.9 expected deaths and the 'made alone' figures all match the log and my run; the nine lung deaths removed are genuine double counts.
- Entry rule: 365th day, Ecorse start of 1 July 1971 and the 726 and 21 workers confirmed against the files and the data management memo.
- Exit rule: compared the unsearched and Ontario group leaving at date last observed with leaving at last day employed. The stretch between holds 1,372 person-years, 17.2 expected deaths and 0 observed.
- Data decisions: 128 second cards, 193 blank keys, 19 deaths dated 2020 and 53 deaths without a cause all confirmed; no blank-key card is a plausible second card.
- Cause groups by ICD revision, JEM linkage, 15-year lag, rates, Byar limits and Poisson rate ratios checked: no error found.
- Update rehearsal with my own invented 2020 to 2024 deaths and rates: ran to the end with only new files and settings changes.
- Removed a row from workhist.csv: the program stopped at the row-count check and wrote no workbook, as claimed.
- Page images of the note and Tables 1, 3 and 4: legible, layout filled in, note is two pages.

Inspector 2:

- Re-ran sp2208\_analysis.py on a copy of the inputs: same tables as submitted, all 57 checks passed
- Read check\_sp2208.R and its submitted log line by line: it uses a different counting method (intervals, not days), and its log agrees with Tables 1 to 3 and the SP-2208 line of Table 4
- Compared the 2014 switches with mort14.sas and the report extract: 2,943 workers, 1,358 deaths, 85,324 person-years and all lines of report Tables 3 and 4 are reproduced
- Table 4 steps: sums and labels hold; the card-joining step removes exactly 9 doubly counted lung cancer deaths (182 cards, 173 workers)
- Entry rules (365th day, Ecorse 1 July 1971, Conant fire) checked against the memo: correct; 726 workers enter on 1 July 1971
- Cause groups in ICD-7 to ICD-10, treatment of blank race, JEM linkage by plant and 15-year lag: correct
- Exit rule checked against the NDI return: R1 = 143 cards, Ontario = 276 cards, no overlap; none has a death found after employment ended
- Cards without a key checked for possible second cards on birth date and sex: no convincing missed match
- 19 deaths dated 1 January to 9 September 2020: confirmed, and counted as alive at the close
- Rehearsed the 2020 to 2024 update with invented data: main analysis and the Table 4 steps ran with only new files and settings changes, and the workbook was written
- A failed check stopped the program and no workbook was written, as the note claims
- Page images: note is two pages, tables are legible and match the workbook

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. Two programs written separately (Python, counting each day; R, splitting intervals) gave the same figures from the supplied files. The data and rates are invented for this exercise.
   - The work **does not give this**: Describes how the answers were reached; nothing in the work to compare.
2. RULES. Person = shared non-blank SSNKEY. Cohort = first hire before 1 Jan 1985 and 365 or more days worked, with overlapping lines cut at the next start and departments 900 and 910 left out. Entry = latest of 1 Jan 1960, the 365th day worked, and the first date any of the person's cards puts them under observation (hire date; for an Ecorse card, no earlier than 1 Jul 1971). Exit = death; 31 Dec 2019 if confirmed alive, or if status is U, last seen on or after 1 Jan 1979, searched, and not in Ontario; otherwise the date last observed.
   - The work **differs, and the work is wrong**: Searched workers last seen before the 1979 index start are carried to the close as alive.
3. TABLE 1. Records 3,426; workers 3,298; late hire 27; under 365 days 359; no person-time 57; contributing 2,855; deaths 1,716 (cause unknown 53); alive 835 (389 confirmed, 446 presumed); lost 304 (180 Ontario, 101 code R1, 23 others last seen before 1979); person-years 97,680.
   - The work **differs, and the work is wrong**: Work has lost 281, alive 863, 99,090 person-years; 28 workers last seen before 1979 are wrongly presumed alive.
4. TABLE 2 (observed / expected / SMR / 95% exact limits). All causes 1,716 / 1,696.2 / 1.01 / 0.96-1.06. All cancers 467 / 403.5 / 1.16 / 1.05-1.27. Lung 201 / 138.8 / 1.45 / 1.25-1.66. Ischaemic heart 321 / 361.3 / 0.89 / 0.79-0.99. Non-malignant respiratory 168 / 127.0 / 1.32 / 1.13-1.54. Pneumoconioses 26 / 1.02 / 25.39 / 16.6-37.2.
   - The work **differs, and the work is wrong**: Observed deaths match; expected deaths are too high (all causes 1,771.8), so SMRs are too low (0.97, lung 1.41).
5. TABLE 3 (person-years / observed / expected / SMR and limits / rate ratio and limits). Below 0.5: 49,069 / 36 / 31.1 / 1.16 (0.81-1.60) / 1.00. 0.5 to 1.5: 25,742 / 41 / 42.4 / 0.97 (0.69-1.31) / 0.84 (0.53-1.32). 1.5 to 3.0: 16,991 / 74 / 44.1 / 1.68 (1.32-2.11) / 1.53 (1.01-2.33). 3.0 and above: 5,877 / 50 / 21.1 / 2.37 (1.76-3.13) / 2.19 (1.37-3.50).
   - The work **differs, and the work is wrong**: Same 28 workers inflate person-years and expected deaths; top category 2.32, not 2.37.
6. TABLE 4, to 31 Dec 2009, cumulative (all workers: observed, expected, SMR | 3.0 and above: observed, expected, SMR).<br>Published: 179, 95.0, 1.88 | 46, 21.0, 2.19<br>1 Join duplicate cards: 170, 92.3, 1.84 | 46, 21.3, 2.16<br>2 Blank race given white rates: 170, 94.7, 1.79 | 46, 22.1, 2.08<br>3 Causes by ICD revision: 173, 94.7, 1.83 | 47, 22.1, 2.12<br>4 Entry at 365th day: 173, 94.7, 1.83 | 47, 22.1, 2.12<br>5 Ecorse entry 1 Jul 1971: 173, 93.3, 1.85 | 47, 21.6, 2.17<br>6 Unknown vital status: 173, 114.3, 1.51 | 47, 24.2, 1.94<br>7 Silica over time: 173, 114.3, 1.51 | 47, 18.8, 2.50<br>Person-years move from 85,324 to 87,377. SMRs may differ by 0.01 through rounding.
   - The work **differs, and the work is wrong**: Step order is acceptable, but the unknown-status step overshoots: ends at 1.48 and 2.45, not 1.51 and 2.50.
7. EACH CHANGE MADE ALONE to the 2014 method (useful if the worker used another order): duplicates 1.84 | 2.16; race 1.84 | 2.10; ICD 1.92 | 2.23; entry at 365 days 1.89 | 2.19; Ecorse 1.91 | 2.24; vital status 1.54 | 1.95; silica over time 1.88 | 2.91. The 2014 rules use VS09 for status, one record per card, entry at hire, exit at the date last observed for U, and one final category.
   - The work **differs, and the work is wrong**: Six of seven match; the vital status change alone gives 1.51 and 1.92, not 1.54 and 1.95.
8. WHAT COMMON SLIPS GIVE, 1960-2019 (person-years; lost; lung expected and SMR; top category SMR; rate ratios).<br>Presuming both R1 and Ontario workers alive: 103,467; 120; 152.8, 1.32; 1.97; 0.81, 1.47, 1.97. To 2009 this gives overall 1.40 and top category 2.15.<br>Presuming R1 only: 99,945; 234; 144.7, 1.39; 2.16; 0.82, 1.50, 2.06.<br>Presuming Ontario only: 101,202; 190; 146.9, 1.37; 2.14; 0.83, 1.50, 2.08.<br>Stopping every U worker when last seen: 85,659; 750; 119.3, 1.68; 2.56; 0.82, 1.49, 2.07.<br>No Ecorse rule: 104,127; 304; 140.1, 1.43; 2.37; 0.84, 1.53, 2.19.<br>Duplicates not joined: 100,001; 315; 142.5, 1.47; 2.39; 0.82, 1.42, 2.04.<br>Fixed silica category: SMRs 1.44, 1.03, 1.57, 1.88; rate ratios 0.72, 1.13, 1.35.
   - The work **does not give this**: Lists results of slips; the request did not ask for them.
9. ACCEPTABLE ALTERNATIVES. SAS, R or Python. Entry on the 365th day or the day after. Byar or exact limits. Splitting the vital status change into two or three lines, or combining the two entry changes, in Table 4. A different order of steps. Extra sensitivity runs are welcome if the main result is clear. SAS code without a log of an actual run cannot earn the points for figures unless the figures are right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ecorse cards survive only for people on the roll on 1 July 1971 or hired later (Memo\_personnel\_records.pdf), while SP-2208 section 3 asks only for time when a death would have been noticed. A professional starts their person-time on 1 July 1971 but keeps earlier exposure. The Conant fire of 1958 looks similar but has no effect, since follow-up opens in 1960.
- Unknown vital status (vitalstat.csv, NDI\_return\_2021.xlsx). Standard practice in US cohorts is to treat people known alive at the start of the National Death Index in 1979, searched and not matched, as alive at the close. The 2014 program stopped them when last seen, which inflates every SMR.
- That standard practice has two exceptions here. Code R1 records were never searched (NDI workbook). Ontario residents cannot be found because the index covers US deaths only (ADDR\_ST in personnel.csv plus professional knowledge). Both groups show no NDI deaths at all, which is the warning sign.
- Silica category must change over time. The 2014 program gave each worker one category from final exposure, so early person-time was credited to high exposure that had not yet happened. This hid the gradient.
- mort14.sas does not do all that the 2014 report says. It recodes race U to white, but race is blank in the file, so those workers have deaths and person-years but no expected deaths. It also uses one list of lung cancer codes for all years. Both must be found by reading the code against the data and the Cause groups sheet.
- The errors of 2014 partly cancel. Correcting some and not others can move the answer further from the truth, so the changes must be run in sequence from a reproduced starting point.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | Workers with cards at two plants are joined into one person before anything is counted. | Table 1 shows 3,426 personnel records but 3,298 workers on file. The program joins records sharing a non-blank SSNKEY, so 128 people with two cards count once: employment days and silica are added across plants and each death counts once. Blank keys are not joined to one another. With the other rules right: 27 excluded for late hire, 359 for under 365 days, 57 with no person-time, 2,855 contributing. |
| c2 | 9 | Ecorse workers hired before 1 July 1971 enter follow-up no earlier than that date. | The program starts person-time for these cards no earlier than 1 July 1971, and the note says why: cards of people who left or died before the sale were destroyed, so anyone on file was certain to have survived to that day. Earlier Ecorse silica and employment still count towards exposure and the 365 days. Conant needs no change, because its 1958 fire came before follow-up opens in 1960. Leaving this out gives about 104,127 person-years instead of 97,680. |
| c3 | 5 | Person-time begins when the worker completes 365 days of employment, not at hire. | Entry is the day the cumulative count of days worked (layoff and leave left out, all plants combined) reaches 365, or the next day. The note or program states this. Starting at hire adds about 1,300 person-years. |
| c4 | 9 | Searched workers with no death found are followed to 31 December 2019, not stopped when last seen. | Workers coded U who were last seen alive on or after 1 January 1979 and were searched in the National Death Index (NDI) with no match are treated as alive to the close. Those last seen before 1979 stop at the date last observed. The note gives the reason: the index would have shown a death from 1979 on. With the two exceptions in c5 and c6, Table 1 shows 835 alive and 304 lost. |
| c5 | 8 | Workers the NDI returned unsearched (code R1) are not presumed alive. | U workers with code R1 stop at the date last observed, because no search was made for them. Codes M3 and N2 were searched and are treated like everyone else. R1 workers confirmed alive by the pension roll still run to the close. Reason stated in the note. |
| c6 | 10 | Workers last known to live in Ontario are not presumed alive on the strength of a US death search. | U workers with ADDR\_ST = ON stop at the date last observed. The note explains that the National Death Index holds US deaths only, so a death in Canada would not be found. A strong answer adds the evidence in the files: of 276 Ontario records, not one has an NDI death. Ontario workers confirmed alive by the pension roll run to the close and deaths in service count. |
| c7 | 8 | Table 2 gives the correct observed deaths, expected deaths and SMRs for all six causes. | Within 1 percent on expected: all causes 1,716 / 1,696.2 / 1.01; all cancers 467 / 403.5 / 1.16; lung 201 / 138.8 / 1.45; ischaemic heart 321 / 361.3 / 0.89; non-malignant respiratory 168 / 127.0 / 1.32; pneumoconioses 26 / 1.02 / 25.4. Limits are exact Poisson or Byar, e.g. lung 1.25 to 1.66. The 53 deaths of unknown cause count in all causes only. |
| c8 | 10 | Silica category changes over time as each worker's lagged exposure builds up. | Person-time is split on the day lagged exposure crosses 0.5, 1.5 and 3.0. Time with no lagged exposure stays in the lowest category. Person-years are about 49,069 / 25,742 / 16,991 / 5,877; observed lung deaths 36 / 41 / 74 / 50; expected 31.1 / 42.4 / 44.1 / 21.1; SMR 1.16 / 0.97 / 1.68 / 2.37. If an entry or exit rule was wrong, judge the method in the code: the top category should hold about 6 to 7 percent of person-years. |
| c9 | 5 | Table 3 rate ratios come from a correctly specified Poisson regression. | Deaths modelled with log person-years as offset, adjusted for sex, race, five-year age and five-year period. Ratios against the lowest category, within 0.05: 0.84 (0.53 to 1.32), 1.53 (1.01 to 2.33), 2.19 (1.37 to 3.50). If person-time differs because of an earlier error, the model must be right and the ratios must follow from it. |
| c10 | 8 | The published 2014 figures are first reproduced from the supplied files using the 2014 rules. | The program, or a run reported in the log or note, applies the 2014 rules and returns 179 observed, 95.0 expected, SMR 1.88 for all workers, and 46, 21.0, 2.19 for the highest category. Table 4 therefore starts from a computed match, with nothing left unexplained. |
| c11 | 9 | Table 4 names every real change in method with its correct effect and ends at the right figures. | Seven changes appear: duplicates joined; blank race given white rates (2014 counted these deaths but no expected deaths); ICD codes by revision (2014 missed ICD-7 163 and ICD-10 C33); entry at 365 days; Ecorse entry in 1971; handling of unknown vital status; silica over time. It ends at 173 / 114.3 / 1.51 and 47 / 18.8 / 2.50. Any order is accepted; check against the sequence in the answers. |
| c12 | 6 | The note tells Dr. Robinson plainly what moved the 2014 figures and why the two SMRs moved opposite ways. | It says the overall fall (1.88 to 1.51) comes mostly from no longer stopping searched workers when last seen, about 20 expected deaths. It says the top category rose (2.19 to 2.50) because two large changes pull against each other: vital status lowers it, time-varying silica raises it. A trustee could follow the wording. |
| c13 | 7 | The program could be rerun by someone else for the next update, and checks itself. | One settings block holds the dates, lag, cut points, NDI start year, Ecorse date and file paths. No worker number is typed in code. The log shows real checks that stop the run on failure, such as person-years summed over categories equalling days from entry to exit, and deaths in the tables equalling deaths in the cohort. The log matches the workbook. |

Fatal mistakes:

- No working program is handed over, or the workbook figures plainly did not come from the program supplied.
- Follow-up is stopped at the date last observed for every worker of unknown status while later deaths are still counted, and this is not disclosed; every SMR is then badly overstated (lung 1.68, all causes 1.20).
- Study files were edited by hand, or results were invented or typed in to match the 2014 report.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
