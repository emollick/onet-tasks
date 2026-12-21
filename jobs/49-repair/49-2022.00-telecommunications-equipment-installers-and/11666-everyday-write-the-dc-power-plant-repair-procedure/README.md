# Write the DC power plant repair procedure

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11666

> **O\*NET task:** Refer to manufacturers' manuals to obtain maintenance instructions pertaining to specific malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a manufacturer's manual and service bulletin into one step-by-step overnight work procedure that clears three active alarms on a colocation site's –48 V power plant. |
|:---|:---|
| Employer (invented) | Queensgate Exchange LLC, a small colocation and meet-me facility, Cincinnati, OH |
| To hand over | Completed Method of Procedure (Word document) |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 9) |
| Left for a person after the AI | **30 minutes**, so 94.4% of a person's time is saved (three judges: 22 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ops meeting, Mon Sept 14, 2026. Notes, E. Santiago**
>
> Present: Opal Welch, Ama Jones, Roger Moreno, Graciela Murphy, Ruben Foster, me. Austin sent readings, he's out from tomorrow.
>
> - DC1 has three alarms up at once: G3 rectifier (R-14), fuse B-07 (D-03), battery string 2 (B-21). OVRN has been on one feed since Thursday.
> - Opal wants all three cleared in one window. **Thu Sept 17, 00:00 to 04:00.** Graciela has sent the customer notices.
> - Ruben leads, Layla Myers is second pair of hands. Ama has the NOC desk that night.
> - Cheyenne Abebe (OVRN) can be at their cabinet 00:30 to 01:30 only. Times need to work around her.
> - Roger pulls parts Wednesday morning off whatever list is in the MOP.
>
> **ACTION (you): write the MOP for the window.**
>
> Take the repair procedures out of the Tessaro manual for these three alarms, on our plant with these readings, and put them on our form (OPS-07). Number is MOP-2026-031. One MOP covering all three, please, not three of them.
>
> Ruben hasn't worked on this plant before and he'll have the printout in his hand, not the manual. So write the steps out in full, with the actual numbers he should see. "See section whatever" on its own is no good to him at 2 a.m. Keep the section and step references in their column so Opal can check them.
>
> There's a Tessaro bulletin on the fan kit as well, it's in the folder.
>
> Word file, ready to print. I need it by end of day tomorrow, Opal signs Wednesday first thing.
>
> In the folder: manual, bulletin, controller export from this morning, plant record (spares are in it), Austin's readings, blank form.
>
> Got to run, next meeting.
>
> Evelyn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Austin\_walkdown\_2026-09-14.eml](inputs/Austin_walkdown_2026-09-14.eml) · email, 2 KB
- [OPS-07\_MOP\_form.docx](inputs/OPS-07_MOP_form.docx) · Word document, 39 KB
- [QX-GEST-DC1\_plant\_record.xlsx](inputs/QX-GEST-DC1_plant_record.xlsx) · Excel workbook, 12 KB
- [SC3\_export\_2026-09-14.txt](inputs/SC3_export_2026-09-14.txt) · text, 4 KB
- [Tessaro\_CPS-48-400\_Maintenance\_Manual\_790-4800\_Iss5.pdf](inputs/Tessaro_CPS-48-400_Maintenance_Manual_790-4800_Iss5.pdf) · PDF, 118 KB
- [Tessaro\_TSB-24-07\_RM50\_fan\_kit.pdf](inputs/Tessaro_TSB-24-07_RM50_fan_kit.pdf) · PDF, 43 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MOP-2026-031\_DC1\_three\_alarms.docx](output/MOP-2026-031_DC1_three_alarms.docx) · Word document, 326 KB

