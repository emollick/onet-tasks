# Set the October solar load-shifting timetable

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechanical Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 22070

> **O\*NET task:** Analyze energy requirements and distribution systems to maximize the use of intermittent or inflexible renewable energy sources, such as wind or nuclear.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reschedule a grocery distribution campus's chiller, freezer, water heater and truck chargers so they use more of its curtailed solar power without exceeding the electrical demand limit. |
|:---|:---|
| Employer (invented) | Tillotson Food Markets, Inc., Buell Crossing Distribution Campus, Rochester, NY |
| To hand over | Excel workbook with hourly before/after replay, and one-page PDF load timetable |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Ray <kavita.ray@tillotsonfoodmarkets.com>  
> **To:** Dylan Watkins <dylan.watkins@tillotsonfoodmarkets.com>  
> **Date:** Wednesday, September 23, 2026, 8:41 AM  
> **Subject:** Fwd: October timetable for the shiftable loads
>
> Good morning Dylan,
>
> Billy's note is below, and I'd love for you to take this one. You did such nice work on Rev 6, and now we have the freezer to play with too.
>
> Please set a new weekly timetable for October for the ice bank chiller, freezer compressors, tote-wash water heater and Bank A chargers. The aim is to use as much as possible of the solar we now curtail, inside the running rules and the 2,750 kW limit. Use October 2025 as the test month. Nothing on the campus has changed enough since then to matter.
>
> Two things back to me by Monday the 28th, please:
>
> 1. An Excel workbook with the new timetable run hour by hour through October 2025. Show solar used, solar curtailed, grid import and highest campus load, before and after, for the month. Include the ice bank level and freezer temperature so I can see they hold.
> 2. LS-04 Rev 7, one page, PDF, in the Rev 6 layout, effective October 1. Billy will post it and load from it.
>
> Everything you need is attached. Thank you so much!
>
> Kavita
>
> ---------- Forwarded message ----------  
> **From:** Billy Cruz <billy.cruz@tillotsonfoodmarkets.com>  
> **To:** Kavita Ray  
> **Date:** Tuesday, September 22, 2026, 3:17 PM  
> **Subject:** October timetable for the shiftable loads
>
> Hi Kavita,
>
> We're happy to run the freezer on a timetable this fall. I can load it Wednesday the 30th. The BAS still takes one pattern for Monday to Friday, one for Saturday and one for Sunday, all on the hour. For the freezer, give me the number of machines on each hour, plus the room temperature you want at midnight to start. I'll have it there.
>
> Thanks for looking after us,  
> Billy
>
> **Attachments:** EMS_hourly_Oct2025.xlsx, UE-017_Shiftable_Load_Register_RevC.xlsx, LS-04_Load_Timetable_Rev6.docx, FT-26-05_Freezer_Drift_Test.docx, UE-022_Electric_Service_and_PV_Limits.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EMS\_hourly\_Oct2025.xlsx](inputs/EMS_hourly_Oct2025.xlsx) · Excel workbook, 43 KB
- [FT-26-05\_Freezer\_Drift\_Test.docx](inputs/FT-26-05_Freezer_Drift_Test.docx) · Word document, 37 KB
- [LS-04\_Load\_Timetable\_Rev6.docx](inputs/LS-04_Load_Timetable_Rev6.docx) · Word document, 38 KB
- [UE-017\_Shiftable\_Load\_Register\_RevC.xlsx](inputs/UE-017_Shiftable_Load_Register_RevC.xlsx) · Excel workbook, 9 KB
- [UE-022\_Electric\_Service\_and\_PV\_Limits.pdf](inputs/UE-022_Electric_Service_and_PV_Limits.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LS-04\_Load\_Timetable\_Rev7.pdf](output/LS-04_Load_Timetable_Rev7.pdf) · PDF, 111 KB
- [LS-04\_Rev7\_October\_Before\_and\_After.xlsx](output/LS-04_Rev7_October_Before_and_After.xlsx) · Excel workbook, 335 KB

