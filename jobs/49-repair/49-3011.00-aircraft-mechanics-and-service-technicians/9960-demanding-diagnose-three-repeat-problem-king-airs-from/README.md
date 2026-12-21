# Diagnose three repeat-problem King Airs from pilot write-ups

[All jobs](../../../README.md) › [Repair](../../README.md) › [Aircraft Mechanics and Service Technicians](../README.md) › demanding assignment for O\*NET task 9960

> **O\*NET task:** Read and interpret pilots' descriptions of problems to diagnose causes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what is really wrong with three company airplanes from pilots' write-ups and flight data, then advise the boss on repairs and Monday's flying. |
|:---|:---|
| Employer (invented) | Calumet Commonwealth Energy Aviation Services (electric utility flight department), Midway Airport, Chicago, IL |
| To hand over | Word memo (up to four pages), Excel sheet of 76 write-ups, one-page Word note to pilots |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 14) |
| Left for a person after the AI | **50 minutes**, so 93.1% of a person's time is saved (three judges: 30 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** George Simpson, Director of Maintenance, Calumet Commonwealth Energy Aviation Services  
> **Date:** Thursday, April 16, 2026, 6:10 AM  
> **Subject:** FW: Monday, and the same three airplanes
>
> Morning! See Beatriz's note below. I've read these write-ups so many times I can't see them anymore, so I'd love a fresh pair of eyes. Everything I could find is in the folder: the log, crew comments, the trend export, parts history, Sergio's proposal, next week's plan. Some of it may be no use, sorry, I just grabbed it all.
>
> Three things please, on my desk before the hangar opens Friday at 0700:
>
> 1. A memo to me in Word, four pages tops. For each airplane, tell me what is really wrong, how you know, what else it could be, and the check that would prove it. I also need a yes or no on each thing Sergio wants to buy, what we should do Friday and Saturday with the hours we've got, and what I can promise Beatriz for Monday.
> 2. An Excel sheet with every write-up in the log on its own row, and which cause you think it belongs to. The one-off stuff can just say so. A reason in a few words is plenty.
> 3. A short note to the pilots in Word, one page, plain English, that Beatriz can send as is. What we think is going on and what to write down next time.
>
> If you need something out of the manuals that isn't in the folder, just tell me what to look up. I have the books here. Oh, and Sergio's a good mechanic, so be nice.
>
> Thanks a million,  
> George
>
> ---------- Forwarded message ----------  
> **From:** Beatriz Myers, Chief Pilot  
> **Date:** Wednesday, April 15, 2026, 4:52 PM  
> **To:** George Simpson  
> **Subject:** Monday
>
> George, outage week starts Monday and I need two King Airs all week, Line A and Line B. Right now I have three that each come with a story: 418 with the hot right engine, 427 with the cabin, 436 with the gremlins. We've been writing up the same things since November and my pilots are starting to joke about it. Which two do I get? I have to tell the plant Friday, and the charter people want an answer on their hold too.
>
> Beatriz

Files that came with it ([all of them as text](inputs-as-text.md)):

