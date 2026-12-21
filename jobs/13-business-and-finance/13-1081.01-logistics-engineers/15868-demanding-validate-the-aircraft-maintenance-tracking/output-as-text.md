# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Duesheet\_Manual\_Rev\_A.docx

[Open the file](output/Duesheet_Manual_Rev_A.docx) · Word document, 56 KB

Olentangy Air Cargo, Inc.  
Document OAC-IT-02, Revision A  
Describes duesheet.py version 0.9.3

| **Rev** | **Date**    | **By** | **Notes**                                                                                                                                      |
|---------|-------------|--------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Draft A | 12 Jan 2026 | WK     | Outline, data tables                                                                                                                           |
| Draft B | 20 Feb 2026 | WK     | Calculation rules                                                                                                                              |
| Draft C | 7 May 2026  | WK     | Sections 1 to 5 complete. 6, 7 and Appendix A still to write                                                                                   |
| A       |             |        | First release, for DOM signature. Sections 1 to 5 corrected against OAC-MP-01 Revision 7 and the script. Sections 6 and 7 and Appendix A added |

[TABLE]

| **Approved**                            |                                                                                                          |
|-----------------------------------------|----------------------------------------------------------------------------------------------------------|
| Pamela Stevens, Director of Maintenance | Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

#### 1. What Duesheet is

Duesheet is a planning list for our four Caravans. Every Friday after the last sheet is in, the records clerk runs it and gets one list of inspections, regulatory items, airworthiness directives, overhauls and life-limited parts, with what is left on each.

It is meant to replace the paper status sheets (Form OAC-20). It can do that once it follows every rule in section 4 and prints every item, and has been shown to. Section 7.4 sets out how. Until then both are kept.

It is a small Python script, duesheet.py, that reads one Excel workbook and one flight log export and writes one CSV file. It does not change its inputs. There is no database and no login. The current version is 0.9.3.

The program it serves is OAC-MP-01, the Approved Aircraft Inspection Program, Revision 7. Where this manual says "the AAIP", that is what it means.

##### 1.1 Who uses it

| **Person**                              | **Use**                                                                                      |
|-----------------------------------------|----------------------------------------------------------------------------------------------|
| Anita Guzman, records clerk             | Keys the workbook, runs the list, keeps Form OAC-20, posts both                              |
| Joshua Moore, lead mechanic             | Plans hangar work from the list. Tells Anita and Lauren of every ground run and test flight  |
| Lauren Vargas, dispatch                 | Exports the flight log. Checks Form OAC-20 and any hold card (6.2) before assigning aircraft |
| Laura Perkins, inspector                | Opens and closes AD items. Checks Form OAC-20 against the logbooks and signs it              |
| Pamela Stevens, Director of Maintenance | Owns the list and this manual. Signs Form OAC-20. Releases script changes                    |
| Cheyenne Esposito, contract developer   | Changes the script                                                                           |

#### 2. Files

Everything is on the shared drive in Maintenance\Duesheet.

| **File**                         | **Where it comes from**          | **Notes**                                                                                        |
|----------------------------------|----------------------------------|--------------------------------------------------------------------------------------------------|
| duesheet_tables.xlsx             | Keyed by hand                    | Five sheets, described in section 3                                                              |
| flight_log\_\<from\>\_\<to\>.csv | Dispatch export, one row per leg | The name of the file to read is on line 21 of the script and is changed every week (6.1, step 6) |
| duesheet.py                      | Contract developer               | Needs Python 3 and openpyxl                                                                      |
| duelist\_\<date\>.csv            | Written by the script            | Keep every Friday copy                                                                           |

Section 6.1 gives the steps to run it.

#### 3. Data tables

Sheet names and column headings must stay exactly as they are. The script finds its data by them.

##### 3.1 AIRCRAFT

| **Field**   | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                       |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| tail        | Registration. Must match the flight log exactly                                                                                                                                                                                                                                                                                                                                                   |
| msn, model  | Manufacturer serial and model. Not used in any calculation                                                                                                                                                                                                                                                                                                                                        |
| base_date   | Date of the opening balances, 31 Dec 2025                                                                                                                                                                                                                                                                                                                                                         |
| base_tt     | Aircraft total time in service at base_date, from the airframe logbook                                                                                                                                                                                                                                                                                                                            |
| base_hobbs  | Hour meter reading at base_date. Not used in any calculation                                                                                                                                                                                                                                                                                                                                      |
| base_ldg    | Total landings at base_date                                                                                                                                                                                                                                                                                                                                                                       |
| hobbs_drive | What makes the hour meter run. OIL PRESS (N417VL, N733VL): whenever the engine has oil pressure, so taxi and ground runs count. AIRSPEED (N628VL): from the takeoff roll to the landing roll, about two minutes a flight more than time in the air. SQUAT SW (N951VL): only while the wheels are off the ground. Only the last one reads the same as time in service. Not used in any calculation |

##### 3.2 TASK_DEF

One row per item. Intervals come from the AAIP or the AD and change only when those do (7.3).

| **Field**                 | **Meaning**                                                                                                                                                                                                                                      |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| task_code                 | Short code. Same code in COMPLIANCE and COMPONENTS                                                                                                                                                                                               |
| title                     | Text printed on the list                                                                                                                                                                                                                         |
| type                      | INSP: inspection, AAIP Tables 4-1 and 4-2. REG: required by regulation, Table 4-3. AD: airworthiness directive. OH: overhaul or hot section, Table 5-1. LLP: life-limited rotor part, Table 5-2. The type decides which rules in section 4 apply |
| int_hrs, int_ldg, int_cyc | Interval or limit in hours, landings or engine cycles                                                                                                                                                                                            |
| int_months                | Interval in months. For REG items these are calendar months (4.8)                                                                                                                                                                                |
| int_days                  | Interval in days                                                                                                                                                                                                                                 |
| parent                    | The check an AD is normally done with. For planning only. An AD keeps its own due point (4.7)                                                                                                                                                    |
| ref                       | Where the requirement comes from. Not used in any calculation                                                                                                                                                                                    |

##### 3.3 COMPLIANCE

One row each time something is done. The script uses the most recent row for each aircraft and code. Rows with work order CONV are the opening entries from the 31 December status sheets. Section 6.3 tells you how to key a work order.

| **Field**       | **Meaning**                                                                                                                                                                 |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| wo              | Work order number, or CONV                                                                                                                                                  |
| tail, task_code | What was done on which aircraft                                                                                                                                             |
| comp_date       | Date of sign-off. Never blank                                                                                                                                               |
| comp_tt         | Aircraft total time in service at sign-off, from the airframe logbook. **Not** the hour meter reading. On N417VL the meter reads more than 7,400 hours less than total time |
| comp_ldg        | Aircraft total landings at sign-off, from the airframe logbook                                                                                                              |
| remark          | Free text. Not printed                                                                                                                                                      |

##### 3.4 COMPONENTS

One row per item per installed unit. An engine has five: ENG-OH, ENG-HSI, CT-DISC, PT-DISC and IMP. When a unit comes off, fill removed_date and add a row for the new one. Section 6.4 gives the steps.

| **Field**       | **Meaning**                                                                                                                                                                                                                                             |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| tail, task_code | Aircraft and item                                                                                                                                                                                                                                       |
| part_no, serial | From the release certificate (FAA Form 8130-3)                                                                                                                                                                                                          |
| install_date    | Date installed, or 31 Dec 2025 for opening entries                                                                                                                                                                                                      |
| tt_at_install   | Aircraft total time when it was installed, from the change tag                                                                                                                                                                                          |
| used_at_install | Hours since overhaul, or cycles since new, on the unit when it was installed. Enter 0 **only** if block 11 of the 8130-3 says OVERHAULED (or the part is new). A unit that was repaired, inspected or moved from another aircraft keeps the time it had |
| oh_date         | Date of the last **overhaul**. If block 11 says anything other than OVERHAULED, this is not the date on that 8130-3. Carry the old overhaul date forward                                                                                                |
| removed_date    | Blank while installed                                                                                                                                                                                                                                   |

##### 3.5 GROUND_RUNS

One row per maintenance engine run. Each start is one cycle on every rotor part (4.10).

| **Field**      | **Meaning**             |
|----------------|-------------------------|
| run_date, tail | When and which aircraft |
| starts         | Number of engine starts |
| reason         | Free text               |

| **Version 0.9.3.** The script does not read this sheet. Keep keying it. You need it to work out cycles by hand, and version 1.0 will use it. (C9) |
|---------------------------------------------------------------------------------------------------------------------------------------------------|

##### 3.6 Flight log

| **Field**                | **Meaning**                                                                            |
|--------------------------|----------------------------------------------------------------------------------------|
| entry_id                 | Dispatch entry number                                                                  |
| log_date                 | Date of the duty, local. A leg that lands after 0000Z stays on the date the duty began |
| tail, pilot, from, to    | As filed                                                                               |
| out_z, off_z, on_z, in_z | Block out, takeoff, touchdown, block in. Zulu, hhmm                                    |
| hobbs_out, hobbs_in      | Hour meter at start and end of the leg                                                 |
| eng_start                | Y if the engine was started for this leg, N if it was left running from the last one   |
| landings                 | Landings on this entry. More than 1 on training flights                                |
| remarks                  | Free text                                                                              |

The log must hold **every** flight, including test, ferry and training flights that earn nothing. On 24 March a test flight on N733VL was never sent to dispatch, and the list was short by 0.8 hour and one landing from then on.

#### 4. How the list is worked out

This section says how each line has to be worked out. The shaded notes say where version 0.9.3 falls short. Each item is counted one way. The table shows which rule goes with which line.

| **Items**                                   | **Counted in**                              | **Next due is**                                 | **Window**               | **See**  |
|---------------------------------------------|---------------------------------------------|-------------------------------------------------|--------------------------|----------|
| CHK-A, CHK-B, CHK-C, FUEL-NOZ, OIL-FLT      | Aircraft hours                              | Last scheduled due point + interval             | 10%, at most 10 hours    | 4.4, 4.6 |
| CHK-D                                       | Aircraft hours and days                     | Each limit: last scheduled due point + interval | 10 hours, 15 days        | 4.4, 4.5 |
| BRK-WHL                                     | Landings                                    | Last scheduled due point + interval             | 10%, at most 25 landings | 4.4, 4.6 |
| BATT, CARGO-NET, CORR, FIRE-EXT             | Days                                        | Last scheduled due point + interval             | 15 days                  | 4.4, 4.6 |
| ALT-STATIC, XPDR, ELT                       | Calendar months                             | End of the 24th or 12th month                   | None                     | 4.8      |
| AD 2024-22-07, AD 2025-03-11, AD 2023-16-04 | Hours, landings, days                       | Last inspection + interval                      | None                     | 4.7      |
| AD 2025-19-03                               | Hours on the propeller hub                  | Last inspection + 150 hours on that hub         | None                     | 4.7      |
| ENG-OH, ENG-HSI, SG-OH, FCU-OH              | Hours on the unit                           | At the limit                                    | None                     | 4.9      |
| PROP-OH, TRIM-OH                            | Hours on the unit and months since overhaul | At the first limit reached                      | None                     | 4.5, 4.9 |
| CT-DISC, PT-DISC, IMP                       | Engine cycles                               | At the life limit                               | None                     | 4.10     |

##### 4.1 Aircraft hours

Hours are time in service (AAIP 3.1): from takeoff to touchdown. Current total time is base_tt plus the flight time of every leg since, taken from the off and on times in the flight log. If the on time is earlier than the off time, the leg crossed 0000Z. Add up the minutes first, then turn the sum into hours with one decimal. The airframe logbook is the authority, and this way of adding matched it at every sign-off from January to May.

[TABLE]

##### 4.2 Aircraft landings

Current landings are base_ldg plus the landings column of the flight log.

[TABLE]

##### 4.3 Cut-off

The list is good through the end of the run date. Flights on the run date are included.

[TABLE]

##### 4.4 Next due

For Tables 4-1 and 4-2 the schedule is kept (AAIP 3.3). Compare when the item was done with when it was due:

- **Inside its window, early or late:** next due is the last scheduled due point plus one interval.

- **Before the window opened:** next due is the point at which it was done plus one interval.

- **After the window closed:** this is an exceedance. Report it to the Director of Maintenance. Next due is still the last scheduled due point plus one interval.

Doing a check a few hours late does not push the next one out. Doing it a few hours early does not pull it in. This rule is not for ADs, regulatory items or components.

[TABLE]

##### 4.5 Two limits

CHK-D, PROP-OH and TRIM-OH have an hours limit and a calendar limit. Whichever comes first governs (AAIP 3.4). For CHK-D, each limit keeps its own schedule.

[TABLE]

##### 4.6 Tolerance

Items in Tables 4-1 and 4-2 have a window: 10 percent of the interval, at most 10 hours or 25 landings, or 15 days for items counted in days (AAIP 3.2). One of these that is past due but inside its window prints IN TOL, and the aircraft may fly.

**Nothing else has a window.** Once a regulatory item, an AD, an overhaul or hot section limit, or a rotor life limit is reached, the aircraft does not fly until the work is done.

[TABLE]

##### 4.7 Airworthiness directives

An AD is counted the way the AD says, from the last time that AD was done. The interval is a maximum. The schedule rule in 4.4 does not apply. The hangar may do an AD at the same visit as a check, but signing off the check does not sign off the AD, and the AD does not take its due point from the check.

Some ADs apply to a unit and go with it. AD 2025-19-03 applies to propellers 3GF-C703 with hubs HB3400 to HB3899. When one of those moves to another aircraft, the hours since its last inspection move with it.

[TABLE]

##### 4.8 Months

Regulatory items (Table 4-3) run to the last day of the calendar month. A test done on any day in May 2024 with a 24 calendar month interval is good through 31 May 2026. Component limits in months (Table 5-1) run date to date from the overhaul.

[TABLE]

##### 4.9 Component time

Time on a unit is used_at_install plus the aircraft hours flown since it was installed. What is left is the limit less that. A unit carries its time with it from one aircraft to another (AAIP 5.2). Only an overhaul sets it back to zero.

| **Version 0.9.3.** The arithmetic is right, but it uses the aircraft hours from 4.1, so the answer is off by the same amount. (C1) |
|------------------------------------------------------------------------------------------------------------------------------------|

##### 4.10 Engine cycles

Cycles are counted the manufacturer's way (AAIP 5.3). Over any period:

