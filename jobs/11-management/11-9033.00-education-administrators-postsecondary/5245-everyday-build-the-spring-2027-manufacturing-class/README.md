# Build the spring 2027 manufacturing class schedule

[All jobs](../../../README.md) › [Management](../../README.md) › [Education Administrators, Postsecondary](../README.md) › everyday assignment for O\*NET task 5245

> **O\*NET task:** Determine course schedules, and coordinate teaching assignments and room assignments to ensure optimum use of buildings and equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a technical college division's spring schedule, assigning times, rooms and instructors to every lecture and lab, with faculty loads and weekly room grids. |
|:---|:---|
| Employer (invented) | Forest City Institute of Technology, Rockford, IL |
| To hand over | Excel workbook with section load sheet, faculty loads and room grids |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Carpenter <mcarpenter@forestcitytech.edu>  
> **To:** Assistant Dean, Academic Operations  
> **Date:** Monday, August 17, 2026, 8:47 AM  
> **Subject:** Spring 27 schedule for the tech center
>
> Morning! Hope you got some sun this weekend. I spent mine hunting for my own office keys, which were in the fridge. Anyway.
>
> It's spring schedule time for Manufacturing Technology. Could you build it for all eight cohorts: days, times, rooms and who's teaching what? Everything I have is attached, including Kayla's note on how she wants it.
>
> Please don't just roll last spring forward. The high school program now has the weld shop four mornings a week, Workforce has taken more of the CNC lab and most of 203, and the first-year groups are bigger. So it really does need a fresh build.
>
> Oh, and students. The machining and mechatronics day cohorts need to be done by 1:50, since so many of them work second shift. Welding day students were told at admission that they could run to 3:50, so you have room there.
>
> Staffing is the seven people on the roster and nobody else, I'm afraid. I know that means overloads and I'll sign them. Just keep the total as low as you can and don't let one person get stuck with most of it. Use the preferences where they fit.
>
> What I'd like back is one Excel workbook with:
>
> - the section load sheet in Kayla's layout, ready for her to import
> - a faculty load page showing each person's sections, LHE and overload, so I can write the overload letters
> - a week-at-a-glance grid for each room, holds included. Those go on the doors, and Workforce keeps asking me what's still open.
>
> Wednesday the 26th would be great, so I can look it over before it goes to Kayla on Friday. Fall starts on the 24th, so you know what my week will look like!
>
> Thank you, you're a lifesaver.
>
> Margaret
>
> Margaret Carpenter  
> Dean, Manufacturing Technology  
> Forest City Institute of Technology
>
> **Attachments:** SP27_section_planning.xlsx, LTC_WA_rooms_and_holds.xlsx, Faculty_SP27.xlsx, AA-310_Scheduling_Guidelines.pdf, Registrar_SP27_load_instructions.eml, SP26_load_sheet.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AA-310\_Scheduling\_Guidelines.pdf](inputs/AA-310_Scheduling_Guidelines.pdf) · PDF, 5 KB
- [Faculty\_SP27.xlsx](inputs/Faculty_SP27.xlsx) · Excel workbook, 9 KB
- [LTC\_WA\_rooms\_and\_holds.xlsx](inputs/LTC_WA_rooms_and_holds.xlsx) · Excel workbook, 8 KB
- [Registrar\_SP27\_load\_instructions.eml](inputs/Registrar_SP27_load_instructions.eml) · email, 2 KB
- [SP26\_load\_sheet.xlsx](inputs/SP26_load_sheet.xlsx) · Excel workbook, 10 KB
- [SP27\_section\_planning.xlsx](inputs/SP27_section_planning.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SP27\_Manufacturing\_Schedule.xlsx](output/SP27_Manufacturing_Schedule.xlsx) · Excel workbook, 41 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Margaret,
>
> The spring schedule is done: all eight cohorts, 38 sections, in one workbook. I checked it against the holds, gen ed times, faculty availability and credentials, and the AA-310 rules, and found no conflicts. Machining and mechatronics day students finish by 1:50, and welding day students by 3:50.
>
> **Overload for your letters: 7.50 LHE in total**
>
> | Faculty | Assigned | Overload |
> |---|---|---|
> | Murphy (12 to teach after release) | 14.00 | 2.00 |
> | Sims | 16.50 | 1.50 |
> | Wang | 16.50 | 1.50 |
> | Fisher | 16.50 | 1.50 |
> | Bradley | 16.00 | 1.00 |
> | Matthews | 15.00 | 0 |
> | Tran (adjunct, limit 9) | 8.50 | none |
>
> - **Total:** This is as low as it can go. The sections add up to 103 LHE, the full-time loads cover 87, and Tran can only take the 8.5 in the evening machining program.
> - **Spread:** At that total, someone has to carry at least 2.00. Here it's Richard, who also gets the lecture he asked for.
> - **Welding:** Either Christina or Piotr had to take 1.00. I gave it to Christina because Piotr has two nights, and last spring's sheet shows him at 16 and her at 15.
> - **Preferences:** Every stated preference is met.
>
> **Before it goes to Kayla**
> - **Second-year mechatronics has no spare seats.** The projection is 12 and both labs hold 12, but 13 are registered this fall. If all 13 return, you would need an exception or second lab sections. Only Wang can teach robotics, so a second robotics lab would put him over the 3 LHE overload limit unless something else moved.
> - **The weld shop and CNC lab are nearly full.** The weld shop's only open daytime block is Friday at 7:30. The CNC lab has Tuesday at 9:30, plus Tuesday and Thursday at 2:00, which is too late for the machining students. Please check with me before promising either room.
> - **Four labs meet at two different start times.** They are MACH 125-01A, WELD 115-01B, WELD 115-50A and WELD 220-01A. AA-310 allows this, and Kayla's "Second meeting time" rows are in.
>
> **Using the workbook**
> - The load sheet is the first tab, in Kayla's layout with CRNs blank.
> - Each of the 12 rooms has its own one-page tab for the door.
> - I added two tabs: "Open blocks", which you can send to Workforce, and "Cohort weeks", for your review.
> - LHE changes on the load sheet carry through to the faculty page. Day, time, room or instructor changes don't update the other tabs, so send me those and I'll reissue it.
>
> The workbook is `output/SP27_Manufacturing_Schedule.xlsx`.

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

