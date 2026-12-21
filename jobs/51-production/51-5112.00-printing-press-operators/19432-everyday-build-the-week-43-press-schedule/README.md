# Build the week 43 press schedule

[All jobs](../../../README.md) › [Production](../../README.md) › [Printing Press Operators](../README.md) › everyday assignment for O\*NET task 19432

> **O\*NET task:** Control workflow scheduling or job tracking, using computer database software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Schedule a label plant's three flexo presses for one week from the open jobs export, list held and late jobs, and prepare the job-tracking import file. |
|:---|:---|
| Employer (invented) | Brandt-Keller Packaging Corp. (6,400 employees), Erie Label Plant, Erie, PA |
| To hand over | Excel press schedule workbook and job-tracking import CSV |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 6) |
| Left for a person after the AI | **35 minutes**, so 88.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Wanda Patel** → **Darnell Murray**  
> Friday, October 16, 2026
>
> **Wanda Patel** 11:41 AM  
> Darnell I need you to build the wk 43 press schedule. I normally do it but I'm in the corporate review till 4 and then again tonight
>
> **Wanda Patel** 11:42 AM  
> All three presses, Mon 10/19 thru Fri 10/23. Open jobs export from this morning is in the folder, plus stock/dies, crew, press standards and last week's schedule
>
> **Darnell Murray** 11:44 AM  
> ok. same layout as 42?
>
> **Wanda Patel** 11:45 AM  
> Yes same workbook, tab per press + Holds & Late. Call it Press_Schedule_Wk43.xlsx. Guys tape it to the press so start/finish times on every job pls
>
> **Wanda Patel** 11:45 AM  
> And the import csv for MIS so the board matches. Layout's in the txt file. Doris loads it Monday 5:30 before 1st shift
>
> **Darnell Murray** 11:47 AM  
> anything on there now carrying over?
>
> **Wanda Patel** 11:52 AM  
> Just the Trident 10W-30 on P3. P1 and P2 will clear today
>
> **Wanda Patel** 11:53 AM  
> Doris took a rush from Ridge Road this morning, 264938, it's in the export. Has to make Wed
>
> **Darnell Murray** 11:54 AM  
> Saturday if I need it?
>
> **Wanda Patel** 11:58 AM  
> No. Corporate froze OT. If something can't make its date it can't, put it on Holds & Late with the soonest we can really ship. Janice is calling those customers off your list so make sure the dates are good
>
> **Wanda Patel** 11:59 AM  
> Going back in. Workbook and csv in the folder by end of day, thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Crew\_Downtime\_Wk43.pdf](inputs/Crew_Downtime_Wk43.pdf) · PDF, 3 KB
- [MIS\_schedule\_import\_layout.txt](inputs/MIS_schedule_import_layout.txt) · text, 1 KB
- [Press\_Schedule\_Wk42.xlsx](inputs/Press_Schedule_Wk42.xlsx) · Excel workbook, 13 KB
- [Press\_Standards\_rev7.xlsx](inputs/Press_Standards_rev7.xlsx) · Excel workbook, 10 KB
- [Stock\_Die\_Status\_1016.xlsx](inputs/Stock_Die_Status_1016.xlsx) · Excel workbook, 8 KB
- [open\_jobs\_20261016.csv](inputs/open_jobs_20261016.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Press\_Schedule\_Wk43.xlsx](output/Press_Schedule_Wk43.xlsx) · Excel workbook, 14 KB
- [sched\_import\_wk43.csv](output/sched_import_wk43.csv) · CSV table, 2 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Wanda, the week 43 workbook and the MIS import csv are done. All 34 jobs fit in regular shifts with no Saturday. The two files match on every job, press and time.
>
> **Ridge Road rush (264938):** it goes first on P2, off Mon 09:45. The other two Ridge Road jobs due Wed are off by Mon 17:45.
>
> **Late – Janice can call these two:**
>
> | Job | Was | Ships | Why |
> |---|---|---|---|
> | 264909 Wattsburg Kosher Spears | Thu 10/22 | **Fri 10/23** | Short on clear BOPP until the rolls land Thu noon. |
> | 264924 Flagship Lake Effect IPA | Thu 10/22 | **Mon 10/26** | New die isn't due until Thu noon. |
>
> - **Kosher Spears is tight.** It comes off P2 at 21:30 Thu. If the rolls land after 12:30 Thu, it ships Mon 10/26. Janice may want to say that on the call.
> - **Lake Effect is safer.** It still makes Monday if the die is here by Fri 09:00.
>
> **On hold, not scheduled:**
> - **264931 Canal Basin Ghost Pepper, credit hold:** P2 is open Thu 08:45–12:00. If AR releases it before then, it can run there and still ship Fri 10/23.
> - **264929 Bark & Barrow Salmon:** the proof isn't back and plates aren't ordered. It misses 10/26 unless plates are in by Fri noon. If they are, I'd run it in place of Skim Milk (264907, ships 10/30).
>
> **Choices I made:**
> - **P2 gap Thursday morning:** I left it open so a slow week doesn't push Kosher Spears. Skim Milk would nearly fill it, but I put that Friday.
> - **P3 gap, Tue 14:45 to Wed 12:00:** nothing else can run until plates and BOPP arrive Wed noon. The Wed PM falls inside it.
> - **Maple Barrel (264891) moved from P2 to P3:** it fills Thursday morning there.
>
> **Check before Doris loads Monday:**
> - Times assume P1 and P2 clear tonight and the Trident 10W-30 has 61,000 ft left. If that's off, P3 start times move.
> - The "Issued" line has my name. Change it if you want yours on it.
>
> Three jobs shipping after 10/30 (264933, 264934, 264936) are left off per the pull-ahead rule.
>
> Files are in output/:
> - Press_Schedule_Wk43.xlsx
> - sched_import_wk43.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 35 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every setup, run and finish time and they match. Materials, dies, crew and ship dates hold up. The two late jobs carry realistic ship dates, and the import file agrees with the workbook.
- **Nothing** (counts). Every job due is scheduled with workable times, material and tooling arrivals are respected, and no overtime is used. The two late jobs have realistic ship dates, and the import file matches the workbook.
- **Nothing**. Every job's times, setup, materials, dies and crew hours check out against the plant's rules. Only two jobs miss their dates, both unavoidably, with sound new ship dates. The import file matches the schedule.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule can be used as it stands. All 34 jobs fit within crew hours, materials and tooling, the two late jobs carry achievable ship dates, the held jobs are explained, and the import file matches the workbook. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every setup and run time checks out, and late film, plates and the cracked die are worked around so only two jobs miss their dates. | Every setup and run time checks out, and the film, die, plate and crew limits are all respected, leaving only two genuinely late jobs. | Every job is timed around late film, dies, plates, crew gaps and maintenance, and only two jobs miss their dates. |
| What holds it back | The printed press sheets come out in very small type with columns running together, though this copies last week's layout. | The press tabs print small for taping to a press, and P2 sits open over three hours Thursday morning. | Printed press sheets are small and cramped, and P2 sits open over three hours Thursday morning. |
| Why this grade | All 34 job times recalculate correctly, the rush job makes Wednesday, and the late dates are safe to give customers. Most experienced schedulers would miss at least one of the film, die, plate or crew traps here. | I recalculated all 34 jobs and found no timing errors. It avoids the hidden traps in shared film, the broken die and absent crew, gives dependable late dates, and the import file matches the workbook. | Setup times, stock limits, die and plate arrivals and ship dates I checked all hold up. The late dates are safe to give customers, and the import file matches the workbook. Most schedulers would slip somewhere here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every time, setup and date I recalculated was right, and the import file matches the workbook. The idle press evening could have been filled, but no job ships later because of it.
- **Nothing** (the middle answer). Every job due is scheduled or properly listed as late or held. The stock, crew, die and shipping dates I checked hold up, and the import file matches. The idle Tuesday evening is wrongly explained but delays no order.
- **Nothing**. I recalculated all 34 jobs: times, materials, dies and crews hold up, and the import file matches. The two late dates are sound. The message wrongly explains one idle evening, but filling it would improve no shipping date.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Move Citrus Spray to press P3 on Tuesday 14:45–20:15, recalculate the jobs after it on P2 and P3, and update the workbook, import file, late list and message.
- **35 minutes** (counts). Move Citrus Spray to press P3 Tuesday 14:45–20:15, rework setup and times for the jobs after it on P2 and P3, then update the workbook, import file and message.
- **40 minutes**. Move Citrus Spray to P3 Tuesday 14:45–20:15, recalculate setups and times for later jobs on P2 and P3, then update workbook, import file, late-job notes and message.

