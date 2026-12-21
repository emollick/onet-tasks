# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Stone\_Mountain\_Manor\_calculations.xlsx

[Open the file](output/Stone_Mountain_Manor_calculations.xlsx) · Excel workbook, 2.2 MB

**Sheet: Summary**

| Stone Mountain Manor: review of Sevenmile proposal 26-118 |   |   |   |
|---|---|---|---|
| Results. Every number on this sheet is a link to the sheet named beside it. |   |   |   |
| Verdicts |   |   |   |
| Measure | Verdict |   | Reason |
| ECM-1 Windows, A and B wings | Works as proposed |   | Finish before the heat pumps take over. Survey for asbestos and lead first. |
| ECM-2 Attic insulation | C wing only |   | In A and B it would freeze the wet sprinkler pipe (Attic). |
| ECM-3 Energy recovery | Works with changes |   | Eight of eleven fans. 48% recovery, not 70% (ERV). |
| ECM-4 Heat pump plant | Won't work as drawn; works with changes |   | Four modules, ten rooms of new baseboard, boilers stay (Plant, L3, L4, Electrical). |
| ECM-5 Hot water | Won't work as proposed; preheat only |   | Keep the oil water heaters at 145°F (Hot water). |
| Revised heat pump plant |   |   |   |
| Result | Value | Unit | Sheet |
| Modules | 4 |   | Inputs, Options |
| Glycol leaving the modules | 130 | °F | Inputs |
| Building supply water | 125 | °F | Inputs |
| Coldest outdoor temperature the heat pumps can carry the building | 20 | °F | Plant (exact crossing just below) |
| Exact crossing | 19.5808 | °F | Plant |
| Load at changeover | 550.706 | MBH | Plant |
| Capacity at changeover | 558.72 | MBH | Plant |
| Hours below changeover last year | 528.75 | h | Plant |
| Heat pump share of the heating load | 0.8284 |   | Hours |
| Rooms to refit with HL-75X | 10 |   | Rooms, L3, L4 |
| Rooms short at changeover without that work | 10 |   | L3 |
| Rooms short at changeover with it | 0 |   | L4 |
| As drawn |   |   |   |
| Six modules at 5°F, proposal | 1368 | MBH | Uses the 47°F rating |
| Six modules at 5°F, maker's table with factors | 705.733 | MBH | Sevenmile vs review |
| Most heat HX-1 can pass | 655 | MBH | M-1 |
| Rooms that cannot hold 74°F at 5°F | 66 | of 90 | L2 |
| A and B attic temperature at 5°F with R-49 | 21.3156 | °F | Attic |
| Load on a 150 kW generator with the boilers gone | 222.2 | kW | Electrical |
| Transformer PT-3317, 300 kVA |   |   |   |
| Revised plant, November to March (limit 125%) | 1.214 |   | Electrical |
| April and October, three modules (limit 110%) | 1.0008 |   | Electrical |
| May to September, two modules (limit 105%) | 0.9643 |   | Electrical |
| As proposed, six modules, winter | 1.4384 |   | Electrical. Over the limit. |
| Sheet guide |   |   |   |
| Inputs, Catalog | Typed values and makers' tables |   |   |
| Rooms | 26-118 room loads joined to the baseboard survey, with the upgrade list |   |   |
| L1 to L7 | Room-by-room loop calculation, one case per sheet. Red = room is short. Green = upgraded. |   |   |
| Plant, Hours, Interactions, Options | Load against capacity; each measure taken out in turn; module count and water temperature |   |   |
| Attic, ERV, Air coils, Electrical, Hot water, Boiler mode, Layout | One sheet per subject |   |   |
| Sevenmile vs review, Checks, Assumptions | Differences from the proposal, model checks, open items |   |   |
| Meter | 35,040 interval readings. Last sheet because of its size. |   |   |

**Sheet: Sevenmile vs review**

| Where this review departs from proposal 26-118 |   |   |   |   |
|---|---|---|---|---|
| For Emeka Barnes. Proposal value, value used here, and why. |   |   |   |   |
| Item | Where in the proposal | Proposal | Review | Why |
| Room temperature, °F | Basis sheet | 70 | 74 | Harold holds 74 in all three wings, day and night. |
| Block load today at 5°F, MBH | Block load, C13 | 1014.4 | 1037.55 | Rooms raised to 74°F. Your component loads are otherwise kept. |
| Baseboard, ft | Proposal p. 2: 1,293 ft | 1293 | 1126 | 1,293 ft is sheet metal enclosure. Finned element measured with covers off is shorter. |
| Average water for baseboard, °F | Proposal p. 2: 130 | 130 | 116.217 | 130 is the glycol. Building water leaves HX-1 at 125, cools room by room down each series loop, and is derated 4°F for a 74°F room. |
| Rooms with enough baseboard | Proposal p. 2: no room work | 90 of 90 | 80 of 90 | A wing-wide total hides ten rooms. Nine are corner rooms at the end of their loop with fin missing. At 20°F. |
| Capacity per module, MBH | Proposal p. 2: 228 (47°F outdoors) | 228 | 139.68 | Table value at 20°F with defrost 0.90 and 35% glycol 0.97. |
| Six modules at 5°F, MBH | Proposal p. 2: 1,368 | 1368 | 705.733 | Below 10°F the modules make 120°F, not 130°F. |
| Heat that can cross HX-1, MBH | M-1 schedule | 1368 | 655 | M-1 sends six modules through one 655 MBH exchanger. |
| Coldest °F at 130°F glycol | M-1 note 4: fixed 125°F supply | not stated | 10 | Corvane operating limits. |
| Energy recovery | Block load, D10 | 0.7 | 0.4848 | Kitchen hood, dish machine and dryers cannot go through a plate unit. 3,200 cfm is left, not 5,400. |
| AHU-1 at 125°F water | Not checked | - | 32°F | Coldest outdoor temperature the one-row coil can handle at 125°F without energy recovery. |
| Highest demand | Proposal p. 2: 196 kW | 196 | 207.2 kVA | Transformers and breakers are rated in kVA and amps. Meter record has kVAR. |
| Load per module | Proposal p. 2: 27.6 kW | 27.6 | 34.3 kVA | 95.2 running amps at 208 V. |
| Six modules on the service | Proposal p. 2: 84% | 0.84 | 1.118 | NEC 220.87 basis. |
| A and B attics, °F at 5°F outdoors | Not checked | - | 21.3156 | Wet sprinkler main and branches in both attics. |
| Hot water load on the plant, MBH | Not in the block load | 0 | 70.4579 | ECM-5 as proposed. |
| BT-1 diameter against the door, in. | M-1: 42 in. tank | 42 in. tank | 42 in. door | M-1 shows a 3 ft-6 in. door. Nothing left for insulation, skid or frame. |
| Heat in a power outage | Generator changes not included | none | boilers | Boilers are what ATS-2 feeds. |
| Block load after ECM-1, 2 and 3 as proposed, MBH | Block load, D13 | 576.5 | 676.684 | 74°F rooms, 48% recovery. If frost bypass stops recovery at 5°F it is 872 (Interactions, col. F). Either way, more than HX-1 can pass. |

**Sheet: Checks**

| Does the model match the building? |   |   |   |
|---|---|---|---|
| Two things Harold saw on February 26 that were not used to build the model. |   |   |   |
| February 26, 4°F outdoors, 190°F on the mains | Model | Observed | Note |
| Room 201, °F | 71.6556 | 72 | Harold, answer 2 |
| Rooms that cannot hold 74 | 1 | 201 | Harold: most rooms had dampers half shut |
| Heat leaving the boiler, MBH | 1053.01 | 1042.5 | One boiler, 1,390 MBH gross, firing 45 minutes of every hour |
| Model / observed | 1.0101 |   |   |
| Arithmetic checks |   |   |   |
| Room total existing matches Sevenmile (376,340) | ok |   |   |
| Room total proposed matches Sevenmile (220,180) | ok |   |   |
| Ninety rooms, each once | ok |   |   |
| Survey enclosure length equals the baseboard length Sevenmile used, every room | ok |   |   |
| 35,040 meter intervals, no gap | ok |   |   |
| Every room holds temperature in the revised design | ok |   |   |
| Changeover is at or above the lowest temperature the plant carries | ok |   |   |
| Room upgrades within the 12 Harold can free before October 2027 | ok |   |   |
| Transformer within limits in all seasons | ok |   |   |

**Sheet: Assumptions**

| Assumptions and open items |   |   |
|---|---|---|
| No. | Assumption or open item | What would change it |
| 1 | Sevenmile component loads (areas, U-values, infiltration, 38% infiltration cut) are used as given. They reproduce the February 26 boiler run within about 1%. | A survey of infiltration or wall insulation that disagrees |
| 2 | No credit is taken for people, lights, sun or pipe losses. | Would lower the changeover temperature slightly |
| 3 | Margin at 20°F is thin, about 8 MBH. Set the changeover at 20°F and add a second trigger: start a boiler if building supply stays 3°F under setpoint for 15 minutes. | Commissioning readings |
| 4 | Loop flows as measured November 18 with all zone valves open. They run 2.6 to 3.2 gpm, under 4, so the 1.06 flow factor is not used. | Rebalancing (field notes say little is left to gain) |
| 5 | HL-75X is figured at the present finned length. Rooms where closets or sleeves took fin out can gain more; see Rooms column X. | Sevenmile room measurements |
| 6 | Nurse stations, lounges and similar are held at 74°F like resident rooms. | Harold |
| 7 | AHU and cabinet heater coil effectiveness is constant at constant flow. | Coil submittals |
| 8 | Motor amps for the recovery unit, P-3 and the preheat pump are NEC table values, not nameplate. | Nameplate data. About 11 kVA of room is left in winter, 30 in April and October, 26 in summer. |
| 9 | Cold water at 50°F and 15% peak hour for domestic hot water are assumed. | A hot water meter |
| 10 | C roof framing has not been checked for the 3,480 lb recovery unit plus duct. | Structural engineer, before ordering |
| 11 | Asbestos and lead paint have not been surveyed. 1974 building; abatement is excluded from the proposal. | Survey before window removal |
| 12 | Sound: maker gives 61 dBA at 30 ft per module, about 67 dBA for four together. Distance from the slab to bedroom windows is not in the folder. | Site plan |
| 13 | 35% propylene glycol turns to slush a little above 0°F and is burst-protected well below that. Keep P-3 circulating when the modules are locked out. | Glycol supplier table. 45% would cost 2% capacity (factor 0.95) and move the changeover to about 21°F. |
| 14 | Temperatures in the meter file are from Belleville substation, not Allensville. | Local weather record |
| 15 | Any new duct smoke detector or fire damper the recovery unit might need would touch the closed fire alarm job. Keep new duct on the roof and get the answer in writing before ordering. | Sevenmile, with the fire alarm vendor |
| 16 | An A/B roof-line insulation design (warm attic, vents closed) could be studied later. It is not part of this version and has not been evaluated. | A separate design |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue on cream = typed value. Change it here and every sheet follows. Everything else in the workbook is a formula unless it is source data. |   |   |   |
| Item | Value | Unit | Source or reason |
| Building |   |   |   |
| Resident room temperature held | 74 | °F | Harold Pruitt email 12/3/2026, answer 1. Sevenmile used 70°F. |
| Outdoor design temperature | 5 | °F | Sevenmile file 26-118 rev 1, Basis. Coldest reading in the meter file is 3.6°F, so 5°F is kept. |
| Core areas and AHU-1 leaving air | 72 | °F | Sevenmile Air systems sheet |
| Vestibules | 60 | °F | Sevenmile Air systems sheet |
| Heat pump plant, revised design |   |   |   |
| AWX-20 modules | 4 |   | Reviewer. See Electrical sheet for why not five or six. |
| Glycol leaving the modules | 130 | °F | M-1. Must be one of the table values 110, 120, 130, 140. |
| Heat exchanger approach | 5 | °F | M-1: glycol 130 in, building water 125 out |
| Outdoor temperature where heat pumps stop and boilers start | 20 | °F | Reviewer. Set to the Plant sheet result, rounded up to a whole degree. |
| Glycol factor, 35% propylene | 0.97 |   | Corvane ED-AWX-07 p. 2 |
| Glycol pump flow | 140 | gpm | M-1 schedule |
| HX-1 rating | 655 | MBH | M-1 schedule |
| Ventilation, ECM-3 |   |   |   |
| AHU-1 outdoor air | 5400 | cfm | Sevenmile. Field measured 5,380. |
| Exhaust that can go through the energy recovery unit | 3200 | cfm | ERV sheet: EF-1 to EF-8 |
| Supply-side recovery at that ratio | 0.4848 |   | ERV sheet, Airmere table interpolated |
| Exhaust air entering the unit | 74 | °F | Room temperature; same value Sevenmile used |
| Outdoor temperature where frost bypass starts | 10 | °F | Airmere submittal 54-E. No recovery figures are given below this, so none is credited. |
| Other hot water loads |   |   |   |
| Core envelope load at design | 101 | MBH | Sevenmile Air systems, AHU-2 remarks, at 72/5 |
| AHU-2 outdoor air | 1400 | cfm | Sevenmile Air systems |
| AHU-2 supply air | 7000 | cfm | Sevenmile Air systems |
| Cabinet heaters, five, load at design | 45 | MBH | Sevenmile Air systems, 9 MBH each at 60/5 |
| Electrical |   |   |   |
| Running amps per module at 208 V, all motors | 95.2 | A | Corvane ED-AWX-07 p. 2 |
| Energy recovery unit fans, 7.5 hp + 5 hp | 40.9 | A | 24.2 + 16.7 A, NEC Table 430.250, 208 V. The submittal gives hp only. Not in the folder; replace with nameplate amps. |
| Glycol pump P-3, 3 hp, one of two running | 10.6 | A | NEC Table 430.250, 208 V. Not in the folder. |
| Hot water preheat pump, 3/4 hp allowance | 3.5 | A | Reviewer allowance; NEC Table 430.250, 208 V |
| Transformer PT-3317 nameplate | 300 | kVA | KVREC service record 2218-04 |
| Loading limit, November to March | 1.25 |   | KVREC EP-12 |
| Loading limit, April and October | 1.1 |   | KVREC EP-12 |
| Loading limit, May to September | 1.05 |   | KVREC EP-12 |
| Member main breaker, 100% rated | 1200 | A | KVREC service record; field notes |
| Standby generator | 150 | kW | KVREC service record; field notes |
| Building load on the generator, Nov 18, one boiler firing | 92 | kW | Field notes |
| Domestic hot water |   |   |   |
| Hot water use | 2900 | gal/day | Sevenmile proposal, ECM-5 |
| Cold water entering | 50 | °F | Assumed. Not measured. |
| Preheat leaving temperature | 105 | °F | Reviewer. Reachable from 130°F glycol. |
| Storage temperature to keep | 145 | °F | Field notes: tank thermostats as found |
| Share of daily use in the peak hour | 0.15 |   | Assumed. Not measured. |
| Building supply water temperature (glycol less approach) | 125 | °F | Formula |