> cycles = engine starts + (landings - flights begun with an engine start) / cycle factor

Engine starts are legs with eng_start Y plus ground run starts. A ground run is a start and not a flight. The factor is 5 for CT-DISC and 10 for PT-DISC and IMP, so the three parts do not add up alike.

[TABLE]

##### 4.11 Missing data

No item may be left off the list. If a line cannot be worked out because something has not been keyed, it has to print at the top as NO DATA so it can be chased.

[TABLE]

##### 4.12 Sort order

By aircraft, then in the order of TASK_DEF.

#### 5. Reading the list

| **Column**                   | **Meaning**                                                                                      |
|------------------------------|--------------------------------------------------------------------------------------------------|
| tail, task_code, title, type | From the tables                                                                                  |
| serial                       | Component lines only                                                                             |
| last_date, last_value        | Date and hours or landings when last done. For components, install date and time now on the unit |
| due                          | Aircraft hours, landings or date at which it comes due. For rotor parts, the life limit          |
| remaining                    | What is left, in the unit shown. Negative is past due                                            |
| unit                         | HRS, LDG, CYC or DAYS                                                                            |
| status                       | See below                                                                                        |

| **Status** | **Meaning**                                           | **What to do**                               |
|------------|-------------------------------------------------------|----------------------------------------------|
| OK         | More left than the DUE SOON margin                    | Nothing                                      |
| DUE SOON   | 25 hours, 25 landings or cycles, or 45 days or less   | Plan the work                                |
| IN TOL     | Past due, inside the window. Type INSP only           | May fly. Book it in before the window closes |
| OVERDUE    | Past the window, or past due on an item that has none | Aircraft does not fly until done (AAIP 3.6)  |

| **Version 0.9.3.** DUE SOON starts at 20 hours, 25 landings or cycles, or 30 days. Use the wider margins in the table when you mark up Form OAC-20. A propeller overhaul takes about seven weeks, so order ahead of any flag. (C13) |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### 6. Procedures

While version 0.9.3 is in use, Form OAC-20 is the status list and the Friday run goes on beside it. The run keeps the tables current and gives you a second list to check against.

##### 6.1 Friday run and checks

1.  Ask Lauren for the flight log export through today. Save it in the Duesheet folder as flight_log_2026-01-01\_\<today\>.csv. Do not save over an older one. If you open it in Excel, close it **without** saving, because Excel drops leading zeros from the times.

2.  Check the export. For each aircraft, is the last flight of the day there? Is any flight in it twice? Does each hour meter reading start where the last one ended? A jump of more than 0.6 hour usually means a missing flight. Ask Joshua if there was a test flight or an engine run this week. Lauren corrects the log and exports it again. You do not edit it.

3.  From each airframe logbook, write down total time and landings at the end of today. Check them against the log with the formulas in A.1 and A.2. Hours should agree within 0.2 and landings exactly. If they do not, go to 6.7.

4.  Key the week's work: work orders (6.3), component changes (6.4), AD entries (6.5), ground runs.

5.  Save and close duesheet_tables.xlsx.

6.  Right-click duesheet.py, choose Open with, then Notepad. Line 21 starts FLTLOG =. Change the file name between the quotation marks to today's export. Change nothing else. Save and close. If you skip this, the script uses last week's log and does not tell you.

7.  In File Explorer, open the Duesheet folder, click the address bar, type cmd and press Enter. In the black window type python duesheet.py 2026-05-15, with today's date, and press Enter.

8.  The script prints four aircraft totals and a line count. The count should be **104** once items K1 to K7 on the change list have been keyed. If it is lower, a line has been left off. Find it before you go on (6.6). The right count changes when an AD is opened or closed, or when hub HB3655 comes off.

9.  Bring Form OAC-20 up to date (6.2).

10. Go down the two lists together. The figures will differ, because of the notes in section 4. What you are looking for is an item on one and not on the other, or a last-done date that does not match. Find out why.

11. If anything is OVERDUE on Form OAC-20, telephone Pamela and Lauren before you do anything else.

12. Laura checks Form OAC-20 and Pamela signs it. Post it. Write "Planning only" on the Duesheet print. File both with the export.

##### 6.2 Keeping Form OAC-20

Start from sheets written up from the Status tab of the validation workbook, once Laura has checked them against the logbooks. Each Friday enter the new logbook totals at the top of each sheet, then work out what is left:

| **Item**                     | **What is left**                                                     |
|------------------------------|----------------------------------------------------------------------|
| Hours items and ADs in hours | Next due hours - logbook total time                                  |
| Landings items               | Next due landings - logbook landings                                 |
| Days and months              | Next due date - today, in days                                       |
| Component hours              | Comes due at aircraft hours - logbook total time                     |
| Rotor parts                  | Life limit - (cycles at 31 December + cycles since, as in A.10)      |
| AD 2025-19-03                | Aircraft hours at which the hub comes due (6.5) - logbook total time |

When an item is done, write in the date, total time and landings, and a new next due point: by 4.4 for Tables 4-1 and 4-2, by 4.8 for Table 4-3, and from the last inspection for ADs.

**Between Fridays.** A weekly list can run out midweek. If anything has less left than 16 hours, 25 landings, 20 cycles or 7 days, write a hold card for Lauren with the figure the aircraft must not pass. For example: "N628VL: not past 11,515 landings until AD 2025-03-11 is signed off." The busiest weeks this year were 15.3 hours, 23 landings and 18 starts.

##### 6.3 Keying a completed work order

1.  Key it only when it is signed off in the logbook.

2.  In COMPLIANCE, add one new row for **each** item signed off. Never type over an old row. A higher check does not sign off a lower one (AAIP 3.7), and a check does not sign off an AD. If the work order signs for Check A, Check B and the strut AD, that is three rows.

3.  Fill in wo, tail, task_code and comp_date (as 2026-05-15). Copy comp_tt and comp_ldg from the logbook entry. Never use the hour meter.

4.  Choose the tail and the code by copying them from another row. A stray space stops the script finding the row, and it does not warn you.

5.  Check the date is not blank and the total time is close to this week's logbook total.

6.  Write the new due point on Form OAC-20 (6.2). If the item was done outside its window, tell Pamela.

Example. WO-26066, N733VL, 26 March, signed Check A and AD 2024-22-07 at 10,395.2 hours and 12,540 landings. Two rows, the same except for task_code.

##### 6.4 Changing a component

1.  Have the change tag (Form OAC-34) and the 8130-3 for the new unit in front of you.

2.  On the row of the old unit, fill in removed_date.

3.  Read **block 11** of the 8130-3, and block 12, before you key anything.

| **Block 11 says**                               | **used_at_install**                    | **oh_date**                       |
|-------------------------------------------------|----------------------------------------|-----------------------------------|
| OVERHAULED                                      | 0                                      | Date of this 8130-3               |
| REPAIRED, INSPECTED, TESTED, or anything else   | The hours it had when it last came off | Its last overhaul date, as before |
| No 8130-3, moved straight from another aircraft | The hours it had when it came off      | Its last overhaul date, as before |

4.  To find the hours it had when it came off: used_at_install on its old row, plus aircraft total time at removal, less tt_at_install on its old row.

5.  Add the new row: tail, task_code, part_no, serial, install_date, tt_at_install from the tag, used_at_install, oh_date. Leave removed_date blank. Do this the same day. Until you do, the item is not on the list at all.

6.  Look through Form OAC-21 for any AD that covers this part number and serial. Ask Laura if you are not sure. If there is one, key it for the new aircraft (6.5) and take it off the old one.

7.  If the papers do not give you the hours, do not guess and do not enter 0. Tell Laura. The aircraft waits until the figure is found.

8.  An engine change is five rows off and five rows on.

9.  If the aircraft is test flown, make sure Scott sends dispatch a sheet. Key the ground runs.

Example. Propeller HB3655 came off N628VL on 14 January at 9,428.4 hours and went on N733VL on 24 March at 10,389.0. Its 8130-3 says REPAIRED, "Hours since overhaul: refer to operator records" and "No ADs accomplished this visit". It had 3,850.9 + 9,428.4 - 9,417.8 = **3,861.5** hours. It was keyed as 0.

##### 6.5 Adding and closing an AD

**Adding**

1.  Laura opens a Form OAC-21 and tells you which aircraft or units it applies to.

2.  In TASK_DEF, add a row among the other ADs: code, title, type AD, one interval, and ref "Form OAC-21". Leave parent blank.

3.  In COMPLIANCE, add a row for each aircraft it applies to, from the first accomplishment on the form. Add the lines to Form OAC-20.

4.  If the first inspection has not been done, there is nothing to key and no line will print. Carry the first due point on Form OAC-20.

5.  Work out the new line count for 6.1, step 8, and write it down.

**An AD that goes with a unit**

Key it under the aircraft the unit is on now. For comp_tt enter tt_at_install less the hours the unit had used since its last inspection. HB3655 had used 94.6 hours when it went on N733VL at 10,389.0, so comp_tt is 10,294.4 and it came due at 10,444.4. Once it is inspected on that aircraft, key the real total time.

**Closing**

1.  Laura writes the closing entry on Form OAC-21 and names the paragraph that ends the inspections.

2.  In COMPLIANCE, cut the rows for that aircraft and that AD and paste them into a sheet called CLOSED. Add the closing entry there. Leave other aircraft alone.

3.  Line it out on Form OAC-20 with the work order number. The line count drops by one.

Example. Lock kit SK-208-214 went on N628VL on 11 March (WO-26047). Paragraph (i) of AD 2023-16-04 ends the inspections for that airplane only.

Never leave a line on the list with a note to ignore it. If an item has gone from an aircraft, find out where it went.

##### 6.6 Correcting a mistake

1.  Save a copy of duesheet_tables.xlsx with today's date in the name.

2.  Correct the row. Do not add a second one. In the remark column write what it said before, the date and your initials.

3.  Run the list again and check the line.

4.  If the wrong figure has been posted, take it down, post the corrected sheet and tell Pamela and Lauren.

If the script stops with an error, read the **last** line it prints:

| **Last line contains**                | **Usual cause**                                                                                                  |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------|
| FileNotFoundError                     | The file name on line 21 does not match the export                                                               |
| PermissionError                       | The tables or the last list are open in Excel. Close them                                                        |
| could not convert string to float: '' | A blank hour meter reading in the flight log. Lauren enters the reading, or 0.0 in both columns if there is none |
| does not match format                 | A date typed as text in some other form. Use 2026-05-15                                                          |
| NoneType                              | A blank comp_tt, comp_ldg or tt_at_install                                                                       |
| can only concatenate str              | A number typed as text, such as 12,028.3 with the comma                                                          |

If the line count is short, look for a blank comp_date, a blank used_at_install, a removed unit with no new row, or a tail or code that is spelled differently.

##### 6.7 When the list and the logbook disagree

The logbook governs. Until the difference is explained, use whichever figure leaves less. Dispatch does not release an aircraft that the status list **or** a logbook shows past a limit (AAIP 2.4).

1.  Is Duesheet wrong in a way section 4 already explains? If so, go by Form OAC-20 and carry on.

2.  If Form OAC-20 and the logbook differ in hours or landings, look for a flight missing from one of them, a flight entered twice, or an adding mistake. Work back to the last sign-off where they agreed.

3.  If they differ on when something was done, get the work order.

4.  If you cannot settle it the same day, tell Pamela. If either figure puts the aircraft past a limit, it stays on the ground until she has settled it. Write down what was wrong and how it was settled.

5.  Do not work around a red line. If it is wrong, get it corrected the same day, so that a red line always means something.

#### 7. Limitations and change control

##### 7.1 What version 0.9.3 gets wrong

All of these are on the change list for version 1.0. On 8 May the status agreed with the source records on 84 of 104 items.

| **Change** | **What is wrong**                             | **What it led to on 8 May**                                                      |
|------------|-----------------------------------------------|----------------------------------------------------------------------------------|
| C1, C3     | Hours from the meter. Run date left out       | Totals up to 25.9 hours high and 1.9 low                                         |
| C2         | Training landings not counted                 | N628VL axle AD: 37 landings shown, 9 left                                        |
| C4         | Schedule not kept                             | N417VL battery check: 6 days shown, 6 days past                                  |
| C5         | Second limit ignored                          | N951VL propeller: OK shown, 16 days past. N733VL Check D: OK shown, 12 days left |
| C6         | Window on items that have none                | N951VL strut AD: IN TOL shown, 4.5 hours past                                    |
| C7         | AD due point taken from Check A               | No error on 8 May. It would follow as soon as C4 was put in alone                |
| C8         | 30 day months                                 | N417VL altimeter and transponder: OVERDUE shown, good through 31 May             |

… (the rest is in the original file)

## Duesheet\_Validation\_2026-05-08.xlsx

[Open the file](output/Duesheet_Validation_2026-05-08.xlsx) · Excel workbook, 183 KB

**Sheet: Read first**

