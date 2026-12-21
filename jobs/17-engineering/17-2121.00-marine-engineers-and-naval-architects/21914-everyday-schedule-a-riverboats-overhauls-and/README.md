# Schedule a riverboat's overhauls and servicing

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Marine Engineers and Naval Architects](../README.md) › everyday assignment for O\*NET task 21914

> **O\*NET task:** Schedule machine overhauls and the servicing of electrical, heating, ventilation, refrigeration, water, and sewage systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a year's dated schedule of overhauls and system servicing for an overnight river cruise vessel, including its winter yard period. |
|:---|:---|
| Employer (invented) | Harrigan Power & Machinery Co., Marine Services Division, Sacramento, CA |
| To hand over | Excel workbook (dated schedule, day-by-day yard plan, one-page year view) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Heather Mitchell, Delta Packet Line  
> **To:** Samir Elliott, samir.elliott@harriganpower.com  
> **Date:** Tuesday, April 14, 2026  
> **Subject:** Georgiana maintenance schedule, May to next April
>
> Hi Samir,
>
> Hope you're dodging the pollen. Season's rolling, so it's time for the new maintenance schedule for the Georgiana: May 1, 2026 through April 30, 2027, winter yard period included. Same idea as always. Every overhaul and service on Dmitri's list gets a date and one of your crews, and the boat still sails when the calendar says she sails.
>
> One Excel workbook is great. I'd like three things in it:
>
> 1. The full schedule in date order: job number, what it is, which crew, how long, and what you figure the hour meter will read for the hours-based jobs. Dmitri checks that against the real meter as we go.
> 2. A day-by-day for the yard period, January 4 to February 12, by crew.
> 3. A one-page year view that prints on 11x17. It's going on the engine room wall.
>
> If something on the list doesn't come up this year, just note when you think it will.
>
> Attached:
>
> - Georgiana_PM_list_Apr2026.xlsx, Dmitri's list, with what was last done and when
> - Georgiana_hour_meters.csv, meter readings from every trip since last April
> - 2026-27_sailing_calendar.pdf
> - Carquinez_yard_booking_Jan2027.pdf
> - Chief_notes_Jensen.docx, how far he'll let things stretch and a few wants
> - Service_Agreement_MS-2611_Exhibit_B.pdf, your crews and hours, so it's all in one place
>
> Friday the 24th would be perfect. It goes to Dmitri and me first, then Tiffany in your dispatch books the crews from it.
>
> Thanks a bunch,
>
> Heather  
> Port Captain, Delta Packet Line

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-27\_sailing\_calendar.pdf](inputs/2026-27_sailing_calendar.pdf) · PDF, 5 KB
- [Carquinez\_yard\_booking\_Jan2027.pdf](inputs/Carquinez_yard_booking_Jan2027.pdf) · PDF, 3 KB
- [Chief\_notes\_Jensen.docx](inputs/Chief_notes_Jensen.docx) · Word document, 37 KB
- [Georgiana\_PM\_list\_Apr2026.xlsx](inputs/Georgiana_PM_list_Apr2026.xlsx) · Excel workbook, 15 KB
- [Georgiana\_hour\_meters.csv](inputs/Georgiana_hour_meters.csv) · CSV table, 2 KB
- [Service\_Agreement\_MS-2611\_Exhibit\_B.pdf](inputs/Service_Agreement_MS-2611_Exhibit_B.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Georgiana\_Maintenance\_Schedule\_2026-27.xlsx](output/Georgiana_Maintenance_Schedule_2026-27.xlsx) · Excel workbook, 40 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Heather,
>
> The new schedule for the Georgiana is attached, for you and Dmitri to review before Tiffany books crews from it. The first work is Friday, May 1. Every sailing stays on your calendar, and every job on Dmitri's list has a date and crew or a note on when it comes due.
>
> The workbook has the full schedule, the yard day-by-day and the 11x17 wall chart. I added a tab showing when each line is next due and a trip-by-trip meter forecast where Dmitri can enter real readings.
>
> **Big overhauls**
>
> | Job | Dates | Where |
> |---|---|---|
> | GE-2 in-frame | Aug 7–13, 2026 | Our dock, open week |
> | ME-P top-end | Nov 6–17, 2026 | Our dock |
> | GE-1 in-frame | Nov 18–24, 2026 | Our dock |
> | ME-S D-check | Jan 12–15, 2027 | Yard, on the blocks |
>
> **Please look at these first**
> - **August has no spare day.** GE-2 reaches 16,000 hours around September 18, so the open week is the only window. The in-frame takes all five working days. The 3-hour load run is the morning of August 14, and she sails at 5 pm.
> - **The ME-P top-end is in November, not the yard.** Its oil is due then anyway, and it leaves the yard period lighter. The diesel crew then has November 30 to December 3 spare before the December 4 trip.
> - **The GE-1 kit has to be here by November 18.** If it's late, the in-frame could move to February or early March, but GE-1 would then need an oil change in November.
> - **There are no crews on Friday, July 3.** That pushes one GE-1 oil change early, to June 26 at about 165 hours. ME-P on May 29 (179 hours) and GE-1 on March 26 (187 hours) are also under Dmitri's 200.
> - **ME-P on July 10 can't slip.** It will be about 18 hours over, and Dmitri allows 25.
> - **The yard list is done by January 29.** That leaves February 1–9 open before the engine run and sea trial.
>
> The one overhaul not coming up this year is the ME-S top-end, which I expect in winter 2027–28.
>
> The meter forecasts use your average hours per trip since last April. They leave out hours run at the dock, roughly 10 to 20 per generator over the year.
>
> **Questions**
> 1. Heather, do you want a diesel crew on standby for the weekend of August 8–9? Weekends aren't in the agreement, so it would need a separate arrangement. Without it, any problem with GE-2 puts the August 14 sailing at risk.
> 2. Dmitri, can your crew put a generator on line with the A/C running for 4 hours on July 10? The infrared survey needs it, and she'd normally be on shore power.
> 3. Dmitri, are you happy doing the ME-S D-check in January? The top-end next winter includes another one, only about 1,400 hours later. I followed your rule and left the top-end for next winter.
>
> The file is in output/:
> - Georgiana_Maintenance_Schedule_2026-27.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every listed job has a workable date and crew, or a note saying when it falls due. Sailings, yard dates and the chief's limits are respected. The known slips are an hour or a few weeks and change no booking.
- **Nothing** (counts). Every job has a workable date and crew within the chief's limits, sailings and yard rules. The slips are one-hour differences in two notes and a distant next-due date a few weeks early, which change no booking.
- **Nothing**. Every job has a workable date, crew and meter forecast, and the limits, holidays and yard dates are respected. The slips are one-hour differences in two notes and a far-off date a few weeks out, which change no booking.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The next-due sheet says the starboard main engine's C-check runs out of hours in late December 2027. Its own forecast is then about 16 hours short of the limit, so the 12-month limit in mid-January 2028 comes first. *(fact or figure)*
2. Two oil-change notes disagree with the meter figures beside them. July 10 says 18 hours over when the row shows 19, and December 16 says 16 when it shows 15. Both stay inside the 25-hour allowance. *(fact or figure)*

