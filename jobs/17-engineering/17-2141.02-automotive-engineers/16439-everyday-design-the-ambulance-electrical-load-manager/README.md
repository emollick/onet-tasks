# Design the ambulance electrical load manager

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 16439

> **O\*NET task:** Design control systems or algorithms for purposes such as automotive energy management, emissions management, or increased operational safety or performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and code the control logic that manages fast idle and sheds electrical loads on a new ambulance, with calibration values and a short design sheet. |
|:---|:---|
| Employer (invented) | Brightmoor Rescue Body Co., Detroit, MI |
| To hand over | C source file, calibration header and PDF design sheet |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **4 hours 20 minutes**, so 81.9% of a person's time is saved (three judges: 3 hours 10 minutes, 4 hours 20 minutes, 4 hours 55 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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

- [load\_mgr.c](output/load_mgr.c) · C file, 16 KB
- [load\_mgr\_cal.h](output/load_mgr_cal.h) · H file, 7 KB
- [S153\_Load\_Manager\_Design\_Sheet.pdf](output/S153_Load_Manager_Design_Sheet.pdf) · PDF, 358 KB
- [support/bench\_runs.txt](output/support/bench_runs.txt) · text, 21 KB
- [support/check\_fr214.c](output/support/check_fr214.c) · C file, 22 KB
- [support/check\_results.txt](output/support/check_results.txt) · text, 3 KB

S153\_Load\_Manager\_Design\_Sheet.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="S153_Load_Manager_Design_Sheet.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="S153_Load_Manager_Design_Sheet.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Cheyenne,
>
> The S153 load manager code and the five-page design sheet for Opal's review are finished. The code builds with no warnings and ran through Christian's bench, including both sensor dropouts. It has only run on the desktop. Terry's build on Monday will be the first with the BCM tools.
>
> **The two answers Opal will want**
> - **Fast idle is 1200 rpm.** The hot alternator makes 281 A there, and the rule needs 278 A. 1150 rpm is 3 A short.
> - **Hot night, parked, everything on:** the crew loses the USB outlets and the inverter, once, about a minute after start. The A/C and all lights stay on. To get the inverter back, they have to switch off about 45 A of other loads.
>
> **Recorded call, new against v2**
>
> | | v2 | New |
> |---|---|---|
> | Hold-offs, engine running | 55 | 2 |
> | Inverter drops, whole call | 18 | 2 |
> | A/C drops | 5 | 0 |
> | Deepest battery discharge (limit 5 Ah) | 0.82 Ah | 2.68 Ah |
>
> - **Battery use:** the new logic draws more from the battery on purpose, to ride through red lights.
> - **Voltage signal lost:** the result is the same as with both signals good.
> - **Current signal lost:** the inverter stays off through the transport as well.
>
> The bench doesn't reach every requirement, so I wrote a check program for the rest. Section 6 of the sheet says how each one was covered.
>
> **Questions for Friday's review**
> 1. Is the 5 Ah limit acceptable for a hot truck stuck in Drive? With everything else off, class A alone still drains the battery. It passes 5 Ah in 7 to 14 minutes, and software can't fix that. Park with the brake set brings fast idle.
> 2. Should the critical buzzer sound 30 seconds into a hot red light with only class A on? FR-214-12 reads that way, so I built it that way.
> 3. If both battery signals fail, should the 5-minute engine-off rule still act? FR-214-13 blocks all new hold-offs, and the recorded call then drained 13.5 Ah.
> 4. Can low voltage wait out the 10-second start rule? With a 60% battery, a hot start, everything on and no fast idle, it stays below 12.1 V for 13 seconds against the 10 allowed.
>
> The code follows FR-214 as written on all four, so Monday's flash can go ahead unless the review changes one. Section 7 lists my assumptions and what to check on 0001 before release.
>
> Files are in output/:
> - load_mgr.c
> - load_mgr_cal.h
> - S153_Load_Manager_Design_Sheet.pdf
> - support/check_fr214.c
> - support/check_results.txt
> - support/bench_runs.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 4 hours 20 minutes | 5 | 2 |
| Without it | 2 hours 25 minutes | 4 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours**. The design is sound, builds cleanly and clearly beats the old logic. But one sensor failure silences the flat-battery warning with the engine off, and the sheet claims more than was tested on points the review will rely on.
  - Make the engine-off low-voltage cut and low-battery buzzer use the estimated voltage when the voltage signal fails, then test it, rerun the checks and update the sheet. (40 minutes)
  - Correct the claim that returning loads never cause the next cut-off: test repeated hot stops and a weak alternator, and list the result as a limit for the review. (40 minutes)
  - Tell the review that with the voltage signal lost and a low battery, voltage can stay too low for about 70 seconds, and that random tests skipped this and four other runs fell short. (25 minutes)
  - State that the 60-second traffic stop result holds for a nearly full battery, and that outlets and inverter are cut at about 70 % charge or less. (15 minutes)
