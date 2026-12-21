# Build a bus facility's building use profile

[All jobs](../../../README.md) › [Construction](../../README.md) › [Energy Auditors](../README.md) › everyday assignment for O\*NET task 18080

> **O\*NET task:** Determine patterns of building use to show annual or monthly needs for heating, cooling, lighting, or other energy needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn logger, headcount, schedule and weather data for a bus maintenance building into hourly use profiles and monthly lighting, equipment, heating and cooling needs. |
|:---|:---|
| Employer (invented) | Cuyamaca Transit District, San Diego, CA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 28) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Thursday, June 4, 2026
>
> I'm on the rail shop audit full time from Monday, so the use profile for the Miramar Division O&M building (MIR-B1) is yours. Field work is done and the loggers are in. Nothing is built yet.
>
> What's needed: one Excel workbook, `MIR-B1_use_profile.xlsx`, showing how the building is used and what that use needs in lighting, equipment, heating and cooling, month by month, June 2025 through May 2026. It goes to Yasmin Parker by end of day Wednesday, June 10. Tunde Knight then loads your profiles into the energy model, so he has to be able to lift them straight out.
>
> In the workbook:
>
> - A summary tab Yasmin can print on one page: monthly and annual needs by end use, a chart, and a few lines on what drives the pattern
> - Day types by month for each zone
> - 24-hour profiles of occupancy, lighting and HVAC mode, by zone and day type, with charts
> - Monthly hours by zone: occupied, lights on, HVAC in occupied mode, side by side
> - Monthly needs by zone and end use, with annual totals
> - The calculations behind it, and your inputs and assumptions
>
> Follow EP-07, it settles the method. Keep the monthly tables tied to the calculations so Tunde can trace a number back.
>
> Stop at needs. Bills, benchmarking and measures are Tunde's, and hot water is on its own list.
>
> In the folder:
>
> - EP-07 conventions, rev 3
> - My takeoff (zones, lighting, loggers, equipment, solar)
> - Merged light logger file, 4/27 to 5/31
> - Security's hourly headcount, same five weeks
> - BAS schedule and setpoint report
> - Rooftop temperature trend, 12 months
> - Division operating calendar and shifts
> - My walk notes
>
> One thing to know: LL-16 quit on May 17. Use what it has.
>
> Kenneth Li  
> Energy Program, Facilities Engineering  
> kli@cuyamacatransit.org

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BAS\_schedule\_report\_MIR-B1.pdf](inputs/BAS_schedule_report_MIR-B1.pdf) · PDF, 4 KB
- [EP-07\_use\_profile\_conventions\_rev3.pdf](inputs/EP-07_use_profile_conventions_rev3.pdf) · PDF, 6 KB
- [MIR-B1\_light\_loggers\_2026-04-27\_to\_05-31.csv](inputs/MIR-B1_light_loggers_2026-04-27_to_05-31.csv) · CSV table, 153 KB
- [MIR-B1\_takeoff.xlsx](inputs/MIR-B1_takeoff.xlsx) · Excel workbook, 13 KB
- [MIR-B1\_zone\_headcount\_2026-04-27\_to\_05-31.csv](inputs/MIR-B1_zone_headcount_2026-04-27_to_05-31.csv) · CSV table, 37 KB
- [MIR\_OAT\_hourly\_2025-06\_to\_2026-05.csv](inputs/MIR_OAT_hourly_2025-06_to_2026-05.csv) · CSV table, 197 KB
- [MIR\_operating\_calendar\_2025-06\_to\_2026-05.docx](inputs/MIR_operating_calendar_2025-06_to_2026-05.docx) · Word document, 37 KB
- [walk\_notes\_MIR-B1.txt](inputs/walk_notes_MIR-B1.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MIR-B1\_use\_profile.xlsx](output/MIR-B1_use_profile.xlsx) · Excel workbook, 6.2 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kenneth,
>
> The MIR-B1 use profile workbook is ready for Yasmin, and the Summary tab prints on one landscape page. I rebuilt the monthly hours and needs in a separate calculation, and they match. I viewed it in LibreOffice, not Excel, so please open it once in Excel before it goes out.
>
> **Annual needs at the space, June 2025 to May 2026**
>
> | End use | Annual need | Largest share |
> |---|---|---|
> | Lighting | 285,136 kWh | Bays, 59% |
> | Equipment | 361,812 kWh | Bays, 47% |
> | Heating | 250.1 MMBtu (2,501 therms) | Bays, 78% |
> | Cooling | 482.4 MMBtu (40,197 ton-hours) | Dispatch, 47% |
>
> - **Lighting and equipment:** These change little with the season. Only the yard lights follow it.
> - **Heating:** 87% falls in November through March.
> - **Cooling:** It runs all year because internal heat and sun drive it.
>
> **For Tunde**
> - The Profiles tab has one header row and one profile per row, hours 0 to 23. The Calendar tab says which profile applies on each date.
> - Monthly figures are live formulas back to the hourly tabs. The Notes tab traces one number all the way through.
> - For exact HVAC mode, use the BAS rows on Inputs_BAS. The mode profiles by day type are averages, because the BAS runs by weekday and the day types run by service level.
>
> **Please know**
> - **BAS and service differ on three dates:** 11/28, 1/19 and 2/16 ran Saturday service, but the BAS ran its normal weekday schedule in the bays and parts. I followed EP-07 and used the BAS. A Saturday schedule on those dates would cut bay heating by about 3.9 MMBtu, or 2%.
> - **LL-16:** I used its 20 complete days and dropped the partial day, May 17. It counts equally with LL-15. Using LL-15 alone would raise bay lighting 0.6%.
> - **Admin Saturdays:** One or two people for a few hours falls under the 10% test, so they count as unoccupied even though the BAS conditions the space from 7:00 to 13:00.
> - **Training days without class:** This profile rests on five logged days, the week of 4/27, which Rebecca called normal.
>
> **Question for you**
> - Does admin use change with the season? Your notes cover maintenance and transportation but not admin, so I applied the spring profile all year, as EP-07 directs. If you know otherwise, the admin rows would change.
>
> The workbook is at `/work/output/MIR-B1_use_profile.xlsx`.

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

