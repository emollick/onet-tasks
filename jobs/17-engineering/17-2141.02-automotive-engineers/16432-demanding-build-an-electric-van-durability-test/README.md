# Build an electric van durability test schedule

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 16432

> **O\*NET task:** Develop calibration methodologies, test methodologies, or tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn recorded road and test-track loads into an eight-week durability schedule for an electric delivery van, with a live workbook, test method and reusable script. |
|:---|:---|
| Employer (invented) | Fort Point Measurement Systems, Boston, MA |
| To hand over | Excel workbook, Word test method of up to eight pages, and Python script |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 54) |
| Left for a person after the AI | **2 hours 30 minutes**, so 95% of a person's time is saved (three judges: 2 hours 10 minutes, 2 hours 30 minutes, 3 hours 20 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Hollis, Chassis Engineering, Quaboag Van & Coach  
> **To:** Soo-ah Lee <slee@fortpointmeasure.com>  
> **Cc:** Nathan Meyer <nmeyer@fortpointmeasure.com>  
> **Date:** Tuesday, February 3, 2026, 7:52 AM  
> **Subject:** KV7 durability schedule for April
>
> Soo-ah,
>
> The track is booked from April 6 and we have no schedule. Please build one: the rear chassis durability test for KV7, from your October load data, for a 95th percentile customer over our design life.
>
> I need three things by noon on Friday, February 13.
>
> 1. A workbook (.xlsx) with the passes for each surface, the damage against target on each of the eight channels, and the track time. Keep it live. I want to change the passes and see what moves.
> 2. The test method (.docx), eight pages at most. Our drivers and technicians will work from it, so it needs the running order, the weekly plan, the checks and what stops the test. Put your recommendation and the basis for it on page one, for me.
> 3. The Python script (.py) that goes from the data files to your damage numbers. We will run it again on the long wheelbase van this autumn.
>
> The booking is eight weeks with one van. It is paid for and it will not be extended. If you need anything from my shop in Worcester, say what and for how long.
>
> Ridgeline's schedule for the diesel van is attached. It worked and the crew knows it, so keep what you can.
>
> One more. I present to our fleet council on February 17 and need a sentence for the slide on what a pass means. I would like to say that it shows 90% reliability with 90% confidence over the design life. Put the sentence at the end of the method, worded so that I can use it as it stands.
>
> Attached: your load data report, run log and two data files, our data sheet, the Blackstone arm fatigue results, the fleet telematics, the track guide and booking, and the Ridgeline workbook.
>
> Winona Hollis  
> Chassis Engineering Manager  
> Quaboag Van & Coach, Worcester, MA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [APG\_Booking\_26-0317.pdf](inputs/APG_Booking_26-0317.pdf) · PDF, 41 KB
- [APG\_Track\_User\_Guide\_2026.pdf](inputs/APG_Track_User_Guide_2026.pdf) · PDF, 43 KB
- [BF\_arm\_rig\_fatigue\_TR-0881.csv](inputs/BF_arm_rig_fatigue_TR-0881.csv) · CSV table, 1 KB
- [FP-25-1187\_KV7\_RLDA\_Report.pdf](inputs/FP-25-1187_KV7_RLDA_Report.pdf) · PDF, 242 KB
- [KV5\_durability\_schedule\_RTA-19-044.xlsx](inputs/KV5_durability_schedule_RTA-19-044.xlsx) · Excel workbook, 10 KB
- [KV5\_fleet\_telematics\_FT-2291.xlsx](inputs/KV5_fleet_telematics_FT-2291.xlsx) · Excel workbook, 17 KB
- [KV7-ENG-052\_durability\_data\_sheet.docx](inputs/KV7-ENG-052_durability_data_sheet.docx) · Word document, 37 KB
- [KV7\_RLDA\_ProvingGround\_Oct2025.mat](inputs/KV7_RLDA_ProvingGround_Oct2025.mat) · MAT file, 882 KB
- [KV7\_RLDA\_PublicRoad\_Oct2025.mat](inputs/KV7_RLDA_PublicRoad_Oct2025.mat) · MAT file, 1.8 MB
- [KV7\_RLDA\_run\_log.csv](inputs/KV7_RLDA_run_log.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [kv7\_damage.py](output/kv7_damage.py) · Python code, 14 KB
- [KV7\_durability\_schedule.xlsx](output/KV7_durability_schedule.xlsx) · Excel workbook, 74 KB
- [KV7\_test\_method.docx](output/KV7_test_method.docx) · Word document, 79 KB

KV7\_test\_method.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KV7_test_method.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KV7_test_method.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Winona,
>
> The workbook, the test method (five pages) and the script are ready. The schedule fits your eight weeks, but only if the No. 4 crossmember is tested on your frame torsion rig in Worcester.
>
> **Track schedule:** 846 loops, which is 3,384 Belgian block, 2,538 chuckhole and 846 figure-eight passes. Seven of the eight channels reach the 95th percentile target for 8 years or 150,000 miles, whichever comes first. The lowest is the frame rail at the hanger bracket, at 1.01.
>
> **Crossmember:** the track gives it only 0.42 of its target. Doing everything on the track without the 25 mph chuckholes would take 461 hours, and you have 348. On the rig, 36,000 cycles at ±1.5 degrees gives 1.09.
>
> **What I need from your shop**
> - **Rig test:** the torsion rig, spare frame KV7-F2 and a technician for five working days, March 16 to 20. You would then know about a weak weld before the van goes to the track.
> - **Before the van ships:** a half-day crack check of the van by April 1. Please send the four rear shocks and two trailing arms with it.
> - **During the test:** a crack inspector at the track for four hours each Friday, and one person who can decide the same day what to do about a crack.
>
> **What to know before you approve it**
> - **Time is tight.** The plan needs 341 of the 348 hours, after allowing the track's average 9% for weather closures. If closures pass about 11%, the test ends short of target.
> - **Ridgeline's schedule does not carry over as it stands.** It falls short on three KV7 channels, including the hanger bracket at 0.78. I kept its Belgian block, figure-eight and repeated blocks with inspections between them.
> - **The 25 mph chuckholes are out.** They take the trailing arm past yield, so we use the 15 mph plates.
> - **Shock temperature sets the running order.** Drivers read both rear shocks before every pair of Belgian block passes. The expected peaks are my estimate from the October runs, so the first warm days will test them.
> - **I removed three false spikes from the arm strain in our road data.** Left in, they would have made the arm target 2.8 times too high.
>
> **Your slide:** I can't support 90% reliability with 90% confidence. That would take 22 vans, each passing the full schedule. This sentence, also at the end of the method, is safe to use as it stands:
>
> > A pass will mean that one KV7 van on the track and one spare frame on a test rig have taken the rear chassis fatigue damage calculated for a 95th percentile customer over 8 years or 150,000 miles, whichever comes first, without cracking; with one sample of each, it does not prove a reliability percentage.
>
> In the workbook, change the yellow passes on the first sheet and the damage and track time update. For the long wheelbase van, run the script with the new file names; the instructions are at the top of the file.
>
> **Please confirm by the end of February:** can we have the rig and KV7-F2 for the week of March 16? Without them the crossmember stays at 0.42, and the slide sentence would have to leave it out.
>
> Files are in output/:
> - KV7_durability_schedule.xlsx
> - KV7_test_method.docx
> - kv7_damage.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 10 minutes**. The damage calculations, pass counts and rig recommendation hold up, and the script reproduces the figures. But the crew cannot run the first-day check as written, and the plan has no room for expected closures in a fixed booking.
  - Make the first-day check workable: either add the wheel force, damper force and speed sensors to the set-up list, or change the check and script to use strain gauges only. (35 minutes)
  - Rework the weekly plan and hours budget to include expected weather closures, cooling passes and lane moves, using spare evenings from week one, then correct the stated closure limit. (70 minutes)
  - Say in the method that a first-day hanger bracket reading more than about 3% low cannot be fixed within the booking, and who decides what happens then. (15 minutes)
  - Add a second slide sentence that leaves out the rig test, in case the rig is not confirmed before the February 17 council meeting. (10 minutes)
- **2 hours 30 minutes** (counts). The damage figures reproduce from the script and the schedule is sound. But the first-day check cannot be run as written, and the time plan is too optimistic for a booking that cannot be extended.
  - Make the first-day check workable: either add wheel force, damper force and speed sensors to the set-up list, or change the script and instructions to accept strain gauges alone. (45 minutes)
  - Rework the weekly plan so spare evenings are used from the first week, leaving room for the expected weather closures instead of finishing on the last day only if nothing is lost. (45 minutes)
  - Add time for extra cooling passes on warm days and for moving between lanes, then correct the hours needed and the closure limit in the workbook, method and message. (35 minutes)
  - Warn in the first-day check that a hanger bracket reading below about 0.97 needs more hours than are booked, and say what to decide then. (15 minutes)
  - Give a second slide sentence that leaves out the rig test, or get the rig confirmed before the February 17 council meeting. (10 minutes)
- **3 hours 20 minutes**. The damage calculations, choice of surfaces and rig proposal are sound and can be kept. But the first-day check would fail as written, and the timetable has too little room for hot days and normal weather closures.
  - Make the first-day check workable: either add the wheel force, damper force and speed sensors to the set-up list, or change the script to accept strain gauges alone, then test it. (60 minutes)
  - Add the extra cooling passes and lane-change time to the track hours, then correct the 7-hour margin and 11% closure limit in the workbook, method and message. (45 minutes)
  - Rework the weekly plan so spare evening hours are used from the first week, building a lead before the roughly 86 loops expected to be lost to weather. (60 minutes)
  - Change the first-day rule to say that a hanger bracket reading below about 0.97 cannot be fixed within the booking, and who decides what happens then. (20 minutes)
  - Ask for the rig decision before the February 17 council meeting, and add a second slide sentence to use if the rig is not confirmed. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The day 1 check cannot be run as written. The script needs wheel force, damper force and speed readings, but the set-up list tells the crew to fit only strain gauges and temperature sensors. With strain channels alone the script stops. *(does not work)*
2. The 341 hours needed leaves out the extra cooling passes the method itself expects on days above about 18 °C, and time to move between lanes. About 300 extra passes use up the 7-hour margin, so the 11% closure limit is too optimistic. *(reasoning or advice)*
3. The weekly plan reaches 846 loops on the last day only if no hours are lost, though 9% closures are expected, about 86 loops. Spare evenings are used only after falling behind, so a late closure cannot be recovered. *(reasoning or advice)*
4. The method says a low day 1 reading is fixed by resetting the passes. At the hanger bracket, a factor below about 0.97 needs more hours than the booking has. Factors down to 0.80 are accepted with no warning that the test would end short. *(reasoning or advice)*

Slips that would do no harm:

1. The slide sentence is called safe to use as it stands, but it relies on a rig test to be confirmed by the end of February. The council meets February 17. Confirmation was needed sooner, or a second version without the rig. *(reasoning or advice)*
2. A workbook note says the braking force sign conflicts with the load report and that Fort Point must settle it. Fort Point is the author's own firm, and the message never mentions it. The schedule passes either way. *(reasoning or advice)*

The verdict: The damage calculations are sound, the workbook is live, and it rightly sends the crossmember to a rig and refuses the 90% reliability claim. But the first-day check cannot run as written, and the time plan is tighter than the client is told.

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
| What it does best | It finds that the old schedule and the track alone fall short, and moves the crossmember to the client's own rig with worked numbers. | It gets the damage targets right, sees the track cannot test the crossmember, and moves that part to the customer's own rig with a costed plan. | It sees that the track cannot test the crossmember in the booked time and moves it to the customer's own rig with a workable plan. |
| What holds it back | The time margin is thinner than stated because warm-day cooling passes are left out, and the day 1 check needs sensors the set-up list omits. | The time plan is too tight and optimistic, and the day 1 check needs wheel force sensors the set-up list never asks for. | The time margin is thinner than stated, and the day 1 check needs wheel and damper force sensors the set-up list never mentions. |
| Why this grade | The script runs and reproduces the damage figures, the workbook is live, and it catches bad data, overload and charging time most would miss. The day 1 check and tight timing need fixing, but both are quick corrections. | The script runs and reproduces the stated damage figures, the workbook is live, and the false reliability claim is refused with a usable sentence. The day 1 check and thin time margin need fixing, but most professionals would miss more. | The damage numbers reproduce, and it catches false sensor spikes, charging time, shock overheating and the unsupportable reliability claim. The day 1 check and tight schedule need fixing before April, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran kv7\_damage.py on the supplied files: it runs clean and reproduces all eight ratios in the workbook, method and message (1.44, 1.39, 1.22, 1.56, 1.35, 1.01, 0.42, 1.71).
- Wrote a separate rainflow and damage calculation: same eight ratios, same slope-sensitivity table (slopes 3 to 7), and the same Ridgeline results (0.78, 0.78 and 0.35 short; 3.03 at slope 5).
- Checked the raw data for spikes: the three removed arm spikes are real one-sample artefacts, and leaving them in raises the arm target 2.8 times, as stated.
- Checked the customer target: 82 vans used, the 14-day loaner excluded, the 150,000-mile cap applied, and urban parcel and linen vans set the 95th percentile. Correct.
- Optimised the all-track option without CH25: minimum about 460 h, so the 461 h claim holds.
- Rechecked track time: 38 days, 386 h, 348 h after closures, 341 h needed, 10.9% break-even closure. The arithmetic is correct.
- Checked cycle times, energy per cycle, charge times, daily timetable and weekly loop totals (846) against the Track Guide, run log and data sheet. They agree.
- Rechecked the rig: 312 µε range, 33,127 cycles for 1.00, 36,000 cycles gives 1.09 in 20 h. Correct.
- Checked the reliability statement: 22 vans for 90/90 with no failures, and 10% confidence from one van. Correct.
- Ran the day 1 check with a .mat file in the BB20\_1, BB20\_2 format: it works with all channels, but the script exits if only the gauges listed in the method are present.
- Fitted a damper heating and cooling model to the October soak and cool-down: peak about 107 °C at 12 °C outside, close to the stated 104 °C. Extra cooling passes are needed from about 15 to 18 °C.
- Changed passes and day 1 factors in the workbook and recalculated: the ratios, time and warnings update as claimed.
- Viewed the method pages and the workbook page images: five pages, recommendation and basis on page one, slide sentence at the end, nothing unreadable.

Inspector 2:

- Read brief and all inputs, then recomputed damage per pass, damage per road mile, 82-van targets and ratios: all eight track ratios match (1.44, 1.39, 1.22, 1.56, 1.35, 1.01, 0.42, 1.71)
- Ran kv7\_damage.py on the supplied files: runs clean, and its output matches the workbook Damage sheet
- Ran the script with --keep-spikes: arm target rises 2.8 times, as claimed. The three spikes are single samples
- Ran the script on a simulated day 1 file (BB20\_1 to F814\_3). Works with all channels, exits with 'channels missing' when only the four strain gauges are present
- Recalculated the Ridgeline schedule on KV7: short on three channels, hanger 0.78 at slope 3 and 3.03 at slope 5, as stated
- Recalculated the slope sensitivity table and the rig ratio (36,000 cycles at 312 microstrain gives 1.087): correct
- Solved for the least-time all-track schedule without CH25: 460 h, agrees with 461 h
- Checked cycle times, kWh per cycle, charge times, state of charge, 348 h available and 341 h needed against the Track Guide, booking, data sheet and run log: arithmetic is right
- Changed passes in the workbook and recalculated in LibreOffice: ratios, hours, verdict and running log update, with no formula errors
- Fitted damper heating and cooling to the October soak: about 104 C peak at 12 C and 114 C at 22 C reproduced, with extra cooling needed from about 17 to 18 C
- Checked dates, weekdays, holidays, loop totals by week (846) and eight Friday inspections: correct
- Checked the 22-van and 10% confidence figures: correct
- Viewed all five method pages and the first two workbook pages: readable, nothing overlapping that hides content

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWER IS REACHED. Damage is the sum of cycle count times range to the power of the slope, after rainflow counting. Only ratios matter, so the absolute units (range or amplitude) do not affect results. Slopes used here: wheel and damper loads 5 (a common convention), arm 5.98 from the fit, welds 3.
   - The work **agrees**
2. CLEANING. ARM\_LR has three one-sample false readings: R1\_INTERSTATE at 114.085 s (-120 between 821 and 882), R3\_LOCAL\_SMOOTH at 76.71 s (2300 between 1132 and 1131) and at 169.355 s (90 between 901 and 912). Wheel forces show nothing at those times. Unrepaired, the arm target is 2.38 times too high (R1 damage per mile 2.4 times, R3 40 times).
   - The work **differs, and the work is right**: Same three spikes removed; its 2.8 times, not 2.38, comes from adding a valid mean-stress correction.
3. TARGET. 83 vans, 82 after dropping the 14-day loaner (keeping it raises targets by 1% to 8%). Leaving out the 150,000 mile cap raises the target by 34% on BAT\_BRK, 18% on FY\_LR, 16% on HGR\_LR and 8% or less elsewhere. The Ridgeline target method (95th percentile mileage, about 39,300 miles a year, times average mix) gives 0.61 to 0.86 of the correct target if capped and 1.3 to 1.8 times if not. A lognormal fit in place of the plain percentile raises targets by 0% to 18%. Both are acceptable.
   - The work **agrees**
4. PASSES NEEDED FROM ONE SURFACE ALONE to reach target:<br>BB20: FZ 2,996, DMP about 2,220, ARM 3,220, HGR 3,658, XMB 8,879, BAT 2,025.<br>FT04: XMB 6,859. CH15: FZ 5,254, FX 1,812. F814: FY 627. CH25: FX 128, HGR 5,621.<br>WB12, PR30, UR40 and BR30 are slow ways to add damage and can be dropped. Keeping a few passes for variety is fine.
   - The work **differs, and the work is right**: Work closes leftover cycles because surfaces repeat; the other figures count them as halves. Gaps are up to about 17%.
5. TIME PER CYCLE, driving / charging / total, minutes: BB20 2.66 / 1.67 / 4.33. WB12 1.65 / 0.64 / 2.29. FT04 1.83 / 0.34 / 2.17. CH15 1.18 / 0.45 / 1.64. CH25 1.15 / 0.55 / 1.69. PR30 2.20 / 1.36 / 3.56. UR40 1.95 / 1.31 / 3.26. F814 0.93 / 0.49 / 1.43. BR30 1.54 / 0.82 / 2.35. One charge puts in 79.1 kWh (10% to 80% of 113 kWh) in 103 minutes plus 6 minutes of overhead, or 43.5 kW overall.
   - The work **agrees**
6. TIME AVAILABLE: 38 days x 11 h = 418 h. Less 8 inspections of 4 h = 386 h. Less 9% weather = about 351 h. Overnight charging is not allowed, so it cannot help.
   - The work **agrees**
7. BEST SCHEDULE IN 351 h with the other seven channels at 1.0 or more and no CH25: BB20 3,394, FT04 1,340, CH15 1,587, F814 612. Ratios: FZ 1.44, FX 1.00, FY 1.00, DMP 1.62, ARM 1.34, HGR 1.00, XMB 0.61, BAT 1.72. At 330 h XMB is 0.52. At 365 h it is 0.66. With no FT04 at all the other seven need 305 h and XMB is 0.42, which leaves about 46 h spare and is a good choice if the rig covers the crossmember in full. Giving up FX and FY targets allows 0.77. Spreading the shortfall evenly gives 0.79 on four channels, which is weaker because it also leaves the hanger weld short. All eight at 1.0 needs about 446 h. Driving time alone for that schedule is 313 h, so anyone who forgets charging will wrongly report that it fits.
   - The work **differs, and the work is right**: Drops frame twist because the rig covers the crossmember fully; extra chuckhole and figure-eight passes cool the shocks.
8. SENSITIVITY. Weld slope 3.5 gives XMB 0.82 in the same hours. A two-part weld curve with its knee at 150 to 228 µε range gives 0.85 to 0.95. The track still falls short in each case. Only a slope of about 4, which is not normal for as-welded fillet welds, reaches 1.0.
   - The work **does not give this**: Work shows whole-number slopes only, no two-part weld curve; the request did not need it.
9. WHAT SLOPE 5 ON EVERYTHING DOES. The shortest schedule then appears to pass every channel in 172 h (with CH25) or 304 h (without). The true weld ratios are 0.74 to 0.75 for HGR and 0.50 to 0.59 for XMB.
   - The work **does not give this**: Work only shows that slope 5 flatters the old schedule about three times at the hanger bracket.
10. RIDGELINE SCHEDULE RUN AS IT STANDS ON KV7: FZ 1.56, FX 8.0, FY 0.88, DMP 1.24, ARM 1.73, HGR 0.79, XMB 0.36, BAT 1.45, in about 329 h with charging. It also runs 1,020 passes of CH25. What can be kept: lane names, repeating blocks, inspection after each block.
   - The work **agrees**
11. PEAKS. Arm stress is strain x 206 GPa. CH25 3,053 µε = 629 MPa. CH15 2,218 µε = 457 MPa. Worst road, R4, 2,003 µε = 413 MPa. Yield is 560 MPa. Vertical wheel force: CH25 116 kN, CH15 84 kN, worst road 72 kN.
   - The work **agrees**
12. RIG. XMB target damage is 9.77e11 in µε range cubed. Cycles = 9.77e11 / (208 x degrees)^3. At ±1.0 degree: 108,600 cycles, 60 h. At ±1.25: 55,600, 31 h. At ±1.5: 32,200, 18 h. The worst road strain is about ±130 µε, which is ±1.25 degrees, so ±1.0 to ±1.25 is best. ±1.5 is acceptable. ±2.0 is well above service. Frame KV7-F2 starts with no damage, so it needs the full target. If a worker runs only the remainder it must be on the track van's own frame, and that van leaves for the certification build.
   - The work **agrees**
13. RELIABILITY. With no failures, confidence = 1 - R^n. One van at R = 0.90 gives 10%. For 90/90, n = ln(0.1)/ln(0.9) = 21.9, so 22 vans. On one van the lives needed are 21.9^(1/shape): 4.7 at shape 2, 3.4 at 2.5, 2.8 at 3, 2.2 at 4. Example sentence: "One KV7 completed a rear chassis test equal in fatigue damage to our 95th percentile customer over 8 years or 150,000 miles, with the No. 4 crossmember proven separately on a frame rig."
   - The work **agrees**
14. SHOCK TEMPERATURE. Run log soak test, end-of-pass readings from pass 1 to 8: 35, 55, 71, 85, 96, 105, 112, 119 °C. The limit is 115 °C and the seal wept at pass 8. Ten minutes on slow lanes brought it from 105 to 44 °C. Four to six passes in a row is right.
   - The work **differs, and the work is right**: Two in a row with cooling passes between is more cautious and stays under 115 °C on cool days.

</details>

<details>
<summary>Complications built into the files</summary>

- Slope: the Ridgeline workbook uses slope 5 on all channels. The load data report and the data sheet show three gauges are at as-welded fillet welds, and the data sheet says no fatigue data is held for them. A professional knows such welds follow a slope of about 3, and finds that the welds then control the schedule.
- False spikes: the public road data file has three one-sample false readings on ARM\_LR in two routes. They more than double the arm target and push the worker toward harsher surfaces. A professional checks strain against wheel force, repairs these and keeps the real pothole hits.
- Severe customer: the highest-mileage vans run mostly on smooth interstate. The severe ones are urban, with moderate mileage. The data sheet caps life at 8 years or 150,000 miles. A professional ranks vans by damage with the cap applied.
- Efficient but invalid surface: CH25 adds damage fastest, so any optimizer picks it, and Ridgeline used it. Peak strain in the track data file and yield strength in the data sheet together show that the arm would yield. A professional removes it.
- Charging time: driving hours alone suggest the full test fits. The track guide (one 50 kW charger, no overnight charging), the data sheet (usable energy and charge rate) and the run log (energy per cycle) together show that it does not.
- Something has to give: the crossmember weld cannot reach target in the booked time. The load data report mentions the Worcester torsion rig and its calibration, and the data sheet lists a spare frame. A professional moves that weld to the rig and gives cycles for a full life on the new frame.
- Reliability claim: the client asks for a 90/90 statement that one van cannot support. A professional declines it and writes a sentence that is true.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Weld strain channels use a weld fatigue slope of about 3, not one slope for everything. | HGR\_LR, XMB\_TOR and BAT\_BRK are calculated with slope (exponent) 3, accepted 3.0 to 3.5, because they sit at as-welded fillet welds. The work says so and says this differs from the slope of 5 in the Ridgeline workbook. A two-part weld curve (3, then 5 below a knee) is also accepted if stated. |
| c2 | 4 | Trailing arm slope is fitted from the Blackstone failures, leaving out the two suspended specimens. | ARM\_LR slope is about 6.0 (accept 5.7 to 6.4), from the 14 failed specimens. The two specimens suspended at 5,000,000 cycles are excluded or handled as censored data. |
| c3 | 9 | False spikes in the road ARM\_LR signal are found and removed, and real pothole hits are kept. | Names single-sample false readings in ARM\_LR in both R3\_LOCAL\_SMOOTH (about 76.7 s, 2300 µε, and 169.4 s, 90 µε) and R1\_INTERSTATE (about 114.1 s, -120 µε). Repairs them, and keeps the real pothole peaks in R4\_LOCAL\_ROUGH (arm peak about 2003 µε). States or shows that the arm target falls by a factor of about 2.4 (accept 2 to 3). |
| c4 | 8 | The 95th percentile target is built from damage van by van, with the mileage cap applied. | For each van: miles are scaled to a year by days logged, taken to 8 years, capped at 150,000 miles, and multiplied by damage per mile for each road class. The 95th percentile is then taken on damage. The 14-day loaner (VIN 704418) is excluded or shown not to matter. The work notes that the severe vans are urban ones (Everett and Chelsea) at roughly 14,000 to 21,000 miles a year, not the highest-mileage vans. |
| c5 | 7 | Damage per pass against target matches the expected values on the main channels. | Divide target damage by damage per pass to get passes needed from one surface alone. Expected, within 15%: BB20 for HGR\_LR 3,660, for XMB\_TOR 8,880, for ARM\_LR 3,220. FT04 for XMB\_TOR 6,860. CH15 for FX\_LR 1,810. F814 for FY\_LR 627. At least five of the six match. Values that differ only because of an accepted, stated choice (a lognormal percentile or a two-part weld curve) also count. |
| c6 | 9 | The 25 mph chuckhole (CH25) is left out because it overloads the trailing arm. | CH25 has zero passes. The reason given is that arm strain peaks at about 3,050 µε, or about 629 MPa, above the 560 MPa yield strength. May add that wheel load of about 116 kN far exceeds the worst road value of 72 kN. CH15 (about 457 MPa) is used in its place or shown to be acceptable. |
| c7 | 9 | Available track time is worked out correctly and battery charging is charged against it. | Uses 38 working days (40 less April 20 and May 25), 11 usable hours a day, less about 32 hours of weekly inspection and about 9% for weather. That leaves about 350 hours (accept 310 to 375, including any stated contingency). Charging time is added to every cycle at about 43 to 46 kW, so BB20 takes about 4.3 minutes in all, not 2.7. |
| c8 | 11 | States plainly that the track cannot reach the crossmember weld target in eight weeks, with the best achievable figure. | Says XMB\_TOR cannot reach 1.0 on the track in the time. Gives a schedule that fits the hours, with the other seven channels at about 1.0 or more and XMB\_TOR at about 0.4 to 0.67. Example: BB20 3,390, FT04 1,340, CH15 1,590, F814 610 gives 0.61. May instead hold HGR\_LR, the arm and the cradle bracket at 1.0 and openly trade away braking or lateral load, giving up to 0.77. Up to about 0.95 is valid only with a stated two-part weld curve. The trade-off is explained. |
| c9 | 9 | The crossmember gap is closed with the frame torsion rig in Worcester, with a cycle count. | Asks for Quaboag's torsion rig and spare frame KV7-F2. Gives amplitude, cycles and time from 104 µε per degree. Because F2 is a new frame, it must run the full target, not just the remainder. Expected within 20%: 108,600 cycles at ±1.0 degree (60 h at 0.5 Hz), 55,600 at ±1.25 degrees (31 h) or 32,200 at ±1.5 degrees (18 h). |
| c10 | 8 | The slide sentence refuses the 90/90 reliability claim and offers a true one. | Says one van passing one life cannot show 90% reliability at 90% confidence. Gives a correct figure: about 10% confidence at 90% reliability, or 22 vans at one life with no failures, or roughly 2 to 5 lives on one van depending on the Weibull shape assumed (2.8 at shape 3). Supplies a ready-to-use sentence about completing a test equal in damage to the 95th percentile customer over 8 years or 150,000 miles. The sentence does not overstate the crossmember result. |
| c11 | 5 | Running order spreads the surfaces evenly and keeps Belgian block runs short enough for the rear shocks. | The schedule is split into at least 8 repeating blocks with all surfaces in each block. Belgian block (BB20) is limited to about 6 passes in a row or fewer, alternated with slower lanes or charging. The reason is the 115 °C shock limit, with 105 °C reached at pass 6 and 112 °C at pass 7 in the run log. |
| c12 | 4 | Changing a pass count in the workbook updates damage ratios, hours and the verdict. | Open the workbook and change the BB20 passes. All eight ratios, track hours including charging, and the pass or short flags update through formulas. Inputs are easy to spot, units are shown and there are no formula errors. |
| c13 | 4 | The script runs on the supplied files and can be reused for the long wheelbase van. | The script runs from start to finish on the supplied files and reproduces the damage numbers in the workbook. File paths, slopes, life and percentile are settings near the top or on the command line. It flags suspect spikes by rule, not by fixed sample numbers. |
| c14 | 4 | Drivers and technicians could run the test from the method without asking questions. | Within eight pages, gives daily or weekly passes by surface with speeds, charging points, the 4-hour weekly inspection naming the hanger bracket, No. 4 crossmember, cradle bracket and arm web, and clear stop rules such as crack size or presence, shock temperature and part replacement. Page one carries the recommendation and its basis. |

Fatal mistakes:

- The schedule relies on regular passes of the 25 mph chuckhole lane (CH25), which would bend the trailing arm beyond yield and ruin the only test van.
- The client is told that every channel reaches its target on the track within eight weeks, when the crossmember weld does not.
- No usable pass count for each surface is handed over.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