- **Nothing**. Every class is placed with no clash of rooms, teachers or student groups. Room holds, finish times and workload limits are respected, extra teaching is kept to the minimum, and the registrar's layout and door sheets are ready.
- **Nothing** (counts). Every class has a room, time and approved teacher, with no clashes. Holds, finish times and days off are respected, extra pay is at its minimum and shared, and the sheets follow the registrar's layout.
- **Nothing**. All eight groups are scheduled with no clashes between rooms, teachers or students. Holds, finish times and workload limits are respected, extra teaching is at its minimum, and the registrar's layout is followed.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule places all 38 sections with no clashes of room, teacher or student group, respects every hold and time limit, and keeps overload to the minimum 7.50, fairly shared. The registrar sheet, faculty loads and door grids agree, and it is ready to use.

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
| What it does best | A conflict-free schedule that respects every hold, availability limit and cohort finish time, with overload at the 7.5 LHE minimum and shared evenly. | A conflict-free schedule that respects every hold, availability limit and student finish time, with total overload held to 7.5 hours and spread evenly. | It schedules all eight cohorts with no room, instructor or student conflicts, while keeping overload at the minimum possible and spreading it fairly. |
| What holds it back | It gives the dean little explanation of the trade-offs, such as why Murphy carries the most overload and Matthews none. | It gives the dean no short note explaining the tight spots, trade-offs or why 7.5 overload hours is the lowest possible. | It gives the dean no short note on the trade-offs made, such as why the chair carries the largest overload. |
| Why this grade | I checked every class against rooms, holds, teachers and student groups and found no clashes. Extra teaching is as low as possible, and the registrar sheet, load page and door grids are ready to use. | Everything asked for is there and works: an import-ready sheet, overload figures for the letters and printable door grids. I found no room, teacher or student clashes, where most people would slip on at least one rule. | A puzzle this tight usually leaves a clash or rule break somewhere. Checking found none. The registrar's layout is followed, overload letters can be written from it, door grids print cleanly, and an open-rooms page answers Workforce. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every class has an approved teacher, a suitable room and a time that clashes with nothing. The sheet follows the registrar's layout, overload is as low as possible and shared, and the door grids match the schedule.
- **Nothing** (counts). Every class fits the rooms, holds, staff availability and student finish times. Overload is as low as possible and shared fairly. The registrar's layout is followed, and the door grids are ready to print.
- **Nothing**. The schedule has no clashes of room, teacher or student group, respects every hold and absence, and keeps extra teaching at the lowest possible total. The registrar's sheet matches her layout, and the door grids are ready to print.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule places all 38 sections with no clashes in rooms, instructors or student groups, and overload is at its lowest possible total. The load sheet, faculty page and room grids agree with each other, and nothing was found wrong.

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
| What it does best | A conflict-free schedule for all eight cohorts that respects every hold, absence and workload rule while keeping overload at the minimum 7.5. | It builds a conflict-free schedule for all eight cohorts, meets every hold and workload rule, and keeps overload at the 7.50 minimum. | It schedules all 38 sections with no room, teacher or student clashes, at the lowest possible overload, in the registrar's exact layout. |
| What holds it back | Moving a class's day, room or instructor on the load sheet does not update the faculty page or door grids. | Room grids and the open-blocks page are typed in, so any change to a day, room or instructor must be updated by hand. | Room grids and faculty times are typed in, so any later change of day, room or instructor must be updated by hand. |
| Why this grade | My check found no clashes of room, teacher or student group, and overload is minimal and fairly shared. The import sheet, letters page and door grids are ready to use, and the message flags real risks. | The schedule works with no clashes, matches the registrar's layout, and shares the least possible overload fairly. Door grids are ready to print, and the note warns about tight rooms and a full lab. Most professionals would leave some slips. | My own check found no clashes, and every hold, availability limit and finish time is respected. Overload is minimal and fairly shared. The dean can write letters, post door grids and forward the sheet almost untouched. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Enrollment: recalculated the projections for all eight cohorts (26, 12, 17, 28, 15, 14, 22, 12). All match, and the A/B lab splits are as few and as even as AA-310 requires.
- Courses: checked all 38 sections against the course list. Titles, credits, contact hours, lab rooms and lab maximums all match.
- Rooms: checked every block by script against our sections, gen ed and all standing holds. No double bookings.
- Cohorts: no student overlaps. The only simultaneous classes are Group A and Group B in different labs, with letters kept consistent.
- Student finish times: machining and mechatronics day cohorts end by 1:50, welding day by 3:50, and evening cohorts come two or three nights.
- Faculty: no double bookings, no one scheduled when unavailable, all credentialed for their courses. The daily block limit, ten-hour day and block F to block A rule are met.
- AA-310 6.5: every lecturer of a course with a lab also teaches at least one of its labs.
- LHE: recalculated 103.00 in total and 7.50 overload (2 / 1.5 / 1.5 / 1.5 / 1 / 0), with Tran at 8.50. This is the lowest possible total, and someone must carry at least 2.00 when loads move in half units.
- Classrooms: every lecture is in the smallest classroom that seats the projected enrollment.
- Load sheet: same column headers and value types as the SP26 sheet. Max Enr, section lettering, LHE on the first row only, second-meeting rows, term code and dates follow Kayla's note.
- Faculty load page: formulas link to the correct load sheet rows and the totals agree.
- Room grids: all 12 match the load sheet and the holds block by block. The Open blocks days and counts are correct.
- Cohort weeks tab: agrees with the load sheet and the gen ed times.
- Message claims: the open weld shop and CNC blocks, the four labs with two start times, last spring's welding loads (16 and 15), and the 13 registered against 12 seats are all true.
- Page images: pages 1 to 12 are readable with no clipped or overlapping text, and each room grid prints on one page.