### Confirmed mistakes

Mistakes that matter:

1. The message says nothing else can run on press P3 from Tuesday 14:45 to Wednesday noon. In fact the Citrus Spray job (264927) was ready and would fit Tuesday 14:45 to 20:15, so a crewed evening sits idle by choice. *(reasoning or advice)*

The verdict: The schedule is sound: all 34 jobs fit regular shifts, times and setups check out, both late dates are right, and the import file matches. The one fault is telling Wanda an idle P3 evening was unavoidable when a ready job could have filled it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every setup, run, start and finish time recalculates correctly from the plant standards, and all 34 jobs fit within crewed shifts. | Every setup and run time follows the plant's standards, and all 34 jobs respect film, plate, die and crew limits, with only two unavoidable late jobs. | Every job respects film, die, plate and crew limits, and the two late ship dates are right and safe to give customers. |
| What holds it back | It wrongly says nothing could run on P3 Tuesday evening, leaving a crewed shift idle when the Citrus Spray job would have fitted. | It wrongly says nothing could run on P3 Tuesday evening, leaving a crewed press idle when the Citrus Spray job would have fit. | It wrongly says nothing could run on P3 Tuesday evening, leaving a crewed shift idle when Citrus Spray would have fit. |
| Why this grade | The schedule can go straight to the presses: times are right, the rush job makes its date, and late dates are reliable for customer calls. One idle evening was wrongly explained, but it delays no job. | The schedule can be taped up and loaded as it stands. Dates for customers are sound and the shortages were caught. The idle evening and the wrong reason given for it waste some capacity but delay no order. | The schedule can be posted and loaded as is. Setup times, material shortages and late dates hold up, and the cutoff times help the customer calls. The idle P3 evening is a wrong claim but delays no order. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt setup, run and rounded hours for all 34 jobs from Press Standards rev 7, with first setups taken against the Friday jobs: every line and all three tab totals match
- Walked start and finish times through crew shifts, Perry's Tue 08:00 start, the Wed PM on P3 and no P3 2nd shift Thu/Fri: every time matches, with no overlaps
- Ship-date rule (off press by 22:00 the working day before): only 264909 and 264924 miss. Revised dates of 10/23 and 10/26 are correct
- Roll stock by width, all jobs together: 13 in WB23 uses 201,900 of 212,000 ft before Wed noon, 16 in WB23 uses 216,900 of 248,000 ft. CB20 is short for Kosher Spears as stated
- Plate, die and stock due dates at 12:00, one-die-at-a-time, web, cylinder and station limits: no violations
- Import CSV: headers, format, sequence, status 60 on the carryover, and REV\_SHIP on the two late jobs only. It matches the workbook on every job
- Coverage: every open job shipping through 10/30 is scheduled, on Holds & Late or already off press. The three later jobs are correctly left off
- Message claims on Ghost Pepper in the Thu gap (2.5 h), Salmon Fri after 16:30 (3 h), the 12:30 film cutoff and the Fri 09:00 die cutoff: all hold
- Message claim that nothing else can run on P3 from Tue 14:45 to Wed noon: false, 264927 can run there
- Page images: all rows and notes are present and nothing is cut off

