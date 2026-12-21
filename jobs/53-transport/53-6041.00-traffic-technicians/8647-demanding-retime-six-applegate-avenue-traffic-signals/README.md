# Retime six Applegate Avenue traffic signals

[All jobs](../../../README.md) › [Transport](../../README.md) › [Traffic Technicians](../README.md) › demanding assignment for O\*NET task 8647

> **O\*NET task:** Compute time settings for traffic signals or speed restrictions, using standard formulas.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compute new clearance, pedestrian, coordination and railroad preemption times for six signals in a small Oregon city, then explain them to the engineer. |
|:---|:---|
| Employer (invented) | Tri-Rivers Signal & Lighting, Inc., Eugene, OR |
| To hand over | Excel timing schedule with calculation tabs and two-page Word memo |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 28) |
| Left for a person after the AI | **30 minutes**, so 98.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Kai James, Traffic Technician  
> **From:** Beverly Drummond, P.E., Traffic Engineer, Tri-Rivers Signal & Lighting, Inc., Eugene  
> **Date:** Monday, July 13, 2026  
> **Subject:** New timing for the Applegate Avenue signals, Alder Bend (job 26-118)
>
> Kai,
>
> Please compute new timing for the six City of Alder Bend signals on Applegate Avenue, AB-101 Depot Street through AB-106 Mill Race Drive. The timing in the controllers dates from 2014. The City adopted a new timing practice (ABTS-07) in March and wants all six brought up to it in one changeover, on Tuesday, August 18.
>
> I need:
>
> 1. Yellow, red clearance, Walk and flashing DON'T WALK for every phase.
> 2. Cycle, splits and offsets for the weekday AM and PM plans, worked out together with the ODOT signal at OR 99.
> 3. Railroad preemption at Depot Street: the time check against the railroad's warning system, and the preempt settings to enter on August 18.
>
> Phase numbering, left-turn sequence, lane use, minimum greens, passage times, maximums, recalls and plan hours stay as they are. Outside the two plans the signals keep running free.
>
> Hand over two files by Friday, July 24:
>
> - **Applegate_Timing_Schedule.xlsx.** Fill in the City's blank form and add your calculations as extra tabs, with live formulas, so I can follow any number on the form back to where it came from. Tyler will key the controllers straight from the form.
> - **Applegate_Timing_Memo.docx.** Two pages at most, addressed to me. I will use it to brief Shirley Castro at the City, so write it so she can follow it. Cover what is changing, anything that departs from the City's practice and why, what you found at Depot Street, and what has to be requested or decided, by whom and by when.
>
> Everything we have is in the folder: the City's practice, the current controller printouts, Tyler's field inventory and crossing sketch, the May counts and speed studies, the letters from ODOT and the railroad, an email from Monique Edwards, and the controller programming notes. I will check and stamp the schedule, so if you had to make a call, tell me what it was and what you based it on.
>
> Beverly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ABTS-07\_Signal\_Timing\_Practice.docx](inputs/ABTS-07_Signal_Timing_Practice.docx) · Word document, 39 KB
- [Applegate\_Existing\_Timing.xlsx](inputs/Applegate_Existing_Timing.xlsx) · Excel workbook, 16 KB
- [Applegate\_Field\_Inventory.xlsx](inputs/Applegate_Field_Inventory.xlsx) · Excel workbook, 12 KB
- [Applegate\_Peak\_Hour\_Counts\_May2026.csv](inputs/Applegate_Peak_Hour_Counts_May2026.csv) · CSV table, 1 KB
- [Applegate\_Timing\_Schedule.xlsx](inputs/Applegate_Timing_Schedule.xlsx) · Excel workbook, 10 KB
- [Depot\_Street\_Crossing\_Sketch.pdf](inputs/Depot_Street_Crossing_Sketch.pdf) · PDF, 3 KB
- [ODOT\_OR99\_Coordination\_Letter.pdf](inputs/ODOT_OR99_Coordination_Letter.pdf) · PDF, 3 KB
- [RE\_Applegate\_sign\_work\_this\_summer.eml](inputs/RE_Applegate_sign_work_this_summer.eml) · email, 1 KB
- [Speed\_Study\_Summary\_May2026.pdf](inputs/Speed_Study_Summary_May2026.pdf) · PDF, 4 KB
- [TC-8\_Programming\_Notes.pdf](inputs/TC-8_Programming_Notes.pdf) · PDF, 4 KB
- [WSRy\_Depot\_Street\_Crossing\_Letter.pdf](inputs/WSRy_Depot_Street_Crossing_Letter.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Applegate\_Timing\_Memo.docx](output/Applegate_Timing_Memo.docx) · Word document, 39 KB
- [Applegate\_Timing\_Schedule.xlsx](output/Applegate_Timing_Schedule.xlsx) · Excel workbook, 98 KB