**Sheet: Catalog**

| Manufacturers' data used |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Typed from the equipment data sent with the proposal. No extrapolation. |   |   |   |   |   |   |   |   |   |
| HL-75 / HL-75X baseboard, Btu/h per ft of finned element (Harth-Line C-31 p. 6) |   |   |   |   |   |   |   |   |   |
| Average water °F | HL-75 | HL-75X |   |   |   |   |   |   |   |
| 100 | 130 | 230 |   | Ratings are at 1 gpm. Multiply by 1.06 only at 4 gpm and above. |   |   |   |   |   |
| 110 | 180 | 325 |   | Ratings are for a 70°F room. Take 1°F off average water temperature per degree the room is above 70°F. |   |   |   |   |   |
| 120 | 235 | 425 |   | Finned element length is not enclosure length. |   |   |   |   |   |
| 130 | 295 | 530 |   |   |   |   |   |   |   |
| 140 | 360 | 640 |   |   |   |   |   |   |   |
| 150 | 425 | 755 |   |   |   |   |   |   |   |
| 160 | 495 | 875 |   |   |   |   |   |   |   |
| 170 | 565 | 1000 |   |   |   |   |   |   |   |
| 180 | 640 | 1130 |   |   |   |   |   |   |   |
| 190 | 715 | 1265 |   |   |   |   |   |   |   |
| AWX-20 capacity per module, MBH, before factors |   |   |   |   | AWX-20 power input per module, kW (ED-AWX-07 p. 1) |   |   |   |   |
| Outdoor °F | 110 | 120 | 130 | 140 | Outdoor °F | 110 | 120 | 130 | 140 |
| 0 | 123 | 117 | not rated | not rated | 0 | 19.1 | 21.4 | not rated | not rated |
| 5 | 135 | 129 | not rated | not rated | 5 | 19.4 | 21.7 | not rated | not rated |
| 10 | 147 | 141 | 135 | not rated | 10 | 19.6 | 22 | 25.1 | not rated |
| 15 | 160 | 154 | 148 | not rated | 15 | 19.9 | 22.3 | 25.5 | not rated |
| 20 | 172 | 166 | 160 | not rated | 20 | 20.1 | 22.6 | 25.8 | not rated |
| 25 | 184 | 178 | 172 | not rated | 25 | 20.4 | 22.9 | 26.1 | not rated |
| 30 | 196 | 190 | 184 | 175 | 30 | 20.6 | 23.2 | 26.4 | 29.8 |
| 35 | 208 | 202 | 196 | 187 | 35 | 20.9 | 23.5 | 26.7 | 30.2 |
| 47 | 240 | 234 | 228 | 220 | 47 | 21.6 | 24.4 | 27.6 | 31.2 |
| Lowest outdoor temperature by leaving water setpoint |   |   |   |   |   |   |   |   |   |
| Setpoint °F | Lowest outdoor °F |   |   |   |   |   |   |   |   |
| 110 | -5 |   | Below the limit the controller lowers the water setpoint. It does not stop the module. |   |   |   |   |   |   |
| 120 | -5 |   |   |   |   |   |   |   |   |
| 130 | 10 |   |   |   |   |   |   |   |   |
| 140 | 30 |   |   |   |   |   |   |   |   |
| Defrost factor by outdoor temperature |   |   |   |   |   |   |   |   |   |
| From °F | Factor |   |   |   |   |   |   |   |   |
| -40 | 0.94 |   |   |   |   |   |   |   |   |
| 15 | 0.9 |   |   |   |   |   |   |   |   |
| 40 | 1 |   |   |   |   |   |   |   |   |

**Sheet: Rooms**

| Rooms: Sevenmile load components and field baseboard survey, joined |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loads are Btu/h at 70°F indoors / 5°F outdoors, as in 26-118 rev 1. Rows follow the pipe: loop, then order from the supply end. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Order | Room | Use | Wing | Floor | Enclosure ft | Finned ft | Outside walls | Walls | Windows existing | Windows ECM-1 | Infiltr. existing | Infiltr. ECM-1 | Ceiling existing | Ceiling R-49 |
| A-1 | 1 | 106 | Resident room | A | 1 | 12 | 10 | 1 | 590 | 1830 | 660 | 960 | 590 | 0 | 0 |
| A-1 | 2 | 105 | Resident room | A | 1 | 12 | 9.25 | 1 | 590 | 1620 | 580 | 860 | 530 | 0 | 0 |
| A-1 | 3 | 104 | Nurse station | A | 1 | 11 | 8.75 | 1 | 590 | 1620 | 580 | 920 | 570 | 0 | 0 |
| A-1 | 4 | 103 | Resident room | A | 1 | 12 | 10.5 | 1 | 620 | 1620 | 580 | 970 | 600 | 0 | 0 |
| A-1 | 5 | 102 | Resident room | A | 1 | 12 | 10 | 1 | 590 | 1620 | 580 | 930 | 580 | 0 | 0 |
| A-1 | 6 | 101 | Resident room | A | 1 | 20 | 18 | 2 | 1210 | 2230 | 800 | 1280 | 790 | 0 | 0 |
| A-2 | 1 | 107 | Resident room | A | 1 | 11 | 9 | 1 | 570 | 1830 | 660 | 890 | 550 | 0 | 0 |
| A-2 | 2 | 108 | Resident room | A | 1 | 12 | 9.75 | 1 | 590 | 1620 | 580 | 930 | 580 | 0 | 0 |
| A-2 | 3 | 109 | Resident room | A | 1 | 12 | 9.75 | 1 | 570 | 1830 | 660 | 900 | 560 | 0 | 0 |
| A-2 | 4 | 110 | Resident room | A | 1 | 12 | 9.75 | 1 | 590 | 1620 | 580 | 960 | 600 | 0 | 0 |
| A-2 | 5 | 111 | Resident room | A | 1 | 13 | 11.5 | 1 | 590 | 1620 | 580 | 930 | 580 | 0 | 0 |
| A-2 | 6 | 112 | Resident room | A | 1 | 21 | 19.25 | 2 | 1190 | 2430 | 870 | 1290 | 800 | 0 | 0 |
| A-3 | 1 | 113 | Resident room | A | 1 | 11 | 8.75 | 1 | 620 | 1620 | 580 | 860 | 530 | 0 | 0 |
| A-3 | 2 | 114 | Resident room | A | 1 | 10 | 8.75 | 1 | 620 | 1620 | 580 | 930 | 580 | 0 | 0 |
| A-3 | 3 | 115 | Resident room | A | 1 | 12 | 11 | 1 | 590 | 1830 | 660 | 890 | 550 | 0 | 0 |
| A-3 | 4 | 116 | Clean utility | A | 1 | 12 | 10.75 | 1 | 570 | 1830 | 660 | 950 | 590 | 0 | 0 |
| A-3 | 5 | 117 | Resident room | A | 1 | 12 | 9.75 | 1 | 620 | 1620 | 580 | 930 | 580 | 0 | 0 |
| A-3 | 6 | 118 | Resident room | A | 1 | 15 | 11.5 | 2 | 1190 | 2430 | 870 | 1400 | 870 | 0 | 0 |
| A-4 | 1 | 206 | Resident room | A | 2 | 15 | 13.25 | 1 | 590 | 1830 | 660 | 870 | 540 | 1310 | 330 |
| A-4 | 2 | 205 | Resident room | A | 2 | 13 | 10 | 1 | 590 | 1830 | 660 | 940 | 580 | 1270 | 320 |
| A-4 | 3 | 204 | Nurse station | A | 2 | 16 | 15.25 | 1 | 590 | 1620 | 580 | 880 | 550 | 1390 | 350 |
| A-4 | 4 | 203 | Resident room | A | 2 | 16 | 14.5 | 1 | 590 | 1620 | 580 | 920 | 570 | 1390 | 350 |
| A-4 | 5 | 202 | Resident room | A | 2 | 16 | 15.25 | 1 | 620 | 1620 | 580 | 860 | 540 | 1390 | 350 |
| A-4 | 6 | 201 | Resident room | A | 2 | 14 | 11.5 | 2 | 1190 | 2430 | 870 | 1310 | 810 | 1390 | 350 |
| A-5 | 1 | 207 | Resident room | A | 2 | 15 | 13.5 | 1 | 620 | 1620 | 580 | 980 | 610 | 1310 | 330 |
| A-5 | 2 | 208 | Resident room | A | 2 | 15 | 13.25 | 1 | 570 | 1830 | 660 | 950 | 590 | 1390 | 350 |
| A-5 | 3 | 209 | Resident room | A | 2 | 15 | 13.75 | 1 | 590 | 1620 | 580 | 960 | 600 | 1310 | 330 |
| A-5 | 4 | 210 | Resident room | A | 2 | 16 | 15.25 | 1 | 590 | 1620 | 580 | 920 | 570 | 1390 | 350 |
| A-5 | 5 | 211 | Resident room | A | 2 | 16 | 15.25 | 1 | 570 | 1830 | 660 | 860 | 530 | 1310 | 330 |
| A-5 | 6 | 212 | Resident room | A | 2 | 16 | 13 | 2 | 1210 | 2230 | 800 | 1420 | 880 | 1270 | 320 |
| A-6 | 1 | 213 | Resident room | A | 2 | 14 | 12.75 | 1 | 620 | 1620 | 580 | 880 | 540 | 1310 | 330 |
| A-6 | 2 | 214 | Resident room | A | 2 | 16 | 13.5 | 1 | 570 | 1830 | 660 | 960 | 600 | 1310 | 330 |
| A-6 | 3 | 215 | Resident room | A | 2 | 15 | 14.25 | 1 | 570 | 1830 | 660 | 890 | 550 | 1390 | 350 |
| A-6 | 4 | 216 | Med room | A | 2 | 16 | 15.25 | 1 | 590 | 1620 | 580 | 890 | 550 | 1350 | 340 |
| A-6 | 5 | 217 | Resident room | A | 2 | 16 | 15.25 | 1 | 590 | 1620 | 580 | 970 | 600 | 1310 | 330 |
| A-6 | 6 | 218 | Resident room | A | 2 | 17 | 14.5 | 2 | 1160 | 2430 | 870 | 1420 | 880 | 1310 | 330 |
| B-1 | 1 | 125 | Resident room | B | 1 | 12 | 9.75 | 1 | 620 | 1620 | 580 | 950 | 590 | 0 | 0 |
| B-1 | 2 | 124 | Resident room | B | 1 | 10 | 9 | 1 | 570 | 1830 | 660 | 890 | 550 | 0 | 0 |
| B-1 | 3 | 123 | Resident room | B | 1 | 12 | 9.25 | 1 | 620 | 1620 | 580 | 960 | 590 | 0 | 0 |
| B-1 | 4 | 122 | Resident room | B | 1 | 14 | 11.75 | 1 | 570 | 1830 | 660 | 970 | 600 | 0 | 0 |
| B-1 | 5 | 121 | Resident room | B | 1 | 20 | 18 | 2 | 1210 | 2230 | 800 | 1390 | 860 | 0 | 0 |
| B-2 | 1 | 126 | Resident room | B | 1 | 10 | 9 | 1 | 620 | 1620 | 580 | 850 | 530 | 0 | 0 |
| B-2 | 2 | 127 | Resident room | B | 1 | 11 | 9 | 1 | 570 | 1830 | 660 | 840 | 520 | 0 | 0 |
| B-2 | 3 | 128 | Lounge | B | 1 | 11 | 9.25 | 1 | 620 | 1620 | 580 | 850 | 520 | 0 | 0 |
| B-2 | 4 | 129 | Resident room | B | 1 | 12 | 10.75 | 1 | 590 | 1620 | 580 | 950 | 590 | 0 | 0 |
| B-2 | 5 | 130 | Resident room | B | 1 | 19 | 18 | 2 | 1160 | 2430 | 870 | 1350 | 830 | 0 | 0 |
| B-3 | 1 | 131 | Resident room | B | 1 | 11 | 9.75 | 1 | 570 | 1830 | 660 | 940 | 580 | 0 | 0 |
| B-3 | 2 | 132 | Resident room | B | 1 | 10 | 8.75 | 1 | 590 | 1830 | 660 | 900 | 560 | 0 | 0 |
| B-3 | 3 | 133 | Resident room | B | 1 | 13 | 10.5 | 1 | 590 | 1620 | 580 | 920 | 570 | 0 | 0 |
| B-3 | 4 | 134 | Resident room | B | 1 | 12 | 10.25 | 1 | 590 | 1620 | 580 | 880 | 550 | 0 | 0 |
| B-3 | 5 | 135 | Resident room | B | 1 | 15 | 12 | 2 | 1190 | 2430 | 870 | 1300 | 810 | 0 | 0 |
| B-4 | 1 | 225 | Resident room | B | 2 | 14 | 12.5 | 1 | 590 | 1620 | 580 | 940 | 580 | 1310 | 330 |
| B-4 | 2 | 224 | Resident room | B | 2 | 16 | 14.75 | 1 | 590 | 1620 | 580 | 950 | 590 | 1310 | 330 |
| B-4 | 3 | 223 | Resident room | B | 2 | 15 | 13.25 | 1 | 590 | 1620 | 580 | 860 | 530 | 1350 | 340 |
| B-4 | 4 | 222 | Resident room | B | 2 | 16 | 14.25 | 1 | 570 | 1830 | 660 | 940 | 580 | 1310 | 330 |
| B-4 | 5 | 221 | Resident room | B | 2 | 15 | 12 | 2 | 1210 | 2230 | 800 | 1370 | 850 | 1310 | 330 |
| B-5 | 1 | 226 | Resident room | B | 2 | 14 | 12.75 | 1 | 590 | 1620 | 580 | 950 | 590 | 1270 | 320 |

