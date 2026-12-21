# Write the cone seeder drive firmware module

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16476

> **O\*NET task:** Create embedded software design programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and unit test the C firmware module that gears a stepper-driven seed cone to a plot planter's ground wheel, following a requirements document and coding rules. |
|:---|:---|
| Employer (invented) | Neuse Valley Plot Equipment, Inc., Raleigh, NC |
| To hand over | C source module, C unit test file and test run output |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Andrew Morrison  
> **From:** Crystal Gonzalez  
> **Date:** Thursday, May 14, 2026  
> **Subject:** CS-400 cone drive module, handover
>
> Andrew,
>
> I transfer to the harvest equipment group on Monday, and the cone drive firmware for the CS-400 cone seeder passes to you. The requirements are approved and the interface is agreed, but I have not started the code. Please write the module and its unit tests.
>
> Please hand over three files:
>
> 1. `cone_drive.c`, the complete module, written to SRS-0417 Issue B and our coding rules, SWP-012.
> 2. `test_cone_drive.c`, the host unit tests, including the replay of the April 29 field log.
> 3. `test_results.txt`, the output of `make test` from the final code.
>
> Piotr Hudson will merge the module into the application firmware on Thursday, May 21. Robert Cooper and Mason Weaver have the bench rig reserved for the following day. Piotr builds against `cone_drive.h` and `bsp_cone.h` as they stand, so please leave both unchanged. He also handles the target build. You need only the host build.
>
> The folder contains:
>
> - `SRS-0417_cone_drive_module.docx`, the requirements
> - `SWP-012_C_coding_rules.pdf`
> - `CS-400_IO_and_scaling.xlsx`, with signal polarity, scaling and parameter ranges
> - `cone_drive.h` and `bsp_cone.h`
> - `nv_test.h` and `Makefile`, for the host tests
> - `field_log_2026-04-29.csv`, recorded by Mason on the test strip
>
> The SRS sets limits on how the cone must follow the ground wheel but does not prescribe a method. The choice of algorithm is yours. Please explain it in the file header, as SWP-012 requires, because Piotr will maintain the module after release.
>
> Thank you for taking this on.
>
> Crystal Gonzalez  
> Controls Engineering  
> Neuse Valley Plot Equipment, Inc., Raleigh, NC  
> c.gonzalez@neusevalleyplot.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CS-400\_IO\_and\_scaling.xlsx](inputs/CS-400_IO_and_scaling.xlsx) · Excel workbook, 12 KB
- [Makefile](inputs/Makefile) · file, 1 KB
- [SRS-0417\_cone\_drive\_module.docx](inputs/SRS-0417_cone_drive_module.docx) · Word document, 149 KB
- [SWP-012\_C\_coding\_rules.pdf](inputs/SWP-012_C_coding_rules.pdf) · PDF, 6 KB
- [bsp\_cone.h](inputs/bsp_cone.h) · H file, 2 KB
- [cone\_drive.h](inputs/cone_drive.h) · H file, 3 KB
- [field\_log\_2026-04-29.csv](inputs/field_log_2026-04-29.csv) · CSV table, 54 KB
- [nv\_test.h](inputs/nv_test.h) · H file, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cone\_drive.c](output/cone_drive.c) · C file, 20 KB
- [test\_cone\_drive.c](output/test_cone_drive.c) · C file, 56 KB
- [test\_results.txt](output/test_results.txt) · text, 2 KB

Covering note. The graders had it too.

> I've written the cone drive module and its unit tests. They build with the supplied Makefile without warnings, and all 49 tests pass. Nothing has run on the target yet.
>
> **Field log replay:** it gives 6 plots, 1 missed trip and exactly 16,000 steps in each plot. That matches Mason's notes in the log header. The largest lag was 147 steps.
>
> **Method:** each tick issues the largest step batch that still lets the cone ramp down and stop on the target. The cone therefore can't pass the target, even if the planter stops dead. The worst steady-speed lag up to 5,000 steps/s was 193 steps, against the limit of 320. The file header explains this for Piotr.
>
> **Please check these two readings of the SRS:**
> - **CD-22, homing stop:** I count the 180 steps from the cone position when the edge is first read, so that tick's own batch is included. The cone stops 180 to 199 steps into the 400-step flag. Counting from the next tick would add up to 20 steps.
> - **CD-11, motor enable delay:** the first step comes on the third tick after the one that follows `cone_drive_home()`. That is one tick more than the minimum, so task jitter can't cut the 20 ms short.
>
> **For Piotr:**
> - **RAM:** the module uses 60 bytes of static RAM when compiled for Cortex-M0+ with clang; the limit is 128.
> - **Timing:** each tick makes at most one 64-bit division. I expect it to be well inside 200 µs, but I have not measured it, so please check it on the target.
> - **Running the tests:** `field_log_2026-04-29.csv` must be in the same folder as the source.
>
> **For Robert and Mason:**
> - **Short plots:** at the log's speed of about 1.3 m/s, a 1,500 mm plot will raise the lag fault. The step rate limit allows only 1.125 m/s at that length.
> - **Lag at higher speed:** above 5,000 steps/s the lag grows to about 1,140 steps (7% of a revolution) at full rate, without a fault. The SRS sets no limit there.
> - **Lost steps:** the flag check can't see a loss of fewer than about 180 steps. Small losses add up from plot to plot until the cone leaves the flag or is homed again.
>
> I put "Issue A, 2026-05-14, A. Morrison" in both file headers, because SWP-012 requires an author. Please correct it if that should read differently. `cone_drive.h` and `bsp_cone.h` are unchanged.
>
> Files are in output/:
> - cone_drive.c
> - test_cone_drive.c
> - test_results.txt

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt it without warnings and all 49 tests passed, including the field log replay. The module follows the requirements and memory limit. The two known faults, a missing check call and an imprecise comment, change nothing in use.
- **Nothing** (counts). All three files are there. The code builds cleanly, all 49 tests pass when rerun, and the field log replay gives six exact plots. The two known slips are a missing extra check and a loose comment, and neither affects the machine.
- **Nothing**. The module builds cleanly, all 49 tests pass when rerun, and the field recording replays correctly with exact steps per plot. The two known slips, a missing extra check and a loose comment, change nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The test file says every test that runs the module ends with the standing safety-rule check. The power-up reset test never calls it, so a breach there would go unreported. Adding the call shows no hidden fault. *(fact or figure)*
2. A comment in the motion planner says the remaining distance only shrinks by steps already issued. During homing it drops to 180 steps when the flag is seen. The cone still stops safely, because it needs only 44 steps. *(reasoning or advice)*

