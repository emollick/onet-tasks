# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RBX-15\_G4\_memo.docx

[Open the file](output/RBX-15_G4_memo.docx) · Word document, 42 KB

**To:** Leticia Carter, Director of Product Engineering, Red Bluff Switchgear Co.  
**From:** Applications Engineering, White Rock Lightguide Company  
**Date:** August 28, 2026 **Ref:** PRD-0417 Rev D **With:** RBX-15_G4_technology_selection.xlsx

#### 1. Decisions

**Fit F1, F2, F3, F4, F5 and F8. Leave out F6 and F7.** One set of parts serves both lineups and both are inside their limits.

| **Lineup** | **Material** | **Per section** | **Limit** | **In hand, whole lineup** |
|------------|--------------|-----------------|-----------|---------------------------|
| RL-10      | \$34,411     | \$3,441.10      | \$3,500   | \$589                     |
| RL-4       | \$20,001     | \$5,000.25      | \$5,600   | \$2,399                   |

**One figure must be settled before October 30.** F1 passes at all 32 arc locations on the arc-flash study as issued. The study may understate the energy at the four incoming-cable and main-breaker compartments. If it does, they come out at up to 4.10 cal/cm² and F1 fails there with any part on the pricing sheet (section 2).

|                                   | **Use**                                                                               | **Why the others lost**                                                                                                                                                                                                                                                       |
|-----------------------------------|---------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **F1** Arc flash                  | **ABR-2**, **ABR-X10**, **PS-10** in each closed compartment, **LP-S** along each bus | ABR-1: its slower output gives 3.97 cal/cm², inside 4.0 but without your 5%. LP-P: rated 70 °C; the air along the 3000 A bus reaches 74.5 °C at 40 °C ambient. It would survive on the 2000 A bus of RL-4, but one part must serve both.                                      |
| **F2** Stab and joint temperature | **FL-6, FL-12, FL-18** with **FP-D** probes                                           | Gratings (FI, GS-1): F2 lets any one point run hot, so a channel holds 13 sensors, not the catalog 40. Cost is then \$25,902 against \$16,879 on RL-10 (F2 and F3). FP-A: steel armor across the line-to-ground gap. SW tags: ±4 °C, stop at 150 °C. RD-2: averages over 1 m. |
| **F3** Cable-pad temperature      | Same parts as F2                                                                      | Beat F6 for the Should money: ten pad failures in the log. It adds \$4,669 to RL-10.                                                                                                                                                                                          |
| **F4** Partial discharge          | **PD-B**, **PD-T**, **PD-H**                                                          | LumaCoil needs light. In the log, 11 of 15 insulation failures were inside castings, bushings or terminations, where none gets out. It is \$730 cheaper on RL-10 and does not meet F4.                                                                                        |
| **F5** Racking view               | **CV-W**, **CV-H**                                                                    | CV-IR has the better picture, but its 850 nm light is 1.4 to 1.9 times the arc sensor's pickup. After 2 s the relay blocks that sensor for the rest of the racking. CV-W reaches about half of pickup.                                                                        |
| **F6** Infrared windows           | **Leave out**                                                                         | The Type 2B rear cover was tested plain; a hole in it ends that certificate, and R1 allows no retest. The joints are taped and booted, so a camera would see only boots. F6 added to the package would take RL-10 to \$3,889.60 a section.                                    |
| **F7** Optical current sensing    | **Leave out.** Keep the iron-core CTs                                                 | OC-3 has no 5 A output, and your relays and the ABR-2 need one. It would take RL-10 to \$5,211.10 a section.                                                                                                                                                                  |
| **F8** Isolated signalling        | **LK-P** in the gear, **LK-G** to the 69 kV relays                                    | LK-H does not match the 62.5/125 fiber already in the ground or the 820 nm relay input, and costs more than LK-P in the gear.                                                                                                                                                 |

White Rock makes LP-S, LP-P and LumaCoil. Only LP-S is in the package, at \$420 on RL-10.

#### 2. The reasons that matter

**Arc flash (Raul Sullivan).** Light finds the arc, and current confirms it, at every location. The working limit is 3.80 cal/cm²: 4.0 less 5%.

| **RL-10 location**                          | **Trips**                 | **Signals**                       | **Clears in** | **cal/cm²** |
|---------------------------------------------|---------------------------|-----------------------------------|---------------|-------------|
| Bus, feeder cells, VT cells, transition bus | Main on that bus, and tie | Light and main CT current         | 54.0 ms       | 2.38        |
| Tie cell                                    | Both mains and tie        | Light and current in either main  | 54.0 ms       | 2.40        |
| Feeder cable compartments                   | That feeder only          | Light and main CT current         | 54.0 ms       | 2.43        |
| Incoming cables and main cell, T1           | 52-T1                     | Light, and 50P in the 69 kV relay | 91.4 ms       | 3.67        |
| Incoming cables and main cell, T2           | 52-T2                     | Light, and 50P in the 69 kV relay | 91.4 ms       | **3.74**    |

The main CTs are on the bus side of the mains, so they cannot see a fault in the incoming cables. Only the 69 kV breaker can clear it. At the factory setting, light and main current, the arc relay would not trip. Those zones must be light only, with the current check made by the free 50P in the transformer relay. That costs no time. The trip must go straight to TC2, with the 86T lockout operating alongside. Through the lockout alone the result is 4.23 cal/cm².

**The study question.** At 21.5 kA, in the same electrode configuration, the study implies 40.9 cal/cm² per second at the T2 incoming cables but 44.3 and 44.8 at the tie and feeder cables. These should match. The 0.55 s incoming result may be the study's reduced-current case, which a fast trip makes irrelevant. At 44.8 the answer is 4.10. The 69 kV breaker alone takes 83.4 ms of the 91.4, so no other relay or sensor would rescue it. You would need a faster proven breaker time or a relaxed limit at those four locations.

**Temperature and partial discharge.** Hot stabs, bus joints and cable pads make up 27 of the 63 logged events. Each point gets its own probe and channel, so a broken lead loses one reading, where a broken grating array loses every sensor beyond the break. For partial discharge, the electrical pickups hear what happens inside solid insulation, which is where most of the logged failures began.

**Windows (Maria Hussain).** F6 in place of F3 would fit the budget, so this was decided on evidence. Cable-pad failures have cost \$1.35 million in ten years. The log shows infrared surveys before two failures: one saw a boot 6 °C warm over a joint near 140 °C; the other, with the rear cover off, reported nothing. The bus compartment also has no outside cover to put a window in. Sales can offer continuous readings at every pad, stab and field joint instead. **Do not quote 4.0 cal/cm² as a catalog figure.** It depends on each site's fault level and upstream breaker, and RL-4 has no study. At the full 31.5 kA rating with a 5-cycle upstream breaker, I estimate more than 5 at the incoming cables.

**Cost (Alexis Huang).** RL-10 has \$589 in hand and no spare light-sensor input. One more ABR-X10 puts it \$51 over. Connectors for the two loops at the shipping splits are not on the pricing sheet and must come out of the \$589. All quotes end December 31, 2026. Parts for the March 22 shipment could, on lead time alone, be ordered as late as mid-January, so order or extend before then.

#### 3. What you must do or accept

|     | **For the package to work as claimed**                                                                                                                                                                        | **Who**                   | **By**                 |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|------------------------|
| 1   | Rerun the study at 91.4 ms and full arcing current for the four incoming and main-cell locations. Include the tie cell with both buses live.                                                                  | Julie Bennett             | Freeze                 |
| 2   | Wire the transformer relays: fiber input and 50P together, to TC2 direct and 86T at once. Test light to relay output at 9.5 ms or less (8.0 by data sheet).                                                   | Raul Sullivan, yard owner | Test before energizing |
| 3   | Measure the yard fiber. The 655 m route to 52-T2 has 0.90 dB in hand. Two connectors beyond the four listed would use it up.                                                                                  | Raul Sullivan             | Freeze                 |
| 4   | Put two settings on the production sheet: arc zones as in the workbook, and fast scan on every FL-12 and FL-18. On standard scan, 18 channels take 18 s and F2 fails.                                         | Product Engineering       | Freeze                 |
| 5   | Heat the low-voltage compartments. The FL units stop at -20 °C and the ABR-2 at -25 °C; your range goes to -30 °C. PD-T and PD-H stop at -25 °C in the cells.                                                 | Product Engineering       | Freeze                 |
| 6   | Get written answers. Norvane: can one sensor sit in two zones, and do modules link to the base by fiber? Fenwick: can one LK-P carry two feeder trips and data? If not, add five links: \$3,470.10 a section. | Alexis Huang              | Freeze                 |
| 7   | Have the certifying lab confirm that added fibers, probes and cameras leave the Generation 3 tests standing.                                                                                                  | Product Engineering       | Freeze                 |
| 8   | **Accept** that R3 covers temperature probes, not light-sensor leads, five of which cross a shipping split. The strict reading costs \$4,184.10 a section, and even the Must items would not fit.             | Leticia Carter            | Freeze                 |
| 9   | **Accept** copper between sections for the CT circuits to the ABR-2 and the PD sensor leads. I read F8 as covering trip and data only.                                                                        | Leticia Carter            | Freeze                 |
| 10  | **Accept** that PD sensitivity is guaranteed at exactly 100 pC, with the standard noise gate. Check it beside live rectifier load on the first unit.                                                          | Leticia Carter, Ostrander | First unit             |