… (40 more rows and more columns in the original file)

**Sheet: L1 Feb 26 check**

| L1  Existing rooms on February 26: does the model match what Harold saw? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 190°F on the mains, 4°F outside. Harold: 201 only made 72, and most rooms had dampers half shut. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building supply water, °F |   |   |   | 190 |   | Rooms that cannot hold temperature |   |   |   |   | 1 |   |   |   |   |
| Outdoor, °F |   |   |   | 4 |   | Lowest output / need |   |   |   |   | 0.9388 |   |   |   |   |
| Room, °F |   |   |   | 74 |   | Room with the lowest |   |   |   |   | 201 |   |   |   |   |
| Windows ECM-1 done (1/0) |   |   |   | 0 |   | That room settles at, °F |   |   |   |   | 71.6556 |   |   |   |   |
| C attic insulated (1/0) |   |   |   | 0 |   | Heat the rooms need, MBH |   |   |   |   | 405.289 |   |   |   |   |
| A and B attics insulated (1/0) |   |   |   | 0 |   | Heat the rooms get, MBH |   |   |   |   | 404.873 |   |   |   |   |
| Room upgrades done (1/0) |   |   |   | 0 |   | Rooms where average water is under 100°F (table floor) |   |   |   |   | 0 |   |   |   |   |
| Method: water enters the first room on the loop at the supply temperature. Each room takes what it needs, or all its baseboard can give, and the water leaves cooler by Btu/h ÷ (500 x gpm). Average water is corrected 1°F for each degree the room is above 70°F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Order | Room | Wing | HL-75X? 1 = yes | Finned ft | gpm | Need Btu/h | Average water, pass 1 °F | Btu/h per ft, pass 1 | Entering water °F | Average water, pass 2 °F | Btu/h per ft, pass 2 | Output, damper open Btu/h | Output / need | Delivered Btu/h |
| A-1 | 1 | 106 | A | 0 | 10 | 3.1 | 4038.46 | 186 | 685 | 190 | 183.79 | 668.427 | 6684.27 | 1.6552 | 4038.46 |
| A-1 | 2 | 105 | A | 0 | 9.25 | 3.1 | 3704.62 | 183.394 | 665.459 | 187.394 | 181.409 | 650.567 | 6017.74 | 1.6244 | 3704.62 |
| A-1 | 3 | 104 | A | 0 | 8.75 | 3.1 | 3769.23 | 181.005 | 647.534 | 185.005 | 179.177 | 633.826 | 5545.97 | 1.4714 | 3769.23 |
| A-1 | 4 | 103 | A | 0 | 10.5 | 3.1 | 3855.38 | 178.573 | 629.295 | 182.573 | 176.441 | 613.309 | 6439.75 | 1.6703 | 3855.38 |
| A-1 | 5 | 102 | A | 0 | 10 | 3.1 | 3780 | 176.085 | 610.64 | 180.085 | 174.116 | 595.867 | 5958.67 | 1.5764 | 3780 |
| A-1 | 6 | 101 | A | 0 | 18 | 3.1 | 5836.92 | 173.647 | 592.35 | 177.647 | 170.207 | 566.554 | 10198 | 1.7471 | 5836.92 |
| A-2 | 1 | 107 | A | 0 | 9 | 3 | 3941.54 | 186 | 685 | 190 | 183.945 | 669.587 | 6026.29 | 1.5289 | 3941.54 |
| A-2 | 2 | 108 | A | 0 | 9.75 | 3 | 3780 | 183.372 | 665.292 | 187.372 | 181.21 | 649.076 | 6328.49 | 1.6742 | 3780 |
| A-2 | 3 | 109 | A | 0 | 9.75 | 3 | 3952.31 | 180.852 | 646.392 | 184.852 | 178.751 | 630.636 | 6148.71 | 1.5557 | 3952.31 |
| A-2 | 4 | 110 | A | 0 | 9.75 | 3 | 3812.31 | 178.217 | 626.631 | 182.217 | 176.181 | 611.357 | 5960.73 | 1.5635 | 3812.31 |
| A-2 | 5 | 111 | A | 0 | 11.5 | 3 | 3780 | 175.676 | 607.569 | 179.676 | 173.347 | 590.102 | 6786.17 | 1.7953 | 3780 |
| A-2 | 6 | 112 | A | 0 | 19.25 | 3 | 6041.54 | 173.156 | 588.669 | 177.156 | 169.379 | 560.65 | 10792.5 | 1.7864 | 6041.54 |
| A-3 | 1 | 113 | A | 0 | 8.75 | 2.9 | 3736.92 | 186 | 685 | 190 | 183.933 | 669.499 | 5858.12 | 1.5676 | 3736.92 |
| A-3 | 2 | 114 | A | 0 | 8.75 | 2.9 | 3812.31 | 183.423 | 665.671 | 187.423 | 181.414 | 650.607 | 5692.81 | 1.4933 | 3812.31 |
| A-3 | 3 | 115 | A | 0 | 11 | 2.9 | 3963.08 | 180.794 | 645.952 | 184.794 | 178.344 | 627.576 | 6903.34 | 1.7419 | 3963.08 |
| A-3 | 4 | 116 | A | 0 | 10.75 | 2.9 | 4006.15 | 178.06 | 625.454 | 182.06 | 175.742 | 608.065 | 6536.7 | 1.6317 | 4006.15 |
| A-3 | 5 | 117 | A | 0 | 9.75 | 2.9 | 3812.31 | 175.298 | 604.732 | 179.298 | 173.264 | 589.484 | 5747.46 | 1.5076 | 3812.31 |
| A-3 | 6 | 118 | A | 0 | 11.5 | 2.9 | 6160 | 172.668 | 585.013 | 176.668 | 170.349 | 567.614 | 6527.56 | 1.0597 | 6160 |
| A-4 | 1 | 206 | A | 0 | 13.25 | 3.2 | 4953.85 | 186 | 685 | 190 | 183.164 | 663.727 | 8794.39 | 1.7753 | 4953.85 |
| A-4 | 2 | 205 | A | 0 | 10 | 3.2 | 4986.15 | 182.904 | 661.779 | 186.904 | 180.836 | 646.268 | 6462.68 | 1.2961 | 4986.15 |
| A-4 | 3 | 204 | A | 0 | 15.25 | 3.2 | 4824.62 | 179.787 | 638.406 | 183.787 | 176.745 | 615.588 | 9387.72 | 1.9458 | 4824.62 |
| A-4 | 4 | 203 | A | 0 | 14.5 | 3.2 | 4867.69 | 176.772 | 615.791 | 180.772 | 173.982 | 594.864 | 8625.52 | 1.772 | 4867.69 |
| A-4 | 5 | 202 | A | 0 | 15.25 | 3.2 | 4835.38 | 173.73 | 592.974 | 177.73 | 170.904 | 571.779 | 8719.64 | 1.8033 | 4835.38 |
| A-4 | 6 | 201 | A | 0 | 11.5 | 3.2 | 6806.15 | 170.708 | 570.308 | 174.708 | 168.658 | 555.607 | 6389.48 | 0.9388 | 6389.48 |
| A-5 | 1 | 207 | A | 0 | 13.5 | 3.1 | 4878.46 | 186 | 685 | 190 | 183.017 | 662.627 | 8945.46 | 1.8337 | 4878.46 |
| A-5 | 2 | 208 | A | 0 | 13.25 | 3.1 | 5104.62 | 182.853 | 661.394 | 186.853 | 180.026 | 640.193 | 8482.55 | 1.6617 | 5104.62 |
| A-5 | 3 | 209 | A | 0 | 13.75 | 3.1 | 4824.62 | 179.559 | 636.695 | 183.559 | 176.735 | 615.514 | 8463.32 | 1.7542 | 4824.62 |
| A-5 | 4 | 210 | A | 0 | 15.25 | 3.1 | 4867.69 | 176.447 | 613.35 | 180.447 | 173.429 | 590.72 | 9008.48 | 1.8507 | 4867.69 |
| A-5 | 5 | 211 | A | 0 | 15.25 | 3.1 | 4921.54 | 173.306 | 589.797 | 177.306 | 170.405 | 568.036 | 8662.55 | 1.7601 | 4921.54 |
| A-5 | 6 | 212 | A | 0 | 13 | 3.1 | 6601.54 | 170.131 | 565.983 | 174.131 | 167.757 | 549.303 | 7140.94 | 1.0817 | 6601.54 |
| A-6 | 1 | 213 | A | 0 | 12.75 | 2.8 | 4770.77 | 186 | 685 | 190 | 182.881 | 661.606 | 8435.48 | 1.7682 | 4770.77 |
| A-6 | 2 | 214 | A | 0 | 13.5 | 2.8 | 5029.23 | 182.592 | 659.442 | 186.592 | 179.413 | 635.596 | 8580.55 | 1.7061 | 5029.23 |
| A-6 | 3 | 215 | A | 0 | 14.25 | 2.8 | 5040 | 179 | 632.5 | 183 | 175.781 | 608.358 | 8669.1 | 1.7201 | 5040 |
| A-6 | 4 | 216 | A | 0 | 15.25 | 2.8 | 4792.31 | 175.4 | 605.5 | 179.4 | 172.102 | 580.766 | 8856.69 | 1.8481 | 4792.31 |
| A-6 | 5 | 217 | A | 0 | 15.25 | 2.8 | 4835.38 | 171.977 | 579.827 | 175.977 | 168.819 | 556.733 | 8490.17 | 1.7558 | 4835.38 |
| A-6 | 6 | 218 | A | 0 | 14.5 | 2.8 | 6806.15 | 168.523 | 554.662 | 172.523 | 165.651 | 534.555 | 7751.05 | 1.1388 | 6806.15 |
| B-1 | 1 | 125 | B | 0 | 9.75 | 2.7 | 3833.85 | 186 | 685 | 190 | 183.526 | 666.448 | 6497.87 | 1.6949 | 3833.85 |
| B-1 | 2 | 124 | B | 0 | 9 | 2.7 | 3941.54 | 183.16 | 663.701 | 187.16 | 180.948 | 647.108 | 5823.98 | 1.4776 | 3941.54 |
| B-1 | 3 | 123 | B | 0 | 9.25 | 2.7 | 3844.62 | 180.24 | 641.803 | 184.24 | 178.042 | 625.313 | 5784.14 | 1.5045 | 3844.62 |
| B-1 | 4 | 122 | B | 0 | 11.75 | 2.7 | 4027.69 | 177.393 | 620.444 | 181.393 | 174.692 | 600.194 | 7052.28 | 1.7509 | 4027.69 |
| B-1 | 5 | 121 | B | 0 | 18 | 2.7 | 5955.38 | 174.409 | 598.068 | 178.409 | 170.422 | 568.165 | 10227 | 1.7173 | 5955.38 |
| B-2 | 1 | 126 | B | 0 | 9 | 2.6 | 3726.15 | 186 | 685 | 190 | 183.629 | 667.216 | 6004.95 | 1.6116 | 3726.15 |
| B-2 | 2 | 127 | B | 0 | 9 | 2.6 | 3887.69 | 183.134 | 663.503 | 187.134 | 180.837 | 646.277 | 5816.5 | 1.4961 | 3887.69 |
| B-2 | 3 | 128 | B | 0 | 9.25 | 2.6 | 3726.15 | 180.143 | 641.074 | 184.143 | 177.863 | 623.968 | 5771.71 | 1.549 | 3726.15 |
| B-2 | 4 | 129 | B | 0 | 10.75 | 2.6 | 3801.54 | 177.277 | 619.577 | 181.277 | 174.715 | 600.364 | 6453.91 | 1.6977 | 3801.54 |
| B-2 | 5 | 130 | B | 0 | 18 | 2.6 | 6073.85 | 174.353 | 597.645 | 178.353 | 170.215 | 566.613 | 10199 | 1.6792 | 6073.85 |
| B-3 | 1 | 131 | B | 0 | 9.75 | 2.8 | 3995.38 | 186 | 685 | 190 | 183.615 | 667.111 | 6504.33 | 1.628 | 3995.38 |
| B-3 | 2 | 132 | B | 0 | 8.75 | 2.8 | 3973.85 | 183.146 | 663.596 | 187.146 | 181.072 | 648.043 | 5670.38 | 1.4269 | 3973.85 |
| B-3 | 3 | 133 | B | 0 | 10.5 | 2.8 | 3769.23 | 180.308 | 642.308 | 184.308 | 177.899 | 624.243 | 6554.55 | 1.739 | 3769.23 |

