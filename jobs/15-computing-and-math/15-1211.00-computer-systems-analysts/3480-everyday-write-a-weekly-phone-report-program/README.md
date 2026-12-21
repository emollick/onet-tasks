# Write a weekly phone report program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Analysts](../README.md) › everyday assignment for O\*NET task 3480

> **O\*NET task:** Read manuals, periodicals, and technical reports to learn how to develop programs that meet staff and user requirements.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Learn a phone system's call record format from the vendor's manual, write a Python program that produces a weekly call report, and deliver one week's finished report. |
|:---|:---|
| Employer (invented) | Calico Basin Community Management, Las Vegas, NV |
| To hand over | Python program and Excel workbook |
| Time a person needs from scratch | **15 hours** (three estimates: 13, 15, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#business-systems** | Tuesday, April 21, 2026
>
> **Teresa Thibodeaux** 9:04 AM  
> Good morning. The managers have approved the requirements for the Homeowner Services weekly phone report, and I should like to have it built. At present I copy totals from the phone system's Queue Activity screen by hand, and they do not tell me what I need to know. The requirements document sets out what the report must show and how each call is to be counted.
>
> **Jamal Herrera** 9:11 AM  
> Good morning. This one is yours, please. We have not written anything against the Halden call records before, so you will need to work from the vendor's CDR reference guide and their support bulletin on queue statistics. I have attached both, along with this morning's export and our phone setup list. The export runs through Monday the 20th because the console works in UTC days.
>
> Please write it in Python, to run on the reporting PC as described in section 5 of the requirements. Put the instructions for running it in a comment at the top of the program, so that whoever covers Mondays can follow them.
>
> **Teresa Thibodeaux** 9:15 AM  
> Thank you. Please also send me the finished report for the week of April 13 through 19. I will take it to the managers' meeting on Friday morning, and the representatives will begin on the callback list as soon as it arrives.
>
> **Jamal Herrera** 9:17 AM  
> To confirm, we need two files by the end of Thursday:
>
> 1. The program, `phone_report.py`
> 2. The report it produces for that week, `Phone_Report_2026-04-13.xlsx`
>
> **Attachments**
> - Weekly_Phone_Report_Requirements_v1.2.docx
> - Halden_Voice_6.2_CDR_Reference.pdf
> - Halden_Support_Bulletin_SB-0231.pdf
> - CDR_CBCM01_20260413_20260420.txt
> - Phone_Setup_List.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CDR\_CBCM01\_20260413\_20260420.txt](inputs/CDR_CBCM01_20260413_20260420.txt) · text, 797 KB
- [Halden\_Support\_Bulletin\_SB-0231.pdf](inputs/Halden_Support_Bulletin_SB-0231.pdf) · PDF, 54 KB
- [Halden\_Voice\_6.2\_CDR\_Reference.pdf](inputs/Halden_Voice_6.2_CDR_Reference.pdf) · PDF, 98 KB
- [Phone\_Setup\_List.xlsx](inputs/Phone_Setup_List.xlsx) · Excel workbook, 9 KB
- [Weekly\_Phone\_Report\_Requirements\_v1.2.docx](inputs/Weekly_Phone_Report_Requirements_v1.2.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [phone\_report.py](output/phone_report.py) · Python code, 34 KB
- [Phone\_Report\_2026-04-13.xlsx](output/Phone_Report_2026-04-13.xlsx) · Excel workbook, 15 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Teresa, Jamal,
>
> The program and the finished report for April 13 through 19 are ready. I recalculated the queue, hourly and representative figures and the callback list separately from the export, and they agreed.
>
> **The week, all four queues together**
>
> | | Result | Target |
> |---|---|---|
> | Calls offered | 1,873 | |
> | Service level | 68.1% | 80% or more |
> | Abandoned rate | 8.7% | 5% or less |
> | Average wait to answer | 0:47 | |
> | Longest wait | 8:10 | |
>
> - **By queue:** only General Homeowner Services met both targets. Architectural Requests was weakest, with a 52.7% service level and 17.1% abandoned.
> - **Thursday the 16th:** this was the worst day, with 71 of the week's 163 abandoned calls. Service level was 14.6% in the hour from 1:00 p.m. Six of the seven representatives took queue calls that day; on the other weekdays all seven did.
>
> **Teresa, before you use it**
> - **Lower totals than before:** the Queue Activity screen counts a call again when it rolls over. By its method this week would show about 2,008, against 1,922 here (1,873 offered plus 49 short hang-ups).
> - **Callback list:** it has 64 numbers. Three more abandoned calls came from withheld numbers and are noted below the list. As of 5:00 p.m. Monday the 20th, where the export ends, none of the 64 had been reached. Anyone reached since then will still be on the list.
> - **Two numbers to consider adding:** the phone system cannot tell a person from an answering machine. 725-555-3206 and 702-555-1307 are off the list only because we called and the call was answered, but those calls lasted 21 and 16 seconds.
>
> **Jamal, for the reporting PC**
> - **Testing:** I ran it on Python 3.12 with openpyxl 3.1, but on Linux, so please run it once on the Windows PC. It does not use pandas.
> - **Export days:** the export must run through the Monday after the week, as this one does. The program refuses a file that is cut short or does not cover the week. The instructions at the top explain this.
>
> **My readings of the requirements**
> - "One of us called" means a call from any staff extension.
> - If a queue is missing from the setup list, its calls appear under the queue number, count in the totals and are flagged. Nothing was missing this week.
> - Average times are rounded so that talk, hold and wrap-up add up exactly, which can move one of them by a second.
>
> Files are in output/:
> - phone_report.py
> - Phone_Report_2026-04-13.xlsx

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

- **Nothing**. The program runs as asked and reproduces the delivered report. An independent recount matched the queue figures and callback list, the agreed counting rules are followed, and incomplete or wrong-week phone data is refused with a plain message.
- **Nothing** (counts). The program ran cleanly and reproduced the submitted report exactly. Calls are counted as the managers defined, all four sheets are complete and readable, and the running instructions are clear enough for a stand-in.
- **Nothing**. The program runs and reproduces the report exactly. A separate recount from the raw phone records gave the same queue figures and the same 64 callback numbers. Layout, instructions and safety checks follow the request.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report can be relied on: a separate recount from the raw phone records matched its queue, hourly, staff and callback figures. The program reproduces it, refuses incomplete or wrong-week files with clear messages, and has easy running instructions. No mistakes were found.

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
| What it does best | It counts rolled-over, transferred and overnight-duplicated calls exactly as the managers defined them, and refuses incomplete exports with plain messages. | Every queue figure and the callback count matched an independent recount, with roll-overs, transfers, duplicate interim records and Las Vegas time all handled correctly. | Every counting rule is applied correctly, and my independent recount of the raw phone records matched the queue figures and the callback total. |
| What holds it back | Nothing important; it hands over no short note on the week's headline results or on how the totals were checked. | It gives no short summary of checks made or odd results such as Thursday's collapse, though none was asked for. | The report shows the numbers without pointing managers to the main trouble spots, such as Thursday's collapse in service level. |
| Why this grade | The program runs with one command, follows every counting rule and stops safely on bad files. The report is correct, tidy and ready for Friday's meeting. Most professionals would slip on at least one counting trap. | The program runs with one command, refuses incomplete files in plain words, and produces a correct, print-ready report. Most professionals would slip on at least one counting rule or leave rougher instructions. | The program runs with one command, refuses incomplete or wrong-week files in plain words, and reproduces the report exactly. Roll-overs, transfers, duplicate records and callbacks, where most people slip, are all handled correctly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program ran on the supplied export and reproduced the delivered report exactly. It counts calls by the managers' written rules and refuses incomplete files. The report is clear and ready for Friday's meeting and the callbacks.
- **Nothing** (counts). The program runs and reproduces the report. My own count from the raw phone records matched the queue counts, service levels and all 64 callback numbers. Layout follows the requirements, and incomplete or wrong-week files are refused.
- **Nothing**. The program runs, reproduces the submitted report exactly and follows the agreed counting rules. It refused a cut-off file and a wrong week. The report is clear, printable and ready for Friday's meeting and the callbacks.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program runs, refuses cut-short or wrong-week files, and reproduces the report exactly. Its queue and representative counts, hourly figures and 64-number callback list match the phone records and the agreed counting rules. Nothing was found wrong.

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
| What it does best | It counts every call exactly as the managers defined, and an independent recount of the queue figures from the raw export matched. | It counts rolled-over, transferred and duplicated call records correctly, and refuses incomplete exports with messages a non-technical person can follow. | Every call is counted by the managers' definitions, and my own recount of the queue totals from the raw export matched the report exactly. |
| What holds it back | It was tested only on Linux, so someone must still run it once on the Windows reporting PC. | It was tested only on Linux, so someone still has to try it on the Windows reporting PC. | It was tested only on Linux, so the Windows reporting PC still needs a trial run, which the message openly says. |
| Why this grade | The program runs, reproduces the report, and refuses cut-short or wrong-week files with plain messages. Figures are right, sheets print cleanly, and the message warns about lower totals and two doubtful callbacks most people would miss. | The program runs and follows the agreed counting rules, and no error that matters was found. The report is ready for Friday's meeting, and the message flags useful cautions most professionals would miss, such as possible answering-machine calls. | The program runs, reproduces the report exactly and refuses incomplete or wrong-week files in plain words. Figures are right, sheets print cleanly, and the message flags two doubtful callback numbers most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the Queue Summary independently from the raw export: every queue and total figure matches (1,873 offered, 1,683 answered, 163 abandoned, 27 voicemail, 49 short hang-ups, 68.1% service level, 8.7% abandoned, 0:47 average wait, 8:10 longest wait, 5:16 handling time).
- Recalculated all By Hour cells for calls offered and service level in Las Vegas time: no differences, and no calls fell outside the hours shown.
- Recalculated the Representatives sheet: answered calls, missed rings, talk without hold, hold, wrap-up and handling time all agree, and the parts add up.
- Rebuilt the Callback List with leading 1s removed and the end-of-week cutoff applied: the same 64 numbers, communities, queues, counts, dates, waits and order, with 3 withheld calls.
- Checked the message's claims: 2,008 queue segments, 71 abandoned on Thursday, 14.6% at 1 p.m., six of seven representatives on Thursday, the 21 and 16 second callbacks, and none of the 64 reached by 5 p.m. Monday. All are true.
- Ran phone\_report.py with openpyxl 3.1.5: it reproduces the submitted workbook with no cell differences.
- Tried bad inputs: cut-off file, export missing the last UTC day, wrong week, a date that is not a Monday, swapped or missing files, missing arguments. Each stops with a plain message and produces no report.
- Removed a queue, a representative and a telephone line from the setup list: the numbers are shown, the calls are kept in the totals, and notes are printed.
- Added extra fields and an unknown record type to the export: handled as the vendor guide requires, with the same results.
- Looked at all five page images and the print settings: letter paper, one page wide, headings repeated, correct highlighting and number formats, nothing cut off.

Inspector 2:

- Rebuilt the queue visits independently from the raw export (final records only, roll-overs joined, transfers as new calls). Every Queue Summary figure matches, including 1,873 offered, 68.1% service level, 8.7% abandoned, 0:47 average wait and 8:10 longest wait.
- Recalculated both By Hour grids in Las Vegas time. Every cell matches, and cells with no calls are blank.
- Recalculated the Representatives sheet. Calls answered, missed rings and average talk, hold, wrap-up and handling time match for all seven people and the team. The parts add up to handling time.
- Rebuilt the callback list, matching outbound numbers with and without the leading 1. All 64 rows match on number, community, queue, count, time, longest wait and order. The 3 withheld calls also match.
- Checked the message's claims: 2,008 queue segments, Thursday's 71 of 163 abandoned calls, 14.6% at 1:00 p.m., six of seven representatives that day, the 21-second and 16-second outbound calls, and none of the 64 reached by the end of the export. All are true.
- Ran the program with the supplied files. It reproduces the submitted workbook cell for cell.
- Ran it with a truncated file, a file cut mid-line, a missing record, too short a date range, the wrong week, a date that is not a Monday, and swapped files. Each stopped with a plain message and produced no report.
- Removed a queue, a representative and a line from the setup list. The numbers were shown in place of names, no calls were dropped, and notes were printed.
- Shifted the data to the week daylight saving time ends. The program ran and gave the same totals.
- Checked the page images and print settings: letter paper, one page wide, headings repeat on the second callback page, target misses shaded, and time, percentage and telephone formats as asked. Everything is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Queue Summary, offered / answered / abandoned / voicemail / short hang-ups: Assessments & Payments 713/626/74/13/18; Compliance & Violations 476/433/38/5/13; Architectural Requests 245/194/42/9/6; General Homeowner Services 439/430/9/0/12; all four 1,873/1,683/163/27/49. Uses STATUS F records only, local week April 13-19, OVF segments joined to the first queue, XFR counted as a new call, CLS counted as abandoned.
   - The work **agrees**
2. Service level (answered with total wait of 60 s or less, divided by offered): 410 59.7%, 420 70.8%, 430 52.7%, 440 87.2%, all 68.1% (1,275 of 1,873). Abandoned rate: 10.4%, 8.0%, 17.1%, 2.1%, all 8.7%. Only General meets either target.
   - The work **agrees**
3. Average wait to answer: 410 59.2 s, 420 40.9 s, 430 80.2 s, 440 21.2 s, all 47.2 s. Longest wait: 413.0, 490.1, 397.3, 259.8 s, all 490.1 s (8:10), summing WAIT\_MS across roll-over segments.
   - The work **agrees**
4. Average handling time (TALK\_S, which already includes hold, plus WRAP\_S), credited to the first queue: 410 299.9 s, 420 352.9 s, 430 396.0 s, 440 267.1 s, all 316.2 s (5:16).
   - The work **agrees**
5. By Hour in Las Vegas time (UTC-7): offered by day Mon 431, Tue 366, Wed 336, Thu 406, Fri 296, Sat 38. Weakest hour is Thursday 1-2 p.m., 48 offered, 14.6% service level; Thursday 3-4 p.m. is 54 offered, 22.2%. Service level by day: 69.1, 72.4, 76.2, 47.0, 81.1, 65.8%.
   - The work **agrees**
6. Representatives, calls answered / missed rings (RESULT RNA only, not CAN): Igor Diaz 273/18, Joe Luna 225/9, Crystal Ross 283/16, Rachel Nelson 251/9, Jose Coleman 225/24, Olga Maldonado 157/2, Dmitri Torres 269/8; team 1,683/86. Team averages: talk without hold 264.0 s, hold 11.5 s, wrap-up 40.7 s, handling 316.2 s.
   - The work **agrees**
7. Callback List: 64 telephone numbers (148 numbers abandoned at least once; the rest were later answered, left a voicemail, or were reached by an outbound call, matched on the last ten digits because CALLED may carry a leading 1). Five numbers have 2 abandoned calls. Top line is 725-555-7885, Architectural Requests, Saturday April 18. 3 abandoned calls had a withheld number.
   - The work **agrees**
8. The export is complete: the trailer gives 8,564 records (3,679 C, 2,541 Q, 2,334 A, 10 M), matching the file. A truncated file or a week outside the header days must stop the program with a message and no report.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