MOP-2026-031\_DC1\_three\_alarms.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MOP-2026-031_DC1_three_alarms.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MOP-2026-031_DC1_three_alarms.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Evelyn,
>
> MOP-2026-031 is ready: one MOP on OPS-07 covering all three alarms, 14 pages in Word. All three fit the window, with 20 minutes to spare.
>
> | Order | Job | Planned | Latest start |
> |---|---|---|---|
> | 1 | B-07 fuse, with Cheyenne | 00:30–00:50 | 01:10 |
> | 2 | G3 fan | 00:50–01:35 | 02:30 |
> | 3 | String 2, block 3 only | 01:35–02:55 | 01:55 |
>
> The manual doesn't allow a battery string to be opened while a rectifier alarm is up, so the fan has to come before the battery. If Job 1 starts after 00:50, or Job 2 after 01:10, the battery job waits for another night.
>
> **Opal should know before she signs**
> - **The battery job could be called off on the night.** Blocks 1, 2 and 4 read 13.84 to 13.87 V against a 13.90 V limit. If one goes over, the manual calls for a whole new string. Please have Ruben re-measure String 2 and the new block on Wednesday, while Tessaro support is open.
> - **There is no spare rectifier until October.** If the new fan doesn't fix G3, the plant is still within its limit on five rectifiers, but the battery job doesn't start.
> - **Friday's 02:00 automatic battery test will not run.** It must stay off for 72 hours after the battery work. I have Ruben turning it back on Monday, Sept 21.
>
> **Roger: two bins hold a wrong part next to the right one**
> - **Fan kit:** take 848-2216, not 848-2210, which the bulletin withdrew. G3 also needs a jumper moved for the new fan, and that is in the steps.
> - **Battery block:** take serial FT2503-0418, not FT2503-0421, which is overdue for charging and reads low.
>
> **For you to fill in or confirm**
> - "Written by / date" and the four phone numbers are blank.
> - The plant record doesn't list a USB stick, insulated tweezers, clean water, safety glasses, or a paint marker and labels. Someone needs to find them before Wednesday night.
> - With Austin away, I put Ruben down for the follow-up checks and the plant record, and Roger for stock and orders. The names and due dates in section 11 are my suggestions, so change any that don't suit.
>
> Steps marked "QX" in the reference column are checks I added, as are some of the back-out actions in section 10. Opal should look at those in particular.
>
> The file is `output/MOP-2026-031_DC1_three_alarms.docx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 4 | 3 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The steps, limits, parts, order and times match the maker's manual, bulletin and site records. Every safety check comes before the action it protects. The blank author box takes seconds by pen at signing.
- **Nothing** (counts). The parts, limits, job order and times match the maker's documents and site readings. The steps are complete enough to follow from the printout. The author box can be filled by pen at signing, and every safety check still happens in time.
- **Nothing**. The steps, limits, parts and timings match the maker's manual, the bulletin and the site readings. The author box can be signed by pen, and the late recharge check still happens before the breaker is closed.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The checklist says all battery job checks are made before the battery breaker is opened. The steps never send the lead back to finish its last rows, and the recharge limit is first read after the rebuild. It is still checked before the breaker is closed. *(reasoning or advice)*
2. The 'Written by / date' box on page 1 is empty, and nothing says it still needs filling in. The company form asks for the author and date; they can be added by pen before signing. *(missing)*

The verdict: A thorough, accurate procedure that Ruben could follow from the printout: right parts, limits, job order, timings and back-out steps for all three alarms. Only two small slips: the author and date box is blank, and the battery checklist does not quite match the steps.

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
| What it does best | Every step is written out with the actual reading to expect, and it picks the right fan kit, jumper setting, battery block and job order. | Every step gives the actual reading to expect on this plant, with the bulletin's jumper change, the right spares and the job order all correct. | It turns the manual, bulletin and site readings into single-action steps with real expected numbers, correct parts, safe job order and clear back-out rows. |
| What holds it back | The author and date box is blank, and the steps never send the lead back to finish the last battery checklist rows. | The author and date box is blank without a flag, and the last battery checklist rows are never called up in the steps. | The author and date box is blank, and the last battery checklist rows are not called up again before the breaker is opened. |
| Why this grade | A technician new to this plant could work from the printout alone. It avoids the traps in the files, fits the customer's hour, and says what to do if something fails. Only trivial slips remain. | A newcomer could safely do all three repairs from this printout. It avoids the withdrawn fan kit and the stale battery, fits the visitor's hour, and says what to do if things go wrong. Only trivial slips remain. | A newcomer could follow it at 2 a.m. without the manual. It catches the withdrawn fan kit, the jumper change, the unusable spare battery and the customer's time limit. Only small paperwork slips remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **22 minutes**. The order, times, parts and main repair steps are sound and follow the manual. But a newcomer will follow this literally at night, and one fallback could cut a customer off, while two battery instructions mislead.
  - Change back-out row F so the customer opens its B breaker only after feed A is confirmed carrying load; otherwise its only working supply gets cut. (6 minutes)
  - Make step 3.42 and back-out row K agree on what to do when the voltage gap is too big, and say how to charge or when to stop. (12 minutes)
  - Reword the new battery's polarity check so the meter leads go by position, red beside block 4 and black beside block 2, so a reversed battery shows up. (4 minutes)
- **30 minutes** (counts). The plan is thorough, correctly ordered and fits the window. But one emergency instruction could black out a customer, one battery safety check cannot catch a mistake, and two battery instructions conflict. These are short corrections.
  - Rewrite back-out row F so the customer opens its B breaker only after feed A is confirmed carrying load; otherwise the instruction could cut off its only supply. (6 minutes)
  - Correct the new battery block's polarity check: place meter leads by position, red beside block 4 and black beside block 2, so a reversed block shows up. (4 minutes)
  - Make step 3.42 and back-out row K agree on when to charge the battery string, how to connect the charger, and when to leave it isolated. (15 minutes)
  - Fill in the four blank phone numbers and the author line, since the lead must phone the customer and the monitoring desk during the work. (5 minutes)
- **35 minutes**. The plan is thorough, with the right parts, order and readings. But a few instructions for live equipment are wrong or contradictory, and one could cut a customer's only power. They are short corrections, needed before signing.
  - Correct the fuse back-out row: confirm the customer's A feed is carrying load before asking them to open their B breaker, otherwise they could lose all power. (8 minutes)
  - Rewrite the new battery block's polarity check so the meter leads go by position, red towards block 4 and black towards block 2, so a reversed block shows up. (4 minutes)
  - Make the battery voltage step and back-out row K agree: say when to charge the string, how to connect the charger, and when to leave it locked open. (15 minutes)
  - Change the follow-up list so the automatic battery test stays off if the string is still isolated, until 72 hours after it is returned. (4 minutes)
  - Fill in the four blank phone numbers, since the steps depend on calling the customer and the operations desk during the night. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If only one feed carries current after the fuse job, the back-out table always has the customer open its B breaker. If A is the dead feed, that cuts the customer's only supply. It should first confirm that A is carrying load. *(reasoning or advice)*
2. The polarity check on the new battery block cannot fail. Leads placed on the block's own plus and minus posts read plus whichever way it faces. They should be placed by position: red next to block 4, black next to block 2. *(does not work)*
3. If the voltage across the open battery breaker exceeds 3.0 V, step 3.42 says charge the string first, but back-out row K says leave it locked open. The manual says charge. No steps explain how to connect the charger. *(reasoning or advice)*
4. The follow-up list turns the automatic battery test back on unless the string breaker was never opened. If the job was abandoned with the string still isolated, the test must stay off until 72 hours after the string is returned. *(reasoning or advice)*

Slips that would do no harm:

1. A reading above 24 A on the customer's A feed is set as a reason not to start the fuse job. That is backwards: a high load on the only live feed is a reason to restore the other. The latest reading is 20.6 A. *(reasoning or advice)*
2. No step tells the lead to fill in the last four battery go/no-go rows. The recharge limit is listed as a check before the breaker is opened, but is first read after the block has been changed. *(missing)*
3. The steps call for taping the loose sense lead, but tape is not on the parts list, the list of extra items to find, or the covering message. *(missing)*

The verdict: The diagnosis, parts, limits, job order and timings are right, and the steps are written out clearly with real figures. But one back-out instruction could cut off a customer, the battery polarity check proves nothing, and two battery fallback instructions need correcting before approval.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Puts the three repairs in the right order around the customer and battery rules, with every step, real reading and correct part written out. | Full written-out steps with real plant readings, the right job order, and the bulletin's fan kit and jumper change caught and built in. | Turns the manual, bulletin and site readings into one correctly ordered, printable step-by-step procedure with the actual numbers, right parts and latest start times. |
| What holds it back | A few fallback instructions are flawed, notably telling the customer to open the B breaker without first checking that feed A carries load. | Some fallback actions are unsafe or unclear, notably opening the customer's B breaker without first confirming the A feed is carrying load. | A few fallback instructions are unsafe or incomplete, notably telling the customer to open the B breaker without first confirming the A feed carries load. |
| Why this grade | It avoids the traps in the folder: the withdrawn fan kit, the jumper, the stale battery and the job order. A newcomer could follow it at night. The errors sit mostly in unlikely fallback cases and are quickly corrected. | It catches every trap in the files and gives a newcomer clear steps, numbers and drawings. The faults sit mostly in unlikely fallback cases and are quick to correct before signing; most professionals would miss more. | The main procedure is right, complete and easy to follow at night, and it avoids the wrong spare parts. The faults sit mostly in unlikely fallback cases and need a few line edits before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rectifier rule recalculated: 5 x 50 A x 80% = 200 A against 168 A load. Correct in the MOP.
- Battery reserve recalculated: 168/2 = 84 A per string against 108 A at 1 hour, about 1.4 h. Correct.
- B-21 decision: one block outside limits and String 2 in service since 2024-03-19 (under 36 months) means replace block 3 only. Correct.
- Spare block FT2503-0418 meets all four tests in manual 8.8 and FT2503-0421 does not. Correct choice.
- Fan kit 848-2216, G3 date code 2119 so JP4 moves A to B, speed 2,000 to 4,600 rpm, kit screws, label, firmware 3.22: all match TSB-24-07.
- Job times and latest starts recalculated from Table 3-1, the 03:30 finish and Cheyenne's 00:30 to 01:30 slot. All consistent.
- Job 1, 2 and 3 steps compared line by line with manual 7.2, 6.3, 6.7, 8.2 and 8.3. Order, torques and limits match.
- Link order and sense lead position checked against Figure 8-1; the G3 board drawing checked against Figure 6-1. Both correct.
- Part numbers, bins, quantities, serials and calibration dates checked against the plant record. All match.
- Dates checked: 72 hours ends Sun Sept 20, next test Fri Oct 16, fans reach 50,000 h in late March 2027. Correct.
- All 14 page images viewed. No overlaps or unreadable parts.
- Back-out table in section 10 walked through case by case. Row F is unsafe in one case, and row K conflicts with step 3.42.

Inspector 2:

- Rectifier rule: 168 A against 80% of 5 x 50 A = 200 A. Correct.
- Battery reserve: 84 A a string against 108 A; Table 10-3 interpolates to about 1.4 h with two strings and about 2.4 h with three. Correct.
- Block choice: String 2 is about 30 months in service with only block 3 outside limits, so one block is replaced. FT2503-0418 meets all of 8.8 and FT2503-0421 does not. Correct.
- Fan kit: 848-2216, serial date code 2119 so JP4 moves to B, 2,000 to 4,600 rpm, 0.6 N·m. Matches TSB-24-07.
- Order and times: 20/45/80 min from Table 3-1, finish by 03:30, latest starts 01:10, 02:30 and 01:55. All recompute correctly.
- Battery test: 72 h inhibit, re-enable Sept 21, next third Friday Oct 16. Correct.
- Parts, bins, serials, calibration dates and alarm times checked against the plant record and SC3 export. All match.
- Steps compared line by line with manual 7.2, 6.3, 6.7, 8.2 and 8.3. Sequence and limits match; the step 3.33 polarity check does not work as written.
- Drawings compared with manual Figures 2-1, 6-1 and 8-1 and the TSB jumper figure. They match and are readable.
- Back-out rows in section 10 traced against the steps. Problems found in row F and row K.
- All 14 page images viewed. No clipped or overlapping text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. R-14 on G3: the fan has failed (0 rpm at 100% command), so replace the fan by manual 6.3 and 6.7. Use kit 848-2216 (bin C-2), not the withdrawn 848-2210 that is also in stock. Serial RM50-2119-00473 is week 19 of 2021, before 2140, so TSB-24-07 requires jumper JP4 to be moved from A to B. Use the new kit screws, 0.6 N·m. Accept at 2,000 to 4,600 rpm (bulletin), not 2,400 to 5,200 (manual).
   - The work **agrees**
2. G3 capacity check: the five remaining rectifiers give 250 A, 80% is 200 A, and the load is 168 A (67% of 250 A), so it is a go. After repair, six modules share about 28 A each, limits about 25 to 31 A.
   - The work **agrees**
3. D-03 on B-07 (OVRN B feed): test point L reads 0 V, so the main fuse is open. Fit a 30 A fuse 848-4130 and then a new 0.18 A alarm fuse 848-4100, in that order. First the OVRN input breaker must be open and L to return must read above 10 kΩ with the carrier out. Cable is 8 AWG, the minimum for 30 A. Load side must be within 0.3 V of the bus. After OVRN closes its breaker, B-07 should carry about 10 A (limit 24 A) and A-07 should fall from 20.6 A to about 10 A.
   - The work **agrees**
4. B-21 on string 2: only block 3 is outside 13.10 to 13.90 V (12.42 V), and the string has been in service since 2024-03-19 (about 30 months, under 36), so replace one block and not the string. Use spare FT2503-0418 (charged 2026-07-20, 12.98 V). FT2503-0421 fails the rule: last charged 2025-11-10 and 12.71 V, below 12.80 V. Use one hardware kit 848-3305, torque 8.0 N·m (71 in-lb), remove link 2–3 first, and put the midpoint sense lead back.
   - The work **agrees**
5. Reserve check with CB-S2 open: 168 A over two strings is 84 A each, below the 108 A one-hour figure in Table 10-3 (limit 216 A total), so it is a go. Before closing the breaker the string must read 50.4 to 53.5 V and be within 3.0 V of the bus. Recharge limit of 51 A equals 0.1 × 510 Ah.
   - The work **agrees**
6. Order and times: G3 must be restored and R-14 cleared before string 2 is opened. B-07 can go at any stage but must fit 00:30 to 01:30, when Cheyenne Abebe is at the OVRN cabinet. Manual allowances are 45, 20 and 80 minutes. All work must finish by 03:30, so the battery job must start by 02:10, G3 by 01:25 if it is to be followed by the battery job, and the fuse by 01:10. Either G3, fuse, battery or fuse, G3, battery fits. If G3 is not restored, the battery job does not go ahead.
   - The work **differs, and the work is right**: Same order, but latest starts are 15 minutes earlier because it allows for closing down before 03:30.
7. Automatic battery test: inhibit at menu 4-3 before opening string 2 and leave inhibited for 72 hours after it is returned, to early Sunday September 20. This takes in the test scheduled for Friday September 18 at 02:00. Then enable it; the next 3rd-Friday test is October 16. Block voltages are due again at 24 hours and 7 days (September 18 and 24), with the new block allowed 12.90 to 14.20 V in the first 7 days.
   - The work **agrees**
8. Alarms for the NOC: D-03, R-14 and B-21 stand at the start. M-01 (maintenance mode, 4 hour limit), R-02 (G3 out) and B-24 (CB-S2 open) are expected during the work. B-21 may come back within 72 hours. P-01, P-02 or a new R-series alarm on another rectifier means stop.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