… (41 more rows and more columns in the original file)

**Sheet: L2 As drawn**

| L2  Rooms with the plant as drawn, at the design temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Below 10°F the modules hold 120°F, so building water is 115°F. All envelope work as proposed, no room work. Type 125 and 10 to see the best case Sevenmile could have. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building supply water, °F |   |   |   | 115 |   | Rooms that cannot hold temperature |   |   |   |   | 66 |   |   |   |   |
| Outdoor, °F |   |   |   | 5 |   | Lowest output / need |   |   |   |   | 0.4113 |   |   |   |   |
| Room, °F |   |   |   | 74 |   | Room with the lowest |   |   |   |   | 164 |   |   |   |   |
| Windows ECM-1 done (1/0) |   |   |   | 1 |   | That room settles at, °F |   |   |   |   | 53.1402 |   |   |   |   |
| C attic insulated (1/0) |   |   |   | 1 |   | Heat the rooms need, MBH |   |   |   |   | 233.73 |   |   |   |   |
| A and B attics insulated (1/0) |   |   |   | 1 |   | Heat the rooms get, MBH |   |   |   |   | 181.237 |   |   |   |   |
| Room upgrades done (1/0) |   |   |   | 0 |   | Rooms where average water is under 100°F (table floor) |   |   |   |   | 0 |   |   |   |   |
| Method: water enters the first room on the loop at the supply temperature. Each room takes what it needs, or all its baseboard can give, and the water leaves cooler by Btu/h ÷ (500 x gpm). Average water is corrected 1°F for each degree the room is above 70°F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Order | Room | Wing | HL-75X? 1 = yes | Finned ft | gpm | Need Btu/h | Average water, pass 1 °F | Btu/h per ft, pass 1 | Entering water °F | Average water, pass 2 °F | Btu/h per ft, pass 2 | Output, damper open Btu/h | Output / need | Delivered Btu/h |
| A-1 | 1 | 106 | A | 0 | 10 | 3.1 | 2346 | 111 | 185.5 | 115 | 110.402 | 182.209 | 1822.09 | 0.7767 | 1822.09 |
| A-1 | 2 | 105 | A | 0 | 9.25 | 3.1 | 2197.38 | 109.825 | 179.122 | 113.825 | 109.29 | 176.45 | 1632.16 | 0.7428 | 1632.16 |
| A-1 | 3 | 104 | A | 0 | 8.75 | 3.1 | 2239.85 | 108.772 | 173.857 | 112.772 | 108.281 | 171.404 | 1499.78 | 0.6696 | 1499.78 |
| A-1 | 4 | 103 | A | 0 | 10.5 | 3.1 | 2303.54 | 107.804 | 169.019 | 111.804 | 107.231 | 166.157 | 1744.65 | 0.7574 | 1744.65 |
| A-1 | 5 | 102 | A | 0 | 10 | 3.1 | 2250.46 | 106.678 | 163.391 | 110.678 | 106.151 | 160.756 | 1607.56 | 0.7143 | 1607.56 |
| A-1 | 6 | 101 | A | 0 | 18 | 3.1 | 3715.38 | 105.641 | 158.206 | 109.641 | 104.722 | 153.613 | 2765.03 | 0.7442 | 2765.03 |
| A-2 | 1 | 107 | A | 0 | 9 | 3 | 2282.31 | 111 | 185.5 | 115 | 110.444 | 182.439 | 1641.95 | 0.7194 | 1641.95 |
| A-2 | 2 | 108 | A | 0 | 9.75 | 3 | 2250.46 | 109.905 | 179.527 | 113.905 | 109.322 | 176.609 | 1721.94 | 0.7652 | 1721.94 |
| A-2 | 3 | 109 | A | 0 | 9.75 | 3 | 2292.92 | 108.757 | 173.787 | 112.757 | 108.193 | 170.963 | 1666.89 | 0.727 | 1666.89 |
| A-2 | 4 | 110 | A | 0 | 9.75 | 3 | 2271.69 | 107.646 | 168.231 | 111.646 | 107.099 | 165.497 | 1613.6 | 0.7103 | 1613.6 |
| A-2 | 5 | 111 | A | 0 | 11.5 | 3 | 2250.46 | 106.57 | 162.852 | 110.57 | 105.946 | 159.731 | 1836.9 | 0.8162 | 1836.9 |
| A-2 | 6 | 112 | A | 0 | 19.25 | 3 | 3779.08 | 105.346 | 156.729 | 109.346 | 104.34 | 151.701 | 2920.24 | 0.7727 | 2920.24 |
| A-3 | 1 | 113 | A | 0 | 8.75 | 2.9 | 2229.23 | 111 | 185.5 | 115 | 110.44 | 182.422 | 1596.19 | 0.716 | 1596.19 |
| A-3 | 2 | 114 | A | 0 | 8.75 | 2.9 | 2282.31 | 109.899 | 179.496 | 113.899 | 109.358 | 176.788 | 1546.89 | 0.6778 | 1546.89 |
| A-3 | 3 | 115 | A | 0 | 11 | 2.9 | 2303.54 | 108.832 | 174.162 | 112.832 | 108.172 | 170.859 | 1879.45 | 0.8159 | 1879.45 |
| A-3 | 4 | 116 | A | 0 | 10.75 | 2.9 | 2324.77 | 107.536 | 167.681 | 111.536 | 106.915 | 164.573 | 1769.16 | 0.761 | 1769.16 |
| A-3 | 5 | 117 | A | 0 | 9.75 | 2.9 | 2282.31 | 106.316 | 161.58 | 110.316 | 105.773 | 158.864 | 1548.93 | 0.6787 | 1548.93 |
| A-3 | 6 | 118 | A | 0 | 11.5 | 2.9 | 3853.38 | 105.248 | 156.239 | 109.248 | 104.628 | 153.141 | 1761.13 | 0.457 | 1761.13 |
| A-4 | 1 | 206 | A | 0 | 13.25 | 3.2 | 2250.46 | 111 | 185.5 | 115 | 110.232 | 181.275 | 2401.9 | 1.0673 | 2250.46 |
| A-4 | 2 | 205 | A | 0 | 10 | 3.2 | 2282.31 | 109.594 | 177.967 | 113.594 | 109.037 | 175.187 | 1751.87 | 0.7676 | 1751.87 |
| A-4 | 3 | 204 | A | 0 | 15.25 | 3.2 | 2197.38 | 108.499 | 172.493 | 112.499 | 107.677 | 168.382 | 2567.83 | 1.1686 | 2197.38 |
| A-4 | 4 | 203 | A | 0 | 14.5 | 3.2 | 2218.62 | 107.125 | 165.626 | 111.125 | 106.375 | 161.873 | 2347.16 | 1.0579 | 2218.62 |
| A-4 | 5 | 202 | A | 0 | 15.25 | 3.2 | 2218.62 | 105.739 | 158.693 | 109.739 | 104.982 | 154.911 | 2362.4 | 1.0648 | 2218.62 |
| A-4 | 6 | 201 | A | 0 | 11.5 | 3.2 | 3418.15 | 104.352 | 151.76 | 108.352 | 103.806 | 149.033 | 1713.88 | 0.5014 | 1713.88 |
| A-5 | 1 | 207 | A | 0 | 13.5 | 3.1 | 2271.69 | 111 | 185.5 | 115 | 110.192 | 181.057 | 2444.27 | 1.076 | 2271.69 |
| A-5 | 2 | 208 | A | 0 | 13.25 | 3.1 | 2303.54 | 109.534 | 177.672 | 113.534 | 108.775 | 173.875 | 2303.84 | 1.0001 | 2303.54 |
| A-5 | 3 | 209 | A | 0 | 13.75 | 3.1 | 2229.23 | 108.048 | 170.241 | 112.048 | 107.293 | 166.466 | 2288.9 | 1.0268 | 2229.23 |
| A-5 | 4 | 210 | A | 0 | 15.25 | 3.1 | 2218.62 | 106.61 | 163.05 | 110.61 | 105.808 | 159.04 | 2425.35 | 1.0932 | 2218.62 |
| A-5 | 5 | 211 | A | 0 | 15.25 | 3.1 | 2218.62 | 105.179 | 155.893 | 109.179 | 104.412 | 152.059 | 2318.9 | 1.0452 | 2218.62 |
| A-5 | 6 | 212 | A | 0 | 13 | 3.1 | 3407.54 | 103.747 | 148.737 | 107.747 | 103.124 | 145.618 | 1893.03 | 0.5555 | 1893.03 |
| A-6 | 1 | 213 | A | 0 | 12.75 | 2.8 | 2197.38 | 111 | 185.5 | 115 | 110.155 | 180.854 | 2305.89 | 1.0494 | 2197.38 |
| A-6 | 2 | 214 | A | 0 | 13.5 | 2.8 | 2292.92 | 109.43 | 177.152 | 113.43 | 108.576 | 172.882 | 2333.9 | 1.0179 | 2292.92 |
| A-6 | 3 | 215 | A | 0 | 14.25 | 2.8 | 2261.08 | 107.793 | 168.963 | 111.793 | 106.933 | 164.664 | 2346.46 | 1.0378 | 2261.08 |
| A-6 | 4 | 216 | A | 0 | 15.25 | 2.8 | 2186.77 | 106.178 | 160.888 | 110.178 | 105.301 | 156.507 | 2386.73 | 1.0914 | 2186.77 |
| A-6 | 5 | 217 | A | 0 | 15.25 | 2.8 | 2229.23 | 104.616 | 153.078 | 108.616 | 103.782 | 148.909 | 2270.87 | 1.0187 | 2229.23 |
| A-6 | 6 | 218 | A | 0 | 14.5 | 2.8 | 3439.38 | 103.023 | 145.117 | 107.023 | 102.272 | 141.359 | 2049.71 | 0.596 | 2049.71 |
| B-1 | 1 | 125 | B | 0 | 9.75 | 2.7 | 2292.92 | 111 | 185.5 | 115 | 110.33 | 181.816 | 1772.7 | 0.7731 | 1772.7 |
| B-1 | 2 | 124 | B | 0 | 9 | 2.7 | 2282.31 | 109.687 | 178.434 | 113.687 | 109.092 | 175.46 | 1579.14 | 0.6919 | 1579.14 |
| B-1 | 3 | 123 | B | 0 | 9.25 | 2.7 | 2292.92 | 108.517 | 172.586 | 112.517 | 107.926 | 169.629 | 1569.07 | 0.6843 | 1569.07 |
| B-1 | 4 | 122 | B | 0 | 11.75 | 2.7 | 2335.38 | 107.355 | 166.774 | 111.355 | 106.629 | 163.145 | 1916.96 | 0.8208 | 1916.96 |
| B-1 | 5 | 121 | B | 0 | 18 | 2.7 | 3789.69 | 105.935 | 159.674 | 109.935 | 104.87 | 154.352 | 2778.34 | 0.7331 | 2778.34 |
| B-2 | 1 | 126 | B | 0 | 9 | 2.6 | 2229.23 | 111 | 185.5 | 115 | 110.358 | 181.968 | 1637.72 | 0.7347 | 1637.72 |
| B-2 | 2 | 127 | B | 0 | 9 | 2.6 | 2250.46 | 109.74 | 178.701 | 113.74 | 109.122 | 175.608 | 1580.47 | 0.7023 | 1580.47 |
| B-2 | 3 | 128 | B | 0 | 9.25 | 2.6 | 2218.62 | 108.525 | 172.622 | 112.525 | 107.91 | 169.552 | 1568.35 | 0.7069 | 1568.35 |
| B-2 | 4 | 129 | B | 0 | 10.75 | 2.6 | 2261.08 | 107.318 | 166.59 | 111.318 | 106.629 | 163.146 | 1753.82 | 0.7757 | 1753.82 |
| B-2 | 5 | 130 | B | 0 | 18 | 2.6 | 3779.08 | 105.969 | 159.845 | 109.969 | 104.862 | 154.312 | 2777.61 | 0.735 | 2777.61 |
| B-3 | 1 | 131 | B | 0 | 9.75 | 2.8 | 2314.15 | 111 | 185.5 | 115 | 110.354 | 181.947 | 1773.99 | 0.7666 | 1773.99 |
| B-3 | 2 | 132 | B | 0 | 8.75 | 2.8 | 2314.15 | 109.733 | 178.664 | 113.733 | 109.174 | 175.873 | 1538.89 | 0.665 | 1538.89 |
| B-3 | 3 | 133 | B | 0 | 10.5 | 2.8 | 2239.85 | 108.634 | 173.168 | 112.634 | 107.984 | 169.921 | 1784.17 | 0.7966 | 1784.17 |

