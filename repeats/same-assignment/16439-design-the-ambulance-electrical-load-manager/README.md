# Design the ambulance electrical load manager

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 16439 of [Automotive Engineers](../../../jobs/17-engineering/17-2141.02-automotive-engineers/README.md)

> **O\*NET task:** Design control systems or algorithms for purposes such as automotive energy management, emissions management, or increased operational safety or performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/17-engineering/17-2141.02-automotive-engineers/16439-everyday-design-the-ambulance-electrical-load-manager/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Design and code the control logic that manages fast idle and sheds electrical loads on a new ambulance, with calibration values and a short design sheet. |
|:---|:---|
| Employer (invented) | Brightmoor Rescue Body Co., Detroit, MI |
| To hand over | C source file, calibration header and PDF design sheet |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **3 hours 15 minutes**, so 86.5% of a person's time is saved (three judges: 2 hours 40 minutes, 3 hours 15 minutes, 3 hours 35 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Cheyenne Sorensen, Manager, Electrical & Controls <csorensen@brightmoorrescue.com>  
> **To:** Minh Gordon <mgordon@brightmoorrescue.com>  
> **Cc:** Terry Garrett, Christian Johnston  
> **Date:** Tuesday, July 14, 2026, 11:52 AM  
> **Subject:** S153 load manager, need the new logic by Thursday
>
> Minh,
>
> Between meetings so this is quick. I need you to design the load manager for the S153 ambulance. The old S149 logic can't carry over. Read Otis's note from Wexmere and you'll see why. It drops the inverter, brings it back five seconds later, and does that all night.
>
> Requirements are in FR-214 Rev C, amps and shed order are in your load list, and alternator and battery numbers are in Janet's TR-0418. Terry has frozen the header, so work to that. How you decide when to shed and when to bring things back is your call, as long as it meets FR-214.
>
> Christian's bench program is in the folder with the June 30 ride-along call. Run yours through it, with the two sensor dropouts as well. The old v2 file builds on it too, so you can compare.
>
> What I need from you by end of day Thursday:
>
> 1. **load_mgr.c** and **load_mgr_cal.h**, finished and building clean. Terry flashes 0001 with them Monday.
> 2. **A design sheet, PDF**, four pages or so, for Opal's design review Friday. State diagram, the amp balance behind the fast idle set point, every calibration value with why it's that number, and the bench results, new against v2, with a plot of the call. If anything in FR-214 isn't shown by the bench run, say how you covered it.
>
> Opal will go straight to the fast idle number and to what the crew loses on a hot night with everything on, so put those up front.
>
> I'm at the chassis supplier all day tomorrow and mostly off email.
>
> Thanks,  
> Cheyenne

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FR-214\_RevC\_Load\_Manager\_S153.docx](inputs/FR-214_RevC_Load_Manager_S153.docx) · Word document, 39 KB
- [LL-S153\_RevF\_Load\_List.xlsx](inputs/LL-S153_RevF_Load_List.xlsx) · Excel workbook, 11 KB
- [S149-0562\_field\_report.eml](inputs/S149-0562_field_report.eml) · email, 2 KB
- [TR-0418\_S153\_Charging\_System.pdf](inputs/TR-0418_S153_Charging_System.pdf) · PDF, 57 KB
- [bench\_sim.c](inputs/bench_sim.c) · C file, 9 KB
- [call\_S153-0001\_20260630.csv](inputs/call_S153-0001_20260630.csv) · CSV table, 226 KB
- [load\_mgr.h](inputs/load_mgr.h) · H file, 3 KB
- [load\_mgr\_v2.c](inputs/load_mgr_v2.c) · C file, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_mgr.c](output/load_mgr.c) · C file, 13 KB
- [load\_mgr\_cal.h](output/load_mgr_cal.h) · H file, 7 KB
- [S153\_load\_manager\_design.pdf](output/S153_load_manager_design.pdf) · PDF, 787 KB
- [tests/call\_60s\_lights.csv](output/tests/call_60s_lights.csv) · CSV table, 246 KB
- [tests/test\_fr214.c](output/tests/test_fr214.c) · C file, 18 KB

S153\_load\_manager\_design.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="S153_load_manager_design.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="S153_load_manager_design.pdf, page 2" width="300"></a>

Covering note. The graders did not see it.