| Duesheet validation, Friday list of 8 May 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Olentangy Air Cargo, Inc. Checked against OAC-MP-01 Rev 7, Form OAC-20 (31 Dec 2025), Form OAC-21, the component releases and tags, and the flight log through the last leg of 8 May. |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |
|   |   | N417VL | N628VL | N733VL | N951VL | Note |
|   | Can it fly, on these records? | Yes, 5.4 hours | Yes, 9 landings | NO | NO | 417 is held to its strut AD and 628 to its axle AD. |
|   | Items tracked | 26 | 25 | 27 | 26 | 104 in all |
|   | OVERDUE | 0 | 0 | 1 | 2 |   |
|   | IN TOL | 1 | 0 | 0 | 0 |   |
|   | DUE SOON | 5 | 3 | 5 | 1 |   |
|   | OK | 20 | 22 | 21 | 23 |   |
|   | Status agrees with Duesheet | 19 | 22 | 21 | 22 | Of the 104 items. 84 in all |
|   | Duesheet shows more than is left | 4 | 7 | 5 | 10 | Counting the items where it misses the governing limit. The error runs both ways, so running ahead is not a safety margin |
|   | Duesheet shows less than is left | 19 | 17 | 18 | 11 |   |
|   | Exactly the same figure | 2 | 1 | 2 | 4 |   |
|   | Missing from Duesheet | 1 | 0 | 2 | 1 | N417VL TRIM-OH, N733VL ELT and AD 2025-19-03, N951VL IMP |
|   | On Duesheet but does not apply | 0 | 2 | 0 | 0 | Both AD lines on N628VL |
| The red lines on N417VL |   |   |   |   |   |   |
|   | None of the five was past its limit on Friday. Altimeter and transponder are good through 31 May. Check A had 11.9 hours left, the strut AD 5.4 hours and the turbine disc 16.6 cycles. |   |   |   |   |   |
|   | Three of them will be real soon: the strut AD within about two flying days, Check A within five, the disc within about seven. The battery check, which Duesheet shows with 6 days left, was due on 2 May and its window closes on 17 May. |   |   |   |   |   |
| Tabs |   |   |   |   |   |   |
|   | Due now and next | The work, most urgent first |   |   |   |   |
|   | Status | Every item on every aircraft, worked from the source records |   |   |   |   |
|   | Compare | Each Duesheet line against Status, with the reason for the difference |   |   |   |   |
|   | Aircraft totals | Hours and landings, why Duesheet differs, and proof against the logbook |   |   |   |   |
|   | Due points | Work done since 1 January and the schedule rule |   |   |   |   |
|   | Components and rotors | Time on units, the hub AD, rotor cycles |   |   |   |   |
|   | Records check | What was compared with what, limits flown past, open questions |   |   |   |   |
|   | Script changes | For Cheyenne |   |   |   |   |
|   | One-line change | Why C1 should not go in by itself |   |   |   |   |
|   | Table changes | For Anita and Lauren. K1 to K7 can be done now |   |   |   |   |
|   | Opening due points | 44 values for K9 |   |   |   |   |
|   | Tests | For Anita |   |   |   |   |
|   | Expected list | What version 1.0 should print |   |   |   |   |
|   | Flight log | Working copy with flight minutes |   |   |   |   |
| Judgements made |   |   |   |   |   |   |
|   | Hours are flight time from off and on times, which match the logbook total at every 2026 sign-off. Hours are kept to one decimal, as the logbook does. |   |   |   |   |   |
|   | Where an item in Table 4-1 has two limits, each keeps its own schedule. The AAIP does not say so, but the 31 December sheets were done that way (N417VL Check D: 12,530.9 hours from the date done, 22 September from the schedule). |   |   |   |   |   |
|   | DUE SOON uses the margins in section 5 of Draft C (25 hours, 25 landings or cycles, 45 days), not the shorter ones in the script. At the script's margins two items would read OK instead: N628VL CARGO-NET (34 days) and TRIM-OH (32 days). |   |   |   |   |   |
|   | The 24 March test flight was counted from Joshua's e-mail. The logbook total two days later proves it was flown and logged. |   |   |   |   |   |
|   | Except for ADs, work done since 1 January was taken from COMPLIANCE, because the work orders are not in the folder. |   |   |   |   |   |
|   | Blue figures are typed from a source. Black figures are calculated and will follow if a source figure is corrected. |   |   |   |   |   |

**Sheet: Due now and next**

| What is past due or coming up, most urgent first |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Estimates use each aircraft's own average since 1 January, on days it flew. |   |   |   |   |   |   |   |
|   | Aircraft | Item | Left | Duesheet left | Status | Runs out, flying days or date | What to do |
| 1 | N951VL | PROP-OH: Propeller overhaul | -16 | Not worked | OVERDUE | 2026-04-22 | Do not fly until HB2986 is replaced. HB2210 went out of 733 for overhaul on 25 March with seven weeks quoted, so about 13 May. It is outside the hub AD serial range and could go on 951. Joshua to confirm. |
| 2 | N951VL | AD 2024-22-07: Wing strut attach fittings | -4.5 | -2.6 | OVERDUE | Now | Do not fly until the paragraph (h) inspection is done. Check A has 3.7 hours left, so do both together. |
| 3 | N733VL | AD 2025-19-03: Propeller hub | -21.3 | Not on list | OVERDUE | Now | Do not fly until the hub has its eddy current inspection, or HB3655 comes off. |
| 4 | N417VL | AD 2024-22-07: Wing strut attach fittings | 5.4 | -20.5 | DUE SOON | 2 flying days | Good for one full flying day, and perhaps a second. Inspect after the first. Do Check A at the same visit. |
| 5 | N628VL | AD 2025-03-11: Main gear axle fitting | 9 | 37 | DUE SOON | 2 flying days | Inspect before nine more landings. One training flight uses five to seven. No training on 628 until it is done. |
| 6 | N951VL | CHK-A: Check A | 3.7 | -2.6 | DUE SOON | 1 flying day | With the strut AD. The window runs 10 hours past the due point. |
| 7 | N417VL | CHK-A: Check A | 11.9 | -20.5 | DUE SOON | 5 flying days | With the strut AD. |
| 8 | N417VL | BATT: Main battery capacity check | -6 | 6 | IN TOL | 2026-05-02 | Past its date and inside the window. The window closes 17 May. |
| 9 | N417VL | CT-DISC: Compressor turbine disc | 16.6 | -31 | DUE SOON | 7 flying days | Life limit, no window. Plan the disc change now. Ground runs count one cycle each, so keep them down. |
| 10 | N733VL | CHK-D: Check D | 12 | Not worked | DUE SOON | 2026-05-20 | Book it. The window closes 4 June. The 800 hour limit has 327 hours left. |
| 11 | N733VL | FUEL-NOZ: Fuel nozzle removal and flow test | 17.6 | -1.8 | DUE SOON | 6 flying days | Find the paperwork for the 26 February nozzle swap. Without a sign-off the item is due. |
| 12 | N417VL | ALT-STATIC: Altimeter and static system test | 23 | -16 | DUE SOON | 2026-05-31 | Book the avionics shop. No window. |
| 13 | N417VL | XPDR: Transponder test | 23 | -16 | DUE SOON | 2026-05-31 | With the altimeter test. |
| 14 | N733VL | ELT: ELT inspection | 23 | Not on list | DUE SOON | 2026-05-31 | Not on the Duesheet list at all. No window. |
| 15 | N733VL | CARGO-NET: Cargo net and restraint inspection | 20 | 15 | DUE SOON | 2026-05-28 | With Check D. |
| 16 | N733VL | AD 2023-16-04: Crew seat rail locks | 26 | 26 | DUE SOON | 2026-06-03 | With Check D. No window. |
| 17 | N628VL | TRIM-OH: Elevator trim actuator overhaul | 32 | Not worked | DUE SOON | 2026-06-09 | Order an exchange unit. The 36 month limit governs and has no window. |
| 18 | N628VL | CARGO-NET: Cargo net and restraint inspection | 34 | 45 | DUE SOON | 2026-06-11 | Plan it. |
| 19 | N733VL | CHK-A: Check A | 29.5 | 7.4 | OK | 11 flying days | Plan it. |
| 20 | N733VL | AD 2024-22-07: Wing strut attach fittings | 29.5 | 7.4 | OK | 11 flying days | With Check A. |
| 21 | N628VL | CHK-A: Check A | 33.4 | 33.5 | OK | 14 flying days | Plan it. The strut AD has 39.7 hours. |
| 22 | N733VL | CHK-B: Check B | 43.7 | 29 | OK | 16 flying days | Plan it. |
| 23 | N733VL | SG-OH: Starter-generator overhaul | 46.2 | 24.1 | OK | 17 flying days | SG-1902. Order an exchange unit. |
| 24 | N733VL | PROP-OH: Propeller overhaul | 61.8 | 3901.2 | OK | 24 flying days | HB3655 needs overhaul at 10,527.5 hours. Duesheet shows 3,901 hours left. The last shop quote was seven weeks, so order now. |

**Sheet: Status**