LS-04\_Load\_Timetable\_Rev7.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LS-04_Load_Timetable_Rev7.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Kavita,
>
> The workbook and LS-04 Rev 7 are ready. On the October 2025 test month, the new timetable recovers about four-fifths of the solar we curtailed, and every running rule holds.
>
> | October 2025 | Before | After | Change |
> |---|---|---|---|
> | Solar used, kWh | 314,973 | 374,080 | +59,107 |
> | Solar curtailed, kWh | 73,410 | 14,303 | −59,107 |
> | Grid import, kWh | 1,050,752 | 991,980 | −58,772 |
> | Highest campus load, solar at zero, kW | 2,458 | 2,692 | +234 |
>
> **The timetable**
>
> | | Mon–Fri | Saturday | Sunday |
> |---|---|---|---|
> | Ice bank chiller start | 09:00 | 09:00 | 10:00 |
> | Both freezer machines on | 10:00–16:00 | 10:00–16:00 | 11:00–16:00 |
> | Water heater start | 03:00 (as now) | 12:00 | 11:00 |
> | Bank A chargers | 00:00–06:00 (as now) | 10:00–16:00 | Equalize 10:00–14:00 |
>
> - **Weekday water heater and chargers:** these stay at night because the 2,750 kW limit has no room for them beside the chiller and both freezer machines. Without the limit, the month could use about 6,000 kWh more solar.
> - **Ice bank:** the lowest level is 1,340 ton-h, against the 300 floor.
> - **Freezer:** the room stays between -11.6 and -6.4 F and is back at -9.2 F every midnight. That is the starting temperature for Billy to set.
>
> **Please watch three things**
>
> 1. **First night.** The 22:00 chiller build on Wednesday, September 30 must still run to full after Billy loads Rev 7. If it is skipped, the ice bank runs empty before 09:00 Thursday. With it, the bank holds, with a low of about 460 ton-h on Friday, October 2. That Friday's build will run until about 20:00.
> 2. **Headroom under the limit is 58 kW.** Starting the water heater or Bank A by hand on a weekday between 10:00 and 16:00 would put campus load over 2,750 kW if the solar dropped out.
> 3. **Freezer drift.** The machines now follow fixed hours instead of the thermostat, so small errors can add up from day to day. The weekend margin is only 0.4 F.
>
> I added watch notes to Rev 7 for all three, including a midnight temperature check. Please confirm you are happy with that wording.
>
> **Assumptions:** the ice bank figures use the average October glycol load for each day type. The test month runs as if the timetable were already settled in, and the real first days are on the Changeover sheet.
>
> Rev 7 says "until replaced," like Rev 6, but it was only tested on October, so I would recheck it before November. The Checked and Loaded lines are blank for you and Billy.
>
> Files are in output/:
> - LS-04_Rev7_October_Before_and_After.xlsx
> - LS-04_Load_Timetable_Rev7.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The timetable obeys every running rule, and the monthly figures check out. The chiller's stop times are off for the first three days, but it stops itself when full and the ice stays above its minimum.
- **Nothing** (the middle answer). The timetable keeps every limit, recovers about 80% of the wasted solar, and the figures check out. The ice chiller's stop times differ in the first few days, but it stops itself and the ice supply stays safe.
- **Nothing**. The timetable obeys every running rule, and an independent rerun gave the same solar gain and peak load. The chiller stops itself when full, so different stop times in the first three days change nothing operators must do.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Expand the posted sheet's first-night note with the one-off chiller stop times for 1–3 October from the workbook's changeover run, say they are expected, and reissue the PDF.
- **15 minutes** (counts). Reword the posted sheet's first-night note to give the chiller's expected stop times for the first days, Thursday about 10:40, Friday 20:07, Saturday 13:12, then normal, and reissue the one-page PDF.
- **20 minutes**. Expand the posted sheet's first-night note with the chiller's expected first-days stops (Thursday 10:40, Friday 20:07, Saturday 13:12), saying normal times follow, then reissue the one-page PDF.

**Confirmed mistakes**

Mistakes that matter:

1. The posted sheet says the ice chiller stops at 16:00–17:00 on weekdays and about 15:00 Saturday. The workbook's own changeover run shows about 10:40 on Thursday 1 October, 20:07 Friday and 13:12 Saturday. The first-night note does not warn operators. *(missing)*