- **Nothing**. Everything requested is there. I recalculated annual lighting, equipment, heating, cooling and hours from the source files for every zone except the yard, and they matched. Numbers can be traced and odd cases are explained.
- **Nothing** (counts). I recalculated the year from the raw files and matched the lighting, equipment, heating and cooling figures. Every requested tab is there, numbers trace back through live formulas, and the failed logger is handled properly and explained.
- **Nothing**. I rebuilt the year from the raw files and the lighting, equipment, heating, cooling and hours all matched. Every requested tab is there, the summary prints on one page, and figures trace back through live formulas.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook delivers everything asked for. Its lighting, equipment, heating, cooling and hours figures match an independent rebuild from the source files. Monthly tables trace back through live formulas, the summary fits one page, and no real mistakes were found.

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
| What it does best | Every monthly figure traces by live formula through hourly calculations to the source logs, with a worked example and cross-checks that all pass. | Every monthly figure traces by live formula back through hourly calculations to logger, schedule and temperature data, with checks that all pass. | Every monthly figure traces by live formula through hourly calculations to the source data, with built-in checks and profiles keyed for loading into the model. |
| What holds it back | The one-page summary is dense with small type, and the profile tab's coded rows take some learning before use. | The workbook is large and dense, and the profile and hours tabs print very small, so a newcomer needs the Notes tab. | The one-page summary is dense, with small type and full-sentence notes that Yasmin must read closely. |
| Why this grade | It delivers every table, profile and chart requested, follows the house method, and handles the failed logger and odd holidays correctly. Close testing found no mistake that matters, and the modeler can lift the profiles straight out. | It delivers every tab requested, follows the house method closely, and handles the failed logger and odd holidays correctly. It prints a clear one-page summary and lets the modeler lift profiles directly. Most professionals would leave more gaps. | It delivers every tab requested, follows the required method, and handles the failed logger and holiday schedule mismatches correctly. It explains its assumptions, and testing found no mistake that matters. Most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the yearly building figures from the raw files and they matched. Every requested table and chart is there, the one-page summary prints cleanly, figures trace back through live formulas, and unusual dates are explained.
- **Nothing** (counts). I recalculated the annual figures from the raw files and they matched. Every requested tab and chart is there, the monthly tables trace back to the calculations, and the judgement calls are clearly explained.
- **Nothing**. I recalculated the year from the source files and the totals matched in every area. All requested tabs and charts are there, figures trace back through live formulas, and the judgement calls are explained.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook delivers everything asked for. Its monthly hours and its lighting, equipment, heating and cooling needs hold up when rebuilt from the source files. Figures trace back through live formulas, the summary fits one page, and the judgment calls are openly stated. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every monthly figure follows the prescribed method, matches an independent recalculation from raw data, and traces by live formula to the hourly inputs. | Every zone, month and end-use total matches an independent rebuild from the raw files, and live formulas trace each number back to the hourly data. | Every monthly figure traces through live formulas to hourly calculations and source data, with the house method followed closely and cross-checks included. |
| What holds it back | The summary page is dense with small print, and averaged HVAC mode profiles send Tunde to a second tab for exact schedules. | The HVAC charts are unlabeled and hard to read, and the averaged HVAC mode profiles send the modeler to another tab for exact schedules. | The one-page summary is dense with small print, and averaged heating and cooling mode profiles need a side lookup for exact schedules. |
| Why this grade | Everything requested is there and the numbers are right when recalculated from scratch. It handles the failed logger and holiday schedule conflicts properly, explains them briefly, and gives the modeler profiles he can use directly. | I recalculated the results from the raw files and they matched. Everything requested is there, the tricky holidays and failed logger are handled properly, and the one-page summary explains the pattern. Few professionals would deliver this so cleanly. | Everything requested is there, and testing found no mistake that matters. It handles the awkward points, such as the failed logger and three mismatched holiday dates, openly, and the modeler can lift the profiles directly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I rebuilt the whole calculation in Python from inputs/ before comparing. All monthly and annual lighting, equipment, heating and cooling figures by zone match the Needs tab (285,136 kWh; 361,812 kWh; 250.06 MMBtu; 482.36 MMBtu).
- Day types by month for all zones match the operating calendar, including the 12 exception dates and the class dates. Each zone adds to 365 days.
- I compared the 180 occupancy, lighting, equipment and HVAC mode rows on Profiles with my own, hour by hour, and found no differences. I read the 12 yard photocell rows against the EP-07 sunrise and sunset times and they agree.
- Monthly occupied, lights-on and HVAC occupied-mode hours match for every zone.
- LL-16 uses 20 complete days (15 weekday, 3 Saturday, 2 Sunday), leaves out May 17, and is weighted equally with LL-15. This follows EP-07 and the brief.
- All takeoff, BAS schedule, setpoint, holiday, solar and photocell inputs agree with the source files.
- The side claims check out: Saturday schedule effect 3.86 MMBtu, LL-15-only effect 1,069 kWh, LL-21 10.23 h per night, 68% of cooling at or below setpoint, 87% of heating in November to March, outside air 60% of bay K.
- The Notes trace example (Calc\_M row 5458, 278,565 Btu) works out, and the row number is right.
- Formulas are live from Summary back to the hourly tabs. There are no error cells, and a LibreOffice recalculation gave the same numbers. Only the blank flag cells in Calendar column Q store a 0 until the file recalculates.
- All 21 charts point to the right rows. The page images I viewed are readable, and Summary prints on one landscape page.
- Everything the brief asked for is there, and the work stops at needs: no bills, benchmarking, measures or hot water.

