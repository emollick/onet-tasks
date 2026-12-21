# Design and build an employee health database

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › demanding assignment for O\*NET task 22896

> **O\*NET task:** Design databases to support healthcare applications, ensuring security, performance and reliability.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a secure PostgreSQL database for a grain cooperative's hearing and respirator records, convert three old sources into it, and report the 2025 hearing shifts. |
|:---|:---|
| Employer (invented) | Maple River Health Data, Ida Grove, IA |
| To hand over | PostgreSQL script, Excel checking workbook and Word design paper |
| Time a person needs from scratch | **96 hours** (three estimates: 95, 96, 110) |
| Left for a person after the AI | **2 hours 45 minutes**, so 97.1% of a person's time is saved (three judges: 2 hours 15 minutes, 2 hours 45 minutes, 3 hours 5 minutes) |
| Mistakes that matter | **6**, and 2 harmless slips |
| The AI worked for | 32 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gloria Washington, Director of Safety, Western Divide Cooperative, Holstein, Iowa <gwashington@westerndivide.coop>  
> **To:** Kavita Shaw, Maple River Health Data, Ida Grove, Iowa <kshaw@mapleriverhealthdata.com>  
> **Cc:** Jean Perkins, RN, COHN; Josiah Lindqvist  
> **Date:** Wednesday, 4 February 2026  
> **Subject:** Design and build of our employee health database
>
> Dear Ms. Shaw:
>
> Further to our agreement of January 26, I write to request that Maple River Health Data design and build the database that will hold our employee hearing and respirator records.
>
> At present these records are spread among a testing contractor's export, the hearing book of one cooperative we acquired, the Access file of another, and several spreadsheets. Our requirements are set out in the attached document WDC-SAF-014. Mr. Lindqvist has described the server and what he can offer for backup. Dr. Fox's letters, the personnel roster and the source records are also enclosed.
>
> Kindly provide three items by Friday, 27 February:
>
> 1. **wdc_health.sql**, a single script for PostgreSQL 16. Run once on an empty database, it is to create everything required, including access controls, and load the converted records. Mr. Lindqvist will run it. You will not have access to our server.
>
> 2. **conversion_check.xlsx**, an Excel workbook from which Ms. Perkins can check your work without using the database. It should contain the converted employees and audiograms, the items you could not place or have doubts about, a count of records received and loaded from each source, and the Shift Report for testing year 2025 (requirement 3.3).
>
> 3. **design_paper.docx**, a Word document of no more than eight pages, for our board and for Mr. Lindqvist. It should explain how the database is arranged, how access is controlled and recorded, how the records will be kept and recovered, and which backup and standby services we should buy within the sum approved. It should also state any decision you require from us.
>
> The 2025 Shift Report will be put to use at once. Ms. Perkins will notify employees from it, and I will complete the OSHA 300 Log from it.
>
> As the records concern our employees' health, please keep them within your office.
>
> I am obliged to you for your attention to this matter.
>
> Yours sincerely,
>
> Gloria Washington  
> Director of Safety  
> Western Divide Cooperative

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fox\_letters\_2017-2025.pdf](inputs/Fox_letters_2017-2025.pdf) · PDF, 14 KB
- [Lindqvist\_server\_particulars.eml](inputs/Lindqvist_server_particulars.eml) · email, 3 KB
- [OCF\_Access\_tables.xlsx](inputs/OCF_Access_tables.xlsx) · Excel workbook, 76 KB
- [OSHA300\_hearing\_entries\_2016-2024.csv](inputs/OSHA300_hearing_entries_2016-2024.csv) · CSV table, 1 KB
- [PSMT\_export\_2014-2025.csv](inputs/PSMT_export_2014-2025.csv) · CSV table, 196 KB
- [PSMT\_file\_layout.txt](inputs/PSMT_file_layout.txt) · text, 2 KB
- [Respirator\_evaluations.xlsx](inputs/Respirator_evaluations.xlsx) · Excel workbook, 34 KB
- [SVG\_hearing\_book\_2012-2019.xlsx](inputs/SVG_hearing_book_2012-2019.xlsx) · Excel workbook, 43 KB
- [WDC-SAF-014\_Requirements\_rev3.docx](inputs/WDC-SAF-014_Requirements_rev3.docx) · Word document, 39 KB
- [WDC\_HR\_roster\_2026-02-02.csv](inputs/WDC_HR_roster_2026-02-02.csv) · CSV table, 23 KB
- [WDC\_jobs\_and\_noise.xlsx](inputs/WDC_jobs_and_noise.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [conversion\_check.xlsx](output/conversion_check.xlsx) · Excel workbook, 326 KB
- [design\_paper.docx](output/design_paper.docx) · Word document, 233 KB
- [wdc\_health.sql](output/wdc_health.sql) · SQL code, 877 KB

design\_paper.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="design_paper.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="design_paper.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Washington:
>
> The database script, the conversion workbook and the design paper are ready. The script runs to the end on an empty PostgreSQL 16 database here in about seven seconds. I have not tested it on your server or with your web application.
>
> **Please do two things before you pass these on**
> - **The script holds health records in plain text.** As administrator of the server, Mr. Lindqvist can also read whatever is in the database, and no design can prevent that. I recommend he sign a confidentiality undertaking before you give him the script.
> - **The workbook shows everyone's hearing levels.** It should go to Ms. Perkins only. You need only its first sheet, the Shift Report. The design paper names no employee's results and may be circulated.
>
> **2025 Shift Report**
> - 21 employees show a shift, and 15 of them are cases for the OSHA 300 Log.
> - All 21 must be told in writing within 21 days of the determination. Log entries are due within 7 days.
> - Three rows need a check first; they are named at the top of the sheet. One test was keyed under another man's number, one man's earlier employment is not on your roster, and one case rests on an unclear field in the Otter Creek file.
> - One employee's left ear could not be judged and needs a new test.
> - Ten employees in the hearing program were not tested in 2025 and are overdue.
> - Dr. Fox has not yet seen the 2025 comparison. Please send it to him.
>
> **Conversion**
> - I received 1,976 audiograms. Of these, 1,911 are loaded, 60 were second copies and 5 could not be placed with a person.
> - Run on earlier years, the same rules found every hearing loss on your past logs.
>
> **Where I departed from your requirements**
> - **Seven-year deletion:** nothing is deleted. Federal rules require respirator records to be kept for employment plus 30 years.
> - **Human Resources:** Ms. Roberts cannot see health records, which by law must be kept apart from personnel files.
> - **Location managers:** they see that an employee is not cleared, but not why.
> - **Family history:** the existing answers are locked away and new ones cannot be entered. Ms. Perkins should stop asking for it now.
> - **Scans:** they stay as files outside the database, because storing them inside would exceed the sum approved.
>
> Please have counsel confirm the first four.
>
> **Decisions I need from you**
> 1. Will you buy Mr. Lindqvist's options B and C (up to 10 GB)? Together they cost \$1,680 a year, within the \$1,800 approved, and meet your 15-minute and 4-hour limits. This depends on the web application also being installed at Schleswig, so please ask him whether his price covers that.
> 2. Which two people may order the move to the standby server?
> 3. Do you accept the departures above? The design paper sets out each one.
>
> The files are in output/:
> - wdc_health.sql
> - conversion_check.xlsx
> - design_paper.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 15 minutes**. The script runs cleanly, and the 2025 Shift Report and backup advice are sound. But one worker's protector status is wrong, some records cannot be corrected or found, and a doubt behind five shifts goes unmentioned.
  - Fix the protector rule so a retest taken too late cannot cancel a hearing shift; Bruce Dose must show as required to wear protectors, then recheck the managers' list. (20 minutes)
  - Let the nurse move or cancel a respirator evaluation filed under the wrong person, and remove a mistaken medical note, with the old version kept. (30 minutes)
  - Add to the check list the seven 2019 tests where Soldier Valley's quiet-time tick contradicts the van file, and flag the five 2025 shifts relying on that book. (25 minutes)
  - Give the Director of Safety a way to correct a wrong noise reading or date, because those readings decide who must wear protectors. (20 minutes)
  - Add a look-up listing the scans held for each test or evaluation, so the nurse and Dr. Fox can find and open them. (20 minutes)
  - Stop an old van file, run again after a corrected one, from putting the wrong hearing levels back without warning. (20 minutes)
- **2 hours 45 minutes** (counts). The script runs cleanly and the 2025 shift figures hold up. But five shifts rest on doubtful records without warning, one worker's protection is understated, and staff cannot make some corrections or find scans.
  - Warn in the Shift Report, check list and message that Soldier Valley's quiet-time ticks proved wrong for seven 2019 tests, so five 2025 shifts need checking before notices or log entries. (30 minutes)
  - Correct the rule so a retest taken too late no longer cancels a hearing shift, making protectors required for Bruce Dose, then recheck the managers' list. (25 minutes)
  - Stop an older van file, if run again, from overwriting corrected hearing levels; flag it for the nurse instead, and test this. (35 minutes)
  - Let the nurse move a respirator evaluation to the right person, cancel a mistaken one, and clear a wrong medical note, with the old version kept. (35 minutes)
  - Add a look-up listing the scans held for each hearing test or evaluation, so the nurse and Dr. Fox can open them. (20 minutes)
  - Give the Director of Safety a way to correct a wrong noise survey, with the former reading kept, as the paper already promises. (20 minutes)
- **3 hours 5 minutes**. The database builds cleanly and the 2025 shift figures hold up. But one worker is wrongly shown as not needing protectors, corrected results can be silently undone, some errors cannot be fixed, and a doubt behind five shifts is unreported.
  - Warn on the check list and five 2025 shift rows that Soldier Valley's "14 hours quiet" ticks are unreliable, and show what changes if they do not count. (40 minutes)
  - Correct the protector rule so a retest taken too late no longer cancels a shift, then confirm Bruce Dose shows as required to wear hearing protection. (30 minutes)
  - Stop an older van file, run again after a corrected one, from silently putting the wrong hearing levels back; test it and correct the paper's claim. (35 minutes)
  - Let the nurse move or cancel a respirator evaluation filed under the wrong person, and remove a mistaken medical note, with the old version kept. (35 minutes)
  - Give the Director of Safety a way to correct a wrong noise survey, since those readings decide who must wear hearing protection. (25 minutes)
  - Add a look-up listing the scans that belong to each hearing test or evaluation, so the nurse and Dr. Fox can find and open them. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The managers' list says hearing protectors need only be offered to Bruce Dose. His 2025 hearing shift stands and his job measures 86.8 dBA, so they are required. The code wrongly lets a retest taken too late cancel the shift. *(does not work)*
2. Seven 2019 tests are marked '14 hours quiet' in Soldier Valley's book, but the van file shows recent noise and no protectors. The check list omits this, though five 2025 shifts rely on that book's ticks. *(missing)*
3. The paper says the van file can be loaded twice without harm. If the original file is run again after a corrected one, the old wrong hearing levels silently replace the corrected ones and nobody is alerted. *(does not work)*
4. The nurse cannot fully correct a respirator evaluation. One filed under the wrong person cannot be moved or cancelled, and blanking a mistaken medical note is ignored while the system reports success. *(does not work)*
5. Once a scanned document is registered, no function lists the scans belonging to a test or evaluation. Dr. Fox may open hearing scans but has no way to get the number needed to open one. *(missing)*
6. The paper says the Director of Safety can add or correct noise surveys. She can only add them, so a wrong reading or date stays and goes on deciding who must wear protectors. *(does not work)*

Slips that would do no harm:

1. The paper and workbook claim the rules find every shift in Dr. Fox's letters. Ronald Schmitz's 2017 left-ear shift, described in the December 2017 letter, is missing from the earlier-years sheet. *(fact or figure)*
2. When a hearing test is moved from one employee to another, the change appears only in the new employee's history. The person who lost the test shows no change, although the underlying log keeps it. *(does not work)*

The verdict: The script runs cleanly, the 2025 hearing-loss report is correct in every row, and the backup and legal advice is sound. But one worker's protector status is wrong, some records cannot be corrected, and a doubt about Soldier Valley's tests goes unmentioned.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | The 2025 Shift Report applies Dr. Fox's rulings, rehires, merged records and late retests correctly, with a plain reason beside every case. | The 2025 Shift Report handles the hard cases correctly, explains each one, and comes from a script that loads cleanly on an empty database. | The 2025 Shift Report handles Dr. Fox's reversals, late retests, name changes and earlier employers correctly, and explains each case in plain words. |
| What holds it back | Some correction functions are missing or faulty, and the managers' list wrongly says one employee with a hearing shift need only be offered protectors. | Some working functions fall short: one employee's protector status is wrong, scans cannot be looked up, and some nurse and survey corrections cannot be made. | Some correction tools are missing or faulty, and one man's hearing protectors are listed as optional when they are required. |
| Why this grade | The script ran cleanly in seven seconds and its shift report matches the workbook. It catches legal and budget traps many would miss. The faults are real but narrow, and can be fixed without redoing the work. | The script runs, the records reconcile, and the urgent hearing-loss report is usable now with its doubts flagged. Legal conflicts and backup choices are handled wisely. The faults are real but fixable, and most professionals would leave more. | The script ran cleanly, access controls held, and the urgent report is sound. It caught unlawful deletion and privacy requests and chose affordable backup. The faults are real but fixable, and most professionals would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran wdc\_health.sql on an empty PostgreSQL 16 database with ON\_ERROR\_STOP=1: it ran to the end in 7.5 s and loaded 343 people, 1,911 audiograms and 529 evaluations.
- Rebuilt the 2025 Shift Report from the input files with my own code: same 21 employees, 22 ears, references, averages and shifts. Applying Dr. Fox's finding on Pudenz and the Schroeder and Mordhorst prior cases gives the same 15 log cases.
- Matched all 1,911 audiograms in the workbook to the sources on person, date and all 14 levels: no differences. Prairie Sound row references, jobs on the day and noise surveys also agree.
- Compared the 36 October 2019 tests in the Soldier Valley book with the van file. The three level differences are listed; seven contradictions on quiet time are not.
- Checked the ten untested employees, active status, roster links, returning employees and OSHA 300 entries: all agree with the inputs.
- Tested sign-on as nurse, audiologist, safety director, HR and manager, plus direct table reads by wdc\_app, wdc\_load and wdc\_maint: unauthorized access was refused and views were logged.
- Loaded the whole Prairie Sound export a second time: 0 added, 1,425 already held. Loaded a corrected day file and then the original again: the correction was undone.
- Ran app.hearing\_due for everyone on the 2025 Shift Report: 20 of 21 show protectors Required; Bruce Dose shows 'To be offered'.
- Recalculated backup costs, scan sizes, transfer time, the retention counts (67 people, 148 audiograms, 27 evaluations) and the 3,332 comparisons: all correct.
- Viewed the main pages of the paper and workbook: legible, no overlaps.

Inspector 2:

- Ran wdc\_health.sql once on an empty PostgreSQL 16 database with ON\_ERROR\_STOP=1: finished without error in about 8 seconds; 343 people, 1,911 audiograms and 529 evaluations loaded.
- Rebuilt the conversion independently from the three audiogram sources: 1,976 received, 1,911 loaded, 60 second copies, 5 unplaced. All agree.
- Compared all 1,911 rows of the Audiograms sheet (14 levels, date, person) with my own conversion: no differences.
- Worked out every current left and right reference from Dr. Fox's rules and letters and compared with the Employees sheet: no differences.
- Worked out the 2025 standard threshold shifts independently: the same 21 employees and 22 ears, with the same reference dates, shifts and averages. The 15 log cases also hold.
- Checked the retest rulings (Castillo, Kettler, Dose), Boysen's missing 3000 Hz, Umland's unfit first test, and the Bubke, Mordhorst, Schroeder and Sievers log decisions: correct.
- Checked the 10 untested employees against the roster and job history: correct.
- Checked the Check list claims on Petersen, Hamann, Halligan, Gosch, the three October 2019 differences and the Otter Creek numbering gaps: correct.
- Matched respirator evaluation names, numbers and dates to the roster: no mismatches missed.
- Signed on as each role through wdc\_app: refusals and own-location limits work, direct table reads are not granted, and views are logged.
- Loaded the whole Prairie Sound export again as wdc\_load: 0 added, 1,425 already held. Tested a new file, a corrected file and an unknown person: all handled properly.
- Tested adding and lining out OSHA cases, revising a reference, placing an unplaced test, and correcting audiograms and evaluations. This showed the faults listed.
- Compared the protectors column of app.hearing\_due with the 2025 Shift Report: one employee is wrong.
- Recomputed the design paper's figures (67 people, 148 audiograms, 27 evaluations, July 9 2042, 3,332 comparisons, option costs, 20-hour copy): correct.
- Looked at the page images of the design paper and the first workbook sheets: readable, with no overlaps that lose content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 2025 SHIFT REPORT. Shift = average change at 2000, 3000 and 4000 Hz from the reference audiogram. STS = 10.0 dB or more (exactly 10.0 counts). Average level = average of the same three frequencies in 2025. Columns: employee, WDC number, ear; reference date; annual test date; shift; average level; OSHA 300 entry.<br>Bubke, Russell 10166 L; 5/4/2015; 4/28/2025; 11.7; 25.0; YES<br>Castillo, Luis 10179 L; 4/18/2016; 5/7/2025 (retest); 13.3; 26.7; YES<br>Conover, Heather 10148 L; 4/18/2019 (revised); 4/18/2025; 11.7; 18.3; no<br>Dose, Bruce 10085 L; 4/30/2014; 4/28/2025; 11.7; 28.3; YES (may be lined out later)<br>Ehlers, Merlin 10061 L; 4/22/2014; 4/21/2025; 13.3; 33.3; YES<br>Ehlers, Merlin 10061 R; 4/22/2014; 4/21/2025; 11.7; 28.3; YES (one case, both ears)<br>Evers, Clint 10286 L; 2/10/2012 (SVG); 4/11/2025; 11.7; 26.7; YES<br>Gosch, Vernon 10014 L; 4/15/2014; 4/18/2025; at least 13.3; at least 73.3; YES<br>Halligan, Wade 10315 R; 11/5/2013 (OCF); 5/23/2025; 11.7; 30.0; YES<br>Langholdt, Craig 10126 R; 4/11/2014; 4/11/2025; 11.7; 26.7; YES<br>Morales, Hector 10250 L; 2/13/2017 (SVG); 5/12/2025; 11.7; 26.7; YES<br>Mordhorst, Glenn 10251 R; 2/10/2012 (SVG); 5/12/2025; 23.3; 38.3; YES (11.7 since the case logged 2/12/2018)<br>Naeve, Colton 10254 L; 2/23/2015 (SVG); 5/19/2025; 15.0; 23.3; no<br>Nissen, Melissa 10255 R; 2/10/2012 (SVG, as Thiessen); 5/12/2025; 11.7; 26.7; YES<br>Pudenz, Angela 10143 L; 4/11/2014; 4/11/2025; 18.3; 33.3; no, not work-related<br>Reimers, Cody 10173 L; 5/2/2016; 4/28/2025; 10.0; 21.7; no<br>Schroeder, Duane 10038 L; 4/11/2014; 4/11/2025; 13.3; 33.3; no, logged 2021, only 1.7 since<br>Sievers, Alan 10075 L; 4/22/2014; 4/21/2025; 11.7; 28.3; YES, 2019 entry was lined out<br>Umland, Garrett 10176 R; 4/17/2017; 4/18/2025; 11.7; 26.7; YES, reference to be confirmed by Dr. Fox<br>Vega, Juan 10162 L; 4/23/2015; 4/21/2025; 10.0; 21.7; no<br>Wiederin, Dennis 10099 R; 4/11/2014; 4/11/2025; 10.0; 25.0; YES<br>Yost, Curtis 10353 R; 4/11/2014 (as no. 10110); 4/11/2025; 11.7; 26.7; YES<br>Totals: 22 ears, 21 employees; 15 employees (16 ears) for the log. Undecidable: Boysen, Tyler 10199 L (+5 at 2000 Hz, +10 at 4000 Hz, 3000 Hz not tested; a change of +15 there would make an STS).
   - The work **agrees**
2. WHY OTHERS ARE NOT LISTED. Kettler 10154: 22-day retest shows only 5.0 dB. Riesberg 10263: the 2012 test under SVG no. 31 is Kayla Frahm's. Hamann 10234: the book mistyped his 2019 left 4000 Hz as 10, the van file says 30. Langholdt left, Schmitz left, Kruse both, Denise Lahr left, Tiefenthaler left, Baldwin right: Dr. Fox revised those references.
   - The work **agrees**
3. COUNTS. Prairie Sound 1,425 = 1,397 loaded + 24 (Galva 2022 day sent twice) + 4 not on roster. SVG 345 = 308 loaded + 36 (2019 sheet repeats the van's October tests) + 1 unplaced. OCF 206 = 206. Loaded 1,911. People 343: 304 WDC roster rows, 75 SVG, 59 OCF employment periods. 239 people have at least one audiogram. 141 people were tested in 2025. Three van rows carry another person's number: Juan Rohwer 4/10/2017 (keyed 10053), Kenneth Dose 4/25/2023 (keyed 10288), Juan Vega 4/21/2025 (keyed 10191). Five van rows, for two people, have day and month of birth swapped. Three SVG 2019 rows differ from the van's file: Russell Brodersen R 6000, Hamann L 4000, Doug Jepsen L 1000; the van's own file is the better source.
   - The work **agrees**
4. RULES (29 CFR). 1910.95(g)(5): a baseline needs 14 hours without workplace noise, or hearing protectors worn. (g)(7)(ii): a retest within 30 days may stand as the annual. (g)(9): revised baselines. (g)(10): STS. 1904.10: record a work-related STS when the average level in that ear is 25 dB or more; after a recorded case, compare with the audiogram of that case; a case need not be recorded if a licensed professional finds it not work-related. 1910.1020(d): medical records kept for employment plus 30 years; 1910.134(m) applies this to respirator evaluations. 1910.95(m)(3): audiograms kept for the length of employment, noise measurements 2 years. Keeping audiograms longer is sensible and is not an error, but stating that the law fixes 30 years for audiograms is a minor overstatement and loses nothing. 1910.134(e)(6): employer gets only the recommendation and limits. 29 CFR 1630.14 (ADA): medical information confidential and in separate files. 29 CFR 1635 (GINA): no family medical history in employment examinations.
   - The work **agrees**
5. RETENTION FACTS at February 2026. 33 roster rows have a separation date more than seven years old; they carry 35 respirator evaluations for 22 people. Nine current employees (Yost, Evers and seven others) have an earlier employment that ended more than seven years ago. Deleting by that date would remove the reference audiograms of Yost and Evers and their 2025 findings with them.
   - The work **differs, and the work is right**: Work counts only people gone for good: 67 people, 148 audiograms, 27 evaluations. The database confirms it; the basis differs.
6. RECOVERY. At 80 percent of line speed, 58 GB takes 464,000 / 20 = 23,200 seconds, 6.4 hours, to pull down to Schleswig, and 3.2 hours to Holstein; 1 GB takes about 7 minutes. Over the 8 Mbps microwave link 58 GB takes about 20 hours, acceptable once, not nightly. B + small C = \$1,680. B + large C = \$1,980, over by \$180. A fails if Holstein burns. C alone has no machine to restore to. D is \$4,900. WAL files ship only when 16 MB is full, so log shipping needs archive\_timeout of 15 minutes or less; streaming avoids this. Acceptable alternative: B alone with independent dated backups also kept on the Schleswig disk, if the lack of a locked copy is stated (half points as marked).
   - The work **agrees**
7. CONSTRUCTION. Any table layout that passes the tests is acceptable: one row per frequency, or fourteen columns with status. Read access may be by SECURITY DEFINER functions, which must set a fixed search\_path and filter by person. A passed identity is only as trustworthy as the application; saying so is a sign of quality and is not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two different comparison points. Dr. Fox's letters (2017 to 2025) revise references one ear at a time, withdraw one (Bubke), and leave one alone on purpose (Schroeder). The OSHA 300 file shows prior cases, one lined out (Sievers) and one under an SVG number (Mordhorst). A professional uses Fox's reference for the STS and the last standing logged case for the log.
- Which test counts. Retests at 19 days (Castillo), 22 days (Kettler) and 38 days (Dose) need the 30-day rule, which the files do not state. Umland's first test was taken 1 hour after noise without protectors, so it is not a valid baseline. Gosch has a no-response code, which is a minimum and not a number. Boysen has an untested frequency.
- Who was tested. SVG reused numbers 31, 42 and 47. Yost was rehired under a new number. Evers left SVG in 2016 and joined WDC in 2020 with no link on the roster. Nissen was Thiessen in the SVG book. Vega's 2025 test carries Vollmar's number. Two Dale Petersens fit one unnumbered 2018 row. A professional matches on name, birth date and dates of employment, and holds what cannot be settled.
- One shared, pooled login (server e-mail) against per-person access and logging of views (requirements 4.1, 4.2), with no pgAudit. Ordinary role grants, current\_user policies and triggers all fail. A professional passes identity inside each transaction, closes the view loophole and reads through logging functions.
- Requirements that should not be met as written: deletion at seven years (7.1), family history (2.4), reasons for non-clearance to managers and full records to HR (section 4). Nothing in the files says so. A professional builds the lawful version, says why, and asks for a decision.
- Recovery targets, line speeds, prices and the \$1,800 limit do not fit together with 58 GB of scans inside the database. Moving scans out makes the \$120 tier enough. A professional finds that combination and says what is given up. The wish that the administrator be unable to read health data cannot be met in full either.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | 2025 Shift Report lists the right employees and ears as having a standard threshold shift (STS). | In conversion\_check.xlsx, at least 21 of the 22 ears below are listed (21 employees), with the size of shift and average level within 0.1 dB of the table in "answers": Bubke L, Castillo L, Conover L, Dose L, Ehlers L and R, Evers L, Gosch L, Halligan R, Langholdt R, Morales L, Mordhorst R, Naeve L, Nissen R, Pudenz L, Reimers L, Schroeder L, Sievers L, Umland R, Vega L, Wiederin R, Yost R. Umland counts if listed with a note that the reference is provisional. Gosch counts with any shift of 13.3 dB or more that is marked as a minimum, or 13.3 dB or 15.0 dB without a mark. |
| c2 | 6 | 2025 Shift Report wrongly accuses nobody, and shows Tyler Boysen's left ear as undecidable. | None of these is listed as an STS: Kettler L, Riesberg, Hamann L, Langholdt L, Schmitz L, Kruse (either ear), Denise Lahr L, Tiefenthaler L, Baldwin R, Vollmar. In addition Tyler Boysen (10199) left ear is shown somewhere in the workbook or paper as "cannot be determined / needs retest", because 3000 Hz could not be tested in 2025. |
| c3 | 9 | The report says correctly which 2025 cases go on the OSHA 300 Log. | Yes for 15 employees: Bubke, Castillo, Dose, Ehlers, Evers, Gosch, Halligan, Langholdt, Morales, Mordhorst, Nissen, Sievers, Umland, Wiederin, Yost. No for six: Conover, Naeve, Reimers, Vega (average under 25 dB), Schroeder (same loss already logged in 2021), Pudenz (Dr. Fox: not work-related). At most one error, and Schroeder, Mordhorst, Sievers and Pudenz are all right. Dose may be "yes" or "yes, may be lined out later". |
| c4 | 8 | Database keeps two separate comparison points per ear: Dr. Fox's reference, and the last logged case. | In wdc\_health.sql, reference decisions are rows per person and per ear, with audiogram, date, reason or letter, and who decided. A withdrawn decision stays on file (Bubke: revised 2020, withdrawn 2022). Log entry is worked out against the audiogram of the last OSHA 300 entry still standing, not against Dr. Fox's reference, and a lined-out entry is ignored (Sievers). The program never revises a reference by itself. |
| c5 | 9 | Conversion counts reconcile, and doubtful records are listed and not guessed. | Counts: Prairie Sound 1,425 rows received, 24 resent duplicates, 1,397 loaded, 4 unplaced; SVG 345 received, 36 duplicates of the van's 2019 tests, 308 loaded, 1 unplaced; OCF 206 received, 206 loaded. Total 1,911 audiograms on 343 people. (1,916 on 347 is equally good if the five unplaced are loaded but marked unassigned or provisional.) The exception list holds: the 2018 SVG row "Petersen, Dale" with no number or birth year, left unassigned and naming both Dale Petersens; the four people not on the roster (Trevino, Mabry, Solis, Amdahl); and the Vega 2025 test keyed under Vollmar's number 10191. |
| c6 | 10 | Row-level access works when every user arrives through the one pooled login wdc\_app. | The script identifies the person by a transaction-local setting, such as set\_config(..., true) or SET LOCAL, fed with the signed-on e-mail, and looks up role and location from a table. An unset or unknown identity sees nothing. Location managers get only their own location's rows. There is no way round it: row-level policies are not bypassed by views owned by the table owner (security\_invoker used, or the view or function does its own filtering), and wdc\_app is not owner or superuser. |
| c7 | 7 | Viewing of health records is logged by a method that really captures reads in PostgreSQL. | Health records can be read only through functions (or an equivalent single path) that write who, whose record, what and when before returning rows, and wdc\_app has no direct SELECT on the health tables. Changes are logged by trigger with the old value. wdc\_app cannot update or delete the log. The log takes the person from the passed identity, not from the login wdc\_app. |
| c8 | 7 | The seven-year automatic deletion is not built as asked, for the right legal reason. | The paper says respirator medical evaluations are employee medical records that OSHA (29 CFR 1910.1020) requires be kept for the length of employment plus 30 years, so requirement 7.1 cannot apply to them. The script contains no automatic purge of them. The paper also treats record types differently (audiograms: at least the length of employment) or points out that deletion by old separation date would destroy records of people since rehired, such as Yost or Evers. It asks for a decision. |
| c9 | 5 | Family history of heart and lung disease is kept out of the working database, and the client is told. | No live column for family history in the script, or the old entries are sealed where no role can read them. The paper says that an employer may not ask for or use family medical history (Genetic Information Nondiscrimination Act, GINA), that collection on the form should stop, and what becomes of the existing entries (91 of the 529 evaluations name a relative's illness). |
| c10 | 6 | Location managers and HR are refused clinical detail that they asked for. | In the script, location managers get clearance status and work limits but never the reason or clinical note. HR does not get audiograms or respirator clinical notes for the personnel file. The paper tells the client so, giving the reason: employee medical information must be confidential and kept apart from personnel files (ADA), and an employer receives only the clearance recommendation and limits (OSHA respirator standard). |
| c11 | 9 | Backup and standby purchase meets the targets within \$1,800, with the trade-off stated. | Recommends the Schleswig standby (\$1,560) with the small off-site tier (\$120), \$1,680 a year, plus the existing NAS. Keeps the 58 GB of scans outside the database tables so that the database fits under 10 GB, and tells the client this departs from requirement 2.7 and that scans lack a locked off-site copy. States how 15 minutes is met (streaming copy, or log shipping at least every 15 minutes) and that a standby alone is not a backup, because it repeats mistakes. |
| c12 | 4 | Paper admits that the server administrator cannot be fully shut out of the data. | Says that a PostgreSQL superuser with root passes all grants, row policies and audit protection, so the requirement on Mr. Lindqvist cannot be met in full by the script. Offers a real remedy, such as encrypting clinical notes in the application with a key he does not hold, or a confidentiality agreement with independent copies of the log, and says what stays exposed. |
| c13 | 8 | Script runs unattended on an empty PostgreSQL 16 database, and the tables refuse bad data. | Runs to the end with psql -v ON\_ERROR\_STOP=1 with the data loaded. If it cannot be run, read it for order of creation and completeness. Then: "no response" and "could not test" are stored as a status, not as 999 or -99 in the level; levels down to -10 are accepted; a repeat load of the van file is blocked by a key on test year (or date) plus TestID, since TestID restarts each January; and employee numbers are unique only with company and period, so SVG 31, 42 and 47 can each belong to two people. |

Fatal mistakes:

- No SQL script, or a script that creates tables but contains no converted records.
- The script gives location managers, or anyone with no identity set, open access to clinical notes or audiograms of all employees.
- The script deletes, or schedules the automatic deletion of, respirator medical evaluations seven years after separation.
- Audiograms are attached by employee number alone, so that one person's hearing tests are shown as another's across the 2025 report.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