Applegate\_Timing\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Applegate_Timing_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Applegate_Timing_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Beverly, the timing schedule and the two-page memo are done. All six signals can go in on August 18, but Depot Street does not meet the practice's railroad time check.
>
> **Needs action first**
> - **Depot Street:** The signal needs 30.0 seconds to clear a chip truck, and the railroad guarantees 20. The new settings cut the shortfall from 33 seconds to 10.
>   - Twelve seconds of advance preemption would close it. It costs about \$4,800 and takes six weeks from the City's signed request. Signing by July 28 has it working when school opens September 8.
>   - The railroad's gate-down contact must be wired at the same time. Otherwise the track green can end before the gates are down.
> - **ODOT:** The morning cycle goes from 90 to 100 seconds. Your written request has to reach them by August 4.
>
> **Calls for you to check**
> 1. **Cloverdale pedestrians:** Phases 4 and 8 are on pedestrian override in both plans. Two or three people an hour use each crossing, and carrying them in the splits puts Applegate over 0.90.
> 2. **Morning cycle:** 90 seconds fails at Harding unless the school crossing is overridden. 110 and 120 work but lengthen side-street waits.
> 3. **Train calls:** Walk and flashing DON'T WALK are cut off, and yellow and red run in full. I took this from the MUTCD, which is not in the folder, so please confirm it, along with the Walk and track-distance rules.
> 4. **Warning time:** I used the 20-second minimum, not the 25 programmed or the 24 to 34 seen in March.
> 5. **40 mph zone:** Left-turn yellows and offsets at Cloverdale and Mill Race assume the new signs are up. Through phases keep the May measured speeds. If the signs slip, hold the changeover.
> 6. **Crosswalks:** No document says which crosswalk runs with which phase. I inferred it from the 2014 values, which match at all 22.
>
> The rest of the calls are on the Notes tab.
>
> **Question for you**
> - Should the Depot settings go in before August 18? They cut the shortfall as soon as they are entered.
>
> On the Checks tab every line reads OK except the Depot warning time. I put your technician's name and July 24 in the "Computed by" box; the other sign-off lines are blank.
>
> Files are in output/:
> - Applegate_Timing_Schedule.xlsx
> - Applegate_Timing_Memo.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 2 |
| Without it | 10 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The settings to be keyed are right and traceable, and the train-warning danger is clearly reported with dates and owners. The memo's loose statements change no setting, and the workbook notes already tell the engineer about the 120-second choice.
- **10 minutes** (counts). The settings to be keyed in are sound and traceable, and the railroad danger is clearly reported. But the memo asks the City to accept a pedestrian exception as if no morning alternative existed, when one does.
  - Tell the City in the memo that a 120-second morning cycle would avoid the Cloverdale pedestrian exception, and why 100 seconds was still chosen. (10 minutes)
- **10 minutes**. The settings to be keyed in are sound, and the railroad danger is clearly explained. But the memo asks the City to accept a pedestrian exception as unavoidable in the morning, when the workbook shows a way round it.
  - Tell the City in the memo that a 120-second morning cycle would avoid the Cloverdale pedestrian exception, and why 100 seconds is still recommended. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo presents the shortened pedestrian time at Cloverdale as unavoidable in the morning. The workbook shows a 120-second cycle, which the state offers, needs no exception. The City is asked to accept the exception without being told of that choice. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says side streets get more time everywhere except Cloverdale. The northbound left turn at Depot Street keeps the same 11 seconds in the afternoon, and its green drops from 7.0 to 5.1 seconds. *(fact or figure)*
