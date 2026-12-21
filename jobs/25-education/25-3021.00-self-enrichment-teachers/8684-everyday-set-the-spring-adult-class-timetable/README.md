# Set the spring adult class timetable

[All jobs](../../../README.md) › [Education](../../README.md) › [Self-Enrichment Teachers](../README.md) › everyday assignment for O\*NET task 8684

> **O\*NET task:** Schedule class times to ensure maximum attendance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose days, start times, rooms and teachers for thirteen adult sewing class sections so the most interested students can attend and keep attending. |
|:---|:---|
| Employer (invented) | Kneeland Sewing School, Boston, MA |
| To hand over | Excel timetable workbook and one-page public timetable PDF |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#spring-timetable** · Tuesday, February 24, 2026
>
> **Bernice Cox, Director** 9:04 AM  
> Good morning, Ms. Garrett. Would you please set the spring timetable for our adult classes? I need a day, start time, room and teacher for each of the thirteen sections in the planning book. Please choose the times so that as many as possible of the people who returned the interest form can be seated in the class they asked for. I would also like them still to be coming at the last meeting. Some of our times fill well and then empty, and the registers for the past three terms show which.
>
> **Patricia Price, Registrar** 9:11 AM  
> Good morning. The files are in the folder:
> - `spring26_interest_form_2026-02-23.csv` (the form closed on Sunday)
> - `spring26_planning_book.xlsx` (classes, teachers, rooms)
> - `class_registers_2025-26.xlsx`
> - `timetable_rules_2026.docx`
> - `winter26_timetable.pdf`
>
> Three people sent the form twice. The later one stands.
>
> **Bernice Cox** 9:15 AM  
> Thank you, Ms. Price. Ms. Garrett, we should be grateful for two things:
> 1. An Excel workbook with the full timetable and every meeting date for each section.
> 2. The public timetable as a one-page PDF, in the same layout as the winter one, for the front desk and the website.
>
> **Patricia Price** 9:18 AM  
> If I may add to the workbook: please list the student references seated in each section, and those we are unable to seat, with the times they gave. I shall write to both groups before registration opens on Monday, March 2. The public page should carry no student references.
>
> **Bernice Cox** 9:20 AM  
> If a section had to go somewhere other than its most popular time, a line beside it in the workbook giving the reason would help me when the teachers ask. Noon on Thursday would suit us well. Thank you, Ms. Garrett.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [class\_registers\_2025-26.xlsx](inputs/class_registers_2025-26.xlsx) · Excel workbook, 11 KB
- [spring26\_interest\_form\_2026-02-23.csv](inputs/spring26_interest_form_2026-02-23.csv) · CSV table, 15 KB
- [spring26\_planning\_book.xlsx](inputs/spring26_planning_book.xlsx) · Excel workbook, 9 KB
- [timetable\_rules\_2026.docx](inputs/timetable_rules_2026.docx) · Word document, 37 KB
- [winter26\_timetable.pdf](inputs/winter26_timetable.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [spring26\_timetable.pdf](output/spring26_timetable.pdf) · PDF, 5 KB
- [spring26\_timetable\_workbook\_internal.xlsx](output/spring26_timetable_workbook_internal.xlsx) · Excel workbook, 31 KB

spring26\_timetable.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="spring26_timetable.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Good morning, Ms. Cox and Ms. Price. The spring timetable is set: all thirteen sections have a day, start time, room and teacher. It seats 94 of the 118 people who returned a form, and 24 could not be placed. I checked it against the rules, teacher availability and room bookings, and found no conflicts.
>
> **Friday evenings are left empty.** This is the time that fills and then empties. Of the 21 people enrolled in its three finished sections, 9 were at the last meeting. Knits on the Serger was most wanted on Friday (6 people), but I put it on Thursday (5). Using Friday would have seated one more person in all, 95 rather than 94. On Thursday evenings, 12 of 14 stayed to the end.
>
> **No class starts at 6:00 PM.** About 40% of students in past 6:00 classes usually came ten or more minutes late. None did in the 6:30 classes.
>
> **For Ms. Cox**
> - **Shirtmaking has exactly five people, its minimum.** If one does not register, it falls below the number needed to run. A 6:00 start also seats five: it would gain S-1835 and N-26204 but lose N-26028 and S-1569. I chose 6:15 because of the late arrivals.
> - **First Quilt on Thursday evening seats six at either 6:15 or 6:30.** I chose 6:30, which seats N-26137 but not S-1413.
> - **Donna Hussain teaches both First Quilt sections on Thursday, morning and evening.** The rules allow it, but it is a long day. She could trade the evening for Amber Riley's Tuesday Machine Sewing Basics with no change for students. Please confirm with both teachers before the page is posted.
> - The reason for each section not at its most popular time is beside it on the "Timetable" sheet.
>
> **For Ms. Price**
> - The "Seated" and "Not seated" sheets have the references, the times each person gave and their comments. Several comments ask questions you may wish to answer in your letters.
> - Four of the 24 could attend a section that is full, and they are marked for its waiting list. The others cannot attend any section of their class at the times they gave.
> - The three later forms were used, and all three people are seated.
>
> The public page follows the winter layout and carries no student references. I added one line, "Registration opens Monday, March 2." The workbook does contain references, so please keep it off the website.
>
> Files are in /work/output:
> - spring26_timetable.pdf
> - spring26_timetable_workbook_internal.xlsx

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

- **Nothing**. All thirteen classes have a time, room and teacher that fit the school's rules. Every form is accounted for, reasons are given, and the public page matches the winter layout with no student references.
- **Nothing** (counts). All thirteen classes have a workable day, room and teacher. Everyone seated can attend, closed days are avoided, and 94 of 118 people get places. The public page matches the winter layout and shows no student references.
- **Nothing**. All thirteen classes have workable times, rooms, teachers and dates. The 94 people seated can attend, the 24 others are listed with reasons, and the public page matches the winter layout without student references.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The timetable seats 94 of 118 people, the most possible without the Friday evenings that students tend to drop. Dates, rooms, teachers, student lists and reasons all match the school's files and rules, and the public page follows the winter layout. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | better |
| What it does best | It seats 94 of 118 people within every room, teacher and date rule, and avoids the Friday evenings that empty out. | It seats 94 of 118 people within every rule, and avoids the Friday evening slot that the registers show empties out. | It seats 94 of 118 people within every room, teacher and calendar rule, and avoids the Friday evenings that empty out. |
| What holds it back | The workbook is dense, with no short summary up front of the overall result and main trade-offs for the Director. | The workbook opens straight into a wide, small-print table, with no short summary of the main trade-offs for the director. | The workbook is dense, with small print on wide sheets, and no short covering summary tells the Director the headline result. |
| Why this grade | The timetable keeps the school's rules, explains each choice from the registers and forms, and gives the registrar ready lists for both letters. The public page matches the winter one. Most professionals would miss some of these details. | Every class has a workable day, time, room and teacher. Start times fit when people can actually come. The reasons are specific, the student lists are ready for letters, and the public page matches the winter one. | Every requested item is there and no mistake that matters was found. Start times are tuned to when people can arrive and leave, each unseated person has a specific reason, and the public page matches the winter one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rechecked seats, rooms, teachers, dates and rules against the files and all hold. It seats the most people possible without Friday evenings, which empty out. The public page matches the winter layout and shows no student references.
- **Nothing** (counts). Every class has a permitted time, room and teacher. Seating matches the forms, and no better arrangement exists without the Friday evenings people abandon. Dates, reasons, unseated list and public page are complete and ready to use.
- **Nothing**. All thirteen classes follow the school's rules, teacher availability and room bookings. The 94 seated students can attend the times given. Dates avoid closures, Friday is avoided for good reason, and the public page matches the winter one.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The timetable seats 94 of 118 people, the most possible without the Friday evenings that students tend to abandon. Dates, rooms, teachers, student lists and reasons all check out, the public page matches the winter layout, and no mistakes were found.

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
| What it does best | It seats 94 of 118 people without clashes, avoids the Friday evenings that empty out, and explains every choice with register figures. | It seats 94 of 118 people within every rule, avoids the Friday evenings that empty out, and openly explains the one seat that cost. | Seats 94 of 118 people within every rule while keeping classes off Friday evenings, which past registers show empty out. |
| What holds it back | Donna Hussain is given a morning and an evening class on the same Thursday, leaving a teacher swap for the director to settle. | Shirtmaking runs at its bare minimum of five, and one teacher has a long Thursday that still needs her agreement. | Shirtmaking runs at its bare minimum of five and one teacher has a long Thursday, so the director must still confirm some points. |
| Why this grade | Everything requested is there and no mistake that matters was found. It spots which times lose students, gives reasons beside each section, lists seated and unseated people clearly, and supplies a public page ready to post. | Every section is placed without a clash, and my recount of the forms matched its attendance figures. The public page matches the winter one, and the registrar can write her letters straight from the lists. Few professionals would be this thorough. | Every section, meeting date, seated student and unseated student is listed with clear reasons. The public page matches last term's. It handles the hidden traps and states its trade-offs openly; most professionals would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own optimisation model of rooms, teachers, times and seat limits from inputs/: the most that can be seated is 95 with Friday evenings allowed and 94 without, matching the message.
- Checked all 13 sections against teacher availability, most sections per teacher, class qualifications, standing bookings, time windows, class lengths, room suitability and minimum/maximum sizes: no conflicts.
- Recomputed every meeting date around the three closures: all first, last and intermediate dates match, and all fall by June 7.
- Checked all 94 seated and 24 unseated people against the form file: each is listed once, the times, comments and form numbers match, every seated person can attend the whole class, and the later forms were used.
- Checked places in full sections: they went in order of form arrival, and exactly four unseated people could attend a full section, as marked for waiting lists.
- Recounted the times ticked and the number who can attend at each evening start time: all the figures given in the reasons match.
- Recomputed attendance from the registers (Friday 9 of 21, Thursday evening 12 of 14, the others) and late arrivals by start time (6:00 49 of 124, 6:15 2 of 9, 6:30 0 of 31): all match.
- Tested the Shirtmaking 6:00 or 6:15 swap, the First Quilt 6:15 or 6:30 swap, and the suggested Donna Hussain and Amber Riley trade: all are as stated and allowed.
- Checked the workbook formulas and stored totals (96 meetings, 112 seats, 94 seated, 18 open; 121 forms, 3 replaced, 118 people): correct, with no errors.
- Compared the public PDF with the winter page and the workbook: one page, same layout, fees, rooms, teachers, dates and closures correct, no student references, nothing cut off.

Inspector 2:

- Counted the forms afresh: 121 received, 3 replaced, 118 people; totals by class match the Form count sheet
- Built an independent optimisation of days, times, rooms, teachers and seats under all the rules: the maximum is 94 without Friday evenings and 95 with them, matching the work and its message
- Checked all 94 seated people against the form: each ticked that time and can attend from start to finish; references, form numbers, times and comments match the form; nobody is missing or listed twice
- Checked first-come order in the full sections (MSB-1, MSB-3, ALT-1, QLT-1): the right four people are on waiting lists
- Checked teacher availability, classes taught, section limits, room suitability, standing bookings, class windows and minimum and maximum sizes: no conflicts
- Recalculated every meeting date with the closures: all 13 sections have the right dates and number of meetings, and end by June 6
- Recalculated attendance and lateness from the registers: Friday evening 9 of 21, Thursday evening 12 of 14, 6:00 starts 49 of 124 late, 6:30 starts 0 of 31; all match
- Checked the start-time comparisons for each evening section and the 'times ticked most' counts: all match
- Checked the suggested Donna Hussain and Amber Riley swap: both are available and qualified, and no student is affected
- Compared the public PDF with the winter page and the workbook: one page, same layout, details agree, no student references, nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The form file has 121 rows from 118 people. S-1810, N-26260, N-26150 wrote twice and the later form (nos. 72, 73, 75) stands. Demand by class: MSB 31, ALT 17, SK2 16, QLT 16, PD1 11, EMB 10, SHT 9, KNT 8.
   - The work **agrees**
2. Best timetable without Friday evening seats 94 of 118 (24 unseated), and only one set of days does it: MSB Wed morning 7, Tue evening 10, Sat morning 10; SK2 Mon evening 8, Sat afternoon 7; SHT Wed evening 5; PD1 Wed evening 8; ALT Tue evening 8, Sat morning 6; QLT Thu morning 8, Thu evening 6; EMB Sun afternoon 6; KNT Thu evening 5. Confirmed by integer program on the delivered files; the next best set of days seats 92.
   - The work **agrees**
3. Putting Knits on Friday evening seats 6 instead of 5 (95 in all), but past Friday evening sections averaged about 66% present and ended at 9 of 21 in the completed terms, against about 89% for Thursday evening. Weighted by past attendance the Thursday version is best overall (about 85.4 expected against 84.9).
   - The work **agrees**
4. Evening start times that keep the 94: MSB Tue 6:30; SK2 Mon 6:15; PD1 Wed 6:15; SHT Wed 6:00 or 6:15; ALT Tue 6:30, 6:45 or 7:00; QLT Thu 6:15 or 6:30; KNT Thu 6:30 or 6:45. The usual 6:00 start loses people: for example ALT Tue drops from 8 seated to 5 and PD1 Wed from 8 to 5.
   - The work **agrees**
5. Sections moved off their most popular time: MSB on Thu evening could draw 13 at 6:30, but Workroom A is needed for Knits (sergers) and Workroom B for First Quilt. EMB ties at 6 on Wed evening and Sun afternoon, and the Pattern Room on Wed evening goes to Pattern Drafting (8). KNT is off Friday evening because of its attendance record.
   - The work **agrees**
6. Rooms that are forced: MSB Tue evening and Sat morning in Workroom A (10 seats each), with ALT in Workroom B at both times; SHT Wed evening in Workroom A (Open Studio has B); SK2 Sat afternoon in A (Open Studio has B); KNT Thu evening in A, with QLT in B; PD1 and EMB in the Pattern Room.
   - The work **agrees**
7. Teachers: several assignments work. In all of them Kavita Garrett takes SK2 Mon and SHT Wed, Svetlana Cruz PD1, Scott Miller both ALT, Madison Adams EMB, Jesse Clark SK2 Sat and KNT, and Donna Hussain QLT Thu morning. The three MSB sections and QLT Thu evening are shared among Garrett, Hussain and Riley, for example Riley MSB Wed and QLT Thu evening, Hussain MSB Tue, Garrett MSB Sat. No one exceeds their most sections or two meetings in a day.
   - The work **agrees**
8. Meeting dates, skipping April 3 to 5, April 20 to 26 and May 23 to 25: eight-meeting classes run Mon Mar 23 to May 18, Tue Mar 24 to May 19, Wed Mar 25 to May 20, Thu Mar 26 to May 21, Sat Mar 28 to June 6. Six-meeting classes: ALT Tue Mar 24 to May 5, ALT Sat Mar 28 to May 16, EMB Sun Mar 29 to May 17, KNT Thu Mar 26 to May 7.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