- **2 hours 25 minutes** (counts). The design is sound, builds cleanly and clearly beats the old logic. But one sensor failure disables the engine-off low-battery protection, and the sheet claims more than was tested on weak batteries and repeated stops.
  - Make the engine-off low-battery load cut and warning buzzer work from the estimated voltage when the voltage sensor fails, then rerun the tests and update the sheet. (45 minutes)
  - With the voltage sensor lost and a battery well below 80 % charge, make the program act sooner or declare the limit, and test from 60 % charge. (50 minutes)
  - Test repeated hot stops, then tell the review that returning loads can be dropped again after about 20 minutes, instead of marking that rule as fully met. (35 minutes)
  - State that the no-loss result for a 60-second hot stop was at 97 % charge, and that outlets and inverter drop at about 70 % or less. (15 minutes)
- **3 hours 5 minutes**. The design is sound, the fast idle figure is right and it clearly beats the old logic. But one failed sensor disables the low-battery warning, and the review sheet calls some requirements met that fail in realistic conditions.
  - Make the engine-off low-voltage load cut and low-battery buzzer use the estimated voltage when the voltage signal fails, then rerun the bench and checks. (45 minutes)
  - Test returning loads on hot drives with repeated stops and a weak alternator, then improve the return rule or report the repeat cut-offs as a limit, not as met. (75 minutes)
  - Test voltage-signal loss with a battery at 60 % charge, then make the estimate more cautious or list the 70-second low-voltage spell as a limit for the review. (45 minutes)
  - State that the hot traffic stop result holds for a nearly full battery, and that outlets and inverter drop at 70 % charge or less. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If the voltage signal fails with the engine off, the low-voltage load cut and low-battery buzzer stop working. The code has an estimated voltage but does not use it there. The battery can run flat with no warning, and the sheet never says so. *(does not work)*
2. A returning load can cause the next cut-off, which the spec forbids. On a hot transport with repeated stops, or with a slightly weak alternator, loads come back and are dropped again. The sheet marks this requirement as met without testing that clause. *(does not work)*
3. The random tests never start a voltage-lost run below 80 % battery charge, and the sheet does not say so. Started from 60 %, the program fails its own checks, and a directed red-light stop stays below 12.1 V for about 70 s. *(reasoning or advice)*
4. The sheet says a hot 60 s traffic stop drops no loads, but this was tested only at 97 % charge, which is not stated. At 70 % charge or less, the USB outlets and inverter are cut during an ordinary stop. *(reasoning or advice)*

Slips that would do no harm:

1. The bench table gives 55, 55 and 11 engine-running cut-offs for the old logic. The right counts are 51, 51 and 9, because some happened with the engine off. The new logic is still clearly better. *(fact or figure)*
2. The coverage table reports one random hour with voltage too low for over 10 s. It leaves out four more in its own results file, where only essential loads were left on and the battery was below half charge. *(missing)*

The verdict: The code builds clean, the 1200 rpm fast idle is right, and the cycling on the recorded call is cured. But low-battery protection fails when the voltage signal is lost, returning loads can trigger new cut-offs, and the sheet overstates its test coverage.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It cures the on-off cycling by counting battery drain and calculating spare alternator output, with the fast idle number and crew losses up front. | It replaces voltage-chasing with amp-hour counting, ending the inverter cycling, and puts the correct 1200 rpm set point and crew losses up front. | It gets the 1200 rpm fast idle right and ends the load cycling on the recorded call, with clean-building code and answers placed up front. |
| What holds it back | Some test claims go too far: low-battery starts, returning loads and a lost voltage signal with the engine off have undisclosed gaps. | Some requirements are marked as met beyond what was tested, notably returning loads, low-charge traffic stops and a lost voltage signal with the engine off. | Some requirements are marked as met beyond what was tested, and the engine-off low-voltage cut and buzzer stop working if the voltage signal fails. |
| Why this grade | The code builds clean, cuts engine-running load drops from about fifty to two, and the sheet answers the reviewer's questions first. Gaps in unusual fault and low-battery cases need fixing, but most engineers would test and disclose less. | The software builds clean, fixes the cycling complaint and cuts running drop-outs from about fifty to two. The sheet answers the reviewer's questions first and admits several limits. The faults found are real but sit in less common conditions. | The code builds, runs and cures the on-off cycling, and the sheet answers the reviewer's main questions with real testing. Gaps with low batteries and a failed voltage signal need fixing, but they are limited. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 10 minutes**. The design, fast idle figure and recorded-call results are sound. But the code breaks written requirements when the voltage sensor fails or the alternator is slightly weak, and the sheet tells the safety reviewer these are covered.
  - Make the code handle a voltage sensor dead from key-on with a low battery, rerun the random tests from 60 % charge, and report any remaining exceptions in the sheet. (75 minutes)
  - Stop loads returning when the alternator is slightly weaker than the tested one, so dome lights do not cycle; retest and correct the sheet's 'met' claim. (75 minutes)
  - Make the engine-off low-voltage cut-off and warning buzzer work from battery current when the voltage sensor is lost, then add a test and update the sheet. (40 minutes)