Inspector 2:

- I rebuilt the whole EP-07 model in Python from the input files before comparing. Annual lighting 285,136 kWh, equipment 361,812 kWh, heating 250.06 MMBtu and cooling 482.36 MMBtu all match.
- Monthly building totals and zone annual totals for lighting, equipment, heating and cooling match my rebuild, as do the zone-by-month figures I compared.
- Day types: the counts match for all zones and months, including the 12 exception dates, the admin and training closures and the six class periods.
- Profiles tab: I compared all 180 rows of occupancy, lighting, equipment and HVAC mode for zones A to W with my own. No differences. The keys are unique, and the 12 yard rows agree with the EP-07 sunrise and sunset times.
- Logger handling: LL-16 uses its 20 complete days only, loggers are weighted equally within each group, and End Of File rows are treated correctly.
- Monthly hours (occupied, lights on, HVAC occupied) match for every zone, including the Friday 23:00 cut-off, the split Sunday schedule in the bays and the holiday calendars.
- Inputs and Inputs\_BAS, read against the takeoff, BAS report, EP-07 and operating calendar: no transcription errors found.
- Sensitivity claims: a Saturday schedule on the three mismatch dates cuts bay heating 3.86 MMBtu (stated 3.9). Using LL-15 alone adds 1,069 kWh, or 0.63% (stated about 1,070 and 0.6%).
- Worked example in Notes: Calc\_M row 5458 is 01/14/2026 04:00 and gives 278,565 Btu, as stated.
- Summary text: the 78%, 87%, 60%, 47%, 9.7 h and 14.0 h figures recompute correctly. The 68% cooling share traces to a live formula.
- Formulas: the monthly tables trace to the hourly tabs, there are no error values, and all lines on the Checks tab read OK.
- Charts and print: all 21 charts point to the right rows and are readable, and the Summary tab prints on one landscape page.
- Scope: every item asked for is present, and bills, benchmarking, measures and hot water are left out as instructed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Day types over 365 days, from the operating calendar. Admin: open weekday 248, Saturday 52, Sunday/closed 65. Training: class day 164, weekday without class 84, Saturday 52, Sunday/closed 65. Dispatch, bays, parts, fuel/wash: weekday 251, Saturday 55, Sunday/holiday 59.
   - The work **agrees**
