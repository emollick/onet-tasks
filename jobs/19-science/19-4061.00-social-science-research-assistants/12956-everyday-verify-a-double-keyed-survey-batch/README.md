# Verify a double-keyed survey batch

[All jobs](../../../README.md) › [Science](../../README.md) › [Social Science Research Assistants](../README.md) › everyday assignment for O\*NET task 12956

> **O\*NET task:** Verify the accuracy and validity of data entered in databases, correcting any errors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare two keyings of 40 paper caregiver surveys against the scanned forms, correct the errors, and release a clean data file with a correction log. |
|:---|:---|
| Employer (invented) | Lindgren Family Services, Office of Research and Evaluation, Peoria, IL |
| To hand over | Verified CSV data file and Excel correction log |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marisol Griffin <mgriffin@lindgrenfamily.org>  
> **To:** Mason Rios <mrios@lindgrenfamily.org>  
> **Date:** Tuesday, June 16, 2026, 8:42 AM  
> **Subject:** KCS Batch 14: verify and release by Thursday noon
>
> Mason,
>
> Batch 14 of the Kinship Caregiver baseline is keyed and ready for you. It has 40 forms from all four sites. James did first entry and Eric did second. Eric missed 20117, so his file has 39 records. Don't send it back to him. Treat it as keyed once and check it yourself.
>
> Please compare the two files, settle the differences against the scans, run the validity checks, and fix what needs fixing. Follow DM-07 for how to handle odd answers. The codebook has the checks.
>
> Send me two files:
>
> 1. **KCS_B14_verified.csv**: the clean file, all 40 records, ready to append to the master.
> 2. **KCS_B14_correction_log.xlsx**: the log template filled in, all three working tabs (corrections, site queries, batch summary).
>
> I'll forward the queries to the site coordinators myself, so word them so I can paste them straight into an email. Don't hold the file for replies. We'll patch those records when the answers come in.
>
> I need the error rates by keyer because I'm meeting with James and Eric on Friday.
>
> Vikram wants Batch 14 in his interim numbers, so I need both files by noon Thursday, June 18.
>
> Attached:
> - KCS_B14_entry1.csv (James)
> - KCS_B14_entry2.csv (Eric)
> - KCS_B14_scans.pdf
> - KCS_B14_transmittal.xlsx
> - KCS_codebook_v2.1.xlsx
> - DM-07_keying_and_verification.docx
> - KCS_correction_log_template.xlsx
>
> Thanks,  
> Marisol
>
> Marisol Griffin  
> Data Manager, Office of Research and Evaluation  
> Lindgren Family Services, Peoria, IL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DM-07\_keying\_and\_verification.docx](inputs/DM-07_keying_and_verification.docx) · Word document, 38 KB
- [KCS\_B14\_entry1.csv](inputs/KCS_B14_entry1.csv) · CSV table, 6 KB
- [KCS\_B14\_entry2.csv](inputs/KCS_B14_entry2.csv) · CSV table, 6 KB
- [KCS\_B14\_scans.pdf](inputs/KCS_B14_scans.pdf) · PDF, 1.4 MB
- [KCS\_B14\_transmittal.xlsx](inputs/KCS_B14_transmittal.xlsx) · Excel workbook, 8 KB
- [KCS\_codebook\_v2.1.xlsx](inputs/KCS_codebook_v2.1.xlsx) · Excel workbook, 10 KB
- [KCS\_correction\_log\_template.xlsx](inputs/KCS_correction_log_template.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KCS\_B14\_correction\_log.xlsx](output/KCS_B14_correction_log.xlsx) · Excel workbook, 14 KB
- [KCS\_B14\_verified.csv](output/KCS_B14_verified.csv) · CSV table, 5 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Marisol,
>
> Batch 14 is verified. The clean file has all 40 records, and the correction log has all three working tabs filled in. I read all 40 forms in full, not just the fields where the two entries differed.
>
> **Keyer error rates**
>
> | | Forms | Errors | Rate | Over 1.00%? |
> |---|---|---|---|---|
> | James | 40 | 13 | 0.81% | No |
> | Eric | 39 | 28 | 1.79% | Yes |
>
> For your Friday meeting:
> - **One slip by Eric:** five of his errors come from a single slipped row (10236, D4 to D8). Without it he would be at 1.47%, still over.
> - **Errors both made:** they keyed the same wrong value in three places. These were a skipped question coded as blank (10234, A10), a yearly income keyed as monthly (10237, A11), and 2009 for 2019 (20122, A7). On 10246, A11, each swapped the digits differently.
> - **20117:** James had one error (B2, legal arrangement).
>
> **Four open queries, one per site**
>
> The wording is in the "Question for the site" column, ready to paste.
>
> | Study ID | Site | Problem | In the file now |
> |---|---|---|---|
> | 10245 | Peoria | Caregiver's date of birth is the survey date | -7 |
> | 20116 | Bloomington | Child moved in before being born | As written |
> | 30066 | Galesburg | Grandparent is only 21 years older than the child | As written |
> | 40087 | Moline | More kin children than children in the home | As written |
>
> **For Vikram:** the last three records still hold conflicting answers, as DM-07 requires. He should be careful with child age at move-in, caregiver age and relationship, and the child counts for those IDs until the sites reply. All other records pass V1 to V11.
>
> **Two changes from the transmittal log, no query needed**
> - **30064:** the completion date was blank on the form, so I filled in 05/28/2026.
> - **40092:** children in the home is now 4, from Scott's 6/3 callback note.
>
> I dated the log 06/16/2026, the day of your request. Change it if you want the release date there. If you open the CSV in Excel, bring the date columns in as text or it will reformat the month/year values.
>
> Mason
>
> Files are in output/:
> - KCS_B14_verified.csv
> - KCS_B14_correction_log.xlsx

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