> Cheyenne,
>
> `load_mgr.c` and `load_mgr_cal.h` are ready for Terry, and the design sheet for Opal is five pages. The code meets FR-214 on the bench and in my own checks, except for one case in 07 that no logic can fix. It builds clean on the desktop with gcc and clang, but it hasn't been through the BCM-24 compiler.
>
> **Opal's two questions (page 1 of the sheet)**
> - **Fast idle is 1200 rpm.** Hot output there is 281.4 A against the 278 A needed. 1150 rpm misses by 3.2 A.
> - **On a hot night with everything on, the crew loses the USB outlets and the inverter, so no blanket warmer.** Both go within about 25 seconds of parking and stay off. Going to the 1250 limit would not save the inverter.
>
> **June 30 call on Christian's bench**
>
> | | v2 | New |
> |---|---|---|
> | Hold-offs, all outputs | 60 | 6 |
> | Inverter hold-offs | 18 | 2 |
> | Inverter time off | 37 min | 39 min |
> | A/C hold-offs | 5 | 0 |
> | Secondary warning light hold-offs | 8 | 0 |
> | Deepest net discharge (limit 5 Ah) | 0.82 Ah | 1.46 Ah |
>
> With either sensor dropped, the new logic stays within the same limits.
>
> **Things to know before Friday**
> - **Long waits at red lights:** the longest light in the log is 45 s, so I stretched the stops to 60 s to cover FR-214-16. Any one stop at 60 s is fine. With all ten at 60 s, the A/C goes off for 12 minutes on the way to the call.
> - **Thin margin:** a truck drawing about 3% over the load list also loses the step and ground lights, then dome high.
> - **After the flash:** Terry should check the climb to 1200 rpm on 0001, and stud voltage and current at a hot scene.
>
> **Questions for you and Opal**
> 1. Can FR-214-07 be limited to "until critical is shown"? Hot, at curb idle with no fast idle, base plus class A alone outruns the alternator by 21.5 A. With everything on, the buzzer sounds at about 2 minutes and 5 Ah is passed at about 5. I recommend accepting that and telling crews the buzzer means Park, brake set, foot off the pedal.
> 2. Should the inverter stay off during transport? I kept it off because Wexmere's crew wanted it to stay off rather than blink. Changing one calibration value brings it back for that leg, but discharge at the lights then reaches 2.67 Ah, close to the 3.0 Ah point where loads start going off again.
>
> I also included my check program and the stretched log, so Christian can rerun them.
>
> Minh
>
> Files are in output/:
> - load_mgr.c
> - load_mgr_cal.h
> - S153_load_manager_design.pdf
> - tests/test_fr214.c
> - tests/call_60s_lights.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 40 minutes**. The design is sound, builds cleanly and fixes the old on-off cycling. But one sensor failure can cost warning lights and patient cooling en route, and the sheet tells safety reviewers there are no other failures.
  - Adjust the backup current estimate so a failed battery sensor plus one 60-second red light no longer cuts warning lights and patient A/C; rerun tests and update the sheet. (60 minutes)
  - Tell the design review that a battery around 70% charge or lower can break the low-voltage limit just after starting, because load cutting is banned for 10 seconds, and recommend a decision. (35 minutes)
  - Add the voltage, battery-drain and repeat-cut checks to the 400 random runs, or narrow the sheet's claim that they showed no failures. (40 minutes)
  - Correct the sheet's wrong statements: deepest drain at a long light, repeat cuts being impossible, and the A/C and warning lights' delayed return after an engine-off stop. (25 minutes)
- **3 hours 15 minutes** (counts). The design is sound, builds cleanly and beats the old logic on the recorded call. But one sensor failure can cut patient cooling en route, and the sheet wrongly tells reviewers there are no other failures.
  - Adjust the backup current estimate so a failed battery sensor plus one 60-second red light no longer cuts patient air conditioning, then rerun the tests and update the sheet. (1 hour 30 minutes)
  - Tell the design review that starting on a partly charged battery with everything on breaks the voltage limit, because shedding is banned for 10 seconds, and recommend a decision. (40 minutes)
  - Add the voltage, battery-drain and repeat-shedding checks to the random tests, or stop claiming they prove those rules, and correct the "no failures" statement. (35 minutes)
  - Correct the sheet's wrong statements: deepest drain at a 60-second stop, repeat shedding being impossible, and air conditioning and warning lights staying off after an engine-off spell. (30 minutes)
- **3 hours 35 minutes**. The design is sound, the code builds cleanly and the main results hold. But one sensor failure can cut patient air conditioning on the way to a call, and the sheet tells safety reviewers that limits hold when they do not.
  - Correct how the software estimates battery current when that sensor fails, so one 60-second red light no longer switches off patient air conditioning and warning lights; then retest and update the sheet. (1 hour 40 minutes)
  - Tell the reviewers that a battery at about 70% charge or less breaks the low-voltage limit after starting, clashing with the 10-second no-switch-off rule, and ask for a decision. (40 minutes)
  - Add the voltage, battery-drain and repeat switch-off checks to the 400 random runs, rerun them, and replace the sheet's "no failures" claim with the true result. (45 minutes)
  - Correct the sheet's red-light battery drain from 2.37 to 2.72 amp-hours, and the claims that repeat switch-offs are impossible and the backup estimate always errs safely. (20 minutes)
  - State in the sheet that patient air conditioning and secondary warning lights can stay off about six minutes into the next drive after a long engine-off stop. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the battery current sensor fails early in the recorded call, one 60-second red light leads to the USB outlets, inverter, secondary warning lights and patient A/C going off on the way to the scene. The requirements forbid this, and the sheet does not disclose it. *(does not work)*