The verdict: The timetable is sound: rerunning October 2025 confirms about 59,000 kWh of extra solar used, with every running rule and the 2,750 kW limit held. Its one gap is that the posted sheet gives wrong chiller stop times for the first three days.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | Finds a rule-compliant timetable that recovers about 80% of the wasted solar, and proves it hour by hour with live formulas. | It finds a near-best timetable that recovers about 59,000 of 73,000 wasted kWh while holding every running rule, proven hour by hour with live formulas. | It finds a near-best timetable that recovers about 80% of the wasted solar while visibly passing every running rule and the 2,750 kW limit. |
| What holds it back | The posted sheet does not warn operators that the chiller will stop at unusual times on the first three days. | The posted sheet's chiller stop times are wrong for the first three days, and the first-night note does not warn operators. | The posted sheet does not warn operators that the ice chiller will stop at quite different times over the first three days. |
| Why this grade | My own rerun matched its solar, peak load and ice bank figures. It keeps every running rule and catches a first-night ice shortage many would miss. The missing warning on early stop times could confuse operators but harms nothing. | My own check found no meaningfully better timetable, and the load limit, ice bank and freezer all hold. It also catches the changeover-night risk most would miss. The wrong early stop times may puzzle operators but harm nothing. | The timetable is ready to load, cuts wasted solar from 73,410 to 14,303 kWh and stays inside all limits. It also catches the first-night ice bank risk. The unflagged early stop times may puzzle operators but cause no harm. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the month independently and got the same solar, grid and peak-load figures. Every running rule holds, nearby start times did no better, and the one-page sheet matches the old layout, ready to check, post and load.
- **Nothing** (counts). An independent rerun of October gave almost identical figures. The timetable keeps every running rule and the power limit, is close to the best achievable, and the one-page sheet is ready to post and load.
- **Nothing**. I re-ran the month independently and got the same solar, peak load, ice and freezer results. Every running rule holds, I found no better timetable, and the one-page sheet matches the workbook and is ready to post.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new timetable recovers about 59,000 of the 73,000 kWh of solar wasted in the test month and keeps every running rule. The figures hold up when recalculated, the one-page sheet matches the workbook, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It recovers about 80% of the wasted solar within every running rule, and catches that the first changeover night could empty the ice bank. | It finds a near-best timetable that obeys every running rule, and catches that the ice bank would run empty on changeover night. | The timetable recovers about four-fifths of the wasted solar, close to the most the running rules allow, with every rule checked by live formulas. |
| What holds it back | The hourly sheet is wide and tiny when printed, and the posted page carries several extra notes for the operators to absorb. | The posted sheet omits that Friday, October 2's chiller build runs to about 20:00, and the weekend freezer margin is only 0.4 F. | The hourly sheet is very wide and dense, and the freezer's weekend margin of 0.4 F leaves little room for drift. |
| Why this grade | The timetable is ready to load, close to the best possible, and backed by a live hour-by-hour workbook. It respects the power limit and equipment rules, and warns about first-night and freezer-drift risks most people would miss. | My own check found almost no more solar to recover within the rules. The numbers hold, the one-page sheet is ready to post, and it warns of a first-night problem most people would miss. | My own recalculation matched its totals and found no meaningfully better legal schedule. It also caught a first-night problem that would have emptied the ice bank, which most people would miss, and the posted sheet is ready to use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the October 2025 month independently from the EMS export, UE-017, UE-022 and FT-26-05: solar used, curtailed, grid import and highest load match the workbook (374,067 kWh used against 374,080; the gap comes from my opening ice level). Peak is 2,692 kW in both.
- Compared all 744 hourly 'before' rows with the EMS file: no mismatches. The before totals (314,973 / 73,410 / 1,050,752 kWh, 2,458 kW) are right.
- Searched whole-hour timetables with the 2,750 kW limit, freezer band, 2 h minimum run and defrost rules, using chiller starts near the chosen ones: best result equals the submitted timetable (374,067 kWh on my basis).
- Ran the search with no limit: about 6,000 kWh more solar, as the message says.
- Freezer walked hour by hour for each day type: range -11.6 to -6.4 F, back to -9.2 F at midnight. Defrost hours, minimum run and starts per day all hold.
- Ice bank: lowest 1,340 ton-h in the settled month. Weekday builds end 16:03 to 16:47, Saturday about 15:02, Sunday about 15:27, matching the sheet.
- Water heater run time worked out at 5.78 h weekdays and 3.47 h weekends: finish times of about 08:45, 15:30 and 14:30 are right. Charger windows meet the register.
- Changeover checked: without the Wednesday 22:00 build the bank empties Thursday morning; with it the low is 458 ton-h on Friday 2 October and that build ends about 20:00, as stated.
- Rev 7 PDF: one page, Rev 6 layout, grid figures and shading match the workbook inputs. All three watch notes the message claims are there.
- Workbook: no error cells, formulas trace to the inputs, and the summary, daily and chart pages are readable.

Inspector 2:

- Rebuilt the whole month independently in Python from inputs/. Before: solar used 314,973, curtailed 73,410, import 1,050,752 kWh, peak 2,458 kW. After: 374,080, 14,303, 991,980 kWh, 2,692 kW. All match the workbook and message.
- Compared all 744 EMS rows in the Hourly sheet with the input file: no differences. Formulas are consistent down every column.
- Ice bank: hour-by-hour rebuild gives a low of 1,339.7 ton-h. All 31 builds stop on full the same day, at the times printed on Rev 7.
- Freezer: the FT-26-05 rates give -11.0 to -7.4 F on weekdays, -11.6 to -6.4 F on Saturday and -11.6 to -6.8 F on Sunday. The room is back at -9.2 F every midnight.
- Running rules checked against UE-017 and UE-022: defrost hours, 2 h minimum run, starts per day, HP-1 window, BAT-A cooling before 15:00, Sunday equalize, 2,750 kW with solar at zero. All hold.
- HP-1 run times recalculated from gallons, temperature rise and 1,840 MBH: 5.78 h on weekdays and 3.47 h on weekends. Both match.
- Own search over CH-3, HP-1, BAT-A and freezer patterns, including day-to-day ice bank carry-over: the best CH-3 starts are 09/09/10. No better timetable was found.
- Basis sheet: the 08:00 alternative (373,852 kWh) was reproduced. The no-limit gain of about 6,000 kWh was confirmed approximately.
- Changeover sheet: 30 Sept 2026 is a Wednesday. The low of about 458 ton-h on Friday 2 Oct, the build to about 20:00 that day, and the bank running empty if the 22:00 build is skipped are all consistent with the glycol loads.
- Rev 7 PDF: one page, same layout as the rendered Rev 6. Shading and freezer machine counts match the workbook hour by hour, and the text is legible.
- Charts and Daily sheet: the series point to the right ranges, the limits are drawn correctly and the totals agree with the Summary.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Before, October 2025 from the EMS export: PV available 388,383 kWh, delivered 314,973 kWh (81.1%), curtailed 73,410 kWh (18.9%), grid import 1,050,752 kWh, campus load 1,365,725 kWh. Highest campus load and highest import are both 2,458 kW (Thu 16 Oct, hour 04).
   - The work **agrees**
2. Background load for the replay is campus load minus the four submetered channels (CH-3, LT, HP-1, Bank A). New solar used each hour = min(PV available, new campus load - 75 kW).
   - The work **agrees**
3. Daily work: CH-3 about 7.5 h weekday (3,000 ton-h / 400), about 5.5-6.5 h Saturday and 4.5-5.5 h Sunday depending on when the previous build ended; HP-1 5.77 h weekday (15,000 gal x 8.33 x 85 F / 1.84 MMBtu/h) and 3.46 h weekend; freezer 24 compressor-hours on a weekday and 16 on each weekend day for no net temperature change; Bank A 6 h Monday-Saturday and a 4 h equalize on Sunday.
   - The work **agrees**
4. After: a good timetable uses about 373,000-374,000 kWh of solar (about 96%) and curtails about 15,000 kWh, recovering about 58,000-59,000 kWh. Grid import falls to about 993,000 kWh. The optimiser's ceiling under all the rules is about 374,300 kWh used; anything above roughly 375,000 kWh has broken a rule. Total campus load stays within about 0.1% of before.
   - The work **agrees**
5. On weekdays not everything fits at midday: chiller, both freezer machines, HP-1 and Bank A together reach about 3,136 kW (125 hours over 2,750 kW). The best weekday pattern puts the ice build and two-machine freezer pull-down over midday and leaves HP-1 and Bank A in the early morning. At weekends all the loads fit over midday.
   - The work **agrees**
6. Worked example that passes: CH-3 start 09:00 every day; HP-1 start 03:00 Mon-Fri, 11:00 Sat/Sun; Bank A 00:00-06:00 Mon-Fri, 10:00-16:00 Sat, equalize 10:00-14:00 Sun; LT machines by hour 00-23 weekday 000111111122222221110000, Sat/Sun 000011000022222211000000; midnight freezer temperature -9.0 F. Result: used 373.7 MWh, curtailed 14.7 MWh, import 992.5 MWh, highest campus load 2,706 kW (Sat 4 Oct, hour 11), highest import 2,414 kW.
   - The work **differs, and the work is right**: A different valid timetable: 374,080 kWh used, 2,692 kW peak, every rule held; slightly better than the example.
7. Checks for that example: ice bank never below about 1,330 ton-h (floor 300) and full at the end of each build; freezer between -11.4 F and -6.2 F, back to -9.0 F each midnight. Other timetables are acceptable if bank, freezer band, defrost hours (05 and 17), run windows and 2,750 kW on load with solar counted as zero all hold. One midnight temperature must suit all three day patterns.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