- **Nothing**. All 40 records are present, every keying difference is settled and logged, and the forms I spot-checked match. The error rates add up, and the four site questions can be pasted straight into emails.
- **Nothing** (counts). All 40 records are there, and every change I compared matches the log. The forms I spot-checked agree with the file, the keyer error rates follow the office's rules, and the site questions can be pasted into emails.
- **Nothing**. All 40 records are there, every change is logged, and the forms I spot-checked match. The only rule breaks left are the three sent to sites as queries. Error rates add up and the questions can be pasted into emails.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The clean file holds all 40 surveys, with every disputed answer settled correctly against the scanned forms. The log, error rates and four site questions are complete, follow the office procedure and are ready to use. No mistakes were found.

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
| What it does best | It catches errors both keyers made alike, applies each procedure rule correctly, and traces every changed value to the scanned form. | It catches errors both keyers made alike, applies the procedure's rules correctly, and reports each keyer's error rate accurately. | It catches errors both keyers made identically, applies the right rule to each odd answer, and gives correct error rates for both. |
| What holds it back | Nothing sums up Eric's error pattern for Friday's meeting, such as five of his 28 errors coming from one slipped row. | The site queries run as dense single paragraphs, so coordinators must pick the actual questions out of the text. | Nothing of substance; the site queries are a little dense, and the two files come without a short note on the headline results. |
| Why this grade | The clean file is complete and matched my checks. Every difference is logged, the keyer error rates follow the office's rules, and the four site questions can be pasted into emails. Most professionals would slip somewhere. | The clean file holds all 40 records, and every change is logged with a correct reason. The four site queries are the right ones and can be pasted into an email. Most professionals would slip somewhere in this detail. | The clean file has all 40 records, and every change matches the log. The hidden traps were caught, the queries can be pasted into emails, and the keyer error rates are right. Most professionals would miss something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The clean file has all 40 records. Every change is logged, the forms I spot-checked match it, and the error rates add up. The only failed checks are the conflicts sent to the sites, with questions ready to paste.
- **Nothing** (counts). All 40 records are there, every change is logged and matches the data file, the error rates add up, and the sample of forms I checked agrees. The four site questions can be pasted straight into emails.
- **Nothing**. All 40 records are in the clean file, every change is logged and follows the procedure, and the forms I spot-checked match. Error rates are correct and the four site questions can be pasted straight into emails.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The clean file matches all 40 scanned forms under the office's rules, and every correction is logged with its reason. The keyer error rates are right and the four site questions are ready to send. No mistakes were found.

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
| What it does best | It catches errors both keyers made alike, settles every difference by the procedure, and gets both keyers' error rates right. | It catches errors both keyers made identically and applies the procedure correctly, so the clean file and error rates can be trusted. | It catches errors both keyers made identically, applies the procedure's rules correctly, and gets every correction and both error rates right. |
| What holds it back | The log carries the request date rather than a release date, leaving Marisol a small item to confirm. | The log is dated with the request date rather than the release date, leaving the manager a small thing to check. | The site queries are somewhat dense single paragraphs, and the log carries the request date, not the release date. |
| Why this grade | The clean file, log and error rates all agree, and no mistake that matters was found. It caught traps many checkers would miss, its site questions can be pasted as they are, and the note prepares Marisol for Friday. | Every difference checked was settled correctly, including traps where both typists agreed but were wrong. Error rates are right, the site questions can be pasted straight into emails, and the cover note prepares the manager for Friday. | All 40 records are clean, every discrepancy is settled under the office's rules, the error rates are right, and the four queries can be pasted into emails. Most professionals would miss or miscode at least one trap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the verified CSV with all 80 scanned pages, 40 fields per form, with the values overlaid on the scans: no mismatch, apart from the changes DM-07 3.5 calls for
- Checked the CSV layout: 40 rows, sorted by STUDYID, the same 40 columns in order, KEYER and KEYDATE removed, MM/DD/YYYY and MM/YYYY formats kept
- Compared entry 1 and entry 2 by code: 33 differing fields on forms keyed twice (including ID 10283 for 10238) and 19 changes from first entry, both matching the summary
- Checked the Corrections tab against that comparison: all 43 required rows are present, none extra, with correct entry values, verified values and PDF pages
- Recounted keying errors under DM-07 section 6: James 13/1600 = 0.81%, Eric 28/1560 = 1.79%, and Eric without the 10236 slip 23/1560 = 1.47%, all as stated
- Re-ran the validity checks on the verified file: only 20116 (V5), 30066 (V9) and 40087 (V6) still flag, each left as written with a query under 3.5g; 10245 A1\_DOB is -7 with a query under 3.5f
- Checked the special cases (yearly income, 20-25 range, double circle, crossed-out answer, No with follow-up, blank E1, blank DATEC, callback note) against DM-07: all handled correctly
- Checked the site queries: coordinators, sites, dates, modes and quoted answers match the transmittal and forms, and the wording can be used without seeing the form
- Checked the summary formulas and the template structure: formulas give the stated values, every line is filled, and headings are unchanged
- Checked the cover message against the files: every figure and claim tested agrees

