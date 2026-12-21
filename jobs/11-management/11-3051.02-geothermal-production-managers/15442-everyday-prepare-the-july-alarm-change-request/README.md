# Prepare the July alarm change request

[All jobs](../../../README.md) › [Management](../../README.md) › [Geothermal Production Managers](../README.md) › everyday assignment for O\*NET task 15442

> **O\*NET task:** Identify opportunities to improve plant electrical equipment, controls, or process control methodologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a month of control system alarms at a geothermal power plant and complete the form that sets out exact alarm changes, repairs and tuning. |
|:---|:---|
| Employer (invented) | Kinzie Renewable Operations, LLC, Chicago, IL |
| To hand over | Completed alarm change request form (Excel workbook, six sheets) |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 28) |
| Left for a person after the AI | **18 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 17 minutes, 18 minutes, 21 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Folake Sanders, Vice President, Plant Operations  
> **To:** Sean Yoshida, Geothermal Production Manager  
> **Cc:** Nadia Begay; Sophia Crawford  
> **Date:** Monday, August 10, 2026  
> **Subject:** Buckbrush Flat: alarm change request from the July review
>
> Mr. Yoshida,
>
> Our operators at the Chicago console took about 200 alarms a day from Buckbrush Flat in July, against our limit of 150. Please carry out the July alarm review and prepare the alarm change request for the plant control system.
>
> Please complete form BBF-IC-FRM-014, all six sheets, and return it to me as an Excel workbook by Friday, August 14. Ms. Crawford has opened MOC No. BBF-MOC-2026-031 for it and has placed the number on the form.
>
> The request should cover:
>
> - the ten most frequent alarms in July;
> - every alarm that stood for more than 24 hours;
> - any other alarm that is built the same way and has the same fault.
>
> For each one, state the cause and what we should do about it: change the alarm, repair the equipment, retune the loop, or leave it as it is. Ms. Begay will load the settings directly from the change list, so please give exact values and logic. Please also estimate what July would have looked like with the changes in place.
>
> The MOC committee will decide on the request on Wednesday, August 19. Please leave the approval block unsigned.
>
> The folder contains the July event journal, a historian extract, the master alarm database, the alarm philosophy, the turbine maker's settings sheet, Ms. Begay's field findings, the current work order list and the blank form.
>
> Thank you for your attention to this.
>
> Folake Sanders  
> Vice President, Plant Operations  
> Kinzie Renewable Operations, LLC  
> Chicago, Illinois

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Alarm\_Event\_Log\_BBF\_2026-07.csv](inputs/Alarm_Event_Log_BBF_2026-07.csv) · CSV table, 962 KB
- [BBF-IC-DB-002\_Master\_Alarm\_Database\_rev7.xlsx](inputs/BBF-IC-DB-002_Master_Alarm_Database_rev7.xlsx) · Excel workbook, 38 KB
- [BBF-IC-FRM-014\_Alarm\_Change\_Request\_MOC-2026-031.xlsx](inputs/BBF-IC-FRM-014_Alarm_Change_Request_MOC-2026-031.xlsx) · Excel workbook, 14 KB
- [BBF-IC-PHL-001\_Alarm\_Philosophy\_rev4.pdf](inputs/BBF-IC-PHL-001_Alarm_Philosophy_rev4.pdf) · PDF, 8 KB
- [BBF\_Historian\_Extract\_July2026.xlsx](inputs/BBF_Historian_Extract_July2026.xlsx) · Excel workbook, 474 KB
- [BBF\_Work\_Orders\_2026-08-07.xlsx](inputs/BBF_Work_Orders_2026-08-07.xlsx) · Excel workbook, 7 KB
- [Begay\_2026-08-06\_field\_findings.eml](inputs/Begay_2026-08-06_field_findings.eml) · email, 4 KB
- [KD-7714\_Turbine\_Generator\_Alarm\_Trip\_Settings.pdf](inputs/KD-7714_Turbine_Generator_Alarm_Trip_Settings.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BBF-IC-FRM-014\_Alarm\_Change\_Request\_MOC-2026-031.xlsx](output/BBF-IC-FRM-014_Alarm_Change_Request_MOC-2026-031.xlsx) · Excel workbook, 30 KB
- [BBF\_July\_2026\_Replay\_by\_Alarm.xlsx](output/BBF_July_2026_Replay_by_Alarm.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Sanders,
>
> The alarm change request for BBF-MOC-2026-031 is complete on all six sheets, and the approval block is unsigned. I have added a second workbook that shows the July replay alarm by alarm, in case the committee wants to check the estimate.
>
> **Result**
>
> | | July | Estimate with changes | Limit |
> |---|---|---|---|
> | Alarms per day | 200 | 39 | 150 |
> | Total alarms | 6,196 | 1,218 | – |
> | Days over 300 alarms | 3 | 0 | 0 |
> | Alarms standing over 24 hours | 8 | 2 | fewer than 5 |
>
> - **Basis:** The estimate takes no credit for repairs or for deadband.
> - **Real events:** The four real low levels, five inhibitor losses, 13 fan group trips and 27 running vibration alarms on Unit 2 fan 18 would all still have alarmed.
> - **Targets still missed:**
>   - The ten most frequent alarms would still make up 66% of the total, against a target of 5%.
>   - 54% of alarms would still be High priority, against about 5%.
>   - The worst 10 minutes would still hold 20 alarms, against 10. That was the Unit 2 trip on July 18.
>
> **The change list has 80 lines.** The form had 40 rows, so I extended it. The same faults were on similar alarms, including all 12 fan groups and all 36 fan vibration switches.
>
> **Alarms left as they are**
> - **AI-4107 (gas detector):** It is a safety alarm, so this form cannot change it. The sensor needs replacing; until then every alarm is answered as real.
> - **LI-4201 (fire water tank):** It is also a safety alarm, and it was correct during the permitted inspection.
> - **PDI-1262 (Unit 1 oil filter):** The alarm is valid and the filter needs changing. I set an interim call-out at 30 psi, because nothing else warns before the bypass opens at 35 psi.
>
> **For the committee to decide on August 19**
> 1. Do you accept wider restart points for the fan groups? Group F would restart at 16.2 psia and group E at 14.4. This is a control change, not an alarm change; without it the groups keep restarting at night.
> 2. Can the Unit 2 fan 18 belts be moved up from August 21 to August 18? The running vibration alarms reached six on July 31.
> 3. Do you accept TI-2215 (Unit 2 generator bearing) at 195 °F instead of 185 °F? It is the maker's alarm value, but it is closer to the 210 °F trip.
>
> **For Ms. Begay to confirm before the load**
> - The names PDY-1130, PDY-2130 and PW4_OOS are mine.
> - I assumed the PW-2 and PW-3 temperature signals use the radio.
> - The LIC-1120 tuning values (gain 1.2, reset 8.0 min) are starting points. The valve test comes first.
> - New work orders are needed for the LV-1120 valve test and the LIC-1120 retune.
>
> I dated the request August 14; please change it if it goes in earlier.
>
> Files are in output/:
> - BBF-IC-FRM-014_Alarm_Change_Request_MOC-2026-031.xlsx
> - BBF_July_2026_Replay_by_Alarm.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 18 minutes | 2 | 2 |
| Without it | 22 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All six sheets are complete, current settings match the plant database, and the proposed settings follow the company's alarm rules and the turbine maker's limits. The known slips are in remarks and change no setting, total or decision.
- **Nothing** (the middle answer). All six sheets are complete, the settings follow the plant's rules, and my own recount of July gave the same 1,218 alarms. The known slips are in side remarks and change no setting, total or decision.
- **Nothing**. All six sheets are complete, settings are exact and follow the plant's own rules, and July totals match the journal. The slips are wording, one stale repair date and one omitted event; none changes a setting or decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**
  - Reword the sheet 2 remark so the wash is credited only with Unit 1's 231 alarms, and say Unit 2's 81 remain unless a Unit 2 wash is raised. (10 minutes)
  - Ask Ms. Begay whether the gas detector sensor arrived and was fitted, then update its sheet 6 entry to show it done, or late with a new date. (10 minutes)
- **22 minutes** (counts)
  - Reword the sheet 2 remark so the wash is credited only to Unit 1's 231 alarms, and say Unit 2's 81 remain unless a Unit 2 action is added to sheet 6. (10 minutes)
  - Ask Ms. Begay whether the sensor arrived and was fitted, then record it as done, or late with a new date, on sheet 6 and match the mentions on sheets 1 to 3. (12 minutes)
- **22 minutes**
  - Reword the sheet 2 remark so the wash is credited only with Unit 1's 231 alarms, and say Unit 2's 81 remain unless a Unit 2 wash is raised on sheet 6. (10 minutes)
  - Ask Ms. Begay whether the gas detector sensor was fitted, then update its sheet 6 entry to done, or late with a new date, and match the other mentions. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The form says the remaining condenser pressure alarms, 231 on Unit 1 and 81 on Unit 2, will fall when the Unit 1 condenser is washed. That wash cannot reduce Unit 2's 81 alarms, and no Unit 2 wash is planned. *(reasoning or advice)*
2. Replacement of the faulty gas detector sensor is shown as still to do, but due August 12, two days before the form's own date. The form should say whether it was done or is late, or give a new date. *(fact or figure)*

Slips that would do no harm:

1. The safety screening and the list of real events say four real low-level events would still alarm. There were five: the Unit 2 low level during the July 18 trip is left out. It would still alarm, so settings and totals are unaffected. *(missing)*

The verdict: A thorough, accurate alarm request: the July counts check out against the journal and the settings are exact enough to load. Before the committee meets, correct the claim that washing Unit 1 helps Unit 2, and update the gas sensor's already-past due date.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Gives exact, load-ready settings and logic for 80 alarm lines, each justified by the site rules and tested by replaying July's journal. | Gives exact, loadable settings for 80 alarm lines, each tied to a cause, the site rules and a replay of July. | The 80-line change list gives exact, rule-checked settings and logic, including every like-built alarm, ready for the I&C supervisor to load. |
| What holds it back | It wrongly credits the Unit 1 condenser wash with cutting Unit 2 alarms, and lists the gas sensor replacement with a date already past. | It implies washing Unit 1's condenser will cut Unit 2's alarms, and leaves the gas detector repair with a due date already past. | It wrongly suggests washing the Unit 1 condenser will cut Unit 2's alarms, and lists the gas sensor repair with a due date already past. |
| Why this grade | All six sheets are complete, the settings can be loaded as written, and safety alarms are left alone. The confirmed errors sit in remarks and one due date, not in the settings or totals. | All six sheets are complete, the settings follow the site's rules and real events still alarm. The two confirmed mistakes are in remarks and a repair date, not in what gets loaded, and are quickly corrected. | All six sheets are complete, causes are correct, safety alarms are left alone, and the July estimate is replayed conservatively. The confirmed errors are in remarks and one date; none changes a setting or the committee's decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All six sheets are complete, with exact settings, sound causes and a checkable estimate. The slips, such as a repair date one day before the meeting, change no setting and can be settled in a quick word.
- **Nothing** (the middle answer). All six sheets are complete, the settings are exact and follow the plant's rules, and the main July counts match the journal. The remaining slips change no setting or decision, and the loose-bracket repair is already scheduled.
- **Nothing**. All six sheets are complete, with exact settings, sound causes, untouched safety alarms and an honest estimate. The small gaps change no setting or decision; the bracket repair is already scheduled, and the belt date needs only a call.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **17 minutes**
  - Take the belt question off the committee's list and ask Maintenance or Ms. Sanders now to approve August 18, keeping the repair sheet's date in step with the answer. (5 minutes)
  - State the loose mounting bracket as the cause on VSH-1407's change-list line, and add its repair, work order 26-1010 due August 21, to the field repairs sheet. (12 minutes)
- **18 minutes** (counts)
  - Take the belt question off the committee's list, ask Maintenance or Ms. Sanders now for August 18, and make the repair sheet's date match the answer. (6 minutes)
  - Check the switch's July alarms against fan starts, then add the loose bracket to its change-list reason and its repair (WO 26-1010, August 21) to the repair sheet. (12 minutes)
- **21 minutes**
  - Take the belt question off the August 19 committee list, ask Maintenance or Ms. Sanders now to approve August 18, and keep the form's repair date matching. (6 minutes)
  - State the loose mounting bracket as the likely cause on the switch's change-list line, and add its repair (WO 26-1010, owner, August 21) to the field actions sheet. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The message asks the committee to decide on August 19 whether a fan belt repair can move up to August 18, the day before it meets. The question should go to Maintenance or Ms. Sanders now, or the date should change. *(reasoning or advice)*
2. Vibration switch VSH-1407 keeps 27 of its 28 alarms after the change, yet the request never says why. The work order list shows a loose mounting bracket (WO 26-1010); that cause and repair should be on the form. *(missing)*

Slips that would do no harm:

1. The message's list of targets still missed leaves out rapidly repeating alarms: the estimate is 1 against a target of 0. The form shows the figure but does not mark it as missed, as it does for others. *(missing)*
2. The replay workbook says 10-second data supports the zero estimate for the new Unit 2 pressure-difference alarm. That data covers only Unit 1; Unit 2 has hourly figures only. The zero is still reasonable. *(fact or figure)*

The verdict: The alarm counts, causes, settings and July estimate hold up when recalculated, and the change list is exact enough to load. Two things need fixing: a repair date that falls before the meeting asked to approve it, and a loose vibration switch left unexplained.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Gives 80 exact, loadable setting lines, each tied to site rules, and shows from July's records that the real events would still alarm. | It gives exact, loadable settings for 80 alarm lines, carries each fix to like-built alarms, and proves the real July events would still alarm. | The 80-line change list gives exact, loadable settings and logic for every like-built alarm, and the replay shows the real events still alarm. |
| What holds it back | It asks the August 19 committee to approve an August 18 repair, and never explains the fan switch alarms caused by a loose bracket. | It asks the August 19 committee to approve a belt repair for August 18, and never explains the loose bracket behind VSH-1407's remaining alarms. | It never explains why fan vibration switch VSH-1407 keeps alarming, though an open work order shows a loose bracket. |
| Why this grade | All six sheets are complete, causes are sound, safety alarms are left alone, and the estimate is careful and traceable. The impossible decision date and one missing cause are quick fixes that do not affect the settings to be loaded. | All six sheets are complete, the settings follow the plant's rules and maker's limits, and safety alarms are left alone. The date mix-up and one unexplained vibration switch are quickly fixed and don't affect the settings to be loaded. | All six sheets are complete, with sound causes, exact settings and an honest estimate. Safety alarms are left alone. The badly timed belt question and one unexplained vibration switch are quick fixes that don't affect the settings. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the July counts from the event journal: 6,196 alarms, 199.9 a day, 3 days over 300, 51 busy 10-minute periods, peak 20, 7 chattering alarms and the priority mix all match sheet 2.
- Recalculated the top ten (counts, percentages, medians, chattering flags): all match sheet 3.
- Recalculated the standing alarms over 24 hours: the same eight alarms and the same hours as sheet 4.
- Replayed July independently against the proposed delays, command logic, start bypass and A/B merge: 1,218 alarms, PY-1130 231, PY-2130 81, 2 busy periods, 65.6 % top-ten share, High 653 / Medium 268 / Low 297. All match.
- Reproduced the deadband side figure of 1,053 from the hourly historian data: matches.
- Compared the current settings on all 80 change lines with database Rev 7: no errors.
- Checked proposed limits, deadbands, delays and priorities against PHL-001 rev 4 and KD-7714: they comply.
- Checked the fan trips (13), real low levels (4), inhibitor losses (5), fan 18 running alarms (27), start-bypass timing and pump changeover times against the journal: all correct.
- Checked the historian claims (TI-2215 maximum 191.1 degF, about 9 degF above U1 when hot, 32.0 psia on July 1, A/B within 0.3 psi, 0.6 % output steps): all correct.
- Checked the work orders against sheets 3 to 6: the work order for VSH-1407 is missing.
- Checked action dates against the August 19 committee date: the fan 18 belt decision comes after the date it is meant to approve.
- Compared the form template with the submission: no form text altered, approval block unsigned. The page images I opened (form pages 1 to 5 and 11, replay page 1) are readable.

Inspector 2:

- Rebuilt the July journal from the CSV: 6,196 ALM records, 199.9 a day, 3 days over 300, 51 ten-minute periods over 10, peak 20, 7 chattering alarms. All match sheet 2.
- Recomputed the ten most frequent alarms (counts, shares, median durations, chattering flags). All match sheet 3.
- Recomputed the standing alarms over 24 h and their hours. The same eight alarms and the same hours as sheet 4.
- Replayed July against the sheet 5 settings with my own code: 1,218 alarms, 39.3 a day, H 653 / M 268 / L 297, PY-1130 231, PY-2130 81, worst day 71, top-ten share 65.6%. All match.
- Checked the claimed real events: 4 low levels, 5 inhibitor losses, 13 fan group trips and 27 running vibration alarms on fan 18. All are in the journal and all survive the replay.
- Recomputed the deadband-credit figure of 1,053 from the hourly historian minimums. It matches.
- Compared all 76 existing alarms on sheet 5 with the master database for current limit, deadband, delays and priority. No differences.
- Checked proposed limits, delays, deadbands and priorities against PHL-001 and KD-7714. They comply.
- Checked historian claims (TI-2215 max 191.1, AI-4107 max 12.3, condenser 32.0 psia, 0.6% valve output steps). Correct.
- Compared the submitted form with the blank form: no original text altered, approval block unsigned. Viewed six of the form's page images and found nothing cut off or overlapping.
- Checked sheet 6 and the message's dates against the work order list and the August 19 committee date. One date conflict found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. July performance, counting ALM records only: 6,196 alarms, 199.9 per day, 8.33 per hour, 3 days above 300, 51 ten-minute periods above 10 alarms (1.14 % of 4,464), peak 20 at 17:00 on July 18 (Unit 2 trip), ten most frequent = 82.4 %, priority mix High 73.3 %, Medium 23.7 %, Low 3.0 %. Seven alarms chatter (3 or more in 60 s): LIC-1120 PVLO, FI-3051 PVLO, FI-3021 BADPV, PI-1130A, PI-1130B, PI-2130A, PI-2130B.
   - The work **agrees**
2. Ten most frequent alarms: LIC-1120 PVLO 1,572; FI-3051 PVLO 1,236; FI-3021 BADPV 461; TI-2215 PVHI 342; PI-1130A PVHI 301; PI-1130B PVHI 299; AI-4107 PVHI 264; XA-2456 220; XA-1456 218; VSH-2418 195.
   - The work **agrees**
3. Eight alarms stood more than 24 hours: PDI-1262 PVHI, PI-3041 PVLO, FI-3041 PVLO, FI-3054 PVLO and TI-3045 BADPV all month (744 h); PI-3112 PVLO about 409 h in three spells; PI-3111 PVLO about 335 h in two; LI-4201 PVLO 52.3 h. Dispositions: change the filter element under WO 26-0899 and shelve by shift until then; disable the PW-4 group while the well is idle, with a named restore step; suppress PI-3111/3112 on run status XS-3111/3112 with up to 30 s start bypass; leave LI-4201 unchanged (SAF class, planned inspection under permit).
   - The work **agrees**
4. LIC-1120 PVLO: keep the limit at 45 % and High priority; on-delay 60 s (within 25 % of 6 min); deadband about 2 %, because the 5 % starting value would put the return point at 50 %, above the 48 % set point. The cause is a hunting loop since the June 24 positioner change, so run a valve signature and retune. A 60 s delay leaves 7 of 1,572. Apply the same settings to LIC-2120.
   - The work **agrees**
5. TI-2215 PVHI: raise the limit from 185 to 195 degF per KD-7714 (same as TI-1215), deadband 3 degF, delay no more than 5 s (maker limit, not the 60 s in the table), High. The July maximum was 191.1 degF, so the count falls from 342 to 0. FI-3051 PVLO: keep 1.0 gph, deadband about 0.25 gph, delay about 120 s or longer, priority High to Medium (about \$350k, 8 h); 5 real losses remain of 1,236, and the dampener is repaired under WO 26-0979. A 15 s delay would leave 47.
   - The work **agrees**
6. Condenser pressure: delete PVHI on PI-1130A/B and PI-2130A/B; add one PVHI on PY-1130 and PY-2130 at 28 psia, deadband 1.0 psi, delay 15 s, High; add an A/B deviation alarm at 1.0 psi, 60 s, Low. Replay with the 15 s delay alone leaves about 231 on Unit 1 and 81 on Unit 2; the July 22 trend shows the deadband would cut that day from 16 to about 1. FI-3021 and FI-3031 BADPV: 60 s delay, Low; counts fall from 461 to 4 and from 62 to 0.
   - The work **agrees**
7. Fan group stopped alarms: alarm only when the group is commanded to run and feedback is lost for 10 s, on all 12 groups, Medium. Matching XA alarms to HS STOP commands leaves 4 uncommanded stops on XA-1456 and 6 on XA-2456. VSH-2418: start bypass up to 30 s removes 168 of 195 and leaves 27 while running, all from July 9 on; priority Low; repair under WO 26-0977. The staging band of 0.6 psi is smaller than the 0.8 to 0.9 psi effect of stopping a group, so widen it. AI-4107 is SAF class: no change to limit, delay or priority; replace the sensor under WO 26-0960.
   - The work **agrees**
8. With these settings, no credit for repairs or for deadband, July falls to about 1,230 alarms, or 40 per day and 1.7 per hour. Two ten-minute periods stay above 10 (the unit trips) and standing alarms drop from 8 to 2. Results vary modestly with the delays chosen and with how the A/B pair is merged.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
