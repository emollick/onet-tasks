# Document the DELQ delinquency program for handover

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › everyday assignment for O\*NET task 1269

> **O\*NET task:** Compile and write documentation of program development and subsequent revisions, inserting comments in the coded instructions so others can understand the program.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Comment a Python program that bills employers for late trust fund contributions, and bring its five-year-old program documentation up to the current release without changing how it works. |
|:---|:---|
| Employer (invented) | Drumm Street Benefit Administrators, Inc., San Francisco, CA |
| To hand over | Commented Python source and config file, and a Word program documentation document |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **15 minutes**, so 98.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Folake Snyder, Fund Manager, Bay Counties Floor Coverers Trust Funds  
> **To:** Rachel Berry <rberry@drummstreetbenefits.com>  
> **Cc:** Michelle Kennedy <mkennedy@drummstreetbenefits.com>  
> **Date:** Wednesday, December 9, 2026  
> **Subject:** DELQ: commented source and current documentation, due December 18
>
> Rachel,
>
> Homer Patel takes over maintenance of DELQ for us on January 4. He knows Python well but is new to trust fund contributions. He can't work from what we have. The source has hardly a comment after 2021, and the documentation stops at 1.2.
>
> I need two things.
>
> 1. delq.py and delq.ini commented all the way through, so Homer can follow each routine and see why each rule is there. Correct any old comments that are out of date.
> 2. The program documentation brought up to release 2.6, with the full revision history from 2019 on. It replaces the 1.2 document. Describe the job as it runs at Drumm Street today. Homer will sort out our server himself.
>
> Follow your own standard, PS-07. That is the one in our services agreement.
>
> Do not change what the program does. We are running your copy and ours side by side in January and the output has to match.
>
> Michelle has pulled the files together:
>
> - delq.py and delq.ini, as in production
> - DELQ_Program_Documentation_v1.2.docx
> - DELQ_change_requests.xlsx
> - delq_git_log.txt, every commit with its diff
> - PS-07_Comments_and_Program_Documentation.pdf
> - DELQ_testrun_20261130.zip, the November 30 run with its input and output
>
> Send back delq.py, delq.ini and DELQ_Program_Documentation_v2.6.docx by Friday, December 18.
>
> Folake Snyder  
> Fund Manager  
> Bay Counties Floor Coverers Trust Funds  
> San Francisco

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DELQ\_Program\_Documentation\_v1.2.docx](inputs/DELQ_Program_Documentation_v1.2.docx) · Word document, 42 KB
- [DELQ\_change\_requests.xlsx](inputs/DELQ_change_requests.xlsx) · Excel workbook, 9 KB
- [DELQ\_testrun\_20261130.zip](inputs/DELQ_testrun_20261130.zip) · ZIP archive, 13 KB
- [PS-07\_Comments\_and\_Program\_Documentation.pdf](inputs/PS-07_Comments_and_Program_Documentation.pdf) · PDF, 6 KB
- [delq.ini](inputs/delq.ini) · INI file, 1 KB
- [delq.py](inputs/delq.py) · Python code, 9 KB
- [delq\_git\_log.txt](inputs/delq_git_log.txt) · text, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [delq.ini](output/delq.ini) · INI file, 5 KB
- [delq.py](output/delq.py) · Python code, 24 KB
- [DELQ\_Program\_Documentation\_v2.6.docx](output/DELQ_Program_Documentation_v2.6.docx) · Word document, 56 KB