Ground faults are held to 400 A, too little for the arc relay's current check. The base ground relays must clear them; Raul should confirm the settings. The workbook lists all 20 assumptions and open points, with what changes if each is wrong.

## RBX-15\_G4\_technology\_selection.xlsx

[Open the file](output/RBX-15_G4_technology_selection.xlsx) · Excel workbook, 104 KB

**Sheet: Summary**

| RBX-15 Generation 4: technology selection |   |   |   |   |
|---|---|---|---|---|
| Workbook for PRD-0417 Rev D. Prepared for Leticia Carter, Red Bluff Switchgear Co., August 2026. |   |   |   |   |
| Decisions |   |   |   |   |
| Feature |   | Use | Result | Reason in one line |
| F1 | Arc flash | ABR-2, ABR-X10, PS-10, LP-S | IN | Worst location 3.74 cal/cm² in 91.4 ms, against 3.80 |
| F2 | Stab and joint temperature | FL-6, FL-12, FL-18 with FP-D | IN | Meets range, accuracy and interval. Gratings cost \$9,023 more on RL-10 |
| F3 | Cable-pad temperature | Same parts as F2 | IN | Beat F6 on evidence: 10 pad failures in ten years |
| F4 | Partial discharge | PD-B, PD-T, PD-H | IN | 11 of 15 logged PD failures were inside solid insulation, out of sight of any optical sensor |
| F5 | Racking view | CV-W, CV-H | IN | CV-IR would blind the arc sensor |
| F6 | Infrared windows | Nothing | OUT | Breaks the arc-resistance test and sees only boots |
| F7 | Optical current sensing | Nothing. Keep the iron-core CTs | OUT | No 5 A output; over the cost limit |
| F8 | Isolated signalling | LK-P between sections, LK-G to the yard | IN | Yard link to 52-T2 has 0.90 dB in hand |
| Live checks (these follow the choices and numbers you change) |   |   |   |   |
|   | Check | Value | Result | Where |
| 1 | Arc locations | 32 of 32 locations pass 3.80 cal/cm² | PASS | RL-10 arc |
| 2 | RL-10 material, \$ per section | 3441.1 | PASS | Cost. Limit \$3,500; total \$34,411; in hand \$589 |
| 3 | RL-4 material, \$ per section | 5000.25 | PASS | Cost. Limit \$5,600; total \$20,001; in hand \$2,399 |
| 4 | Chosen loop, °C in bus compartment | 74.5 | PASS | Temperature |
| 5 | Chosen camera against arc sensor | CV-W | PASS | Camera light |
| 6 | Longest light-sensor lead, m | 8.95 | PASS | PS-10 leads |
| 7 | Yard fiber to 52-T2, dB in hand | 0.904 | PASS | Links |
| How to use it |   |   |   |   |
| Blue figures on cream are inputs. Change them on Inputs and Prices, or on the sheet that shows them. Everything else is formula. |   |   |   |   |
| The seven choices at the top of Inputs swap parts or features. Cost, trip times and the checks above follow. The decisions and reasons in words do not rewrite themselves. |   |   |   |   |
| Rows 16 to 18 of Arc sensitivity need your attention before the freeze: the study may understate the energy at the incoming compartments. See Open points, no. 1. |   |   |   |   |
| Pass and fail are judged on unrounded values. Figures quoted in words are rounded against us. |   |   |   |   |

**Sheet: Selection**

| Selection for each feature |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per candidate. Value and limit are live. Part numbers as on the pricing sheet. |   |   |   |   |   |   |   |   |   |
| Feature | Rank | Requirement (PRD-0417 Rev D) | Candidate | Deciding number or reason | Value | Limit | Test | Result | Why |
| F1 | Must | Arc fault in any primary compartment: 4.0 cal/cm² or less at 36 in. with 5% in hand. Normal arrangement, racking included. No nuisance trips | ABR-2 + ABR-X10 | Energy at the worst location, cal/cm² | 3.7364 | 3.8 | PASS | SELECTED | Solid-state output. 91.4 ms to clear at the incoming cables |
|   |   |   | ABR-1 | Same location, cal/cm² | 3.9614 | 3.8 | FAIL | REJECTED | Its 6 ms electromechanical output leaves less than the 5% the PRD asks for |
|   |   |   | Trip 69 kV breaker through 86T only | Same location, ABR-2, cal/cm² | 4.2273 | 3.8 | FAIL | REJECTED | 12 ms of lockout time. Keep 86T operating in parallel, and trip TC2 direct |
|   |   |   | PS-10 | One in each closed primary compartment, all cells and rear compartments | 30 | 30 | PASS | SELECTED | Tells the relay which compartment, so a feeder cable fault trips only that feeder |
|   |   |   | LP-S | Bus compartment air at 40 °C ambient, °C | 74.5 | 125 | PASS | SELECTED | One loop covers each open bus run. Mind the 60 mm bend radius |
|   |   |   | LP-P | Bus compartment air at 40 °C ambient, °C | 74.5 | 70 | FAIL | REJECTED | Over its continuous rating on the 3000 A bus. It would survive on RL-4, but one set of parts must serve both |
| F2 | Must | Every stab and field-bolted bus joint, each phase. -30 to +180 °C, ±2 °C, new reading every 10 s. One point may be hot while the rest are at ambient | FL-6/12/18 + FP-D | Accuracy, ± °C | 1 | 2 | PASS | SELECTED | One probe per point, reads -40 to +200 °C. Set to fast scan: 6 s on 18 channels; standard scan is 18 s and fails |
|   |   |   | FP-A probe | Conducting parts across the 7.5 in. line-to-ground clearance | 1 | 0 | FAIL | REJECTED | Stainless armor from a stab to the wall. Same price, tougher, and it would void the dielectric tests (R1) |
|   |   |   | FI-4/8/16 + GS-1 | RL-10 temperature system, \$ | 25902 | 16879 | FAIL | REJECTED | F2 allows only 13 sensors per channel, not 40. Dearer on RL-4 too: \$15,994 against \$8,043. Unit rated only to 0 °C |
|   |   |   | RD-2 | Length averaged into one reading, m | 1 | 0.1 | FAIL | REJECTED | A hot joint is about 0.1 m long (my estimate) and would be averaged away. Fiber stops at 150 °C |
|   |   |   | SW-R + SW-T | Accuracy, ± °C | 4 | 2 | FAIL | REJECTED | Also stops at 150 °C; F2 needs 180. Metal-based tag at line potential |
| F3 | Should | As F2, one point per phase at each set of cable pads | FL-6/12/18 + FP-D | Pad failures in the log a contact probe would see | 10 | 1 | PASS | SELECTED | Costs \$4,669 on RL-10. Same parts as F2. Wins over F6: pad failures cost \$1,350,200 in ten years |
| F4 | Must | On-line PD, 100 pC and above, in epoxy CTs, bushings and terminations, and on surfaces. Located to the section | PD-B + PD-T + PD-H | Guaranteed sensitivity, pC | 100 | 100 | PASS | SELECTED | Electrical pickup hears discharge inside solids. Meets the number with nothing in hand, and only with the standard noise gate |
|   |   |   | LC-PD-R + LC-PD-F (LumaCoil) | Logged PD failures hidden inside solid insulation | 11 | 0 | FAIL | REJECTED | Needs light. Castings and stress cones are opaque. It could see 4 of 15. Cheaper, but does not meet F4 |
| F5 | Must | Operator 30 ft away sees shutters and stabs live while racking, doors shut | CV-W + CV-H | Direct light at the arc sensor, main cell, lx | 4756.24 | 10000 | PASS | SELECTED | White light stays below pickup, 5,116 lx with reflections. Picture goes by fiber up to 300 m. Some glare from plated parts |
|   |   |   | CV-IR | Direct light at the arc sensor, feeder cell, W/m² | 27.6817 | 20 | FAIL | REJECTED | Better picture and \$14 cheaper, but it blocks the arc sensor for the whole racking operation |
| F6 | Should | Window in the rear cover of each cable compartment and one for each section's bus compartment, for an 8 to 14 µm camera | IW-C | Openings in the Type 2B rear cover | 1 | 0 | FAIL | OUT | R1: cover was tested plain, no retest. Pads and joints are taped and booted. The bus compartment has no outside cover. RL-10 would be \$3,890 a section |
|   |   |   | IW-P | Openings in the Type 2B rear cover | 1 | 0 | FAIL | OUT | Same. Also \$17 dearer, with less transmission in the 8 to 14 µm band (0.42 against 0.48) |
| F7 | Want | Fiber-optic sensors replace iron-core CTs at mains and tie, 0.3 class metering and protection | OC-3 | RL-10 cost per section with it in, \$ | 5211.1 | 3500 | FAIL | OUT | Digital output only. The base relays and the ABR-2 need 5 A. No logged failure was a CT accuracy or saturation fault |
|   |   |   | Existing iron-core CTs | Feed base relays and ABR-2 at 5 A |   |   |   | KEEP | F1 depends on them |
| F8 | Must | No copper for trip or data between sections or to an upstream breaker. One link from each section to the gateway | LK-P, section to gateway | Optical power in hand, longest run (11 m), dB | 5.3 | 0 | PASS | SELECTED | One per section, cable included |
|   |   |   | LK-G, to 69 kV relays | Optical power in hand, 655 m to 52-T2, dB | 0.904 | 0 | PASS | SELECTED | Matches the fiber in the ground and the relay input (820 nm, ST). Tight: measure the route |
|   |   |   | LK-H | Optical power in hand, 410 m to 52-T1, dB | -0.1 | 0 | FAIL | REJECTED | Wrong fiber and wavelength for the yard; costs more than LK-P inside |
| White Rock Lightguide makes LP-S, LP-P and LumaCoil. All other parts are from other suppliers. |   |   |   |   |   |   |   |   |   |