2. Annual lighting need 285,136 kWh: Admin 16,436, Training 6,396, Dispatch 25,110, Bays 169,584, Parts 25,034, Fuel/wash 10,923, Yard 31,653. Connected kW on operating quantities x day-type hours from loggers; yard is 7.337 kW x 4,314 dark hours. Monthly kWh: Jun 23,112, Jul 23,875, Aug 23,803, Sep 23,580, Oct 25,223, Nov 22,679, Dec 24,594, Jan 24,405, Feb 22,117, Mar 24,637, Apr 23,745, May 23,366.
   - The work **agrees**
3. Annual equipment need 361,812 kWh: Admin 27,944, Training 6,594, Dispatch 64,824, Bays 169,562, Parts 18,535, Fuel/wash 74,353. Panel kW for occupied and unoccupied hours under the 10% of peak headcount rule.
   - The work **agrees**
4. Annual heating need 250.1 MMBtu (2,501 therms at the space): Admin 21.1, Training 22.9, Dispatch 0.3, Bays 194.6, Parts 11.1. The bays are 78% of it. Monthly MMBtu: Jun 1.5, Jul 0.4, Aug 0.1, Sep 1.5, Oct 1.4, Nov 26.5, Dec 60.2, Jan 68.5, Feb 36.6, Mar 26.9, Apr 17.7, May 8.7.
   - The work **agrees**
5. Annual cooling need 482.4 MMBtu (40,197 ton-hours): Admin 136.8, Training 52.8, Dispatch 226.1, Parts 66.7; bays have none. Dispatch, conditioned 24/7, is the largest. Monthly MMBtu: Jun 48.0, Jul 58.1, Aug 69.7, Sep 55.6, Oct 57.9, Nov 30.0, Dec 20.3, Jan 19.4, Feb 24.0, Mar 31.4, Apr 31.7, May 36.2.
   - The work **agrees**
6. Annual hours, occupied against HVAC in occupied mode: Admin 2,728 / 3,784; Training 2,060 / 4,488; Dispatch 8,760 / 8,760; Bays 7,608 / 7,637; Parts 7,608 / 7,511; Fuel/wash 3,669 occupied, no HVAC. Training HVAC runs more than twice the occupied hours because the BAS schedule ignores the class calendar.
   - The work **agrees**
7. Annual lights-on hours (full-load, switched groups, egress left out): Admin 3,163; Training 1,915; Dispatch 8,458; Bays 5,993; Parts 7,036; Fuel/wash 3,137.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