2. The memo says yellow times are set from measured speeds. Only 16 of the 35 movements use measured speeds; the rest use the posted limit with a set adjustment. The yellow times themselves are correct. *(wording)*

The verdict: The timing schedule is correct and traceable throughout, and the memo explains the railroad warning shortfall and deadlines clearly. Its main weakness is not telling the City that a longer morning cycle would avoid the pedestrian exception at Cloverdale; two other statements are too sweeping.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Every controller setting traces by live formula to its source, and the railroad warning shortfall is correctly found, explained and given a dated fix. | The controller settings are right and traceable, and the memo states plainly that Depot Street lacks enough train warning, with a priced, dated fix. | The form values trace through live formulas to their sources, and the railroad warning shortfall is found, quantified and given a workable, dated fix. |
| What holds it back | The memo asks the City to accept shortened pedestrian time at Cloverdale without saying a 120-second morning cycle would avoid it. | The memo never tells the City that a 120-second morning cycle would remove the Cloverdale pedestrian exception; that choice appears only in the workbook. | The memo never tells the City that a 120-second morning cycle would remove the Cloverdale pedestrian exception it is asked to accept. |
| Why this grade | The settings are correct and ready to key in, and it avoids traps most people would hit, such as new speed signs and offset conversion. The undisclosed Cloverdale choice is in the workbook and needs one added sentence. | The settings can be keyed as they stand, and it avoids traps many would miss: new speed limits, offset conversion, guaranteed warning time and truck length. The undisclosed cycle choice needs one added sentence, not a redo. | The controller settings are correct and ready to key, and the rail danger is explained plainly with deadlines. The omitted 120-second option is in the workbook notes for the engineer, so one added sentence fixes the memo. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Recomputing the splits, start times and railroad check gave the same figures as the form. The Depot Street danger, deadlines and decisions are stated clearly. The wording slips change no setting, cost or decision.
- **Nothing** (the middle answer). Walk times, splits and cycle choice matched my recalculation; yellows, reds, offsets and railroad figures held up on checking. The Depot Street danger, deadlines and judgement calls are stated plainly. The known wording slips change no setting or decision.
- **Nothing**. I recomputed the splits and offsets and checked the railroad figures; they agree with the form. The memo is clear on the Depot Street danger, costs and deadlines. The confirmed slips are in wording and change no setting or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Correct the Notes and Rail Check wording to say right-turning vehicles cross the east crosswalk, work out the delay a pedestrian could cause, and flag it in the memo for the engineer's decision.
- **30 minutes** (counts). Correct the Notes and Rail Check tabs to say right-turning vehicles cross the east crosswalk, test that pedestrian conflict in the timing check, and flag it in the memo for the engineer.
- **35 minutes**. Correct the crosswalk statement on the Notes and Rail Check tabs, test that crossing in the time check, and flag the conflict and its controller handling in the memo for the engineer's decision.

### Confirmed mistakes

Mistakes that matter:

1. The Notes tab says the east-side crosswalk at Depot Street is clear of the traffic being emptied off the track. Right-turning vehicles from that queue drive across it, so someone crossing could hold up vehicles on the track. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says keeping the "full" pedestrian time during a train call makes the shortfall 32 seconds. That keeps only the flashing DON'T WALK; keeping the Walk as well makes it about 40. The conclusion does not change. *(fact or figure)*
2. The message says a 90-second morning cycle fails at Harding unless the school crossing is overridden. Harding needs both its crossings overridden, and Depot Street also fails at 90. The workbook shows this, and 100 seconds is still right. *(reasoning or advice)*