Inspector 2:

- Recomputed the eight cohort projections (26, 12, 17, 28, 15, 14, 22, 12) and the lab splits: all match the load sheet
- Checked every course for lecture and lab contact hours, credits, LHE, Max Enr, section numbers, dates and linked sections against the planning file, AA-310 and Kayla's note: all correct; 38 sections on 42 rows
- Coded a clash check by room, instructor and cohort: no double-booked room or instructor; the only cohort overlaps are Group A against Group B, which AA-310 allows
- Checked all standing holds and gen ed times: no clashes
- Checked instructor credentials, availability, stated preferences, four-block and ten-hour days, the late-night to early-morning rule, and lecturer teaching at least one lab: all satisfied
- Checked finish times: machining and mechatronics day cohorts end by 1:50, welding day cohorts by 3:50, evening cohorts come in no more than three nights
- Checked room choice: every lecture is in the smallest classroom that seats the cohort, and every lab is in its named room
- Recomputed faculty loads: 103 LHE in total, 7.50 overload; confirmed this is the minimum, that someone must carry at least 2.00, and that the 1.00 welding overload cannot be split evenly
- Compared all 12 room grids and the Open blocks tab cell by cell with the load sheet and holds: no differences
- Compared the Cohort weeks tab with the load sheet and gen ed placements: matches
- Compared column headers and cell types with the SP26 load sheet: same layout and text formats, CRN blank
- Rendered all 19 printed pages: door grids fit one page each and are readable, with no cut-off text
- Checked the message's claims (second-year mechatronics seats, open weld shop and CNC blocks, two-start-time labs, last spring's loads of 16 and 15): all true

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 38 sections are needed: 17 lectures and 21 labs. The labs that split into A/B are MACH 112 day (13/13), MACH 125 (13/13), MACH 225 (9/8), QCT 210 (9/8), WELD 115 day (14/14), IMT 118 (11/11) and IMT 126 (11/11), because projected enrollment exceeds the lab max. All other labs run as one section.
   - The work **agrees**