| Status of every tracked item, close of business 8 May 2026, from the source records |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 104 items. A window applies only to Tables 4-1 and 4-2 (AAIP 3.2). Everything else has none. Where an item has two limits, the worse one sets the status (AAIP 3.4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| This tab can be used to write up fresh Form OAC-20 sheets once the logbooks have been checked (see Records check). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DUE SOON margins: |   | hours / landings or cycles / days | 25 | 25 | 45 | From section 5 of Draft C. The script uses 20 / 25 / 30. |   |   |   |   |   |   |   |   |   |
| Aircraft | Code | Item | Table | Serial | Last done, or last overhaul | Done at | Unit | Interval or limit | Next due | Now | Left | Window | Due date | Days left | Window, days |
| N417VL | CHK-A | Check A, general inspection | 4-1 |   | 2026-02-25 | 11933.7 | HRS | 100 | 12040.2 | 12028.3 | 11.9 | 10 |   |   |   |
| N417VL | CHK-B | Check B, engine and controls | 4-1 |   | 2026-02-25 | 11933.7 | HRS | 200 | 12140.2 | 12028.3 | 111.9 | 10 |   |   |   |
| N417VL | CHK-C | Check C, structure and landing gear | 4-1 |   | 2025-12-16 | 11842.2 | HRS | 400 | 12240.3 | 12028.3 | 212 | 10 |   |   |   |
| N417VL | CHK-D | Check D, full airframe | 4-1 |   | 2025-09-25 | 11730.9 | HRS | 800 | 12530.9 | 12028.3 | 502.6 | 10 | 2026-09-22 | 137 | 15 |
| N417VL | FUEL-NOZ | Fuel nozzle removal and flow test | 4-1 |   | 2025-10-08 | 11747.4 | HRS | 400 | 12146.6 | 12028.3 | 118.3 | 10 |   |   |   |
| N417VL | OIL-FLT | Engine oil filter element replacement | 4-1 |   | 2026-01-28 | 11896.7 | HRS | 250 | 12143 | 12028.3 | 114.7 | 10 |   |   |   |
| N417VL | BRK-WHL | Brake and wheel inspection | 4-1 |   | 2026-03-13 | 15023 | LDG | 300 | 15334 | 15118 | 216 | 25 |   |   |   |
| N417VL | BATT | Main battery capacity check | 4-2 |   | 2025-11-15 |   | DAYS | 180 |   |   |   |   | 2026-05-02 | -6 | 15 |
| N417VL | CARGO-NET | Cargo net and restraint inspection | 4-2 |   | 2026-02-18 |   | DAYS | 180 |   |   |   |   | 2026-08-08 | 92 | 15 |
| N417VL | CORR | Corrosion inspection, belly and gear wells | 4-2 |   | 2025-10-12 |   | DAYS | 365 |   |   |   |   | 2026-10-07 | 152 | 15 |
| N417VL | FIRE-EXT | Portable extinguisher weigh and inspect | 4-2 |   | 2025-07-15 |   | DAYS | 365 |   |   |   |   | 2026-07-15 | 68 | 15 |
| N417VL | ALT-STATIC | Altimeter and static system test | 4-3 |   | 2024-05-02 |   | MOS | 24 |   |   |   |   | 2026-05-31 | 23 | 0 |
| N417VL | XPDR | Transponder test | 4-3 |   | 2024-05-02 |   | MOS | 24 |   |   |   |   | 2026-05-31 | 23 | 0 |
| N417VL | ELT | ELT inspection | 4-3 |   | 2025-06-18 |   | MOS | 12 |   |   |   |   | 2026-06-30 | 53 | 0 |
| N417VL | AD 2024-22-07 | Wing strut attach fittings, repetitive inspection | AD |   | 2026-02-25 | 11933.7 | HRS | 100 | 12033.7 | 12028.3 | 5.4 | 0 |   |   |   |
| N417VL | AD 2025-03-11 | Main gear axle fitting, repetitive inspection | AD |   | 2025-10-23 | 14782 | LDG | 500 | 15282 | 15118 | 164 | 0 |   |   |   |
| N417VL | AD 2023-16-04 | Crew seat rail locks, repetitive inspection | AD |   | 2025-08-14 |   | DAYS | 365 |   |   |   |   | 2026-08-14 | 98 | 0 |
| N417VL | ENG-OH | Engine overhaul | 5-1 | PCE-PC0417 | 2017-09-12 |   | HRS | 3600 | 12587.8 | 12028.3 | 559.5 | 0 |   |   |   |
| N417VL | ENG-HSI | Engine hot section inspection | 5-1 | PCE-PC0417 |   |   | HRS | 1800 | 12587.8 | 12028.3 | 559.5 | 0 |   |   |   |
| N417VL | PROP-OH | Propeller overhaul | 5-1 | HB4127 | 2023-06-14 |   | HRS | 4000 | 14211.6 | 12028.3 | 2183.3 | 0 | 2029-06-14 | 1133 | 0 |
| N417VL | SG-OH | Starter-generator overhaul | 5-1 | SG-2207 | 2026-01-26 |   | HRS | 1000 | 12921 | 12028.3 | 892.7 | 0 |   |   |   |
| N417VL | FCU-OH | Fuel control unit overhaul | 5-1 | A40772 | 2017-09-12 |   | HRS | 4500 | 13487.8 | 12028.3 | 1459.5 | 0 |   |   |   |
| N417VL | TRIM-OH | Elevator trim actuator overhaul | 5-1 | TA-466 | 2026-02-04 |   | HRS | 1000 | 12921 | 12028.3 | 892.7 | 0 | 2029-02-04 | 1003 | 0 |
| N417VL | CT-DISC | Compressor turbine disc, life limit | 5-2 | CT-77A31 |   |   | CYC | 5000 | 5000 | 4983.4 | 16.6 | 0 |   |   |   |
| N417VL | PT-DISC | Power turbine disc, life limit | 5-2 | PT-20318 |   |   | CYC | 8000 | 8000 | 4976.2 | 3023.8 | 0 |   |   |   |
| N417VL | IMP | Compressor impeller, life limit | 5-2 | IM-6604 |   |   | CYC | 10000 | 10000 | 8369.2 | 1630.8 | 0 |   |   |   |
| N628VL | CHK-A | Check A, general inspection | 4-1 |   | 2026-03-30 | 9531.1 | HRS | 100 | 9624.8 | 9591.4 | 33.4 | 10 |   |   |   |
| N628VL | CHK-B | Check B, engine and controls | 4-1 |   | 2026-03-30 | 9531.1 | HRS | 200 | 9724.8 | 9591.4 | 133.4 | 10 |   |   |   |
| N628VL | CHK-C | Check C, structure and landing gear | 4-1 |   | 2025-10-27 | 9329.3 | HRS | 400 | 9724.9 | 9591.4 | 133.5 | 10 |   |   |   |
| N628VL | CHK-D | Check D, full airframe | 4-1 |   | 2025-11-05 | 9342.6 | HRS | 800 | 10140.4 | 9591.4 | 549 | 10 | 2026-11-09 | 185 | 15 |
| N628VL | FUEL-NOZ | Fuel nozzle removal and flow test | 4-1 |   | 2026-02-18 | 9474.3 | HRS | 400 | 9868.2 | 9591.4 | 276.8 | 10 |   |   |   |
| N628VL | OIL-FLT | Engine oil filter element replacement | 4-1 |   | 2025-12-26 | 9411.1 | HRS | 250 | 9662.6 | 9591.4 | 71.2 | 10 |   |   |   |
| N628VL | BRK-WHL | Brake and wheel inspection | 4-1 |   | 2026-02-12 | 11319 | LDG | 300 | 11605 | 11506 | 99 | 25 |   |   |   |
| N628VL | BATT | Main battery capacity check | 4-2 |   | 2026-03-11 |   | DAYS | 180 |   |   |   |   | 2026-08-25 | 109 | 15 |
| N628VL | CARGO-NET | Cargo net and restraint inspection | 4-2 |   | 2025-12-24 |   | DAYS | 180 |   |   |   |   | 2026-06-11 | 34 | 15 |
| N628VL | CORR | Corrosion inspection, belly and gear wells | 4-2 |   | 2026-01-15 |   | DAYS | 365 |   |   |   |   | 2027-01-22 | 259 | 15 |
| N628VL | FIRE-EXT | Portable extinguisher weigh and inspect | 4-2 |   | 2025-07-15 |   | DAYS | 365 |   |   |   |   | 2026-07-15 | 68 | 15 |
| N628VL | ALT-STATIC | Altimeter and static system test | 4-3 |   | 2025-02-11 |   | MOS | 24 |   |   |   |   | 2027-02-28 | 296 | 0 |
| N628VL | XPDR | Transponder test | 4-3 |   | 2025-02-11 |   | MOS | 24 |   |   |   |   | 2027-02-28 | 296 | 0 |
| N628VL | ELT | ELT inspection | 4-3 |   | 2026-02-12 |   | MOS | 12 |   |   |   |   | 2027-02-28 | 296 | 0 |
| N628VL | AD 2024-22-07 | Wing strut attach fittings, repetitive inspection | AD |   | 2026-03-30 | 9531.1 | HRS | 100 | 9631.1 | 9591.4 | 39.7 | 0 |   |   |   |
| N628VL | AD 2025-03-11 | Main gear axle fitting, repetitive inspection | AD |   | 2025-08-27 | 11015 | LDG | 500 | 11515 | 11506 | 9 | 0 |   |   |   |
| N628VL | ENG-OH | Engine overhaul | 5-1 | PCE-PC0682 | 2016-10-04 |   | HRS | 3600 | 9829.8 | 9591.4 | 238.4 | 0 |   |   |   |
| N628VL | ENG-HSI | Engine hot section inspection | 5-1 | PCE-PC0682 |   |   | HRS | 1800 | 9826.3 | 9591.4 | 234.9 | 0 |   |   |   |
| N628VL | PROP-OH | Propeller overhaul | 5-1 | HB4402 | 2025-12-19 |   | HRS | 4000 | 13428.4 | 9591.4 | 3837 | 0 | 2031-12-19 | 2051 | 0 |
| N628VL | SG-OH | Starter-generator overhaul | 5-1 | SG-1641 | 2024-06-03 |   | HRS | 1000 | 9979.8 | 9591.4 | 388.4 | 0 |   |   |   |
| N628VL | FCU-OH | Fuel control unit overhaul | 5-1 | B11903 | 2022-05-10 |   | HRS | 4500 | 12526.3 | 9591.4 | 2934.9 | 0 |   |   |   |
| N628VL | TRIM-OH | Elevator trim actuator overhaul | 5-1 | TA-517 | 2023-06-09 |   | HRS | 1000 | 10011 | 9591.4 | 419.6 | 0 | 2026-06-09 | 32 | 0 |
| N628VL | CT-DISC | Compressor turbine disc, life limit | 5-2 | CT-68C12 |   |   | CYC | 5000 | 5000 | 3838 | 1162 | 0 |   |   |   |
| N628VL | PT-DISC | Power turbine disc, life limit | 5-2 | PT-18840 |   |   | CYC | 8000 | 8000 | 6306.5 | 1693.5 | 0 |   |   |   |
| N628VL | IMP | Compressor impeller, life limit | 5-2 | IM-5917 |   |   | CYC | 10000 | 10000 | 6306.5 | 3693.5 | 0 |   |   |   |
| N733VL | CHK-A | Check A, general inspection | 4-1 |   | 2026-03-26 | 10395.2 | HRS | 100 | 10495.2 | 10465.7 | 29.5 | 10 |   |   |   |
| N733VL | CHK-B | Check B, engine and controls | 4-1 |   | 2026-01-29 | 10316.8 | HRS | 200 | 10509.4 | 10465.7 | 43.7 | 10 |   |   |   |
| N733VL | CHK-C | Check C, structure and landing gear | 4-1 |   | 2025-12-16 | 10267.6 | HRS | 400 | 10670.7 | 10465.7 | 205 | 10 |   |   |   |
| N733VL | CHK-D | Check D, full airframe | 4-1 |   | 2025-05-26 | 9989.3 | HRS | 800 | 10793.1 | 10465.7 | 327.4 | 10 | 2026-05-20 | 12 | 15 |

… (50 more rows and more columns in the original file)

**Sheet: Compare**

| Duesheet list of 8 May against the source records, line by line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 102 Duesheet lines plus 4 items it left off. Minus in "Left, change" means there is less left than Duesheet shows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Aircraft | Code | Unit | Duesheet due | Duesheet left | Duesheet status | Records due | Records left | Other limit, days left | Records status | Due, change | Left, change | Status agrees? | Duesheet shows | Reason for the difference | Change no. |
| N417VL | CHK-A | HRS | 12033.7 | -20.5 | OVERDUE | 12040.2 | 11.9 |   | DUE SOON | 6.5 | 32.4 | NO | Less than is left | Due point: done in its window, so the next is 11,940.2 + 100, not 11,933.7 + 100 (AAIP 3.3). Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, C4, K7 |
| N417VL | CHK-B | HRS | 12133.7 | 79.5 | OK | 12140.2 | 111.9 |   | OK | 6.5 | 32.4 | Yes | Less than is left | Due point: done in its window, so the next is 11,940.2 + 200, not 11,933.7 + 200 (AAIP 3.3). Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, C4, K7 |
| N417VL | CHK-C | HRS | 12242.2 | 188 | OK | 12240.3 | 212 |   | OK | -1.9 | 24 | Yes | Less than is left | Due point: OAC-20 carries the schedule (12,240.3). Duesheet restarts it from the date done (AAIP 3.3). Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, C4, K7 |
| N417VL | CHK-D | HRS | 12530.9 | 476.7 | OK | 12530.9 | 502.6 | 137 | OK | 0 | 25.9 | Yes | Less than is left | Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). Second limit: Duesheet never works the 365 day limit (22 Sep 2026). | C1, C3, C5, K7 |
| N417VL | FUEL-NOZ | HRS | 12147.4 | 93.2 | OK | 12146.6 | 118.3 |   | OK | -0.8 | 25.1 | Yes | Less than is left | Due point: OAC-20 carries the schedule (12,146.6). Duesheet restarts it from the date done (AAIP 3.3). Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, C4, K7 |
| N417VL | OIL-FLT | HRS | 12146.7 | 92.5 | OK | 12143 | 114.7 |   | OK | -3.7 | 22.2 | Yes | Less than is left | Due point: done in its window, so the next is 11,893.0 + 250, not 11,896.7 + 250 (AAIP 3.3). Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, C4, K7 |
| N417VL | BRK-WHL | LDG | 15323 | 208 | OK | 15334 | 216 |   | OK | 11 | 8 | Yes | Less than is left | Due point: done in its window, so the next is 15,034 + 300, not 15,023 + 300 (AAIP 3.3). Landings: total is 3 low (Friday's 4 left out, duplicate leg +1). | C3, C4, K7 |
| N417VL | BATT | DAYS | 2026-05-14 | 6 | DUE SOON | 2026-05-02 | -6 |   | IN TOL | -12 | -12 | NO | More than is left | Due point: OAC-20 carries the schedule (2 May 2026). Duesheet restarts it from the date done (AAIP 3.3). | C4 |
| N417VL | CARGO-NET | DAYS | 2026-08-17 | 101 | OK | 2026-08-08 | 92 |   | OK | -9 | -9 | Yes | More than is left | Due point: done in its window, so the next is 9 Feb 2026 + 180, not 18 Feb 2026 + 180 (AAIP 3.3). | C4 |
| N417VL | CORR | DAYS | 2026-10-12 | 157 | OK | 2026-10-07 | 152 |   | OK | -5 | -5 | Yes | More than is left | Due point: OAC-20 carries the schedule (7 Oct 2026). Duesheet restarts it from the date done (AAIP 3.3). | C4 |
| N417VL | FIRE-EXT | DAYS | 2026-07-15 | 68 | OK | 2026-07-15 | 68 |   | OK | 0 | 0 | Yes | Same | Agrees. |   |
| N417VL | ALT-STATIC | DAYS | 2026-04-22 | -16 | OVERDUE | 2026-05-31 | 23 |   | DUE SOON | 39 | 39 | NO | Less than is left | Months: 24 calendar months run to 31 May 2026. Duesheet uses 24 x 30 days. | C8 |
| N417VL | XPDR | DAYS | 2026-04-22 | -16 | OVERDUE | 2026-05-31 | 23 |   | DUE SOON | 39 | 39 | NO | Less than is left | Months: 24 calendar months run to 31 May 2026. Duesheet uses 24 x 30 days. | C8 |
| N417VL | ELT | DAYS | 2026-06-13 | 36 | OK | 2026-06-30 | 53 |   | OK | 17 | 17 | Yes | Less than is left | Months: 12 calendar months run to 30 Jun 2026. Duesheet uses 12 x 30 days. | C8 |
| N417VL | AD 2024-22-07 | HRS | 12033.7 | -20.5 | OVERDUE | 12033.7 | 5.4 |   | DUE SOON | 0 | 25.9 | NO | Less than is left | Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, K7 |
| N417VL | AD 2025-03-11 | LDG | 15282 | 167 | OK | 15282 | 164 |   | OK | 0 | -3 | Yes | More than is left | Landings: total is 3 low (Friday's 4 left out, duplicate leg +1). | C3, K7 |
| N417VL | AD 2023-16-04 | DAYS | 2026-08-14 | 98 | OK | 2026-08-14 | 98 |   | OK | 0 | 0 | Yes | Same | Agrees. |   |
| N417VL | ENG-OH | HRS | 12587.8 | 533.6 | OK | 12587.8 | 559.5 |   | OK | 0 | 25.9 | Yes | Less than is left | Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, K7 |
| N417VL | ENG-HSI | HRS | 12587.8 | 533.6 | OK | 12587.8 | 559.5 |   | OK | 0 | 25.9 | Yes | Less than is left | Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, K7 |
| N417VL | PROP-OH | HRS | 14211.6 | 2157.4 | OK | 14211.6 | 2183.3 | 1133 | OK | 0 | 25.9 | Yes | Less than is left | Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). Second limit: Duesheet never works the 72 month limit (14 Jun 2029). | C1, C3, C5, K7 |
| N417VL | SG-OH | HRS | 12921 | 866.8 | OK | 12921 | 892.7 |   | OK | 0 | 25.9 | Yes | Less than is left | Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, K7 |
| N417VL | FCU-OH | HRS | 13487.8 | 1433.6 | OK | 13487.8 | 1459.5 |   | OK | 0 | 25.9 | Yes | Less than is left | Hours: aircraft total is 25.9 high (hour meter +27.6, duplicate leg +1.1, Friday left out -2.8). | C1, C3, K7 |
| N417VL | TRIM-OH | HRS |   |   | Missing | 12921 | 892.7 | 1003 | OK |   |   | NO | Nothing | Not on the list. TA-466 went on 18 Feb 2026 (tag 34-265) and no COMPONENTS row was added for it. | C11, K1 |
| N417VL | CT-DISC | CYC | 5000 | -31 | OVERDUE | 5000 | 16.6 |   | DUE SOON | 0 | 47.6 | NO | Less than is left | Cycles: Duesheet adds 210, one per log row before Friday. AAIP 5.3 gives 162.4: 141 flight starts + 7 ground runs + 72 / 5. | C3, C9, K7 |
| N417VL | PT-DISC | CYC | 8000 | 2969 | OK | 8000 | 3023.8 |   | OK | 0 | 54.8 | Yes | Less than is left | Cycles: Duesheet adds 210, one per log row before Friday. AAIP 5.3 gives 155.2: 141 flight starts + 7 ground runs + 72 / 10. | C3, C9, K7 |
| N417VL | IMP | CYC | 10000 | 1576 | OK | 10000 | 1630.8 |   | OK | 0 | 54.8 | Yes | Less than is left | Cycles: Duesheet adds 210, one per log row before Friday. AAIP 5.3 gives 155.2: 141 flight starts + 7 ground runs + 72 / 10. | C3, C9, K7 |
| N628VL | CHK-A | HRS | 9631.1 | 33.5 | OK | 9624.8 | 33.4 |   | OK | -6.3 | -0.1 | Yes | More than is left | Due point: done in its window, so the next is 9,524.8 + 100, not 9,531.1 + 100 (AAIP 3.3). Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3, C4 |
| N628VL | CHK-B | HRS | 9731.1 | 133.5 | OK | 9724.8 | 133.4 |   | OK | -6.3 | -0.1 | Yes | More than is left | Due point: done in its window, so the next is 9,524.8 + 200, not 9,531.1 + 200 (AAIP 3.3). Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3, C4 |
| N628VL | CHK-C | HRS | 9729.3 | 131.7 | OK | 9724.9 | 133.5 |   | OK | -4.4 | 1.8 | Yes | Less than is left | Due point: OAC-20 carries the schedule (9,724.9). Duesheet restarts it from the date done (AAIP 3.3). Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3, C4 |
| N628VL | CHK-D | HRS | 10142.6 | 545 | OK | 10140.4 | 549 | 185 | OK | -2.2 | 4 | Yes | Less than is left | Due point: OAC-20 carries the schedule (10,140.4). Duesheet restarts it from the date done (AAIP 3.3). Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). Second limit: Duesheet never works the 365 day limit (9 Nov 2026). | C1, C3, C4, C5 |
| N628VL | FUEL-NOZ | HRS | 9874.3 | 276.7 | OK | 9868.2 | 276.8 |   | OK | -6.1 | 0.1 | Yes | Less than is left | Due point: done in its window, so the next is 9,468.2 + 400, not 9,474.3 + 400 (AAIP 3.3). Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3, C4 |
| N628VL | OIL-FLT | HRS | 9661.1 | 63.5 | OK | 9662.6 | 71.2 |   | OK | 1.5 | 7.7 | Yes | Less than is left | Due point: OAC-20 carries the schedule (9,662.6). Duesheet restarts it from the date done (AAIP 3.3). Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3, C4 |
| N628VL | BRK-WHL | LDG | 11619 | 141 | OK | 11605 | 99 |   | OK | -14 | -42 | Yes | More than is left | Due point: done in its window, so the next is 11,305 + 300, not 11,319 + 300 (AAIP 3.3). Landings: total is 28 low (24 training landings and Friday's 4 not counted). | C2, C3, C4 |
| N628VL | BATT | DAYS | 2026-09-07 | 122 | OK | 2026-08-25 | 109 |   | OK | -13 | -13 | Yes | More than is left | Due point: done in its window, so the next is 26 Feb 2026 + 180, not 11 Mar 2026 + 180 (AAIP 3.3). | C4 |
| N628VL | CARGO-NET | DAYS | 2026-06-22 | 45 | OK | 2026-06-11 | 34 |   | DUE SOON | -11 | -11 | NO | More than is left | Due point: OAC-20 carries the schedule (11 Jun 2026). Duesheet restarts it from the date done (AAIP 3.3). Margin: DUE SOON at 45 days, not 30. | C4, C13 |
| N628VL | CORR | DAYS | 2027-01-15 | 252 | OK | 2027-01-22 | 259 |   | OK | 7 | 7 | Yes | Less than is left | Due point: done in its window, so the next is 22 Jan 2026 + 365, not 15 Jan 2026 + 365 (AAIP 3.3). | C4 |
| N628VL | FIRE-EXT | DAYS | 2026-07-15 | 68 | OK | 2026-07-15 | 68 |   | OK | 0 | 0 | Yes | Same | Agrees. |   |
| N628VL | ALT-STATIC | DAYS | 2027-02-01 | 269 | OK | 2027-02-28 | 296 |   | OK | 27 | 27 | Yes | Less than is left | Months: 24 calendar months run to 28 Feb 2027. Duesheet uses 24 x 30 days. | C8 |
| N628VL | XPDR | DAYS | 2027-02-01 | 269 | OK | 2027-02-28 | 296 |   | OK | 27 | 27 | Yes | Less than is left | Months: 24 calendar months run to 28 Feb 2027. Duesheet uses 24 x 30 days. | C8 |
| N628VL | ELT | DAYS | 2027-02-07 | 275 | OK | 2027-02-28 | 296 |   | OK | 21 | 21 | Yes | Less than is left | Months: 12 calendar months run to 28 Feb 2027. Duesheet uses 12 x 30 days. | C8 |
| N628VL | AD 2024-22-07 | HRS | 9631.1 | 33.5 | OK | 9631.1 | 39.7 |   | OK | 0 | 6.2 | Yes | Less than is left | Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3 |
| N628VL | AD 2025-03-11 | LDG | 11515 | 37 | OK | 11515 | 9 |   | DUE SOON | 0 | -28 | NO | More than is left | Landings: total is 28 low (24 training landings and Friday's 4 not counted). | C2, C3 |
| N628VL | AD 2023-16-04 | DAYS | 2026-05-02 | -6 | IN TOL |   |   |   | Not applicable |   |   | NO | A line that does not apply | Should not be on the list. Lock kit fitted 11 Mar 2026, paragraph (i) ends the inspections. The closing entry on Form OAC-21 was never keyed. The IN TOL is also wrong in kind: an AD has no window. | C6, C12, K6 |
| N628VL | AD 2025-19-03 | HRS | 9483.8 | -113.8 | OVERDUE |   |   |   | Not applicable |   |   | NO | A line that does not apply | Should not be on 628. Hub HB3655 left 628 on 14 January and is now on 733. The note in the table says to ignore this line. It should have been followed to 733. | C10, K5 |
| N628VL | ENG-OH | HRS | 9829.8 | 232.2 | OK | 9829.8 | 238.4 |   | OK | 0 | 6.2 | Yes | Less than is left | Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3 |
| N628VL | ENG-HSI | HRS | 9826.3 | 228.7 | OK | 9826.3 | 234.9 |   | OK | 0 | 6.2 | Yes | Less than is left | Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3 |
| N628VL | PROP-OH | HRS | 13428.4 | 3830.8 | OK | 13428.4 | 3837 | 2051 | OK | 0 | 6.2 | Yes | Less than is left | Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). Second limit: Duesheet never works the 72 month limit (19 Dec 2031). | C1, C3, C5 |
| N628VL | SG-OH | HRS | 9979.8 | 382.2 | OK | 9979.8 | 388.4 |   | OK | 0 | 6.2 | Yes | Less than is left | Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3 |
| N628VL | FCU-OH | HRS | 12526.3 | 2928.7 | OK | 12526.3 | 2934.9 |   | OK | 0 | 6.2 | Yes | Less than is left | Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). | C1, C3 |
| N628VL | TRIM-OH | HRS | 10011 | 413.4 | OK | 10011 | 419.6 | 32 | DUE SOON | 0 | 6.2 | NO | Misses the limit that governs | Hours: aircraft total is 6.2 high (hour meter +8.9, Friday left out -2.7). Second limit: Duesheet never works the 36 month limit, and it comes due 9 Jun 2026. Margin: DUE SOON at 45 days, not 30. | C1, C3, C5, C13 |
| N628VL | CT-DISC | CYC | 5000 | 1143 | OK | 5000 | 1162 |   | OK | 0 | 19 | Yes | Less than is left | Cycles: Duesheet adds 240, one per log row before Friday. AAIP 5.3 gives 221.0: 203 flight starts + 5 ground runs + 65 / 5. | C3, C9 |
| N628VL | PT-DISC | CYC | 8000 | 1668 | OK | 8000 | 1693.5 |   | OK | 0 | 25.5 | Yes | Less than is left | Cycles: Duesheet adds 240, one per log row before Friday. AAIP 5.3 gives 214.5: 203 flight starts + 5 ground runs + 65 / 10. | C3, C9 |
| N628VL | IMP | CYC | 10000 | 3668 | OK | 10000 | 3693.5 |   | OK | 0 | 25.5 | Yes | Less than is left | Cycles: Duesheet adds 240, one per log row before Friday. AAIP 5.3 gives 214.5: 203 flight starts + 5 ground runs + 65 / 10. | C3, C9 |
| N733VL | CHK-A | HRS | 10495.2 | 7.4 | DUE SOON | 10495.2 | 29.5 |   | OK | 0 | 22.1 | NO | Less than is left | Hours: aircraft total is 22.1 high (hour meter +25.9, Friday left out -2.9, test flight missing -0.8). | C1, C3, K7 |
| N733VL | CHK-B | HRS | 10516.8 | 29 | OK | 10509.4 | 43.7 |   | OK | -7.4 | 14.7 | Yes | Less than is left | Due point: done in its window, so the next is 10,309.4 + 200, not 10,316.8 + 200 (AAIP 3.3). Hours: aircraft total is 22.1 high (hour meter +25.9, Friday left out -2.9, test flight missing -0.8). | C1, C3, C4, K7 |
| N733VL | CHK-C | HRS | 10667.6 | 179.8 | OK | 10670.7 | 205 |   | OK | 3.1 | 25.2 | Yes | Less than is left | Due point: OAC-20 carries the schedule (10,670.7). Duesheet restarts it from the date done (AAIP 3.3). Hours: aircraft total is 22.1 high (hour meter +25.9, Friday left out -2.9, test flight missing -0.8). | C1, C3, C4, K7 |
| N733VL | CHK-D | HRS | 10789.3 | 301.5 | OK | 10793.1 | 327.4 | 12 | DUE SOON | 3.8 | 25.9 | NO | Misses the limit that governs | Due point: OAC-20 carries the schedule (10,793.1). Duesheet restarts it from the date done (AAIP 3.3). Hours: aircraft total is 22.1 high (hour meter +25.9, Friday left out -2.9, test flight missing -0.8). Second limit: Duesheet never works the 365 day limit, and it comes due 20 May 2026. | C1, C3, C4, C5, K7 |

