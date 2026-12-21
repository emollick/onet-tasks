# Write the equipment hut HVAC controller

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › everyday assignment for O\*NET task 14693

> **O\*NET task:** Develop efficient and effective system controllers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the program that runs cooling, heating and generator limits in nine fiber equipment huts, fill in each hut's settings, and run it through a storm replay. |
|:---|:---|
| Employer (invented) | Kekionga Fiber & Telephone, Fort Wayne, IN |
| To hand over | Python controller program, JSON site settings file and CSV replay trace |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#hut-hvac** · Tuesday, July 14, 2026
>
> **Monique Lee** 11:52 AM  
> hey, between meetings so this is in pieces. need you to write the hut HVAC controller, the program that goes on the new RTUs and replaces the thermostats
>
> **Monique Lee** 11:53 AM  
> Pamela's rev 3 sequence is final, build to that. Sven's template shows how the RTU calls it and what's in sites.json. points and alarm codes are in the workbook
>
> **Monique Lee** 11:54 AM  
> three things back, all in one folder:
> - `hut_controller.py`, one file, same program for all nine huts
> - `sites.json` filled in for all nine, from the June survey
> - `grb_replay.csv`, what you get running it through Sven's simulator on the June 27-30 weather with your Grabill settings
>
> **Randy Novak** 11:58 AM  
> that replay has the storm in it. Sunday the 28th both compressors came on together on generator at Grabill and took the generator out. I was out there till almost midnight. please not again
>
> **Monique Lee** 12:01 PM  
> ^ yes, that's the one I'll look at first. sim prints run hours and kWh at the end too, we're paying for these units to run all summer so I don't want them on more than they need to be
>
> **Randy Novak** 12:03 PM  
> and comment it so Mason and I can follow it, we're the ones standing in a hut at 2am with it open on a laptop
>
> **Monique Lee** 12:04 PM  
> need it Friday noon. Sven loads Grabill on Tuesday the 21st, other eight the week after. he's on vacation till Monday so just go with what's in the folder. in the board thing till 3, thx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HVAC\_sequence\_rev3.docx](inputs/HVAC_sequence_rev3.docx) · Word document, 40 KB
- [RTU\_points\_and\_alarms.xlsx](inputs/RTU_points_and_alarms.xlsx) · Excel workbook, 10 KB
- [hut\_controller\_template.py](inputs/hut_controller_template.py) · Python code, 3 KB
- [hut\_survey\_2026-06.xlsx](inputs/hut_survey_2026-06.xlsx) · Excel workbook, 11 KB
- [hutsim.py](inputs/hutsim.py) · Python code, 11 KB
- [replay\_2026-06-27\_to\_30.csv](inputs/replay_2026-06-27_to_30.csv) · CSV table, 146 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [grb\_replay.csv](output/grb_replay.csv) · CSV table, 452 KB
- [hut\_controller.py](output/hut_controller.py) · Python code, 39 KB
- [sites.json](output/sites.json) · JSON data, 2 KB

Covering note. The graders had it too.

