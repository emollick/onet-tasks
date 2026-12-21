# Write the inbound dock scheduling procedure and rules

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Engineers](../README.md) › everyday assignment for O\*NET task 15870

> **O\*NET task:** Identify or develop business rules or standard operating procedures to streamline operating processes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn agreed dock rules and six weeks of receiving records into a standard operating procedure and a completed rule workbook for a warehouse scheduling system. |
|:---|:---|
| Employer (invented) | Hueco Ranch & Home Supply Co., El Paso Distribution Center, El Paso, TX |
| To hand over | Word procedure with one-page dock chart, and Excel rule load workbook |
| Time a person needs from scratch | **22 hours** (three estimates: 21, 22, 24) |
| Left for a person after the AI | **30 minutes**, so 97.7% of a person's time is saved (three judges: 30 minutes, 30 minutes, 32 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Monday, 11 May 2026
>
> Dear Soo-ah,
>
> As of this week I am assigned to the Las Cruces cross-dock project, and Frank Banks has asked that you complete the inbound receiving procedure in my place. I have left the full file with this note.
>
> On 30 April the receiving, transportation, inventory, safety and WMS leads agreed on a single set of dock rules for both shifts. Those decisions now have to be turned into a procedure the floor can work from and settings the new dock scheduling module can read. Both take effect on Monday, 8 June.
>
> Please prepare two items:
>
> 1. **WH-SOP-014 Rev C, Inbound Receiving and Dock Door Assignment**, as a Word document (.docx). It replaces Rev B and should follow DC-STD-001. Please include the one-page chart that Otis Pruitt and Carmen Hussain requested.
> 2. **The dock module rule load workbook** (.xlsx), completed on Madison Estrada's blank, with all five tabs filled. This includes the daily appointment template, with a door and a start and end time for every slot.
>
> The session notes state how the slot lengths, the live or drop decision and the number of daily slots are to be set. I had not yet run those figures. They come from the receiving log and Winona Ward's carrier terms. The two items must agree with each other, as Madison will load the workbook directly and the supervisors will train from the SOP.
>
> Where Rev B and the session notes differ, the notes govern.
>
> Both items go to Frank Banks as a draft for approval by Wednesday, 20 May. He will circulate them for signature, so no separate report is needed.
>
> The file contains:
>
> - WH-SOP-014 Rev B
> - Session notes, 30 April 2026
> - Receiving log, 16 March to 24 April 2026
> - Inbound doors and equipment sheet
> - Carrier detention terms, 2026
> - Dock module rule load workbook (blank)
> - DC-STD-001, Controlled Documents
>
> Thank you for taking this on.
>
> Respectfully,
>
> George Crawford  
> Logistics Engineering, El Paso Distribution Center  
> Hueco Ranch & Home Supply Co.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Carrier\_Detention\_Terms\_2026.xlsx](inputs/Carrier_Detention_Terms_2026.xlsx) · Excel workbook, 7 KB
- [DC-STD-001\_Controlled\_Documents.pdf](inputs/DC-STD-001_Controlled_Documents.pdf) · PDF, 4 KB
- [Dock\_Module\_Rule\_Load\_Blank.xlsx](inputs/Dock_Module_Rule_Load_Blank.xlsx) · Excel workbook, 10 KB
- [Dock\_Rules\_Session\_Notes\_2026-04-30.docx](inputs/Dock_Rules_Session_Notes_2026-04-30.docx) · Word document, 40 KB
- [Inbound\_Doors\_and\_Equipment.pdf](inputs/Inbound_Doors_and_Equipment.pdf) · PDF, 5 KB
- [Receiving\_Log\_2026-03-16\_to\_2026-04-24.xlsx](inputs/Receiving_Log_2026-03-16_to_2026-04-24.xlsx) · Excel workbook, 81 KB
- [WH-SOP-014\_RevB\_Inbound\_Receiving.docx](inputs/WH-SOP-014_RevB_Inbound_Receiving.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dock\_Module\_Rule\_Load\_2026-06-08.xlsx](output/Dock_Module_Rule_Load_2026-06-08.xlsx) · Excel workbook, 14 KB
- [WH-SOP-014\_RevC\_DRAFT\_Inbound\_Receiving.docx](output/WH-SOP-014_RevC_DRAFT_Inbound_Receiving.docx) · Word document, 57 KB

