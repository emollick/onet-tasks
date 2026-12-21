# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Store118\_low\_temp\_compressors.docx

[Open the file](output/Memo_Store118_low_temp_compressors.docx) · Word document, 39 KB

**To:** George **From:** Refrigeration Service **Date:** January 23, 2026

**The remans are not the problem. Liquid refrigerant is coming back to the rack and washing out the bearings.** When we converted the rack to R-448A in April, the case controllers were left set to R-404A. Six of the seven still are, so they hold their valves too far open. That killed three of the four compressors, though December’s teardown is still to come. The first one, in February, was a burnt contactor.

- **Fix:** set those six controllers to R-448A now. It needs no parts. As of the December 30 printout it had not been done, and the new \#2 and \#3 are being flooded the same way.

- **Supplier quote:** don’t switch over this. Another supplier’s compressors would die too.

- **October warranty claim:** don’t claim a defect. This failure is excluded.

- **Cost:** \$17,563 for the four compressors, after core credits. \$13,278 of that is the three lost to floodback.

#### What each one died of

| **Compressor**               | **What killed it**                                                                                                        | **Net cost** |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------|--------------|
| **\#2, Feb 11** OEM original | Contactor lost a pole and it single-phased. Two phases cooked, third clean, bearings good.                                | \$4,285      |
| **\#3, Jul 9** OEM original  | Floodback. Center and motor-end bearings wiped, rotor rubbed the stator.                                                  | \$4,366      |
| **\#2, Oct 3** Empire reman  | Floodback. Same wear as July.                                                                                             | \$4,366      |
| **\#3, Dec 18** Empire reman | Floodback, not yet confirmed. Locked, thin foaming oil, frost on the suction end. Teardown is due the week of January 26. | \$4,546      |

Net cost is the replacement compressor with tax, less the \$600 core. It leaves out 66.5 hours of our labor, lost product, oil, and \$356 of February contactor and cleanup parts. **Two core credits, \$1,200, are not in the file yet.** Empire has had the October core since October 7 and the December one since December 23.

#### How we know it is floodback

- **The boards are doing the wrong math.** At our 12.5 psig suction, R-448A dew point is about −15 F. A board set to R-404A figures about −26 F. It shows 8 F superheat when the coil outlet is really about 4 F below dew point.

- **One case proves it.** The B-05 board drowned in June and the new one was set to R-448A. In the September and December trends B-05 holds a true 8 F. The other six are below zero in every reading outside defrost. Before the conversion all seven held 8 F.

- **Sara measured it.** On August 21 her gauges and thermometer at B-03 came out at about −4 F while the controller said 8. The controller got believed.

- **The rack shows it.** Between the March trend and the fall ones, return gas went from about 11 F to −10 F and sumps from about 110 F to 60 F. Oil trips started three days after the conversion: 40 by year end, all on \#2 and \#3, which lead the rack.

#### The other explanations

- **Bad remans:** July’s was our own 16-year-old original, and it wore the same way. October’s was built in spec, from a batch of 22 with no other returns.

- **Heat:** it was 112 F on July 9, but head on this rack was 318 psig against a 375 alarm, and the valve plate was clean. Heat did damage medium temp \#1 that same week, from a dead condenser fan and a dirty coil.

- **Oil loss:** real, but a symptom. We added about 9 gallons and found no oil on the floor. Liquid foams the oil and carries it out of the crankcase.

#### Supplier quote and warranty claim

**Quote:** set it aside. If the price is better, look at it on price once this rack has run clean. The quote was not in the records reviewed for this memo.

**Claim, S/N RX-24-88150:** Empire’s warranty excludes liquid damage, oil loss and control faults. Danielle should withdraw the claim and give Empire this cause: “Liquid refrigerant floodback. Case controllers left on R-404A after conversion to R-448A.” She should ask for the \$600 core credit at the same time. Don’t open a claim on December’s unless the teardown shows something different.

#### What to do at the store now

1.  **Set B-01, B-02, B-03, B-04, B-06 and B-07 to R-448A.** Check each with gauges and a pipe thermometer, not the controller display. Target is 8 F.

2.  **Watch the oil for the first week.** Much of that 9 gallons may still be out in the coils and piping and will come home. Be ready to draw oil off, not add it.

3.  **Check the rack has recovered.** Frost off the suction ends, sumps back near 110 F. Discharge will run hotter, so prove the liquid injection works. It was at zero in all three trend weeks.

4.  **Check \#2 and \#3 for damage:** oil sample for bearing metal, and amps. The last three lasted 84 to 170 days on this setting. Today’s \#2 is at 111. Line up a spare, but don’t change either one on suspicion.

5.  **Ice cream:** Cynthia should keep checking product until the setting is changed and the ice cream doors (B-04) and ice cream walk-in (B-09) have held −12 F for 48 hours. If B-04 can’t hold with its valve throttled back, lower the suction setpoint next.

6.  **Leak alarms get called in.** In August the store acknowledged the zone 2 alarm for 11 days before we got a work order. That repair took 16 days against CARB’s 14.

7.  **Fix the conversion checklist.** It had us read superheat off the controller, which reads 8 F either way. Add the refrigerant setting in every case controller, and check any other store we have converted.

## REF-7\_Store118\_2025.xlsx

[Open the file](output/REF-7_Store118_2025.xlsx) · Excel workbook, 31 KB

**Sheet: How to fill**

- REF-7  Equipment service record
- Sierra Loma Markets, Refrigeration Service.  Form rev. 06/2024
- One form per store per year.
- Service record: one line per malfunction, with every work order that belongs to it on that line. Planned work and PMs do not get a line.
- Found = first sign of the problem anywhere in the records. Fixed = day the repair was finished.
- Asset ID is the permanent number on the Equipment tab.
- Cause: pick a code from the Codes tab and add a few words of your own. Confirmed is Y or N.
- Leak log: one line per refrigerant leak on systems over 50 lb.
- Refrigerant: one line per system and refrigerant, calendar year. Figure the leak rate the way CARB does.
- Compressors: every compressor that was in a rack at any time in the year.
- CMMS import stops at an empty cell.
- Add rows as needed. Do not move or rename columns. Extra tabs are fine, the import skips them.

