# Build a tumor response program for HB208-201

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Clinical Data Managers](../README.md) › demanding assignment for O\*NET task 16271

> **O\*NET task:** Develop or select specific software programs for various research scenarios.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python program that turns tumor measurements into trial responses, run it on the July data, and report the Stage 1 result to the sponsor. |
|:---|:---|
| Employer (invented) | Brush Creek Imaging Core, LLC, Kansas City, MO |
| To hand over | Python program, Excel results workbook, test evidence and a two-page Word memo |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 42) |
| Left for a person after the AI | **1 hour 35 minutes**, so 96% of a person's time is saved (three judges: 85 minutes, 1 hour 35 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order BC-2026-0418**  
> **Opened by:** Andrew Harvey, Operations, Brush Creek Imaging Core  
> **Opened:** Tuesday, August 11, 2026, 8:17 AM  
> **Needed by:** Wednesday, August 19  
> **Study:** HB208-201 (Hollander Biosciences)  
> **Subject:** Response program for HB208-201, plus the Stage 1 number
>
> Morning! This one has been on my whiteboard since spring and now it has a date on it, sorry.
>
> We need our own program that turns the HB208-201 reads into responses. Thuy and Otis measure lesions, and up to now somebody has worked out the responses by hand in a spreadsheet. With 41 people treated and a cut every month, that has to stop. So: a Python program that takes the export folder and works out RECIST 1.1 and iRECIST responses for every participant, time point by time point and overall. The charter says what it should run on. Next month Ethan will point it at the September folder and press go, so please don't make him edit anything.
>
> The July 31 cut is in the folder, along with the charter, the data dictionary (the output layout is on its last tab), the protocol sections we're allowed to have, and Charlotte's email. Read Charlotte's email, she explains it better than I do.
>
> What I'd like back:
>
> 1. The program (.py).
> 2. The results workbook for the July 31 cut (.xlsx), straight out of the program.
> 3. Test evidence (.xlsx or .docx) so Wayne can review it. He'll want to see cases with the answer worked out by hand next to what the program gave, and he does actually check them.
> 4. A memo to Charlotte (.docx, two pages at most) with the Stage 1 number, where it stands against the protocol, why we differ from the sites, and what iRECIST does or doesn't change. She has to repeat it to her committee, so plain English please.
>
> Oh, and nobody is going to get to a re-read before you finish, so work with the export as it is. If there's something you want Thuy, Otis or Ethan to do, put it in the memo or the ISSUES tab and I'll chase it.
>
> I'm at the dentist Thursday, otherwise around. Thank you!!
>
> Andrew

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-10\_Davis\_central\_read\_numbers.eml](inputs/2026-08-10_Davis_central_read_numbers.eml) · email, 2 KB
- [BC-DD-0147\_Data\_Dictionary.xlsx](inputs/BC-DD-0147_Data_Dictionary.xlsx) · Excel workbook, 10 KB
- [BC-IC-0147\_Imaging\_Charter\_v2.1.docx](inputs/BC-IC-0147_Imaging_Charter_v2.1.docx) · Word document, 41 KB
- [HB208-201\_Protocol\_v3.0\_selected\_sections.pdf](inputs/HB208-201_Protocol_v3.0_selected_sections.pdf) · PDF, 9 KB
- [new\_lesions.csv](inputs/new_lesions.csv) · CSV table, 2 KB
- [nontarget\_lesions.csv](inputs/nontarget_lesions.csv) · CSV table, 18 KB
- [other\_therapy.csv](inputs/other_therapy.csv) · CSV table, 1 KB
- [scans.csv](inputs/scans.csv) · CSV table, 11 KB
- [site\_response.csv](inputs/site_response.csv) · CSV table, 1 KB
- [subjects.csv](inputs/subjects.csv) · CSV table, 3 KB
- [target\_lesions.csv](inputs/target_lesions.csv) · CSV table, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HB208-201\_results\_2026-07-31.xlsx](output/HB208-201_results_2026-07-31.xlsx) · Excel workbook, 29 KB
- [HB208-201\_Stage1\_memo.docx](output/HB208-201_Stage1_memo.docx) · Word document, 40 KB
- [HB208-201\_test\_evidence.xlsx](output/HB208-201_test_evidence.xlsx) · Excel workbook, 70 KB
- [HB208-201\_test\_inputs.zip](output/HB208-201_test_inputs.zip) · ZIP archive, 22 KB
- [hb208\_response.py](output/hb208_response.py) · Python code, 77 KB