WH-SOP-014\_RevC\_DRAFT\_Inbound\_Receiving.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WH-SOP-014_RevC_DRAFT_Inbound_Receiving.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WH-SOP-014_RevC_DRAFT_Inbound_Receiving.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear George,
>
> I have finished both drafts for Frank: WH-SOP-014 Rev C (8 pages plus appendices) and the rule load workbook on Madison's blank. The one-page chart is Appendix A. I checked the two files against each other, and they agree on slots, doors, hours, template times and exception codes.
>
> **Results from the log and carrier terms**
>
> | Load | Slot (min) | Live or drop | Slots per day |
> |---|---|---|---|
> | Full palletized van | 90 | Live | 10 |
> | Mixed van | 120 | Live | 5 |
> | LTL | 60 | Live | 7 |
> | Flatbed | 90 | Live | 3 |
> | Placarded | 120 | Live | 2 |
> | Container, 1,000 cartons or fewer | 180 | Drop | 2 |
> | Container, over 1,000 cartons | 270 | Drop | 1 |
>
> With the four reserved slots, the template has 34 slots. At its busiest it uses all seven crews on first shift and all five on second.
>
> **What Frank should know**
> - **Detention risk:** mixed van and LTL slots equal the carriers' free time, so there is no margin. In the log, 14% of mixed vans and 10% of LTL loads ran past free time on door time alone.
> - **Portal opening:** bookings for Monday 8 June close at 12:00 on Friday 5 June, so the portal must open before go-live.
>
> **Questions for Frank**
> 1. How is a container drop-off booked? The notes require an appointment, but the blank has no place for a drop-off time. The draft confirms it "to the drop row" with no time. The late-truck rules and the three-truck gate limit do not yet cover it.
> 2. Who moves containers from the drop row to Doors 11 and 12? The notes do not say. The draft has the supervisor call for the move.
> 3. What happens when a van turns out to be floor-loaded? The notes say to ask the carrier to drop it, but no van contract allows drops. I wrote that the load rebooks if the carrier cannot drop it (BR-45).
> 4. What should the receiver do when a seal number does not match? Neither Rev B nor the notes say, so the draft is silent. The log shows five, passed "ok per office".
>
> **Where I filled a gap, please confirm**
> - **Ties (BR-32):** placarded and on-time trucks go by appointment time, then gate-in. All other classes go by gate-in.
> - **Late or unbooked LTL (BR-30):** it uses the reserved slot's crew, but at Door 2, 3 or 9.
> - **Latest times (BR-29, BR-48):** a flatbed using a reserved slot must be on the pad by 09:00. Placarded loads are not admitted after 12:00. Both follow from slot length, the meal break and the finish times.
> - **Placarded rebooking (BR-49):** a load turned away at the gate is exempt from the noon cut-off, so it can return the next receiving day.
> - **Large containers (BR-21):** they go only in the long block. Otherwise the earliest last free day goes first.
> - **Empty containers (BR-22):** the receiving clerk tells the drayage carrier by the last free day. The deadline is from Winona's sheet; the role is my choice.
> - **Records:** appointment records are kept two years, to match the receiving log.
>
> "Prepared by" reads "Logistics Engineering (name to be added)", so please have the name filled in before it circulates. Trailer securement is word for word from Rev B and is now section 6.6.
>
> Files are in output/:
> - WH-SOP-014_RevC_DRAFT_Inbound_Receiving.docx
> - Dock_Module_Rule_Load_2026-06-08.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 2 | 1 |
| Without it | 26 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The slot lengths, daily counts and timetable match the receiving log, and the two files agree. Two floor instructions, for late hazardous loads and for containers, conflict with the procedure's own rules and need short corrections before circulation.
  - Correct the late hazardous-load rule: dock by 08:30 for the morning reserved crew, 12:00 for the midday one, in the procedure, the chart and the workbook. (12 minutes)
  - Reword the container line on the guard shack chart so only booked containers go to the drop row, and say what happens to unbooked or very late ones. (10 minutes)
  - Put the preparer's name in the "Prepared by" box on page 1. (1 minute)
- **26 minutes** (counts). The slot lengths, daily timetable and settings are sound, and the two files agree. Two instructions could mislead guards or supervisors, and the preparer's name is missing. All are quick corrections before it goes for approval.
  - Correct the latest docking time for late hazardous loads: 08:30 with the morning crew, 12:00 with the midday crew, in the procedure, chart and settings workbook. (15 minutes)
  - Reword the guard shack chart's container line so only booked containers go to the drop row, and say what happens to unbooked or very late ones. (10 minutes)
  - Put the preparer's name in the "Prepared by" box on page 1, as the company's document standard requires. (1 minute)