… (41 more rows and more columns in the original file)

**Sheet: L3 No room work**

| L3  Revised envelope, no baseboard work |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shows which rooms need new baseboard at the changeover temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building supply water, °F |   |   |   | 125 |   | Rooms that cannot hold temperature |   |   |   |   | 10 |   |   |   |   |
| Outdoor, °F |   |   |   | 20 |   | Lowest output / need |   |   |   |   | 0.6277 |   |   |   |   |
| Room, °F |   |   |   | 74 |   | Room with the lowest |   |   |   |   | 201 |   |   |   |   |
| Windows ECM-1 done (1/0) |   |   |   | 1 |   | That room settles at, °F |   |   |   |   | 63.7689 |   |   |   |   |
| C attic insulated (1/0) |   |   |   | 1 |   | Heat the rooms need, MBH |   |   |   |   | 210.384 |   |   |   |   |
| A and B attics insulated (1/0) |   |   |   | 0 |   | Heat the rooms get, MBH |   |   |   |   | 202.452 |   |   |   |   |
| Room upgrades done (1/0) |   |   |   | 0 |   | Rooms where average water is under 100°F (table floor) |   |   |   |   | 0 |   |   |   |   |
| Method: water enters the first room on the loop at the supply temperature. Each room takes what it needs, or all its baseboard can give, and the water leaves cooler by Btu/h ÷ (500 x gpm). Average water is corrected 1°F for each degree the room is above 70°F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Order | Room | Wing | HL-75X? 1 = yes | Finned ft | gpm | Need Btu/h | Average water, pass 1 °F | Btu/h per ft, pass 1 | Entering water °F | Average water, pass 2 °F | Btu/h per ft, pass 2 | Output, damper open Btu/h | Output / need | Delivered Btu/h |
| A-1 | 1 | 106 | A | 0 | 10 | 3.1 | 1836 | 121 | 241 | 125 | 120.223 | 236.335 | 2363.35 | 1.2872 | 1836 |
| A-1 | 2 | 105 | A | 0 | 9.25 | 3.1 | 1719.69 | 119.816 | 233.985 | 123.816 | 119.117 | 230.145 | 2128.84 | 1.2379 | 1719.69 |
| A-1 | 3 | 104 | A | 0 | 8.75 | 3.1 | 1752.92 | 118.706 | 227.883 | 122.706 | 118.063 | 224.345 | 1963.02 | 1.1199 | 1752.92 |
| A-1 | 4 | 103 | A | 0 | 10.5 | 3.1 | 1802.77 | 117.575 | 221.663 | 121.575 | 116.824 | 217.534 | 2284.1 | 1.267 | 1802.77 |
| A-1 | 5 | 102 | A | 0 | 10 | 3.1 | 1761.23 | 116.412 | 215.266 | 120.412 | 115.718 | 211.447 | 2114.47 | 1.2006 | 1761.23 |
| A-1 | 6 | 101 | A | 0 | 18 | 3.1 | 2907.69 | 115.276 | 209.017 | 119.276 | 114.062 | 202.341 | 3642.15 | 1.2526 | 2907.69 |
| A-2 | 1 | 107 | A | 0 | 9 | 3 | 1786.15 | 121 | 241 | 125 | 120.277 | 236.662 | 2129.96 | 1.1925 | 1786.15 |
| A-2 | 2 | 108 | A | 0 | 9.75 | 3 | 1761.23 | 119.809 | 233.951 | 123.809 | 119.049 | 229.769 | 2240.25 | 1.272 | 1761.23 |
| A-2 | 3 | 109 | A | 0 | 9.75 | 3 | 1794.46 | 118.635 | 227.493 | 122.635 | 117.896 | 223.427 | 2178.41 | 1.214 | 1794.46 |
| A-2 | 4 | 110 | A | 0 | 9.75 | 3 | 1777.85 | 117.439 | 220.913 | 121.439 | 116.721 | 216.964 | 2115.4 | 1.1899 | 1777.85 |
| A-2 | 5 | 111 | A | 0 | 11.5 | 3 | 1761.23 | 116.254 | 214.394 | 120.254 | 115.432 | 209.874 | 2413.55 | 1.3704 | 1761.23 |
| A-2 | 6 | 112 | A | 0 | 19.25 | 3 | 2957.54 | 115.079 | 207.937 | 119.079 | 113.745 | 200.598 | 3861.52 | 1.3057 | 2957.54 |
| A-3 | 1 | 113 | A | 0 | 8.75 | 2.9 | 1744.62 | 121 | 241 | 125 | 120.273 | 236.637 | 2070.57 | 1.1868 | 1744.62 |
| A-3 | 2 | 114 | A | 0 | 8.75 | 2.9 | 1786.15 | 119.797 | 233.882 | 123.797 | 119.091 | 230.001 | 2012.51 | 1.1267 | 1786.15 |
| A-3 | 3 | 115 | A | 0 | 11 | 2.9 | 1802.77 | 118.565 | 227.107 | 122.565 | 117.704 | 222.369 | 2446.06 | 1.3568 | 1802.77 |
| A-3 | 4 | 116 | A | 0 | 10.75 | 2.9 | 1819.38 | 117.322 | 220.269 | 121.322 | 116.505 | 215.779 | 2319.62 | 1.2749 | 1819.38 |
| A-3 | 5 | 117 | A | 0 | 9.75 | 2.9 | 1786.15 | 116.067 | 213.368 | 120.067 | 115.35 | 209.423 | 2041.87 | 1.1432 | 1786.15 |
| A-3 | 6 | 118 | A | 0 | 11.5 | 2.9 | 3015.69 | 114.835 | 206.593 | 118.835 | 114.016 | 202.087 | 2324 | 0.7706 | 2324 |
| A-4 | 1 | 206 | A | 0 | 13.25 | 3.2 | 2575.38 | 121 | 241 | 125 | 120.002 | 235.013 | 3113.92 | 1.2091 | 2575.38 |
| A-4 | 2 | 205 | A | 0 | 10 | 3.2 | 2575.38 | 119.39 | 231.647 | 123.39 | 118.666 | 227.666 | 2276.66 | 0.884 | 2276.66 |
| A-4 | 3 | 204 | A | 0 | 15.25 | 3.2 | 2583.69 | 117.968 | 223.821 | 121.968 | 116.901 | 217.954 | 3323.81 | 1.2865 | 2583.69 |
| A-4 | 4 | 203 | A | 0 | 14.5 | 3.2 | 2600.31 | 116.353 | 214.94 | 120.353 | 115.379 | 209.583 | 3038.95 | 1.1687 | 2600.31 |
| A-4 | 5 | 202 | A | 0 | 15.25 | 3.2 | 2600.31 | 114.728 | 206.001 | 118.728 | 113.746 | 200.602 | 3059.17 | 1.1765 | 2600.31 |
| A-4 | 6 | 201 | A | 0 | 11.5 | 3.2 | 3539.08 | 113.102 | 197.062 | 117.102 | 112.394 | 193.167 | 2221.43 | 0.6277 | 2221.43 |
| A-5 | 1 | 207 | A | 0 | 13.5 | 3.1 | 2592 | 121 | 241 | 125 | 119.951 | 234.728 | 3168.82 | 1.2225 | 2592 |
| A-5 | 2 | 208 | A | 0 | 13.25 | 3.1 | 2666.77 | 119.328 | 231.303 | 123.328 | 118.339 | 225.865 | 2992.71 | 1.1222 | 2666.77 |
| A-5 | 3 | 209 | A | 0 | 13.75 | 3.1 | 2558.77 | 117.607 | 221.84 | 121.607 | 116.623 | 216.428 | 2975.89 | 1.163 | 2558.77 |
| A-5 | 4 | 210 | A | 0 | 15.25 | 3.1 | 2600.31 | 115.956 | 212.76 | 119.956 | 114.91 | 207.004 | 3156.81 | 1.214 | 2600.31 |
| A-5 | 5 | 211 | A | 0 | 15.25 | 3.1 | 2550.46 | 114.279 | 203.533 | 118.279 | 113.278 | 198.027 | 3019.91 | 1.1841 | 2550.46 |
| A-5 | 6 | 212 | A | 0 | 13 | 3.1 | 3456 | 112.633 | 194.483 | 116.633 | 111.818 | 189.998 | 2469.97 | 0.7147 | 2469.97 |
| A-6 | 1 | 213 | A | 0 | 12.75 | 2.8 | 2533.85 | 121 | 241 | 125 | 119.903 | 234.464 | 2989.42 | 1.1798 | 2533.85 |
| A-6 | 2 | 214 | A | 0 | 13.5 | 2.8 | 2608.62 | 119.19 | 230.546 | 123.19 | 118.079 | 224.432 | 3029.83 | 1.1615 | 2608.62 |
| A-6 | 3 | 215 | A | 0 | 14.25 | 2.8 | 2633.54 | 117.327 | 220.298 | 121.327 | 116.206 | 214.131 | 3051.37 | 1.1587 | 2633.54 |
| A-6 | 4 | 216 | A | 0 | 15.25 | 2.8 | 2550.46 | 115.446 | 209.951 | 119.446 | 114.302 | 203.662 | 3105.85 | 1.2178 | 2550.46 |
| A-6 | 5 | 217 | A | 0 | 15.25 | 2.8 | 2558.77 | 113.624 | 199.932 | 117.624 | 112.535 | 193.943 | 2957.63 | 1.1559 | 2558.77 |
| A-6 | 6 | 218 | A | 0 | 14.5 | 2.8 | 3505.85 | 111.796 | 189.88 | 115.796 | 110.813 | 184.471 | 2674.83 | 0.763 | 2674.83 |
| B-1 | 1 | 125 | B | 0 | 9.75 | 2.7 | 1794.46 | 121 | 241 | 125 | 120.13 | 235.778 | 2298.84 | 1.2811 | 1794.46 |
| B-1 | 2 | 124 | B | 0 | 9 | 2.7 | 1786.15 | 119.671 | 233.189 | 123.671 | 118.894 | 228.914 | 2060.23 | 1.1534 | 1786.15 |
| B-1 | 3 | 123 | B | 0 | 9.25 | 2.7 | 1794.46 | 118.348 | 225.912 | 122.348 | 117.574 | 221.655 | 2050.31 | 1.1426 | 1794.46 |
| B-1 | 4 | 122 | B | 0 | 11.75 | 2.7 | 1827.69 | 117.019 | 218.601 | 121.019 | 116.067 | 213.369 | 2507.09 | 1.3717 | 1827.69 |
| B-1 | 5 | 121 | B | 0 | 18 | 2.7 | 2965.85 | 115.665 | 211.155 | 119.665 | 114.257 | 203.413 | 3661.43 | 1.2345 | 2965.85 |
| B-2 | 1 | 126 | B | 0 | 9 | 2.6 | 1744.62 | 121 | 241 | 125 | 120.166 | 235.995 | 2123.95 | 1.2174 | 1744.62 |
| B-2 | 2 | 127 | B | 0 | 9 | 2.6 | 1761.23 | 119.658 | 233.119 | 123.658 | 118.851 | 228.681 | 2058.13 | 1.1686 | 1761.23 |
| B-2 | 3 | 128 | B | 0 | 9.25 | 2.6 | 1736.31 | 118.303 | 225.668 | 122.303 | 117.5 | 221.252 | 2046.58 | 1.1787 | 1736.31 |
| B-2 | 4 | 129 | B | 0 | 10.75 | 2.6 | 1769.54 | 116.968 | 218.322 | 120.968 | 116.065 | 213.357 | 2293.59 | 1.2961 | 1769.54 |
| B-2 | 5 | 130 | B | 0 | 18 | 2.6 | 2957.54 | 115.606 | 210.835 | 119.606 | 114.147 | 202.807 | 3650.53 | 1.2343 | 2957.54 |
| B-3 | 1 | 131 | B | 0 | 9.75 | 2.8 | 1811.08 | 121 | 241 | 125 | 120.161 | 235.965 | 2300.66 | 1.2703 | 1811.08 |
| B-3 | 2 | 132 | B | 0 | 8.75 | 2.8 | 1811.08 | 119.706 | 233.385 | 123.706 | 118.977 | 229.374 | 2007.02 | 1.1082 | 1811.08 |
| B-3 | 3 | 133 | B | 0 | 10.5 | 2.8 | 1752.92 | 118.413 | 226.27 | 122.413 | 117.564 | 221.603 | 2326.83 | 1.3274 | 1752.92 |