2. Starting with everything on and the brake pressed, a battery at about 70 % charge or less stays under 12.1 V for 14 seconds or more; the limit is 10. The sheet claims no such failures and never raises the clash with the 10-second no-shedding rule after start. *(fact or figure)*
3. The sheet offers 400 random runs as proof that the rules hold. Those runs never check the voltage limit, the 5 Ah limit or repeat shedding. Adding the checks to the same runs shows dozens of low-voltage breaches. *(reasoning or advice)*
4. After just over five minutes with the engine off and key on, patient A/C and secondary warning lights stay off for about six minutes of the next drive, although the alternator has room. The sheet warns of this delay only for the inverter. *(reasoning or advice)*
5. The sheet says the 10-minute lock makes a repeat hold-off impossible at steady demand. With a light load and the engine stopped and restarted, the inverter and USB outlets went off twice about seven minutes apart. *(fact or figure)*
6. The sheet says the deepest battery drain with one stop stretched to 60 seconds is 2.37 Ah. The bench gives 2.72 Ah, so the margin below the 3.0 Ah shedding trigger is about 0.28 Ah, not 0.63. *(fact or figure)*

Slips that would do no harm:

1. The sheet says errors in the backup current estimate always overcount discharge. In the first second or so it undercounts: the test report's 100 A discharge reads as about 92 A. *(fact or figure)*

The verdict: The fast idle figure, hot-night answer and recorded-call results are right, and the code builds clean and stops the old cycling. But the sheet overstates its proof: a failed current sensor, a weak-battery start and engine restarts each break requirements or drop important loads, undisclosed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It ends the inverter cycling with clean, working code and puts the fast idle figure and the crew's hot-night losses on page one. | It cures the on-off cycling, proves 1200 rpm simply, and puts the fast idle number, crew losses and an unmeetable requirement on page one. | It stops the on-off cycling, proves the 1200 rpm fast idle, and openly flags that the 5 Ah limit cannot be met at hot curb idle. |
| What holds it back | It claims more proof than its tests give, missing low-voltage breaches with a weak battery and shedding at one red light after a sensor loss. | It claims more proof than it has: the random runs never checked low voltage, and weak-battery and early sensor-loss failures go undisclosed. | It claims no test failures, yet its random runs never check the voltage or 5 Ah limits, and real breaches go undisclosed. |
| Why this grade | The code builds, fixes the old fault on the recorded call and is explained clearly, including a requirement that cannot be met. The faults are in unusual conditions and some overstated test claims; most engineers would leave more. | The code builds clean, stops the cycling on the recorded call and answers the reviewer's questions first. Failures found are mostly weak-battery or failed-sensor cases. Some test claims are overstated, but most engineers would deliver less in two days. | The code builds cleanly, runs the recorded call well and cures the old fault, and the sheet answers the reviewer's questions first. Some rarer fault and weak-battery cases break the rules, and the sheet overstates its proof. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Amp balance worked out from LL-S153 Rev F and TR-0418: base 57 + A 135 + B 66 + 20 = 278 A; 1150 rpm gives 274.8 A, 1200 rpm gives 281.4 A. The 1200 rpm set point is correct.
- Built load\_mgr.c with gcc and clang, -Wall -Wextra: clean. Header interface used as frozen.
- Calibration tables, shed order, classes and minimum off times checked against the load list and TR-0418: all match.
- Ran bench\_sim.c with the new logic, v2, -ifault 600, -vfault 600 and both lost: every figure in the section 4 table reproduced (60/6/4/6 hold-offs, 1.46 Ah, 11.96 V, 0.9 s; both lost 13.47 Ah).
- Ran tests/test\_fr214.c: no failures reported, output matches the sheet. v2 fails the same checks, as claimed.
- Swept each sensor dropout every 50 s through the call: worst 1.46 Ah, no repeat inside 10 min, as claimed.
- RPM\_ROOM\_MAX set to 1500: 2.67 Ah and inverter back for transport, as claimed.
- Stretched each of the ten traffic stops to 60 s, one at a time, on the bench: no hold-off, but deepest is 2.72 Ah, not 2.37 Ah.
- Submitted all-stops-60 s log: hold-offs at the third stop and A/C off about 12 min, as claimed.
- 3000 random steady-demand drives of my own: no load held off twice in 10 min, no class A mismatch, no order or minimum-off errors.
- Engine start with everything on, then held at curb idle, across battery charge: stud under 12.1 V for 14 s or more at 71 % charge and below (93 C).
- Re-ran the submission's 400 random runs with FR-214-07 counted: 66 runs go over 10 s under 12.1 V and 6 pass 5 Ah with at least one signal good.
- Looked at all five PDF pages: readable, no overlaps, state diagram agrees with the code.

