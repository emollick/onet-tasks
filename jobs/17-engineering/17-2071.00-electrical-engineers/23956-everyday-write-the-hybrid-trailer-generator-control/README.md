# Write the hybrid trailer generator control module

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › everyday assignment for O\*NET task 23956

> **O\*NET task:** Develop software to control electrical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write and bench-test the C control module that starts the generator, charges the battery and sheds feeders on a hybrid power trailer for fire camps. |
|:---|:---|
| Employer (invented) | Lolo Ridge Mobile Power, Missoula, MT |
| To hand over | C source file and header, with bench log and summary CSVs |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Lolo Ridge Mobile Power, Missoula: Engineering Work Order**
>
> | | |
> |---|---|
> | WO | CF-2026-0418 |
> | Opened | Mon 14 Sep 2026, Fatima Stephens (Controls) |
> | Queue | Controls firmware |
> | Product | HPT-60 hybrid trailer, PCM-4 controller |
> | Type | New module |
> | Needed by | Thu 17 Sep, end of day |
>
> **Title:** Write genload, the generator and load management module for HPT-60
>
> **Description**
>
> The HPT-60 needs its generator start/stop, KG transfer, battery charge setpoint and feeder shedding code. Randy's functional description and signal list are both at rev C and the interface header is frozen, so please write the module to those.
>
> Put it in C as `genload.c`. Add your working data to `gl_t` in `genload.h` and leave the rest of the header as it is, because io_scan and the HMI already build against it.
>
> Run it on the host bench against all eight cases and fix whatever turns up. Don't change `bench.c` or the case file. If a case ends somewhere other than where the functional description says it should, the module is wrong.
>
> Jesse Lewis loads it on trailer HPT60-003 Friday morning for the yard test. Linh Taylor will compare the trailer against your bench log, so the log has to come from the code you hand in.
>
> **Attached**
>
> - `LRMP-FD-0612_rC_HPT-60_genload.docx`: functional description
> - `LRMP-SL-0612_rC_HPT-60_signals_setpoints.xlsx`: signals and setpoints
> - `genload.h`: interface
> - `bench.c`, `cases.csv`: host bench and cases. Build and run lines are at the top of `bench.c`
> - `camp_profile_2026-08-14.csv`: one day of feeder load from our loggers at Skookum Butte camp, PV scaled to the HPT-60 array. The bench reads it
> - `batt_heater.c`: released module, for house style only. It is not part of this build
>
> **Hand back**
>
> - `genload.c`
> - `genload.h`
> - `bench_log.csv` and `bench_summary.csv` from the final run
>
> Fatima Stephens  
> fstephens@loloridgemobile.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LRMP-FD-0612\_rC\_HPT-60\_genload.docx](inputs/LRMP-FD-0612_rC_HPT-60_genload.docx) · Word document, 169 KB
- [LRMP-SL-0612\_rC\_HPT-60\_signals\_setpoints.xlsx](inputs/LRMP-SL-0612_rC_HPT-60_signals_setpoints.xlsx) · Excel workbook, 12 KB
- [batt\_heater.c](inputs/batt_heater.c) · C file, 4 KB
- [bench.c](inputs/bench.c) · C file, 11 KB
- [camp\_profile\_2026-08-14.csv](inputs/camp_profile_2026-08-14.csv) · CSV table, 53 KB
- [cases.csv](inputs/cases.csv) · CSV table, 1 KB
- [genload.h](inputs/genload.h) · H file, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bench\_log.csv](output/bench_log.csv) · CSV table, 22 KB
- [bench\_summary.csv](output/bench_summary.csv) · CSV table, 1 KB
- [genload.c](output/genload.c) · C file, 25 KB
- [genload.h](output/genload.h) · H file, 7 KB

Covering note. The graders had it too.