**Sheet: Service record**

| Line | Asset ID | Position or circuit | Found | Fixed | What was wrong | Cause code | Cause | Confirmed | Repair made | Parts replaced | Refrigerant | lb added | WO numbers | Tech |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | REF-118-02 | Receiver king valve | 2025-01-17 | 2025-01-21 | Refrigerant leak at the king valve stem. Machine room leak alarm. | S1 | Stem packing leaking | Y | Repacked valve, fitted new seal cap, recharged | King valve packing and cap kit | R-404A | 47 | 25-001053; 25-001729 | J. Warren |
| 2 | REF-118-01 | Dairy walk-in, evap fan 2 | 2025-01-30 | 2025-01-30 | Box at 46 F. Evap fan 2 of 4 seized. | M1 | Motor bearings worn out. Original motor from store opening. | Y | Replaced fan motor and blade. Box back to 37 F. | Evap fan motor 1/15 HP 115V; 14 in. blade | R-407A | 0 | 25-001856 | C. Meyer |
| 3 | REF-118-02 | Compressor 2 | 2025-02-11 | 2025-02-12 | Compressor 2 grounded, motor burnout. Rack on three compressors overnight. | E1 | Lost one leg. One contactor pole burnt off, so it single-phased. Teardown: two phases cooked evenly, third clean, bearings good. | Y | Replaced compressor and its contactor. Burnout cores in suction and liquid. Acid test clean and cores out 02/26. | Reman compressor S/N RX-24-88150; contactor 3P 40A; 4 burnout cores; 2 acid test kits | R-404A | 0 | 25-002571; 25-002640; 25-003070; 25-003499 | J. Warren |
| 4 | REF-118-01 | A-01 dairy case 3 (was B-01) | 2025-02-19 | 2025-02-24 | Case not holding temperature. Coil leaking at a return bend. | M2 | Fan shroud edge rubbed through the bend | Y | Brazed bend. Trimmed and re-secured shroud so it cannot touch. Recharged. | None | R-407A | 38.5 | 25-003077; 25-003803 | S. Tanaka |
| 5 | REF-118-03 | Condenser coil, roof | 2025-02-27 | 2025-10-06 | Bakery/deli walk-in warm three times, short of gas each time. Leak not found until 09/22. | K1 | Planter sprinkler wets the coil. Bottom two rows corroded through. | Y | Topped off 02/27, 06/03 and 09/22. Replaced condenser coil 10/06. | Condenser coil, epoxy coated | R-404A | 38 | 25-003571; 25-009424; 25-016192; 25-017036 | C. Meyer |
| 6 | REF-118-02 | B-03 frozen vegetable doors (was A-03) | 2025-03-04 | 2025-03-06 | Coil iced solid. Defrost heater open. | E1 | Heater element burnt open at the bend | Y | De-iced by hand. Replaced heater, 11.8 A, defrost ended on temperature. | Defrost heater 208V 1600W | R-404A | 0 | 25-003857; 25-003983 | S. Tanaka |
| 7 | REF-118-02 | B-06 frozen meat coffin (was A-06) | 2025-03-18 | 2025-03-18 | Refrigerant leak at the liquid line flare to the expansion valve. Found on Q1 leak inspection. | W1 | Flare was out of round, never made right | Y | Cut back and remade flare. Charged to level. | None | R-404A | 33.5 | 25-004719; 25-005151 | C. Meyer |
| 8 | REF-118-01 | A-04 wet rack produce (was B-04) | 2025-03-27 | 2025-03-27 | Case at 44 F. Expansion valve starving. | R3 | Valve strainer plugged with copper scale, likely left from the 2022 re-pipe | Y | Cleaned strainer. New drier on the circuit. | Liquid drier 1/2 ODF | R-407A | 0 | 25-005268 | S. Tanaka |
| 9 | REF-118-02 | Case controllers B-01, B-02, B-03, B-04, B-06, B-07; compressors 2 and 3 | 2025-04-19 | OPEN | Oil level trips on compressors 2 and 3, 40 alarms from 04/19 to 12/29. Case coils sending liquid back to the rack. | C1 | Six case controllers left on R-404A after the April change to R-448A. They show 8 F superheat; true figure is about -4 F. | Y | Cause not fixed as of 12/30/2025. Oil added and reset 9 times, about 9 gal. Transducer and oil regulator changed, no effect. To do: set all six to R-448A. | SG-B suction transducer; compressor 2 oil regulator (stock) | R-448A | 0 | 25-006966; 25-007454; 25-009204; 25-009891; 25-011115; 25-013425; 25-014232; 25-015384; 25-019774; 25-020549 | J. Warren; C. Meyer; S. Tanaka |
| 10 | REF-118-02 | Liquid line behind racks, 4th hanger from receiver | 2025-05-13 | 2025-05-20 | Refrigerant leak, first pinhole. Leak panel zone 2. | M2 | Pipe rubbing on bare strut clamp. Clamp rubber not refitted after the April conversion. | Y | Silver soldered patch. Clamp not corrected. | None | R-448A | 42 | 25-008151; 25-008987 | J. Warren |
| 11 | REF-118-01 | Suction header access valve | 2025-05-27 | 2025-05-27 | Refrigerant leak past the valve core. Receiver low. | S1 | Valve core leaking | Y | New core and brass cap. Topped off. | Access valve core; cap | R-407A | 24.5 | 25-008989 | J. Warren |
| 12 | REF-118-02 | B-05 pizza/entree doors | 2025-06-17 | 2025-06-17 | Doors at 18 F. Case controller not communicating. | C2 | Water in the board. Defrost drain had backed up on it. | Y | Replaced and set up case controller. New board is set to R-448A. | Case controller board, FW 2.31 | R-448A | 0 | 25-010265 | C. Meyer |
| 13 | REF-118-01 | Condenser fan 3 | 2025-07-02 | 2025-07-14 | Condenser fan 3 dead and coil packed with dirt. High head alarms 07/03 to 07/13, up to 371 psig. | E2 | Fan motor open. Dirty condenser coil added to the high head. | Y | Replaced fan motor. Washed coil. Head came down 90 lb. | Condenser fan motor 1-1/2 HP 460V; 2 gal coil cleaner | R-407A | 0 | 25-011197 | C. Meyer |
| 14 | REF-118-02 | Compressor 3 | 2025-07-09 | 2025-07-10 | Compressor 3 grounded. | R1 | Floodback from case controllers on wrong refrigerant (see line 9). Teardown: center and motor-end bearings wiped, rotor rubbed stator. | Y | Replaced compressor. Acid test negative 07/17. | Reman compressor S/N RX-25-10477; cores | R-448A | 0 | 25-011627; 25-012100 | S. Tanaka |
| 15 | REF-118-01 | Compressor 1 | 2025-07-11 | 2025-07-14 | Compressor 1 running but not pumping. Discharge reached 268 F. | R2 | High head from dead fan and dirty condenser (see line 13) burnt the valve plate and discharge reeds | Y | Installed valve plate and gasket kit. Same compressor back in service. | Valve plate and gasket kit, 4DA3 | R-407A | 0 | 25-011913 | C. Meyer |
| 16 | REF-118-02 | Liquid line behind racks, 4th hanger from receiver | 2025-08-03 | 2025-08-19 | Refrigerant leak, second pinhole, beside the May patch. Receiver low. | M2 | Same bare clamp still rubbing the pipe | Y | Cleaned and brazed. Clamp not corrected. | None | R-448A | 66.5 | 25-013808 | C. Meyer |
| 17 | REF-118-01 | A-02 dairy multideck 5-9 | 2025-08-05 | 2025-08-05 | Dairy lineup freezing product. EPR wide open. | R3 | EPR pilot stuck, seat scored with grit | Y | Replaced pilot. Set back to 28 F. | EPR pilot assembly | R-407A | 0 | 25-013261 | S. Tanaka |
| 18 | REF-118-01 | A-07 service meat | 2025-08-27 | 2025-09-18 | Case warm. Coil leaking at five or six pinholes. | K1 | Vinegar cleaner sprayed on the pans ate the coil tubes | Y | Charged to hold over 08/28. Replaced coil 09/18. Meat manager told to stop using vinegar. | Evaporator coil, 12 ft service meat, coated | R-407A | 91 | 25-014611; 25-016371 | S. Tanaka |
| 19 | REF-118-02 | B-04 ice cream doors | 2025-09-30 | 2025-09-30 | Soft product. Liquid flare leaking at the electronic valve. | W1 | Flare nut split down the side, most likely overtightened | N | Replaced nut, remade flare, recharged | Flare nut 1/2 | R-448A | 12.5 | 25-016676; 25-017102 | J. Warren |
| 20 | REF-118-02 | Compressor 2 | 2025-10-03 | 2025-10-04 | Compressor 2 grounded. Reman, under 8 months in service. | R1 | Floodback from case controllers on wrong refrigerant (see line 9). Teardown: same bearing wear as July. Not a defective reman. | Y | Replaced compressor. Acid test negative 10/10. | Reman compressor S/N RX-25-13902 | R-448A | 0 | 25-016876; 25-017283 | C. Meyer |
| 21 | REF-118-02 | B-02 breakfast doors | 2025-10-21 | 2025-10-23 | Doors iced over. Defrost quitting early. | C2 | Termination sensor reading 90 F in ice. Wire nicked at the clip and wet. | Y | De-iced. Replaced sensor, defrost ended at 48 F. | Defrost termination sensor NTC 10K | R-448A | 0 | 25-017948; 25-017952 (cancelled duplicate); 25-018075 | S. Tanaka |
| 22 | REF-118-02 | Liquid line behind racks, 4th hanger from receiver | 2025-11-05 | 2025-11-12 | Refrigerant leak, third time at the same hanger | M2 | Pipe worn flat by bare strut clamp. Hangers 3, 4 and 5 all had no rubber. | Y | Cut out and replaced 4 ft of pipe. Cushion clamps on hangers 3, 4 and 5. | 1-3/8 copper; 2 couplings; cushion clamps | R-448A | 58 | 25-018878; 25-019724 | J. Warren |
| 23 | REF-118-01 | Condenser fan 1 | 2025-11-18 | 2025-11-18 | Condenser fan 1 chattering | E1 | Contactor coil weak, contacts pitted | Y | Replaced contactor | Contactor 3P 30A | R-407A | 0 | 25-019668 | C. Meyer |
| 24 | REF-118-01 | Receiver relief valve | 2025-12-09 | 2025-12-10 | Relief valve weeping at the outlet. Found on Q4 leak inspection. | S1 | Valve seat would not reseat | Y | Replaced relief valve. Charged to level. | Relief valve 3/4 x 1, 400 psig | R-407A | 18 | 25-020943 | S. Tanaka |
| 25 | REF-118-02 | Compressor 3 | 2025-12-18 | 2025-12-19 | Compressor 3 locked up. No oil in the glass. Reman, 5 months in service. | R1 | Floodback (see line 9). Frost on suction ends, thin foaming oil. Teardown due week of 01/26/2026. | N | Replaced compressor. New one frosting at the suction end the same day. | Reman compressor S/N RX-25-16231 | R-448A | 0 | 25-021481 | J. Warren |
| 26 | REF-118-02 | B-08 walk-in freezer, evap fan 1 | 2025-12-22 | 2025-12-22 | Box at 12 F. Evap fan 1 dead. | E2 | Motor winding open. Motor dated 2009. | Y | Replaced fan motor | Evap fan motor 1/15 HP 208V | R-448A | 0 | 25-021746 | C. Meyer |