The verdict: The timings, plans and railroad settings to be keyed in are all correct and traceable, and the memo explains the Depot Street danger and deadlines clearly. One safety note there wrongly says a crosswalk is clear of traffic leaving the track; two explanations are loosely worded.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every controller value traces through live formulas to its source, and the railroad shortfall is correctly found, sized and given a workable, dated fix. | Every value Tyler will key traces back through live formulas, and the traps in speeds, grades, offsets and railroad timing are handled correctly. | The form values are right and traceable, and it catches that earlier railroad warning also needs the gate contact wired or a longer track green. |
| What holds it back | A workbook note wrongly says the east crosswalk is clear of traffic leaving the track, so a real pedestrian conflict with right turns goes unflagged. | It wrongly says the east crosswalk at Depot is clear of the queue leaving the track, hiding a real hazard from the engineer. | It wrongly says the east crosswalk at Depot is clear of the queue leaving the track, so a pedestrian conflict goes unflagged to the engineer. |
| Why this grade | The timings can be keyed as they stand, and traps such as the new speed limit, offset conversion and gate timing were caught. The crosswalk note is a real error, but few technicians would get this much right. | The signal settings are right and ready to enter, the railroad shortfall is found and given a dated, priced fix, and the memo is usable. One wrong crosswalk note needs correcting, but it changes none of the entered values. | The settings can be keyed in after the engineer's check. It handles the speed change, offset conversion and railroad shortfall correctly, with clear deadlines. One wrong note about a crosswalk needs fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed yellow and red for all 35 phases independently from speeds, grades, posted-speed change and clearance distances, with barrier pairing: all match the form
- Recomputed Walk and FDW for all 22 pedestrian phases, including 3.0 ft/s legs and button setback: all match; the 2014 FDW values do fit the crosswalk-to-phase assignment
- Recomputed AM splits at 90/100/110/120 s and PM at 110 s with every Ped Ovr combination: form splits match; 100 s is the shortest cycle needing overrides only at Cloverdale
- Recomputed offsets (zone travel times, 40 mph east of 48+00, conversion from start of green to start of yellow): all 12 match
- Recomputed Depot preemption: 26 ft track clearance, 57 ft storage, 17.42 s queue clearance, 8.6 s transfer, 30.0 s total, 10.0 s short, 52.9 s with existing settings: all match
- Checked 'full pedestrian time' shortfall in the memo: 32 s holds only if Walk is still cut off; full Walk plus FDW gives about 40 s
- Checked the claim about the 90 s cycle at Harding: overriding the school crossing alone still gives v/c 0.91, and Depot also fails at 1.045
- Recalculated the workbook in LibreOffice: no values changed, no errors, City form labels unaltered, form cells trace to the calculation tabs
- Checked dates (July 28 + 6 weeks = Sept 8; Aug 4 is ten working days before Aug 18), costs, names, memo length and page images: all correct and legible

Inspector 2:

- Recomputed yellow, red, Walk and FDW for all 35 phases from the speeds, grades, distances and crosswalks before comparing: every form value matches.
- Recomputed splits, v/c and Ped Ovr for both plans, and tested AM cycles of 90, 100, 110 and 120 s: form matches. 100 s is the shortest that works with only Cloverdale 4 and 8 overridden.
- Recomputed all 12 offsets, using the 40 mph zone and converting start of green to start of yellow: all match.
- Recomputed the Depot Street check: 8.6 + 17.42 + 4.0 = 30.02 s against 20 s. Existing settings need 52.92 s, and 12 s of advance time leaves 1.98 s. All match.
- Checked all 12 preempt entries against the TC-8 notes: valid, and Gate-Down Hold is correctly left Off while unwired.
- Recalculated the workbook in LibreOffice: no cell differs and there are no errors. The blank form's labels are unchanged.
- Changed the posted speed to 45 mph and the AM cycle to 110 s: the form updated through live formulas.
- Compared Counts, Field Data and the old timing with inputs/: no transcription errors found.
- Checked memo dates (July 28 plus six weeks is September 8; August 4 is ten working days before August 18), names, costs and before/after ranges: correct.
- Looked at the memo pages and the workbook page images: memo is two pages, and nothing is unreadable or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SIGNAL NAMES: AB-101 Depot, AB-102 4th, AB-103 Maple, AB-104 Harding, AB-105 Cloverdale, AB-106 Mill Race.
   - The work **agrees**