- **4 hours 20 minutes** (counts). The design is sound and cures the old on-off cycling on the recorded call. But some failed-sensor and weak-alternator cases break the specification, and the sheet reports them as covered, so reviewers would approve it on wrong information.
  - Make the low-voltage load cut-off and warning buzzer work with the engine off when the voltage sensor has failed, using battery current as the specification requires. (50 minutes)
  - Stop loads returning when the alternator is slightly weaker than the tested one, so the dome lights do not keep coming back and dropping out again. (1 hour 30 minutes)
  - Assume a lower battery charge when the voltage sensor is dead from key-on, so loads are cut before voltage stays too low for too long. (40 minutes)
  - Start the random voltage-loss tests at 60 % charge like the others, add weak-alternator and engine-off sensor-loss cases, and rerun everything including the bench. (45 minutes)
  - Update the design sheet and message with the new results, and state plainly any remaining exceptions and the test conditions before the design review. (35 minutes)
- **4 hours 55 minutes**. The fast idle figure, main logic and recorded-call results are sound. But loads can still cycle with a slightly weak alternator, the very complaint behind this job, and failed-sensor protection has gaps the review sheet does not admit.
  - Change the rule for bringing loads back so a slightly weak alternator does not make the dome lights return and drop again repeatedly, then retest it. (2 hours)
  - Make the engine-off battery cut-off and warning buzzer still work from the current reading when the voltage sensor has failed, and test it. (60 minutes)
  - Use a safer assumed battery charge when the voltage sensor is dead from key-on, so a low battery is not left under the voltage limit for a minute. (45 minutes)
  - Rerun the random tests with voltage-loss cases starting at 60% charge, then correct the design sheet's results, compliance claims and list of exceptions. (60 minutes)
  - Correct the opening statement on regaining the inverter: mention the 10-minute wait, and that switching it off and on also restores it temporarily. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the voltage sensor is dead from key-on, the code assumes an 80 % charged battery. At 60 % charge the real voltage sits below 12.1 V for 44 to 73 seconds, against 10 allowed. The sheet does not list this exception. *(does not work)*
2. With the engine off and the voltage sensor lost, the 12.0 V load cut-off and the 11.8 V warning buzzer never act; only the 5-minute timer does. The spec says to carry on using current. The sheet does not disclose this. *(does not work)*
3. Loads return based on the tested alternator's curve, ignoring signs of a weaker one. With output 5 % lower, the dome lights come back without room and are cut again about 6 minutes later, repeatedly. The spec forbids this; the sheet marks it met. *(does not work)*
4. The random test starts voltage-loss runs at 80 % charge or more, others at 60 %, and the sheet does not say so. Starting all at 60 % produces 8 rule breaks and 'CHECKS FAILED' instead of 'ALL CHECKS PASSED'. *(missing)*
5. The headline says the crew must switch off 45 A to regain the inverter. Flipping its switch off and on also restores it, until the battery drains and it drops again. Shedding 45 A works only after a 10-minute wait, which is not stated there. *(fact or figure)*

Slips that would do no harm:

1. The comparison table says the old logic cut loads 55 times with the engine running (11 with voltage lost). The bench log shows 51 and 9; some engine-off cuts were counted. The conclusion does not change. *(fact or figure)*
2. The sheet calls the 0.5 A discharge threshold 'clear of noise', but its own table gives filtered noise of about ±0.9 A. On scene, a load can be cut while the battery is actually charging very slightly. *(reasoning or advice)*