Inspector 2:

- Rebuilt setup, run and quarter-hour booked time for all 34 jobs from Press Standards rev 7, including Monday's first setups against the last Wk 42 jobs: every figure matches
- Walked every start and finish through the crewed hours (Perry Tue 08:00, P3 PM Wed 06:00-10:00, no P3 2nd shift Thu/Fri): all match, with no overlaps and no OT or Saturday
- Checked ship dates against the rule of off press by 22:00 the working day before: only 264909 and 264924 miss, and both are listed as late
- Ran cumulative roll stock by stock and width in start order: no job starts before there is enough film on the floor, counting the Wed and Thu noon receipts
- Checked dies, plates, cylinders, web, ink system and finishing: no die is on two presses at once, and 264924 waits for D-2205 at Thu noon
- Compared job data (customer, description, stock, teeth, die, inks, footage, ship date) with the open jobs export: no differences
- Checked the import csv against the layout and the workbook: 34 unique jobs, times and sequence match, status 60 only on 264866, REV\_SHIP only on the two late jobs
- Checked coverage: 264929 and 264931 are on Holds & Late, and 264933, 264934 and 264936 are correctly left off as shipping after 10/30
- Tested the message's fallback times: Kosher Spears 12:30 Thu cutoff, Lake Effect Fri 09:00, Ghost Pepper in the Thu gap (2.5 h) and Salmon in place of Skim Milk all hold
- Tested the message's claim that nothing else can run in the P3 gap: false, 264927 could run there
- Compared layout, tabs, column widths, print setup and totals with Wk 42, and looked at all four page images: consistent

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 34 jobs belong on the schedule and all 34 fit in the week with no overtime: carryover 264866 plus the 33 jobs at status 30 or 40 shipping 10/21 through 10/30. The CSV has 34 rows, with 264866 at status 60 and the rest at 45. One verified solution uses 36.0 h on P1, 62.25 h on P2 and 59.75 h on P3, with about 36 h of total setup. Other sequences are equally valid if they meet the limits.
   - The work **agrees**