**Sheet: Leak log**

| Service record line | Asset ID | Location of leak | Found | Repaired | Days to repair | In time for CARB | Test after repair | Follow-up test | Refrigerant | lb added | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | REF-118-02 | Receiver king valve | 2025-01-17 | 2025-01-21 | 4 | Yes | Passed 01/21, detector and bubbles | Passed 01/28 | R-404A | 47 | King valve stem packing. Alarm 01/17 05:52. |
| 4 | REF-118-01 | A-01 dairy case 3 (was B-01) | 2025-02-19 | 2025-02-24 | 5 | Yes | Passed 02/24, pressure test and leak check | Passed 03/03 | R-407A | 38.5 | Coil return bend, rubbed by the fan shroud. |
| 7 | REF-118-02 | B-06 frozen meat coffin (was A-06) | 2025-03-18 | 2025-03-18 | 0 | Yes | Passed 03/18, bubbles | Passed 03/25 | R-404A | 33.5 | Bad liquid flare, found on the Q1 inspection. |
| 10 | REF-118-02 | Liquid line behind racks, 4th hanger from receiver | 2025-05-13 | 2025-05-20 | 7 | Yes | Passed 05/20, 150 psi nitrogen and bubbles | Passed 05/27 | R-448A | 42 | First leak at 4th hanger. Work order says Rack A: that is the old floor name. Gas used was R-448A, so this is the low temp rack. |
| 11 | REF-118-01 | Suction header access valve | 2025-05-27 | 2025-05-27 | 0 | Yes | Passed 05/27, soap | None on record | R-407A | 24.5 | Next check on record is the Q2 inspection 06/19, no leaks, 23 days after repair. |
| 16 | REF-118-02 | Liquid line behind racks, 4th hanger from receiver | 2025-08-03 | 2025-08-19 | 16 | No | Passed 08/19, 150 psi nitrogen and bubbles | None on record | R-448A | 66.5 | LATE, day 16 of 14. Zone 2 alarm first came in 08/03 02:14 and was acknowledged at the store. Work order not opened until 08/14. Next check on record is the Q3 inspection 09/16, 28 days after repair. Tech estimate was 75 lb; cylinder log is 66.5. |
| 18 | REF-118-01 | A-07 service meat | 2025-08-27 | 2025-09-18 | 22 | Yes | Passed 09/18, 200 psi nitrogen and bubbles | Passed 09/25 | R-407A | 91 | Past 14 days but inside the 45 days allowed when the part is not available. Supplier email of 08/28/2025 confirms no stock anywhere: keep it with this record. Includes 30 lb holdover charge on 08/28. |
| 19 | REF-118-02 | B-04 ice cream doors | 2025-09-30 | 2025-09-30 | 0 | Yes | Passed 09/30, bubbles | Passed 10/07 | R-448A | 12.5 | Split flare nut at the electronic valve. |
| 22 | REF-118-02 | Liquid line behind racks, 4th hanger from receiver | 2025-11-05 | 2025-11-12 | 7 | Yes | Passed 11/12, nitrogen and bubbles | Passed 11/19 | R-448A | 58 | Third leak at the same hanger. Clamps corrected this time. |
| 24 | REF-118-01 | Receiver relief valve | 2025-12-09 | 2025-12-10 | 1 | Yes | Passed 12/10, bubbles | None on record | R-407A | 18 | Found on the Q4 inspection. No recheck on record through 12/31. |