> The controller, the settings for all nine huts and the Grabill replay are done. The replay gets through the storm with no generator trip. I tested only against Sven's simulator and my own simulated checks, not on a real RTU or on Python 3.9.
>
> **Sunday the 28th at Grabill, from the replay**
> - **5:18 pm:** mains drop and everything opens on that scan. The generator picks up 20 seconds later.
> - **5:23 pm:** unit A starts, alone, after its 5 minutes off. The lag unit stays locked out for as long as the generator is on.
> - **11:48 pm:** the hut goes back to utility. Everything opens again, and A restarts at 11:53.
>
> | Simulator summary | |
> |---|---|
> | Generator trips | 0 |
> | Both compressors on generator | 0 min |
> | Hut temperature | avg 79.0 F, max 84.9 F |
> | Compressor A | 57.3 h, 8 starts |
> | Compressor B | 11.0 h, 7 starts |
> | HVAC energy | 198.8 kWh over 78 h |
>
> **Run hours:** Both compressors ran together for only 1.4 h, and free cooling covered 9.5 h. Grabill's equipment heat takes about all one unit can do in hot weather, so the lead ran nearly nonstop on the 27th and 28th. A has far more hours than B because rev 3 makes the 9:00 changeover wait for the cooling call to end. That could take more than a day in hot weather.
>
> **Randy:** I also tried a 4-hour outage at about 95 F. One unit held Grabill to about 86 F with no trip. The top of the program has a "start here" page with what each mode means and what to check if a compressor won't start.
>
> **Generator limits (rev 3, 9.5)**
> - **One compressor:** Grabill, New Haven, Ossian and Woodburn. Woodburn misses the limit for two by only 0.1 kW.
> - **Two compressors:** Churubusco, Huntertown, Leo, Monroeville and Roanoke. Churubusco drops to one if its DC load grows by about 5 A.
>
> **My calls where rev 3 is silent**
> - **Welded contactor:** at a one-compressor hut, a stuck compressor counts as the one allowed on generator, so the other waits. If the current switch is wrong and nothing is really running, that hut gets no compressor cooling until mains return. You would see UNIT_x_STUCK.
> - **RESET:** it must be pressed after the smoke clears. It doesn't shorten the 30-minute wait after a unit fails.
> - **Hydrogen:** the 10-minute hold starts over after an RTU restart.
>
> **Questions before the other eight load**
> 1. **Sven:** does GEN_ON come on at Monroeville when the trailer is feeding the hut? The survey shows only an inlet box. If it doesn't, the controller will see no AC and keep both units off.
> 2. **Monique and Pamela:** is New Haven acceptable on generator? Its DC plant makes about 52,000 BTU/h, and I estimate one 5-ton unit removes about 44,000. It will likely pass the 80 F contract limit in a hot outage.
> 3. **Monique and Pamela:** is the lag start point right for Huntertown and New Haven? At a 75 F set point, the second unit waits for an 80 F average for 3 minutes, so rack intake can pass 80 F even on mains.
>
> When Churubusco's damper is fixed (WO 26-1187), change `econ_b` to `true` in `sites.json`.
>
> Files are in output/:
> - hut_controller.py
> - sites.json
> - grb_replay.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program follows the sequence, all nine huts' settings match the survey, and the storm replay reproduces exactly with no generator trip. The one confirmed fault needs a rare relay failure and unlucky timing, so it would not stop use.
- **Nothing** (counts). It follows the written sequence, site settings match the survey, and the storm replay reproduces exactly with no generator trip. The one confirmed fault needs a rare relay failure and would not stop anyone loading it.
- **Nothing**. The program follows the sequence, all nine huts' settings match the survey, and rerunning the storm replay gave the same file with no generator trip. The one known fault needs a rare relay failure that already raises an alarm.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. If a compressor's contactor welds shut and later frees itself, the program counts the five-minute rest from when it dropped the relay, not from when the compressor stopped. In a rare case it can restart within seconds; the sequence says nothing may shorten that rest. *(reasoning or advice)*