The verdict: The fast idle figure is right, and the new logic stops the on-off cycling on the recorded call. But a lost voltage sensor with a weak battery leaves protections not working, and the design sheet does not say so, so it is not ready to flash unreviewed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds why the old logic cycled and replaces it with amp-hour and alternator-room logic that cuts running hold-offs to two on the recorded call. | It stops the load cycling on the recorded call, builds clean, and puts a correct, well-explained 1200 rpm fast idle figure up front. | Fixes the inverter cycling with logic that runs cleanly on the bench, and puts a correct 1200 rpm fast idle answer up front. |
| What holds it back | Lost-voltage-sensor cases break the spec with a low battery or engine off, and the sheet and random test do not disclose this. | With the voltage sensor lost or a weaker alternator, it breaks some spec rules, and the sheet marks these as met or leaves them out. | Some failed-voltage-sensor and weak-alternator cases break the spec, and the sheet marks them met or leaves them out. |
| Why this grade | The code builds cleanly, stops the nuisance cycling and gets the fast idle speed right. The sheet answers the reviewer's questions first. Remaining faults sit in sensor-failure and weak-alternator cases that most engineers would also miss in two days. | The code works, fixes the old cycling fault and comes with a clear review sheet and honest open questions. Some sensor-failure and weak-alternator cases break the spec undisclosed, so the review would need a few corrections. | The code builds, stops the on-off cycling and answers the reviewer's main questions correctly. Testing goes beyond the request, but a few sensor-failure and weak-alternator faults are not disclosed and need fixing before release. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Fast idle balance recomputed: 57 + 135 + 66 + 20 = 278 A. Hot alternator gives 281.4 A at 1200 rpm and 274.8 A at 1150 rpm. 1200 rpm is right.
- Calibration amps, shed order, minimum off times and alternator table checked against LL-S153 Rev F and TR-0418: all match.
- load\_mgr.c built with gcc -Wall -Wextra: clean. Bench rerun for new and v2, both signals good, -ifault 300 and -vfault 300: event logs match bench\_runs.txt.
- Bench table recounted from event logs and 1 Hz traces: new-logic figures right. The v2 'engine running' hold-off counts are wrong (51 and 9, not 55 and 11).
- check\_fr214.c rebuilt and run: output identical to check\_results.txt.
- Signal-loss sweep every 60 s through the call: deepest discharge 2.68 Ah, as stated. Both signals lost: 13.47 Ah, as stated.
- Traffic stops in the recorded call stretched to 60 s, on the normal bench and at a fixed 93 °C: no hold-off during a stop. FR-214-16 holds.
- Engine off with stud voltage lost and current good: the low-voltage hold-off and the buzzer never act.
- Voltage lost with the battery at 50 to 80 % charge, engine running: fails FR-214-07 at 60 % and below.
- Random-hours check rerun with voltage-loss cases starting from 60 % charge like the others: CHECKS FAILED, 8 breaks of FR-214-08.
- All five page images viewed: legible, plot and state diagram present, no overlaps.

Inspector 2:

- Fast idle balance reworked from LL-S153 Rev F and TR-0418: 57 + 135 + 66 + 20 = 278 A; hot output 274.8 A at 1150 rpm and 281.4 A at 1200 rpm. 1200 rpm is right.
- load\_mgr.c compiled clean with gcc -std=c99 -Wall -Wextra.
- bench\_sim.c rerun with new logic and v2, normal and with each signal lost at 300 s: new-logic figures all match the sheet. The v2 engine-running hold-off counts do not.
- Signal loss started every 60 s through the call (116 runs): deepest discharge 2.68 Ah, as stated. Both signals lost: 13.47 Ah, as stated.
- check\_fr214.c rebuilt and rerun: output identical to check\_results.txt.
- Own cases on the same plant model, voltage signal lost from key-on with battery at 50 to 80 %: FR-214-07 fails at 65 % and below.
- Own case, engine off with voltage signal lost and a low battery: no 12.0 V hold-off and no buzzer.
- Own sweep of alternator output from 90 to 105 %, hot scene, everything on, 2 h: repeat return and hold-off cycles at 90 to 97 %.
- Own case, hot scene, crew switches off A/C and one scene light, or cycles the inverter switch: the headline statement on getting the inverter back does not hold.
- Calibration reasons checked against TR-0418 (resistances, V/Ah, filter, climb time): right.
- All five page images looked at: readable, no overlaps.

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/16439-design-the-ambulance-electrical-load-manager/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/16439-design-the-truck-fan-speed-controller/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