**Sheet: RL-10 fit**

| RL-10: what is fitted where |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-1183, drawing E-4410 Rev 3. Layout from Reference\_lineup\_schedules.xlsx. Change Type or Field joints and the counts follow. Blue counts are placement decisions. Dot = none. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Totals by section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Ship. group |   |   |   |   | PS-10 | Loop (ends here) | Stab probes | Bus-joint probes | Cable-pad probes | FP-D total | PD-T | PD-H | Camera | IR window |
| S1 | 1 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| S2 | 1 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| S3 | 1 |   |   |   |   | 3 | 0 | 6 | 3 | 3 | 12 | 1 | 1 | 1 | 0 |
| S4 | 2 |   |   |   |   | 2 | 0 | 6 | 0 | 3 | 9 | 1 | 1 | 1 | 0 |
| S5 | 2 |   |   |   |   | 2 | 2 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S6 | 2 |   |   |   |   | 1 | 0 | 0 | 3 | 0 | 3 | 1 | 0 | 0 | 0 |
| S7 | 3 |   |   |   |   | 2 | 0 | 6 | 0 | 3 | 9 | 1 | 1 | 1 | 0 |
| S8 | 3 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| S9 | 3 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| S10 | 3 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| TOTAL |   |   |   |   |   | 30 | 2 | 84 | 6 | 39 | 129 | 10 | 13 | 14 | 0 |
| Compartment by compartment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Ship. group | Compartment | Contents | Type | Field joints | PS-10 | Loop (ends here) | Stab probes | Bus-joint probes | Cable-pad probes | FP-D total | PD-T | PD-H | Camera | IR window |
| S1 | 1 | Upper front | 52-A1 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 1 | 0 |
| S1 | 1 | Lower front | 52-A2 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S1 | 1 | Main bus | Bus A | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S1 | 1 | Rear upper | Cables, 52-A1 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S1 | 1 | Rear lower | Cables, 52-A2 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S1 | 1 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S2 | 1 | Upper front | 52-A3 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 1 | 0 |
| S2 | 1 | Lower front | 52-A4 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S2 | 1 | Main bus | Bus A | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S2 | 1 | Rear upper | Cables, 52-A3 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S2 | 1 | Rear lower | Cables, 52-A4 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S2 | 1 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S3 | 1 | Upper front | 52-A5 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S3 | 1 | Lower front | Bus A VT drawout | VT |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S3 | 1 | Main bus | Bus A. Field joint to S4 | Bus | 1 | 0 | 0 | 0 | 3 | 0 | 3 | 0 | 0 | 0 | 0 |
| S3 | 1 | Rear upper | Cables, 52-A5 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S3 | 1 | Rear lower | Blanked | Blank |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S3 | 1 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S4 | 2 | Upper front | Instruments only | Instrument |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S4 | 2 | Lower front | 52-MA | Main |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S4 | 2 | Main bus | Bus A | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S4 | 2 | Rear, full height | Incoming cables from T1 | Incoming |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S4 | 2 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S5 | 2 | Upper front | Instruments only | Instrument |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S5 | 2 | Lower front | 52-TIE | Tie |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S5 | 2 | Main bus | Bus A | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S5 | 2 | Rear, full height | Transition bus (electrically Bus B) | Transition |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S5 | 2 | Low-voltage | Electronics | LV |   | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S6 | 2 | Upper front | Bus B VT drawout | VT |   | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| S6 | 2 | Lower front | Blanked | Blank |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S6 | 2 | Main bus | Bus B with riser. Field joint to S7 | Bus | 1 | 0 | 0 | 0 | 3 | 0 | 3 | 0 | 0 | 0 | 0 |
| S6 | 2 | Rear upper | Blanked | Blank |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S6 | 2 | Rear lower | Blanked | Blank |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S6 | 2 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S7 | 3 | Upper front | Instruments only | Instrument |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S7 | 3 | Lower front | 52-MB | Main |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S7 | 3 | Main bus | Bus B | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S7 | 3 | Rear, full height | Incoming cables from T2 | Incoming |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S7 | 3 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S8 | 3 | Upper front | 52-B1 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 1 | 0 |
| S8 | 3 | Lower front | 52-B2 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S8 | 3 | Main bus | Bus B | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S8 | 3 | Rear upper | Cables, 52-B1 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |

… (14 more rows and more columns in the original file)

**Sheet: RL-10 arc**