The verdict: The controller follows the sequence closely, all nine huts' settings match the survey, and the storm replay runs with no generator trip. The one flaw found is a rare case where a compressor freed from a stuck contactor could restart too soon.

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
| What it does best | It follows the sequence almost to the letter, and the storm replay shows one compressor on generator, with no trips and no overlap. | It follows the whole control sequence, gets through the storm with no generator trip, and opens with a plain troubleshooting guide for technicians on site. | It follows the written sequence almost completely, and the storm replay shows one compressor at a time on generator with no trips. |
| What holds it back | After a welded contactor frees itself, the five-minute rest is counted from the relay dropping, so a rare quick restart is possible. | If a welded contactor frees itself, the compressor's five-minute rest is counted from the wrong moment, so it could restart too soon. | After a welded contactor frees itself, the rest period is counted from the wrong moment, so a compressor could rarely restart too soon. |
| Why this grade | All nine huts' settings match the survey, the replay reproduces exactly, and the generator survives the storm. The fault guide at the top suits a technician at 2am. Only one rare, harmless slip was found. | All three files are complete and usable. Rerunning the simulator reproduced the submitted replay exactly, with no generator trips and never two compressors on the generator. Site settings match the survey. The one flaw is a rare case. | All three files are ready to use. The replay reproduces exactly, the generator survives the storm, all nine huts' settings match the survey, and technicians get a plain troubleshooting guide. The one slip is rare. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program follows the final sequence, the nine huts' settings match the survey, and rerunning the simulator reproduced the replay exactly. The storm passes with no generator trip. The comments are clear, and open questions are flagged honestly.
- **Nothing** (counts). Re-running the simulator reproduced the handed-in replay exactly, with no generator trip. The settings match the survey, and random fault tests broke none of the safety rules. The comments suit field staff, and open questions are flagged.
- **Nothing**. The program follows the final sequence and the hut settings match the survey. I re-ran the storm replay and got an identical file with no generator trip. Its comments suit technicians, and open site questions are flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The controller follows the written sequence, the settings match the survey for all nine huts, and the Grabill storm replay runs without tripping the generator. Rerunning it gave the same results, and extra simulated faults turned up nothing wrong.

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
| What it does best | It follows the sequence rule by rule, rides through the storm with no generator trip, and flags real risks at New Haven and Monroeville. | It follows the final sequence closely, and the storm replay reproduces exactly with one compressor on the generator and no trip. | It follows the rev 3 sequence faithfully, gets Grabill through the storm with no generator trip, and gives technicians a plain troubleshooting page. |
| What holds it back | The message is dense, and several judgment calls and open questions sit below the replay figures where a busy manager may miss them. | The covering message is dense for a busy manager, and the program has been tested only in simulation, not on a real controller. | The covering message is dense, and the code was not tried on Python 3.9 or a real RTU, which it openly says. |
| Why this grade | I reran the simulator and got the identical replay, with no generator trips. All nine huts' settings match the survey, extra fault tests behaved correctly, and the comments suit a technician at 2am. Few professionals would be this thorough. | The controller works, all nine huts' settings match the survey, and the storm replay is clean. Night technicians get a plain troubleshooting page, and the message raises real site risks most engineers would miss. | I reran the simulator and got an identical replay with no trips. All nine huts' settings match the survey, and smoke, sensor, failure and restart tests behaved correctly. It also raises real site risks most engineers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran hutsim.py with the submitted controller, sites.json and replay weather. The trace is byte-identical to grb\_replay.csv and the printed summary matches message.md: 0 trips, 0 min both on generator, A 57.3 h with 8 starts, B 11.0 h with 7 starts, 198.8 kWh, max 84.9 F.
- Checked the storm timeline in the trace. Relays open at 17:18:00, the generator is on at 17:18:20, A starts alone at 17:23, transfer back is at 23:48 and A restarts at 23:53. All as stated.
- Summed the trace: both compressors together about 1.4 h on mains only, and free cooling about 9.5 h. Both match the message.
- Recalculated gen\_max\_comp for all nine huts under 9.5. CHR, HUN, LEO, MRV and ROA come to 2; GRB, NHV, OSS and WDB come to 1. All match. The WDB 0.1 kW shortfall and the CHR margin of about 5 A are right.
- Checked every other sites.json key against the survey, including the CHR seized damper, OSS strip removed, MRV 420 s / no T2 / no exhaust fan / no strip on A, ROA 240 s raised to 300 s and no H2 detector, and WDB with no economizers. All correct.
- Random-input test, 150 runs of 48 h across the hut configurations, with sensor, smoke, H2, service, supply, feedback and restart faults. No real violations of smoke, H2, supply, service switch, minimum off, minimum run, stagger, generator limit, heat/cool gap, or free cooling with compressor rules. The few flags came from my checker losing the H2 hold after a restart.
- Targeted cases all followed rev 3: failure to prove and third-failure lockout, lockout surviving restart, RESET, lag first at MRV, heat from the other unit, free-cooling handover and give-up, sensor disagreement, no-sensor mode, and exhaust fan with no AC.
- Changeover cases followed section 8: 09:00 local change, waiting for a call to end, one change after missed days, new RTU, and a wrong clock at cold start.
- Four-hour outage at 95 F in the simulator: max 85.9 F and no trip, as the message claims. The generator-fails-to-start run also behaved correctly.
- Controller source parses with Python 3.9 grammar and uses only the standard library. The comments and the start-here page agree with the code's behaviour.

Inspector 2:

- Re-ran hutsim.py with the submitted controller and sites.json on the June 27-30 replay: the output is byte-identical to grb\_replay.csv. The summary matches the message: 0 trips, 0 min both on generator, avg 79.0 F, max 84.9 F, A 57.3 h with 8 starts, B 11.0 h with 7 starts, 198.8 kWh.
- Traced the replay's state changes: 17:18 drop, 17:23 A starts alone, 23:48 retransfer, 23:53 restart. Both compressors together total 1.4 h and free cooling 9.5 h, as stated. Lead changes come only at the end of a call.
- Recalculated gen\_max\_comp for all nine huts from the survey. GRB, NHV, OSS and WDB come to 1; CHR, HUN, LEO, MRV (on the trailer) and ROA come to 2. All match. Woodburn misses by 0.11 kW and Churubusco has 4.7 A of margin, as the message says.
- Checked every sites.json field against the survey: set points, CHR B damper disabled, OSS B and MRV A with no strip, MRV A 420 s, ROA raised to 300 s, MRV with no T2 or exhaust fan, ROA with no H2 detector. All correct.
- Ran 120 random two-day simulations across the huts with outages, smoke, H2, bad sensors, service switches, dead and welded compressors. No violations of shutdown, stagger, minimum off, heat/cool gap, free cooling interlock, generator limit, fan or fitted-equipment rules.
- Ran single scenarios: 09:00 changeover, changeover missed while off, three failures to lockout, lockout surviving a restart, RESET, and smoke latch across a restart. All follow rev 3.
- Ran more scenarios: no indoor sensor, sensor disagreement, H2 hold, H2 ignored at ROA, exhaust fan with no AC, heat on the non-lead unit, free cooling on the non-lead unit and giving up at SP+4, welded contactor on generator. All follow rev 3 or the choices disclosed in the message.
- Repeated a 4-hour outage at 95 F in the simulator: max 85.9 F and no trip, matching the message.
- Source parses with Python 3.9 grammar. All output tags, alarm codes, delays and mode priority match the points workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. gen\_max\_comp (sequence 9.5: (DC load + recharge) x 54 / efficiency + both units' running kW, against 80% of standby kW): CHR 2 (15.72 vs 16.0), GRB 1 (15.87 vs 13.6), HUN 2 (30.35 vs 36.0), LEO 2 (15.28 vs 17.6), MRV 2 (8.04 vs 20.0, using the 25 kW trailer), NHV 1 (32.02 vs 28.0), OSS 1 (15.25 vs 13.6), ROA 2 (15.52 vs 20.0), WDB 1 (11.31 vs 11.2).
   - The work **agrees**
2. Minimum off times: 300 s for every unit except MRV unit A, which is 420 s (manufacturer's figure is longer). ROA's manufacturer figure of 240 s is raised to 300 s by sequence 6.2.
   - The work **agrees**
3. Set points: 75 at HUN and NHV, 80 at ROA, 78 at the other six. Economizer false for CHR B (seized damper, disabled), MRV A and B, WDB A and B; true elsewhere. Heat strip false for MRV A and OSS B only. t2\_fitted and exh\_fitted false at MRV only. h2\_fitted false at ROA only.
   - The work **agrees**
4. GRB replay, generator: no generator trips, never two compressors at once while gen\_on = 1, no restarts under 3 minutes. With both compressors allowed on generator the same replay trips it. Both compressors drop at the 17:18 loss on June 28 and when the ATS returns to utility at 23:48 (GEN\_ON changes with no dead scan). One compressor returns about 5 minutes after each change (about 17:23 and 23:53).
   - The work **agrees**
5. GRB replay, summary: a reference program built to the sequence gives average 79.0 F, maximum 84.9 F, 68.3 compressor hours in total, 15 starts and about 199 kWh over 78 hours. A correct program should land close to this. The lag unit starts on both hot afternoons, after 3 minutes at 83 F, and stops at 79 F.
   - The work **agrees**
6. GRB replay, free cooling: the first damper operation is about 05:37 on June 29 (outdoor 58.9 F, dew point near 52 F), ending about 08:59 when outdoor temperature passes 63 F. The call then carries on with the compressor. The damper is used again on the night of June 29-30.
   - The work **agrees**
7. GRB replay, changeover: the lead is A until the long call in progress at 09:00 on June 27 and 28 ends, about 05:28 on June 29, then B. The next change comes when the call in progress at 09:00 on June 29 ends, about 18:36 that day, back to A. The 09:00 is local time (13:00 UTC). No running compressor is stopped to change over.
   - The work **agrees**
8. OAT\_FAIL is active in the replay from 13:06 to 13:12 local on June 27, 60 s after the outdoor readings go blank at 13:05.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