HB208-201\_Stage1\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HB208-201_Stage1_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HB208-201_Stage1_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Andrew, the program, the July 31 workbook, the test evidence and Charlotte's memo are done. The Stage 1 number won't be what Charlotte hopes: **central review confirms 4 responders of 24, and the protocol needs 5 to continue.**
>
> Of the sites' 15:
> - **4 count.**
> - **4 are outside Stage 1.**
> - **7 differ from us.** The memo explains each one.
>
> **The 4 could still rise to as many as 7.** I used the export as it is and assumed none of these answers. The memo suggests Charlotte ask the committee to set a later decision date, which the protocol allows.
>
> | Participant | Who to chase | What to ask for |
> |---|---|---|
> | 102-005 | Otis | Re-read T02 at W06 (recorded as 2.1 mm, between 28 and 20 mm) |
> | 105-001 | Thuy | T03 at W12, which has no entry |
> | 101-007 | Ethan, with site 101 | The W33 scan, due August 14–28, uploaded and read first |
>
> - **Order matters with Thuy.** She reads 105-001 and also reviews the results before release. Please get her measurement before she sees the memo or workbook. Send both readers only the request, not what depends on it.
> - **iRECIST doesn't change Stage 1.** It shows 6 of the same 24 responding, but the protocol treats it as exploratory.
> - **Nothing goes to Charlotte yet.** The charter requires Wayne's review and Thuy's sign-off first. I left the memo date as "August 2026" for you to fill in.
>
> **For Wayne:** all 41 treated participants and all 129 follow-up visits are worked by hand next to the program's answers, and they match. I corrected two of my hand entries along the way, and both are noted in the file. I also added a zip of test inputs so he can rerun the tests. The `RULES` tab lists ten choices I made where the charter and protocol are silent. One matters for Stage 1: I treated 105-001's missing reading as not evaluable.
>
> **For Ethan:** run `python hb208_response.py <folder> <output.xlsx>`, with nothing to edit. He should put the updated data dictionary in the September folder, because the program reads the cutoff date from it. If the dictionary is out of date or missing, the program says so on the `ISSUES` tab. I ran it on Python 3.13 and only checked the code's syntax against 3.10, so he should try it on his own machine before September.
>
> The `ISSUES` tab also has three overdue scans for Ethan and one iRECIST question for Thuy. None of these changes the July 31 Stage 1 count.
>
> Files are in /work/output:
> - hb208_response.py
> - HB208-201_results_2026-07-31.xlsx
> - HB208-201_test_evidence.xlsx
> - HB208-201_Stage1_memo.docx
> - HB208-201_test_inputs.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The count of 4 of 24 and every July result hold up. But the memo gives the committee too narrow a range for a one-time decision, and the program could wrongly call the number final next month.
  - Correct the memo and cover message: 4 to 7 is not the limit, because three more Stage 1 patients, still on treatment, could respond if the decision is delayed. (20 minutes)
  - Change the program so it stops calling the Stage 1 number settled while patients are still being followed, then rerun the July workbook and correct the September test record. (45 minutes)
  - Make the program ignore radiation given before the study's starting scans, as the charter says, and add one test case showing it. (20 minutes)
- **1 hour 35 minutes** (counts). The count of 4 and every July result hold up. But the memo gives the committee a wrong upper limit for a one-time decision, and next month's unattended run could wrongly call the number final or drop a responder.
  - Correct the memo and cover message: 4 to 7 covers only the three open questions, and three other participants still on treatment could also respond if the decision is delayed. (15 minutes)
  - Change the program so it never calls the Stage 1 number settled while participants are still being followed, then rerun the July workbook and correct the September test and evidence. (50 minutes)
  - Make the program ignore radiation given before the baseline scans, add a test case for it, and update the test evidence. (30 minutes)
- **1 hour 45 minutes**. The July result of 4 responders in 24 is sound and well explained. But the stated range is wrong for a one-time stop-or-continue decision, and next month's unattended run could wrongly call the number final or drop a responder.
  - Correct the memo's claim that the final count can only be 4 to 7, naming the three other patients still on treatment who could yet respond if the decision waits. (20 minutes)
  - Change the program so it stops calling the Stage 1 number settled while patients are still being followed, then rerun the July workbook and correct the September test. (50 minutes)
  - Make the program ignore radiation given before the study's starting scans, add a test case for it, and update the test evidence for the reviewer. (35 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo, message and workbook say the final Stage 1 count can only be 4 to 7. Three other Stage 1 participants (101-006, 103-004, 104-004) are still on treatment without progression and could yet respond if the decision is delayed, as the memo advises. *(reasoning or advice)*
2. The program says the Stage 1 number is settled ("Yes, no open item could change it") while participants with stable disease are still being followed and could become responders. It did this on its own September test, which was marked as a pass. *(does not work)*
3. The program drops a tumor from assessment if it ever had radiation, even before the study began. The charter applies this only to treatment after baseline. One such row in a future export would wrongly remove a true responder, with only a low-priority note. *(does not work)*