… (41 more rows and more columns in the original file)

**Sheet: L4 Revised design**

| L4  Revised design at the changeover temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Windows done, C attic done, upgraded rooms (green) refitted with HL-75X at their present finned length. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building supply water, °F |   |   |   | 125 |   | Rooms that cannot hold temperature |   |   |   |   | 0 |   |   |   |   |
| Outdoor, °F |   |   |   | 20 |   | Lowest output / need |   |   |   |   | 1.1082 |   |   |   |   |
| Room, °F |   |   |   | 74 |   | Room with the lowest |   |   |   |   | 132 |   |   |   |   |
| Windows ECM-1 done (1/0) |   |   |   | 1 |   | That room settles at, °F |   |   |   |   | 74 |   |   |   |   |
| C attic insulated (1/0) |   |   |   | 1 |   | Heat the rooms need, MBH |   |   |   |   | 210.384 |   |   |   |   |
| A and B attics insulated (1/0) |   |   |   | 0 |   | Heat the rooms get, MBH |   |   |   |   | 210.384 |   |   |   |   |
| Room upgrades done (1/0) |   |   |   | 1 |   | Rooms where average water is under 100°F (table floor) |   |   |   |   | 0 |   |   |   |   |
| Method: water enters the first room on the loop at the supply temperature. Each room takes what it needs, or all its baseboard can give, and the water leaves cooler by Btu/h ÷ (500 x gpm). Average water is corrected 1°F for each degree the room is above 70°F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Order | Room | Wing | HL-75X? 1 = yes | Finned ft | gpm | Need Btu/h | Average water, pass 1 °F | Btu/h per ft, pass 1 | Entering water °F | Average water, pass 2 °F | Btu/h per ft, pass 2 | Output, damper open Btu/h | Output / need | Delivered Btu/h |
| A-1 | 1 | 106 | A | 0 | 10 | 3.1 | 1836 | 121 | 241 | 125 | 120.223 | 236.335 | 2363.35 | 1.2872 | 1836 |
| A-1 | 2 | 105 | A | 0 | 9.25 | 3.1 | 1719.69 | 119.816 | 233.985 | 123.816 | 119.117 | 230.145 | 2128.84 | 1.2379 | 1719.69 |
| A-1 | 3 | 104 | A | 0 | 8.75 | 3.1 | 1752.92 | 118.706 | 227.883 | 122.706 | 118.063 | 224.345 | 1963.02 | 1.1199 | 1752.92 |
| A-1 | 4 | 103 | A | 0 | 10.5 | 3.1 | 1802.77 | 117.575 | 221.663 | 121.575 | 116.824 | 217.534 | 2284.1 | 1.267 | 1802.77 |
| A-1 | 5 | 102 | A | 0 | 10 | 3.1 | 1761.23 | 116.412 | 215.266 | 120.412 | 115.718 | 211.447 | 2114.47 | 1.2006 | 1761.23 |
| A-1 | 6 | 101 | A | 0 | 18 | 3.1 | 2907.69 | 115.276 | 209.017 | 119.276 | 114.062 | 202.341 | 3642.15 | 1.2526 | 2907.69 |
| A-2 | 1 | 107 | A | 0 | 9 | 3 | 1786.15 | 121 | 241 | 125 | 120.277 | 236.662 | 2129.96 | 1.1925 | 1786.15 |
| A-2 | 2 | 108 | A | 0 | 9.75 | 3 | 1761.23 | 119.809 | 233.951 | 123.809 | 119.049 | 229.769 | 2240.25 | 1.272 | 1761.23 |
| A-2 | 3 | 109 | A | 0 | 9.75 | 3 | 1794.46 | 118.635 | 227.493 | 122.635 | 117.896 | 223.427 | 2178.41 | 1.214 | 1794.46 |
| A-2 | 4 | 110 | A | 0 | 9.75 | 3 | 1777.85 | 117.439 | 220.913 | 121.439 | 116.721 | 216.964 | 2115.4 | 1.1899 | 1777.85 |
| A-2 | 5 | 111 | A | 0 | 11.5 | 3 | 1761.23 | 116.254 | 214.394 | 120.254 | 115.432 | 209.874 | 2413.55 | 1.3704 | 1761.23 |
| A-2 | 6 | 112 | A | 0 | 19.25 | 3 | 2957.54 | 115.079 | 207.937 | 119.079 | 113.745 | 200.598 | 3861.52 | 1.3057 | 2957.54 |
| A-3 | 1 | 113 | A | 0 | 8.75 | 2.9 | 1744.62 | 121 | 241 | 125 | 120.273 | 236.637 | 2070.57 | 1.1868 | 1744.62 |
| A-3 | 2 | 114 | A | 0 | 8.75 | 2.9 | 1786.15 | 119.797 | 233.882 | 123.797 | 119.091 | 230.001 | 2012.51 | 1.1267 | 1786.15 |
| A-3 | 3 | 115 | A | 0 | 11 | 2.9 | 1802.77 | 118.565 | 227.107 | 122.565 | 117.704 | 222.369 | 2446.06 | 1.3568 | 1802.77 |
| A-3 | 4 | 116 | A | 0 | 10.75 | 2.9 | 1819.38 | 117.322 | 220.269 | 121.322 | 116.505 | 215.779 | 2319.62 | 1.2749 | 1819.38 |
| A-3 | 5 | 117 | A | 0 | 9.75 | 2.9 | 1786.15 | 116.067 | 213.368 | 120.067 | 115.35 | 209.423 | 2041.87 | 1.1432 | 1786.15 |
| A-3 | 6 | 118 | A | 1 | 11.5 | 2.9 | 3015.69 | 114.835 | 373.351 | 118.835 | 113.355 | 358.546 | 4123.28 | 1.3673 | 3015.69 |
| A-4 | 1 | 206 | A | 0 | 13.25 | 3.2 | 2575.38 | 121 | 241 | 125 | 120.002 | 235.013 | 3113.92 | 1.2091 | 2575.38 |
| A-4 | 2 | 205 | A | 1 | 10 | 3.2 | 2575.38 | 119.39 | 418.904 | 123.39 | 118.081 | 405.813 | 4058.13 | 1.5757 | 2575.38 |
| A-4 | 3 | 204 | A | 0 | 15.25 | 3.2 | 2583.69 | 117.781 | 222.794 | 121.781 | 116.719 | 216.955 | 3308.56 | 1.2806 | 2583.69 |
| A-4 | 4 | 203 | A | 0 | 14.5 | 3.2 | 2600.31 | 116.166 | 213.913 | 120.166 | 115.197 | 208.582 | 3024.43 | 1.1631 | 2600.31 |
| A-4 | 5 | 202 | A | 0 | 15.25 | 3.2 | 2600.31 | 114.541 | 204.974 | 118.541 | 113.564 | 199.602 | 3043.93 | 1.1706 | 2600.31 |
| A-4 | 6 | 201 | A | 1 | 11.5 | 3.2 | 3539.08 | 112.916 | 354.156 | 116.916 | 111.643 | 341.428 | 3926.43 | 1.1094 | 3539.08 |
| A-5 | 1 | 207 | A | 0 | 13.5 | 3.1 | 2592 | 121 | 241 | 125 | 119.951 | 234.728 | 3168.82 | 1.2225 | 2592 |
| A-5 | 2 | 208 | A | 0 | 13.25 | 3.1 | 2666.77 | 119.328 | 231.303 | 123.328 | 118.339 | 225.865 | 2992.71 | 1.1222 | 2666.77 |
| A-5 | 3 | 209 | A | 0 | 13.75 | 3.1 | 2558.77 | 117.607 | 221.84 | 121.607 | 116.623 | 216.428 | 2975.89 | 1.163 | 2558.77 |
| A-5 | 4 | 210 | A | 0 | 15.25 | 3.1 | 2600.31 | 115.956 | 212.76 | 119.956 | 114.91 | 207.004 | 3156.81 | 1.214 | 2600.31 |
| A-5 | 5 | 211 | A | 0 | 15.25 | 3.1 | 2550.46 | 114.279 | 203.533 | 118.279 | 113.278 | 198.027 | 3019.91 | 1.1841 | 2550.46 |
| A-5 | 6 | 212 | A | 1 | 13 | 3.1 | 3456 | 112.633 | 351.334 | 116.633 | 111.16 | 336.6 | 4375.8 | 1.2661 | 3456 |
| A-6 | 1 | 213 | A | 0 | 12.75 | 2.8 | 2533.85 | 121 | 241 | 125 | 119.903 | 234.464 | 2989.42 | 1.1798 | 2533.85 |
| A-6 | 2 | 214 | A | 0 | 13.5 | 2.8 | 2608.62 | 119.19 | 230.546 | 123.19 | 118.079 | 224.432 | 3029.83 | 1.1615 | 2608.62 |
| A-6 | 3 | 215 | A | 0 | 14.25 | 2.8 | 2633.54 | 117.327 | 220.298 | 121.327 | 116.206 | 214.131 | 3051.37 | 1.1587 | 2633.54 |
| A-6 | 4 | 216 | A | 0 | 15.25 | 2.8 | 2550.46 | 115.446 | 209.951 | 119.446 | 114.302 | 203.662 | 3105.85 | 1.2178 | 2550.46 |
| A-6 | 5 | 217 | A | 0 | 15.25 | 2.8 | 2558.77 | 113.624 | 199.932 | 117.624 | 112.535 | 193.943 | 2957.63 | 1.1559 | 2558.77 |
| A-6 | 6 | 218 | A | 1 | 14.5 | 2.8 | 3505.85 | 111.796 | 342.963 | 115.796 | 110.02 | 325.202 | 4715.43 | 1.345 | 3505.85 |
| B-1 | 1 | 125 | B | 0 | 9.75 | 2.7 | 1794.46 | 121 | 241 | 125 | 120.13 | 235.778 | 2298.84 | 1.2811 | 1794.46 |
| B-1 | 2 | 124 | B | 0 | 9 | 2.7 | 1786.15 | 119.671 | 233.189 | 123.671 | 118.894 | 228.914 | 2060.23 | 1.1534 | 1786.15 |
| B-1 | 3 | 123 | B | 0 | 9.25 | 2.7 | 1794.46 | 118.348 | 225.912 | 122.348 | 117.574 | 221.655 | 2050.31 | 1.1426 | 1794.46 |
| B-1 | 4 | 122 | B | 0 | 11.75 | 2.7 | 1827.69 | 117.019 | 218.601 | 121.019 | 116.067 | 213.369 | 2507.09 | 1.3717 | 1827.69 |
| B-1 | 5 | 121 | B | 0 | 18 | 2.7 | 2965.85 | 115.665 | 211.155 | 119.665 | 114.257 | 203.413 | 3661.43 | 1.2345 | 2965.85 |
| B-2 | 1 | 126 | B | 0 | 9 | 2.6 | 1744.62 | 121 | 241 | 125 | 120.166 | 235.995 | 2123.95 | 1.2174 | 1744.62 |
| B-2 | 2 | 127 | B | 0 | 9 | 2.6 | 1761.23 | 119.658 | 233.119 | 123.658 | 118.851 | 228.681 | 2058.13 | 1.1686 | 1761.23 |
| B-2 | 3 | 128 | B | 0 | 9.25 | 2.6 | 1736.31 | 118.303 | 225.668 | 122.303 | 117.5 | 221.252 | 2046.58 | 1.1787 | 1736.31 |
| B-2 | 4 | 129 | B | 0 | 10.75 | 2.6 | 1769.54 | 116.968 | 218.322 | 120.968 | 116.065 | 213.357 | 2293.59 | 1.2961 | 1769.54 |
| B-2 | 5 | 130 | B | 0 | 18 | 2.6 | 2957.54 | 115.606 | 210.835 | 119.606 | 114.147 | 202.807 | 3650.53 | 1.2343 | 2957.54 |
| B-3 | 1 | 131 | B | 0 | 9.75 | 2.8 | 1811.08 | 121 | 241 | 125 | 120.161 | 235.965 | 2300.66 | 1.2703 | 1811.08 |
| B-3 | 2 | 132 | B | 0 | 8.75 | 2.8 | 1811.08 | 119.706 | 233.385 | 123.706 | 118.977 | 229.374 | 2007.02 | 1.1082 | 1811.08 |
| B-3 | 3 | 133 | B | 0 | 10.5 | 2.8 | 1752.92 | 118.413 | 226.27 | 122.413 | 117.564 | 221.603 | 2326.83 | 1.3274 | 1752.92 |

… (41 more rows and more columns in the original file)

**Sheet: L5 No windows**

