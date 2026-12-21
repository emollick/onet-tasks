# Write a monthly survey cleaning and scoring program

[All jobs](../../../README.md) › [Science](../../README.md) › [Social Science Research Assistants](../README.md) › everyday assignment for O\*NET task 12963

> **O\*NET task:** Design and create special programs for tasks such as statistical analysis and data entry and cleaning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that cleans, checks and scores a coaching study's monthly survey files, run it on the September files, and write instructions for the colleague taking over. |
|:---|:---|
| Employer (invented) | White River Works of Central Indiana, Indianapolis, IN |
| To hand over | Python or R program, its three output files, and a one-page instruction sheet |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **20 minutes**, so 97.9% of a person's time is saved (three judges: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **White River Works of Central Indiana: Research and Evaluation work queue**
>
> **Ticket:** RE-2297  
> **Opened:** Wednesday, September 2, 2026  
> **Requested by:** Rachel Spencer, Research Manager  
> **Needed by:** Friday, September 11, 2026  
> **Subject:** Monthly cleaning and scoring program for the Family Coaching Study
>
> Hello, and thank you for picking this one up!
>
> Keith Harrison has been cleaning the Family Coaching Study surveys by hand every month. He did it well, but he has moved to another project and the file has outgrown that approach. I'd love for us to have a program that does it.
>
> Please write one that reads the monthly pull (two online exports, the paper entry workbook and the roster) and produces the clean scored file, the query list and the run log. Ravi Moretti and I have written down all the cleaning and scoring rules, and the codebook has the column names, codes and file layout. The September 1 pull is attached.
>
> Guadalupe Gonzalez will run it from October on. She is comfortable typing a command but doesn't write code, so she should only have to give it the new pull date or folder. Her computer has Python 3 with pandas and openpyxl, and R with tidyverse, readxl and openxlsx. Use whichever you prefer.
>
> Please attach to this ticket:
>
> 1. The program (.py or .R), with comments so one of us can change a rule later
> 2. The three files it produces from the September 1 pull: clean file (.csv), query list (.xlsx) and run log (.txt)
> 3. One page of instructions for Guadalupe (.docx or .pdf)
>
> Ravi will load the clean file straight into his analysis, and Vernon Hudson will send the queries out to the four sites that same week.
>
> Thank you so much. This will make the first week of every month easier for all of us.
>
> Rachel
>
> **Attachments:** FCS_baseline_export_20260901.csv, FCS_followup_export_20260901.csv, FCS_paper_entry_20260901.xlsx, FCS_roster_20260901.csv, FCS_codebook.xlsx, FCS_cleaning_and_scoring_rules_v1.3.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FCS\_baseline\_export\_20260901.csv](inputs/FCS_baseline_export_20260901.csv) · CSV table, 51 KB
- [FCS\_cleaning\_and\_scoring\_rules\_v1.3.docx](inputs/FCS_cleaning_and_scoring_rules_v1.3.docx) · Word document, 40 KB
- [FCS\_codebook.xlsx](inputs/FCS_codebook.xlsx) · Excel workbook, 15 KB
- [FCS\_followup\_export\_20260901.csv](inputs/FCS_followup_export_20260901.csv) · CSV table, 20 KB
- [FCS\_paper\_entry\_20260901.xlsx](inputs/FCS_paper_entry_20260901.xlsx) · Excel workbook, 13 KB
- [FCS\_roster\_20260901.csv](inputs/FCS_roster_20260901.csv) · CSV table, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FCS\_clean\_20260901.csv](output/FCS_clean_20260901.csv) · CSV table, 48 KB
- [fcs\_monthly.py](output/fcs_monthly.py) · Python code, 46 KB
- [FCS\_monthly\_instructions.docx](output/FCS_monthly_instructions.docx) · Word document, 38 KB
- [FCS\_queries\_20260901.xlsx](output/FCS_queries_20260901.xlsx) · Excel workbook, 10 KB
- [FCS\_runlog\_20260901.txt](output/FCS_runlog_20260901.txt) · text, 3 KB