The verdict: The module builds cleanly, passes all 49 tests and replays the field log correctly: six plots of exactly 16,000 steps and one missed trip. Only two explanatory comments are inaccurate, one on test coverage and one on homing; neither affects how the cone behaves.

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
| What it does best | The step planner always leaves room to stop on target, so every plot ends on exactly 16,000 steps within the acceleration limit. | The step planner guarantees the cone always stops exactly on target within its speed limits, and the file header explains why clearly. | The step planner always leaves room to ramp down, so the cone never overshoots, stops smoothly and issues exactly 16,000 steps per plot. |
| What holds it back | Small wording slips: one test skips the standing safety check the file promises, and one planner comment is untrue during homing. | One power-up test skips the safety-rule check the test header promises, and one planner comment is slightly inaccurate during homing. | Two small inaccuracies in the comments: one test skips the standing safety check, and a planner note is not true during homing. |
| Why this grade | The code builds cleanly under strict settings, all 49 tests pass when rerun, and the field recording gives six correct plots and one missed trip. The method is clearly explained, and the only flaws are harmless comments. | The module builds cleanly, its 49 tests pass, and the field log replay gives six exact plots. It avoids the subtle timing and stopping errors most engineers would leave in. Only two harmless documentation slips were found. | The code builds cleanly, meets every requirement, and passes 49 thorough tests including the field log replay, which I reproduced exactly. Most engineers would miss a timing or ramp-down edge case. The only flaws are harmless comments. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The code builds cleanly, all 49 tests pass again, and my own randomized runs found no broken motion limit or step count. The two confirmed faults are slightly inaccurate comments that change nothing the machine does.
- **Nothing** (counts). The module builds cleanly, passes all 49 tests when rerun, matches the field log and meets the written requirements. The two known faults are slightly overstated comments; neither changes how the cone behaves or what the tests prove.
- **Nothing**. The control code does what the requirements ask. It builds cleanly, and all 49 tests passed when I reran them, including the field log replay. The two known faults are slightly inaccurate comments that change nothing in use.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The test file's header says every test that runs the module ends with the full set of simulated-board checks. One test never makes them and another runs 50 more cycles after its last check. Adding the missing checks still gives 49 passes. *(wording)*
2. A comment in the step-planning code says the remaining distance only shrinks by the steps issued. During homing it drops at once to 180 steps when the flag is seen. The code still stops correctly, because 180 steps is ample room. *(wording)*