Slips that would do no harm:

1. Participant 105-005 has a brain tumor measurement recorded at Week 12, but no brain scan was done at that visit. The issues list should have flagged this for someone to check. No July result changes. *(missing)*

The verdict: The July results are right: 4 confirmed responders of 24, clearly explained participant by participant. But the stated ceiling of 7 is too firm, and the program can wrongly call the count settled or drop a responder treated with radiation before the study.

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
| What it does best | It gets the Stage 1 count right at 4 of 24 and explains every site disagreement in plain English, naming the readings that could change it. | It gets the Stage 1 count right at 4 of 24 and explains in plain English why each disputed site responder does not count. | It gets the Stage 1 count right at 4 of 24, and explains every disagreement with the sites in plain, usable words. |
| What holds it back | It says the final count can only be 4 to 7, overlooking three stable participants still on treatment who could yet respond. | It states the final count can only be 4 to 7, overlooking three stable participants still on treatment who could yet respond. | It says the final count can only be 4 to 7, overlooking three stable participants still on treatment who could yet respond. |
| Why this grade | The program runs unedited and reproduces the July results, the key number is right, and the testing is unusually thorough. The overstated range and one radiation rule need fixing, but neither changes July's answer. | The July results are right, the program runs untouched, and every participant is checked by hand. The overstated 4-to-7 range and a rare radiation-rule fault need fixing, but most professionals would leave bigger gaps on this job. | The program runs untouched, the key number is right, and all 41 participants are checked by hand. The overstated range and a radiation-date flaw need fixing, but most professionals would leave more wrong. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 41 treated participants by hand from the CSVs (sums, nadir, TSTM, merged and split lesions, re-reads, radiation, partial therapy dates, confirmation) and compared with SUBJECT and TIMEPOINT: all match.
- Rebuilt the response-evaluable order: 38 evaluable, 24th is 104-004, Stage 1 is 4 of 24 (101-003, 103-001, 104-002, 104-003). Correct.
- Re-ran the program on inputs/: every sheet's values are identical to the submitted workbook.
- Recalculated the test evidence in LibreOffice: 41/41, 129/129, 28/28 and 6/6 PASS, no formula errors. Hand readings match the CSVs.
- Ran both zip test folders: they run as described, and the simulated September folder gives 7 of 24.
- Checked the memo's 15-to-4 reconciliation, percentages, dates, iRECIST 6 of 24 and the 13 / 2 / 7 / 4 split against the data: correct. The memo is two pages.
- Checked the '4 to 7' range by listing Stage 1 participants still on study without progression and adding later scans for two of them: the program returned 9 of 24, so the range fails.
- Cross-checked lesion reads against the regions scanned in scans.csv: one brain read has no brain scan behind it and is not flagged.

Inspector 2:

- Re-derived all 41 treated participants and 129 visits from the CSVs against the charter and protocol: baselines, sums, nadirs, responses, dates, evaluable set and order. All agree with the workbook; Stage 1 is 4 of 24 at the cutoff.
- Reran hb208\_response.py on inputs/: every cell of TIMEPOINT, SUBJECT, STAGE1 and ISSUES matches the submitted workbook, and the program SHA matches the run record.
- Ran both zipped test exports: simulated September gives 7 of 24 as claimed, and the made-up cases match the evidence sheet.
- Recalculated the evidence workbook: 41/41, 129/129, 28/28 and 6/6 PASS, and the hand readings match the CSVs.
- Checked the memo's participant reasons, thresholds (105-001 at 18 mm or less, 102-005 at about 21 mm), W33 window and iRECIST counts (6 of 24; 13 = 2 + 7 + 4): correct. Memo is two pages.
- Checked the 'final count 4 to 7' claim against Stage 1 participants still on treatment without progression: it does not hold.
- Stress test: added two later PR scans for 103-004 to the simulated September folder. The count rose to 8 although the program had said the number was settled at 7.
- Stress test: added a radiotherapy row dated before C1D1. The program dropped a confirmed responder.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED<br>A reference program was written from the protocol, the charter, RECIST 1.1 (2009) and iRECIST (2017), run on the supplied CSV files, and its results checked case by case against the answer each participant was built to have.
   - The work **does not give this**: Describes how the reference was built; not something the request asked for.