FCS\_monthly\_instructions.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FCS_monthly_instructions.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rachel, the monthly program is ready, along with the September 1 clean file, query list, run log and a one-page guide for Guadalupe. I wrote the program in Python. She types `python fcs_monthly.py 20261001`, or gives it a folder.
>
> **September 1 results**
> - 394 responses were read and 345 kept: 270 baseline and 75 follow-up. The counts add up for each wave and source.
> - There are 54 queries, between 13 and 14 for each site.
> - I recalculated the clean file separately and it matched in every cell. I also ran made-up October pulls with ties, odd answers, and missing files and columns.
> - I couldn't test it on a Windows computer, so please have Guadalupe do the September practice run in the guide before October.
>
> **Before the files go out**
> - **Ravi:** Three people on the roster withdrew consent (FCS-1072, FCS-1100 and FCS-1267), two of them on August 31. They aren't in any of the new files, but Keith's earlier clean files may still include them.
> - **Vernon:**
>   - FCS-10733 (Q01) and FCS-1073 (Q07) look like the same person. The site and birth year match, so one answer may settle both. The rules say not to guess, so the program left them apart.
>   - FCS-1142, FCS-1162 and FCS-1166 each have two baselines that disagree on gender and household size. The earlier one was kept, as the rules say, but please ask the sites which is right.
>
> **Where the rules were silent**
> - **Roster problems:** A repeated ID, or a missing or unknown status, site, arm or birth year stops the run. Otherwise, data from someone who withdrew could slip through.
> - **Unreadable survey dates:** The response stays in with a blank date and is listed as Q09. There were none this month.
> - **Hours typed as 77:** These are treated as "prefer not to answer", following the codebook, although 77 is also a valid number of hours. There were none this month.
>
> **Question for you**
> - Who will enter the sites' corrections? Each run starts again from the pull, so a fix has to go into the roster, the paper workbook or the survey platform. Otherwise the same query comes back every month. Online answers are the ones most likely to be missed.
>
> Files are in output/:
> - fcs_monthly.py
> - FCS_clean_20260901.csv
> - FCS_queries_20260901.xlsx
> - FCS_runlog_20260901.txt
> - FCS_monthly_instructions.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, reproduces the submitted data and log, and follows the written rules. Scores I recalculated matched, the site questions are clear, and the one-page instructions suit someone who does not write code.
- **Nothing** (counts). The program runs and reproduces the files handed in. The checked scores, pay figures and paper entries follow the written rules, the counts add up, and the one-page instructions suit someone who does not write code.
- **Nothing**. I reran the program on the September files: the clean file and run log matched exactly. It follows the written rules, the query list is clear enough to send, and the one-page instructions suit someone who doesn't code.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program runs from one typed date, follows the written cleaning and scoring rules, and reproduces the three delivered files exactly. The counts, scores and site queries hold up against the source files, the one-page instructions are clear, and no mistakes were found.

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
| What it does best | It applies every written cleaning and scoring rule correctly, including the traps, and gives the sites plain, specific requests they can act on. | The program applies every written cleaning and scoring rule correctly, including the hidden traps, and reproduces its delivered files exactly when rerun. | The program applies every written rule correctly, reproduces its outputs exactly when rerun, and stops with plain messages when a file is wrong. |
| What holds it back | The program is long, so a non-programmer changing anything beyond the settings section would need care. | The script is long and fairly dense, so a research manager changing unusual logic beyond the settings section would need some care. | The program is long, and the handover leaves small interpretation choices, such as unreadable dates, in code comments rather than telling Rachel directly. |
| Why this grade | I reran the program: the clean file and log matched exactly. Pay, dates and differing answer codes are handled correctly, counts add up, and the one-page instructions suit someone who doesn't code. Most professionals would miss something here. | The program runs with one typed date, handles messy pay, dates and differing answer codes correctly, and its counts add up. Queries tell sites exactly what to send, and the one-page guide suits a non-programmer. | I reran it and got the same clean file and log. Tricky pay, coding and duplicate cases are handled correctly, queries tell sites exactly what to send, and the one-page guide suits a non-programmer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The program runs, follows the written rules and reproduces the clean file exactly. But ten requests about to go to sites could prompt late repeat surveys, and seven of those would be wrongly recorded as starting-point data.
  - Reword the unfinished-survey requests in the program: no new starting surveys months late, and follow-ups only within 240 days. Then rerun it to replace the query list. (15 minutes)
- **20 minutes** (counts). The program runs, follows the rules and gives a sound data file. But ten queries, due out this week, ask sites for new surveys, and months-late starting answers would mislead the study.
  - Reword the program's request about unfinished surveys so sites don't collect late starting surveys, and state the follow-up deadline, then rerun to replace the query list. (20 minutes)
- **20 minutes**. The program runs, and the clean data and counts held up when checked. But the query list goes straight to sites, and ten rows ask for new surveys, mostly starting ones months late, which could contaminate the study.
  - Reword the unfinished-survey query in the program so sites don't collect late starting surveys and follow-ups show their last valid date, then rerun and check the ten rows. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. All ten unfinished-survey queries tell sites to have the participant complete a new one. Seven are starting surveys from months ago, so new answers would not be true starting points. The three follow-up rows omit the 240-day limit, already past for FCS-1065. *(reasoning or advice)*