Inspector 2:

- Read all 40 scanned forms (80 pages) field by field against KCS\_B14\_verified.csv: every value matches the form, or the DM-07 rule that applies to it.
- Checked the CSV structure: 40 rows, sorted by STUDYID, the same 40 variables in the same order, KEYER and KEYDATE removed, dates as MM/DD/YYYY and MM/YYYY. No faults.
- Compared the two entry files in code, pairing 10283 with 10238: 33 fields differ, which matches the batch summary.
- Rebuilt the list of rows DM-07 5.1 requires: 43 rows, the same 43 as in the Corrections tab. Entry and verified values all match the source files.
- Checked PDF page numbers, reason codes and SOP references in the Corrections tab against the scans, transmittal and DM-07: all correct.
- Recounted keying errors under DM-07 section 6: James 13/1600 = 0.81%, Eric 28/1560 = 1.79%. Without the five-field slip Eric is at 23/1560 = 1.47%. All match.
- Counted fields changed from first entry to the verified file: 19, which matches.
- Ran checks V1 to V11 on the verified file: only 20116 (V5), 30066 (V9, 21 years) and 40087 (V6) fail. These are the three left as written and queried under 3.5g.
- Checked the special cases: 10245 DOB to -7, 20119 and 30063 follow-ups to -8, 20121 E1 to 1, 30064 date from the transmittal, 40092 A4 to 4 from the callback note, 40090 midpoint 23, 10237 yearly income to 2300. All follow DM-07.
- Checked the four site queries: coordinator names, dates, modes and quoted answers are correct, and each can be asked without seeing the form.
- Compared the log with the template: all tabs and headings are intact, the formulas cover the right ranges, and the text is readable in the page images I opened.
- Checked the figures and statements in message.md against the files: all agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Verified file: 40 records x 40 variables, sorted by STUDYID, no KEYER/KEYDATE. Second-entry ID 10283 is form 10238 (form label and transmittal). 19 fields change from first entry.
   - The work **agrees**