… (49 more rows in the original file)

**Sheet: Aircraft totals**

| Aircraft totals at close of business, 8 May 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue figures are typed from a source record. Everything else is calculated. |   |   |   |   |   |
| As-of date | 2026-05-08 |   |   |   |   |
|   | N417VL | N628VL | N733VL | N951VL | Source or note |
| Total time, 31 Dec 2025 | 11862.4 | 9417.8 | 10288.1 | 13054.7 | Form OAC-20 |
| Flight minutes since | 9956 | 10418 | 10654 | 9549 | Off to on, each counted flight |
| Total time, 8 May 2026 | 12028.3 | 9591.4 | 10465.7 | 13213.9 | Time in service, AAIP 3.1. One decimal, as the airframe logbook carries it |
| Landings, 31 Dec 2025 | 14905 | 11238 | 12411 | 16352 | Form OAC-20 |
| Landings since | 213 | 268 | 213 | 220 | Landings column of the log |
| Landings, 8 May 2026 | 15118 | 11506 | 12624 | 16572 |   |
| Flying days since 1 January | 70 | 74 | 69 | 70 | Days with at least one flight |
| Hours per flying day | 2.37 | 2.3459 | 2.5739 | 2.2743 | Used only to estimate when an item runs out |
| Landings per flying day | 3.0429 | 3.6216 | 3.087 | 3.1429 |   |
| Why the Duesheet totals differ |   |   |   |   |   |
| Hours | N417VL | N628VL | N733VL | N951VL | What it is |
| Duesheet total time, 8 May | 12054.2 | 9597.6 | 10487.8 | 13212 | Printed when the script is run for 2026-05-08. Re-run here; its 102 lines match the Friday list exactly |
| Difference from true total time | 25.9 | 6.2 | 22.1 | -1.9 | Plus means Duesheet reads high |
| Hour meter runs outside flight | 27.55 | 8.9 | 25.8667 | -0.0333 | Meter hours less off-to-on hours, flights through Thursday. Oil pressure meters (417, 733) run whenever the engine turns. The airspeed meter (628) adds about two minutes a flight. The squat switch meter (951) matches flight time |
| Duplicate leg VL21184 | 1.1 | 0 | 0 | 0 | 17 April, KLCK to KFWA, in the export twice |
| Friday's flights left out | -2.7833 | -2.7333 | -2.9333 | -1.8167 | The script reads flights before the run date, not through it |
| Test flight not in the log | 0 | 0 | -0.8 | 0 | 24 March, 48 minutes |
| Rounding | 0 | 0 | 0 | -0.1 | No unexplained difference |
| Landings | N417VL | N628VL | N733VL | N951VL | What it is |
| Duesheet landings, 8 May | 15115 | 11478 | 12619 | 16569 | Printed when the script is run |
| Difference from true landings | -3 | -28 | -5 | -3 | Minus means Duesheet reads low |
| Training landings not counted | 0 | -24 | 0 | 0 | The script counts rows, not the landings column. Five training flights on 628 |
| Duplicate leg VL21184 | 1 | 0 | 0 | 0 |   |
| Friday's flights left out | -4 | -4 | -4 | -3 |   |
| Test flight not in the log | 0 | 0 | -1 | 0 |   |
| Left unexplained | 0 | 0 | 0 | 0 | Should be 0 |
| Proof against the logbook: every 2026 sign-off that records total time |   |   |   |   |   |
| Off-to-on hours and the landings column, added through the end of the day, against the total time and landings written at sign-off. |   |   |   |   |   |
| Work order or tag | Date | Aircraft | Recorded total time | Calculated | Recorded landings, calculated landings, and note |
| WO-26012 | 2026-01-28 | N417VL | 11896.7 | 11896.7 | Landings 14,950 recorded, 14,950 calculated |
| Tags 34-264, 34-265 | 2026-02-18 | N417VL | 11921 | 11921 | Landings not on the tag |
| WO-26034 | 2026-02-18 | N417VL | 11921 | 11921 | Landings 14,978 recorded, 14,978 calculated |
| WO-26037 | 2026-02-25 | N417VL | 11933.7 | 11933.7 | Landings 14,996 recorded, 14,996 calculated |
| WO-26060 | 2026-03-13 | N417VL | 11953.9 | 11953.9 | Landings 15,023 recorded, 15,023 calculated |
| WO-26003 | 2026-01-07 | N628VL | 9424.6 | 9424.6 | Landings 11,248 recorded, 11,248 calculated |
| Tag 34-261 | 2026-01-15 | N628VL | 9428.4 | 9428.4 | Landings not on the tag |
| WO-26008 | 2026-01-15 | N628VL | 9428.4 | 9428.4 | Landings 11,253 recorded, 11,253 calculated |
| WO-26019 | 2026-02-12 | N628VL | 9466.7 | 9466.7 | Landings 11,319 recorded, 11,319 calculated |
| WO-26035 | 2026-02-18 | N628VL | 9474.3 | 9474.3 | Landings 11,329 recorded, 11,329 calculated |
| WO-26047 | 2026-03-11 | N628VL | 9503.2 | 9503.2 | Landings 11,368 recorded, 11,368 calculated |
| WO-26073 | 2026-03-30 | N628VL | 9531.1 | 9531.2 | Landings 11,411 recorded, 11,411 calculated |
| WO-26013 | 2026-01-29 | N733VL | 10316.8 | 10316.8 | Landings 12,445 recorded, 12,445 calculated |
| Tag 34-268 | 2026-03-24 | N733VL | 10389 | 10389.8 | Landings not on the tag. Tag written before the 0.8 hour test flight that day |
| WO-26062 | 2026-03-24 | N733VL | 10389.8 | 10389.8 | Landings 12,535 recorded, 12,535 calculated |
| WO-26066 | 2026-03-26 | N733VL | 10395.2 | 10395.2 | Landings 12,540 recorded, 12,540 calculated |
| WO-26087 | 2026-04-13 | N733VL | 10418 | 10418 | Landings 12,565 recorded, 12,565 calculated |
| WO-26091 | 2026-04-16 | N733VL | 10426 | 10426 | Landings 12,576 recorded, 12,576 calculated |
| WO-26025 | 2026-02-13 | N951VL | 13109.4 | 13109.4 | Landings 16,429 recorded, 16,429 calculated |
| WO-26051 | 2026-03-12 | N951VL | 13130.5 | 13130.5 | Landings 16,458 recorded, 16,458 calculated |
| WO-26084 | 2026-03-31 | N951VL | 13161.4 | 13161.4 | Landings 16,501 recorded, 16,501 calculated |