| RL-10: every arc-detection location |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Normal arrangement: 52-MA and 52-MB closed, 52-TIE open. Times in ms, energy in cal/cm² at 36 in. Study location and path are choices; the rest is calculated. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Section | Compartment | Contents | Sensor | Zones | Signals needed to trip (normal arrangement) | Breakers tripped (clearing breaker first) | Path | Light to decision | Relay output | Fiber link | 69 kV relay input | Wait for 50P | 86T in path | Breaker |
| 1 | S1-S5 | Main bus | Bus A, open S1 to S5 | LP-S loop | 1, 2 | Light AND CT-MA phase current | 52-MA, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 2 | S6-S10 | Main bus | Bus B, open S6 to S10 | LP-S loop | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 3 | S1 | Upper front | 52-A1 | PS-10 | 1, 2 | Light AND CT-MA phase current | 52-MA, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 4 | S1 | Lower front | 52-A2 | PS-10 | 1, 2 | Light AND CT-MA phase current | 52-MA, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 5 | S1 | Rear upper | Cables, 52-A1 | PS-10 | 7; 2 | Light AND CT-MA phase current | 52-A1 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 6 | S1 | Rear lower | Cables, 52-A2 | PS-10 | 8; 2 | Light AND CT-MA phase current | 52-A2 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 7 | S2 | Upper front | 52-A3 | PS-10 | 1, 2 | Light AND CT-MA phase current | 52-MA, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 8 | S2 | Lower front | 52-A4 | PS-10 | 1, 2 | Light AND CT-MA phase current | 52-MA, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 9 | S2 | Rear upper | Cables, 52-A3 | PS-10 | 9; 2 | Light AND CT-MA phase current | 52-A3 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 10 | S2 | Rear lower | Cables, 52-A4 | PS-10 | 10; 2 | Light AND CT-MA phase current | 52-A4 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 11 | S3 | Upper front | 52-A5 | PS-10 | 1, 2 | Light AND CT-MA phase current | 52-MA, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 12 | S3 | Lower front | Bus A VT drawout | PS-10 | 1, 2 | Light AND CT-MA phase current | 52-MA, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 13 | S3 | Rear upper | Cables, 52-A5 | PS-10 | 11; 2 | Light AND CT-MA phase current | 52-A5 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 14 | S4 | Lower front | 52-MA | PS-10 | 5; 1, 2 | Light only at ABR-2, AND 50P in the T1 relay. (52-MA: light AND its own CTs) | 52-T1 by TC2 direct, and TC1 through 86T; 52-MA, 52-TIE | 69 kV | 1.5 | 0.5 | 2 | 4 | 0 | 0 | 83.3333 |
| 15 | S4 | Rear, full height | Incoming cables from T1 | PS-10 | 5 | Light only at ABR-2, AND 50P in the T1 relay | 52-T1 by TC2 direct, and TC1 through 86T | 69 kV | 1.5 | 0.5 | 2 | 4 | 0 | 0 | 83.3333 |
| 16 | S5 | Lower front | 52-TIE | PS-10 | 1, 3; 2, 4 | Light AND (CT-MA OR CT-MB phase current) | 52-MA, 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 17 | S5 | Rear, full height | Transition bus (electrically Bus B) | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 18 | S6 | Upper front | Bus B VT drawout | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 19 | S7 | Lower front | 52-MB | PS-10 | 6; 3, 4 | Light only at ABR-2, AND 50P in the T2 relay. (52-MB: light AND its own CTs) | 52-T2 by TC2 direct, and TC1 through 86T; 52-MB, 52-TIE | 69 kV | 1.5 | 0.5 | 2 | 4 | 0 | 0 | 83.3333 |
| 20 | S7 | Rear, full height | Incoming cables from T2 | PS-10 | 6 | Light only at ABR-2, AND 50P in the T2 relay | 52-T2 by TC2 direct, and TC1 through 86T | 69 kV | 1.5 | 0.5 | 2 | 4 | 0 | 0 | 83.3333 |
| 21 | S8 | Upper front | 52-B1 | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 22 | S8 | Lower front | 52-B2 | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 23 | S8 | Rear upper | Cables, 52-B1 | PS-10 | 12; 4 | Light AND CT-MB phase current | 52-B1 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 24 | S8 | Rear lower | Cables, 52-B2 | PS-10 | 13; 4 | Light AND CT-MB phase current | 52-B2 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 25 | S9 | Upper front | 52-B3 | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 26 | S9 | Lower front | 52-B4 | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 27 | S9 | Rear upper | Cables, 52-B3 | PS-10 | 14; 4 | Light AND CT-MB phase current | 52-B3 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 28 | S9 | Rear lower | Cables, 52-B4 | PS-10 | 15; 4 | Light AND CT-MB phase current | 52-B4 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 29 | S10 | Upper front | 52-B5 | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 30 | S10 | Lower front | 52-B6 future, fitted (R4) | PS-10 | 3, 4 | Light AND CT-MB phase current | 52-MB, 52-TIE | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 31 | S10 | Rear upper | Cables, 52-B5 | PS-10 | 16; 4 | Light AND CT-MB phase current | 52-B5 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
| 32 | S10 | Rear lower | Cables, 52-B6 future, fitted (R4) | PS-10 | 17; 4 | Light AND CT-MB phase current | 52-B6 | RBX | 1.5 | 0.5 | 2 | 0 | 0 | 0 | 50 |
|   |   | Worst location | Main breaker cell 52-MB |   |   | 32 of 32 locations pass 3.80 cal/cm² |   |   |   |   |   |   |   |   |   |
| Relay zones (24 available) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zone |   | Light inputs |   |   |   |   |   | Condition |   |   |   |   |   | Trips |   |
| 1 |   | Loop A; cells 52-A1 to A5, Bus A VT, 52-MA, 52-TIE |   |   |   |   |   | Light AND CT-MA |   |   |   |   |   | 52-MA, 52-TIE |   |
| 2 |   | As zone 1, plus the five A-side feeder cable compartments |   |   |   |   |   | Light AND CT-TIE (Bus A fed through the tie after a transfer) |   |   |   |   |   | 52-TIE |   |
| 3 |   | Loop B; cells 52-B1 to B6, Bus B VT, 52-MB, 52-TIE; transition bus |   |   |   |   |   | Light AND CT-MB |   |   |   |   |   | 52-MB, 52-TIE |   |
| 4 |   | As zone 3, plus the six B-side feeder cable compartments |   |   |   |   |   | Light AND CT-TIE (Bus B fed through the tie after a transfer) |   |   |   |   |   | 52-TIE |   |
| 5 |   | Incoming cables T1 (S4 rear) and cell 52-MA |   |   |   |   |   | Light only. The current check is the 50P in the T1 relay |   |   |   |   |   | LK-G to the T1 relay: TC2 direct and 86T together |   |
| 6 |   | Incoming cables T2 (S7 rear) and cell 52-MB |   |   |   |   |   | Light only. The current check is the 50P in the T2 relay |   |   |   |   |   | LK-G to the T2 relay: TC2 direct and 86T together |   |
| 7 to 17 |   | One feeder cable compartment each, 52-A1 to A5 and 52-B1 to B6 |   |   |   |   |   | Light AND CT-MA (A side) or CT-MB (B side) |   |   |   |   |   | That feeder breaker only |   |
| Settings and checks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   |   |   | Value | Against | Result |   |   | Basis |   |   |   |   |
| Trip outputs needed: 11 feeders, 2 mains, tie, 2 transformers |   |   |   |   |   | 16 | of 20 available | OK |   |   | Supplier data sheet 1 |   |   |   |   |
| ABR-2 current pickup, x 5 A nominal (3000:5 CTs) |   |   |   |   |   | 1.2 | 3,600 A primary | OK |   |   | Proposed. Above 3000 A rated current, far below the 21.2 kA arcing current (study). Range of the relay is 0.5 to 10 x. Raul Sullivan to set |   |   |   |   |
| Full load of T1 or T2 at 69 kV, 66.7 MVA, A secondary at 1200:5 |   |   |   |   |   | 2.3254 |   |   |   |   | One-line diagram, sheet 1 of E-4410 |   |   |   |   |
| Arcing current of 21.2 kA seen at 69 kV, A secondary at 1200:5 |   |   |   |   |   | 17.6667 |   |   |   |   | Study, lower of the two sides, through the 69/13.8 ratio |   |   |   |   |
| 50P pickup at the T1 and T2 relays, A secondary |   |   |   |   |   | 4 | load 2.33, arc 17.67 | OK |   |   | Proposed. Above full load, less than a quarter of the arc. Inrush above this pickup does not trip without light. Raul Sullivan to set |   |   |   |   |
| Ground arc limited to 400 A: time to reach the working limit, s |   |   |   |   |   | 4.5552 |   |   |   |   | Estimate only: study rate scaled by current. 400 A is below every phase pickup here, so light AND current will not trip on it. The base ground relays must clear it well inside this time, or it grows to a phase fault and the light trip acts. Raul Sullivan to confirm |   |   |   |   |
| Why the incoming zones are light only at the ABR-2: CT-MA and CT-MB are on the bus side of the mains (E-4410 sheet 4), so they see nothing of a fault in the incoming cables or on the line side of the main. At the factory setting (light AND current, set 1) the relay would not trip, and after 2 s it … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Arc sensitivity**