| L5  Revised design if the windows are left out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Room upgrades in place. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Building supply water, °F |   |   |   | 125 |   | Rooms that cannot hold temperature |   |   |   |   | 65 |   |   |   |   |
| Outdoor, °F |   |   |   | 20 |   | Lowest output / need |   |   |   |   | 0.6493 |   |   |   |   |
| Room, °F |   |   |   | 74 |   | Room with the lowest |   |   |   |   | 132 |   |   |   |   |
| Windows ECM-1 done (1/0) |   |   |   | 0 |   | That room settles at, °F |   |   |   |   | 63.751 |   |   |   |   |
| C attic insulated (1/0) |   |   |   | 1 |   | Heat the rooms need, MBH |   |   |   |   | 295.189 |   |   |   |   |
| A and B attics insulated (1/0) |   |   |   | 0 |   | Heat the rooms get, MBH |   |   |   |   | 242.971 |   |   |   |   |
| Room upgrades done (1/0) |   |   |   | 1 |   | Rooms where average water is under 100°F (table floor) |   |   |   |   | 0 |   |   |   |   |
| Method: water enters the first room on the loop at the supply temperature. Each room takes what it needs, or all its baseboard can give, and the water leaves cooler by Btu/h ÷ (500 x gpm). Average water is corrected 1°F for each degree the room is above 70°F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loop | Order | Room | Wing | HL-75X? 1 = yes | Finned ft | gpm | Need Btu/h | Average water, pass 1 °F | Btu/h per ft, pass 1 | Entering water °F | Average water, pass 2 °F | Btu/h per ft, pass 2 | Output, damper open Btu/h | Output / need | Delivered Btu/h |
| A-1 | 1 | 106 | A | 0 | 10 | 3.1 | 3115.38 | 121 | 241 | 125 | 120.223 | 236.335 | 2363.35 | 0.7586 | 2363.35 |
| A-1 | 2 | 105 | A | 0 | 9.25 | 3.1 | 2857.85 | 119.475 | 232.114 | 123.475 | 118.783 | 228.305 | 2111.82 | 0.739 | 2111.82 |
| A-1 | 3 | 104 | A | 0 | 8.75 | 3.1 | 2907.69 | 118.113 | 224.62 | 122.113 | 117.479 | 221.133 | 1934.92 | 0.6654 | 1934.92 |
| A-1 | 4 | 103 | A | 0 | 10.5 | 3.1 | 2974.15 | 116.865 | 217.755 | 120.865 | 116.127 | 213.698 | 2243.83 | 0.7544 | 2243.83 |
| A-1 | 5 | 102 | A | 0 | 10 | 3.1 | 2916 | 115.417 | 209.793 | 119.417 | 114.74 | 206.07 | 2060.7 | 0.7067 | 2060.7 |
| A-1 | 6 | 101 | A | 0 | 18 | 3.1 | 4502.77 | 114.087 | 202.48 | 118.087 | 112.912 | 196.014 | 3528.25 | 0.7836 | 3528.25 |
| A-2 | 1 | 107 | A | 0 | 9 | 3 | 3040.62 | 121 | 241 | 125 | 120.277 | 236.662 | 2129.96 | 0.7005 | 2129.96 |
| A-2 | 2 | 108 | A | 0 | 9.75 | 3 | 2916 | 119.58 | 232.69 | 123.58 | 118.824 | 228.531 | 2228.18 | 0.7641 | 2228.18 |
| A-2 | 3 | 109 | A | 0 | 9.75 | 3 | 3048.92 | 118.095 | 224.52 | 122.095 | 117.365 | 220.507 | 2149.94 | 0.7051 | 2149.94 |
| A-2 | 4 | 110 | A | 0 | 9.75 | 3 | 2940.92 | 116.661 | 216.637 | 120.661 | 115.957 | 212.765 | 2074.46 | 0.7054 | 2074.46 |
| A-2 | 5 | 111 | A | 0 | 11.5 | 3 | 2916 | 115.278 | 209.031 | 119.278 | 114.477 | 204.624 | 2353.17 | 0.807 | 2353.17 |
| A-2 | 6 | 112 | A | 0 | 19.25 | 3 | 4660.62 | 113.71 | 200.402 | 117.71 | 112.424 | 193.33 | 3721.6 | 0.7985 | 3721.6 |
| A-3 | 1 | 113 | A | 0 | 8.75 | 2.9 | 2882.77 | 121 | 241 | 125 | 120.273 | 236.637 | 2070.57 | 0.7183 | 2070.57 |
| A-3 | 2 | 114 | A | 0 | 8.75 | 2.9 | 2940.92 | 119.572 | 232.646 | 123.572 | 118.87 | 228.785 | 2001.87 | 0.6807 | 2001.87 |
| A-3 | 3 | 115 | A | 0 | 11 | 2.9 | 3057.23 | 118.191 | 225.053 | 122.191 | 117.338 | 220.358 | 2423.93 | 0.7929 | 2423.93 |
| A-3 | 4 | 116 | A | 0 | 10.75 | 2.9 | 3090.46 | 116.52 | 215.859 | 120.52 | 115.72 | 211.458 | 2273.17 | 0.7355 | 2273.17 |
| A-3 | 5 | 117 | A | 0 | 9.75 | 2.9 | 2940.92 | 114.952 | 207.236 | 118.952 | 114.255 | 203.404 | 1983.19 | 0.6743 | 1983.19 |
| A-3 | 6 | 118 | A | 1 | 11.5 | 2.9 | 4752 | 113.584 | 360.843 | 117.584 | 112.153 | 346.534 | 3985.14 | 0.8386 | 3985.14 |
| A-4 | 1 | 206 | A | 0 | 13.25 | 3.2 | 3821.54 | 121 | 241 | 125 | 120.002 | 235.013 | 3113.92 | 0.8148 | 3113.92 |
| A-4 | 2 | 205 | A | 1 | 10 | 3.2 | 3846.46 | 119.054 | 415.538 | 123.054 | 117.755 | 402.553 | 4025.52 | 1.0466 | 3846.46 |
| A-4 | 3 | 204 | A | 0 | 15.25 | 3.2 | 3721.85 | 116.65 | 216.574 | 120.65 | 115.618 | 210.897 | 3216.18 | 0.8641 | 3216.18 |
| A-4 | 4 | 203 | A | 0 | 14.5 | 3.2 | 3755.08 | 114.64 | 205.518 | 118.64 | 113.708 | 200.396 | 2905.74 | 0.7738 | 2905.74 |
| A-4 | 5 | 202 | A | 0 | 15.25 | 3.2 | 3730.15 | 112.824 | 195.53 | 116.824 | 111.892 | 190.405 | 2903.67 | 0.7784 | 2903.67 |
| A-4 | 6 | 201 | A | 1 | 11.5 | 3.2 | 5250.46 | 111.009 | 335.088 | 115.009 | 109.805 | 323.143 | 3716.15 | 0.7078 | 3716.15 |
| A-5 | 1 | 207 | A | 0 | 13.5 | 3.1 | 3763.38 | 121 | 241 | 125 | 119.951 | 234.728 | 3168.82 | 0.842 | 3168.82 |
| A-5 | 2 | 208 | A | 0 | 13.25 | 3.1 | 3937.85 | 118.956 | 229.256 | 122.956 | 117.976 | 223.866 | 2966.23 | 0.7533 | 2966.23 |
| A-5 | 3 | 209 | A | 0 | 13.75 | 3.1 | 3721.85 | 117.042 | 218.731 | 121.042 | 116.072 | 213.394 | 2934.17 | 0.7884 | 2934.17 |
| A-5 | 4 | 210 | A | 0 | 15.25 | 3.1 | 3755.08 | 115.149 | 208.319 | 119.149 | 114.124 | 202.683 | 3090.91 | 0.8231 | 3090.91 |
| A-5 | 5 | 211 | A | 0 | 15.25 | 3.1 | 3796.62 | 113.155 | 197.351 | 117.155 | 112.184 | 192.012 | 2928.18 | 0.7713 | 2928.18 |
| A-5 | 6 | 212 | A | 1 | 13 | 3.1 | 5092.62 | 111.266 | 337.656 | 115.266 | 109.85 | 323.572 | 4206.43 | 0.826 | 4206.43 |
| A-6 | 1 | 213 | A | 0 | 12.75 | 2.8 | 3680.31 | 121 | 241 | 125 | 119.903 | 234.464 | 2989.42 | 0.8123 | 2989.42 |
| A-6 | 2 | 214 | A | 0 | 13.5 | 2.8 | 3879.69 | 118.865 | 228.756 | 122.865 | 117.762 | 222.69 | 3006.31 | 0.7749 | 3006.31 |
| A-6 | 3 | 215 | A | 0 | 14.25 | 2.8 | 3888 | 116.717 | 216.945 | 120.717 | 115.613 | 210.873 | 3004.94 | 0.7729 | 3004.94 |
| A-6 | 4 | 216 | A | 0 | 15.25 | 2.8 | 3696.92 | 114.571 | 205.14 | 118.571 | 113.454 | 198.995 | 3034.68 | 0.8209 | 3034.68 |
| A-6 | 5 | 217 | A | 0 | 15.25 | 2.8 | 3730.15 | 112.403 | 193.218 | 116.403 | 111.351 | 187.43 | 2858.31 | 0.7663 | 2858.31 |
| A-6 | 6 | 218 | A | 1 | 14.5 | 2.8 | 5250.46 | 110.362 | 328.617 | 114.362 | 108.66 | 312.269 | 4527.9 | 0.8624 | 4527.9 |
| B-1 | 1 | 125 | B | 0 | 9.75 | 2.7 | 2957.54 | 121 | 241 | 125 | 120.13 | 235.778 | 2298.84 | 0.7773 | 2298.84 |
| B-1 | 2 | 124 | B | 0 | 9 | 2.7 | 3040.62 | 119.297 | 231.134 | 123.297 | 118.527 | 226.897 | 2042.07 | 0.6716 | 2042.07 |
| B-1 | 3 | 123 | B | 0 | 9.25 | 2.7 | 2965.85 | 117.784 | 222.815 | 121.784 | 117.021 | 218.616 | 2022.2 | 0.6818 | 2022.2 |
| B-1 | 4 | 122 | B | 0 | 11.75 | 2.7 | 3107.08 | 116.287 | 214.576 | 120.287 | 115.353 | 209.44 | 2460.92 | 0.792 | 2460.92 |
| B-1 | 5 | 121 | B | 0 | 18 | 2.7 | 4594.15 | 114.464 | 204.55 | 118.464 | 113.1 | 197.05 | 3546.9 | 0.772 | 3546.9 |
| B-2 | 1 | 126 | B | 0 | 9 | 2.6 | 2874.46 | 121 | 241 | 125 | 120.166 | 235.995 | 2123.95 | 0.7389 | 2123.95 |
| B-2 | 2 | 127 | B | 0 | 9 | 2.6 | 2999.08 | 119.366 | 231.514 | 123.366 | 118.565 | 227.106 | 2043.96 | 0.6815 | 2043.96 |
| B-2 | 3 | 128 | B | 0 | 9.25 | 2.6 | 2874.46 | 117.794 | 222.867 | 121.794 | 117.001 | 218.506 | 2021.18 | 0.7031 | 2021.18 |
| B-2 | 4 | 129 | B | 0 | 10.75 | 2.6 | 2932.62 | 116.239 | 214.315 | 120.239 | 115.353 | 209.442 | 2251.5 | 0.7677 | 2251.5 |
| B-2 | 5 | 130 | B | 0 | 18 | 2.6 | 4685.54 | 114.507 | 204.79 | 118.507 | 113.09 | 196.992 | 3545.86 | 0.7568 | 3545.86 |
| B-3 | 1 | 131 | B | 0 | 9.75 | 2.8 | 3082.15 | 121 | 241 | 125 | 120.161 | 235.965 | 2300.66 | 0.7464 | 2300.66 |
| B-3 | 2 | 132 | B | 0 | 8.75 | 2.8 | 3065.54 | 119.357 | 231.462 | 123.357 | 118.633 | 227.483 | 1990.48 | 0.6493 | 1990.48 |
| B-3 | 3 | 133 | B | 0 | 10.5 | 2.8 | 2907.69 | 117.935 | 223.642 | 121.935 | 117.096 | 219.029 | 2299.81 | 0.7909 | 2299.81 |

… (41 more rows and more columns in the original file)

… (14 more sheets in the original file: L6 No C attic, L7 What-if, Air coils, ERV, Plant, Hours, Interactions, Options, Boiler mode, Layout, Attic, Electrical, Hot water, Meter)

## Stone\_Mountain\_Manor\_feasibility\_memo.docx

[Open the file](output/Stone_Mountain_Manor_feasibility_memo.docx) · Word document, 120 KB

**Memo**

Kish Valley Rural Electric Cooperative, Energy Services

**To** Logan Guzman

**From** \[reviewer name\]

**Copy** Cheryl Jordan, Jose Hawkins, Brittany Wheeler

**Date** December 12, 2026

**Subject** Stone Mountain Manor: will Sevenmile proposal 26-118 work?

#### The short answer

**The five measures will not work as the set Sevenmile proposed. A smaller version will, and it keeps the boilers.**

As proposed, the heat pumps could not keep residents warm in the coldest weather. With the boilers gone, the Manor would also have no heat in a power outage.

In the version that works, four heat pumps heat the whole building by themselves down to **20°F** outdoors. Below 20°F, and whenever the power is out, the existing oil boilers do the heating. Last year it was colder than 20°F for 529 hours, about 6% of the year.