**Sheet: Due points**

| Work done since 1 January, judged against its window (AAIP 3.2 and 3.3) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Opening due points come from Form OAC-20. Done inside the window: schedule kept. Done before it opens: new schedule from the date done. |   |   |   |   |   |   |   |   |   |   |
| Aircraft | Code | Interval | Work order | Date done | Was due | Done at | Early (-) or late (+) | Window | Result | Next due |
| N417VL | CHK-A | 100 | WO-26037 | 2026-02-25 | 11940.2 | 11933.7 | -6.5 | 10 | In the window: schedule kept | 12040.2 |
| N417VL | CHK-B | 200 | WO-26037 | 2026-02-25 | 11940.2 | 11933.7 | -6.5 | 10 | In the window: schedule kept | 12140.2 |
| N417VL | OIL-FLT | 250 | WO-26012 | 2026-01-28 | 11893 | 11896.7 | 3.7 | 10 | In the window: schedule kept | 12143 |
| N417VL | BRK-WHL | 300 | WO-26060 | 2026-03-13 | 15034 | 15023 | -11 | 25 | In the window: schedule kept | 15334 |
| N417VL | CARGO-NET | 180 | WO-26034 | 2026-02-18 | 2026-02-09 | 2026-02-18 | 9 | 15 | In the window: schedule kept | 2026-08-08 |
| N628VL | CHK-A | 100 | WO-26003 | 2026-01-07 | 9424.8 | 9424.6 | -0.2 | 10 | In the window: schedule kept | 9524.8 |
| N628VL | CHK-A | 100 | WO-26073 | 2026-03-30 | 9524.8 | 9531.1 | 6.3 | 10 | In the window: schedule kept | 9624.8 |
| N628VL | CHK-B | 200 | WO-26073 | 2026-03-30 | 9524.8 | 9531.1 | 6.3 | 10 | In the window: schedule kept | 9724.8 |
| N628VL | FUEL-NOZ | 400 | WO-26035 | 2026-02-18 | 9468.2 | 9474.3 | 6.1 | 10 | In the window: schedule kept | 9868.2 |
| N628VL | BRK-WHL | 300 | WO-26019 | 2026-02-12 | 11305 | 11319 | 14 | 25 | In the window: schedule kept | 11605 |
| N628VL | BATT | 180 | WO-26047 | 2026-03-11 | 2026-02-26 | 2026-03-11 | 13 | 15 | In the window: schedule kept | 2026-08-25 |
| N628VL | CORR | 365 | WO-26008 | 2026-01-15 | 2026-01-22 | 2026-01-15 | -7 | 15 | In the window: schedule kept | 2027-01-22 |
| N733VL | CHK-A | 100 | WO-26013 | 2026-01-29 | 10309.4 | 10316.8 | 7.4 | 10 | In the window: schedule kept | 10409.4 |
| N733VL | CHK-A | 100 | WO-26066 | 2026-03-26 | 10409.4 | 10395.2 | -14.2 | 10 | Before the window opened: new schedule from date done | 10495.2 |
| N733VL | CHK-B | 200 | WO-26013 | 2026-01-29 | 10309.4 | 10316.8 | 7.4 | 10 | In the window: schedule kept | 10509.4 |
| N733VL | OIL-FLT | 250 | WO-26091 | 2026-04-16 | 10417.9 | 10426 | 8.1 | 10 | In the window: schedule kept | 10667.9 |
| N733VL | BATT | 180 | WO-26062 | 2026-03-24 | 2026-03-30 | 2026-03-24 | -6 | 15 | In the window: schedule kept | 2026-09-26 |
| N951VL | CHK-A | 100 | WO-26025 | 2026-02-13 | 13117.6 | 13109.4 | -8.2 | 10 | In the window: schedule kept | 13217.6 |
| N951VL | CHK-B | 200 | WO-26025 | 2026-02-13 | 13117.6 | 13109.4 | -8.2 | 10 | In the window: schedule kept | 13317.6 |
| N951VL | FUEL-NOZ | 400 | WO-26084 | 2026-03-31 | 13165.7 | 13161.4 | -4.3 | 10 | In the window: schedule kept | 13565.7 |
| N951VL | CARGO-NET | 180 | WO-26051 | 2026-03-12 | 2026-04-02 | 2026-03-12 | -21 | 15 | Before the window opened: new schedule from date done | 2026-09-08 |
| Units: hours for checks, nozzles and oil filter, landings for brakes, days for the rest. No item in Tables 4-1 and 4-2 was done past its window this year. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Components and rotors**

| Component time and rotor cycles at 8 May 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Hours on a unit = hours when installed + aircraft hours since. A unit keeps its hours when it moves (AAIP 5.2). |   |   |   |   |   |   |   |   |   |   |
| Aircraft | Code | Serial | Installed or opening date | Aircraft total time then | Hours on unit then | Last overhaul | Limit, hours | Hours on unit now | Due at aircraft hours | Source |
| N417VL | ENG-OH | PCE-PC0417 | 2025-12-31 | 11862.4 | 2874.6 | 2017-09-12 | 3600 | 3040.5 | 12587.8 | Form OAC-20 |
| N417VL | ENG-HSI | PCE-PC0417 | 2025-12-31 | 11862.4 | 1074.6 |   | 1800 | 1240.5 | 12587.8 | Form OAC-20 |
| N417VL | PROP-OH | HB4127 | 2025-12-31 | 11862.4 | 1650.8 | 2023-06-14 | 4000 | 1816.7 | 14211.6 | Form OAC-20 |
| N417VL | SG-OH | SG-2207 | 2026-02-18 | 11921 | 0 | 2026-01-26 | 1000 | 107.3 | 12921 | 8130-3 GMA-26-0093, overhauled 26 Jan 2026. Tag 34-264 |
| N417VL | FCU-OH | A40772 | 2025-12-31 | 11862.4 | 2874.6 | 2017-09-12 | 4500 | 3040.5 | 13487.8 | Form OAC-20 |
| N417VL | TRIM-OH | TA-466 | 2026-02-18 | 11921 | 0 | 2026-02-04 | 1000 | 107.3 | 12921 | 8130-3 GMA-26-0101, overhauled 4 Feb 2026. Tag 34-265. Never keyed in Duesheet |
| N628VL | ENG-OH | PCE-PC0682 | 2025-12-31 | 9417.8 | 3188 | 2016-10-04 | 3600 | 3361.6 | 9829.8 | Form OAC-20 |
| N628VL | ENG-HSI | PCE-PC0682 | 2025-12-31 | 9417.8 | 1391.5 |   | 1800 | 1565.1 | 9826.3 | Form OAC-20 |
| N628VL | PROP-OH | HB4402 | 2026-01-15 | 9428.4 | 0 | 2025-12-19 | 4000 | 163 | 13428.4 | 8130-3 MVP-25-1187, overhauled 19 Dec 2025. Tag 34-261 |
| N628VL | SG-OH | SG-1641 | 2025-12-31 | 9417.8 | 438 | 2024-06-03 | 1000 | 611.6 | 9979.8 | Form OAC-20 |
| N628VL | FCU-OH | B11903 | 2025-12-31 | 9417.8 | 1391.5 | 2022-05-10 | 4500 | 1565.1 | 12526.3 | Form OAC-20 |
| N628VL | TRIM-OH | TA-517 | 2025-12-31 | 9417.8 | 406.8 | 2023-06-09 | 1000 | 580.4 | 10011 | Form OAC-20 |
| N733VL | ENG-OH | PCE-PC1133 | 2025-12-31 | 10288.1 | 1415.2 | 2021-03-30 | 3600 | 1592.8 | 12472.9 | Form OAC-20 |
| N733VL | ENG-HSI | PCE-PC1133 | 2025-12-31 | 10288.1 | 1415.2 |   | 1800 | 1592.8 | 10672.9 | Form OAC-20 |
| N733VL | PROP-OH | HB3655 | 2026-03-24 | 10389 | 3861.5 | 2021-08-19 | 4000 | 3938.2 | 10527.5 | 8130-3 MVP-26-0214 reads REPAIRED, so hours carry on: 3,850.9 at 31 Dec + 10.6 on 628 to removal at 9,428.4. Tag 34-268 |
| N733VL | SG-OH | SG-1902 | 2025-12-31 | 10288.1 | 776.2 | 2023-05-16 | 1000 | 953.8 | 10511.9 | Form OAC-20 |
| N733VL | FCU-OH | B20418 | 2025-12-31 | 10288.1 | 1415.2 | 2021-03-30 | 4500 | 1592.8 | 13372.9 | Form OAC-20 |
| N733VL | TRIM-OH | TA-561 | 2025-12-31 | 10288.1 | 221.1 | 2024-10-21 | 1000 | 398.7 | 11067 | Form OAC-20 |
| N951VL | ENG-OH | PCE-PC0259 | 2025-12-31 | 13054.7 | 1540.3 | 2020-11-17 | 3600 | 1699.5 | 15114.4 | Form OAC-20 |
| N951VL | ENG-HSI | PCE-PC0259 | 2025-12-31 | 13054.7 | 1540.3 |   | 1800 | 1699.5 | 13314.4 | Form OAC-20 |
| N951VL | PROP-OH | HB2986 | 2025-12-31 | 13054.7 | 2914.7 | 2020-04-22 | 4000 | 3073.9 | 14140 | Form OAC-20 |
| N951VL | SG-OH | SG-0977 | 2025-12-31 | 13054.7 | 699.1 | 2023-07-27 | 1000 | 858.3 | 13355.6 | Form OAC-20 |
| N951VL | FCU-OH | A39265 | 2025-12-31 | 13054.7 | 1540.3 | 2020-11-17 | 4500 | 1699.5 | 16014.4 | Form OAC-20 |
| N951VL | TRIM-OH | TA-402 | 2025-12-31 | 13054.7 | 552 | 2023-12-12 | 1000 | 711.2 | 13502.7 | Form OAC-20 |
| Hub AD 2025-19-03 follows the propeller |   |   |   |   |   |   |   |   |   |   |
| Hub HB3655 inspected on 628 at aircraft hours |   |   |   |   | 9333.8 | Form OAC-21, 30 Oct 2025 |   |   |   |   |
| Removed from 628 at |   |   |   |   | 9428.4 | Tag 34-261 |   |   |   |   |
| Hours since inspection at removal |   |   |   |   | 94.6 |   |   |   |   |   |
| Installed on 733 at |   |   |   |   | 10389 | Tag 34-268. Release MVP-26-0214: "No ADs accomplished this visit" |   |   |   |   |
| Limit reached at 733 aircraft hours |   |   |   |   | 10444.4 | 150 hours from the inspection. Passed on the first leg of 28 April (VL21049) |   |   |   |   |
| Hours past the limit at 8 May |   |   |   |   | 21.3 |   |   |   |   |   |
| Rotor cycles since 31 December (AAIP 5.3) |   |   |   |   |   |   |   |   |   |   |
| Aircraft | Code | Serial | Cycles, 31 Dec | Flights begun with a start | Ground run starts | Landings since | Cycle factor | Cycles since | Cycles now | Arithmetic |
| N417VL | CT-DISC | CT-77A31 | 4821 | 141 | 7 | 213 | 5 | 162.4 | 4983.4 | 141 + 7 + (213 - 141) / 5 |
| N417VL | PT-DISC | PT-20318 | 4821 | 141 | 7 | 213 | 10 | 155.2 | 4976.2 | 141 + 7 + (213 - 141) / 10 |
| N417VL | IMP | IM-6604 | 8214 | 141 | 7 | 213 | 10 | 155.2 | 8369.2 | 141 + 7 + (213 - 141) / 10 |
| N628VL | CT-DISC | CT-68C12 | 3617 | 203 | 5 | 268 | 5 | 221 | 3838 | 203 + 5 + (268 - 203) / 5 |
| N628VL | PT-DISC | PT-18840 | 6092 | 203 | 5 | 268 | 10 | 214.5 | 6306.5 | 203 + 5 + (268 - 203) / 10 |
| N628VL | IMP | IM-5917 | 6092 | 203 | 5 | 268 | 10 | 214.5 | 6306.5 | 203 + 5 + (268 - 203) / 10 |
| N733VL | CT-DISC | CT-91B04 | 2240 | 173 | 4 | 213 | 5 | 185 | 2425 | 173 + 4 + (213 - 173) / 5 |
| N733VL | PT-DISC | PT-24471 | 2240 | 173 | 4 | 213 | 10 | 181 | 2421 | 173 + 4 + (213 - 173) / 10 |
| N733VL | IMP | IM-7120 | 2240 | 173 | 4 | 213 | 10 | 181 | 2421 | 173 + 4 + (213 - 173) / 10 |
| N951VL | CT-DISC | CT-55K90 | 4488 | 171 | 4 | 220 | 5 | 184.8 | 4672.8 | 171 + 4 + (220 - 171) / 5 |
| N951VL | PT-DISC | PT-19926 | 4488 | 171 | 4 | 220 | 10 | 179.9 | 4667.9 | 171 + 4 + (220 - 171) / 10 |
| N951VL | IMP | IM-5233 | 7301 | 171 | 4 | 220 | 10 | 179.9 | 7480.9 | 171 + 4 + (220 - 171) / 10 |
| Ground runs keyed in GROUND\_RUNS (the script never reads them) |   |   |   |   |   |   |   |   |   |   |
| Date | Aircraft | Starts | Reason |   |   |   |   |   |   |   |
| 2026-01-12 | N417VL | 1 | Leak check after fuel control rigging |   |   |   |   |   |   |   |
| 2026-01-15 | N628VL | 1 | Propeller replacement, governor rig |   |   |   |   |   |   |   |
| 2026-01-15 | N628VL | 1 | Track and balance |   |   |   |   |   |   |   |
| 2026-01-20 | N733VL | 1 | Compressor wash, motor + dry run |   |   |   |   |   |   |   |
| 2026-01-27 | N417VL | 1 | Compressor wash, motor + dry run |   |   |   |   |   |   |   |
| 2026-01-29 | N951VL | 1 | Compressor wash, motor + dry run |   |   |   |   |   |   |   |
| 2026-02-18 | N417VL | 1 | S/G and trim actuator replacement, ops check |   |   |   |   |   |   |   |
| 2026-02-18 | N417VL | 1 | Second run, generator paralleling |   |   |   |   |   |   |   |
| 2026-02-24 | N628VL | 1 | Compressor wash, motor + dry run |   |   |   |   |   |   |   |
| 2026-02-26 | N733VL | 1 | Fuel nozzle swap, leak check |   |   |   |   |   |   |   |