| What the tightest arc location depends on |   |   |   |   |   |
|---|---|---|---|---|---|
| Incoming cable compartment B and cell 52-MB (T2 side), cleared by 52-T2. This is the location with the least in hand. |   |   |   |   |   |
| A. Trip path at the 69 kV breaker, study rate |   |   |   |   |   |
| Case | Total (ms) | Rate (per s) | Energy (cal/cm²) | Result | Comment |
| ABR-2, TC2 direct (selected) | 91.3333 | 40.9091 | 3.7364 | PASS | 86T also operates, at the same time, so the breaker still locks out |
| ABR-1, TC2 direct | 96.8333 | 40.9091 | 3.9614 | FAIL 5% margin | The electromechanical output alone uses up the 5% margin |
| ABR-2, existing path through 86T only | 103.333 | 40.9091 | 4.2273 | FAIL | Over the limit itself |
| ABR-1, existing path through 86T only | 108.833 | 40.9091 | 4.4523 | FAIL |   |
| ABR-2, light only, no 50P check | 91.3333 | 40.9091 | 3.7364 | PASS | Same time: the 50P check costs nothing |
| B. If an input is worse than stated (ABR-2, TC2 direct) |   |   |   |   |   |
| Case | Total (ms) | Rate (per s) | Energy (cal/cm²) | Result | Comment |
| Study figures at the worst of their rounding (22.55 cal/cm² in 0.545 s) | 91.3333 | 41.3761 | 3.779 | PASS | Holds |
| 50P output also needs the 4 ms of relay logic after its own 8 ms | 95.3333 | 40.9091 | 3.9 | FAIL 5% margin | I read the interface data as 8 ms for both paths in parallel. Prove it in the timing test |
| Energy rate as the study shows it for the tie cell | 91.3333 | 44.2857 | 4.0448 | FAIL | Same source, electrode configuration (HCB) and 21.5 kA as the incoming compartment, yet a higher rate |
| Energy rate as the study shows it for feeder cable compartments | 91.3333 | 44.8387 | 4.0953 | FAIL | As above. The worst reading of the study |
| T1 side at that worst rate, scaled to 21.2 kA | 91.3333 | 44.2131 | 4.0381 | FAIL | So all four incoming and main-cell locations turn on this point |
| Rows 16 to 18 matter. The study takes the worse of the full and reduced arcing-current cases. At 0.55 s the reduced-current case may have governed and given the lower rate. With a fixed light-based trip time, full current governs. The study needs a run at the new clearing time. I have used the … |   |   |   |   |   |
| C. Time available |   |   |   |   |   |
| Item | Value | Unit |   |   | Comment |
| Longest total time that holds the working limit, study rate | 92.8889 | ms |   |   |   |
| Less 69 kV breaker | 83.3333 | ms |   |   | Rated. It is the great part of the total |
| Left for everything from first light to relay output | 9.5556 | ms |   |   | Acceptance limit for the end-to-end timing test |
| Used by the selected parts | 8 | ms |   |   |   |
| In reserve | 1.5556 | ms |   |   |   |
| Left for detection if the worst rate applies | 1.4149 | ms |   |   | Less than the relay decision alone (1.5 ms). No listed part could then meet F1 with a 5-cycle upstream breaker |
| D. Higher fault levels: what Sales can and cannot claim (screening estimate, rate scaled by current) |   |   |   |   |   |
| Case | Total (ms) | Rate (per s) | Energy (cal/cm²) | Result | Comment |
| Bus, cells and feeder cables at the 31.5 kA rating, 3-cycle breaker | 54 | 62.4964 | 3.3748 | PASS | Holds |
| Incoming and main cell at 31.5 kA, 5-cycle upstream breaker | 91.3333 | 57.0193 | 5.2078 | FAIL | Does not hold. The claim must be made job by job |
| Incoming and main cell at 31.5 kA, 3-cycle upstream breaker | 58 | 57.0193 | 3.3071 | PASS | Holds on this estimate |

**Sheet: Cost**

| Material cost against the PRD limits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| In-gear material only. Prices from Prices; quantities from the fit sheets. Not counted, as the PRD directs: labor, field cable outside the gear, conventional CTs and base relays. |   |   |   |   |   |   |   |
| Feature | Part no. | Item | Unit price | RL-10 qty | RL-10 cost | RL-4 qty | RL-4 cost |
| F1 | ABR-2 | Arc relay base unit | 2950 | 1 | 2950 | 1 | 2950 |
| F1 | ABR-X10 | Sensor module, 10 light inputs, 4 trip outputs | 640 | 3 | 1920 | 2 | 1280 |
| F1 | PS-10 | Point light sensor, one per closed primary compartment | 86 | 30 | 2580 | 15 | 1290 |
| F1 | LP-S | Main-bus loop, one per bus | 210 | 2 | 420 | 1 | 210 |
| F2/F3 | FL-6 | Thermometer, 6 channels | 465 | 2 | 930 | 0 | 0 |
| F2/F3 | FL-12 | Thermometer, 12 channels | 810 | 3 | 2430 | 1 | 810 |
| F2/F3 | FL-18 | Thermometer, 18 channels | 1130 | 5 | 5650 | 3 | 3390 |
| F2 | FP-D | Probes at stabs and field bus joints | 61 | 90 | 5490 | 42 | 2562 |
| F3 | FP-D | Probes at cable pads | 61 | 39 | 2379 | 21 | 1281 |
| F4 | PD-B | PD acquisition unit | 2400 | 1 | 2400 | 1 | 2400 |
| F4 | PD-T | Transient-earth-voltage sensor, one per section | 145 | 10 | 1450 | 4 | 580 |
| F4 | PD-H | High-frequency CT on cable screen, one per cable compartment | 110 | 13 | 1430 | 7 | 770 |
| F5 | CV-W | Cell camera, one per drawout breaker cell | 168 | 14 | 2352 | 7 | 1176 |
| F5 | CV-H | Camera hub | 690 | 1 | 690 | 1 | 690 |
| F6 | IW-C | Infrared window (choice on Inputs) | 195 | 0 | 0 | 0 | 0 |
| F7 | OC-3 | Optical current sensor set (choice on Inputs) | 5900 | 0 | 0 | 0 | 0 |
| F8 | LK-P | Fiber link, section to gateway, one per section | 58 | 10 | 580 | 4 | 232 |
| F8 | LK-G | Fiber link to upstream breaker | 380 | 2 | 760 | 1 | 380 |
|   |   | Total material |   |   | 34411 |   | 20001 |
|   |   | Vertical sections |   |   | 10 |   | 4 |
|   |   | Cost per section |   |   | 3441.1 |   | 5000.25 |
|   |   | Limit per section (PRD section 2) |   |   | 3500 |   | 5600 |
|   |   | In hand, per section |   |   | 58.9 |   | 599.75 |
|   |   | In hand, lineup |   |   | 589 |   | 2399 |
|   |   | Result |   |   | PASS |   | PASS |
| By feature |   |   |   |   |   |   |   |
| Feature |   |   |   |   | RL-10 |   | RL-4 |
| F1 |   | Arc-flash detection and trip |   |   | 7870 |   | 5730 |
| F2 |   | Temperature: thermometers, and stab and joint probes |   |   | 14500 |   | 6762 |
| F3 |   | Cable-pad probes only (they also drive the thermometer sizes; see Cost options) |   |   | 2379 |   | 1281 |
| F4 |   | Partial discharge |   |   | 5280 |   | 3750 |
| F5 |   | Racking view |   |   | 3042 |   | 1866 |
| F6 |   | Infrared windows |   |   | 0 |   | 0 |
| F7 |   | Optical current sensing |   |   | 0 |   | 0 |
| F8 |   | Isolated signalling |   |   | 1340 |   | 612 |
|   |   | Sum, agrees with total above |   |   | 34411 |   | 20001 |
| Not on the pricing sheet and not in these totals: bulkhead connectors where the two loops cross the shipping splits, mounting hardware, and the lineup gateway (taken as base product). Any charge for the first two comes out of the RL-10 amount in hand. |   |   |   |   |   |   |   |

**Sheet: Cost options**