**Sheet: Refrigerant**

| Asset ID | Refrigerant | Full charge lb | Counted as added lb | Leak rate % | Other lb in | Other lb out | What the other lb were |
|---|---|---|---|---|---|---|---|
| REF-118-01 | R-407A | 1150 | 172 | 15 | 64 | 64 | In: 55 winter charge 01/09, 9 put back after compressor 1 repair. Out: 55 winter charge pulled 05/06, 9 recovered for compressor 1 repair. |
| REF-118-02 | R-404A | 780 | 80.5 | 10.3 | 11 | 772.5 | In: 11 put back after compressor 2 swap 02/12. Out: 11 recovered for that swap, 761.5 recovered at conversion 04/14. |
| REF-118-02 | R-448A | 755 | 179 | 23.7 | 765 | 10 | In: 735 initial charge 04/15-04/16, 20 trim 04/22, 10 put back after compressor 3 swap 07/10. Out: 10 recovered for that swap. |
| REF-118-03 | R-404A | 46 | 38 | 82.6 | 43.5 | 43.5 | Out and back in: 43.5 recovered and returned for the coil change 10/06. Full charge is under 50 lb, so not in the Leak log. |

**Sheet: Compressors**

| Asset ID | Position | Serial | Date in | Date out | In place 12/31/25 | Why it came out |
|---|---|---|---|---|---|---|
| REF-118-01 | 1 | 12H33051M | Before 12/31/2024 | Still in | Y | Did not come out. Valve plate replaced in place 07/14/2025. |
| REF-118-01 | 2 | 12H33058M | Before 12/31/2024 | Still in | Y | Did not come out |
| REF-118-01 | 3 | 12H33060M | Before 12/31/2024 | Still in | Y | Did not come out |
| REF-118-01 | 4 | 17C20419M | Before 12/31/2024 | Still in | Y | Did not come out |
| REF-118-02 | 1 | 09D27714L | Before 12/31/2024 | Still in | Y | Did not come out |
| REF-118-02 | 2 | 11F60382L | Before 12/31/2024 | 2025-02-12 | N | Motor burnt out 02/11. Contactor lost a pole, single-phased. OEM original. |
| REF-118-02 | 2 | RX-24-88150 | 2025-02-12 | 2025-10-04 | N | Grounded 10/03. Floodback wiped the bearings, rotor rubbed stator. Empire reman. |
| REF-118-02 | 2 | RX-25-13902 | 2025-10-04 | Still in | Y | Did not come out. Running with floodback since installed. |
| REF-118-02 | 3 | 09D27719L | Before 12/31/2024 | 2025-07-10 | N | Grounded 07/09. Floodback wiped the bearings, rotor rubbed stator. OEM original. |
| REF-118-02 | 3 | RX-25-10477 | 2025-07-10 | 2025-12-19 | N | Locked up 12/18, no oil in glass. Floodback, teardown pending. Empire reman. |
| REF-118-02 | 3 | RX-25-16231 | 2025-12-19 | Still in | Y | Did not come out. Frosting at the suction end on day one, oil trip 12/29. |
| REF-118-02 | 4 | 16B11840L | Before 12/31/2024 | Still in | Y | Did not come out |
| REF-118-03 | 1 | 14K77102S | Before 12/31/2024 | Still in | Y | Did not come out |