2. The two entries differ in 33 fields on the 39 forms keyed twice (counting the Study ID once as 10238). First entry wrong, second right (8): 10233 A3=2; 10241 C4=-7 (2 and 3 both circled); 10243 A6=08/23/2015; 10250 C2=1; 20114 DATEC=05/21/2026; 20123 A11=1840; 30062 D7=4; 40088 A8=3. Neither right (1): 10246 A11=2175 (keyed 2715 and 2157).
   - The work **agrees**
3. Second entry wrong, first right (24): 10238 STUDYID; 10231 A1=04/11/1961; 10236 D4-D8=2,4,5,3,4 (row slipped); 10239 A2=1; 10240 A11=1850; 10244 B1d=2; 10247 E2=6; 10248 D3=2 (4 crossed out); 20115 MODE=3; 20118 A10=32; 20120 C5=0; 20124 A7=10/2022; 30063 SITE=3; 30065 A10=-8; 30067 D2=5; 40089 A4=3; 40090 A10=23 (20-25, midpoint 22.5 rounds up); 40093 C1=2 and C2=3; 40094 D6=-9.
   - The work **agrees**
4. Both entries agree but are wrong, found by validity checks (3): 10234 A10=-8, not -9 (V7); 10237 A11=2300, from \$27,600/yr divided by 12 (V8); 20122 A7=08/2019, not 08/2009 (V5). Form 20117, keyed once: B2=4, not 3, found by reading the form.
   - The work **agrees**
5. Not keying errors, changed under SOP 3.5 (6): 10245 A1=-7 (wrote the survey date as birth date); 20119 A10=-8 (A9 is No); 20121 E1=1 (blank, but E2=3 and E3=4); 30063 E2=-8 (E1 is No); 30064 DATEC=05/28/2026 from transmittal; 40092 A4=4 from 6/3 callback note.
   - The work **agrees**
6. Four site queries: 10245 caregiver birth date (Dominguez, set to -7); 20116 child born 09/14/2018 but moved in 03/2017 (Romero, left as written); 30066 grandparent born 1995 with child born 2016 (Whitfield, left); 40087 A5=3 exceeds A4=2 (Soto, left).
   - The work **agrees**
7. Keyer error rates: James (first entry) 13 errors / 1,600 fields = 0.81%, not flagged. Eric (second entry) 28 errors / 1,560 fields = 1.79%, over the 1.00% limit.
   - The work **agrees**
8. Corrections tab has 43 rows: 33 differences, 3 agreed-but-wrong fields, 1 on single-keyed form 20117, and 6 SOP 3.5 changes. The three queries that change no value are only on the Site queries tab.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