| Cost options: the trades and the exposures |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Base package here is always F1 to F5 and F8 with the selected parts, whatever is chosen on Inputs. Candidate systems are priced at the same counts. |   |   |   |   |   |   |   |
| A. Counts used |   |   |   |   |   |   |   |
| Item | RL-10 | RL-4 |   |   |   |   | Basis |
| Drawout breaker cells | 14 | 7 |   |   |   |   | Lineup schedules |
| Stab points | 84 | 42 |   |   |   |   |   |
| Field bus-joint points | 6 | 0 |   |   |   |   | Shipping splits only |
| Cable compartments (incoming and feeder) | 13 | 7 |   |   |   |   |   |
| Cable-pad points | 39 | 21 |   |   |   |   |   |
| Temperature points, F2 + F3 | 129 | 63 |   |   |   |   |   |
| Main-bus compartments | 10 | 4 |   |   |   |   |   |
| Infrared windows if F6 were fitted | 23 | 11 |   |   |   |   | PRD F6: each cable compartment and each section's bus compartment |
| Light sensors (PS-10) | 30 | 15 |   |   |   |   |   |
| Sections | 10 | 4 |   |   |   |   |   |
| B. Thermometer sizes, with and without the cable pads |   |   |   |   |   |   |   |
| Section | Points F2 only | Unit cost F2 only |   | Points F2 + F3 | Unit cost F2 + F3 |   |   |
| RL-10 S1 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-10 S2 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-10 S3 | 9 | 810 |   | 12 | 810 |   |   |
| RL-10 S4 | 6 | 465 |   | 9 | 810 |   |   |
| RL-10 S5 | 6 | 465 |   | 6 | 465 |   |   |
| RL-10 S6 | 3 | 465 |   | 3 | 465 |   |   |
| RL-10 S7 | 6 | 465 |   | 9 | 810 |   |   |
| RL-10 S8 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-10 S9 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-10 S10 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-10 total | 90 | 6720 |   | 129 | 9010 |   |   |
| RL-4 S1 | 6 | 465 |   | 9 | 810 |   |   |
| RL-4 S2 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-4 S3 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-4 S4 | 12 | 810 |   | 18 | 1130 |   |   |
| RL-4 total | 42 | 2895 |   | 63 | 4200 |   |   |
| C. Candidate systems priced at the same counts |   |   |   |   |   |   |   |
| System | RL-10 cost | RL-4 cost |   |   |   |   | Verdict |
| F2+F3 FL-6/12/18 with FP-D (selected) | 16879 | 8043 |   |   |   |   | Meets F2 and F3 |
| F2+F3 gratings FI + GS-1, at the true 13 sensors per channel | 25902 | 15994 |   |   |   |   | Works, but dearer on both lineups. Unit is rated only down to 0 °C |
| F2+F3 gratings at the catalog 40 sensors per channel | 12802 | 10294 |   |   |   |   | Looks cheaper on RL-10. Peaks would cross: not valid for F2 |
| F2+F3 surface-acoustic-wave tags, SW-R + SW-T | 9189 | 4143 |   |   |   |   | Cheapest. Fails accuracy (±4 °C) and range (150 °C) |
| F2+F3 Raman RD-2 | 26500 | 26500 |   |   |   |   | Fails: averages over 1.0 m, rated to 150 °C |
| F4 Ostrander PD-B + PD-T + PD-H (selected) | 5280 | 3750 |   |   |   |   | Hears discharge inside castings and terminations |
| F4 LumaCoil LC-PD-R + LC-PD-F | 4550 | 2510 |   |   |   |   | Cheaper. Cannot see discharge inside an opaque solid |
| F5 CV-W + CV-H (selected) | 3042 | 1866 |   |   |   |   | Light stays below arc-sensor pickup |
| F5 CV-IR + CV-H | 2846 | 1768 |   |   |   |   | Cheaper, better picture. Blinds or trips the arc relay |
| F6 infrared windows IW-C | 4485 | 2145 |   |   |   |   | Cannot be fitted under R1; sees only tape and boots |
| F7 optical current sensors OC-3 (mains and tie) | 17700 | 5900 |   |   |   |   | No 5 A output for the relays in the gear |
| Bus loops: LP-S (selected) | 420 | 210 |   |   |   |   | Rated 125 °C |
| Bus loops: LP-P | 190 | 95 |   |   |   |   | Too hot on the 3000 A bus |
| PS-10 in each bus compartment instead of loops (sensors only) | 860 | 344 |   |   |   |   | Dearer than loops, and RL-10 has no free inputs |
| D. Scenarios and exposures |   |   |   |   |   |   |   |
| Scenario | RL-10 total | RL-10 per section | RL-10 result | RL-4 total | RL-4 per section | RL-4 result | Reading |
| 1. Base: F1 to F5 and F8 (selected) | 34411 | 3441.1 | PASS | 20001 | 5000.25 | PASS | Both lineups inside their limits |
| 2. Base plus F6 windows | 38896 | 3889.6 | OVER | 22146 | 5536.5 | PASS | RL-4 could carry it; RL-10 cannot |
| 3. F6 windows in place of F3 cable-pad probes | 34227 | 3422.7 | PASS | 19560 | 4890 | PASS | The real trade between the two Should items: it fits on money, so evidence decides |
| 4. Base without F3 or F6 | 29742 | 2974.2 | PASS | 17415 | 4353.75 | PASS | Must items only |
| 5. Base plus F7 optical current sensors | 52111 | 5211.1 | OVER | 25901 | 6475.25 | OVER |   |
| 6. Second LK-P in each two-high feeder section | 34701 | 3470.1 | PASS | 20175 | 5043.75 | PASS | Needed if one link cannot carry two separate feeder trips as well as data |
| 7. One more ABR-X10 (spare light inputs) | 35051 | 3505.1 | OVER | 20641 | 5160.25 | PASS | RL-10 has no spare inputs and this does not fit |
| 8. ABR-X10 in every section, second base unit on RL-10 (R3 read to cover light sensors) | 41841 | 4184.1 | OVER | 21281 | 5320.25 | PASS | See PS-10 leads |
| 9. As 8, and F3 also removed | 37172 | 3717.2 | OVER | 18695 | 4673.75 | PASS | Even the Must items alone would not fit on that reading of R3 |
| 10. One PD-B in each RL-10 shipping group | 39211 | 3921.1 | OVER | 20001 | 5000.25 | PASS | Would take PD pickup leads off the shipping splits |

… (1 more rows in the original file)

**Sheet: RL-4 fit**

| RL-4: what is fitted where |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Catalog single-ended lineup, 2000 A bus. Same parts as RL-10. No field-bolted main-bus joints. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Totals by section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Ship. group |   |   |   |   | PS-10 | Loop (ends here) | Stab probes | Bus-joint probes | Cable-pad probes | FP-D total | PD-T | PD-H | Camera | IR window |
| S1 | 1 |   |   |   |   | 3 | 1 | 6 | 0 | 3 | 9 | 1 | 1 | 1 | 0 |
| S2 | 1 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| S3 | 1 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| S4 | 1 |   |   |   |   | 4 | 0 | 12 | 0 | 6 | 18 | 1 | 2 | 2 | 0 |
| TOTAL |   |   |   |   |   | 15 | 1 | 42 | 0 | 21 | 63 | 4 | 7 | 7 | 0 |
| Compartment by compartment |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | Ship. group | Compartment | Contents | Type | Field joints | PS-10 | Loop (ends here) | Stab probes | Bus-joint probes | Cable-pad probes | FP-D total | PD-T | PD-H | Camera | IR window |
| S1 | 1 | Upper front | Bus VT drawout | VT |   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S1 | 1 | Lower front | 52-M | Main |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S1 | 1 | Main bus | Bus | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S1 | 1 | Rear, full height | Incoming cables | Incoming |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S1 | 1 | Low-voltage | Electronics | LV |   | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S2 | 1 | Upper front | 52-F1 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 1 | 0 |
| S2 | 1 | Lower front | 52-F2 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S2 | 1 | Main bus | Bus | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S2 | 1 | Rear upper | Cables, 52-F1 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S2 | 1 | Rear lower | Cables, 52-F2 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S2 | 1 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S3 | 1 | Upper front | 52-F3 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 1 | 0 |
| S3 | 1 | Lower front | 52-F4 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S3 | 1 | Main bus | Bus | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S3 | 1 | Rear upper | Cables, 52-F3 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S3 | 1 | Rear lower | Cables, 52-F4 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S3 | 1 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S4 | 1 | Upper front | 52-F5 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 0 | 0 | 1 | 0 |
| S4 | 1 | Lower front | 52-F6 | Feeder |   | 1 | 0 | 6 | 0 | 0 | 6 | 1 | 0 | 1 | 0 |
| S4 | 1 | Main bus | Bus | Bus | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| S4 | 1 | Rear upper | Cables, 52-F5 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S4 | 1 | Rear lower | Cables, 52-F6 | Cable |   | 1 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 0 | 0 |
| S4 | 1 | Low-voltage | Electronics | LV |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Arc trips on RL-4, same logic as RL-10: incoming cables and the 52-M cell trip the upstream breaker (light only at the ABR-2, current check in the upstream relay); bus, feeder cells and VT cell trip 52-M on light AND main CT current; each feeder cable compartment trips its own feeder. There is no … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: PS-10 leads**

