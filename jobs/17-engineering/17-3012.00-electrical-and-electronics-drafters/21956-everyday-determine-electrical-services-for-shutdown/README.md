# Determine electrical services for shutdown work orders

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › everyday assignment for O\*NET task 21956

> **O\*NET task:** Study work order requests to determine type of service, such as lighting or power, demanded by installation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Study fourteen plant work orders, decide what lighting, power or outlet service each one needs, and complete the service schedule and revised panel schedules. |
|:---|:---|
| Employer (invented) | Champlain Basin Creameries Cooperative, Inc., Burlington, VT |
| To hand over | Electrical service schedule and revised panel schedules (two Excel workbooks) |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **ENGINEERING SERVICE REQUEST ESR-2026-0317**
>
> | | |
> |---|---|
> | **Organization** | Champlain Basin Creameries Cooperative, Inc., Plant Engineering, Burlington, VT |
> | **Submitted by** | Jin Evans, P.E., Electrical Engineer (jin.evans@cbcreameries.coop) |
> | **Assigned to** | Electrical Drafting |
> | **Entered** | Tuesday, 10 March 2026 |
> | **Required** | Friday, 13 March 2026, end of day |
> | **Subject** | Service determination, Building 2 work orders, shutdown SD-2026-04 |
>
> **Request**
>
> Fourteen Building 2 work orders have been approved by Julie Hicks for the 18-19 April shutdown. Before any plan sheets are opened, please study each work order and determine the electrical service it demands: lighting, power, dedicated equipment or convenience receptacles, and the circuit, protection, wiring and panel position to suit.
>
> Please work to ES-210, Rev 4. The trade codes on the work orders were chosen by the requesters and should not be relied on.
>
> **Please return two Excel files (.xlsx):**
>
> 1. The Electrical Service Schedule, on the blank ESS-1 form, completed for all fourteen work orders with one item for each circuit.
> 2. Sheet E2-601, panel schedules, raised from Rev 7 to Rev 8 with all of this work entered. All five Building 2 panels are in the file.
>
> I will check both files on Monday, 16 March. Omar Gonzalez will then order breakers, wire and disconnects from the schedule, and the plan sheets will be assigned from its last columns. Please date the revision 13 March 2026.
>
> **Attachments**
>
> - WO_requests_SD-2026-04.pdf
> - WO_equipment_data_SD-2026-04.pdf
> - ES-210_rev4_electrical_service_standard.pdf
> - E2-101_bldg2_key_plan.pdf and .dxf
> - E2-601_panel_schedules_rev7.xlsx
> - ESS-1_electrical_service_schedule_blank.xlsx
>
> Jin Evans, P.E.  
> Plant Engineering

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E2-101\_bldg2\_key\_plan.dxf](inputs/E2-101_bldg2_key_plan.dxf) · CAD drawing (DXF), 59 KB
- [E2-101\_bldg2\_key\_plan.pdf](inputs/E2-101_bldg2_key_plan.pdf) · PDF, 236 KB
- [E2-601\_panel\_schedules\_rev7.xlsx](inputs/E2-601_panel_schedules_rev7.xlsx) · Excel workbook, 21 KB
- [ES-210\_rev4\_electrical\_service\_standard.pdf](inputs/ES-210_rev4_electrical_service_standard.pdf) · PDF, 10 KB
- [ESS-1\_electrical\_service\_schedule\_blank.xlsx](inputs/ESS-1_electrical_service_schedule_blank.xlsx) · Excel workbook, 8 KB
- [WO\_equipment\_data\_SD-2026-04.pdf](inputs/WO_equipment_data_SD-2026-04.pdf) · PDF, 9 KB
- [WO\_requests\_SD-2026-04.pdf](inputs/WO_requests_SD-2026-04.pdf) · PDF, 33 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [E2-601\_panel\_schedules\_rev8.xlsx](output/E2-601_panel_schedules_rev8.xlsx) · Excel workbook, 22 KB
- [ESS-1\_electrical\_service\_schedule\_SD-2026-04.xlsx](output/ESS-1_electrical_service_schedule_SD-2026-04.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Jin,
>
> I have completed the Electrical Service Schedule and raised E2-601 to Rev 8, dated 03/13/2026. The fourteen work orders come to 22 items: 17 new circuits, 1 revised (P-214) and 4 existing lighting circuits with load changes only. All five panels changed.
>
> **Please decide before Omar orders**
> - **Chargers BC-1, BC-2 and BC-3 (WO 118223):** the data sheet gives a NEMA 3R enclosure, but Battery Charging is area class W, which calls for NEMA 4X stainless. Do you accept the chargers as they are, or should they change? The circuits are the same either way, and I scheduled their disconnects as NEMA 4X stainless.
>
> **Service types that differ from the trade code**
> - **SW-2 (ELEC-PWR):** dedicated equipment.
> - **Filling Hall outlets (ELEC-PWR):** convenience receptacles.
> - **EV-3 drain (PLUMBING):** dedicated heat trace circuit with ground-fault protection.
> - **Dock 5 and 6 (ELEC-LTG):** two power circuits, one dedicated equipment circuit and added load on the dock lighting circuit.
>
> **Panel loading, highest phase against the 80% limit**
>
> | Panel | Rev 8 load, % of main |
> |---|---|
> | PP-2A | 75% |
> | PP-2B | 50% |
> | LP-2A | 38% |
> | RP-2A | 44% |
> | RP-2B | 44% |
>
> PP-2A has about 20 A per phase left before the limit.
>
> **For ordering**
> - **Breakers:** 16 are needed. INC-2 and the yard lights use existing 20 A spares.
> - **Autoclave ACL-1:** I put its GFCI protection in a 2-pole, 30 A breaker, not in the receptacle.
> - **Voltage drop:** VR-5/6, SW-2, the EV-3 heat trace, the yard lights and the Filling Hall outlets go from #12 to #10, with grounds increased to match.
> - **P-214:** the 15 HP motor also needs a 60 A breaker, #10 wire, a 60 A disconnect and a Size 2 starter.
>
> **Choices to check**
> - Conduit type is given for the area at the equipment. Where a run crosses another class, the plan sheets will need to apply Table 4.
> - For the dock lights and exit units, the schedule shows only the new units' load. The circuit totals are in the remarks.
> - I changed the panel status from "AS-BUILT" to "PROPOSED, SD-2026-04 (not as-built)", since the work is not yet installed.
> - On LP-2A, a lighter shade marks circuits where only the load changed.
> - The "Prepared by" name and the "Checked by" line on ESS-1 are blank for you to complete.
>
> Files are in /work/output:
> - ESS-1_electrical_service_schedule_SD-2026-04.xlsx
> - E2-601_panel_schedules_rev8.xlsx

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

- **Nothing**. All fourteen work orders are covered. Breakers, wire, distances, circuit positions and panel loads agree with the plant standard, and the two files match each other. The charger enclosure question is clearly flagged for the engineer.
- **Nothing** (counts). All 22 circuits follow the plant standard for load, breaker, wire, run length and panel position. The five panel sheets match the schedule, and removed loads were taken off. The engineer can check it and parts can be ordered.
- **Nothing**. All fourteen work orders are covered. The breaker, wire, distance and panel choices I rechecked follow the plant standard, and both files agree. The charger enclosure question is flagged for the engineer. Only the preparer's name is blank.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All fourteen work orders are correctly turned into 22 circuits, with breakers, wire, protection and panel positions that follow the plant standard. The schedule and the five panel sheets match each other, and no mistakes were found. Breakers and wire can be ordered from it.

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
| What it does best | All 22 circuits are sized, protected and placed correctly to the plant standard, and the schedule and all five panel sheets agree. | All 22 circuits are sized, protected and placed in the right panel positions to the plant standard, and both files agree. | All 22 circuits have correct breakers, wire, run lengths, voltage drop and panel positions, and the schedule and panel sheets agree. |
| What holds it back | The charger enclosure conflict sits only in small remarks text, and the preparer's name is left blank with nothing drawing attention to either. | The charger enclosure conflict sits only in crowded remarks, with no covering note to bring it to the engineer before ordering. | Open questions, such as the charger enclosure rating conflict, sit in small remarks cells, and the preparer's name is left blank. |
| Why this grade | Breakers, wire and disconnects can be ordered straight from it. It avoids the traps that catch most people, such as nameplate motor currents, voltage drop and misleading trade codes, and flags a real equipment conflict. | Breakers, wire, run lengths and panel positions I checked follow the plant standard, including traps such as voltage-drop upsizing and reusing spare breakers. Most drafters would slip somewhere across 22 circuits; this can be ordered from. | I checked every circuit against the plant standard and found no errors. Breakers and wire can be ordered from it directly, and remarks flag what to buy, reuse or resolve. Most drafters would slip somewhere across this many entries. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All fourteen work orders are covered. Breaker, wire, run length, voltage drop and panel positions follow the plant standard, and both files agree. The one real question, the charger enclosures, is clearly flagged for the engineer.
- **Nothing** (counts). All fourteen work orders are covered. Breakers, wire, disconnects and panel positions follow the plant standard, and both files agree. The charger enclosure conflict is clearly flagged for the engineer. Parts can be ordered from it.
- **Nothing**. All fourteen work orders are covered. Breakers, wire, circuit positions and panel loads agree with the plant's standard and equipment data. The one real question, the charger enclosures, is clearly put to the engineer.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both files are complete and correct: all 22 circuits have the right service, breaker, wire, panel position and plan sheet under the plant standard, and the panel totals add up. The one open question, the battery charger enclosures, is clearly raised before ordering.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 22 circuits follow the plant standard, with correct breakers, wire, run lengths and panel positions that match across both files. | All 22 circuits follow the plant standard correctly, including voltage-drop upsizing, table motor currents and panel positions, and both files agree. | All 22 circuits follow the plant standard correctly, and the schedule and panel sheets agree on breakers, wire, loads and positions. |
| What holds it back | The charger enclosure conflict is left for the engineer to settle, and some remarks are terse and print small. | The schedule prints very small with dense remarks, and conduit for runs crossing different area classes is left to the plan sheets. | The preparer's name is left blank, and conduit for runs crossing other area classes is left to the plan sheets. |
| Why this grade | Checks of sizes, distances, circuit positions and panel loads found no errors that matter. It avoids the usual traps, flags the charger enclosure problem before ordering, and can be used for purchasing nearly as it stands. | Breakers, wire and panel positions check out against the plant standard, so parts can be ordered from it. It also catches a charger enclosure conflict many drafters would miss, and tells the engineer what needs deciding. | The hard parts are right: service types, motor currents, voltage-drop upsizing and removed loads. It also flags that the chargers' enclosures don't suit a wet area before anyone orders. Most drafters would slip somewhere across this many entries. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the item list with the 14 work orders: all equipment lines are present as 22 items in WO then line order, 17 N, 1 R and 4 E, as the message states.
- Measured every one-way run on E2-101 (30 ft bays plus 30 ft, or the 480 ft surveyed figure): all match, and the nearest-panel choices are right.
- Recalculated full-load amperes, VA and MCA for all 22 items from Table 1, the nameplates and 180 VA per duplex: all match.
- Checked breakers, poles, GFCI and GFPE against ES-210 sections 4 and 6.4: all match, including 60 A for P-214, 90 A for AC-4, 35 A for MAU-2 and 25 A for the chargers.
- Checked conductors, voltage drop and grounds: all correct. The five circuits increased to #10 are the ones that exceed 3% on #12, and INC-2 passes on #12 at 2.52%.
- Checked raceway, enclosure, disconnect, starter and plan sheet against Tables 4 to 6 and section 6.3: all match.
- Replayed circuit assignment in schedule order on the Rev 7 panels: every position is the lowest open one that gives the poles needed.
- Compared Rev 7 with Rev 8 cell by cell: only the intended circuits, headers and notes changed. The new loads sit on the correct phases, and the removed P-214, metal halide and exit unit loads came off.
- Recalculated the workbooks: totals remain live formulas. PP-2A 74.9%, PP-2B 49.6%, LP-2A 37.9%, RP-2A 43.7% and RP-2B 43.8%, as reported and all below 80%.
- Checked the message: the 16 breakers to order, about 20 A per phase left on PP-2A, and the charger NEMA 3R against NEMA 4X conflict are all correct.
- Viewed the page images of ESS-1 and panels PP-2A, LP-2A and RP-2A, and checked cell shading in all five panels: no overlaps or cut-off text, and shading matches the changed circuits.

Inspector 2:

- Took all 22 one-way runs from E2-101 grid (30 ft bays, panels at F-9 and F-4) plus 30 ft, and the surveyed 480 ft: all match ESS-1
- Recalculated load, full-load amps, MCA, breaker, wire, ground, conduit and voltage drop for every item to ES-210 sections 3-6: all match; highest drop is 2.54%
- Checked the #12 to #10 upsizing claims (VR-5/6, SW-2, heat trace, yard lights, Filling Hall): #12 fails 3% in each case and #10 passes, with grounds increased
- Checked disconnects, starters, GFCI/GFPE, receptacle configurations, enclosures and raceway against Tables 4 and 5 and clauses 6.2-6.4: correct
- Checked nearest panel and lowest open position in schedule order for every new circuit: correct
- Compared Rev 8 with Rev 7 cell by cell: only the work order circuits, rev, date, status and notes changed; phase placement and shading are correct
- Recalculated panel totals in LibreOffice: 74.9%, 49.6%, 37.9%, 43.7% and 43.8% of main, matching the message; formulas are live and all are under 80%
- Checked existing-circuit loads: Cooler 2 1,628 VA each, dock 2,510 VA, corridor 1,168 VA: correct
- Checked the message counts: 22 items, 17 new, 1 revised, 4 load-only, 16 breakers to buy, about 20 A per phase left on PP-2A: all true
- Checked all 14 work orders and every equipment line are covered, with correct plan sheets per Table 6
- Looked at all page images: no cut-off or overlapping text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Service types: 22 circuit items in all. 10 power at 480 V 3 PH (CP-3, P-214, BC-1/2/3, DL-5, DL-6, MAU-2, AC-4, welding outlet WLD-1); 5 lighting at 277 V (Cooler 2 north and south, dock lights, yard lights, corridor exit units); 5 dedicated equipment (INC-2, VR-5/6, SW-2, HT-EV3 at 120 V, ACL-1 at 208 V); 2 convenience receptacle circuits (QA Lab, Filling Hall). WO 118236, coded ELEC-LTG, needs power, dedicated equipment and lighting; WO 118230 needs dedicated equipment and receptacles. Status: 17 new, 1 revised (P-214), 4 existing.
   - The work **agrees**
2. Power breakers and wire (ES-210 sections 3 to 5): CP-3 MCA 35.4 A (32.6 + 25% of 11), 50 A, 3#8 1#10G; P-214 MCA 26.3 A (21 x 1.25), 60 A, 3#10 1#10G, 60 A disconnect, NEMA Size 2 starter; BC-1/2/3 MCA 21.3 A, 25 A, 3#10 1#10G each; DL-5 and DL-6 3.0 A, 15 A, 3#12 1#12G; MAU-2 nameplate MCA 23.6 A and MOP 35 A, 3#10 1#10G; AC-4 34 A from Table 1, MCA 42.5 A, 90 A, 3#8 1#8G; WLD-1 60 A, 3#6 1#10G.
   - The work **agrees**
3. Voltage drop: five 20 A circuits fail 3% on #12 and go to 2#10 with 1#10G: VR-5/6 (150 ft, 3.6% to 2.2%), SW-2 (90 ft, 3.3% to 2.0%), HT-EV3 (150 ft, 3.6% to 2.3%), yard lights (480 ft, 4.1% to 2.5%), Filling Hall outlets (120 ft, 3.6% to 2.2%). INC-2 (2.5%) and QA Lab outlets (1.8%) stay #12. ACL-1 is 21.6 A on a 30 A 2-pole circuit for its L6-30P plug, 2#10 1#10G, 2.3%.
   - The work **agrees**
4. Circuit positions (nearest panel, lowest open position, schedule order): PP-2A: CP-3 13,15,17; P-214 stays 8,10,12; MAU-2 20,22,24; AC-4 26,28,30; WLD-1 32,34,36. PP-2B: BC-1 8,10,12; BC-2 20,22,24; BC-3 26,28,30; DL-5 31,33,35; DL-6 37,39,41. RP-2A: INC-2 8; ACL-1 13,15; QA outlets 16; SW-2 21; Filling Hall outlets 23. RP-2B: VR-5/6 7; HT-EV3 12. LP-2A: yard lights 18.
   - The work **agrees**
5. Existing lighting circuits after the work: LP-2A-7 and LP-2A-9 each fall from 3,206 to 1,628 VA (11 x 148 W); LP-2A-15 rises from 2,450 to 2,510 VA (two 30 W dock lights); LP-2A-3 falls from 1,180 to 1,168 VA (three 12 VA units out, four 6 VA units in). No breaker or conductor changes.
   - The work **agrees**
6. Rev 8 panel connected totals: PP-2A 248.8 kVA, 299 A per phase, 75% of the 400 A main; PP-2B 92.7 kVA, 112 A, 50% of 225 A; LP-2A 34,290 VA (A 13,106, B 10,306, C 10,878), 47 A, 38% of 125 A; RP-2A 29,176 VA (A 10,240, B 11,786, C 7,150), 98 A, 44% of 225 A; RP-2B 12,260 VA (A 5,260, B 3,776, C 3,224), 44 A, 44% of 100 A. All are under the 80% limit.
   - The work **agrees**
7. Protection and fit-out by area: GFCI on INC-2, ACL-1, QA Lab outlets and Filling Hall outlets; 30 mA GFPE on HT-EV3; none required on SW-2 (Dry Goods is class D). Stainless conduit and NEMA 4X in class W areas (battery room, dock, Cooler 2, Filling Hall), EMT and NEMA 12 in class D, galvanized RMC and NEMA 3R for MAU-2, 1 in PVC Schedule 80 for the yard lights.
   - The work **agrees**
8. Plan sheets affected: E2-201 for Cooler 2, dock lights and exit units; E0-101 for yard lights; E2-303 for MAU-2; E2-301 for the other nine power items; E2-302 for the seven dedicated equipment and receptacle items.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