DELQ\_Program\_Documentation\_v2.6.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DELQ_Program_Documentation_v2.6.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DELQ_Program_Documentation_v2.6.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Folake,
>
> The commented delq.py and delq.ini and the 2.6 documentation are ready, written to PS-07 Rev. C. The program does exactly what it did before.
>
> **Checks**
> - With comments set aside, every statement in delq.py and every setting in delq.ini matches production.
> - On Python 3.11, the commented copy reproduces the November 30 assess.csv, letters.txt and delq.log byte for byte.
> - It also matched the production copy on 45 other run dates and 40 altered payment files.
>
> **Comments**
> - Three old comments in delq.py were out of date, and I corrected them:
>   - LD and interest shown as 10% and 7%
>   - the run on the 26th
>   - 120-byte letter records
> - The version stays 2.6. PS-07 records comment-only edits in the document control table, not in the program header.
>
> **January side-by-side**  
> Give both copies the same input files and the same `--asof` date. Interest is counted to that date, so different dates will not match.
>
> **Things Homer should know**  
> I changed none of these. They are in the documentation, mostly under Known limits.
> - If the run stops on an error, out/ still holds last month's files, including letters.txt. Check the date before anything is sent.
> - If the July rates are not added to rates.csv, DELQ uses the old ones without a warning.
> - A missing input file ends with return code 1. The change log covers only 0, 4 and 8, so I can't tell whether anyone is alerted on a 1.
>
> **Please confirm, Rachel or Michelle**
> - **Carried over from 1.2:** the 4:00 pm CTXTR extract, the arch/yyyymm archive and the letter names. I found nothing newer that changes them.
> - **File paths in delq.ini:** no source says who may change them. I put Application Programming.
> - **Author:** the 2.6 issue names Rachel, since the request came to her, and is dated 12/11/2026.
>
> Files are in output/:
> - delq.py
> - delq.ini
> - DELQ_Program_Documentation_v2.6.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 1 |
| Without it | 25 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The program is unchanged and reproduces the November 30 output exactly. Comments and manual are complete and follow the standard. The rerun steps are slightly loose but state the risk, and one comment is overstated; neither would mislead Homer seriously.
- **Nothing** (the middle answer). The program behaves exactly as before: rerunning November reproduced every output file. Comments and manual are thorough and follow the agreed standard. The rerun steps are slightly awkward, but the manual warns of the risk.
- **Nothing**. The program's instructions are unchanged and it reproduces the November 30 results exactly. The comments and manual are complete and accurate enough to work from. The rerun wording is slightly awkward, but the manual itself warns of the danger.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Rewrite the rerun steps as two cases: reuse the original input, or make a new extract and remove payments dated after the run date; match the error-message instructions.
- **25 minutes** (counts). Rewrite the rerun steps as two cases: original input normally; after a contributions-system correction, a new extract with payments dated after the run date removed. Align the related error-table and known-limits notes.
- **25 minutes**. Rewrite the rerun steps as two cases: reuse the original input, or make a new extract and remove payments dated after the run date; match the related error-message instructions.

**Confirmed mistakes**

Mistakes that matter:

1. The rerun steps conflict when the fault was in the contributions system: step 1 says make a new extract, step 3 says use the original input. They should say how to rerun with corrected data without counting payments received after the run date. *(reasoning or advice)*

Slips that would do no harm:

1. A comment in delq.py says payment rows with an unknown fund code are "never looked at". They are read, can trigger a "payment with no report" warning, and can crash the run if badly formed. They are only left out of the amounts owed. *(fact or figure)*

The verdict: The program is fully commented, behaves exactly as before, and has accurate, complete documentation with examples that match the November run. The main flaw is the rerun instructions, which contradict themselves when source data had to be corrected; one code comment is also untrue.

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
| What it does best | Comments explain why each rule exists, with its change request number, while the program logic and its November 30 output stay exactly the same. | Every rule is explained with its reason and change request, worked through with real November figures, while the program's behaviour stays exactly the same. | Comments explain why each rule exists, with its change request number, while the program's logic and its November 30 output stay exactly the same. |
| What holds it back | The rerun steps contradict each other when the contributions data was at fault: make a new extract, but use the original input. | The rerun steps contradict each other when the fault lay in the contributions system, so Homer would have to ask which input to use. | The rerun steps conflict when the contributions data was at fault: one says pull a new extract, another says use the original input. |
| Why this grade | The program runs exactly as before, stale comments are fixed, and the manual covers every required section with real worked examples. One rerun instruction needs clarifying, but most professionals would leave more gaps than this. | The commented program reproduces the November 30 output exactly, and the manual covers every section the standard requires, with real worked examples and known limits. One muddled rerun instruction needs fixing, but most professionals would leave more gaps. | The new maintainer can follow every rule and its reason, the worked examples I checked match the real run, and the program is unchanged. Only the rerun steps need a short correction. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The program is unchanged and reproduces the November results exactly. The comments and manual are thorough and follow the required standard. The two slips concern rare cases, and the new-fund one stops with a clear message.
- **Nothing** (the middle answer). The program is unchanged and reproduces the November results exactly. The comments and manual are complete and follow the standard. The two slips concern rare cases, and the program stops with a clear, documented message in the worse one.
- **Nothing**. The program's behaviour is unchanged and it reproduces the November run exactly. Comments and documentation are complete and follow the standard. The two slips concern rare cases; the new-fund one would stop a test run with a clear message.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite the new-fund sentence in section 11 to require a zero rate for each worker class from the oldest open month, then the real rate from the fund's first month.
- **15 minutes** (counts). Rewrite the manual's new-fund instruction to add a zero rate for each worker class, starting at or before the oldest open month, then check it with a trial run.
- **15 minutes**. Rewrite the new-fund instruction in section 11 to also require zero-dollar rates for each worker class from the oldest open month, then confirm with a trial run.