2. Total teaching load is 103.00 LHE: 34 lecture hours x 1.00 plus 92 lab hours x 0.75. That is 63 weekly blocks (126 contact hours).
   - The work **agrees**
3. The evening sections have only one possible instructor each. Tran teaches all PMT-1 Eve sections (MACH 108-50, 112-50, 112-50A; 8.50 LHE, under the 9 limit) on Mon, Tue and Thu. Matthews teaches WELD 115-50 and 50A (6.50 LHE), filling both evening blocks on Mon and Wed, so he cannot start before 12:00 on those days or teach 7:30 AM Tue or Thu.
   - The work **agrees**
4. The lowest possible total overload is 7.50 LHE: 103.00 less Tran's 8.50 less 87 LHE owed by the six full-time faculty (Murphy 12, the other five 15 each). Welding carries 1.00 of it (31 LHE against 30) and Murphy, Sims, Wang and Fisher share 6.50. The best even split found by solver has nobody above 2.00, for example Murphy 14, Sims 16.5, Wang 16.5, Fisher 16.5, Matthews 15, Bradley 16, Tran 8.5. No one may exceed 3.00.
   - The work **agrees**
5. Weld shop WA 101 is the tightest room. After the high school hold it has 10 open day blocks (M, T, R 12:00 and 2:00; W 2:00; F 7:30, 9:30 and 12:00) and needs 9: six for WELD 115-01A/01B and three for WELD 220-01A.
   - The work **agrees**
6. CNC lab LTC 108 is closed to the division Mon and Wed. With machining students done by 1:50 it has 9 usable blocks (T, R, F at 7:30, 9:30 and 12:00) and needs 8 for the MACH 125 and MACH 225 labs.
   - The work **agrees**
7. Every lecture can go in the smallest classroom that fits: LTC 201 for the five PMT-1 Day and WLD-1 Day lectures (26 and 28 students), LTC 203 for the two IMT-1 Day lectures (22; not Tue or Thu), and LTC 207 for the other ten.
   - The work **agrees**
8. A schedule meeting every rule exists and was checked independently: no room, instructor or cohort conflicts, no class in a hold, the Wed 12:00 common hour or Fri after 1:50, machining and mechatronics day cohorts out by 1:50, and the stated preferences of Murphy, Wang, Fisher and Bradley met at the minimum overload. Times are not unique, so judge a schedule against the rules.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