**Sheet: Codes**

| Code | Cause |
|---|---|
| E1 | Electrical supply, contactor, wiring |
| E2 | Electrical, motor winding |
| M1 | Worn out, age |
| M2 | Vibration or rubbing |
| R1 | Liquid refrigerant floodback or slugging |
| R2 | High head or high discharge temperature |
| R3 | Restriction, dirt, debris |
| O1 | Oil loss or poor oil return |
| C1 | Control setting wrong |
| C2 | Control or sensor failed |
| K1 | Corrosion |
| S1 | Seal, packing, valve core |
| W1 | Installation or workmanship |
| D1 | Part defective as supplied |
| U1 | Not determined |

**Sheet: Equipment 12-31-24**

| Asset ID | What it is | Floor label | Refrigerant | Full charge lb | Compressor 1 | Compressor 2 | Compressor 3 | Compressor 4 | Compressor model |
|---|---|---|---|---|---|---|---|---|---|
| REF-118-01 | Medium temp parallel rack, 8 circuits | Rack B | R-407A | 1150 | 12H33051M | 12H33058M | 12H33060M | 17C20419M | 4DA3-2000-TFD |
| REF-118-02 | Low temp parallel rack, 9 circuits | Rack A | R-404A | 780 | 09D27714L | 11F60382L | 09D27719L | 16B11840L | 3DS3-1000-TFD |
| REF-118-03 | Bakery / deli walk-in condensing unit | CU-3 | R-404A | 46 | 14K77102S | none | none | none | hermetic scroll |

**Sheet: Notes**

| Subject | Note |
|---|---|
| Rack names | Controls swapped the rack letters on 04/16/2025 at 4:40 pm. Before that Rack A is low temp and Rack B is medium temp. After it, the reverse. James Warren kept using the old names until late June, so his May work orders were sorted by refrigerant and equipment, not by letter. Circuit letters on this … |
| What gets a line | A line closes when the repair was finished and tested. A later failure gets its own line, so the three liquid line leaks are three lines. Trouble that was only topped off or reset stays on one line until it is really fixed (CU-3, and the oil trips on line 9). |
| Found | First leak, proof, network, oil or discharge temperature alarm that matches the problem, or the first tech entry if there was no such alarm. One-off case and box HIGH TEMP alarms were not used. They come and go on nearly every circuit all year. |
| Confirmed | Y means a tech, a teardown or the controller data showed the cause. N means it is the best reading of the evidence. Two lines are N: the split flare nut (19) and the December compressor (25), which Empire has not opened yet. |
| Codes on the compressors | Lines 14, 20 and 25 are coded R1 because liquid is what killed the compressor. The wrong setting that sent the liquid is line 9, coded C1. |
| Superheat figure on line 9 | Trend log, weeks of 09/08 and 12/08. Coil outlet temperature less rack saturated suction temperature. Six cases run about -4 F, B-05 runs +8 F. All seven ran +8 F in the week of 03/10, before the conversion. The technician reading on 08/21 at B-03 also works out to about -4 F. |
| Refrigerant pounds | From cylinder weights, not from work order notes. Entries are on the Cylinder backup tab. Entries with no work order number were matched by date, tech and system. |
| Leak rate | Pounds added to replace leaked gas in the calendar year, divided by full charge. Left out: winter charge that came back out in spring, the conversion charge and trim, and gas recovered and put back. |
| Low temp rack leak rate | The form splits it by refrigerant: 10.3% on R-404A and 23.7% on R-448A. Added together the rack lost 34.0% of its charge in 2025. Check which way the state report wants a system that changed gas mid-year. |
| Full charge, low temp rack | 755 lb on R-448A. The conversion sheet says 735 lb, to be confirmed. The one week check added 20 lb, and the receiver sticker was changed to 755. |
| CARB timing | 14 days from first detection, counting the leak alarm as detection. 45 days where the part is unavailable and the supplier has said so in writing. |
| Follow-up tests missing | Three repairs have no recheck on record: suction header valve core (05/27), liquid line (08/19), relief valve (12/10). |
| Dates that are not dates | Line 9 Fixed says OPEN. In Compressors, Date in says Before 12/31/2024 where the install date is not in the records, and Date out says Still in. Change these if the import wants dates only. |
| Zero pounds | 0 in lb added means no gas was added. Refrigerant then shows what was in the system at the time. |
| Store maintenance jobs | Door hinges, gaskets, strip curtains, lights and case cleaning done by store maintenance were left off. Those are in the Work order check tab if you want them added. |
| Dairy walk-in | Put on the medium temp rack. The records do not name its circuit. It is most likely A-08, Meat prep / walk-ins. |
| Cylinder log error | On 06/17 two cylinder entries for Store 131 (14 lb R-404A) carry WO 25-010265, which is the B-05 controller job at 118. Rack B at 118 had no R-404A in it by then, so this was not counted here. The store 131 record needs the right number. |
| Equipment tab | Left as issued. It shows 12/31/2024, so floor labels, refrigerant and charge on it are the old ones for the low temp rack. |
| Records run to | 12/30/2025. Anything changed at the store since then is not in here. |

**Sheet: Work order check**