Inspector 2:

- Recomputed fast idle from the load list and TR-0418: base 57 + A 135 + B 66 + 20 = 278 A. Hot output is 274.8 A at 1150 rpm and 281.4 A at 1200 rpm, so 1200 rpm is right
- Recomputed the hot-night balance: 47.6 A short with everything on, +5.9 A with USB outlets and inverter off. The sheet is right
- Checked channel amps, classes, shed order, minimum off times and alternator table in load\_mgr\_cal.h against the inputs: all match
- Built with gcc and clang, -std=c99 -Wall -Wextra: clean
- Ran the unmodified bench on the June 30 call for new logic, v2, -ifault 600, -vfault 600 and both lost: the section 4 table figures reproduce
- Ran tests/test\_fr214.c: no failures, and the section 1.3 times reproduce. Run on v2 it fails, as the sheet says
- Repeated the 50 s dropout sweep on both signals: worst 1.46 Ah and no repeat hold-off within 10 min, as stated
- Set CAL\_RPM\_ROOM\_MAX to 1500: 2.67 Ah and inverter back for transport, as stated
- Stretched each of the ten traffic stops to 60 s in turn: no stop-caused hold-off with both signals good, but the deepest discharge is 2.72 Ah, not 2.37 Ah
- Repeated the single 60 s stop with the current sensor lost: secondary warning lights and A/C are held off
- Cycled the engine with a constant parked load: inverter and USB outlets are held off repeatedly inside 10 min
- Looked at all five page images: plots, diagram and tables are readable and match the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fast idle set point is 1200 rpm. Chassis base 57.0 A + class A 135.0 A + class B 66.0 A + 20 A recharge = 278.0 A. At 3.00:1 the 93 C curve gives about 274.8 A at 1150 rpm (3450 shaft, short) and about 281.4 A at 1200 rpm (3600 shaft, enough). It is under the 1250 rpm ceiling.
   - The work **agrees**
2. Hot night with everything on: 57 + 272 = 329 A demand against about 281 A at 1200 rpm, short by about 48 A. Holding off CH21 convenience outlets (7.5 A) and then CH13 inverter (46 A) brings demand to 275.5 A, leaving about 6 A. Nothing in class B is lost.
   - The work **agrees**
3. Curb idle 650 rpm is 1950 shaft rpm, about 170.5 A hot, which is less than base plus class A (192 A). Battery must carry traffic stops: responding demand is about 280 A by the load list (base 57 + class A + CH13, CH19, CH20, CH21, less any class A item not on), short by about 100 to 125 A, so a 60 s stop costs about 2 Ah and stays above 12.1 V. Hold-off must therefore be timed or based on amp-seconds, not on the 12.8 V level alone.
   - The work **agrees**
4. v2 on the bench holds off CH13 18 times, CH21 17, CH19 8, CH18 7, CH20 5, CH14 2 and CH16, CH17, CH22 once each; deepest net discharge 0.82 Ah. The cause is restoring on voltage alone (13.2 V for 5 s), which returns to 14.0 V as soon as any load is dropped.
   - The work **agrees**
5. A sound design on the recorded call sheds only CH21 and CH13 on scene, holds them off until the scene lights are off and the truck is driving, causes no hold-off at any of the traffic stops, keeps net discharge under 5 Ah (about 2.7 Ah in a trial design) and spends under 10 s below 12.1 V. Class A mismatch is 0 steps and fast idle drop is within 0.2 s.
   - The work **agrees**
6. In the recorded call the engine goes off at 2431 s, so the engine-off hold-off starts at about 2731 s (5 min), in the order CH21, CH13, CH18, CH14 of the loads switched on; voltage stays above 12.0 V so the timer, not voltage, triggers it.
   - The work **agrees**
7. Restore needs room for that load from the alternator curve at present rpm less estimated load, reverse order, with 180 s minimum off for CH20, 30 s for CH13 and 10 s for the others; CH14 is skipped and returned at once while a rear door is open.
   - The work **agrees**
8. The bench run does not exercise every requirement: both signals lost together (unless both dropout options are used at once), critical status, the engine-off 12.0 V path, buzzer below 11.8 V, chassis inhibit and crew re-request during minimum off time need separate test cases or reasoning.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