> Fatima,
>
> `genload.c` is finished and all eight bench cases end where FD rev C says they should. It builds with no warnings, and the log and summary come from the code in this hand-off. In `genload.h` only `gl_t` changed. It is bigger now, so rebuild everything that includes the header before Jesse loads it.
>
> | Case | Ends | What the log shows |
> |---|---|---|
> | C1 | ONLINE | 4 starts: 2 day SOC, 1 top-up, 1 quiet-hour. 3 normal stops |
> | C2 | ONLINE | Overcrank after 3 tries. F4, F3 and F2 shed on SOC. After reset they restore in order at about 10 % SOC |
> | C3 | ONLINE | Load start on the second crank. F4 sheds 5 s after the extra 20 kW and returns at 18:29, when there is room |
> | C4 | OFF | Low oil trip 2.9 s after the pressure is lost, then reset |
> | C5 | LOCKOUT, 0x0080 | Sync timeout at 30 s, then full cooldown |
> | C6 | OFF | Welded KG keeps the engine running until it opens, then cooldown, lockout and reset |
> | C7 | ONLINE | First reset ignored, second accepted. Feeders return 30 s apart |
> | C8 | OFF | Quiet stop, HAND restart from cooldown, then AUTO stop after 45 min plus 60 s |
>
> Generator peaks above 48 kW (57.6 kW at worst, in C2) last 0.3 s or less, as FD section 9 expects. My own timing and random-input tests also pass. They caught one bug, now fixed: the module would not go to LOCKOUT while the E-stop was still pressed.
>
> **Two choices of mine for Randy to confirm**
> 1. **PCS setpoint limit:** `pcs_chg_kw` stops at ±60 kW, the range in the signal list. Linh will see this in one C3 row (t = 604.9 s), which shows -60.0 against a 66.2 kW load. KG is open there, so the PCS isn't using the value.
> 2. **KG closed in COOLDOWN:** the cooldown time doesn't run and fuel stays on until KG opens. FD 6.2 only says "cooldown stop", but 6.4 warns against cutting fuel with KG welded.
>
> **Two gaps in the FD, for Randy before Friday's test if possible**
> 1. **KG opens by itself while ONLINE:** there is no rule or fault bit for this. The module stays ONLINE with the engine running, `kg_cmd` on and no alarm, while the battery carries the camp.
> 2. **Engine trips with KG welded:** section 7 still counts the generator as available, so SOC shed stays off. In my test all four feeders were still on at 6 % SOC, and the BMS opens at 5 %.
>
> I built both as written. Jesse should watch for them in the yard, because the bench cases don't cover either one.
>
> The history line in `genload.c` has the WO number but no date or initials. Please add those at release.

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