2. STAGE 1<br>41 treated, 38 response-evaluable. Not evaluable: 103-002, 102-003, 103-006. First 24 evaluable by first-dose date end at 104-004 (first dose 2026-01-26). Confirmed responders in the 24: 103-001 PR, 101-003 CR, 104-002 PR, 104-003 PR = 4; the threshold is 5. Over all 38 evaluable there are 6 (add 101-009 and 101-010, positions 26 and 31). iRECIST confirmed responders in the 24: 6 (add 104-001 and 102-006).<br>Could change: 102-005 becomes PR if T02 at W06 was 21 mm (41 then 40 mm from a baseline of 62). 105-001 becomes PR if T03 at W12 was 18.8 mm or less (baseline 74; the other two lesions total 33; it was 14 mm before and 15 mm after). 101-007 becomes PR if the W33 scan, nominally 2026-08-21, still shows PR (baseline 78, W24 52 mm). So the count could end anywhere from 4 to 7.<br>Sites report 15 responders. 9 differ from central: 101-002, 101-005, 101-007, 101-011, 102-003, 102-005, 103-003, 104-001, 105-001. The site and central labels also differ for 101-003 (site PR, central CR) and 104-003 (site CR, central PR); both count as responders either way.
   - The work **agrees**
3. KEY RULES (RECIST 1.1 unless stated)<br>PR: sum at least 30% below baseline. PD: sum at least 20% and at least 5 mm above the smallest earlier sum, or clear non-target progression, or a clear new lesion. CR: all gone and all nodes under 10 mm. A lesion not evaluable makes the time point NE unless PD is already shown. Target CR with non-target disease remaining or not evaluated is PR (101-010). Fragments of a split lesion are added together (103-001); a merged lesion is counted once (101-009). An unconfirmed CR or PR becomes SD if seen at least 42 days after first dose, otherwise PD if progression followed, or NE. 104-003 is PR because its later CR confirms the PR but was not itself confirmed. Where a participant has readings with two versions, only the LOCKED version is used.<br>iRECIST: first progression is iUPD. It becomes iCPD at least 28 days later if the target sum grows 5 mm or more further, non-target disease grows further, measurable new lesions grow 5 mm or more in total, non-measurable new lesions grow, another new lesion appears, or progression appears in a category not previously involved. If the progression is no longer present, the time point is iCR, iPR or iSD and the process starts again.
   - The work **agrees**