| Light-sensor leads and module positions, RL-10 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| The PS-10 has a fixed 10 m lead. This sheet shows that three modules reach all sensors, and that one central position would not. |   |   |   |   |   |   |   |   |   |   |
| Assumptions |   |   |   |   |   |   |   |   |   |   |
| Run between neighboring sections (m) |   |   |   | 1.5 | Lineup schedule: link runs rise 1.5 m per section |   |   |   |   |   |
| Drop from wireway to module (m) |   |   |   | 1.75 | Half of the fixed 3.5 m in the schedule (S5 2.0 m, S4 5.0 m) |   |   |   |   |   |
| Local run, upper front cell (m) |   |   |   | 1.5 | Assumed. Section is 95 in. high, 36 in. wide. Measure on the first unit |   |   |   |   |   |
| Local run, lower front cell (m) |   |   |   | 2.7 | Assumed |   |   |   |   |   |
| Local run, rear upper (m) |   |   |   | 3 | Assumed |   |   |   |   |   |
| Local run, rear lower or full height (m) |   |   |   | 4.2 | Assumed |   |   |   |   |   |
| Lead length supplied (m) |   |   |   | 10 | Pricing sheet |   |   |   |   |   |
| No. | Section | Compartment | Contents | Module in section | Sections apart | Crosses a split? | Lead needed (m) | Reach | Lead if all modules were in S5 (m) | Reach from S5 |
| 1 | 1 | Upper front | 52-A1 | 2 | 1 | No | 4.75 | OK | 9.25 | OK |
| 2 | 1 | Lower front | 52-A2 | 2 | 1 | No | 5.95 | OK | 10.45 | CHECK |
| 3 | 1 | Rear upper | Cables, 52-A1 | 2 | 1 | No | 6.25 | OK | 10.75 | CHECK |
| 4 | 1 | Rear lower | Cables, 52-A2 | 2 | 1 | No | 7.45 | OK | 11.95 | CHECK |
| 5 | 2 | Upper front | 52-A3 | 2 | 0 | No | 3.25 | OK | 7.75 | OK |
| 6 | 2 | Lower front | 52-A4 | 2 | 0 | No | 4.45 | OK | 8.95 | OK |
| 7 | 2 | Rear upper | Cables, 52-A3 | 2 | 0 | No | 4.75 | OK | 9.25 | OK |
| 8 | 2 | Rear lower | Cables, 52-A4 | 2 | 0 | No | 5.95 | OK | 10.45 | CHECK |
| 9 | 3 | Upper front | 52-A5 | 5 | 2 | Yes | 6.25 | OK | 6.25 | OK |
| 10 | 3 | Lower front | Bus A VT drawout | 2 | 1 | No | 5.95 | OK | 7.45 | OK |
| 11 | 3 | Rear upper | Cables, 52-A5 | 2 | 1 | No | 6.25 | OK | 7.75 | OK |
| 12 | 4 | Lower front | 52-MA | 5 | 1 | No | 5.95 | OK | 5.95 | OK |
| 13 | 4 | Rear, full height | Incoming cables from T1 | 5 | 1 | No | 7.45 | OK | 7.45 | OK |
| 14 | 5 | Lower front | 52-TIE | 5 | 0 | No | 4.45 | OK | 4.45 | OK |
| 15 | 5 | Rear, full height | Transition bus (electrically Bus B) | 5 | 0 | No | 5.95 | OK | 5.95 | OK |
| 16 | 6 | Upper front | Bus B VT drawout | 5 | 1 | No | 4.75 | OK | 4.75 | OK |
| 17 | 7 | Lower front | 52-MB | 5 | 2 | Yes | 7.45 | OK | 7.45 | OK |
| 18 | 7 | Rear, full height | Incoming cables from T2 | 5 | 2 | Yes | 8.95 | OK | 8.95 | OK |
| 19 | 8 | Upper front | 52-B1 | 5 | 3 | Yes | 7.75 | OK | 7.75 | OK |
| 20 | 8 | Lower front | 52-B2 | 5 | 3 | Yes | 8.95 | OK | 8.95 | OK |
| 21 | 8 | Rear upper | Cables, 52-B1 | 9 | 1 | No | 6.25 | OK | 9.25 | OK |
| 22 | 8 | Rear lower | Cables, 52-B2 | 9 | 1 | No | 7.45 | OK | 10.45 | CHECK |
| 23 | 9 | Upper front | 52-B3 | 9 | 0 | No | 3.25 | OK | 9.25 | OK |
| 24 | 9 | Lower front | 52-B4 | 9 | 0 | No | 4.45 | OK | 10.45 | CHECK |
| 25 | 9 | Rear upper | Cables, 52-B3 | 9 | 0 | No | 4.75 | OK | 10.75 | CHECK |
| 26 | 9 | Rear lower | Cables, 52-B4 | 9 | 0 | No | 5.95 | OK | 11.95 | CHECK |
| 27 | 10 | Upper front | 52-B5 | 9 | 1 | No | 4.75 | OK | 10.75 | CHECK |
| 28 | 10 | Lower front | 52-B6 future, fitted (R4) | 9 | 1 | No | 5.95 | OK | 11.95 | CHECK |
| 29 | 10 | Rear upper | Cables, 52-B5 | 9 | 1 | No | 6.25 | OK | 12.25 | CHECK |
| 30 | 10 | Rear lower | Cables, 52-B6 future, fitted (R4) | 9 | 1 | No | 7.45 | OK | 13.45 | CHECK |
|   |   |   | Longest / count |   |   | 5 cross | 8.95 |   | 13.45 | 12 too long |
|   |   |   | Module | Inputs used | of | Result |   |   |   |   |
|   |   |   | ABR-X10 in S2 | 10 | 10 | OK |   |   |   |   |
|   |   |   | ABR-X10 in S5 | 10 | 10 | OK |   |   |   |   |
|   |   |   | ABR-X10 in S9 | 10 | 10 | OK |   |   |   |   |
| Reading of rule R3. R3 says leads from single-point probes end in their own section. I have read that as the temperature probes, which sit at line potential and end at the thermometer in their own section. Light-sensor leads are plastic fiber at ground potential and here run to one of three … |   |   |   |   |   |   |   |   |   |   |

**Sheet: Temperature**