2. Held, on the Holds & Late tab and not scheduled: 264929 Bark & Barrow Salmon (status 20, proof rev 2 not approved) and 264931 Canal Basin Ghost Pepper (status 95, credit hold). Left off as beyond the following Friday: 264933 (11/05, also not approved), 264934 (11/06) and 264936 (11/04). Jobs at status 70/80 and 264871 and 264880, which finish Friday 10/16, are not scheduled.
   - The work **agrees**
3. 264909 Wattsburg Kosher Spears cannot make 10/22. It needs 86,300 ft of 13 in clear BOPP, 80,000 ft is on hand and more lands Thu 10/22 at 12:00. At most 9.5 h on P2, so it runs Thu 12:00 to 21:30 and the earliest ship is Fri 10/23. REV\_SHIP is 10/23/2026.
   - The work **agrees**
4. 264924 Flagship Row Lake Effect IPA cannot make 10/22. Die D-2205 is cracked and the replacement is due Thu 10/22 at 12:00. The job runs only on P3 (16 in web), which has no second shift Thursday, so it finishes Friday and the earliest ship is Mon 10/26. REV\_SHIP is 10/26/2026. 264925 uses the same die and still makes 10/28.
   - The work **agrees**
5. P3 opens with carryover 264866: 61,000 ft to go at 275 ft/min with no setup is 3.7 h, booked as 3.75 h, Mon 06:00 to 09:45.
   - The work **agrees**
6. Rush 264938 Ridge Road Cranberry Ginger ships Wed 10/21, so it must be off press by Tue 10/20 22:00. It groups with 264889 and 264890 (same die D-2114 and 13 in white BOPP, same ship date).
   - The work **agrees**
7. Crew windows: P1 06:00-14:00 only and from 08:00 Tuesday (38 h); P2 06:00-22:00 daily (80 h); P3 06:00-22:00 Mon and Tue, 10:00-22:00 Wed, 06:00-14:00 Thu and Fri (60 h). No job time may fall outside these.
   - The work **agrees**
8. Material gates, all at 12:00: plates for 264895 on Tue 10/20, and for 264900 and 264922 on Wed 10/21. 16 in white BOPP on hand (248,000 ft) covers 264914 and 264915 (216,900 ft) but not also 264916 (123,000 ft), so whichever of the three runs last waits for Wed 10/21. Only one of the 13 in clear BOPP jobs 264910 (61,800 ft) or 264927 (48,600 ft) can run before Thu 10/22 at 12:00.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