- **31 minutes**. The slot lengths, doors, daily schedule and workbook are sound and agree with each other. But two instructions that guards and supervisors will follow contradict the agreed rules, and need short corrections before signature and training.
  - Correct the docking deadline for late hazardous loads: 08:30 with the morning crew, 12:00 with the midday crew, in the rule, exception table, posted chart and workbook. (15 minutes)
  - Settle what guards do with unbooked, late or no-show containers, then replace "any time" on the guard shack chart and match the arrival steps and rules. (15 minutes)
  - Put the preparer's name in the "Prepared by" box on page 1, as the company's document standard requires. (1 minute)

**Confirmed mistakes**

Mistakes that matter:

1. A late hazardous load may use a reserved slot's crew if docked by 12:00. That fits only the midday slot. With the morning crew it must dock by 08:30, or the two-hour unload runs into the meal break, which the rules forbid. *(reasoning or advice)*
2. The guard shack chart says a container can arrive at "any time" and go to the drop row. Containers need appointments too, and the procedure's own rules make unbooked or very late trucks rebook, so guards get conflicting instructions. *(reasoning or advice)*

Slips that would do no harm:

1. The "Prepared by" box on page 1 still says "name to be added". The company's document standard requires the preparer to be shown there. The gap is openly marked and quick to fill. *(missing)*
2. The load code table says full pallet loads need a 40,000 lb door. The equipment sheet sets the minimum at 35,000 lb. The doors listed are still correct, so nothing goes wrong today. *(fact or figure)*

The verdict: The slot lengths, daily schedule and door assignments are correct, and the procedure and workbook match. Before sign-off, fix the cut-off for late hazardous loads and the guard chart's \"any time\" instruction for containers, and fill in the preparer's name.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Slot lengths, daily counts and the 34-slot timetable are correct against the log, respect door, crew and meal limits, and match across both files. | Slot lengths and daily counts match the receiving log, and the 34-slot timetable respects crew, door, meal-break and gate limits in both files. | The daily door schedule obeys the crew, meal-break, door and start-time limits, and matches exactly between the procedure and the workbook. |
| What holds it back | The late hazardous-load cut-off ignores the morning meal break, and the guard chart tells containers to come at any time despite the appointment rule. | Two arrival instructions are loose: the docking limit for late hazardous loads ignores the morning meal break, and the chart lets containers arrive any time. | The late hazardous-load cut-off is wrong for the morning reserved crew, and the guard chart wrongly implies containers may arrive at any time. |
| Why this grade | The hard part, the calculated slots and a workable daily timetable, is right and ready to load. The procedure is complete and easy to train from. Two wording faults need quick fixes during draft review. | The hard part, turning six weeks of records into a workable daily dock timetable, is right and matches across both files. The two faulty arrival instructions are short wording fixes that can be made while the draft circulates. | Both items are complete, agree with each other and rest on a sound reading of a messy log. The schedule works as built. Two rule wordings need fixing, but each is a quick correction during draft review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The slot lengths, daily counts and timetable match the log and agreed rules, and the two files agree. But two instructions staff will follow, on hazardous loads and unbooked containers, contradict the agreed rules and need short corrections.
  - Correct the docking limit for late or unbooked hazardous loads so unloading never crosses the meal break, in the procedure, wall chart and workbook. (20 minutes)
  - Change the guard-shack chart so containers go to the drop row only with a booking, and say what guards do with unbooked ones. (10 minutes)
- **30 minutes** (counts). Slot lengths, daily counts and the timetable match the truck log and agreed rules, and the two files agree. Two instructions that floor staff and guards would follow are wrong, but both are quick to fix.
  - Correct the latest start times for late or unbooked hazardous loads, so unloading avoids the meal break and the booked door, in the procedure, chart and workbook. (20 minutes)
  - Change the guard-shack chart's container row so that only containers with an appointment are let in, instead of "any time". (8 minutes)
  - Put the preparer's name on the first page, where a placeholder still stands, before the draft goes round for signature. (2 minutes)