| WO number | Created | Asset as written | Problem as written | Tech | Where it went |
|---|---|---|---|---|---|
| 25-000386 | 2025-01-06 08:00 | RTU-1 to RTU-6 | Quarterly PM rooftops | Coast Air | Out of scope. Rooftop unit |
| 25-000567 | 2025-01-09 07:40 | Rack B | Low receiver level alarm, cold mornings, head dropping out | J. Warren | No line. Seasonal winter charge, see Refrigerant tab |
| 25-000814 | 2025-01-13 09:10 | Restroom | Exhaust fan noisy | Store maint | Out of scope. Not refrigeration |
| 25-000950 | 2025-01-15 14:00 | Self-contained case #4 | Grab and go case warm | C. Meyer | Out of scope. Plug-in case |
| 25-001053 | 2025-01-17 06:20 | Rack A | Leak alarm machine room | J. Warren | Line 1 |
| 25-001427 | 2025-01-23 10:00 | Ice machine | Ice machine slow | S. Tanaka | Out of scope. Ice machine |
| 25-001729 | 2025-01-28 08:15 | Rack A | Recheck king valve leak repair | J. Warren | Line 1 |
| 25-001856 | 2025-01-30 10:05 | Walk-in dairy | Dairy walk-in warm, 46F | C. Meyer | Line 2 |
| 25-002154 | 2025-02-04 08:00 | Cases | Monthly case cleaning, dairy | Store maint | No line. Routine case cleaning |
| 25-002286 | 2025-02-06 11:00 | Dock door 2 | Door stuck half way | Vendor | Out of scope. Not refrigeration |
| 25-002571 | 2025-02-11 03:50 | Rack A | Low temp rack alarm, frozen cases warming up | J. Warren | Line 3 |
| 25-002640 | 2025-02-12 07:00 | Rack A | Replace comp 2 | J. Warren | Line 3 |
| 25-003020 | 2025-02-18 13:30 | RTU-2 | Sales floor stuffy | Coast Air | Out of scope. Rooftop unit |
| 25-003070 | 2025-02-19 08:00 | Rack A | Acid test and core change after burnout | J. Warren | Line 3 |
| 25-003077 | 2025-02-19 11:20 | Dairy case 3 | Dairy multideck not holding temp, frost pattern half the coil | S. Tanaka | Line 4 |
| 25-003499 | 2025-02-26 08:10 | Rack A | Acid test after burnout | J. Warren | Line 3 |
| 25-003571 | 2025-02-27 13:10 | CU-3 bakery/deli | Bakery walk-in 48F | C. Meyer | Line 5 |
| 25-003803 | 2025-03-03 09:00 | Dairy case 3 | Recheck leak repair dairy 3 | S. Tanaka | Line 4 |
| 25-003857 | 2025-03-04 06:50 | Frozen doors A-03 | Frozen veg doors iced up | S. Tanaka | Line 6 |
| 25-003925 | 2025-03-05 08:00 | Cases | Monthly case cleaning, meat | Store maint | No line. Routine case cleaning |
| 25-003983 | 2025-03-06 07:30 | Frozen doors A-03 | Install defrost heater | S. Tanaka | Line 6 |
| 25-004309 | 2025-03-11 15:00 | Walk-in produce | Door gasket torn | Store maint | No line. Store maintenance: door, gasket, curtain or light |
| 25-004719 | 2025-03-18 08:00 | Rack A | Q1 leak inspection, all systems | C. Meyer | Line 7 |
| 25-004840 | 2025-03-20 09:20 | Bakery proofer | Proofer not heating | Vendor | Out of scope. Not refrigeration |
| 25-005151 | 2025-03-25 10:00 | Rack A | Recheck A-06 flare | C. Meyer | Line 7 |
| 25-005268 | 2025-03-27 09:30 | Produce case B-04 | Wet rack produce 44F | S. Tanaka | Line 8 |
| 25-005938 | 2025-04-07 08:00 | RTU-1 to RTU-6 | Quarterly PM rooftops | Coast Air | Out of scope. Rooftop unit |
| 25-006124 | 2025-04-10 10:30 | Frozen doors A-05 | Door heater/light out | Store maint | No line. Store maintenance: door, gasket, curtain or light |
| 25-006359 | 2025-04-14 05:00 | Low temp rack | Low temp rack gas conversion to R-448A (capital 24-0931) | S. Tanaka | No line. Planned work: refrigerant conversion |
| 25-006851 | 2025-04-22 08:00 | Rack B | One week check after conversion | S. Tanaka | No line. Planned work: one week check after conversion |
| 25-006966 | 2025-04-24 04:15 | Rack B | Oil level fail comp 3 | C. Meyer | Line 9 |
| 25-007297 | 2025-04-29 16:10 | RTU-4 | Pharmacy warm | C. Meyer | Out of scope. Rooftop unit |
| 25-007454 | 2025-05-02 05:30 | Rack A | Frozen food warm, oil fail comp 2 | J. Warren | Line 9 |
| 25-007708 | 2025-05-06 09:00 | Rack B | High receiver level, spring change over | J. Warren | No line. Winter charge removed, see Refrigerant tab |
| 25-007828 | 2025-05-08 08:00 | Cases | Monthly case cleaning, produce | Store maint | No line. Routine case cleaning |
| 25-008151 | 2025-05-13 15:10 | Rack A | Leak alarm | J. Warren | Line 10 |
| 25-008266 | 2025-05-15 12:40 | Ice machine | No ice | S. Tanaka | Out of scope. Ice machine |
| 25-008684 | 2025-05-22 09:00 | Deli hood | Hood fan belt | Store maint | Out of scope. Not refrigeration |
| 25-008987 | 2025-05-27 08:00 | Rack A | Recheck liquid line | J. Warren | Line 10 |
| 25-008989 | 2025-05-27 09:00 | Rack B | Low receiver level | J. Warren | Line 11 |
| 25-009204 | 2025-05-30 22:40 | Rack B | Oil level fail comp 3 | S. Tanaka | Line 9 |
| 25-009424 | 2025-06-03 12:30 | CU-3 bakery/deli | Bakery walk-in warm again | C. Meyer | Line 5 |
| 25-009536 | 2025-06-05 08:00 | Cases | Monthly case cleaning, frozen doors | Store maint | No line. Routine case cleaning |
| 25-009852 | 2025-06-10 13:00 | Self-contained case #2 | Energy drink cooler warm | Vendor | Out of scope. Plug-in case |
| 25-009891 | 2025-06-11 03:20 | Rack B | Oil level fail comp 3, comp 2 | C. Meyer | Line 9 |
| 25-010265 | 2025-06-17 07:15 | Frozen doors B-05 | Pizza/entree doors 18F, no comm to case | C. Meyer | Line 12 |
| 25-010390 | 2025-06-19 08:00 | Racks | Q2 leak inspection, all systems | C. Meyer | No line. Q2 leak inspection, no leaks |
| 25-010781 | 2025-06-25 19:30 | Leak panel | Leak panel alarm zone 3 | C. Meyer | No line. False alarm, floor stripper fumes |
| 25-011115 | 2025-07-01 05:00 | Rack B | Oil level fail comp 2 | S. Tanaka | Line 9 |
| 25-011197 | 2025-07-02 14:20 | Rack A condenser | Condenser fan 3 not running | C. Meyer | Line 13 |
| 25-011489 | 2025-07-07 08:00 | RTU-1 to RTU-6 | Quarterly PM rooftops | Coast Air | Out of scope. Rooftop unit |
| 25-011563 | 2025-07-08 14:20 | RTU-5 | Break room hot | Coast Air | Out of scope. Rooftop unit |
| 25-011627 | 2025-07-09 15:35 | Rack B | Comp 3 down, frozen cases climbing | S. Tanaka | Line 14 |
| 25-011913 | 2025-07-14 07:10 | Rack A | Comp 1 runs but no pumping | C. Meyer | Line 15 |
| 25-012100 | 2025-07-17 08:00 | Rack B | Acid test after comp change | S. Tanaka | Line 14 |
| 25-012347 | 2025-07-21 10:00 | Walk-in freezer B-08 | Door not closing | Store maint | No line. Store maintenance: door, gasket, curtain or light |
| 25-012544 | 2025-07-24 15:00 | RTU-3 | Front end hot | Coast Air | Out of scope. Rooftop unit |
| 25-013261 | 2025-08-05 10:00 | Dairy cases A-02 | Dairy lineup freezing product | S. Tanaka | Line 17 |
| 25-013379 | 2025-08-07 08:00 | Cases | Monthly case cleaning, dairy | Store maint | No line. Routine case cleaning |