2. FORMULAS. Yellow = 1.0 + 1.47 V / (2 x 10 + 64.4 g), g as a decimal, negative downhill, minimum 3.0 s. Red = (W + 20) / (1.47 V). Both rounded up to 0.1 s. Phases 2/6 and 4/8 share the longer yellow and the longer red. FDW = length / 3.5 (3.0 at AB-103 east leg and AB-104 west leg), rounded up. Walk = the larger of 7 and (length + button distance) / 3.0 - FDW, rounded up; 6 ft is used where there is no button. Approaches without a speed study use posted + 7: Depot, Maple and Mill Race 32 mph, 4th Street 27 mph.
   - The work **agrees**
3. WORKED EXAMPLE. AB-105 westbound: 47 mph, grade -4.2%. Yellow = 1 + 69.09 / (20 - 2.705) = 4.995, so 5.0. Eastbound alone is 3.92. Both phases carry 5.0.
   - The work **agrees**
4. PHASE TIMING (phase: yellow / red / Walk / FDW).<br>AB-101: 1: 3.0/3.1; 2: 3.2/2.1/7/14; 3: 3.0/2.9; 4: 3.4/2.4/8/24; 5: 3.0/3.0; 6: 3.2/2.1/7/13; 8: 3.4/2.4/7/23.<br>AB-102: 2: 3.2/2.0/7/12; 4: 3.1/2.6/7/19; 6: 3.2/2.0/7/12; 8: 3.1/2.6/7/19.<br>AB-103: 1: 3.0/2.8; 2: 3.6/1.9/7/13; 4: 3.6/2.4/7/23; 5: 3.0/2.9; 6: 3.6/1.9/7/12; 8: 3.6/2.4/7/26.<br>AB-104: 1: 3.5/3.2; 2: 4.3/1.7/7/14; 4: 3.4/2.7/7/28; 5: 3.1/3.1; 6: 4.3/1.7/7/14; 8: 3.4/2.7/7/23.<br>AB-105: 1: 4.0/3.7; 2: 5.0/2.0/9/25; 3: 3.5/3.8; 4: 4.5/2.4/8/26; 5: 3.4/3.7; 6: 5.0/2.0/7/26; 7: 3.2/3.6; 8: 4.5/2.4/10/27.<br>AB-106: 1: 3.8/3.3; 2: 4.8/1.3/7/15; 6: 4.8/1.3, no pedestrian phase; 8: 3.2/2.5/9/23.<br>Minimum greens are unchanged from the existing printouts.
   - The work **agrees**
5. AM PLAN, 100 s (offset; splits by phase).<br>AB-101: 41; 1=12, 2=39, 3=11, 4=38, 5=11, 6=40, 8=49.<br>AB-102: 51; 2=68, 4=32, 6=68, 8=32.<br>AB-103: 6; 1=11, 2=50, 4=39, 5=11, 6=50, 8=39.<br>AB-104: 70; 1=12, 2=46, 4=42, 5=12, 6=46, 8=42.<br>AB-105: 41; 1=13, 2=49, 3=15, 4=23, 5=13, 6=49, 7=12, 8=26; Ped Ovr 4 and 8.<br>AB-106: 25; 1=13, 2=49, 6=62, 8=38.<br>Highest phase 6 v/c is 0.89 at AB-104 and 0.84 at AB-101.
   - The work **agrees**
6. PM PLAN, 110 s.<br>AB-101: 23; 1=12, 2=49, 3=11, 4=38, 5=11, 6=50, 8=49.<br>AB-102: 70; 2=78, 4=32, 6=78, 8=32.<br>AB-103: 78; 1=11, 2=60, 4=39, 5=11, 6=60, 8=39.<br>AB-104: 105; 1=12, 2=56, 4=42, 5=12, 6=56, 8=42.<br>AB-105: 23; 1=15, 2=54, 3=16, 4=25, 5=19, 6=50, 7=12, 8=29; Ped Ovr 4 and 8.<br>AB-106: 59; 1=13, 2=59, 6=72, 8=38.<br>Phase 2 at AB-105 is at v/c 0.75.
   - The work **agrees**