- **Nothing**. The code builds without warnings, follows the functional description, and all eight test cases end where they should. Rerunning it reproduced the submitted logs exactly, and the frozen header was changed only where allowed.
- **Nothing** (counts). The control program follows the written rules, builds cleanly and leaves the fixed interface alone. Re-running the bench gave exactly the logs handed in, and all eight cases end where they should, so it can go on the trailer.
- **Nothing**. The code builds without warnings, follows the functional description and setpoint list, and all eight test cases end where they should. Rerunning it reproduces the supplied logs exactly, so it can be loaded for Friday's yard test.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The control code builds without warnings, matches every listed setpoint and ends all eight test cases where the specification says it should. Rerunning it reproduces the supplied logs exactly, and extra fault tests also behaved correctly. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | All eight bench cases end where the functional description says, and rebuilding the handed-in code reproduces the submitted log exactly. | All eight bench cases end where the description says, and the logs reproduce exactly from the code handed in. | All eight bench cases end where the specification says, and rebuilding the code reproduces the submitted logs exactly. |
| What holds it back | The gap it found in the specification, KG opening by itself while online, is noted only in a code comment and could be missed. | The generator contactor opening by itself while online is left unhandled and flagged only in a code comment, not raised with the requester. | The gap it found, the generator contactor opening by itself while online, is noted only in a code comment, not raised with the requester. |
| Why this grade | The control code follows the written rules closely, including awkward cases like a stuck contactor. It compiles cleanly, leaves the frozen interface alone and matches its test log. Most engineers would leave a bug or two. | I rebuilt it without warnings and got identical logs. Start, stop, fault and load-shedding rules follow the specification, including awkward cases like a stuck contactor. Most engineers would leave a bug or two in this much logic. | The control code follows the specification closely, including the awkward fault cases. It compiles without warnings, and its logs match a fresh run exactly. Most engineers would leave at least one rule wrong in a module this intricate. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The code builds without warnings, follows the functional description, and all eight bench cases end correctly. Rerunning it reproduced the handed-in logs exactly. Gaps in the description itself are clearly flagged for its owner.
- **Nothing** (counts). The code builds without warnings, rebuilding it reproduces the submitted logs exactly, all 68 settings match the list, and every test case ends as specified. Open questions about the specification are clearly flagged.
- **Nothing**. The code builds without warnings, follows the functional description, and all settings match the list. Rerunning the bench reproduced the submitted logs exactly. All eight cases end correctly, and open questions about the specification are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The generator control code builds without warnings, follows the functional description, and ends all eight test cases correctly. Rerunning it reproduces the supplied logs exactly. The covering message openly flags the judgement calls and gaps in the specification. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | The module follows the specification closely, builds cleanly, and reproduces the handed-in bench log exactly, with all eight cases ending correctly. | The module follows the functional description closely, compiles without warnings, and reproduces the submitted bench log and summary exactly. | The module follows the functional description closely, and rebuilding it reproduces the submitted bench log and summary exactly. |
| What holds it back | The history line has no date or initials, and the extra timing and random-input tests are mentioned but not handed over. | Two risky situations the specification misses, KG opening while online and welded-KG trips, are only reported, with no alarm added. | Two specification gaps, including KG opening by itself with no alarm, are only flagged in the message, leaving yard staff to watch for them. |
| Why this grade | I rebuilt it and got identical logs. All 68 setpoints match, and the difficult safety rules are handled properly. The message also warns of two real gaps in the specification before Friday's yard test, which most engineers would miss. | I rebuilt and reran it: all eight cases end correctly and the logs match exactly. The code is traceable to the specification, and the message warns of real gaps before Friday's yard test. Few engineers deliver that. | The code builds without warnings, all eight test cases end where they should, and the logs match the code exactly. It also warns the team about real safety gaps in the specification before the yard test. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built genload.c with the unmodified bench.c using -std=c99 -Wall -Wextra: no warnings. Also clean with -Wconversion -pedantic and with the address and undefined-behaviour sanitizers
- Ran all eight cases: bench\_log.csv and bench\_summary.csv are byte-identical to the submitted files
- Compared all 68 setpoints (default, min, max, order) with the setpoint workbook by script: exact match
- Compared genload.h with the original: only the working data in gl\_t was added, interface unchanged
- Traced the code against FD sections 2 to 8 paragraph by paragraph (requests, cranking, warm-up, sync, ramp, assist, unload, cooldown, trips, reset, shed and restore): no departure found beyond the ±60 kW limit the message discloses
- Checked case end states and the event times in the message table against the log (C2 sheds and restore, C3 F4 return at 18:29, C4 trip at 2.9 s, C5 30 s timeout, C8 45 min plus 60 s): all agree
- Measured generator peaks above 48 kW in the bench: longest is 3 scans (0.3 s), in C2, as claimed
- Own timing tests at dt 90, 100 and 130 ms for overspeed, underspeed, coolant, volt/freq, KG fail to close, warm-up fail, overload shed, load start, E-stop and held reset: all within one scan of the setpoint
- Confirmed the two reported FD gaps: KG opening by itself leaves ONLINE with no fault, and a trip with KG welded keeps all four feeders on at 6 % SOC
- Random-input run of 9 million scans checking starter on a turning engine, one feeder opening per scan, F1 never shed, fault latching, setpoint range and KG command state: no violations

Inspector 2:

- Built genload.c with the unmodified bench.c (gcc -std=c99 -Wall -Wextra): no warnings. An address/undefined-behaviour sanitizer run was also clean
- Re-ran all eight cases: bench\_log.csv and bench\_summary.csv are byte-identical to those handed in
- Compared all 68 setpoints (SP number, member, default, min, max) with the spreadsheet by script: no differences
- Diffed genload.h against the issued header: only the working data in gl\_t changed
- Traced the code paragraph by paragraph against FD sections 2 to 8 (start requests, cranking, sync, PCS setpoint, faults, feeders, reset, module rules): no departures found
- Ran my own harness for cases the bench does not cover: volt/hertz, overspeed, coolant and underspeed trips, KG fail to close, bad volts in warmup, mode OFF in PREHEAT, CRANK and REST, and E-stop in OFF. All matched the FD
- Checked the reset rules: a held button, a press with the E-stop in, and a press with KG welded are all ignored; a later valid press clears the faults
- Checked the message's case table (times, start counts, end states, shed and restore times) against the log: all correct
- Measured generator peaks above 48 kW: longest is 3 scans (0.3 s), worst is 57.6 kW in C2, as the message says
- Reproduced both FD gaps in the message: KG opening by itself while ONLINE raises no alarm, and a trip with KG welded leaves all four feeders on at 6 % SOC

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Build and defaults: genload.c compiles clean with gcc -std=c99 -Wall -Wextra against the unchanged bench.c; all 68 setpoints match the list and genload\_check\_params returns 0 for defaults, or the SP number of the first one out of range. Only gl\_t in genload.h is changed.
   - The work **agrees**
2. C1 (24 h camp day, start 58 % SOC): 4 cranks, 4 starts, at about 06:46:08 SOC, 13:19:52 SOC, 20:33:57 TOPUP, 05:21:32 SOC (quiet level 22 %). First three runs unload at about 10:20:03, 19:48:26, 21:40:35 once SOC has been at 92 % for 60 s. Fuel on 11.95 h, about 466 kWh generated, minimum SOC 20.9 %, ends ONLINE with no fault and no feeder shed after power-up. Times good to about 2 s (timer convention).
   - The work **agrees**
3. C2 (no-fire): 3 cranks from 14:07:55, OVERCRANK 0x0002, LOCKOUT about 14:08:56. SOC sheds F4 about 15:02:02 (18 %), F3 about 15:17:28 (14 %), F2 about 16:34:34 (10 %). After reset at 16:40:00 it starts on SOC, ONLINE about 16:44:31, then F2, F3, F4 return 30 s apart at 16:45:01, 16:45:31, 16:46:01. Ends ONLINE, SOC 16.7 %.
   - The work **agrees**
4. C3 (overload): LOAD start about 18:08:59, first crank fails, second fires about 18:09:36. F4 alone is shed about 18:10:04 (66 kW against 60 kW for 5 s), ONLINE about 18:13:46, F4 restored about 18:29:29 when feeder total plus its stored 29.4 kW fits under 63 kW (68 kW bus less 5 kW margin). F4 off 20.9 min in all.
   - The work **agrees**
5. C4 and C5: C4 goes straight to STOPPING with LOW\_OIL 0x0004 about 10:50:03, no cooldown, LOCKOUT about 8 s later, OFF on reset at 11:00:00 and no restart (SOC about 50 %). C5 latches SYNC\_TIMEOUT 0x0080 30 s after entering SYNC (about 09:34:54), runs the full 180 s cooldown, ends LOCKOUT about 09:38:02; KG is never commanded closed.
   - The work **agrees**
6. C6 (welded KG): mode OFF at 13:30:00, kg\_cmd drops about 13:30:09, KG\_FAIL\_OPEN 0x0200 0.5 s later. Stays in UNLOAD with fuel\_cmd and sync\_req on until KG opens at 13:35:00, then COOLDOWN 180 s, STOPPING, LOCKOUT about 13:38:08, OFF on reset at 13:45:00.
   - The work **agrees**
7. C7 (E-stop): at 15:25:00 fuel, KG, sync and all four feeders drop in one scan, fault 0x0001. The reset press at 15:26:00 with the E-stop still in is ignored. Reset at 15:27:30 clears it; F1 closes at once, F2, F3, F4 at 30, 60 and 90 s. Restarts on SOC about 15:34:29. F1 off 2.5 min.
   - The work **agrees**
8. C8 (quiet hours): TOPUP start about 21:15:10, unloads about 22:01:50 (45 min minimum run plus 60 s, SOC above the 60 % quiet level). HAND at 22:03:00 during COOLDOWN returns to WARMUP without a crank, ONLINE about 22:03:37. After AUTO it unloads about 22:49:37 on the new minimum run. One crank in total, ends OFF, SOC 69.3 %.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