… (11 more rows in the original file)

**Sheet: Records check**

| How the tables and log compare with the source records |   |   |
|---|---|---|
| Compared | Result | Detail |
| AIRCRAFT opening balances with Form OAC-20 | 4 of 4 agree | Total time, landings and meter readings. |
| COMPLIANCE opening rows with Form OAC-20 | 68 of 69 agree | N733VL ELT has no date. OAC-20 shows 22 May 2025. |
| COMPLIANCE AD rows since 1 January with Form OAC-21 | 8 of 8 agree | One entry on the form is not in the table: WO-26047, 11 March, lock kit on N628VL, which closes AD 2023-16-04 for that aircraft. |
| COMPLIANCE other rows since 1 January | 24 rows, work orders not seen | The work orders and logbook pages are not in the folder. Every row that records total time and landings fits the flight log to 0.1 hour and to the landing (see Aircraft totals). Laura should check these rows against the logbooks before the new OAC-20 sheets are signed. |
| COMPONENTS with Form OAC-20, releases and tags | 3 errors | N951VL impeller cycles blank (7,301 on OAC-20). HB3655 on N733VL keyed at 0 hours with the repair date as its overhaul date. TA-466 on N417VL has no row. |
| TASK\_DEF intervals with AAIP Rev 7 and the AD forms | All agree | The intervals are right. The wrong entry is the parent on AD 2024-22-07 (see K8). |
| Due points printed on Form OAC-20 | All agree | Component due points recalculated from hours, limits and overhaul dates. |
| Flight log | 1 duplicate, 1 missing flight | VL21184 repeats VL20955 (17 April, N417VL). The 24 March test flight on N733VL was never sent to dispatch. With those two put right, meters, stations and dates run on without a break. |
| Friday list with the script | Identical | duesheet.py v0.9.3 run on the tables and log as received gives the same 102 lines. |
| AD applicability | As the forms say | All four serials fall inside AD 2024-22-07, 2025-03-11 and 2023-16-04. AD 2025-19-03 covers hubs HB3400 to HB3899: HB3655 is inside, HB4127, HB4402 and HB2986 are outside. |
| Flown past a limit, as the records read |   |   |
| For the Director of Maintenance (AAIP 3.3 and 3.6). If a sign-off exists that is not in the folder, the entry falls away. |   |   |
| Item | Past the limit by | Detail |
| N951VL, propeller HB2986, 72 months | 16 days at 8 May | Overhauled 22 April 2020, so due by 22 April 2026. 30 flights, 22.2 hours, from 23 April (VL21018) to 8 May (VL21149). |
| N951VL, AD 2024-22-07, 100 hours | 4.5 hours at 8 May | Last inspected at 13,109.4, so due by 13,209.4. Passed on the first leg of 5 May (VL21111). Seven flights. The Friday list says IN TOL. |
| N733VL, AD 2025-19-03 on hub HB3655, 150 hours | 21.3 hours at 8 May | Due by 10,444.4 aircraft hours. Passed on the first leg of 28 April (VL21049). 26 flights. |
| N628VL, AD 2024-22-07, 100 hours (closed) | 6.5 hours | Inspected 7 January at 9,424.6 and next at 9,531.1 on 30 March (WO-26073). Due by 9,524.6. Nine flights, 26 to 30 March (VL20812 to VL20838). The script run for 27 March, with the table rows of that date, gives IN TOL. |
| Questions the folder does not answer |   |   |
| Question | Who | Why it matters |
| Was the fuel nozzle item done on N733VL on 26 February? | Joshua, Laura | GROUND\_RUNS says "Fuel nozzle swap, leak check". AAIP 4-1 allows an exchange set, but there is no work order in COMPLIANCE. This workbook uses the last recorded sign-off (5 August 2025), which leaves 17.6 hours. If the swap was a full sign-off, key it and the next due point moves to about 10,760 … |
| Do the logbooks back every 2026 sign-off in COMPLIANCE? | Laura | Except for ADs, the table is the only record in the folder of work done since 1 January. |
| Were all ground runs on N628VL and N951VL written down? | Joshua | Their meters do not run on the ground, so a missed run would not show. Each is one rotor cycle. |
| Did N417VL fly while the list showed it OVERDUE? | Pamela, Lauren | AAIP 2.4 stops dispatch releasing an aircraft the status list shows past a limit. The five red lines were wrong, but nobody had a record saying so. Until Duesheet is the status list this is a habit to break and not a finding. |

**Sheet: Script changes**

| Script changes for version 1.0, for Cheyenne Esposito |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| All of these go in together as one release. Starting point: duesheet.py v0.9.3. Please leave the inputs read-only and keep the column names and order of the CSV. |   |   |   |   |   |   |
| C1 is the one-line change from the 7 May e-mail. Please do not load it ahead of the rest (see One-line change). C4 and C7 must also go in together. |   |   |   |   |   |   |
| New table columns are listed on Table changes (K8 to K11). Tests are on Tests. The list the finished script should print for 8 May is on Expected list. |   |   |   |   |   |   |
| No. | Change | Where in the script | What it does now | What it must do | Worked figure, 8 May | Tests |
| C1 | Hours from off and on times | totals() | Adds hobbs\_in minus hobbs\_out. | For each leg, minutes = (on\_z minus off\_z) modulo 1440. Both are Zulu clock times written hhmm, so split hours and minutes first. Pad to four digits in case Excel has dropped leading zeros. Add the whole minutes for the aircraft, then turn the sum into hours to one decimal, halves up, and add … | VL20276, 2310 to 0013: 63 minutes. 98 legs cross 0000Z. N951VL: 9,549 minutes = 159.2 hours, + 13,054.7 = 13,213.9. Rounding each leg first would add up to 2.4 hours. | T1, T2 |
| C2 | Landings from the landings column | totals() | Counts rows: len(legs). | Add the landings column. | N628VL: 244 rows, 268 landings. 11,238 + 268 = 11,506. | T1, T2 |
| C3 | Include the run date | load() | Keeps legs with log\_date &lt; asof. | Keep legs with log\_date &lt;= asof. Do the same with ground runs (C9). | N417VL flew four legs on Friday: 2.8 hours, 4 landings. | T3 |
| C4 | Keep the schedule (AAIP 3.3) | task\_line(), type INSP only | Next due = last comp\_tt, comp\_ldg or comp\_date, plus the interval. | Start with the opening due point on the CONV row (new columns sched\_hrs, sched\_ldg, sched\_date, K9). Take later rows in date order. For each, compare what was done with the due point:<br>- earlier than due minus window: next due = done + interval<br>- otherwise: next due = due + interval<br>- later … | N417VL CHK-A: due 11,940.2, done 11,933.7, next 12,040.2.<br>N733VL CHK-A: due 10,409.4, done 10,395.2 (14.2 early), next 10,495.2. | T1, T4, T5 |
| C5 | Work both limits | task\_line() and comp\_line() | The if / elif chain stops at the first interval it finds, so CHK-D, PROP-OH and TRIM-OH never show a date. | Print one line for each limit the item has: same task\_code, HRS line first, DAYS line second. Two-limit items are CHK-D (int\_hrs, int\_days), PROP-OH and TRIM-OH (int\_hrs, int\_months). The status on each line is for that limit. last\_value stays blank on a DAYS line, as now. | N951VL PROP-OH: HRS line 926.1 left, OK. DAYS line due 2026-04-22, -16, OVERDUE. | T1, T5 |
| C6 | Window only where the AAIP gives one | status() | Gives every line a window. | Window applies to type INSP only: hours, the smaller of 10% and 10. Landings, the smaller of 10% and 25. Days, 15. For REG, AD, OH and LLP the window is zero: anything below 0 is OVERDUE. | N951VL AD 2024-22-07: -4.5, OVERDUE, not IN TOL. | T1 |
| C7 | Each AD on its own record | task\_line() | An AD with a parent takes the parent check's due point. | Ignore parent. For type AD, next due = last accomplishment of that AD + interval. No schedule rule. | N951VL: AD due 13,209.4, Check A due 13,217.6. With C4 in and C7 out, the AD would wrongly show 3.7 hours left. | T1, T4 |
| C8 | Real months | add\_months() | 30 days a month. | Type REG: last day of the calendar month, int\_months later. Type OH: same day of the month, int\_months later, or the last day of that month if it has no such day. | ALT-STATIC N417VL: 2 May 2024 + 24 = 31 May 2026.<br>TRIM-OH TA-517: 9 June 2023 + 36 = 9 June 2026. | T1, T6 |
| C9 | Rotor cycles (AAIP 5.3) | load() and comp\_line(), int\_cyc | One cycle per log row. GROUND\_RUNS is never loaded. | Load GROUND\_RUNS. For legs with install\_date &lt; log\_date &lt;= asof: S = rows with eng\_start Y, L = sum of landings. G = sum of starts in GROUND\_RUNS for the same aircraft and dates. Used = used\_at\_install + S + G + (L - S) / cyc\_factor (new TASK\_DEF column, K8). Print one decimal. | CT-77A31: 4,821 + 141 + 7 + (213 - 141) / 5 = 4,983.4. 16.6 left. | T1, T7 |
| C10 | ADs that follow a unit | build() and task\_line() | Looks for AD 2025-19-03 by aircraft. | If TASK\_DEF.on\_unit is filled, take the open COMPONENTS row for that aircraft and that code. If its serial is outside ser\_from to ser\_to, print nothing. If inside, find the latest COMPLIANCE row for that AD with the same serial, whatever its tail. Left = unit\_hrs + int\_hrs - hours on the unit now, … | HB3655 on N733VL: 3,766.9 + 150 - 3,938.2 = -21.3. Due at 10,444.4. OVERDUE. | T1, T8 |
| C11 | Never drop a line | task\_line(), comp\_line(), build() | Returns None when a date or number is blank, or a row is missing, and the line vanishes. | Print the line with status NO DATA, the number columns blank, at the top of the list. Do this when: an aircraft has no COMPLIANCE row for an INSP, REG or AD item. Any row it needs is blank. An aircraft has no open COMPONENTS row for an OH or LLP item, or more than one. | N733VL ELT, N951VL IMP and N417VL TRIM-OH are all missing from the 8 May list. | T9 |
| C12 | Close an AD | task\_line() | No way to close one, so it stays on the list for ever. | If the latest COMPLIANCE row for that aircraft (or that serial) and AD has closes = Y, print nothing. | N628VL AD 2023-16-04, closed by WO-26047. | T1 |
| C13 | DUE SOON margins | SOON\_HRS, SOON\_LDG, SOON\_DAYS | 20 hours, 25 landings or cycles, 30 days. | 25 hours, 25 landings or cycles, 45 days. Subject to Pamela's agreement. Keep them as constants at the top. | N628VL TRIM-OH, 32 days left: DUE SOON. | T1 |
| C14 | Check the flight log | load() | Takes whatever it is given. | Print a warning, with aircraft, date and entry, when:<br>- two rows have the same tail, log\_date and off\_z. Count the first, skip the second.<br>- a leg starts where the last one did not end.<br>- hobbs\_out is below the last hobbs\_in, or more than 0.6 above it. Skip this if either reading is blank … | VL21184 repeats VL20955.<br>N733VL, 25 March: meter 1.1 ahead, which is the missing test flight. | T10, T11 |
| C15 | Find the right log | FLTLOG, main | File name is fixed in the script. If nobody edits it, last week's log is used without a word. | Use the flight\_log file whose name ends in the run date. If there is none, stop and say so. Allow a file name as a second argument. If the last log\_date is before the run date, print a warning. | flight\_log\_2026-01-01\_2026-05-08.csv for a run date of 2026-05-08. | T12 |
| C16 | Check keyed totals | new | Nothing. | For each COMPLIANCE row other than CONV, comp\_tt and comp\_ldg should lie between the aircraft totals at the end of the day before and the end of the day itself, give or take 0.1 hour. If not, print "CHECK KEYING" with the work order. | Catches an hour meter reading keyed as total time. | T13 |
| C17 | Say what was run | main | Prints totals and a line count. | Also print the version (1.0), the log file, its last date and every warning. Write the same text to duelist\_&lt;date&gt;\_checks.txt. | 116 lines, no warnings. | T1 |

**Sheet: One-line change**

| What the 7 May one-line change would do on its own |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The script was run with only C1 changed. Nothing else in the rules moves, so the lines below are the whole effect on status. |   |   |   |   |   |   |   |
| Aircraft | Item | Left, as run | Status, as run | Left, one-liner only | Status, one-liner only | True status | Comment |
| N417VL | CHK-A | -20.5 | OVERDUE | 7.3 | DUE SOON | DUE SOON | Right by luck. True figure 11.9. |
| N417VL | AD 2024-22-07 | -20.5 | OVERDUE | 7.3 | DUE SOON | DUE SOON | True figure 5.4. See below for what happens next. |
| N733VL | CHK-A | 7.4 | DUE SOON | 33.3 | OK | OK | True figure 29.5. |
| N733VL | FUEL-NOZ | -1.8 | IN TOL | 24.1 | OK | DUE SOON | True figure 17.6. |
| N733VL | AD 2024-22-07 | 7.4 | DUE SOON | 33.3 | OK | OK | True figure 29.5. |
| N417VL strut AD on the list of Friday 15 May, if 417 flies as usual and the AD is not yet done |   |   |   |   |   |   |   |
| Version |   | Hours left | Printed |   |   |   | Basis |
| Script as it is |   | -35.1 | OVERDUE |   |   |   | Four flying days, Monday to Thursday, plus Friday 8 May. The meter over-reads, so it goes red early. |
| One-liner only |   | -5 | IN TOL |   |   |   | Same flying. IN TOL means "may fly". An AD has no window. |
| True |   | -6.4 | OVERDUE |   |   |   | Five flying days at the average of 2.4 hours. |
| Why it cannot go in alone: |   |   |   |   |   |   |   |
| 1. Duesheet's totals run 22 to 26 hours high on 417 and 733. That margin covers up the window the script wrongly gives to ADs and overhaul limits (C6) and the missing Friday (C3). |   |   |   |   |   |   |   |
| 2. Take the margin away first, and an AD that has run out prints IN TOL for the next ten hours. On 417 that would happen this week. |   |   |   |   |   |   |   |
| 3. It changes nothing on 951, whose meter already matches flight time, and nothing on the hub, the propeller date, the axle AD landings or the rotor cycles. |   |   |   |   |   |   |   |
| 4. Written as a plain subtraction, it would also go wrong on the 98 legs that cross 0000Z. |   |   |   |   |   |   |   |