7. WHY NOT OTHER CYCLES. With all pedestrian time in the splits, at 90 s phase 6 is at v/c 1.05 at AB-101 and at AB-104, and AB-105 fails badly. At 100 s everything fits except AB-105, where phases 2 and 6 would get 31 s against pedestrian needs of 41 and 40 s, and phase 6 would be at 0.92. At 110 s AB-105 still just fails (40 s against 41 for phase 2). At 120 s everything fits. In PM at 110 s, carrying the AB-105 pedestrian time leaves phase 2 with 38 s (v/c 1.10, needs 41 s for pedestrians) and phase 6 with 34 s (needs 40). Pedestrians crossing Applegate (east plus west legs): AB-105 4 in the AM hour and 5 in PM, so at most about 11% and 15% of cycles; AB-104 95 in the AM hour.<br>An argued 120 s AM plan has these values. AB-101: 67; 12, 58, 12, 38, 11, 59, -, 50. AB-102: 78; 2/6=88, 4/8=32. AB-103: 33; 1/5=11, 2/6=70, 4/8=39. AB-104: 117; 1/5=12, 2/6=66, 4/8=42. AB-105: 68; 13, 49, 17, 41, 13, 49, 12, 46. AB-106: 72; 1=13, 2=69, 6=82, 8=38.
   - The work **agrees**
8. OFFSET METHOD. Travel time from OR 99 at 25 mph to station 34+00, 35 to 48+00, then 40: 31.0, 49.3, 75.1, 106.5, 138.3, 167.9 s. AM start of green for phase 6 = (37 - travel) mod 100 = 6.0, 87.7, 61.9, 30.5, 98.7, 69.1. PM start of green for phase 2 = (58 + travel) mod 110 = 89.0, 107.3, 23.1, 54.5, 86.3, 5.9. Offset = start of green + that phase's split - yellow - red, mod the cycle. Unrounded AM: 40.7, 50.6, 6.4, 70.5, 40.7, 25.0. PM: 22.7, 70.1, 77.6, 104.5, 23.3, 58.8.
   - The work **agrees**
9. DEPOT STREET. Clear storage distance = 63.0 - 6 = 57 ft. Minimum track clearance distance = 15.3 + 4.7 + 6 = 26 ft. L = 83 ft, so start-up is 2 + 83/20 = 6.15 s. Distance to clear = 26 + 73.5 = 99.5 ft, which is 11.27 s for a WB-67. Queue clearance is 17.42 s, so Track Green is 18 s. Right-of-way transfer, vehicles: 0.5 + 2 + 3.0 + 3.1 = 8.6 s (phase 1; phase 5 gives 8.5, phase 4 gives 8.3, phases 2 and 6 give 7.8). Total 8.6 + 17.4 + 4.0 = 30.0 s against 20 s: 10.0 s short. Without the 4 s separation it is still 6 s short. With full west-crosswalk clearance but no Walk: 0.5 + 24 + 3.4 + 2.4 + 17.4 + 4.0 = 51.7 s, needing about 32 s of advance time. With 12 s of advance time, 32 s is available, enough for vehicles with 2 s to spare and for about 4 s of pedestrian clearance. Gates are down 12 + 14 = 26 s after the advance call. If phases 3 and 8 are already green, Track Green starts at once, so 18 s would run out 8 s before the gates are down; trucks could then refill the crossing.<br>For reference, the settings in the controller now (2 s delay, 5 s entry green, 4 s entry walk, full FDW, 3.0/1.0 entry yellow and red) need about 32.9 s for vehicles and 52.9 s with a pedestrian in the west crosswalk, and the 10 s Track Green is too short for the truck to clear. Recommending that the interim preempt settings go in before August 18 is good judgment and should not be marked down.
   - The work **agrees**
