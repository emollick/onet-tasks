# Code and compile quarterly exit interviews

[All jobs](../../../README.md) › [Office support](../../README.md) › [Interviewers, Except Eligibility and Loan](../README.md) › everyday assignment for O\*NET task 2629

> **O\*NET task:** Compile, record, and code results or data from interview or survey, using computer or specified form.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn 43 telephone exit interview forms and a call log into a fully coded 64-record data file with code counts for an electronics manufacturer. |
|:---|:---|
| Employer (invented) | Almaden Exit Research, San Jose, CA |
| To hand over | Excel workbook with coded data and counts sheets |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; GPT-6.2 Sol: nothing; Kimi K3.1 Pro: nothing; Muse Ember: nothing; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Almaden Exit Research – Work Order 2618**
>
> **Title:** Monterra 26Q2: code and compile exit interviews  
> **Opened by:** Andrea Lindqvist, Project Manager (andrea.lindqvist@almadenexit.com)  
> **Assigned to:** Dylan Rogers  
> **Opened:** Tuesday, July 14, 2026  
> **Due:** Thursday, July 16, 2026, end of day  
> **Client:** Monterra Electronics Manufacturing
>
> Dylan,
>
> The Monterra second quarter wave closed on Friday, July 10. Please build the coded data file from the interview forms.
>
> There are 64 people in the sample and 43 interviews, two of them partials. Every one of the 64 gets a row. The 43 get their answers recorded and coded. The rest get a final disposition from the call log.
>
> Attached:
>
> - `Monterra_26Q2_interview_forms.pdf`: the 43 forms, one page each, in record ID order
> - `Monterra_26Q2_sample.xlsx`: the client's separation list, with dates and final base rates
> - `Monterra_26Q2_call_log.csv`: all call attempts
> - `Exit_Coding_Manual_v4.2.docx`: record layout, code lists and coding rules
> - `Monterra_26Q2_coded_TEMPLATE.xlsx`: blank file to fill in
>
> Code to manual v4.2. Use the template as it is, both sheets:
>
> 1. Coded Data: one row per record, every column, verbatims included.
> 2. Counts: filled in from your coded data.
>
> Where an answer could reasonably go two ways, pick the code you think fits best and say why in CODER_NOTE. Don't hold the file for it.
>
> Save it as `Monterra_26Q2_coded.xlsx` and attach it to this work order. Gregory Martinez loads it Friday morning. Vincent Kim in Monterra HR gets the same file, so nobody's name should be left in the verbatims.
>
> I don't need a write-up. The report is a separate work order.
>
> Andrea

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exit\_Coding\_Manual\_v4.2.docx](inputs/Exit_Coding_Manual_v4.2.docx) · Word document, 44 KB
- [Monterra\_26Q2\_call\_log.csv](inputs/Monterra_26Q2_call_log.csv) · CSV table, 9 KB
- [Monterra\_26Q2\_coded\_TEMPLATE.xlsx](inputs/Monterra_26Q2_coded_TEMPLATE.xlsx) · Excel workbook, 16 KB
- [Monterra\_26Q2\_interview\_forms.pdf](inputs/Monterra_26Q2_interview_forms.pdf) · PDF, 134 KB
- [Monterra\_26Q2\_sample.xlsx](inputs/Monterra_26Q2_sample.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Monterra\_26Q2\_coded.xlsx](output/Monterra_26Q2_coded.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="396"></a>

Covering note. The graders had it too.

> Andrea,
>
> `Monterra_26Q2_coded.xlsx` is attached, with both template sheets filled in. Columns and layout are unchanged.
>
> **Dispositions (64 records)**
>
> | Code | Disposition | Records |
> |---|---|---|
> | 110 | Complete | 41 |
> | 120 | Partial | 2 (045, 054) |
> | 210 | Refusal | 6 |
> | 310 | No contact | 8 |
> | 320 | Contact, no interview | 3 |
> | 330 | Language barrier | 1 |
> | 410 | Bad number | 3 |
>
> **Please look at these before Gregory loads it.** Each is coded, with the reason in CODER_NOTE except for 038:
> - **035:** The car was broken into twice in the company lot. I coded 901 Other for Q1 and Q4 with no safety alert, because R described theft, not a work hazard. If you read it as 403 Safety, change Q1_PRIM and Q4_1, the alert if you want one, and the matching Counts lines.
> - **009, 032, 037:** The second reason in Q1 overlaps the first. I kept both because the interviewer asked Q1b, which is only for more than one reason.
> - **020, 022, 047:** Q4 could have gone another way. The alternative code is in the note.
> - **038:** The only phone gave no answer, then came back disconnected, so I used 410. Non-interview rows stay blank after ATTEMPTS, so the file has no note on it.
>
> **Names:** All personal names and the one new employer name are out of the verbatims. In 030 and 037 the form names someone without giving a role, so I entered [supervisor]. Some answers could still identify people from the details, 018 and 030 especially. Both are harassment or retaliation alerts, so you may want to reread them before the file goes to Vincent.
>
> **For follow-up outside the file**
> - **Alerts:** Five interviews carry alert codes: 011 (wage and hour), 012 and 037 (safety), 018 (harassment), and 030 (retaliation and falsified records). The forms and call log don't show whether these were phoned to Monterra on the day.
> - **046:** R wants to come back when she or he can, and asks whether their years of service would be kept. Someone at Monterra would need to answer that.
>
> Dylan

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 64 people are recorded. Answers, dates, call results and totals match the source files, names are removed from the quotes, and the judgement calls are sensible and explained. It can be loaded and sent as is.
- **Nothing** (counts). All 64 people are there, answers match the interview forms, names are removed, pay and date figures check out, and the totals agree with the data. Judgment calls are sensible and explained, so it can be loaded.
- **Nothing**. All 64 people are in the file, the answers match the interview forms, the codes follow the manual, the totals agree with the data, and names are removed. Judgement calls are explained, so it can be loaded and sent.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The file is complete and ready to load: all 64 people have a correct row, answers match the interview forms word for word with names masked, and every count ties to the data. Close coding calls are explained, and no mistakes were found.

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
| What it does best | All 64 records are coded to the manual's rules, verbatims match the forms word for word, and every count ties to the data. | All 64 records are coded to the manual, and every count matches the coded data, with names removed and close calls explained. | All 64 records are coded to the manual, with word-for-word answers, names removed, correct pay and date calculations, and short reasons for close calls. |
| What holds it back | A few close calls could be argued, such as labelling a named person "supervisor" when the form never states his role. | A few close calls, such as a second reason added beside training or health, could be argued the other way, though most are noted. | Two people named without a role were entered as "supervisor" on inference, though the notes say so openly. |
| Why this grade | I checked dates, call counts, pay changes, verbatims and totals against the source files and found no errors. Names are removed, close calls are explained briefly, and the file can be loaded as is. Most coders would slip somewhere. | Dates, tenure, pay changes, call outcomes and counts all checked out, and no names remain in the quoted answers. Most people coding 43 interviews by hand would leave several slips; this file can be loaded as is. | I checked ratings, quotations, call attempts and tenure against the source files and found no errors. Most experienced coders would make a few slips across 64 records and 43 columns. This file can be loaded as it stands. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every record is there, and the answers, dates, pay figures and totals match the source files. Names are removed and judgement calls explained. One unmentioned assumption, that "Bruce" was a supervisor, is sensible and changes nothing.
- **Nothing** (counts). All 64 people are recorded, answers match the forms, totals agree with the rows, and names are removed. Judgement calls are explained. The unmentioned assumption about one supervisor is reasonable and changes nothing anyone would do.
- **Nothing**. All 64 people are recorded, answers match the interview forms, names are removed, and the totals agree with the data. Judgement calls are explained. The unmentioned assumption about one supervisor is sensible and changes nothing important.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says only interviews 030 and 037 name someone without stating their role. Interview 009 does too: "Bruce" was entered as the supervisor, and a second leaving reason rests on that. The assumption is plausible but should have been disclosed. *(missing)*

The verdict: The data file is complete and accurate: all 64 people have the right outcome, answers match the forms, names are removed and the counts add up. The only slip is one undisclosed assumption that a person named in interview 009 was the supervisor.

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
| What it does best | All 64 records are coded correctly to the manual, with ratings, pay percentages, dates and verbatims matching the forms and sensible notes on close calls. | All 64 records are filled in to the manual, with verbatims word for word, names removed, and close coding calls explained in notes. | All 64 records are coded to the manual, the counts match the data, and close calls are explained with the alternative code named. |
| What holds it back | The message misses that interview 009 also names someone without a role, so that supervisor assumption goes undisclosed. | It assumed "Bruce" in interview 009 was the supervisor, rested a second reason on that, and did not say so. | In interview 009 it assumed a named person was the supervisor, rested a second leaving reason on that, and did not disclose it. |
| Why this grade | Hand-coding 43 interviews usually leaves several wrong codes or copying slips. I checked ratings, pay, dates and call histories against the sources and found none. Names are removed, and doubtful calls are flagged briefly before loading. | Verbatims, ratings, call counts and dispositions matched the source forms and call log when checked. Debatable codes are explained and privacy risks flagged. Most experienced coders would leave several small errors in a file this size. | The file can be loaded as it stands: codes follow the rulebook, totals agree, and names are removed. Most experienced coders would leave several coding or counting slips across this many records; only one small undisclosed assumption was found here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Checked all 64 rows against the sample file for site, department, title, hire and separation dates, tenure years and tenure band: no differences.
- Counted call attempts per record from the call log and worked out every final disposition from manual section 3 (41/2/6/8/3/1/3): all match, including 017 and 038 as 410 and 007 as 310.
- Compared all 43 forms by script with the file for verbatims (Q1a, Q1b, Q4, Q5, Q10). The only changes are the bracketed replacements for names and the new employer. No names are left.
- Compared all 344 ratings by script, and read interview date, interviewer, language, Q8 and Q9 against the forms: all match.
- Recounted Q2 timing in days from the section 8 rules for each record: all codes correct.
- Recalculated Q7 percent change and pay code, with hourly and annual pay at 2,080 hours: all correct, including 034 at 12.5% and 040 at 5.02%.
- Read Q1, Q4, Q5, Q6 and the alert codes against the manual for all 43 interviews: all are defensible, and most close calls are explained in CODER\_NOTE.
- Recalculated every line of the Counts sheet from Coded Data, including the rating means: all match.
- Compared the workbook with the template: headers, labels, sheet order and date formats are unchanged, and non-interview rows are blank after ATTEMPTS.
- Checked the message's figures and record references against the file: correct, except that its list of names entered without a stated role is incomplete.

Inspector 2:

- Sample fields (site, dept, title, hire and separation dates): all 64 rows match the client's list
- Tenure years and bands recalculated from the two dates: all 64 correct
- Final dispositions worked out again from the full call log with the section 3 order: 41/2/6/8/3/1/3, all correct, including 007 (310), 017 and 038 (410)
- Attempts counted from the call log: all 64 match
- Interview date, interviewer and language against the 43 forms: all match
- Q3 ratings, Q8 and Q9 read from the forms: all match, and partials 045 and 054 carry the not-asked codes
- Q2 recoded for all 43 with the 15th/5th/25th and mid-season rules: all bands agree
- Q7 percentages and pay codes recalculated against final base rates, with 2,080 hours used for 034: all agree
- Q1, Q4, Q5, Q6 and alerts coded independently against manual v4.2: all codes are right or defensible, and the close calls are nearly all explained in CODER\_NOTE
- Verbatims compared word for word with the forms: the only differences are the bracketed replacements for Bruce, Scott, Scott Kaplan and Corvane Medical
- Counts sheet recalculated from Coded Data: every line and all eight means agree
- Template check: headers, labels, column order and both sheets unchanged, with dates stored as real dates in mm/dd/yyyy
- Cover message claims (disposition table, alerts, records flagged, reason for 038): all agree with the file

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook contains the requested coded records and counts, with coding decisions noted and names removed from verbatims.
- **GPT-6.2 Sol (OpenAI): nothing**. The workbook is ready to load and share. All 64 records are present, including both partial interviews. The Counts sheet agrees with Coded Data, and the verbatims are complete with names redacted.
- **Kimi K3.1 Pro (Moonshot AI): nothing**. The workbook includes all 64 records and both required sheets. Coding, dispositions, calculations, redactions and counts reconcile to the supplied materials and manual, so it is ready to load and share.

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The one undisclosed 'supervisor' label is plausible, affects only a minor extra reason in interview 009, and changes no counts or loading, so the file can be used as handed in.
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. The file is complete and internally consistent: 64 rows, all counts reconcile, verbatims are de-identified. The one gap is record 009, where 'Bruce' was assumed to be the supervisor without saying so, and a Q1 code depends on it.
  - Add a CODER\_NOTE to record 009 disclosing that 'Bruce' was taken to be the direct supervisor, on which its Q1 contributing code 302 depends, and correct the message's list. (5 minutes)

After they looked for mistakes themselves:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. The file is complete and usable as it stands: all 64 records present, 43 interviews coded verbatim from the forms with names redacted, dispositions match the call log, and the Counts sheet ties exactly to the coded data.
  - It found no mistake that matters.
- **Muse Ember (Meta): nothing**. All 64 records, 43 coded interviews, dispositions, verbatims with names removed, and Counts tie to the manual, sample, call log and forms; ambiguous calls are explained in CODER\_NOTE as requested.
  - It found no mistake that matters.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Final dispositions for 64 records: 110 complete 41, 120 partial 2, 210 refusal 6, 310 no contact 8, 320 contact without interview 3, 330 language barrier 1 (M26Q2-026), 410 bad number 3 (M26Q2-006, -017, -038). From applying the manual's ordered list to the 204 call log rows. M26Q2-007 is 310, not 410, because its second number was live.
   - The work **agrees**
2. Partials are M26Q2-045 (broke off after Q4; Q5 onward coded not asked) and M26Q2-054 (broke off after Q5; Q6 onward coded not asked). Coded base is 43; the other 21 rows are filled only through ATTEMPTS.
   - The work **agrees**
3. Q1 primary reason counts (reason picked in Q1b, or the only reason in Q1a): 101, 201, 203 and 401 have 3 each; 404, 501, 701, 702 and 703 have 2 each; 21 other codes have 1 each, including 801 (M26Q2-003) and 901 parking lot break-ins (M26Q2-035). Most frequent by any mention: 101 base pay 7, then 302 supervisor direction 5, then 201 and 203 with 4 each. Differences of one or two on judgment codes are reasonable if noted.
   - The work **agrees**
4. Q7 pay change against final base rate: lower 5, about the same 4, up to 10% higher 16, over 10 to 20% higher 5, over 20% higher 1 (M26Q2-024, +20.5%), higher with no amount 1, don't know 1, refused 1, not applicable or not asked 9. Check cases: M26Q2-014 is -1.8%, so about the same; M26Q2-034 is \$80,000 against \$34.20 x 2,080 = +12.5%; M26Q2-043 is -40.6%.
   - The work **agrees**
5. Q2 first thought of leaving, counted in days to separation date: under 30 days 4, 30-90 days 17, 91-180 days 11, 181-365 days 5, over 365 days 4, from the start 2 (M26Q2-002, -009).
   - The work **agrees**
6. Q6 status: full time 31, part time 2, self-employed 1, looking 3, not looking 4, not asked 2. Employer type: contract electronics 5, other manufacturer 12, technology 3, logistics 4, health care 3, retail/food/hospitality 4, public school 1, refused 1, not applicable or not asked 10.
   - The work **agrees**
7. Alerts in 5 interviews: M26Q2-011 wage and hour (3, mentioned only in Q10), M26Q2-012 safety (1), M26Q2-018 harassment (2), M26Q2-030 retaliation and falsified inspection (2 and 4), M26Q2-037 safety (1).
   - The work **agrees**
8. Names to mask in verbatims: supervisors in Q1a of M26Q2-009, -011, -016, -030 and -037; new employer's name in Q10 of M26Q2-062. Rating means excluding 7-9: lowest is management communication 2.35, then chances to advance 2.69; highest is safety and conditions 3.63.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