| Compartment temperatures at the top of the ambient range |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From HR-2291 (9 March 2023). Reading, less the test ambient, plus 40 °C, plus the ±1.1 °C test uncertainty. |   |   |   |   |   |   |   |   |   |
| Test ambient, Run 1 (2000 A bus) | 24.9 |   |   |   |   |   |   |   |   |
| Test ambient, Run 2 (3000 A bus) | 24.8 |   |   |   |   |   |   |   |   |
| Test uncertainty, °C | 1.1 |   |   |   |   |   |   |   |   |
| Part | Where (HR-2291 channel) | Ch. | Run 1 read (°C) | Run 2 read (°C) | Run 1 at 40 °C | Run 2 at 40 °C | With uncertainty | Part limit (°C) | Result at 3000 A |
| LP-P loop | Main-bus compartment, top, along loop path | 14 | 46.1 | 59.3 | 61.2 | 74.5 | 75.6 | 70 | FAIL by 4.5 °C |
| LP-S loop (selected) | Main-bus compartment, top, along loop path | 14 | 46.1 | 59.3 | 61.2 | 74.5 | 75.6 | 125 | PASS, 49.4 °C in hand |
| LP-P loop, feeder section | Main-bus compartment, top, along loop path | 27 | 42.3 | 51.6 | 57.4 | 66.8 | 67.9 | 70 | PASS, 2.1 °C in hand |
| PS-10 (selected) | Main breaker cell, PS-10 position | 7 | 38.8 | 46.2 | 53.9 | 61.4 | 62.5 | 85 | PASS, 22.5 °C in hand |
| CV-W / CV-IR camera | Main breaker cell, camera position | 8 | 37.9 | 45.1 | 53 | 60.3 | 61.4 | 70 | PASS, 8.6 °C in hand |
| ABR-2, ABR-X10 (selected) | Low-voltage compartment, main section | 19 | 34.2 | 37.9 | 49.3 | 53.1 | 54.2 | 60 | PASS, 5.8 °C in hand |
| FL thermometer (selected) | Low-voltage compartment, main section | 19 | 34.2 | 37.9 | 49.3 | 53.1 | 54.2 | 65 | PASS, 10.8 °C in hand |
| FI grating interrogator | Low-voltage compartment, main section | 19 | 34.2 | 37.9 | 49.3 | 53.1 | 54.2 | 55 | PASS, 0.8 °C in hand |
| PD-B unit (selected) | Low-voltage compartment, main section | 19 | 34.2 | 37.9 | 49.3 | 53.1 | 54.2 | 60 | PASS, 5.8 °C in hand |
| PD-T sensor if put in bus compartment | Main-bus compartment, mid height | 13 | 43 | 53.9 | 58.1 | 69.1 | 70.2 | 70 | FAIL once uncertainty is added |
| PD-T sensor in breaker cell (selected) | Main breaker cell, air | 7 | 38.8 | 46.2 | 53.9 | 61.4 | 62.5 | 70 | PASS, 7.5 °C in hand |
| PD-H sensor (selected) | Incoming cable compartment, air, top | 18 | 36.9 | 44.1 | 52 | 59.3 | 60.4 | 70 | PASS, 9.6 °C in hand |
| LumaCoil fiber | Main-bus compartment, top | 14 | 46.1 | 59.3 | 61.2 | 74.5 | 75.6 | 75 | FAIL once uncertainty is added |
| LK-P plastic fiber (selected) | Interpanel wireway | 33 | 33.9 | 35.2 | 49 | 50.4 | 51.5 | 85 | PASS, 33.5 °C in hand |
| LP-P would pass on the 2000 A bus of RL-4 (Run 1 column). The PRD calls for one set of part families for both lineups and prices RL-4 on the same parts as RL-10, so LP-S goes in both. The low-voltage compartment readings are for Generation 3; the heat of the new electronics is not in them. |   |   |   |   |   |   |   |   |   |
| Cold end: lowest ambient -30 °C, gear dead or lightly loaded |   |   |   |   |   |   |   |   |   |
| Part | Where |   | Lowest rated (°C) | Lowest ambient (°C) | Shortfall (°C) | Result |   |   | Comment |
| FL thermometer (selected) | Low-voltage compartment |   | -20 | -30 | 10 | CHECK: heat |   |   | Needs a heated low-voltage compartment |
| ABR-2, ABR-X10 (selected) | Low-voltage compartment |   | -25 | -30 | 5 | CHECK: heat |   |   | Same |
| PD-B, PD-T, PD-H (selected) | Low-voltage compartment and cells |   | -25 | -30 | 5 | CHECK: heat |   |   | PD-B same. PD-T and PD-H are outside the heated space: see Open points |
| CV-W (selected) | Breaker cell |   | -30 | -30 | 0 | OK |   |   |   |
| PS-10 (selected) | All cells |   | -40 | -30 | 0 | OK |   |   |   |
| LP-S (selected) | Bus |   | -40 | -30 | 0 | OK |   |   |   |
| FP-D probe (selected) | Line potential |   | -40 | -30 | 0 | OK |   |   |   |
| FI grating interrogator | Low-voltage compartment |   | 0 | -30 | 30 | CHECK: heat |   |   | A further point against gratings |
| SW-T tag | Line potential |   | -25 | -30 | 5 | CHECK: heat |   |   |   |

**Sheet: Gratings vs FL**

| Temperature: how many gratings fit on a channel, and scan time |   |   |   |
|---|---|---|---|
| The catalog says up to 40 sensors on a channel. F2 says any one point may run hot while the others stay at ambient, so each sensor needs its own clear band. |   |   |   |
| Grating channel | Value | Unit | Source |
| Band available | 40 | nm | Supplier data sheet 4: 1528 to 1568 nm |
| Sensitivity | 10.2 | pm/°C | Supplier data sheet 4 |
| Shift from lowest to highest reading | 2.142 | nm | PRD F2 range |
| As-made wavelength tolerance, ± | 0.3 | nm | Supplier data sheet 4 |
| Smallest separation of peaks | 0.3 | nm | Supplier data sheet 4 |
| Space needed by each sensor | 3.042 | nm | Shift + both tolerances + separation |
| Sensors that fit on a channel | 13 |   | Rounded down. No separation needed after the last |
| Catalog figure | 40 |   | Supplier data sheet 4 |
| Cost at the true count | RL-10 | RL-4 | Basis |
| Temperature points, F2 + F3 | 129 | 63 | Fit sheets |
| Channels needed at the true count | 10 | 5 | Best case: every channel full |
| Interrogator cost | 21000 | 13600 | Smallest FI model with enough channels |
| Channels at the catalog count | 4 | 2 |   |
| Interrogator cost at the catalog count | 7900 | 7900 |   |
| Sensor cost, GS-1 | 4902 | 2394 |   |
| FL thermometers + FP-D (selected) | 16879 | 8043 | Cost options, part C |
| Gratings at the true count | 25902 | 15994 |   |
| Gratings at the catalog count | 12802 | 10294 | Not valid for F2. Shown because a quote will look like this |
| Gratings dearer than FL by | 9023 | 7951 |   |
| FL thermometer scan time | FL-6 | FL-12 | FL-18 |
| Time per channel, s (supplier data sheet 3) | 1 | 1 | 1 |
| Channels | 6 | 12 | 18 |
| Standard scan, one at a time, s | 6 | 12 | 18 |
| Result | PASS | FAIL | FAIL |
| Fast scan, three at a time, s | 2 | 4 | 6 |
| Result | PASS | PASS | PASS |
| Fast scan is a menu setting on every model and does not change accuracy. It must be set on every FL-12 and FL-18. As shipped they do not meet F2. |   |   |   |

**Sheet: Camera light**

| Does the camera light trip or blind the arc sensor? |   |   |   |   |   |
|---|---|---|---|---|---|
| The light sensor sits on the camera axis and neither can move (E-4410 sheets 3 and 4, note 2). The illuminator stays on 60 to 90 s; after 2 s of light without current the arc relay blocks that input. |   |   |   |   |   |
|   | CV-W, feeder cell | CV-W, main or tie cell | CV-IR, feeder cell | CV-IR, main or tie cell | Source |
| Distance, camera to PS-10, m | 0.34 | 0.29 | 0.34 | 0.29 | E-4410 sheets 3 and 4 |
| Output on axis (cd, or W/sr) | 400 | 400 | 3.2 | 3.2 | Supplier data sheet 9 |
| Direct light at the sensor (lx, or W/m²) | 3460.21 | 4756.24 | 27.6817 | 38.0499 | Output / distance squared |
| Beam, full angle, degrees | 60 | 60 | 60 | 60 | Supplier data sheet 9 |
| Light reflected round the cell (lx, or W/m²) | 360.01 | 360.01 | 2.8801 | 2.8801 | Estimate, white cell taken as an integrating box. Even beam at the on-axis value |
| Total at the sensor | 3820.22 | 5116.25 | 30.5617 | 40.93 |   |
| Pickup (lx white, or W/m² at 850 nm) | 10000 | 10000 | 20 | 20 | Supplier data sheet 1, PS-10 |
| Share of pickup, direct light only | 0.346 | 0.4756 | 1.3841 | 1.9025 |   |
| Share of pickup, with reflections | 0.382 | 0.5116 | 1.5281 | 2.0465 |   |
| Result | PASS: sensor stays ready | PASS: sensor stays ready | FAIL: sees light | FAIL: sees light |   |
| Assumptions and cross-check |   |   |   |   |   |
| Wall reflectance | 0.85 |   |   |   | Assumed for white powder coat |
| Inside surface of cell, m² | 5.3 |   |   |   | Assumed, 0.91 x 1.0 x 0.9 m |
| White LED, lm per W of light | 320 |   |   |   | Typical for 4000 K |
| CV-W at main cell in W/m² | 15.9883 |   |   |   | Cross-check in energy units |
| Lowest pickup in the white LED band (650 nm), W/m² | 25.5 |   |   |   | Supplier data sheet 1 |
| Cross-check | PASS |   |   |   |   |
| Brightest illuminator allowed at the main cell, cd, direct light | 841 |   |   |   | For any later camera change |
| CV-IR fails at 850 nm because the silicon sensor is more sensitive there. In the light-only zones (52-MA and 52-MB cells) its light passes to the 69 kV relay as an arc signal, held back only by the 50P. In the other cells it marks the sensor faulted after 2 s and blocks it for the rest of the … |   |   |   |   |   |

… (5 more sheets in the original file: Links, Field events, Open points, Inputs, Prices)