… (39 more rows in the original file)

**Sheet: Cylinder backup**

| Date | Cylinder | Refrigerant | System as logged | Asset ID | Move | lb | Counted as | WO number | Service record line | Tech |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025-01-09 | V7-2408 | R-407A | Rack B | REF-118-01 | Into system | 25 | Other lb in | 25-000567 | No line | JW |
| 2025-01-09 | V7-2418 | R-407A | Rack B | REF-118-01 | Into system | 25 | Other lb in | 25-000567 | No line | JW |
| 2025-01-09 | V7-2422 | R-407A | Rack B | REF-118-01 | Into system | 5 | Other lb in | 25-000567 | No line | JW |
| 2025-01-21 | V4-2437 | R-404A | Rack A | REF-118-02 | Into system | 24 | Counted as added | 25-001053 | Line 1 | JW |
| 2025-01-21 | V4-2443 | R-404A | Rack A | REF-118-02 | Into system | 23 | Counted as added | 25-001053 | Line 1 | JW |
| 2025-02-12 | R4-111 | R-404A | Rack A | REF-118-02 | Recovered | 11 | Other lb out | 25-002640 | Line 3 | JW |
| 2025-02-12 | R4-111 | R-404A | Rack A | REF-118-02 | Put back | 11 | Other lb in | 25-002640 | Line 3 | JW |
| 2025-02-24 | V7-2431 | R-407A | Dairy 3 | REF-118-01 | Into system | 25 | Counted as added | 25-003077 | Line 4 | ST |
| 2025-02-24 | V7-2435 | R-407A | Dairy 3 | REF-118-01 | Into system | 13.5 | Counted as added | 25-003077 | Line 4 | ST |
| 2025-02-27 | V4-2430 | R-404A | bakery | REF-118-03 | Into system | 9.5 | Counted as added | 25-003571 (not in log, matched) | Line 5 | CM |
| 2025-03-18 | V4-2430 | R-404A | A-06 | REF-118-02 | Into system | 4.5 | Counted as added | 25-004719 | Line 7 | CM |
| 2025-03-18 | V4-2472 | R-404A | A-06 | REF-118-02 | Into system | 24 | Counted as added | 25-004719 | Line 7 | CM |
| 2025-03-18 | V4-2481 | R-404A | A-06 | REF-118-02 | Into system | 5 | Counted as added | 25-004719 | Line 7 | CM |
| 2025-04-14 | R4-B018 | R-404A | LT rack conv | REF-118-02 | Recovered | 205 | Other lb out | 25-006359 | No line | ST |
| 2025-04-14 | R4-B022 | R-404A | LT rack conv | REF-118-02 | Recovered | 210.5 | Other lb out | 25-006359 | No line | ST |
| 2025-04-14 | R4-B023 | R-404A | LT rack conv | REF-118-02 | Recovered | 198 | Other lb out | 25-006359 | No line | ST |
| 2025-04-14 | R4-B031 | R-404A | LT rack conv | REF-118-02 | Recovered | 148 | Other lb out | 25-006359 | No line | ST |
| 2025-04-15 | V8-L311 | R-448A | LT rack conv | REF-118-02 | Into system | 125 | Other lb in | 25-006359 | No line | ST |
| 2025-04-15 | V8-L312 | R-448A | LT rack conv | REF-118-02 | Into system | 125 | Other lb in | 25-006359 | No line | ST |
| 2025-04-16 | V8-L313 | R-448A | LT rack conv | REF-118-02 | Into system | 125 | Other lb in | 25-006359 | No line | ST |
| 2025-04-16 | V8-L314 | R-448A | LT rack conv | REF-118-02 | Into system | 125 | Other lb in | 25-006359 | No line | ST |
| 2025-04-16 | V8-L315 | R-448A | LT rack conv | REF-118-02 | Into system | 125 | Other lb in | 25-006359 | No line | ST |
| 2025-04-16 | V8-L316 | R-448A | LT rack conv | REF-118-02 | Into system | 110 | Other lb in | 25-006359 | No line | ST |
| 2025-04-22 | V8-2423 | R-448A | Rack B | REF-118-02 | Into system | 1.5 | Other lb in | 25-006851 | No line | ST |
| 2025-04-22 | V8-2458 | R-448A | Rack B | REF-118-02 | Into system | 18.5 | Other lb in | 25-006851 | No line | ST |
| 2025-04-29 | V10-2425 | R-410A | RTU-4 | RTU-4 | Into system | 6 | Out of scope | 25-007297 (not in log, matched) | No line | CM |
| 2025-05-06 | R7-174 | R-407A | Rack B | REF-118-01 | Recovered | 55 | Other lb out | 25-007708 | No line | JW |
| 2025-05-20 | V8-2451 | R-448A | Rack A | REF-118-02 | Into system | 10 | Counted as added | 25-008151 | Line 10 | JW |
| 2025-05-20 | V8-2467 | R-448A | Rack A | REF-118-02 | Into system | 25 | Counted as added | 25-008151 | Line 10 | JW |
| 2025-05-20 | V8-2470 | R-448A | Rack A | REF-118-02 | Into system | 7 | Counted as added | 25-008151 | Line 10 | JW |
| 2025-05-27 | V7-2478 | R-407A | Rack B | REF-118-01 | Into system | 3 | Counted as added | 25-008989 (not in log, matched) | Line 11 | JW |
| 2025-05-27 | V7-2488 | R-407A | Rack B | REF-118-01 | Into system | 21.5 | Counted as added | 25-008989 (not in log, matched) | Line 11 | JW |
| 2025-06-03 | V4-2522 | R-404A | CU3 | REF-118-03 | Into system | 14 | Counted as added | 25-009424 | Line 5 | CM |
| 2025-07-10 | R8-142 | R-448A | Rack B | REF-118-02 | Recovered | 10 | Other lb out | 25-011627 | Line 14 | ST |
| 2025-07-10 | R8-142 | R-448A | Rack B | REF-118-02 | Put back | 10 | Other lb in | 25-011627 | Line 14 | ST |
| 2025-07-14 | R7-145 | R-407A | Rack A | REF-118-01 | Recovered | 9 | Other lb out | 25-011913 | Line 15 | CM |
| 2025-07-14 | R7-145 | R-407A | Rack A | REF-118-01 | Put back | 9 | Other lb in | 25-011913 | Line 15 | CM |
| 2025-08-19 | V8-2499 | R-448A | Rack B | REF-118-02 | Into system | 18 | Counted as added | 25-013808 | Line 16 | CM |
| 2025-08-19 | V8-2506 | R-448A | Rack B | REF-118-02 | Into system | 25 | Counted as added | 25-013808 | Line 16 | CM |
| 2025-08-19 | V8-2513 | R-448A | Rack B | REF-118-02 | Into system | 23.5 | Counted as added | 25-013808 | Line 16 | CM |
| 2025-08-28 | V7-2500 | R-407A | Rack A | REF-118-01 | Into system | 15 | Counted as added | 25-014611 | Line 18 | ST |
| 2025-08-28 | V7-2522 | R-407A | Rack A | REF-118-01 | Into system | 15 | Counted as added | 25-014611 | Line 18 | ST |
| 2025-09-18 | V7-2522 | R-407A | Meat A-07 | REF-118-01 | Into system | 10 | Counted as added | 25-014611 | Line 18 | ST |
| 2025-09-18 | V7-2551 | R-407A | Meat A-07 | REF-118-01 | Into system | 25 | Counted as added | 25-014611 | Line 18 | ST |
| 2025-09-18 | V7-2556 | R-407A | Meat A-07 | REF-118-01 | Into system | 25 | Counted as added | 25-014611 | Line 18 | ST |
| 2025-09-18 | V7-2564 | R-407A | Meat A-07 | REF-118-01 | Into system | 1 | Counted as added | 25-014611 | Line 18 | ST |
| 2025-09-22 | V4-2565 | R-404A | CU-3 | REF-118-03 | Into system | 8 | Counted as added | 25-016192 | Line 5 | CM |
| 2025-09-22 | V4-2571 | R-404A | CU-3 | REF-118-03 | Into system | 4 | Counted as added | 25-016192 | Line 5 | CM |
| 2025-09-30 | V8-2534 | R-448A | B-04 | REF-118-02 | Into system | 0.5 | Counted as added | 25-016676 | Line 19 | JW |
| 2025-09-30 | V8-2541 | R-448A | B-04 | REF-118-02 | Into system | 12 | Counted as added | 25-016676 | Line 19 | JW |
| 2025-10-06 | R4-111 | R-404A | CU-3 | REF-118-03 | Recovered | 43.5 | Other lb out | 25-017036 | Line 5 | CM |
| 2025-10-06 | R4-111 | R-404A | CU-3 | REF-118-03 | Put back | 43.5 | Other lb in | 25-017036 | Line 5 | CM |
| 2025-10-06 | V4-2571 | R-404A | CU-3 | REF-118-03 | Into system | 2.5 | Counted as added | 25-017036 | Line 5 | CM |
| 2025-11-12 | V8-2541 | R-448A | Rack B | REF-118-02 | Into system | 13 | Counted as added | 25-018878 | Line 22 | JW |
| 2025-11-12 | V8-2547 | R-448A | Rack B | REF-118-02 | Into system | 25 | Counted as added | 25-018878 | Line 22 | JW |
| 2025-11-12 | V8-2555 | R-448A | Rack B | REF-118-02 | Into system | 20 | Counted as added | 25-018878 | Line 22 | JW |
| 2025-12-10 | V7-2564 | R-407A | Rack A | REF-118-01 | Into system | 18 | Counted as added | 25-020943 | Line 24 | ST |