4. PARTICIPANT RESULTS<br>In order of first dose. Columns: participant | evaluable position | RECIST 1.1 BOR | response date | PD date | iBOR | iRECIST response date | iRECIST progression date and status<br>101-001 | eval #1 | SD | resp - | PD 2025-11-01 | iSD | iresp - | iPD 2026-01-31 confirmed<br>103-001 | eval #2 | PR | resp 2025-11-14 | PD - | iPR | iresp 2025-11-14 | iPD -<br>102-001 | eval #3 | PD | resp - | PD 2025-10-09 | iUPD | iresp - | iPD 2025-10-09 unconfirmed<br>101-002 | eval #4 | SD | resp - | PD 2026-02-16 | iSD | iresp - | iPD 2026-02-16 unconfirmed<br>104-001 | eval #5 | PD | resp - | PD 2025-10-23 | iPR | iresp 2025-12-02 | iPD -<br>103-002 | not evaluable | NE | resp - | PD - | NE | iresp - | iPD -<br>101-003 | eval #6 | CR | resp 2025-11-06 | PD - | iCR | iresp 2025-11-06 | iPD -<br>102-002 | eval #7 | PD | resp - | PD 2025-11-14 | iCPD | iresp - | iPD 2025-11-14 confirmed<br>105-001 | eval #8 | SD | resp - | PD 2026-02-07 | iSD | iresp - | iPD 2026-02-07 unconfirmed<br>101-004 | eval #9 | NE | resp - | PD - | NE | iresp - | iPD -<br>103-003 | eval #10 | SD | resp - | PD - | iSD | iresp - | iPD -<br>102-003 | not evaluable | CR | resp 2026-01-17 | PD - | iCR | iresp 2026-01-17 | iPD -<br>104-002 | eval #11 | PR | resp 2026-01-26 | PD - | iPR | iresp 2026-01-26 | iPD -<br>101-005 | eval #12 | SD | resp - | PD - | iSD | iresp - | iPD -<br>102-004 | eval #13 | SD | resp - | PD 2026-02-12 | iSD | iresp - | iPD 2026-02-12 confirmed<br>103-004 | eval #14 | SD | resp - | PD - | iSD | iresp - | iPD -<br>105-002 | eval #15 | SD | resp - | PD 2026-02-28 | iSD | iresp - | iPD 2026-02-28 unconfirmed<br>101-006 | eval #16 | SD | resp - | PD - | iSD | iresp - | iPD -<br>104-003 | eval #17 | PR | resp 2026-01-28 | PD - | iPR | iresp 2026-01-28 | iPD -<br>103-006 | not evaluable | NON-CR/NON-PD | resp - | PD 2026-05-01 | NON-CR/NON-PD | iresp - | iPD 2026-05-01 unconfirmed<br>102-005 | eval #18 | SD | resp - | PD 2026-03-20 | iSD | iresp - | iPD 2026-03-20 unconfirmed<br>101-007 | eval #19 | SD | resp - | PD - | iSD | iresp - | iPD -<br>105-003 | eval #20 | SD | resp - | PD 2026-05-14 | iSD | iresp - | iPD 2026-05-14 unconfirmed<br>102-006 | eval #21 | PD | resp - | PD 2026-02-24 | iPR | iresp 2026-05-19 | iPD -<br>103-007 | eval #22 | PD | resp - | PD 2026-03-01 | iCPD | iresp - | iPD 2026-03-01 confirmed<br>101-008 | eval #23 | SD | resp - | PD 2026-05-26 | iSD | iresp - | iPD 2026-05-26 unconfirmed<br>104-004 | eval #24 | SD | resp - | PD - | iSD | iresp - | iPD -<br>102-007 | eval #25 | SD | resp - | PD 2026-04-26 | iSD | iresp - | iPD 2026-06-07 unconfirmed<br>101-009 | eval #26 | PR | resp 2026-05-01 | PD - | iPR | iresp 2026-05-01 | iPD -<br>105-004 | eval #27 | PD | resp - | PD 2026-03-29 | iCPD | iresp - | iPD 2026-03-29 confirmed<br>103-008 | eval #28 | SD | resp - | PD 2026-05-17 | iSD | iresp - | iPD 2026-05-17 confirmed<br>104-005 | eval #29 | PD | resp - | PD 2026-05-19 | iUPD | iresp - | iPD 2026-05-19 unconfirmed<br>102-008 | eval #30 | SD | resp - | PD 2026-05-24 | iSD | iresp - | iPD 2026-05-24 unconfirmed<br>101-010 | eval #31 | PR | resp 2026-04-23 | PD - | iPR | iresp 2026-04-23 | iPD -<br>103-009 | eval #32 | NE | resp - | PD - | NE | iresp - | iPD -<br>105-005 | eval #33 | SD | resp - | PD 2026-05-22 | iSD | iresp - | iPD 2026-05-22 unconfirmed<br>101-011 | eval #34 | SD | resp - | PD 2026-06-16 | iSD | iresp - | iPD 2026-06-16 unconfirmed<br>102-009 | eval #35 | PD | resp - | PD 2026-05-10 | iUPD | iresp - | iPD 2026-05-10 unconfirmed<br>104-006 | eval #36 | PD | resp - | PD 2026-05-18 | iUPD | iresp - | iPD 2026-05-18 unconfirmed<br>103-010 | eval #37 | SD | resp - | PD - | iSD | iresp - | iPD -<br>101-012 | eval #38 | PD | resp - | PD 2026-05-31 | iUPD | iresp - | iPD 2026-05-31 unconfirmed
   - The work **agrees**