The verdict: The program runs, follows the written rules, and its clean file, counts and scores are correct, with a clear one-page guide. Before the queries go out, fix the ten that ask sites to collect new surveys, which could put late starting surveys into the study.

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
| What it does best | The program applies every written cleaning and scoring rule, reproduces its own files exactly, and gives counts that add up for each wave and source. | The program runs from just a date, follows the written rules closely, and produces a correct scored file with counts that add up. | The program follows the written rules closely, reruns to identical clean data and log, and stops with plain messages when files are wrong. |
| What holds it back | Queries for unfinished surveys tell sites to have people complete a new one, even for baselines months old or follow-ups past the 240-day limit. | Unfinished-survey queries tell sites to have people complete a new one, even starting surveys months late, without warning about timing. | Ten unfinished-survey queries invite sites to collect new surveys, though late baselines are not true starting points and one follow-up window has already closed. |
| Why this grade | The program runs from a date, follows the rules, and produces usable files with a clear one-page guide. The wording on ten unfinished-survey queries needs fixing before sending, but the data and program are sound. | I re-ran the program and rechecked the scores and pay conversions; all held up. The guide is clear and the message flags real problems. Ten query lines need rewording before sending, which is a quick fix. | The program works, the clean data follow the rules, and a non-coder could run it from one page. Ten query notes need rewording before they go to sites, but that is a quick fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the clean file independently from the rules and codebook: 345 rows and all 51 columns match with no cell differences, and the column order matches the codebook.
- Rebuilt the query list independently: all 54 queries match on code, response ID and variable.
- Re-ran the submitted program on the September 1 pull: the clean file and run log came out byte-identical to those handed in.
- Run log counts add up for each wave and source, and the query totals by code and by site are correct.
- Ran October-dated pulls by date and by folder, re-ran the same month, and tried a bad date, a missing file, a missing column, a missing tab, an empty tab and a bad roster status: each worked or stopped with a clear message.
- Tried about 50 hours and pay wordings and 10 study ID forms: conversions were correct, and unreadable values were listed, not guessed.
- Checked the message's claims (withdrawn IDs and dates, the FCS-10733/FCS-1073 match, the three baseline pairs that disagree): all true.
- Read the instructions page and page 1 of the query list as images: the instructions fit on one page and nothing was cut off.
- Simulated a site acting on the Q03 wording with a late baseline: the program accepted it as a true baseline.

Inspector 2:

- Wrote my own version of the v1.3 rules and codebook and compared it with the clean file: 345 rows, 51 columns in codebook order, 0 cell differences.
- Rebuilt the query list independently: 54 queries, the same code, response ID and variable on every row.
- Re-ran fcs\_monthly.py on the September 1 pull: the clean file and run log came out byte-identical to those handed in.
- Checked the run log: the counts add up for each wave and source, and the totals by code and by site match the query list.
- Read every raw hours and pay entry against its cleaned value: ranges, weekly, monthly and yearly conversions, missing words and limits are all right.
- Tried about 75 made-up hours, pay and study ID wordings: values were read correctly, or blanked and listed as Q06, and five-digit IDs were refused.
- Ran the pull renamed to October 1 by date, by dashed date and by folder: all worked, and results went to the new folder.
- Removed a file, renamed a roster column and an export column, and gave a date with no files: each run stopped and named the problem, with no files written.
- Checked the message's facts (three withdrawals and their dates, FCS-10733 and FCS-1073, the three pairs of baselines that disagree, 13 to 14 queries per site): all true.
- Looked at the instructions page and the first three query list page images: the guide fits one page, the text is readable, nothing is cut off, and the steps match how the program behaves.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Flow of responses: 394 read (baseline 263 online + 41 paper; follow-up 85 online + 5 paper). Removed in order: 12 previews/tests, 7 no consent, 5 not on roster, 4 from people who withdrew consent, 13 unusable partials, 8 duplicates. Kept: 345.
   - The work **agrees**
2. Clean file: 345 rows and 51 columns; 270 baseline (232 online, 38 paper) and 75 follow-up (71 online, 4 paper); 272 different people. No FCS-1072, FCS-1100 or FCS-1267 (roster status R). FCS-1O04 is read as FCS-1004.
   - The work **agrees**
3. Query list: 54 rows: Q01 5, Q02 8, Q03 10, Q04 5, Q05 3, Q06 10, Q07 2, Q08 4, Q09 7.
   - The work **agrees**
4. PHQ-8: baseline export items must be shifted from 1-4 to 0-3; follow-up and paper are already 0-3. Baseline: 264 scored, mean 5.39, 55 at 10 or more. Follow-up: 73 scored, mean 4.60, 12 at 10 or more. Prorated with 1-2 items missing: 32 baseline, 11 follow-up.
   - The work **agrees**
5. Food security: baseline 258 scored (140 high or marginal, 67 low, 51 very low); follow-up 71 scored (37, 25, 9). fs3a counts only at 3 or more days.
   - The work **agrees**
6. Brief Resilience Scale with items 2, 4, 6 reversed: baseline 263 scored, mean 3.42 (3.415); follow-up 75 scored, mean 3.50.
   - The work **agrees**
7. Hourly pay: 166 baseline values, mean \$16.67; 47 follow-up values, mean \$16.89. Examples at 40 hours: \$640/week = 16.00, \$2,600 a month = 15.00, 35,360/yr = 17.00. FCS-1101 (\$600/week, hours 'varies') gives two Q06 rows.
   - The work **agrees**
8. Follow-up timing: 69 in window; 4 outside (FCS-1066 136 days, FCS-1043 143, FCS-1005 251, FCS-1022 263); 2 with no kept baseline (FCS-1050, partial only; FCS-1073, whose baseline was typed as FCS-10733 and is held out).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