**Sheet: Table changes**

| Table and log changes, for Anita Guzman and Lauren Vargas |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Do K1 to K7 now. Version 0.9.3 reads them correctly, and the list goes from 102 lines to 104. Do K8 to K11 in the test folder when version 1.0 arrives, then in the live tables on release. |   |   |   |   |   |   |
| No. | Where | When and who | What is there now | Change to | Source | Tests |
| K1 | COMPONENTS | Now, Anita | N417VL TRIM-OH: TA-338 removed 2026-02-18, nothing after it. | Add a row: N417VL \| TRIM-OH \| 1260074-9 \| TA-466 \| install\_date 2026-02-18 \| tt\_at\_install 11921.0 \| used\_at\_install 0 \| oh\_date 2026-02-04 \| removed\_date blank | 8130-3 GMA-26-0101, OVERHAULED. Tag 34-265 | T1 |
| K2 | COMPONENTS | Now, Anita | N733VL PROP-OH HB3655: used\_at\_install 0, oh\_date 2026-03-18. | used\_at\_install 3861.5, oh\_date 2021-08-19. Check: 3,850.9 on 31 Dec + (9,428.4 - 9,417.8) flown on 628. | 8130-3 MVP-26-0214, REPAIRED. OAC-20. Tags 34-261, 34-268 | T1 |
| K3 | COMPLIANCE | Now, Anita | CONV row, N733VL ELT: comp\_date blank. | comp\_date 2025-05-22 | OAC-20, page 3 | T1 |
| K4 | COMPONENTS | Now, Anita | N951VL IMP IM-5233: used\_at\_install blank. | used\_at\_install 7301 | OAC-20, page 4 | T1 |
| K5 | COMPLIANCE | Now, Anita | CONV row, N628VL AD 2025-19-03, remark "ignore until we take this off the list". | Move it to the aircraft the hub is on: tail N733VL, comp\_tt 10294.4, comp\_ldg blank, remark "Hub HB3655, 94.6 h used before install". 10,294.4 is 10,389.0 at install less 94.6. Replace this with K10 when version 1.0 arrives. | OAC-21. Tags 34-261, 34-268 | T1, T8 |
| K6 | COMPLIANCE | Now, Anita | CONV row, N628VL AD 2023-16-04, 2025-05-02. Nothing for the lock kit. | Cut the row to a new sheet called CLOSED (the script ignores it) and add a line there: WO-26047, 2026-03-11, 9503.2, 11368, "Lock kit SK-208-214, para (i)". When version 1.0 arrives, put both rows back in COMPLIANCE with closes = Y on the WO-26047 row. | OAC-21, AD 2023-16-04 | T1 |
| K7 | Flight log | Now, Lauren | VL21184 repeats VL20955. The 24 March test flight on N733VL is missing. | Delete VL21184 in the dispatch system. Add the test flight: 2026-03-24, N733VL, S. Harris, KLCK to KLCK, off 1412, on 1500, eng\_start Y, landings 1, after the revenue flights of 20 March. Use the meter readings on Scott's sheet. If there are none, enter 0.0 in both. A blank stops version 0.9.3 with … | J. Moore e-mail, 25 March. Hour meter gap, 2,103.6 to 2,104.7 | T1, T10, T11 |
| K8 | TASK\_DEF | With version 1.0 | No cycle factor, no way to tie an AD to a unit. AD 2024-22-07 has parent CHK-A. | Add columns at the right:<br>- cyc\_factor: CT-DISC 5, PT-DISC 10, IMP 10<br>- on\_unit, ser\_from, ser\_to: on AD 2025-19-03 only, PROP-OH, HB3400, HB3899<br>Clear parent on AD 2024-22-07. | AAIP Table 5-2. OAC-21 | T1 |
| K9 | COMPLIANCE | With version 1.0 | No scheduled due point. Only the date done is held. | Add columns sched\_hrs, sched\_ldg, sched\_date. Fill them on the 44 CONV rows listed on Opening due points. Leave them blank on every other row. | OAC-20, next due columns | T1, T4 |
| K10 | COMPLIANCE | With version 1.0 | AD 2025-19-03 is held by aircraft. | Add columns serial and unit\_hrs. On the 2025-10-30 row: tail N628VL, comp\_tt 9333.8, comp\_ldg 11125, serial HB3655, unit\_hrs 3766.9. Check: 3,850.9 - (9,417.8 - 9,333.8). | OAC-20, OAC-21 | T1, T8 |
| K11 | COMPLIANCE | With version 1.0 | No way to close an AD. | Add column closes. Y on the WO-26047 row for N628VL AD 2023-16-04 (see K6). Blank elsewhere. | OAC-21 | T1 |

**Sheet: Opening due points**

| Opening due points for K9 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From the next due columns of Form OAC-20, 31 December 2025. Same order as the CONV rows in COMPLIANCE. |   |   |   |   |   |   |
| wo | tail | task\_code | comp\_date | sched\_hrs | sched\_ldg | sched\_date |
| CONV | N417VL | CHK-A | 2025-12-16 | 11940.2 |   |   |
| CONV | N417VL | CHK-B | 2025-10-04 | 11940.2 |   |   |
| CONV | N417VL | CHK-C | 2025-12-16 | 12240.3 |   |   |
| CONV | N417VL | CHK-D | 2025-09-25 | 12530.9 |   | 2026-09-22 |
| CONV | N417VL | FUEL-NOZ | 2025-10-08 | 12146.6 |   |   |
| CONV | N417VL | OIL-FLT | 2025-07-24 | 11893 |   |   |
| CONV | N417VL | BRK-WHL | 2025-09-28 |   | 15034 |   |
| CONV | N417VL | BATT | 2025-11-15 |   |   | 2026-05-02 |
| CONV | N417VL | CARGO-NET | 2025-08-15 |   |   | 2026-02-09 |
| CONV | N417VL | CORR | 2025-10-12 |   |   | 2026-10-07 |
| CONV | N417VL | FIRE-EXT | 2025-07-15 |   |   | 2026-07-15 |
| CONV | N628VL | CHK-A | 2025-10-28 | 9424.8 |   |   |
| CONV | N628VL | CHK-B | 2025-10-25 | 9524.8 |   |   |
| CONV | N628VL | CHK-C | 2025-10-27 | 9724.9 |   |   |
| CONV | N628VL | CHK-D | 2025-11-05 | 10140.4 |   | 2026-11-09 |
| CONV | N628VL | FUEL-NOZ | 2025-04-21 | 9468.2 |   |   |
| CONV | N628VL | OIL-FLT | 2025-12-26 | 9662.6 |   |   |
| CONV | N628VL | BRK-WHL | 2025-08-20 |   | 11305 |   |
| CONV | N628VL | BATT | 2025-08-30 |   |   | 2026-02-26 |
| CONV | N628VL | CARGO-NET | 2025-12-24 |   |   | 2026-06-11 |
| CONV | N628VL | CORR | 2025-01-19 |   |   | 2026-01-22 |
| CONV | N628VL | FIRE-EXT | 2025-07-15 |   |   | 2026-07-15 |
| CONV | N733VL | CHK-A | 2025-11-10 | 10309.4 |   |   |
| CONV | N733VL | CHK-B | 2025-08-21 | 10309.4 |   |   |
| CONV | N733VL | CHK-C | 2025-12-16 | 10670.7 |   |   |
| CONV | N733VL | CHK-D | 2025-05-26 | 10793.1 |   | 2026-05-20 |
| CONV | N733VL | FUEL-NOZ | 2025-08-05 | 10483.3 |   |   |
| CONV | N733VL | OIL-FLT | 2025-10-05 | 10417.9 |   |   |
| CONV | N733VL | BRK-WHL | 2025-12-22 |   | 12688 |   |
| CONV | N733VL | BATT | 2025-10-04 |   |   | 2026-03-30 |
| CONV | N733VL | CARGO-NET | 2025-11-24 |   |   | 2026-05-28 |
| CONV | N733VL | CORR | 2025-09-13 |   |   | 2026-08-30 |
| CONV | N733VL | FIRE-EXT | 2025-07-15 |   |   | 2026-07-15 |
| CONV | N951VL | CHK-A | 2025-12-03 | 13117.6 |   |   |
| CONV | N951VL | CHK-B | 2025-09-24 | 13117.6 |   |   |
| CONV | N951VL | CHK-C | 2025-12-06 | 13416.5 |   |   |
| CONV | N951VL | CHK-D | 2025-08-11 | 13657.5 |   | 2026-08-13 |
| CONV | N951VL | FUEL-NOZ | 2025-06-04 | 13165.7 |   |   |
| CONV | N951VL | OIL-FLT | 2025-11-25 | 13263.3 |   |   |
| CONV | N951VL | BRK-WHL | 2025-12-18 |   | 16634 |   |
| CONV | N951VL | BATT | 2025-12-17 |   |   | 2026-06-24 |
| CONV | N951VL | CARGO-NET | 2025-10-04 |   |   | 2026-04-02 |
| CONV | N951VL | CORR | 2025-12-03 |   |   | 2026-12-03 |
| CONV | N951VL | FIRE-EXT | 2025-07-15 |   |   | 2026-07-15 |

… (3 more sheets in the original file: Tests, Expected list, Flight log)

## Memo\_Pamela\_Stevens\_2026-05-11.docx

[Open the file](output/Memo_Pamela_Stevens_2026-05-11.docx) · Word document, 38 KB

**MEMO**

**To:** Pamela Stevens, Director of Maintenance  
**From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, for Wei Kennedy  
**Date:** Monday, May 11, 2026  
**Re:** Two aircraft to hold today, and Duesheet on June 1

**Please act on the table today. It cannot wait for Thursday.** Unless Laura has sign-offs I have not seen, two aircraft were past a limit at close of business on Friday, May 8, and a third has nine landings left.

| **951: hold**       | Propeller HB2986 passed its 72-month overhaul limit on April 22. Strut AD 2024-22-07 is 4.5 hours past. Duesheet says OK for the first and "in tolerance" for the second. Hold until the propeller is changed and the AD inspection is done.                                               |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **733: hold**       | Propeller HB3655 came from 628 with a hub AD (2025-19-03) that is now 21.3 hours past. Duesheet does not show it. The shop repaired this propeller but did not overhaul it, so it has 61.8 hours left to overhaul, not 3,901. Hold until the hub is inspected or the propeller is changed. |
| **628: 9 landings** | Axle AD 2025-03-11 runs out in about two flying days. Duesheet says 37 landings.                                                                                                                                                                                                           |
| **417: 5.4 hours**  | Strut AD runs out in about two flying days. Turbine disc: 16.6 cycles, about seven flying days. Battery check was due May 2 and its window closes May 17.                                                                                                                                  |

**Is the red on 417 real?**

No. None of its five red lines was past a limit on Friday. The altimeter and transponder tests are good through May 31. But the strut AD and Check A turn real within days, so nobody should work around the list any longer.

**What you can rely on**

The records under Duesheet are sound, apart from seven corrections Anita and Lauren can make now. Off and on times match logbook hours at every sign-off this year. The list itself is not sound. Its status was right on 84 of 104 items. Four items were missing, and 26 showed more left than there was, so "ahead is the safe side" does not hold.

**What you would be signing**

Rev A is true of Duesheet as it runs today: a planning list, with the hand steps that make up for its errors. You can sign that on June 1. Please do not make Duesheet the AAIP 2.2 status list or withdraw Form OAC-20 that day. The script will not be fixed until the week of June 22. Draft C would have had you approve 30-day months and a grace period on ADs, which the AAIP and the ADs do not allow.

**What has to happen, and when**

| Today                  | Hold 951 and 733. Give Lauren the limits on 628 and 417. Ask Joshua about HB2210, due back from overhaul about May 13: the hub AD does not cover it, and it may suit 951.                                                                      |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| By Fri, May 15         | Laura checks this year's sign-offs against the logbooks. Except for ADs, I had only Duesheet's own table for these. Form OAC-20 is written up again from my workbook, and you both sign it. It is the status list until Duesheet is released.  |
| Before Tue, June 9     | Decide how to report the limits flown past: 951's propeller and AD, 733's hub AD, and 628's strut AD in March (6.5 hours over, since inspected). Give the inspector Form OAC-20 as your current status, with Rev A if she asks about Duesheet. |
| Week of June 22        | Cheyenne delivers all the changes together. Anita runs the tests in the workbook.                                                                                                                                                              |
| July 6 at the earliest | After two Friday lists match Form OAC-20 (June 26, July 3), you sign the release and Rev B. Form OAC-20 is withdrawn.                                                                                                                          |

**Answer to Cheyenne, due Tuesday night**

**No, please do not load the one-line hours change by itself.** Scott is right about off and on times, and it is the first change on your list. But the script also gives ADs a 10-hour grace they do not have, and the high hour meter has been hiding that. With the one line alone, 417's strut AD goes from red to "due soon" now, and once it runs out this week it would print "in tolerance, may fly" for ten more hours. Please do all 17 changes as one batch the week of June 22. They are in the workbook, with worked figures and tests.

**One thing for you to settle:** Draft C flags an item "due soon" at 45 days or 25 hours, and the script at 30 days or 20 hours. I have used the longer one, because a propeller overhaul takes about seven weeks. Please tell Cheyenne if you want the shorter one.