The verdict: A dependable schedule: every job has a date and crew, the big overhauls fall in the right windows, and the yard sequence and crew limits hold. The only errors are small: two notes an hour off and one next-year due date a few weeks early.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It fits every overhaul and service into the sailing calendar within the chief's limits, with meter forecasts and reasons for the tight calls. | Every overhaul and service fits the sailing calendar, crew limits, yard rules and the chief's stretch limits, with short reasons for the tight calls. | Every job gets a workable date that respects the chief's limits, crew rules, yard constraints and sailings, with big overhauls in the right windows. |
| What holds it back | A few notes disagree by an hour with the meter figures beside them, and one next-due date gives the wrong governing limit. | No short summary of the tight dates and decisions for Heather and Dmitri; they must find them in the row notes. | Several oil changes sit within a few hours of their limit, and no short summary up front flags the tight dates or key decisions. |
| Why this grade | All three requested sheets are there and usable. The big engine jobs land in the right quiet periods, yard and crew rules are respected, and a live meter tracker is added. The only slips are trivial. | All three requested sheets are there and usable. The big engine jobs land in the only windows that work, no limit is broken, and a live meter tracker is added. The few slips are an hour or a few weeks, harmless. | All three requested sheets are there and usable. The overhauls, Coast Guard exam, dead switchboard and crew limits all fit together. The only slips are one-hour note mismatches and one far-off due date, none affecting the bookings. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every job has a workable date and crew within the chief's limits, sailings and yard dates. The slips are one-hour note differences and approximate dates after this schedule ends, which next year's schedule will rework. No booking changes.
- **Nothing** (counts). Every job has a workable date and crew, the limits, sailings and yard dates hold, and the wall chart fits one page. The slips are approximate dates after this schedule ends and one-hour note differences; no booking changes.
- **Nothing**. Every job has a workable date and crew, within the chief's limits and around the sailings and yard dates. The small errors sit in rough estimates beyond the schedule year or are one-hour slips in notes, changing no booking.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The next-due tab puts the port main engine's next oil change at about May 28, 2027. By the workbook's own forecast that is about 282 hours since the last one, past the chief's 275-hour limit. May 21 is the last safe Friday. *(fact or figure)*
2. The next-due tab says the starboard main engine's 1,500-hour check comes due in late December 2027 on hours. Its own figures fall about 16 hours short by then, so the 12-month limit in mid-January 2028 comes first. *(fact or figure)*
3. Two notes on hours past the oil-change interval are off by one against the columns beside them: December 16 says 16 and should say 15, and July 10 says 18 where the columns show 19. Both stay within the 25-hour allowance. *(fact or figure)*