### Confirmed mistakes

Mistakes that matter:

1. The maintenance section says a new fund needs only its code and rate rows. Followed as written, the whole month-end run stops, because the program wants a rate for older open months too. It should also call for zero rates covering those months. *(reasoning or advice)*

Slips that would do no harm:

1. A comment in delq.py says a payment with an unknown fund code is "never looked at". The program does read it, and it can trigger a "payment with no report" warning. It is only left out of the amounts calculated. *(fact or figure)*

The verdict: The commented program still reproduces the November 30 run exactly, and the documentation is complete and accurate on rules, file layouts and history. One maintenance instruction, on adding a new fund, would stop the job if followed, and one code comment is slightly untrue.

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
| What it does best | Comments explain why each rule exists, with change request numbers, while the program's code and November 30 output stay exactly the same. | Comments explain why each rule exists, with its change request number, while the program still reproduces the November 30 output exactly. | Comments explain why each rule exists, with change request numbers, while the program's logic and November 30 output stay exactly the same. |
| What holds it back | The note on adding a new fund omits zero rates for older open months, so following it would stop the month-end run. | The new-fund instruction omits zero rates for older open months, so following it as written would stop the month-end run. | The instructions for adding a new fund omit rates for older open months, so following them literally would stop the month-end run. |
| Why this grade | The program is unchanged and reproduces the test run exactly. Every section the standard requires is there, with examples from real figures and useful warnings. The one faulty instruction covers a rare future change and fails with a clear error. | The program is unchanged and matches the November run. Every section the standard requires is there, with checked worked examples and honest limits. The one bad instruction concerns a rare event and fails with a clear error. | Everything requested is there and follows the required standard, with real worked examples and useful warnings. The program is unchanged. The one significant error affects a rare future change, and the program would stop with a clear message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the parsed code (docstrings removed) and every ini setting with production: identical
- Ran the submitted copy on the November 30 input with --asof 11/30/2026: assess.csv, letters.txt and delq.log are byte-identical, return code 4
- Checked the worked examples and 'other cases' against assess.csv, hours.csv and payments.csv: all figures agree
- Checked the letter record positions, the Luhn example (471007948) and the letter codes against the code and letters.txt: correct
- Checked the revision history, CR numbers, resolutions, dates and programmers against the change log and git log: correct and complete
- Checked the PS-07 section order, header, docstrings, record positions and configuration comments: all present
- Tested the maintenance and known-limits statements. The accented-letter statement holds. The new-fund instruction fails: the run stops with E03, return code 8
- Looked at page images 1-14 and the extracted text of pages 15-16 from my own PDF conversion: nothing unreadable or overlapping

Inspector 2:

- Compared delq.py with production with docstrings and comments removed: the code is identical. delq.ini parses to the same sections, keys and values.
- Ran production and submitted copies on the November 30 input: both return 4 and reproduce assess.csv, letters.txt and delq.log byte for byte.
- Checked the worked examples and 'other cases' in section 7 against the run's input and assess.csv: they agree.
- Checked the letters.txt positions, record lengths and check-digit example against the code and the actual file: correct.
- Checked revision history, CR numbers, dates, programmers, resolutions and the no-release changes against the CR log and git log: correct.
- Checked PS-07 items: header, docstrings, CR numbers, record positions, ini key comments and the 11 sections in order are all present.
- Computed grace dates for 2019-2027: the last business day of the month is always after the moved grace date, as stated.
- Followed the section 11 instruction for adding a new fund: the run stopped with DELQ-E03, return code 8.
- Added a payment row with an unknown fund code: it was picked up in a W02 warning, contrary to the FUNDS comment.
- Viewed all 14 page images: nothing cut off, overlapping or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Behavior unchanged: with docstrings and comments stripped, delq.py matches the supplied file statement for statement and delq.ini parses to the same values. Rerunning --asof 11/30/2026 reproduces the zip output exactly: 32 months assessed, 18 letters, unpaid 778,717.11, LD 117,712.44, interest 25,341.39, total 921,770.94, letters 699,642.43, held 222,128.51, return code 4 with one each of W01, W02, W03.
   - The work **agrees**
2. Revision history has 13 releases, with dates and programmers from the CR log and git log: 1.0 04/08/2019 CR-1187, 1.1 10/21/2019 CR-1254, 1.1.1 01/27/2020 CR-1291, 1.2 02/16/2021 CR-1398 (all Bryant); 1.3 09/13/2021 CR-1466, 1.4 06/06/2022 CR-1530, 2.0 03/20/2023 CR-1602, 2.1 07/17/2023 CR-1677, 2.2 02/12/2024 CR-1719, 2.3 08/19/2024 CR-1783 (Moreno); 2.4 05/12/2025 CR-1841, 2.5 01/20/2026 CR-1906, 2.6 09/14/2026 CR-1958 (Rios). The header of delq.py stops at 1.2 and must be completed. The comment edit itself gets no version; it goes in document control (PS-07 2.9).
   - The work **agrees**
3. Three old comments are out of date and need correcting: 'LD is 10% with a \$50 floor, interest is 7%' (now set by work month: 10%/7% before 2023-07, 15%/10% from 2023-07, CR-1677); 'run on the 26th or later' (job runs the last business day of the month, after the rolled grace date, CR-1466); '120 byte records' (now 160 plus CRLF, CR-1958).
   - The work **agrees**
4. Current rules: due the 15th of the next month and never moved; grace date the 25th, moved to the next business day; interest simple, /365, from the due date, rounded half up per fund; LD on the amount short at the grace date excluding VH, minimum \$50.00, none for hold P; months short by less than \$5.00 in total are left out (exactly \$5.00 is assessed); holds L and P stay in assess.csv but get no letter; a returned check drops every fund row of its receipt; an amended report replaces the earlier one whole.
   - The work **agrees**
5. letters.txt layout, 160 bytes + CRLF. H: 1 type, 2-5 DELQ, 6-9 BCFC, 10-17 as-of date. N: 1 type, 2-10 account (47 + employer number + Luhn check digit), 11 letter code, 12-46 name, 47-76 street, 77-96 city, 97-98 state, 99-107 ZIP, 108-109 months, 110-120 unpaid, 121-131 LD, 132-142 interest, 143-153 total. D: 1 type, 2-10 account, 11-16 work month, 17-24 due date, 25-35 unpaid, 36-46 LD, 47-57 interest, 58-68 total. T: 1 type, 2-7 N count, 8-13 D count, 14-26 total. The rest of each record is blank.
   - The work **agrees**
6. Messages: E01 config not found, E03 no rate, E04 no terms, E08 letters plus held do not equal assessments; W01 employer not on file, W02 payment with no report, W03 returned item's receipt not in extract, W04 no holidays for the run year. E02 was retired in 2.0. Return codes: 0 clean, 4 warnings, 8 stopped or out of balance; an unhandled Python error such as a missing input file gives 1.
   - The work **agrees**
7. Operation and upkeep now: job DELQM, last business day of the month at 6:00 pm, server dsbapp03, Python 3.11 (CR-1922, no release). Programming adds the holiday line each December; Contributions adds rows to rates.csv each July; terms change only by trustees' resolution, by adding a [terms YYYY-MM] section. Not done: CR-1822 deferred, CR-1935 withdrawn, CR-1987 open.
   - The work **agrees**
8. A worked example must agree with the run, for instance Ironbark Wood Floors 2026-09: short 186.40 in HW, 15% is 27.96 so LD is 50.00; interest 186.40 x 10% x 46/365 = 2.35; total 238.75, letter code B.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