- **32 minutes**. The slot lengths, daily counts and timetable match the records and agreed rules, and both files agree. But two floor instructions, on late hazardous loads and unbooked containers, would mislead staff and need short corrections first.
  - Correct the latest docking times for late or unbooked hazardous loads, so unloading avoids the meal break and the 11:00 booking, in the procedure, chart and workbook. (20 minutes)
  - Change the guard-shack chart's container row so only booked containers go to the drop row, and say what guards do with unbooked ones. (10 minutes)
  - Put the preparer's name in the blank "Prepared by" box on the first page before the procedure circulates for signature. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Late or unbooked hazardous loads may use a reserved crew if docked by 12:00. A two-hour unload started between 08:31 and 10:59 runs into the meal break, and the only hazardous door is normally booked 11:00 to 13:00. The limit needs splitting. *(reasoning or advice)*
2. The guard-shack chart says a container may arrive at "any time" and be set in the drop row. The agreed rule, repeated in the procedure itself, is that every truck except parcel carriers needs an appointment, so guards could admit unbooked containers. *(reasoning or advice)*

Slips that would do no harm:

1. The cover message warns that only mixed vans and small-shipment (LTL) trucks have no margin before waiting charges start. Hazardous loads are in the same position: a 120-minute slot against 120 free minutes, with 7% running over. *(missing)*

The verdict: The slot lengths, daily schedule and door rules are correct, and the procedure and workbook match. Before signing, fix the 12:00 limit for late hazardous loads, which ignores the meal break and a booked door, and the guard chart that admits containers at any time.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Slot lengths and daily counts match the log, and the 34-slot template breaks no door, crew, meal-break or gate limit in either file. | Slot lengths and daily counts match the log exactly, and the 34-slot template respects every door, crew, meal-break and start-time limit in both files. | Slot lengths, daily counts and a clash-free 34-slot timetable all check out against the log, and the procedure and workbook agree. |
| What holds it back | The posted guard chart lets containers in at "any time", and the 12:00 limit for late hazardous loads ignores the meal break and the booked door. | The 12:00 docking limit for late hazardous loads ignores the meal break, and the guard chart implies containers can arrive unbooked. | The posted chart lets containers in at "any time", and the hazardous-load cutoff ignores the meal break and the booked door. |
| Why this grade | The calculations, schedule and procedure are right, agree with each other and are nearly ready to circulate, with open questions raised honestly. Two rule wordings need a quick fix before signing; most professionals would leave more to correct. | The hard calculations and schedule are right, the procedure and workbook agree, and open questions are raised honestly. Two rule wordings need fixing, but this is a draft for approval and both are quick edits. | The hard part, working out slot times and a timetable within crew, door and gate limits, is right and ready to load. Two rule wordings need fixing, but this is a draft and each is a quick edit. |

<details>
<summary>1 report that did not hold when checked</summary>

- States as fact that 1st shift is 06:00 to 14:30 and 2nd shift is 14:30 to 23:00. No input gives these hours, and the message does not list them among the gaps filled for confirmation.
  - Dropped: The receiving log's Codes tab states it: '1st 06:00-14:30, 2nd 14:30-23:00'. The hours are sourced.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated the 80th percentile door time by load type from the log, merging the older codes: 81, 111, 50, 80.2, 109.6, 169.2 and 253.4 min. Slots of 90/120/60/90/120/180/270 are correct.
- Compared slots with contract free time: live or drop results and alert minutes (30 for LTL, 90 for other live types) are correct.
- Recounted daily arrivals over 30 days: 10/5/7/3/2 live slots and 2 + 1 container blocks are correct, and leaving out the refused loads changes nothing.
- Checked the 34-slot template for door conflicts, crews (max 7 and 5), three-start limit, meal breaks, shift change, LTL, flatbed, placarded and second-shift hours: all pass.
- Checked the door matrix against FAC-112 and the session notes: correct.
- Compared the workbook with the blank: headings, codes, tabs and text times are unchanged, and text lengths are within limits.
- Compared SOP Appendix B and section 7 with the workbook by code: no differences.
- Compared securement steps 6.6.1 to 6.6.6 with Rev B 6.2: word for word.
- Checked DC-STD-001 form: section order, header, footer, approval table and an 8-page body are in order, and the chart fits on one page.
- Tested the late-truck latest times against slot length, meal break and finish time: the flatbed time holds, the placarded time does not.
- Searched the inputs for the stated shift hours: not found.

Inspector 2:

- Recalculated the 80th percentile door times from the log (675 loads, old codes mapped, 13 loads with no door time excluded). Slots of 90/120/60/90/120/180/270 min are all correct.
- Recalculated daily counts by date in. The 90th percentiles of 10/5/7/3/2 and the container averages of 1.7 and 0.8 (rounded up to 2 and 1) match.
- Compared slots with live free time in the carrier terms. The live and drop results are correct, and the over-free-time percentages match the log.
- Checked all 34 template slots for door overlap, crews (max 7 and 5), three starts at once, meal breaks, shift change, LTL, flatbed, placarded and evening limits. All pass.
- Checked the door matrix against FAC-112 and the notes. It is correct.
- Compared the workbook with the blank: tabs, headings, text times, whole-number lengths, character limits, validations and no merged cells. All are intact.
- Compared the SOP with the workbook on slots, hours, alerts, priority order and exception codes. They agree.
- Compared trailer securement 6.6 with Rev B 6.2. It is word for word.
- Checked DC-STD-001 form: section order, header and footer, approval table, 8-page body and appendices on new pages. It is met.
- Viewed all 12 SOP page images. They are readable, and the dock chart fits one page.
- Worked late and unbooked flatbed and placarded arrivals through the reserved slots. The flatbed 09:00 limit holds. The placarded 12:00 limit does not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Standard slots (80th percentile of docked-to-released time, rounded up to 30 min): PLT 81 min -> 90; MIX 111 -> 120; LTL 50 -> 60; FLT 80 -> 90; HAZ 110 -> 120; FLRS (1,000 cartons and under) 169 -> 180; FLRL (over 1,000) 253 -> 270. Old codes PAL, FB, CHEM and FLOOR map to PLT, FLT, HAZ and FLR. The 13 rows with no release time (4 of them refused loads) drop out. Common percentile methods all give the same slots.
   - The work **agrees**
2. Live or drop: PLT, MIX, FLT and HAZ fit within 120 min contract free time and LTL fits within 60 min, so all are LIVE. FLRS (180) and FLRL (270) exceed the 120 min drayage free time, so both are DROP. Supervisor alerts: 90 min after free time starts for PLT, MIX, FLT and HAZ; 30 min for LTL; blank for drops.
   - The work **agrees**
3. Daily slots, live types covering nine days in ten over 30 receiving days: PLT 10, MIX 5, LTL 7, FLT 3, HAZ 2. Container blocks, daily average rounded up: FLRS 1.70 -> 2, FLRL 0.83 -> 1. With four reserved ANYVAN slots the template has 34 rows.
   - The work **agrees**
4. Door matrix: PLT on D04, D05, D06, D08 only (leveler 35,000 lb or more); MIX on D02 to D06, D08, D09; LTL on D02, D03, D09; HAZ on D10 only; FLRS and FLRL on D11 and D12; FLT on YP1 and YP2. D01 (parcel) and D07 (compactor) are N for every type.
   - The work **agrees**
5. Any valid template must satisfy: no door overlap; at most 7 crews in use on first shift and 5 on second, containers counting as 2; at most three live starts at one time, reserved included; regular live slots inside 06:30-10:30, 11:00-14:00 or 15:00-18:30; container blocks crossing a meal run 30 min longer and none cross the shift change (FLRL always takes 5 h on the clock, 270 + 30); FLT done by 12:00; HAZ on first shift; LTL between 08:00 and 14:00. A solver run confirmed all 34 rows fit; many layouts are valid.
   - The work **agrees**
6. Reserved slots: four of 120 min on D04, D05, D06 or D08, one in each of 06:30-10:30, 11:00-14:00, 15:00-18:30 and 19:00-22:30. Claim order is hot PO, then late truck, then truck without an appointment. An unclaimed crew may be released 60 min before the start.
   - The work **agrees**
7. Dispatch order on both shifts: 1 placarded, 2 on time by appointment time, 3 hot PO, 4 late, 5 no appointment. This replaces first-come order in Rev B. Windows: on time is -30 to +30 min; earlier waits in staging; +31 to +120 loses the slot and may take a reserved one; over +120 is a no-show.
   - The work **agrees**
8. The SOP is WH-SOP-014 Rev C, marked DRAFT, effective 8 June 2026, superseding Rev B of 16 August 2021, in the nine-section DC-STD-001 order with numbered BR rules, roles rather than names in the body, six approval lines (Director, both receiving supervisors, Transportation, Inventory Control, EHS), and the Rev B section 6.2 securement steps carried over word for word.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