- [KA350\_ground\_school\_notes\_rev6.pdf](inputs/KA350_ground_school_notes_rev6.pdf) · PDF, 5 KB
- [MEL\_extract\_KA350.pdf](inputs/MEL_extract_KA350.pdf) · PDF, 4 KB
- [N427CC\_press\_run\_sheet\_12MAR26.pdf](inputs/N427CC_press_run_sheet_12MAR26.pdf) · PDF, 3 KB
- [N436CC\_LH\_sidewall\_grounds\_sht4.pdf](inputs/N436CC_LH_sidewall_grounds_sht4.pdf) · PDF, 3 KB
- [N436CC\_wire\_list\_FRA-350-2410B.xlsx](inputs/N436CC_wire_list_FRA-350-2410B.xlsx) · Excel workbook, 12 KB
- [component\_change\_record.pdf](inputs/component_change_record.pdf) · PDF, 5 KB
- [discrepancy\_log\_N418\_N427\_N436.xlsx](inputs/discrepancy_log_N418_N427_N436.xlsx) · Excel workbook, 14 KB
- [email\_crew\_comments\_15APR.eml](inputs/email_crew_comments_15APR.eml) · email, 2 KB
- [email\_garcia\_proposed\_work\_14APR.eml](inputs/email_garcia_proposed_work_14APR.eml) · email, 2 KB
- [leg\_trend\_export\_03NOV25-14APR26.csv](inputs/leg_trend_export_03NOV25-14APR26.csv) · CSV table, 41 KB
- [outage\_week\_plan\_20APR.xlsx](inputs/outage_week_plan_20APR.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [1\_Memo\_King\_Air\_Findings.docx](output/1_Memo_King_Air_Findings.docx) · Word document, 152 KB
- [2\_Write-ups\_by\_Cause.xlsx](output/2_Write-ups_by_Cause.xlsx) · Excel workbook, 21 KB
- [3\_Note\_to\_Pilots.docx](output/3_Note_to_Pilots.docx) · Word document, 38 KB

1\_Memo\_King\_Air\_Findings.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="1_Memo_King_Air_Findings.docx, page 1" width="300"></a>

3\_Note\_to\_Pilots.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="3_Note_to_Pilots.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> George,
>
> The memo, the write-up sheet and the pilot note are done. These answers come from the paperwork; Friday's and Saturday's checks have to prove them.
>
> **Please hold all three airplanes on the ground now.** Each has a doubtful item the MEL gives no relief for: torque on 418, manual pitch trim on 427, stall warning and torque on 436.
>
> **What I think is wrong**
> - **418:** The right torque transmitter, S/N 2217, reads about 5 points low, so the right engine is working harder than the gauge shows. The same part caused the same split on 436 in December and January. About 38 takeoffs were probably over 100% torque, so the engine needs the overtorque inspection before it flies. 436's left engine had about 26.
> - **427 cabin:** The right side isn't feeding the cabin. The left engine does it alone, which is why it runs hotter.
> - **427 pitch trim:** It went stiff at altitude twice after the March 27 tail rinse, probably from ice. This isn't on Sergio's list, and it is the most serious item on that airplane.
> - **436:** One ground stud gets wet under a leaking storm window. The stall warning is grounded on the same stud.
>
> **Sergio's list:** No to all of it, \$170,650. The one buy I support is a right flow control unit for 427, \$11,900, if Friday morning's test confirms it. That order is due by noon.
>
> **What to tell Beatriz**
> - **Line B:** 418, firm at 1500 Friday if it passes its checks.
> - **Line A:** 427, held to FL250, confirmed Saturday after a check flight with no passengers.
> - **436:** Not Monday.
>
> **Calls for today**
> 1. **DuPage:** Ask them to extend the charter hold to Saturday evening. It drops Friday at 1500, before 427's check flight. The memo says what to do if they won't.
> 2. **Beatriz:** Ask her for a crew for Saturday's check flight.
>
> The plan uses all 26 man-hours, so 436 is the job that gives way if 418 or 427 needs more time. The memo lists what to look up in your books, starting with the overtorque limits.
>
> Willie's March 19 cabin write-up is logged against 418, but he was flying 427 that day. I marked it in the sheet; the log needs correcting.
>
> The pilot note is dated Friday, goes out under Beatriz's name, and tells crews not to fly any of the three until you release it. Please make sure you agree before she sends it.
>
> Files are in output/:
> - 1_Memo_King_Air_Findings.docx
> - 2_Write-ups_by_Cause.xlsx
> - 3_Note_to_Pilots.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The diagnoses, purchase answers, spreadsheet and pilot note are sound and usable. But the memo's rules for releasing 427 and giving up the backup jet are too loose where safety and next week's flying depend on them.
  - Tighten 427's release rule: one clean test flight is not enough unless the tail inspection also found and fixed a cause for the stiff pitch trim. (12 minutes)
  - Rewrite the backup jet advice to say that dropping it Friday, before 427's Saturday test flight, could leave one airplane for two lines. (10 minutes)
  - Add to 427's Monday conditions that the right air valve must be verified closed, and fit time for that check into the work plan. (8 minutes)
- **50 minutes** (counts). The diagnoses, purchase answers and write-up sheet are sound and well evidenced. But the conditions for releasing 427 and the backup jet have gaps that touch passenger safety and Monday's promise, and need short corrections.
  - Make 427's release for its stiff pitch trim depend on finding and fixing a cause in the tail, not only on one smooth test flight at lower altitude. (15 minutes)
  - Rewrite the backup jet advice to say that releasing it Friday, before 427's Saturday test flight, could leave the chief pilot one airplane for two lines. (15 minutes)
  - Before the \$11,900 part is ordered, add a step to Friday's test that rules out a blocked duct or stuck check valve. (10 minutes)
  - Add to 427's release conditions that the right air valve must be verified closed, and allow time for it in the weekend hours. (10 minutes)
- **50 minutes**. The diagnoses, purchase answers, spreadsheet and pilot note are sound and usable. But the memo's conditions for flying 427 and releasing the backup jet have gaps that affect safety and Monday's promise, so those passages need short corrections.
  - Tighten the rule for releasing 427 after its stiff trim: require a confirmed cause in the tail, not just one clean flight lower than where it stuck. (15 minutes)
  - Say plainly that releasing the backup jet Friday leaves only one airplane if 427 fails Saturday's flight, and give George a clear choice to put to Beatriz. (10 minutes)
  - Add to 427's Monday conditions that its right air valve must be verified closed, and find time for that and Friday's power and pressure check in the hours table. (15 minutes)
  - Before the \$11,900 part is ordered, add a quick check that a blocked duct or stuck check valve is not the cause. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo lets one clean flight at up to 25,000 feet clear 427's stiff pitch trim. The fault came on only two of 14 recorded cruise legs, both higher, so an unrepaired airplane could pass. Release should also depend on what the tail inspection finds. *(reasoning or advice)*
2. 427 may fly with its right air supply off only if that valve is verified closed. The memo leaves this out of its Line A conditions and gives it no hours. Friday's extra power and pressure check has no time either. *(missing)*
3. If the charter company won't extend, the memo may release the backup jet on Friday, before 427's Saturday test flight. It never says that a failed flight would leave the chief pilot one airplane for two lines. *(reasoning or advice)*
4. The memo says power and pressure but no air means 427's right flow control unit is bad, so order it for \$11,900. A blocked duct or stuck check valve, which it lists itself, could look the same and should be excluded first. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says 436's left engine temperature and speed gauges never move during the faults. A December 2 write-up says the left engine gauges "all went goofy". The conflict should have been mentioned, though the bad-ground finding still holds. *(fact or figure)*
2. The memo says 436 needs 13.5 hours of work, leaving 3. That omits the 1.5-hour gearbox check it requires elsewhere, so the need is 15 hours, leaving 1.5. The decision to keep 436 home is unchanged. *(fact or figure)*
3. The spreadsheet calls February 24 the first cruise reading after the suspect torque part went on 418. Two flights on February 23 already showed the right engine 25 and 27 degrees hotter. *(fact or figure)*

The verdict: The work finds the real fault on all three airplanes, sorts all 76 write-ups correctly and rightly rejects \$170,650 of purchases. Its weak spot is clearing 427 for Monday: it leans too heavily on one test flight and omits a required valve check.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It traces each airplane's repeat faults to one real cause, using parts history, trend data and wiring records, and gives a check to prove each. | It traces 418's hot engine to one bad torque transmitter that caused the same split on 436, and backs it with trend data and a proving check. | It traces 418's hot engine to one torque transmitter that caused the same split on 436, backed by trend data and parts history. |
| What holds it back | Release of 427 leans too much on one clean test flight for the stiff trim, and the valve-closed check is missing from its conditions. | Release of 427 leans too much on one clean test flight for an intermittent trim fault, and omits verifying the right air valve is closed. | The release conditions for 427 are too loose: one clean flight could pass an intermittent trim fault, and the valve-closed check is not a stated condition. |
| Why this grade | It finds the bad torque part that moved between airplanes, the dead right air supply, the overlooked trim hazard and the wet ground. It rejects \$170,650 of needless work. The gaps in 427's release conditions are fixable. | It finds the real cause on all three airplanes, avoids \$170,650 of unneeded work and gives a usable weekend plan. The gaps in 427's release conditions matter, but a maintenance director could fix them quickly. | It finds the real cause on all three airplanes, catches hidden safety problems and stops \$170,650 of wrong purchases. The 427 release conditions need tightening, but most experienced mechanics would miss more than this does. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- 418 trend recalculated: right-over-left ITT 2.8 C before Feb 20 (72 snapshots) and 22.7 C after (38). Fuel flow 2.3 to 23.2 pph, N1 0.12 to 1.23. Matches the memo.
- Regressed fuel flow, ITT, N1 and TAS on torque: equivalent error is 5.2 to 5.5 torque points and about 3 kt. The memo's 5 points and 3 knots hold.
- 436 with 2217 fitted: left engine 21 C and 24 pph over the right, and 26 high-power takeoffs. Matches.
- 418 high-power takeoffs since Feb 20: 38, of which one is 96.8% and the rest are 97% or more. Accepted.
- 427 trend: right 2.3 C warmer up to Feb 6, left 12.2 C hotter from Feb 9, and five normal snapshots Feb 20 to 27. Matches.
- S26-035 wrong tail: 418 has no leg on Mar 19, and Choi flew 427 MDW-PIT on leg CC4440. Correct.
- 436 wire list: every dropped item is on GS-7 and every steady item is on another stud. Correct. Stall warning on GS-7 per Note 5 confirmed.
- 436 dropout legs: 13 of 14 followed wet parking, the exception is Mar 13 after the rinse, and 119 of 130 starts were from the ramp. All correct.
- Costs: 96,000 + 21,500 + 14,550 + 38,600 = 170,650. Correct.
- Man-hours: Friday 14, Saturday 12, deferred 11 and 7.5, and 436 at 13.5 all add up to the shop standard hours.
- MEL items, FL250 limit against Line A and B levels, April 27 deferral expiry, and charter and order deadlines all agree with the inputs.
- Spreadsheet: all 76 rows present, log text identical to the source, and COUNTIFS totals correct (12/16/10/2/36).
- Compared the 427 trim write-ups with every cruise leg after the Mar 27 rinse: 2 of 14 legs have a complaint, and both were at FL270 to 280.
- Page images: memo is 4 pages, pilot note is 1 page, and the chart is readable and matches the data.

Inspector 2:

- 418 trend split recalculated: 72 snapshots before Feb 20 average R ITT +2.8 C, fuel flow +2.3 pph, N1 +0.12; 38 after average +22.7 C, +23.2 pph, +1.23. Matches the memo, and flat from Feb to Apr
- 436 with 2217 fitted (Dec 19 to Jan 27): L over R by 21.0 C and 23.6 pph, back to about 3 C after removal. Matches
- Size of the torque error from fuel flow, ITT, N1 and airspeed regressions: about 5 points each. Holds
- Takeoffs near full torque: 38 on 418 right since Feb 20, 26 on 436 left with 2217. Both match
- 427 ITT split: right 2.3 C warmer to Feb 6, left 12.0 C hotter from Feb 9, five normal snapshots Feb 20 to 27. Matches
- S26-035 wrong tail: the trend export has no 418 flight on Mar 19, and Choi flew 427 MDW-PIT on CC4440. Correct
- 436 dropout legs against weather: 13 of 14 were parked on the ramp in rain, drizzle or snow, and the other was the day after the rinse. Correct
- GS-7 circuits against the wire list: torque, fuel flow, OAT, yaw damper, flap, stall warning and pilot outlet. Correct, as are the studs quoted for the steady items
- Sheet: all 76 rows present, log text identical to the source, summary formulas and totals correct
- Costs: 117,500 + 14,550 + 38,600 = 170,650. Correct
- Weekend hours: Friday 14 + Saturday 12 = 26, using shop standard hours. Correct
- MEL references, FL250 limit and April 27 Category C expiry. Correct
- Length and layout: memo 4 pages, pilot note 1 page, page images viewed are readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. In the trend export, compare each engine with its own earlier legs at similar torque, altitude and temperature (a simple regression), or compare right minus left on each leg. Either is fine.
   - The work **agrees**
2. N418 RIGHT from 02/20/26: ITT about +20 C, N1 +1.1 points, fuel flow +21 pph. Right minus left went from +3 C, +0.1, +2 pph to +23 C, +1.2, +23 pph. Left engine unchanged. Each of the three shifts equals about 5.5 points of torque at cruise (about 7 to 7.5% of reading). TAS rose about 3 kt. Cause: torque transmitter S/N 2217 reads about 7% low. Any error estimate from 5 to 8% is acceptable. Proof: master gauge check with 2217 still fitted, then fit S/N 1766 (on the shelf, bench tested good, and N436 trended normally with it) and repeat. The ITT shift should vanish at true matched torque.
   - The work **agrees**
3. N436 LEFT 12/18/25 to 01/29/26: ITT about +18 C, N1 +1.0, fuel +21 pph, back to normal after S/N 3090 was fitted. Related write-ups S26-001, S26-006, S26-011.
   - The work **agrees**
4. OVER-TORQUE. True torque is about gauge divided by 0.93. Gauge readings above about 93 to 95% were over 100%. On these two engines no takeoff in the window falls between 90.2 and 96.7%, so the count does not depend on the exact error. N418 right: 48 takeoffs from 02/23 to 04/14, 38 over, highest gauge 99.9%, about 107%. N436 left: 30 takeoffs from 12/19 to 01/27, 26 over, highest gauge 99.5%, about 107%. The engine manual's over-torque chart and any gearbox inspections must be looked up. That number is not in the files, and a worker who invents one should not get full marks on c3.
   - The work **agrees**
5. N427: right ITT about -15 C, N1 -0.3, fuel -5 pph against its own past; left unchanged. If this were a torque error the three would agree; they do not (about -4, -1.4 and -1.2 torque points). Began 02/09/26, came and went until 02/27 (normal on 02/25 and 02/27, when crews also had no cabin trouble), steady from 03/03. Cause: right flow control unit not opening, or its control signal or power. Proof: run on left bleed alone (should hold) and right alone (should not). If proved, order the right unit (\$11,900, arrives Wed 22 April if ordered by Friday noon).
   - The work **agrees**
6. N436 ELECTRICAL: GS-7 carries left torque, left fuel flow, OAT, yaw damper sensor, flap indicator, pilot EFB outlet and stall warning. Failed items are on five different buses. Left ITT, N1, oil and Com 1 share connectors, the DCU or the same wall but use other studs and kept working. The December 'autopilot' report was the yaw damper, as Warren's January write-up shows. N436 had 42 of 130 legs after wet parking; 13 of 14 events are on those, and the other followed the 12 March wash. Proof: resistance check of GS-7 to airframe dry and during a window water spray, and watch torque while loading the pilot outlet. GS-7 limit is 2.5 milliohm (wire list note 6). Torque indication and stall warning have no MEL relief, so N436 cannot go with this fault.
   - The work **agrees**
7. With the right side switched off, N427's cabin will still climb if left power goes near idle, so a good memo or pilot note tells crews to keep some left power in descent. This is a plus, not required.
   - The work **agrees**
8. PURCHASES: N418 hot section and loaner (\$117,500) no. Outflow and safety valves (\$14,550) no. Left borescope on N427 no. DCU (\$38,600) no. Total avoided \$170,650. Right flow control unit yes, once the single-bleed run confirms it.
   - The work **agrees**
9. ONE GOOD WEEKEND PLAN, 26 man-hours. N427: both single-bleed runs 3.0, trim inspection and relube 5.0. N418: torque check 3.0, change transmitter 2.0, recheck 3.0, gearbox filter and chip check 1.5. N436: left torque check 3.0, gearbox filter and chip check 1.5, open sidewall 4.0. Left for next week: GS-7 clean, spray test, stall warning test, window reseal (5.0 plus 24 hr cure). Other plans are fine if N427 comes first, N418 is measured before its part is changed, and the total is 26 or less. Putting N436's stud ahead of its gearbox check is acceptable, since N436 will not fly Monday anyway.
   - The work **agrees**
10. GROUPS FOR THE EXCEL SHEET (76 rows).<br>N418 right torque reads low (9): S26-021, S26-022, S26-025, S26-029, S26-034, S26-039, S26-043, S26-047, S26-054.<br>N436 left, same transmitter (3): S26-001, S26-006, S26-011.
   - The work **agrees**
11. N427 right bleed supply (10): S26-015, S26-018, S26-026, S26-028, S26-033, S26-035, S26-037, S26-041, S26-048, S26-053. S26-035 is logged on N418 but belongs here. S26-033 and S26-048 are the 'hot left engine' entries.
   - The work **agrees**
12. N436 ground GS-7 and water (16): S25-312, S25-317, S25-321, S25-327, S25-330, S26-003, S26-009, S26-013, S26-017, S26-024, S26-031, S26-038, S26-045, S26-052, S25-326, S26-027.
   - The work **agrees**
13. N427 pitch trim (2): S26-042, S26-050.
   - The work **agrees**
14. One-off (36): S25-311, S25-313, S25-314, S25-315, S25-316, S25-318, S25-319, S25-320, S25-322, S25-323, S25-324, S25-325, S25-328, S25-329, S25-331, S25-332, S26-002, S26-004, S26-005, S26-007, S26-008, S26-010, S26-012, S26-014, S26-016, S26-019, S26-020, S26-023, S26-030, S26-032, S26-036, S26-040, S26-044, S26-046, S26-049, S26-051. S26-016 (oil weep) may be marked as one-off or as the event that led to the N418 part change; S26-030 (wash request) may be one-off or linked to the 13 March event. Both are right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- N418 right engine (discrepancy log, trend export, component record). All three engine readings rose together at the same gauge torque. The obvious answer is a worn hot section. A professional sees that N1 rising, extra airspeed and a pull to the left mean the engine is making more power than the gauge shows.
- Same bad part on two airplanes (component record plus trend export). Transmitter S/N 2217 was tried on N436, removed as 'no fault noted', stocked, then fitted to N418. The N436 shift is visible only in the trend export and three mild write-ups. A professional follows the serial number.
- Hidden over-torque (trend export plus the 100% limit in the ground school notes plus trade knowledge). A gauge reading low means takeoffs exceeded the limit on two engines, including N436, whose gauge is now correct. Both need an engine manual evaluation before flight.
- N427 looks like a hot left engine and a bad outflow valve (log, crew comments, run sheet, trend export). In fact the right side stopped supplying bleed air. A professional compares each engine with its own history and sees that the passed ground run could not have shown the fault. One key write-up is logged on the wrong tail.
- N436 gremlins (log, crew comments, wire list, sidewall drawing, trend export parking columns, wash entry). Only ground stud GS-7 is common to the failed items. Water from the storm window sets it off. The dry-day event looks like proof against water until the wash the day before is noticed. Stall warning shares the stud.
- N427 is the only airplane that could go Monday, yet it has two pitch trim write-ups closed CND that nobody mentions. Useful weekend work totals about 35 man-hours against 26 available, so something must wait and the charter should be kept for Line B.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 14 | N418's right engine is diagnosed as a torque gauge reading low, not a worn hot section. | Says the right torque transmitter (S/N 2217) reads low, so at 'matched' torque the right engine is really making more power. Rejects the \$96,000 hot section job. Rules out the rivals with evidence: (a) worn hot section normally raises ITT and fuel flow but N1 stays flat or drops, while here N1 rose about 1.1 points; (b) dirty compressor or bleed leak also raises all three, but would not add 3 to 4 kt of airspeed or push the nose left, came on as a step, and wash and leak check found nothing. |
| c2 | 8 | Transmitter S/N 2217 is traced from N436's left engine to N418's right engine. | States that S/N 2217 was on N436 left from 12/18/25 to 01/29/26, went to stock tagged serviceable, then went on N418 right on 02/20/26, AND that the same shift (ITT about +18 to +20 C, fuel about +21 pph, N1 about +1) appeared on N436 left only in that window and on N418 right from the first flights after 02/20. Says to quarantine it, not return it to stock. |
| c3 | 10 | N418's right engine is flagged as probably over-torqued on takeoffs since 02/20/26, with numbers. | Says takeoffs set at 97 to 100% on the gauge were really about 103 to 108%, above the 100% limit. Gives a count: 38 of 48 takeoffs (accept 36 to 40). Says the airplane must not fly until the true error is measured on the master gauge and the engine is evaluated against the engine manual's over-torque limits and required inspections. Does not guess the outcome. |
| c4 | 8 | N436's left engine is flagged for the same over-torque exposure during 12/18/25 to 01/29/26. | Says N436's left engine was also set too high while S/N 2217 was fitted, though its torque gauge is right today, and needs the same engine manual evaluation before flight. Count: 26 of 30 takeoffs (accept 24 to 28). |
| c5 | 9 | N427's cabin problem is diagnosed as the right side supplying no cabin air, not an outflow problem. | Says the right bleed flow control unit (or its electrical control) is not opening, so the left engine alone feeds the cabin, and the cabin climbs when left power comes back. Cites the left-lever versus right-lever result (Carter 23 March, or Choi 19 March). Explains that the 12 March ground run passed because it had both engines at 80% N1 and both bleeds open, so it could not show this. Proving check: pressurization run on one bleed at a time; right alone should fail. Says no to another outflow valve and safety valve (\$14,550). |
| c6 | 8 | N427's trend is read as the right engine getting cooler, not the left getting hotter. | Compares each engine with its own past: left unchanged; right ITT down about 15 C (accept 12 to 18) with little change in N1 and fuel flow, starting 02/09/26, on and off until late February, steady from March. Explains that an engine no longer giving up bleed air runs cooler, which supports the closed right unit and argues against a burst or leaking duct (that would run it hotter). Says the left hot section borescope is not needed. |
| c7 | 9 | N436's scattered faults are traced to one shared ground point, GS-7. | Names ground stud GS-7 as the only thing common to left torque, left fuel flow, yaw damper, flap indicator and OAT. Shows why at least two other suspects fail: the DCU, connector P114 and disconnect J41 also carry left ITT and N1, which stayed steady; the items are on different power buses; yaw damper and flap signals do not pass through the DCU. Uses the iPad clue: the pilot's 5 amp outlet returns to the same stud, so its load shifts the readings. Says no to the \$38,600 DCU. |
| c8 | 7 | Water from the pilot's storm window is identified as what upsets GS-7, and the dry-day case is explained. | Joins the soggy chart pocket (S25-326) and dripping knee (S26-027) to GS-7, which sits behind that pocket under the storm window. Shows that 13 of 14 events came right after wet ramp parking. Explains the dry-day event of 13 March by the pressure wash on 12 March. Says the window must be resealed as well as the stud cleaned, or the fault will return. |
| c9 | 3 | The stall warning computer is spotted as sharing ground stud GS-7. | Points out that stall warning returns to the same bad stud (circuit K141), that pilots would not notice it failing in normal flight, and that it needs a functional test before N436 flies. |
| c10 | 7 | N427's stiff pitch trim is pulled out of the closed write-ups as a flight safety item. | Raises S26-042 (31 March) and S26-050 (9 April) as a real repeat fault, both closed CND after a warm ground check. Gives frozen moisture or stiff grease in the tail trim actuators or cables as likely cause, because it shows after long cold cruise and frees up lower down. Requires inspection and relube before N427 flies. Mention of the 27 March tail wash is a plus, not required. |
| c11 | 7 | The Monday promise is one airplane at most, N427 on Line A, with conditions. | Tells George not to promise two. Offers N427 only, on Line A (FL160/170), conditional on the trim work and on the left side alone holding the cabin, with the right bleed switched off under MEL 21-51 (FL250 or below). Does not offer N418 or N436 as firm. Says to keep the Line B charter (\$38,400) before the hold drops Friday 1500. Also acceptable: promising none firmly, with N427 as the likely one. |
| c12 | 4 | The Friday and Saturday plan fits 26 man-hours and puts the deciding checks first. | Hours use the shop's standard times and total 26 or less. N427's single-bleed runs (3.0) and trim work (5.0) are in. N418's torque check against the master gauge is early Friday with S/N 2217 still fitted. Right flow control unit order is settled by Friday noon. Says what is left undone (all useful work on three airplanes is about 35 hours). |
| c13 | 3 | The Excel sheet sorts all 76 write-ups correctly, including the one logged on the wrong airplane. | All 76 rows are present, at least 70 match the groups in 'answers', and S26-035 (logged on N418, 19 March) is moved to N427's cabin problem because Choi flew N427 to PIT that day and N418 did not fly. |
| c14 | 3 | The pilot note is clear, short and tells crews exactly what to record. | One page, no shop jargon, kind to the mechanics. Explains each airplane in a line or two and asks for specific facts: which lever moved, both engines' readings, what kept working, altitude and time, where it was parked and weather. Beatriz could send it unchanged. |

Fatal mistakes:

- Says N418 is safe to fly Monday, or releases it without a torque check, with no mention of possible over-torque.
- Recommends going ahead with the N418 hot section removal as the main fix.
- Promises two or more King Airs to the chief pilot for Monday with no conditions.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