The verdict: A dependable schedule: every job is dated and crewed or explained, the big overhauls fall before their hour limits, and the sailing, yard and crew rules are all kept. The only errors are small slips in two next-due dates and two notes.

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
| What it does best | It fits every overhaul and service around sailings, crew limits, holidays and engine-hour limits, and explains the tight spots plainly. | It fits every overhaul and service around sailings, crew limits, yard rules and engine-hour limits, and explains the tight choices. | It fits every overhaul and service into the sailing calendar within the chief's limits, and explains the tight dates plainly. |
| What holds it back | A few next-due dates and hour notes are slightly off, including a May 2027 oil change placed a week too late. | A few next-due dates and hour notes are slightly off, including one oil change after the schedule year suggested a week late. | A few next-due dates and notes are slightly off, including a port engine oil change shown one week too late in May 2027. |
| Why this grade | All three requested pieces are there and usable. The big overhauls land in the right windows, the chief's limits hold all year, and the message flags the real risks. The only slips are small and mostly beyond the schedule year. | Every job has a workable date and crew, the big overhauls land in the right windows, and the message flags the real risks. The only errors are small and mostly fall outside the year being scheduled. | Every job has a workable date and crew, the big overhauls land in the right windows, and the risks are flagged up front. The few slips are tiny and mostly fall after the schedule year ends. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the trip averages from the meter CSV: DEL, BAY and HOL main-engine averages and the pooled generator averages (31 trips, 25-25 excluded) all match the forecast tab
- Rebuilt the meter forecast trip by trip against the sailing calendar: every date, route and reading agrees
- Traced every meter-forecast formula on the Schedule: each points to the right engine and the right trip
- Checked every B and C check interval: none passes 275 h (or 1,650 / 1,100 h). The tightest is ME-P on Jul 10 at about 268.5 h
- Checked top-ends, in-frames and D-check: GE-2 at 15,582 h, GE-1 at 15,742 h and ME-P at 23,665 h are all inside their numbers. ME-S D-check at 23,550 h is before 23,696 h. Leaving the ME-S top-end for next winter follows the Chief's rule
- Checked all calendar-based jobs against the last-done dates and the two-week / one-month limits: all inside, and the backflow test is before Jun 20
- Checked crew loading: no more than two crews and 7 h on turnarounds, 8 h on other days, none on holidays or no-contractor days
- Checked yard constraints (Coast Guard exam, board dead, hull closed Jan 21, launch, alignment after floating, Feb 10 engine run, sea trial): all met. Crew-hour totals of 86, 38, 6 and 51 are right
- Compared the Year view with the Schedule line by line: every job is there on the right day and crew. It is set to one 11x17 page and is readable
- Checked that every line on the PM list is booked or explained, and that the Chief's extras (load runs, break-in oil, berth run, trial) are included: complete
- Projected the 2027 season with the same routes to test the next-due dates: they hold except ME-P job 101
- Checked the message's dates, hours and claims against the workbook: they agree

Inspector 2:

- Recomputed average hours per trip from the meter CSV (17 DEL, 15 BAY, 3 HOL, with trip 25-25 excluded for the generators): matches the forecast tab
- Rolled the meter forecast forward trip by trip against the sailing calendar, including the yard runs and sea trial: every reading I checked matches
- Checked the hours-based jobs against Dmitri's 10% limit and the hard overhaul limits: all inside, with the tightest being ME-P on July 10 (about 18 h over) and GE-2 on Dec 16 (about 16 h over)
- Recomputed due and latest dates for the calendar jobs by code, using the 2-week and 1-month grace periods: no late jobs and no wrong dates
- Compared job hours, crews, equipment and descriptions with the PM list: no differences. The lines not booked on their own are 103, 104, 105, 108, 205, 206 and 406, and all are explained
- Added up crew hours and crews aboard on turnaround Fridays: none over 7 h or two crews. No crews are booked on holidays or weekends
- Checked the yard period against the Carquinez booking (no-contractor days, Coast Guard exam, hull closure, launch, dead switchboard, sea trial): no conflicts. Crew totals of 86, 38, 6 and 51 h are correct
- Checked the overhaul windows for 107, 207, 208 and 106, and the deferral of 108 to next winter: consistent with the chief's rules
- Viewed the schedule, yard, year view and next-due page images: readable, and the year view fits one 11x17 page
- Projected the later-year due dates for mains and generators: all reasonable except job 104

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Running-hour rates from the meter log: mains about 38 h per DEL trip, 52 h per BAY trip, 21 h per HOL trip; generators about 83 h each per 7-night trip and 48 h each per HOL trip. Forecast meters, all within about 1%: Aug 7, 2026 ME-P 23,146, ME-S 22,968, GE-1 14,763, GE-2 15,572; Nov 6, 2026 ME-P 23,672, ME-S 23,494, GE-1 15,759, GE-2 16,568; arriving at the yard ME-P 23,742, ME-S 23,564.
   - The work **agrees**
2. GE-2 in-frame overhaul (208, 40 h, 5 days) goes in the open week, Aug 7 and 10-13, 2026, with the 3 h load run by Aug 14: the meter reaches 16,000 in about the third week of September and overhauls may not run past the number. It covers the top-end (206), which comes due at 16,011. Break-in oil change follows on Aug 21.
   - The work **agrees**
3. GE-1 in-frame overhaul (207, 5 days) goes between Nov 6, 2026 and Mar 18, 2027 (kit lands end of October; the November dock period suits): about 15,759 h on Nov 6 and 16,000 reached around Mar 26 to Apr 2, 2027. It covers the top-end (205). Break-in oil change follows the first trip after it (Dec 8 if done in November).
   - The work **agrees**
4. ME-P top-end (107, 64 h, 8 days) is done in the winter, normally the yard period: about 11,790 h since the last one on arrival at the yard, with 12,000 reached in the Apr 16-23, 2027 trip. It covers the D, C and B checks (105, 103, 101).
   - The work **agrees**
5. ME-S top-end (108) is not due: about 9,670 h at the yard and about 11,100 h by November 2027, so it is left for winter 2027-28. The ME-S D-check (106, 4 days) is done this winter: 5,870 h at the yard, 6,000 reached in early April 2027 and the 10% stretch used up around July 2027. It covers the C and B checks (104, 102).
   - The work **agrees**
6. No crews on Fri Jul 3, 2026. GE-1 and GE-2 B-checks fall about every third trip (249 h, limit 275), and any check that would land on Jul 3 moves to Jun 26. Mains B-checks run roughly every 5 to 7 trips; ME-P is due May 1 (255 h). The backflow test (604) is done by Fri Jun 19, 2026, the last turnaround before its Jun 20 hard date.
   - The work **agrees**
7. Yard sequence: shaft seals, thruster and sea valves on the blocks (Jan 6-22), sea valves opened (801) before the Jan 12, 9 am exam, closed (802) after it and before Jan 21, 3 pm. No work on Jan 5, 18 or 25. Alignment (110) and generator control calibration (308) after Jan 26. Switchboard dead for 2 days with no RF or EL testing alongside. DM has 4 h of engine runs on Feb 10, with sea trial on Feb 11.
   - The work **agrees**
8. Placed by season or place: boiler annual (407) in November before the Dec 4 trip; MSD desludge (702) at the Sacramento dock in Nov-Dec; vacuum pumps (703), condensers (403) and shore power cables (303) around the August open week; chiller annual (402) and potable tanks (601) at the Sacramento dock in late Feb to March 2027, with the tank samples cleared before Mar 19 and walk-in annual (502) finished before stores load Mar 17. Line 406 is deleted and not scheduled.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