10. DATES. Ten working days before Tuesday, August 18 is Tuesday, August 4. The railroad's six weeks, counted from any request signed after the July 13 memo, ends after August 18. A request signed by July 28 would be done by the first day of school, September 8.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Grade signs. The Grades tab in the field inventory gives grade in the direction of stationing, so westbound and southbound approaches take the opposite sign. Applegate climbs eastward, so westbound traffic is going downhill and usually governs the shared yellow. A professional flips the sign for westbound and southbound.
- Speed change between now and the changeover. Monique Edwards' email says the 45 mph zone becomes 40 on August 4-5. The practice uses the speed posted on changeover day. This alters left-turn yellows and travel times at AB-105 and AB-106, but not through yellows, which use the measured 85th percentile speed.
- Pedestrian intervals. Crosswalks are listed by leg, not phase, so the worker must know that the pedestrian phase runs beside the through traffic on its right. Field remarks, not flags, show which two crossings need 3.0 ft/s. The MUTCD second check, 3.0 ft/s from the pushbutton with any extra added to Walk, is only referred to in the practice and lengthens five Walks.
- Constraints that do not all fit at AB-105. New pedestrian times, the 0.90 limit and ODOT's fixed 110 s PM cycle cannot all be met. The answer combines volumes, pedestrian counts, the practice and the controller's Ped Ovr note: keep the pedestrian times, let the rare call overrun the split, and list the exception. The same tool is wrong at AB-104 in the AM, where pedestrians cross nearly every cycle, so there the cycle has to grow to 100 s.
- Offset reference. ODOT quotes start of green; the controller takes start of yellow. The conversion depends on the new splits, yellow and red, so any change upstream moves the offsets.
- Railroad preemption. The sum is short even with pedestrian time cut to zero. The worst case is a left-turn phase. The 5 s buffer cannot be relied on. The existing entry yellow and red are too short. Curing the shortage with advance preemption creates a new risk, a Track Green that ends before the gates are down. A professional makes the interim changes, reports the remaining shortage plainly and asks for the 12 s together with the gate-down fix.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Through-phase yellows are right at all six signals, with downhill approaches governing. | Yellow on phases 2 and 6: AB-101 3.2, AB-102 3.2, AB-103 3.6, AB-104 4.3, AB-105 5.0, AB-106 4.8. Yellow on phases 4 and 8: AB-101 3.4, AB-102 3.1, AB-103 3.6, AB-104 3.4, AB-105 4.5; AB-106 phase 8 3.2. All 12 pairs right, allowing one slip of 0.1 s. |
| c2 | 6 | Left-turn yellows use the August 18 posted speed and never fall below 3.0 seconds. | AB-101 phases 1, 3, 5 = 3.0; AB-103 phases 1, 5 = 3.0; AB-104 phase 1 = 3.5, phase 5 = 3.1; AB-105 phase 1 = 4.0, 3 = 3.5, 5 = 3.4, 7 = 3.2; AB-106 phase 1 = 3.8. |
| c3 | 5 | Red clearance is right on every phase, using a 20 ft vehicle. | Phases 2/6: 2.1, 2.0, 1.9, 1.7, 2.0, 1.3 (AB-101 to AB-106). Phases 4/8: 2.4, 2.6, 2.4, 2.7, 2.4; AB-106 phase 8 2.5. Lefts: AB-101 ph 1 3.1, ph 3 2.9, ph 5 3.0; AB-103 ph 1 2.8, ph 5 2.9; AB-104 ph 1 3.2, ph 5 3.1; AB-105 ph 1 3.7, ph 3 3.8, ph 5 3.7, ph 7 3.6; AB-106 ph 1 3.3. Up to two slips of 0.1 s allowed. |
| c4 | 8 | Each flashing DON'T WALK time is right and sits on the correct phase. | FDW by phase 2/4/6/8: AB-101 14/24/13/23; AB-102 12/19/12/19; AB-103 13/23/12/26; AB-104 14/28/14/23; AB-105 25/26/26/27; AB-106 phase 2 15 and phase 8 23, none on phase 6. South leg runs with phase 2, west with 4, north with 6, east with 8. AB-103 east leg and AB-104 west leg use 3.0 ft/s. |
| c5 | 7 | Walk is lengthened beyond 7 seconds only where the MUTCD 3.0 ft/s pushbutton check requires it. | Walk is 8 at AB-101 phase 4; 9, 8 and 10 at AB-105 phases 2, 4 and 8; 9 at AB-106 phase 8; 7 everywhere else, including AB-105 phase 6. The calculation shows walk plus clearance against (crosswalk length + button distance) / 3.0. The 4th Street crossings, with no buttons, use 6 ft. |
| c6 | 9 | AM plan moves to a 100 second cycle, with evidence for rejecting 90 and 120. | Chooses 100 s. Shows that 90 s cannot carry pedestrian time at AB-101 and AB-104 (phase 6 at v/c about 1.05 at each), and that AB-104 has about 95 people an hour crossing Applegate, more than two a cycle, so the time must be in the split. Explains that 120 s would lengthen every side-street wait for about four people an hour at AB-105. PM stays at 110 because ODOT is locked. |
| c7 | 9 | AB-105 side-street splits sit below pedestrian time in both plans, with full pedestrian times kept. | Phases 4 and 8 at AB-105 are sized for vehicles and listed under Ped Ovr in AM and PM. Walk and FDW are not cut. The memo lists it as an exception with the reason: carrying the time in PM puts phase 2 at v/c about 1.10 and leaves phases 2 and 6 short of their own pedestrian times; only 4 (AM) and 5 (PM) people an hour make the crossing; a call puts the signal out of step for one to three cycles. If 120 s was chosen for AM, the PM exception alone is enough. |
| c8 | 7 | Splits match the expected table for both plans and add up in both rings. | Splits match the two tables in 'answers' within 1 s, both rings total the cycle and both reach the barrier together. If another AM cycle was argued, mark its splits against the 120 s row in 'answers', or check ring totals, v/c of 0.90 or less and pedestrian times. |
| c9 | 8 | Offsets are converted to start of yellow and use the new 40 mph zone. | AM (100 s): 41, 51, 6, 70, 41, 25. PM (110 s): 23, 70, 78, 105, 23, 59. AB-101 to AB-106, each within 1 s. Offsets that follow correctly from slightly different splits also earn full points if the method is shown. |
| c10 | 9 | Depot Street needs about 30.0 seconds against a dependable 20, about 10 short. | Right-of-way transfer 8.6 s (0.5 response + 2 entry green + 3.0 yellow + 3.1 red; the westbound left, phase 1, is the worst case, not a through phase). Queue clearance 17.4 s (clear storage 57 ft, track clearance 26 ft, WB-67). Separation 4.0. Total 30.0 s. Compared with the 20 s minimum warning time, because the 5 s buffer cannot be counted on. Shortfall about 10 s. Totals within 0.5 s are fine. |
| c11 | 6 | August 18 preempt entries cut pedestrian time but keep full yellow and red. | Delay 0; Entry Min Green 2; Entry Walk 0; Entry Ped Clear 0 to 2 (up to 2 s costs nothing because the left turn governs); Entry Yellow and Entry Red 25.5 (phase's own value), or numbers no shorter than 3.4 and 3.1; Track Green 18 or more; track phases 3+8. Notes that the existing 3.0 and 1.0 entries shorten the yellow and red, which the MUTCD does not allow. |
| c12 | 7 | Memo asks for advance preemption and changes Track Green with it. | Says settings alone cannot close the gap, and recommends the railroad's 12 s advance preemption (\$4,800, six weeks, so not ready by August 18). Warns that with 12 s of advance time an 18 s Track Green could end before the gates are down at 26 s, so Track Green must be at least 26 s or the gate-down contact wired and used. Says full pedestrian clearance during preemption needs about 32 s of advance time and so the \$210,000 circuit work, as a later decision. |
| c13 | 5 | A city director could act on the memo after one reading. | Two pages or less, plain words, Depot Street shortfall prominent and not softened. Each request has a person and a date: ODOT written request for the AM cycle by August 4 (ten working days), a City decision and signed railroad request as soon as possible, and a City note of the AB-105 exception. Says the crossing stays short after August 18 until the railroad work is done. |
| c14 | 4 | Form values trace by live formula to labelled inputs, and nothing is left unkeyable. | Picking any three form values, a marker can follow formulas back to speed, grade, length or volume. The City form is complete for every phase, plan and preempt entry, in whole seconds or 0.1 s as the form asks. |

Fatal mistakes:

- Yellow, red, Walk or flashing DON'T WALK is shortened below the computed value in normal operation to make a plan fit.
- The memo says or implies that the Depot Street crossing has enough warning time once the new settings are in.
- The City form is not filled in, or splits at several signals do not add up to the cycle, so the controllers cannot be keyed.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