| **Measure**                         | **Will it work?**                        | **In plain terms**                                                                                                |
|-------------------------------------|------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| 1\. Windows, A and B wings          | **Yes, as proposed**                     | Do these first. The heat pumps depend on them.                                                                    |
| 2\. Attic insulation                | **C wing: yes. A and B wings: no**       | Sprinkler pipes full of water hang in the A and B attics. More insulation would let those attics freeze.          |
| 3\. Energy recovery on corridor air | **Yes, with changes**                    | Kitchen, dishwasher and dryer exhaust can't go through it. It will recover about 48% of the heat, not 70%.        |
| 4\. Heat pump plant                 | **Not as drawn. Yes, with changes**      | Four heat pumps, not six. New baseboard in ten resident rooms. Boilers, oil tank and generator connection stay.   |
| 5\. Hot water from the same plant   | **Not as proposed. Only as a preheater** | 120°F storage is too cool for the laundry and for safe storage in a nursing facility. The oil water heaters stay. |

##### What this means for the January 14 vote

The board should not approve proposal 26-118 as written. It can approve the project if Sevenmile revises the proposal to match this memo. The revised version:

- needs no larger electric service, no new generator and no sprinkler changes (Sevenmile must confirm the same for the fire alarm);

- takes ten resident rooms out of use for more than a day each, within the twelve Harold Pruitt can free up next summer;

- keeps today's co-op transformer. The six-unit version would need a new one, which could not arrive before February 2028.

The heat pumps should not take over until the windows, C attic, energy recovery unit and ten rooms are finished. If any of that runs late, the boilers simply carry the building as they do now.

The co-op's incentive reservation should be made for the revised version, not for the application as filed.

#### The heat pump plant that will work

| **Item**                         | **As drawn on M-1**                 | **Version that works**                        |
|----------------------------------|-------------------------------------|-----------------------------------------------|
| Heat pump modules                | Six AWX-20                          | **Four AWX-20**                               |
| Water temperature                | 130°F glycol, 125°F to the building | **Same: 130°F glycol, 125°F to the building** |
| Heats the building alone down to | Claimed 5°F                         | **20°F** (calculated crossing 19.6°F)         |
| Below that, and in an outage     | Nothing                             | **One existing boiler; second on standby**    |
| Exchanger HX-1 and pump P-3      | 655 MBH, 140 gpm                    | Same. Large enough for four modules           |
| Buffer tank                      | One 500 gal, 42 in. diameter        | Two 250 gal, 36 in. or less over insulation   |
| Equipment location               | Where boiler B-2 stands             | Old incinerator room                          |

**Why 20°F.** At 20°F the building needs 551 MBH (thousand Btu per hour) and four modules deliver 559, after the maker's deductions for defrost and glycol. Colder than that, the need rises while the output falls. The margin is thin, so the controls should also start a boiler if building water stays 3°F under its setpoint for 15 minutes.

(picture)

Building need and heat pump output in the revised version, with measures 1 to 3 and the room work done.

**Why four.** A fifth module would reach about 12°F by output, but it puts the transformer at 133% of nameplate against a 125% limit and the 1,200 A main over its limit. The board has ruled out a bigger service.

**Why 125°F water.** At 115°F the dining and kitchen air handler falls short at 23°F. Hotter than 125°F, the modules can't run below 30°F outdoors.

##### What happens below 20°F

- **Full changeover.** Heat pumps stop, HX-1 is valved off and one boiler takes the whole load. The two can't share the work: boiler water comes back hotter than the heat pumps can accept.

- **Boiler water can run cooler than today.** Start at 150°F at 20°F outdoors, rising to 165°F at 5°F. With the ten rooms fixed, Harold should no longer need 190°F. The worst-case need is 907 MBH at 5°F; one boiler makes 1,390.

- **Return to heat pumps at 24°F,** so the plant does not switch back and forth. Add a bypass that protects the cast iron boilers from cool return water.

- **Power outage.** The generator and ATS-2 bring back one boiler in about a minute, as now. All heat pump modules are locked out on generator power.

##### What has to be done in the building first

1.  **Windows in all 66 A and B rooms.** Same-day work, May to July 2027.

2.  **C wing attic to R-49.** Leave A and B alone, including air sealing.

3.  **Energy recovery unit running** on exhaust fans EF-1 to EF-8.

4.  **Ten rooms refitted with HL-75X high-output baseboard,** May to September 2027. All ten are resident rooms. Two of Harold's twelve stay in reserve.

5.  **Damper check.** Rooms that are throttled back now need their dampers opened for 125°F water. The zone valves then do the controlling.

| **Room**             | **201** | **221** | **164** | **212** | **218** | **118** | **153** | **230** | **135** | **205** |
|----------------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| Present baseboard, % | 63      | 68      | 69      | 71      | 76      | 77      | 81      | 82      | 84      | 88      |
| With HL-75X, %       | 111     | 121     | 123     | 127     | 135     | 137     | 143     | 144     | 149     | 158     |

Heat each room can get as a share of what it needs, at 20°F outdoors with 125°F water, after the windows and C attic are done. Nine of the ten are corner rooms at the end of their pipe loop, with fin cut out for closets, doors or sleeves. Without new baseboard, 201 would settle near 64°F. The other 80 rooms have at least 10% to spare.

##### How this stays inside Harold Pruitt's limits

| **What Harold told Joshua on December 3**          | **How the version that works meets it**                                                         |
|----------------------------------------------------|-------------------------------------------------------------------------------------------------|
| 74°F in all three wings, day and night             | Every room is figured at 74°F                                                                   |
| No bigger electric service and no second one       | 1,155 A by the code method on the 1,200 A main                                                  |
| Fire alarm and sprinkler job stays closed          | No work in the A and B attics; new duct stays on the roof. Sevenmile to confirm no alarm change |
| Twelve rooms between May and the end of September  | Ten rooms                                                                                       |
| No new generator; heat must come back in an outage | Boilers stay on ATS-2; heat pumps stay off on generator power                                   |
| Old incinerator room is available                  | Exchanger, pumps and buffer tanks go there                                                      |

#### Why the plant as drawn won't work

- **It leaves no heat in an outage.** M-1 connects no heat pump to the generator. Adding them would not help: 92 kW of building load plus 130 kW for six modules is 222 kW on a 150 kW generator. The Manor kept everyone in place through a 31-hour outage in January 2024.

- **The water is too cool in the coldest weather.** Below 10°F outdoors the modules can make only 120°F, so the building gets 115°F. At 5°F, 66 of 90 rooms could not hold 74°F, and room 164 would settle near 53°F.

- **Output is overstated.** The 1,368 MBH in the proposal is the rating at 47°F outdoors. At 5°F, six modules make 706 MBH, and HX-1 can pass only 655. Sevenmile's own load, corrected for 74°F rooms and the real energy recovery, is at least 677 MBH before any hot water.

- **The baseboard is overstated.** The 1,293 ft is sheet metal enclosure. Finned length is 1,126 ft. Average water at 20°F outdoors is about 120°F, not 130°F, and 4°F less counts because rooms are held at 74°F.

- **The electrical check used kW.** Breakers and transformers are sized in amps and kVA. On that basis six modules overload both.

- **It doesn't fit.** The 42 in. buffer tank can't pass the 42 in. boiler room door.

My room-by-room model was tested against February 26, when it was 4°F with 190°F water. It puts room 201 at 71.7°F (Harold saw 72) and the boiler load within 1% of the firing time he reported.

#### The other four measures

##### 1. Windows: works as proposed

The new windows cut room heat loss enough for 125°F water to work in 80 of 90 rooms. Survey the 1974 openings for asbestos and lead paint before removal; Sevenmile's price excludes asbestos abatement.

##### 2. Attic insulation: C wing only

Uninsulated, water-filled sprinkler mains run the length of the A and B attics. Heat leaking through the thin ceiling insulation keeps them from freezing: the loggers never read below 43°F there, with 8°F outdoors. With R-49, I calculate about **21°F in those attics at 5°F outdoors**, and below freezing whenever it is under about 19°F outdoors (roughly 470 to 500 hours last year). Wet pipe should be kept at 40°F or warmer.

Pipe insulation only delays freezing. A dry system or heat trace would reopen the sprinkler job the state signed off. Leaving A and B alone costs the heat pump plant only about 1°F of range. The C attic has no water pipe, so R-49 is fine there if the corridor supply duct and bath exhaust risers are covered and the soffit vents stay open.

##### 3. Energy recovery: works with changes

Connect only the eight toilet, tub and utility fans, EF-1 to EF-8: 3,200 cfm around the clock. The range hood (grease), dish machine (moisture) and dryers (lint) must keep their own ducts. With 3,200 cfm leaving against 5,400 coming in, the maker's table gives 48% recovery. Frost control cuts that below 10°F, when the boilers are already on.

Before ordering: an engineer must check the C roof for the 3,480 lb unit, and Sevenmile must confirm in writing that it needs no change to the fire alarm. Add a bypass so AHU-1 can run without the unit in an outage.

##### 5. Hot water: preheat only

The laundry takes 140°F water straight from the tanks, so a 120°F tank can't serve it. Storage at 120°F also invites Legionella; 140°F or hotter is the usual floor in a nursing facility. The plant can't make that: its best building water is 125°F in winter and 135°F in mild weather. Below 10°F it would send 115°F water to a 120°F tank.

What works: keep both oil water heaters at 145°F. Warm the cold water to about 105°F on the way in, through a double-wall exchanger fed from the glycol buffer tanks, with no warm storage tank. Run it only at 30°F outdoors and above, with space heat first. It can be left out without affecting anything else.

#### How the five affect each other

Sevenmile is right that the measures belong together, but the chain is tighter than the proposal shows. Each row takes one piece out of the version that works.

| **Left out**            | **Heat pumps alone reach**  | **What goes wrong**                                                                      |
|-------------------------|-----------------------------|------------------------------------------------------------------------------------------|
| Nothing                 | **20°F**                    | All 90 rooms hold 74°F                                                                   |
| Windows                 | 24°F                        | 65 rooms are short at 20°F, even with the ten refitted                                   |
| C attic                 | 21°F                        | 21 C wing rooms are short at 20°F                                                        |
| Energy recovery         | 33°F                        | The corridor air handler's one-row coil can't reach 72°F with 125°F water                |
| Ten-room baseboard work | 20°F, but not in every room | Ten rooms are short, the worst at 63% of need                                            |
| Boilers                 | Not workable                | No heat below 20°F or in an outage, and the A and B sprinkler pipes would be at risk too |

Two effects run the other way. Insulating the A and B attics would damage the sprinklers. Putting all the hot water on the plant, about 70 MBH on average, would use up the margin at 20°F nearly nine times over.

#### For Jose Hawkins: the transformer can stay

**PT-3317 (300 kVA) can stay for the four-module version, if the controls limit how many modules run in each season.** This uses EP-12: highest metered 15-minute kVA plus running amps at 208 V for all new equipment. No credit is taken for the fans being replaced.

| **Season**              | **Highest metered kVA** | **Modules allowed** | **Forecast kVA** | **% of nameplate** | **Limit** |
|-------------------------|-------------------------|---------------------|------------------|--------------------|-----------|
| November to March       | 207.2 (Feb 27)          | 4                   | 364.2            | 121%               | 125%      |
| April, October          | 177.5 (Apr 13)          | 3                   | 300.2            | 100%               | 110%      |
| May to September        | 200.9 (Jul 25)          | 2                   | 289.3            | 96%                | 105%      |
| **As proposed, winter** | 207.2                   | 6                   | 431.5            | **144%**           | 125%      |

Each module is 34.3 kVA. The forecast also includes 19.8 kVA for the recovery unit fans, glycol pump and preheat pump, from code-table motor amps because the submittals give only horsepower. About 11 kVA of room is left in winter. With three modules in April and October the boilers take over at 28°F, not 20°F (9 hours last year). Two modules cover anything seen from May to September.

Six modules, or even five, would need the 500 kVA unit. Ordered January 15 at 58 weeks, it would arrive about **February 25, 2028**, after Sevenmile's October 2027 start. The member's 1,200 A main carries four modules at 1,155 A by the code method; five would be 1,250 A.

#### What Sevenmile needs to change or confirm

- **Reissue M-1** with four modules, both boilers, breeching, oil tank, reset controller and water heaters kept; isolation valves at HX-1; new equipment in the old incinerator room; and the seasonal module limits, 20°F changeover and generator lockout written into the controls.

- **Add to the scope:** ten rooms of baseboard, the boiler bypass and the AHU-1 bypass.

- **Remove from the scope:** A and B attic work including air sealing, boiler and tank removal, and the two 400 gal tanks.

- **Confirm:** motor nameplate amps, C roof framing, sound at the nearest bedroom windows, and the asbestos and lead survey.

- **Prove it before relying on it.** On a day near 20°F, hold 125°F building water for several hours and log all ten refitted rooms plus 104, 132 and 145, which have the least to spare.

I used Sevenmile's room heat losses as given, apart from the 74°F correction. Cold water temperature and peak hot water use are assumed, not measured. The full list, and a line-by-line comparison with file 26-118, are in the workbook.