The verdict: The module meets the requirements: it builds cleanly, passes all 49 tests and replays the field log with exactly 16,000 steps in each of six plots. The only faults are two slightly inaccurate comments, which do not affect how it works.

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
| What it does best | The step planner always leaves room to stop on target, so the cone never overshoots and every plot gets exactly 16,000 steps. | The cone always keeps room to stop, so it never overshoots and every plot gets exactly 16,000 steps, proven by thorough tests. | The step planner always leaves room to ramp down, so the cone never overruns the target and every plot gets exactly 16,000 steps. |
| What holds it back | Two comments slightly overstate what the code and tests do, and tick timing on the real board is still unmeasured. | Two comments slightly overstate what the test checks and step planner do, and on-target timing is expected rather than measured. | A few comments overstate what the code and tests do, and the timing on the real board is expected rather than measured. |
| Why this grade | I rebuilt it without warnings and all 49 tests passed, including the field log replay. It meets the written requirements, explains its method for the maintainer and flags real field risks. The only slips are harmless comments. | It builds cleanly with the supplied files, passes all 49 tests, and reproduces the field log. The control method is sound and well explained, and the message flags real field risks. Only harmless comment slips were found. | I rebuilt it without warnings and got identical results: all 49 tests pass, and the field log replays correctly. It meets the tricky motion limits, explains its method, and warns colleagues about real field limits. The known slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built with the supplied Makefile: no warnings, 49 of 49 tests pass, and test\_results.txt matches the submitted file byte for byte.
- Built at -O0 with address and undefined-behaviour sanitizers, and at -O2 and -O3: all 49 tests pass, with no sanitizer reports.
- Traced CD-01 to CD-70 through the code: polarity, trip filter and origin, 250 ms solenoid, flag check in the second tick, stop ramp, faults and status all conform.
- Own simulator, sweeping plot length, calibration, offset from 100 mm and speed up to 5,000 steps/s: worst lag 193 (limit 320), cone never ahead, every plot exactly 16,000 steps, no rate breaches.
- Lag at full rate (12,000 steps/s, 5,000 mm plot): 1,143 steps and no fault, as the message says.
- 1,500 mm plot at 1.2 to 1.4 m/s raises the lag fault. At 1.15 m/s and below it does not. The warning in the message is correct.
- Enable delay: first step comes in the fourth tick after cone\_drive\_home(), as the message says.
- Compiled for Cortex-M0+ with clang: .bss is 60 bytes as stated, against a limit of 128.
- Field log parsed separately: 4,089 rows, and the trip edges, short bounces and mistaken press at 30,710 ms match the test's table. Replay gives 6 plots, 1 missed trip and 16,000 steps each.
- Changed eight module constants and lines one at a time. The tests caught every change that broke a requirement limit.
- SWP-012: no floating point, goto or function over 60 lines. Loops are bounded, at most one 64-bit division runs per tick, and file headers and the traceability table are present.

Inspector 2:

- Built with the supplied Makefile (-Werror): no warnings, 49 of 49 tests pass, and test\_results.txt is identical to the one handed in.
- Checked the code line by line against CD-01 to CD-70, the IO list polarities and the parameter limits: no departure found.
- Own simulator, 60,000 random configurations at up to 5,000 steps/s with offsets of 100 mm or more: worst lag 194 steps (limit 320), never ahead of the target, no CD-10 breach.
- Own simulator at 12,000 steps/s: lag stayed at or below 1,300 steps with no fault. A 1,500 mm plot at 1.3 m/s raises CONE\_FLT\_LAG, as the message says.
- Address and undefined-behaviour sanitizers on the module: clean.
- Field log parsed separately: 4,089 rows, 6 plot trips, 1 extra press at 30,710 ms, speed about 1.3 m/s. This agrees with the replay test.
- Compiled for Cortex-M0+ with clang: 60 bytes of static RAM, as claimed (limit 128).
- Coverage of cone\_drive.c: 100% of lines and branches. All 11 faults I put into the code were caught by the tests.
- SWP-012: no floating point, no function over 60 lines, one 64-bit division per tick, and the arithmetic in the overflow comments is correct.
- Message figures (193 and 1,140 step lags, 180 to 199 step homing stop, 1.125 m/s, enable delay) agree with the code and the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Field log replay (config 128342 / 5000 mm / 300 mm, cone homed first): 6 plots done, 1 missed trip (second press in plot 5), no fault, ends in READY.
   - The work **agrees**
2. Field log replay steps: exactly 16,000 in each plot, 96,000 in total (200 x 8 x 10 = 16,000 steps per cone revolution). A reference solution peaked at 45 steps per tick and 147 steps of lag.
   - The work **agrees**
3. Trips in the log are accepted at t = 3820, 8930, 13860, 18890, 28870 and 33920 ms, with origins 20 ms earlier (3800, 8910, 13840, 18870, 28850, 33900). Single low samples such as those at 13420 and 13820 ms are rejected. The 16-bit wheel counter wraps during plot 3 and the planter rolls back during plot 4, with no effect on the step total.
   - The work **agrees**
4. Target = floor((counts x 100000 - start\_offset\_mm x counts\_per\_100m) x 16000 / (plot\_length\_mm x counts\_per\_100m)), limited to 0..16000, from travel since the trip origin at its furthest point. It needs 64-bit intermediates and no floating point. The 16-bit count difference is taken as signed for wrap and reversal.
   - The work **agrees**
5. Motion limits hold together: issue the largest n not above previous + 6 or 120 whose braking sum n + (n-6) + (n-12) + ... does not exceed the present lag. This never passes the target, ends on 16,000 exactly, and gives a peak lag of about 186 steps at 5,000 steps/s (limit 320). Other methods that meet CD-10, CD-43 and CD-44 are equally valid.
   - The work **agrees**
6. Polarity from the IO list: trip low = pressed, index high = flag present, driver fault low = fault. Lag fault appears only when the demand stays above 12,000 steps/s, for example above 3.75 m/s on a 5 m plot or 1.125 m/s on a 1.5 m plot.
   - The work **agrees**
7. Homing from any position finishes 180 steps after the tick in which the leading edge is first seen, within the 400-step flag. With no flag, fault CONE\_FLT\_HOME comes after 17,600 steps. A cone that loses about 300 steps in a plot ends in CONE\_FLT\_INDEX with plots\_done unchanged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