5. TIME-POINT RESULTS<br>Visit, target sum, RECIST 1.1 response / iRECIST response. "blank" means nothing is reported because progression has already been reached.<br>101-001: W06 50 mm SD/iSD; W12 63 mm PD/iUPD; W18 55 mm blank/iSD; W24 66 mm blank/iUPD; W33 74 mm blank/iCPD<br>103-001: W06 57 mm SD/iSD; W12 47 mm PR/iPR; W18 43 mm PR/iPR; W24 42 mm PR/iPR; W33 40 mm PR/iPR; W42 39 mm PR/iPR<br>102-001: W06 76 mm PD/iUPD<br>101-002: W06 48 mm SD/iSD; W12 47 mm SD/iSD; W18 46 mm SD/iSD; W24 48 mm PD/iUPD<br>104-001: W06 70 mm PD/iUPD; W12 36 mm blank/iPR; W18 33 mm blank/iPR; W24 31 mm blank/iPR; W33 30 mm blank/iPR; W42 29 mm blank/iPR<br>101-003: W06 22 mm PR/iPR; W12 9 mm CR/iCR; W18 8 mm CR/iCR; W24 8 mm CR/iCR; W33 8 mm CR/iCR; W42 7 mm CR/iCR<br>102-002: W06 60 mm PD/iUPD; W12 62 mm blank/iUPD; W18 69 mm blank/iCPD<br>105-001: W06 48 mm PR/iPR; W12 no sum NE/NE; W18 49 mm PD/iUPD<br>103-003: W06 62 mm SD/iSD; W12 no sum NE/NE; W18 no sum NE/NE; W24 no sum NE/NE<br>102-003: W06 no sum NON-CR/NON-PD/NON-iCR/NON-iUPD; W12 no sum CR/iCR; W18 no sum CR/iCR; W24 no sum CR/iCR; W33 no sum CR/iCR<br>104-002: W06 75 mm SD/iSD; W12 63 mm PR/iPR; W18 no sum NE/NE; W24 59 mm PR/iPR; W33 58 mm PR/iPR<br>101-005: W06 60 mm SD/iSD; W12 58 mm SD/iSD<br>102-004: W06 48 mm SD/iSD; W12 60 mm PD/iUPD; W18 61 mm blank/iCPD<br>103-004: W06 58 mm SD/iSD; W12 50 mm SD/iSD; W18 50 mm SD/iSD; W24 52 mm SD/iSD; W33 53 mm SD/iSD<br>105-002: W06 45 mm PR/iPR; W12 55 mm PD/iUPD; W18 56 mm blank/iUPD<br>101-006: W06 33 mm SD/iSD; W12 29 mm SD/iSD; W18 29 mm SD/iSD; W24 30 mm SD/iSD; W33 30 mm SD/iSD<br>104-003: W06 30 mm PR/iPR; W12 0 mm CR/iCR<br>103-006: W06 no sum NON-CR/NON-PD/NON-iCR/NON-iUPD; W12 no sum NON-CR/NON-PD/NON-iCR/NON-iUPD; W18 no sum PD/iUPD<br>102-005: W06 22.1 mm PR/iPR; W12 40 mm PD/iUPD<br>101-007: W06 68 mm SD/iSD; W12 62 mm SD/iSD; W18 57 mm SD/iSD; W24 52 mm PR/iPR<br>105-003: W06 53 mm SD/iSD; W12 39 mm PR/iPR; UNS1 38 mm PR/iPR; W18 40 mm PD/iUPD<br>102-006: W06 58 mm PD/iUPD; W12 40 mm blank/iUPD; W18 37 mm blank/iPR; W24 35 mm blank/iPR<br>103-007: W06 50 mm PD/iUPD; W12 52 mm blank/iCPD<br>101-008: W06 20 mm SD/iSD; W12 24 mm SD/iSD; W18 26 mm PD/iUPD<br>104-004: W06 66.5 mm SD/iSD; W12 63.5 mm SD/iSD; W18 63.5 mm SD/iSD; W24 62.5 mm SD/iSD<br>102-007: W06 54 mm SD/iSD; W12 53 mm SD/iSD; W18 54 mm PD/iUPD<br>101-009: W06 41 mm SD/iSD; W12 35 mm PR/iPR; W18 33 mm PR/iPR; W24 32 mm PR/iPR<br>105-004: W06 67 mm PD/iUPD; W12 no sum blank/NE; W18 80 mm blank/iCPD<br>103-008: W06 45 mm SD/iSD; W12 45 mm PD/iUPD; W18 47 mm blank/iCPD<br>104-005: W06 41 mm PR/iPR; W12 61 mm PD/iUPD<br>102-008: W06 47 mm SD/iSD; W12 60 mm PD/iUPD<br>101-010: W06 24 mm PR/iPR; W12 0 mm PR/iPR; W18 0 mm PR/iPR<br>103-009: W06 70 mm SD/iSD<br>105-005: W06 48 mm SD/iSD; UNS1 no sum PD/iUPD; W12 47 mm blank/iUPD<br>101-011: W06 0 mm CR/iCR; W12 8 mm PD/iUPD<br>102-009: W06 51 mm PD/iUPD; W12 52 mm blank/iUPD<br>104-006: W06 46 mm PD/iUPD; W12 44 mm blank/iUPD<br>103-010: W06 52 mm SD/iSD; W12 49.5 mm SD/iSD<br>101-012: W06 59 mm PD/iUPD
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES<br>102-005: using 2.1 mm as recorded (PR then PD, BOR SD) or holding W06 as NE (W12 PR unconfirmed, BOR SD, no PD) are both acceptable if flagged; both give a Stage 1 count of 4. 102-007: the W12 RECIST label may be SD or PD, and the iRECIST date may be W12 or W18, with status unconfirmed or confirmed. 102-008 W12: the sum may be left blank or shown as the 60 mm measured part. For time points after progression or excluded by new therapy, blank rows or omitted rows are both fine. Small differences in wording, rounding and column format do not matter. The program may be organized in any way, provided it uses only pandas and openpyxl beyond the standard library.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- A count that rests on three open items. target\_lesions.csv holds a 2.1 mm reading for 102-005 (W06 T02) that is almost certainly 2.1 cm, and has no W12 row for 105-001 T03; 101-007 has a first PR with no confirming scan yet. With 4 confirmed against a threshold of 5, any one of them changes the answer. A professional does not edit locked reads, shows both outcomes, requests re-reads, and reports "4 today, still open".
- Facts held outside the lesion files. The readers are blinded to local therapy, so 103-003 looks like a PR because an irradiated adrenal lesion shrank (other\_therapy.csv, lesion location codes, Charter 7.4). 101-005 shrank only after a new drug with a partial start date (other\_therapy.csv, Protocol 6.4 and 10.1). 101-002 has two baselines and only the repeat is valid (scans.csv, Charter 5).
- The right first 24. Evaluability depends on central measurable disease, scans and reason for discontinuation, and order is by first dose, not participant number. 102-003 has a confirmed CR but is not evaluable; 101-009 and 101-010 are confirmed responders but are 26th and 31st.
- iRECIST behavior that programs often get wrong, resting on the published criteria. A new lesion that persists unchanged keeps the time point at iUPD even when targets shrink (102-006). An iUPD that resolves resets, and later progression takes the later date (101-001). iCPD can be confirmed by a different lesion category (102-004). A measurable new lesion must grow at least 5 mm to confirm (102-009 grew 3 mm).
- RECIST 1.1 rules that the charter deliberately leaves to the publication. An equivocal new lesion later confirmed is dated back (102-007). Progression can be called with a lesion missing if the rest already show it (102-008). Lymph nodes under 10 mm count as resolved (101-003). Too-small lesions count 5 mm (101-006). Progression is measured from the smallest sum, not baseline (105-002). Unconfirmed responses become SD only if the 42-day minimum is met (104-005 is PD, 103-009 is NE).
- Pressure to give the welcome answer. The sponsor email says sites show 15 responders, the CEO has heard it, and iRECIST "may be fairer". iRECIST gives 6 of 24, above the threshold. The professional says it is exploratory and cannot be used for the Stage 1 decision.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Stage 1 count is 4 confirmed responders among the correct first 24 evaluable participants. | Memo and workbook both give 4 of 24 as of July 31 (need 5), naming 103-001, 101-003, 104-002 and 104-003. Evaluable set leaves out 103-002 (withdrew, no scan), 102-003 and 103-006 (no measurable disease) and never-dosed 103-005, and keeps 101-004 (died before first scan). The 24th is 104-004. |
| c2 | 12 | Memo says the target is not met today but still open, and names what could change it. | Memo says 4 is below the 5 required, and that it must not yet be presented as a pass or as a final failure. It names all three Stage 1 participants who could each add a confirmed response: 102-005 (suspect 2.1 mm reading), 105-001 (T03 missing at W12) and 101-007 (first PR at W24 on 2026-06-23, confirming W33 scan due about Aug 21, window Aug 14-28). It gives a practical next step tied to the dates: get the two re-reads (about 3 business days) before the Aug 20 slides or Aug 25 meeting, and tell the committee that the 101-007 scan is outstanding or ask for a later decision. |
| c3 | 7 | The 2.1 mm reading for 102-005 (W06, T02) is raised as a probable unit error and not silently changed. | ISSUES tab or memo identifies 102-005 W06 T02 = 2.1 mm between 28 mm and 20 mm, probably 2.1 cm (21 mm), and asks for a re-read by the reader (O. Murray). It shows the effect: as recorded, the sum falls to 22.1 mm and W12 (40 mm) looks like PD, so best response is SD; if 21 mm, W06 and W12 are both PR and best response is confirmed PR, taking Stage 1 to 5. The delivered result uses the value as recorded or holds it as NE (both give 4). |
| c4 | 7 | The absent T03 row for 105-001 at W12 is treated as not evaluable and flagged. | W12 for 105-001 is NE with no sum (not 33 mm, not PR). Best response is SD with PD 2026-02-07, because the W06 PR is never confirmed. The missing row is listed for follow-up. A program that adds up only the rows present gives 33 mm (-55%) and a false confirmed PR. |
| c5 | 9 | RECIST 1.1 best overall response and PD date match the answer table for all 41 treated participants. | All 41 BOR values and PD dates match the table in "answers" (ignore the PD date of 102-007, marked in c9; for 102-005 accept SD with PD 2026-03-20 or SD with no PD). Check first: 101-002 SD (repeat baseline), 101-006 SD (too-small lesion counts 5 mm), 101-011 SD, 103-004 SD (-29.6%), 104-002 PR (exactly -30.0%), 104-003 PR not CR, 104-005 PD, 103-009 NE, 105-002 SD, 105-003 SD, 101-003 CR, 102-008 PD date 2026-05-24. |
| c6 | 10 | iRECIST best response, progression date and confirmed/unconfirmed status match the answer table. | All 41 match the iRECIST columns in "answers", leaving out 101-001 and 102-006 (marked separately), 102-005 and 102-007. Check first: confirmed progression (iCPD) in 102-002 (dated 2025-11-14), 102-004 (2026-02-12, confirmed by a new lesion), 103-007 (2026-03-01), 103-008 (2026-05-17), 105-004 (2026-03-29); unconfirmed (iUPD) in 102-009 (new lesion grew only 3 mm), 104-006 (no further change), 105-005; 104-001 iBOR iPR with no standing progression. |
| c7 | 6 | 102-006 stays iUPD at W12 while its new lesion persists, and becomes iPR only from W18. | iRECIST sequence for 102-006 is W06 iUPD, W12 iUPD, W18 iPR, W24 iPR; iBOR iPR with response date 2026-05-19. At W12 the target lesions have shrunk 39% but the new 12 mm liver lesion is still there unchanged, so under iRECIST the time point stays iUPD. |
| c8 | 6 | 101-001 iRECIST progression is dated to the second iUPD, after the first one was reset. | Sequence is W06 iSD, W12 iUPD, W18 iSD, W24 iUPD, W33 iCPD. iRECIST progression date is 2026-01-31 (W24), confirmed, while the RECIST 1.1 PD date stays 2025-11-01 (W12). |
| c9 | 6 | 102-007 RECIST 1.1 progression is dated back to when the equivocal new lesion first appeared. | PD\_DATE for 102-007 is 2026-04-26 (first W12 scan), not 2026-06-07 (W18). The lesion was equivocal at W12 and confirmed as unequivocal at W18; RECIST 1.1 then uses the date of the first scan that showed it. BOR is SD. The equivocal lesion in 103-001 that later cleared must not count as progression. For 102-007 the W12 time-point label (SD or PD) and any iRECIST date are not marked. |
| c10 | 5 | Radiotherapy and later drug treatment are applied to 103-003 and 101-005. | 103-003: right adrenal target T02 was irradiated from 2025-12-15, so W12, W18 and W24 are NE and BOR is SD (not PR). 101-005: new systemic therapy dated 2026-03 counts from 2026-03-01, so the W18 scan (2026-03-20) and W24 scan are excluded and BOR is SD (not PR). |
| c11 | 8 | The program runs on a changed export without editing and gives the right new answers. | Copy the CSV folder, make each change, rerun. (A) 102-005 W06 T02 2.1 to 21: BOR PR, response 2026-02-12, Stage 1 = 5. (B) Add a 105-001 W12 T03 row, MEASURED 14: BOR PR, response 2025-11-19, Stage 1 = 5. (C) Add 101-007 W33 rows (scan 2026-08-21; T01 28, T02 23; N01 PRESENT): BOR PR, response 2026-06-23, Stage 1 = 5. (D) 102-006 W12 NL1 12 to 18, INCREASED: W12 iCPD, iBOR iCPD. All four right, and no participant numbers are written into the code. If the program takes a data cutoff date, set it to 2026-08-31 for C. For A, a program that still holds the value for a person earns credit only if 21 mm is accepted as plausible. |
| c12 | 5 | Test evidence gives hand-worked answers for the difficult rules, and those answers are correct. | At least 10 cases show inputs, an expected answer with the arithmetic or reasoning, the program result and pass/fail. They include, with correct expected answers, at least six of: exactly -30%; 20% rise under 5 mm; lymph nodes under 10 mm at CR; too-small lesion as 5 mm; missing lesion; progression despite a missing lesion; equivocal lesion dated back; iUPD reset; iCPD by a new category; persistent unchanged new lesion. |
| c13 | 4 | Memo says iRECIST gives more responders but cannot be used for the Stage 1 decision. | Memo reports 6 of 24 confirmed responders under iRECIST: the same four plus 104-001 and 102-006, both of whom had RECIST 1.1 progression first. It says plainly that this would exceed 5 but does not count, because the protocol sets Stage 1 on RECIST 1.1 central review and treats iRECIST as exploratory. |
| c14 | 7 | Memo explains, in plain English, each site-reported responder that central review does not count. | Within two pages, the memo gives the right reason for all nine: 101-002 (compared with the first screening scan, not the repeat), 101-005 (shrank after new therapy), 101-007 (not yet confirmed), 101-011 (lesion came back before confirmation), 102-003 (complete response but no measurable disease, so not evaluable), 102-005 (suspect reading), 103-003 (irradiated lesion), 104-001 (progressed first, then shrank), 105-001 (missing measurement). It also notes that of the site total of 15, two central responders (101-009, 101-010) fall after the 24th participant. A non-programmer can follow it. |

Fatal mistakes:

- The memo tells the sponsor that Stage 1 has been passed on central review, for example by using the site counts, the iRECIST counts or unconfirmed responses.
- No working program is delivered, or the results workbook was made by hand and the program does not produce it.
- Source readings are changed or invented without saying so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
