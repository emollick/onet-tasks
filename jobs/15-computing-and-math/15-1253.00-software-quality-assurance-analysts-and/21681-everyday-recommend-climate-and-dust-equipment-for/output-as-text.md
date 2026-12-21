# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TR-2614\_batch\_room\_sizing\_sheet.xlsx

[Open the file](output/TR-2614_batch_room_sizing_sheet.xlsx) · Excel workbook, 143 KB

**Sheet: Summary**

| TR-2614 Volga Valley Plant 2: batch room sizing sheet |   |   |   |   |
|---|---|---|---|---|
| Job file copy. Method: TRBS Site Prep Guide, rev 5. Blue = typed in from a source document. Black = formula. |   |   |   |   |
| Question | Answer | Limit or need | Result | In plain words |
| Heat load, busiest hot afternoon, BTU/h | 12332.2 |   |   | Room, glass, people, our hardware, and the new plug-in units |
| Cooling unit | C-4 | 14,799 to 17,265 | OK | 15,000 BTU/h ductless. 12,000 is short, 18,000 is too big |
| August readings over 60 % RH | 0.5298 | 0.35 | Over | Over 35 % and 192 sq ft puts us in the 45 pint box |
| Dehumidifier | H-3 | 45 pints | OK | 50 pint with pump and MERV 8 filter |
| Dust, plant running, door closed, mg/m3 | 0.2889 | 0.1 | Over | As the room runs today with the door shut |
| Dust with the window unit opening taped over | 0.156 | 0.1 | Over | Closing the hole takes out almost half. The air cleaner does the rest |
| Air cleaner and speed | A-2 medium | 153.6 CFM | OK | 225 CFM, 8.8 air changes, 52 dBA. Low speed is just short |
| Plug-in load on old window unit circuit, A | 6.2 | 16 | OK | No new 120 V circuit needed for capacity |
| Total before tax | 7396 | 8500 | OK | Equipment, install and first-year filters |
| Last day Driftless can get the order | 2026-05-26 |   |   | C-4 takes 10 working days. Nothing to spare if it is ordered that day |
| Scott, please check |   |   |   |   |
| 1.  Is there an outlet near the fridge for the air cleaner? The old window unit outlet is across the doorway from free spot A. If not, E-2 adds \$310. |   |   |   |   |
| 2.  Does the 20 ft pump hose reach from free spot B to the north sleeve without passing over the I/O cabinet or rack? About 18 ft by the sketch. |   |   |   |   |
| 3.  C-4 clears the load + 20 % line by only about 200 BTU/h. Anything else that plugs in and stays on in that room needs to go through the Load sheet first. |   |   |   |   |
| 4.  Dust is proved only by the meter. Repeat the operator chair reading after install, plant running, door closed, air cleaner on medium. |   |   |   |   |
| 5.  M-1 alarms go at 80 F and 60 % RH. For the proving run it has to use its plug adapter and on-board log, because our switch is not in the room until June 15. |   |   |   |   |
| Sheets |   |   |   |   |
| Load | heat load, cooling unit, what-ifs |   |   |   |
| Humidity | logger results, dehumidifier |   |   |   |
| Dust | meter results, air cleaner |   |   |   |
| Power and fit | circuits, space, noise |   |   |   |
| Purchase | list, filters, budget, not buying |   |   |   |
| Schedule | last order day |   |   |   |
| Guide, Price sheet | source numbers |   |   |   |
| Logger data, Dust data | raw readings |   |   |   |

**Sheet: Load**

| Heat load and cooling size |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Guide section 2. Busiest hot afternoon, everything running. |   |   |   |   |   |   |
| Room |   |   |   |   |   |   |
| Length, ft | 16 |   |   |   |   |   |
| Width, ft | 12 |   |   |   |   |   |
| Ceiling, ft | 8 |   |   |   |   |   |
| Floor area, sq ft | 192 |   |   |   |   |   |
| Volume, cu ft | 1536 |   |   |   |   |   |
| Heat |   |   |   |   |   |   |
| Source | Quantity | Each | Amount | Factor | BTU/h | Where it comes from |
| Floor area, insulated stud | 192 |   | 192 | 20 | 3840 | Survey: 2x6 stud, batts, insulated ceiling |
| West window | 12 |   | 12 | 150 | 1800 | Survey: 4 x 3 ft, no shade |
| North window | 4 |   | 4 | 40 | 160 | Survey: 2 x 2 ft |
| People | 2 |   | 2 | 400 | 800 | Survey: operator plus one driver at a time |
| LED wraps | 2 | 40 | 80 | 3.41 | 272.8 | Survey: on all day |
| Aggregate moisture meter display | 1 | 40 | 40 | 3.41 | 136.4 | Survey: clamp meter |
| Two-way radio base | 1 | 25 | 25 | 3.41 | 85.25 | Survey: clamp meter |
| Mini fridge, average | 1 | 90 | 90 | 3.41 | 306.9 | Survey: clamp meter |
| Batch server, tower, mirrored drives | 1 | 185 | 185 | 3.41 | 630.85 | Hardware list line 1, bench watts |
| Operator workstation | 1 | 120 | 120 | 3.41 | 409.2 | Hardware list line 2, bench watts |
| Monitor, 27 in | 2 | 32 | 64 | 3.41 | 218.24 | Hardware list line 3, bench watts |
| Camera display, 43 in | 1 | 75 | 75 | 3.41 | 255.75 | Hardware list line 4, bench watts. On during plant hours |
| I/O cabinet: PLC, relays, 24 V supplies | 1 | 140 | 140 | 3.41 | 477.4 | Hardware list line 5, bench watts. Cabinet sheds its heat to the room |
| UPS, 1500 VA line-interactive | 1 | 65 | 65 | 3.41 | 221.65 | Hardware list line 6, bench watts. Losses only |
| Managed PoE switch + firewall | 1 | 45 | 45 | 3.41 | 153.45 | Hardware list line 7, bench watts. Left whole, though some of it may be yard camera power |
| Video recorder, 8 ch | 1 | 60 | 60 | 3.41 | 204.6 | Hardware list line 8, bench watts |
| Ticket printer, dot matrix, 3-part | 1 | 30 | 30 | 3.41 | 102.3 | Hardware list line 9, bench watts |
| Dehumidifier, H-3 | 1 | 540 | 540 | 3.41 | 1841.4 | Humidity sheet. Running watts, guide section 2 |
| Air cleaner, A-2 medium | 1 | 120 | 120 | 3.41 | 409.2 | Dust sheet, at the speed it will run |
| Temperature and humidity monitor, M-1 | 1 | 2 | 2 | 3.41 | 6.82 | Price sheet |
| Electric total |   |   | 1681 |   | 5732.21 | For information, already in the rows above |
| Load |   |   |   |   | 12332.2 |   |
| Smallest size allowed: load + 20 % |   |   |   |   | 14798.7 |   |
| Largest size allowed: 1.4 x load |   |   |   |   | 17265.1 |   |
| Left out on purpose: electric baseboard (guide says so); yard cameras and moisture probes (hardware lines 10 and 11, outside); old batch PC, monitor and relay panel (coming out); the reporting client (software, Fayette). |   |   |   |   |   |   |
| Units on the price sheet |   |   |   |   |   |   |
| Item | BTU/h | Big enough | Not too big | Room air only, no opening to yard | Price in place | Why or why not |
| C-1 | 12000 | No | Yes | No | 589 | Short, and it keeps a hole open 20 ft from the fill pipe. In place = the unit in the old opening, no install price given |
| C-2 | 10000 | No | Yes | No | 649 | Blows room air outside, which pulls plant air in. Short. SACC rating used |
| C-3 | 12000 | No | Yes | Yes | 3970 | Short of the load even before the 20 % |
| C-4 | 15000 | Yes | Yes | Yes | 4280 | Fits between the two limits |
| C-5 | 18000 | Yes | No | Yes | 4550 | Past 1.4 x load. Would short-cycle and leave the room damp |
| Unit that passes all three | C-4 |   |   |   |   |   |
| Its rating over the load | 1.2163 |   |   |   |   |   |
| BTU/h to spare above load + 20 % | 201.348 |   |   |   |   |   |
| What if |   |   |   |   |   |   |
| Case | Load | Load + 20 % | 1.4 x load | Size that fits |   | What it tells us |
| Carl's idea: no dehumidifier or air cleaner added | 10081.6 | 12097.9 | 14114.3 | None |   | Even a bare room needs slightly more than a 12,000 once the 20 % is on |
| Air cleaner left on high (160 W) | 12468.6 | 14962.3 | 17456.1 | C-4 |   | C-4 still passes |
| Four people in the room | 13132.2 | 15758.7 | 18385.1 | C-5 |   | Over C-4 with the full 20 %, but the bare load is still covered |
| P-1 fresh-air fan instead of the air cleaner | 16812.9 | 20175.4 | 23538 | None |   | Needs more than the biggest unit on the sheet |
| P-1 fresh-air fan as well as the air cleaner | 17222.1 | 20666.5 | 24110.9 | None |   | Same, worse |

**Sheet: Humidity**

| Logger results and dehumidifier size |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Guide section 3. All counts read straight from the Logger data sheet. |   |   |   |   |   |   |   |   |
| Logger results, room |   |   |   |   |   |   |   |   |
| Result | Value | Share |   |   |   |   |   |   |
| Room readings in the file | 2016 |   |   |   |   |   |   |   |
| Days covered | 21 |   |   |   |   |   |   |   |
| Readings over 60 % RH | 1068 | 0.5298 |   |   |   |   |   |   |
| Readings over 80 F | 857 | 0.4251 |   |   |   |   |   |   |
| Readings inside both limits | 216 | 0.1071 |   |   |   |   |   |   |
| Midnight to 8 AM readings over 60 % RH | 657 | 0.9777 |   |   |   |   |   |   |
| Readings over 80 % RH (server, workstation limit) | 100 | 0.0496 |   |   |   |   |   |   |
| Highest room temperature, F | 95.3 |   |   |   |   |   |   |   |
| Highest room RH, % | 85.1 |   |   |   |   |   |   |   |
| Outside readings missing (battery change 8/13) | 7 |   |   |   |   |   |   |   |
| The outside gap does not touch the room channels, so all room readings count. The room probe sat above the old PC, which reads a little warm and so a little dry. The real room was, if anything, damper than this. |   |   |   |   |   |   |   |   |
| Size needed |   |   |   |   |   |   |   |   |
| Floor area, sq ft | 192 |   |   |   |   |   |   |   |
| Share over 60 % RH | 0.5298 |   |   |   |   |   |   |   |
| Size needed, AHAM pints per day | 45 |   |   |   |   |   |   |   |
| Units on the price sheet |   |   |   |   |   |   |   |   |
| Item | AHAM pints | Watts | Amps | Price | Big enough | Drains itself (pump) | MERV 8 inlet filter | Why not |
| H-1 | 30 | 370 | 3.4 | 249 | No | No | No | Too small, mesh filter, no pump |
| H-2 | 50 | 545 | 4.9 | 329 | Yes | No | No | Mesh filter. Gravity hose would have to cross the room to the north wall |
| H-3 | 50 | 540 | 4.8 | 1145 | Yes | Yes | Yes |   |
| H-4 | 70 | 690 | 6.2 | 1395 | Yes | Yes | Yes | Bigger than needed, \$250 more and 150 W more heat |
| Smallest unit that passes all three | H-3 |   |   |   |   |   |   |   |
| Its running watts (goes to Load) | 540 |   |   |   |   |   |   |   |
| Its amps (goes to Power and fit) | 4.8 |   |   |   |   |   |   |   |
| Average by hour of day |   |   |   |   |   |   |   |   |
| Hour starting | Room temp F | Room RH % | Outside temp F | Outside RH % | Share over 60 % RH | Share over 80 F | Limit, F | Limit, % RH |
| 0 | 78.0607 | 63.8762 | 71.9631 | 78.1643 | 0.8214 | 0.3095 | 80 | 60 |
| 1 | 76.2167 | 67.944 | 70.0024 | 83.6476 | 1 | 0.1905 | 80 | 60 |
| 2 | 74.5976 | 71.6464 | 68.4762 | 87.7845 | 1 | 0.0357 | 80 | 60 |
| 3 | 73.3167 | 74.4155 | 67.044 | 91.7119 | 1 | 0 | 80 | 60 |
| 4 | 72.2262 | 76.8774 | 66.1357 | 94.0786 | 1 | 0 | 80 | 60 |
| 5 | 71.5857 | 78.0536 | 65.8357 | 94.2893 | 1 | 0 | 80 | 60 |
| 6 | 71.7917 | 77.281 | 66.1988 | 93.7905 | 1 | 0 | 80 | 60 |
| 7 | 72.2512 | 76.1893 | 67.6774 | 89.6833 | 1 | 0 | 80 | 60 |
| 8 | 72.9345 | 74.0774 | 69.8631 | 82.731 | 1 | 0 | 80 | 60 |
| 9 | 73.9738 | 71.0024 | 72.7561 | 75.35 | 0.9762 | 0.0357 | 80 | 60 |
| 10 | 75.2179 | 67.4988 | 76.1287 | 67.6787 | 0.881 | 0.0476 | 80 | 60 |
| 11 | 76.7357 | 63.5774 | 79.2976 | 60.6747 | 0.75 | 0.0833 | 80 | 60 |
| 12 | 78.5286 | 59.444 | 82.0119 | 55.3702 | 0.4643 | 0.2738 | 80 | 60 |
| 13 | 81.0333 | 54.4226 | 84.406 | 50.9726 | 0.1429 | 0.5714 | 80 | 60 |
| 14 | 83.7488 | 49.5583 | 85.7464 | 48.7107 | 0 | 0.8452 | 80 | 60 |
| 15 | 85.9488 | 46.0024 | 86.4452 | 47.756 | 0 | 0.9881 | 80 | 60 |
| 16 | 87.5536 | 44.0095 | 86.3905 | 47.9202 | 0 | 1 | 80 | 60 |
| 17 | 88.5845 | 43.569 | 85.6262 | 49.0476 | 0 | 1 | 80 | 60 |
| 18 | 88.3917 | 44.3607 | 84.5702 | 50.6893 | 0 | 1 | 80 | 60 |
| 19 | 87.2202 | 46.3488 | 83.1381 | 53.7333 | 0 | 1 | 80 | 60 |
| 20 | 85.2595 | 49.7012 | 81.3655 | 56.9583 | 0 | 0.9167 | 80 | 60 |
| 21 | 83.331 | 53.2726 | 79.0024 | 61.6024 | 0 | 0.8095 | 80 | 60 |
| 22 | 81.5036 | 56.5071 | 76.3964 | 66.7702 | 0.1786 | 0.619 | 80 | 60 |
| 23 | 79.619 | 60.2655 | 74.031 | 72.5964 | 0.5 | 0.4762 | 80 | 60 |
| Day by day |   |   |   |   |   |   |   |   |
| Date | Highest room F | Lowest room F | Highest RH % | Lowest RH % | Share over 60 % RH | Share over 80 F |   |   |
| 2025-08-04 | 87 | 69 | 77.7 | 43.2 | 0.4688 | 0.3646 |   |   |
| 2025-08-05 | 89.5 | 70.8 | 81.6 | 45.1 | 0.5938 | 0.4479 |   |   |
| 2025-08-06 | 91.6 | 73.6 | 81 | 45.3 | 0.5625 | 0.5 |   |   |
| 2025-08-07 | 93.6 | 73.8 | 82.3 | 44.1 | 0.5833 | 0.5729 |   |   |

… (17 more rows in the original file)

(1 chart on this sheet)

**Sheet: Dust**

| Dust results and air cleaner size |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Guide section 4. Averages read straight from the Dust data sheet. |   |   |   |   |   |   |   |   |
| Meter results, PM10 mg/m3 |   |   |   |   |   |   |   |   |
| Spot | Plant | Door | Window unit | Minutes | Average | Lowest | Highest | Times the limit |
| Room, operator chair | idle | closed | off | 12 | 0.0573 | 0.043 | 0.066 | 0.5725 |
| Room, operator chair | batching | closed | on | 25 | 0.2889 | 0.17 | 0.392 | 2.8892 |
| Room, operator chair | batching | closed | off, opening taped over with poly | 25 | 0.156 | 0.112 | 0.198 | 1.56 |
| Room, operator chair | batching | propped open | on | 15 | 0.606 | 0.469 | 0.812 | 6.06 |
| Room, new server spot (NE) | batching | closed | on | 15 | 0.2624 | 0.178 | 0.311 | 2.624 |
| Outside, stair landing | batching |   |   | 20 | 1.5393 | 0.982 | 2.428 | 15.3935 |
| Drop from closing the window unit opening | 0.4601 |   |   |   |   |   |   |   |
| Still over the limit with it closed? | Yes, 1.6x |   |   |   |   |   |   |   |
| Further cut needed from that point | 0.359 |   |   |   |   |   |   |   |
| So both steps are needed: close the openings, then filter. The taped run was before any work on the door or the three conduits. One morning of readings, 64 F and light wind. |   |   |   |   |   |   |   |   |
| Air cleaner size needed |   |   |   |   |   |   |   |   |
| Room volume, cu ft | 1536 |   |   |   |   |   |   |   |
| Airflow for 6 air changes, CFM | 153.6 |   |   |   |   |   |   |   |
| Units and speeds on the price sheet |   |   |   |   |   |   |   |   |
| Item and speed | CFM | dBA | Final filter and prefilter | Air changes an hour | Enough air | Quiet enough | Filter passes | Watts |
| A-1 low | 80 | 41 | HEPA, no prefilter | 3.125 | No | Yes | No | not given |
| A-1 high | 120 | 54 | HEPA, no prefilter | 4.6875 | No | Yes | No | 55 |
| A-2 low | 150 | 47 | HEPA + pleated prefilter | 5.8594 | No | Yes | Yes | 95 |
| A-2 medium | 225 | 52 | HEPA + pleated prefilter | 8.7891 | Yes | Yes | Yes | 120 |
| A-2 high | 300 | 60 | HEPA + pleated prefilter | 11.7188 | Yes | No | Yes | 160 |
| A-3 low | 400 | 61 | MERV 11 bag | 15.625 | Yes | No | No | 210 |
| A-3 medium | 550 | 65 | MERV 11 bag | 21.4844 | Yes | No | No | not given |
| A-3 high | 700 | 69 | MERV 11 bag | 27.3438 | Yes | No | No | not given |
| A-4 only speed | 500 | 67 | HEPA + prefilter | 19.5312 | Yes | No | Yes | 290 |
| Unit and speed that pass all three | A-2 medium |   |   |   |   |   |   |   |
| Item to buy | A-2 |   |   |   |   |   |   |   |
| Watts at that speed (goes to Load) | 120 |   |   |   |   |   |   |   |
| Air changes at that speed | 8.7891 |   |   |   |   |   |   |   |
| On low, the A-2 gives 150 CFM against the 153.6 needed. It has to run on medium. High is over 55 dBA. |   |   |   |   |   |   |   |   |
| Will it get there? (our own check, not in the guide) |   |   |   |   |   |   |   |   |
| Air leakage it could overcome, air changes an hour | 15.6948 |   |   |   |   |   |   |   |
| Simple well-mixed room: average = taped-run average x leak / (leak + air cleaner). The A-2 on medium holds 0.10 or less unless the closed, sealed room still leaks more than this many air changes an hour, which would be a very leaky room. The meter still has to prove it after install. |   |   |   |   |   |   |   |   |
| Chart data | mg/m3 |   |   |   |   |   |   |   |
| Idle | 0.0573 |   |   |   |   |   |   |   |
| Batching, door closed | 0.2889 |   |   |   |   |   |   |   |
| Same, window unit taped over | 0.156 |   |   |   |   |   |   |   |
| Batching, door propped | 0.606 |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Power and fit**

| Circuits, space and noise |   |   |   |   |
|---|---|---|---|---|
| Guide section 6. Survey sketch and panel notes against the units picked. |   |   |   |   |
| Old window unit circuit, LP-2 space 14 (20 A, 120 V, nothing else on it) |   |   |   |   |
| Load | Amps |   |   | Note |
| Dehumidifier, H-3 | 4.8 |   |   | Price sheet |
| Air cleaner, A-2 | 1.4 |   |   | Price sheet, highest speed |
| Total | 6.2 |   |   |   |
| Allowed, 80 % of 20 A | 16 | OK |   | Circuit has room for both, so E-2 is not needed for capacity |
| Other circuits |   |   |   |   |
| Circuit | Steady amps | Allowed | Result | Note |
| Space 21: server, UPS, switch, recorder | 2.9583 | 16 | OK | Our contract. Bench watts. Feeds nothing else (M-1 can draw its 2 W from a spare PoE port) |
| Space 23: I/O cabinet | 1.1667 | 16 | OK | Our contract. Feeds nothing else |
| Spaces 22 and 24: E-1, 20 A 2-pole for C-4 |   |   |   | Ask Driftless for the 20 A version of E-1. C-4 is listed at 20 A 2-pole |
| Panel, one leg, if everything new landed on it | 61.325 | 100 | OK | 31 A was the highest leg Scott saw, with the old window unit still in it. 20 A is the full E-1 breaker |
| Space |   |   |   |   |
| Unit and place | Unit, in | Space, in | Result | Note |
| C-4 head, clear north wall, west of the I/O cabinet | 38 | 60 | OK | Not above the I/O cabinet or rack. West window stays clear. Outdoor unit on the north side: upwind of the silos, nothing parks there |
| H-3 in free spot B (30 x 24), long side | 23 | 30 | OK | 23 x 13 in. Pump hose goes up and across to the north sleeve, west of the I/O cabinet. About 18 ft by the sketch (6 up, 10 across, 2 over) against a 20 ft hose. Tape it before install |
| A-2 in free spot A (30 x 30) | 16 | 30 | OK | By the door, where the dust comes in. OPEN ITEM: the old window unit outlet is on the other side of the doorway. Needs an outlet near the fridge (1.4 A at most). If there is none, add E-2 |
| Noise with everything running |   |   |   |   |
| Unit | dBA |   |   | Note |
| C-4 on high | 43 |   |   | Price sheet |
| H-3 | 49 |   |   | Price sheet |
| A-2 on medium | 52 |   |   | Price sheet |
| All three together | 54.1141 | OK |   | Worst case, at the ratings' own distance. Guide limit is for the air cleaner alone |

**Sheet: Purchase**

| Purchase list, filters and budget |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Same list as the letter. Prices look up from the Price sheet. |   |   |   |   |   |   |
| First-year filters |   |   |   |   |   |   |
| Item | Filter | Every, months | Needed in year 1 | Per pack | Packs | How |
| A-2P | A-2 prefilter | 1 | 11 | 6 | 2 | 12 months / interval, less the set already in the unit |
| H-3F | H-3 MERV 8 filter | 3 | 3 | 3 | 1 | Same |
| A-2H | A-2 HEPA | 12 | 0 | 1 | 0 | The one installed lasts the first year. First change June 2027 |
| Buy |   |   |   |   |   |   |
| Item | Description | Qty | Price | Amount | Lead, days | Why |
| C-4 | Ductless wall-mount heat pump, 15,000 BTU/h at 95 F, inverter. Head 38 x 12 x 9 in, 43 dBA on high | 1 | 1790 | 1790 | 10 | Load sheet. Only unit between the two limits |
| C-INST | Install any of C-3 to C-5: wall sleeve, line set to 25 ft, ground stand, gravity condensate drain, start-up. Dehumidifier hose out the same sleeve at no charge | 1 | 1850 | 1850 | 0 | North wall. Includes free dehumidifier hose through the sleeve |
| E-1 | 240 V 2-pole circuit from LP-2 with outdoor disconnect, 15 or 20 A, for C-3 to C-5 | 1 | 640 | 640 | 0 | 20 A, spaces 22 and 24 |
| H-3 | Commercial dehumidifier, 50 pint AHAM. Built-in pump, 20 ft hose, MERV 8 filter, auto restart. 23 x 13 x 17 in, 49 dBA | 1 | 1145 | 1145 | 5 | Humidity sheet |
| A-2 | Commercial room air cleaner, pleated prefilter + HEPA. 150 / 225 / 300 CFM at 47 / 52 / 60 dBA. 16 x 16 x 28 in | 1 | 880 | 880 | 7 | Dust sheet. Run on medium |
| S-5 | Take out window unit, haul off, close opening with insulated panel and steel, caulked | 1 | 285 | 285 | 0 | Old opening is the second biggest way in for dust |
| S-1 | Door gasket and sweep kit, 36 x 80, installed | 1 | 118 | 118 | 0 | Sweep gone, 3/4 in gap, weatherstrip torn |
| S-2 | Hydraulic door closer, exterior, installed | 1 | 164 | 164 | 0 | Closer broken, door gets propped |
| S-3 | Conduit and wall penetration sealing, up to 6, installed | 1 | 62 | 62 | 0 | Three open conduits, one price covers up to 6 |
| S-4 | Scraper mat, 3 x 5 ft | 1 | 89 | 89 | 0 | Drivers track dust in, 60 openings a day |
| M-1 | Temperature and humidity monitor, Ethernet or Wi-Fi. 12 months of readings on board, text and email alarms | 1 | 238 | 238 | 3 | Guide section 7. Log and alarm |
| A-2P | Prefilters for A-2, pack of 6 | 2 | 48 | 96 | 0 | Monthly changes |
| H-3F | MERV 8 filters for H-3 or H-4, pack of 3 | 1 | 39 | 39 | 0 | Quarterly changes |
| Total before tax |   |   |   | 7396 | 10 | Longest lead, working days, in the Lead column |
| Silvia's budget before tax |   |   |   | 8500 |   | Her May 15 email: equipment, installation, first year of filters |
| Left over |   |   |   | 1104 |   |   |
| Total if E-2 turns out to be needed |   |   |   | 7706 |   | Only if there is no outlet for the air cleaner on the fridge side |
| Second-year filters at these prices |   |   |   | 339 |   | 2 packs A-2P, 2 packs H-3F, 1 A-2H |
| Not buying |   |   |   |   |   |   |
| Item | Description |   | Price |   |   | Why not |
| C-1 | Window unit, 12,000 BTU/h. Vent lever, mesh filter. 57 dBA indoors on high |   | 589 |   |   | Short, and keeps the south opening |
| C-2 | Portable unit, single hose, 14,000 BTU/h ASHRAE (10,000 SACC). Exhausts room air outside. 54 dBA |   | 649 |   |   | Pulls plant air into the room |
| C-3 | Ductless wall-mount heat pump, 12,000 BTU/h at 95 F, inverter. Head 33 x 12 x 9 in, 41 dBA on high |   | 1480 |   |   | Short |
| C-5 | Ductless wall-mount heat pump, 18,000 BTU/h at 95 F, inverter. Head 42 x 13 x 9 in, 46 dBA on high |   | 2060 |   |   | Too big, room stays damp |
| E-2 | Added 20 A 120 V dedicated receptacle, if wanted |   | 310 |   |   | Space 14 has room for both plug-in units. See open item on Power and fit |
| H-1 | Household dehumidifier, 30 pint AHAM. Bucket or gravity hose, mesh filter, auto restart |   | 249 |   |   | Too small, mesh filter, no pump |
| H-2 | Household dehumidifier, 50 pint AHAM. Bucket or gravity hose, mesh filter, auto restart |   | 329 |   |   | Mesh filter, no pump |
| H-4 | Commercial dehumidifier, 70 pint AHAM. Built-in pump, 20 ft hose, MERV 8 filter, auto restart. 25 x 14 x 18 in, 52 dBA |   | 1395 |   |   | Larger than needed |
| A-1 | Household HEPA purifier, 80 / 120 CFM, 41 / 54 dBA. One-piece filter, no separate prefilter |   | 229 |   |   | Not enough air, no prefilter |
| A-3 | Hanging shop air cleaner, MERV 11 bag. 400 / 550 / 700 CFM at 61 / 65 / 69 dBA |   | 429 |   |   | MERV 11, loud |
| A-4 | Portable HEPA scrubber, prefilter + HEPA. 500 CFM, one speed, 67 dBA |   | 1240 |   |   | 67 dBA |
| A-2H | HEPA filter for A-2, each |   | 165 |   |   | Not due in year 1. Fits a June 2027 order |
| P-1 | Filtered fresh-air fan, 80 CFM, MERV 8 + MERV 13, hard wired. Brings in about 4,600 BTU/h on a 95 F day |   | 1620 |   |   | Adds 4,600 BTU/h, 15 day lead misses the date. Use only if sealing and the air cleaner fall short |
| P-INST | Install P-1, north wall, with hood and wiring |   | 680 |   |   | Goes with P-1 |
| M-2 | Wall display, temperature and humidity, no log |   | 42 |   |   | Nice to have. Shows temperature and humidity on the wall, keeps no log |

**Sheet: Schedule**

| Last day to order |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Works back from hardware day. Working days are Monday to Friday, Driftless closed May 25. |   |   |   |   |   |   |
| Working back |   |   |   |   |   |   |
| Step | Date | How |   |   |   |   |
| Hardware set | 2026-06-15 08:00 | Survey |   |   |   |   |
| Proving run starts, no later than | 2026-06-12 08:00 | 72 hours before, with everything installed |   |   |   |   |
| Install day 2 (cooling, start-up, plug-in units) | 2026-06-11 | Working day before the run starts |   |   |   |   |
| Install day 1 (electrical, door, openings, sealing) | 2026-06-10 | Two days back to back |   |   |   |   |
| Whole order in hand | 2026-06-09 | Driftless needs all of it before day 1 |   |   |   |   |
| Longest lead on the list, working days | 10 | C-4 |   |   |   |   |
| LAST DAY DRIFTLESS CAN GET THE ORDER | 2026-05-26 | Lead counts from the day after they get the order |   |   |   |   |
| Driftless closed | 2026-05-25 | Price sheet |   |   |   |   |
| Going forward from an order date |   |   |   |   |   |   |
| Driftless gets the order | All in hand | Install day 1, earliest | Install day 2 | 72 hours done, earliest | Hours to spare before hardware | Makes June 15 |
| 2026-05-20 | 2026-06-04 | 2026-06-05 | 2026-06-08 | 2026-06-12 08:00 | 72 | Yes |
| 2026-05-21 | 2026-06-05 | 2026-06-08 | 2026-06-09 | 2026-06-13 08:00 | 48 | Yes |
| 2026-05-26 | 2026-06-09 | 2026-06-10 | 2026-06-11 | 2026-06-15 08:00 | 0 | Yes |
| 2026-05-27 | 2026-06-10 | 2026-06-11 | 2026-06-12 | 2026-06-16 08:00 | -24 | No |
| Run is taken to start at 8 AM the morning after install. An order on May 27 could at best start its run Friday evening June 12 and finish Monday evening, after we are due to set hardware. Silvia is away Friday May 22 and back Tuesday May 26, so her real choices are Thursday May 21 or the last day … |   |   |   |   |   |   |
| Last order day, item by item |   |   |   |   |   |   |
| Item | Lead, working days | Last day |   |   |   |   |
| C-4 | 10 | 2026-05-26 |   |   |   |   |
| A-2 | 7 | 2026-05-29 |   |   |   |   |
| H-3 | 5 | 2026-06-02 |   |   |   |   |
| M-1 | 3 | 2026-06-04 |   |   |   |   |
| P-1 | 15 | 2026-05-18 |   |   |   |   |
| P-1 is not on the list. It is here to show that it would already miss the date. |   |   |   |   |   |   |

**Sheet: Guide**

| Site Prep Guide rev 5: the numbers used here |   |   |   |
|---|---|---|---|
| Change a number here and every sheet follows. |   |   |   |
| Item | Value | Unit |   |
| 1. Room limits |   |   |   |
| Temperature, low limit | 64 | F |   |
| Temperature, high limit | 80 | F |   |
| Relative humidity, low limit | 0.3 | RH |   |
| Relative humidity, high limit | 0.6 | RH |   |
| Dust, PM10 average, plant running, door closed | 0.1 | mg/m3 |   |
| 2. Cooling |   |   |   |
| Floor area, insulated stud walls and ceiling | 20 | BTU/h per sq ft |   |
| West or south glass, no shade | 150 | BTU/h per sq ft |   |
| North glass | 40 | BTU/h per sq ft |   |
| People, busy | 400 | BTU/h each |   |
| Electric that stays on | 3.41 | BTU/h per watt |   |
| Added for hot spells and dirty coils | 0.2 | of load |   |
| Do not go past, times the load before the 20 % | 1.4 | x |   |
| 4. Air cleaner |   |   |   |
| Air changes, at least | 6 | per hour |   |
| Final filter, at least | 13 | MERV |   |
| Noise at the running speed, operator in room | 55 | dBA or less |   |
| 5. Filters and 6. Power |   |   |   |
| Air cleaner prefilter change | 1 | months |   |
| Dehumidifier filter change | 3 | months |   |
| Air cleaner final filter change | 12 | months |   |
| Steady load on a 120 V circuit, at most | 0.8 | of breaker |   |
| 7. Proving run |   |   |   |
| Room runs on the monitor before hardware | 72 | hours |   |
| 3. Dehumidifier size, AHAM pints per day |   |   |   |
| Share of room readings over 60 % RH, from | 0 | 151 | 251 |
| 0 | 0 | 0 | 0 |
| 0.1 | 20 | 30 | 40 |
| 0.35 | 35 | 45 | 60 |
| Bands: under 10 % none; 10 to 35 %; over 35 %. Columns: up to 150, 151 to 250, 251 to 400 sq ft. |   |   |   |

**Sheet: Price sheet**

| Driftless price sheet DHE-26-0517, May 14, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Good through June 13, 2026. Sales tax extra. Lead is working days after the day they get the order. |   |   |   |   |   |
| Item | Description | Electrical | Lead, as printed | Lead, days | Price |
| C-1 | Window unit, 12,000 BTU/h. Vent lever, mesh filter. 57 dBA indoors on high | 115 V, 1,060 W | Stock | 0 | 589 |
| C-2 | Portable unit, single hose, 14,000 BTU/h ASHRAE (10,000 SACC). Exhausts room air outside. 54 dBA | 115 V, 1,250 W | Stock | 0 | 649 |
| C-3 | Ductless wall-mount heat pump, 12,000 BTU/h at 95 F, inverter. Head 33 x 12 x 9 in, 41 dBA on high | 208/230 V, 15 A 2-pole | Stock | 0 | 1480 |
| C-4 | Ductless wall-mount heat pump, 15,000 BTU/h at 95 F, inverter. Head 38 x 12 x 9 in, 43 dBA on high | 208/230 V, 20 A 2-pole | 10 | 10 | 1790 |
| C-5 | Ductless wall-mount heat pump, 18,000 BTU/h at 95 F, inverter. Head 42 x 13 x 9 in, 46 dBA on high | 208/230 V, 20 A 2-pole | 10 | 10 | 2060 |
| C-INST | Install any of C-3 to C-5: wall sleeve, line set to 25 ft, ground stand, gravity condensate drain, start-up. Dehumidifier hose out the same sleeve at no charge |   |   | 0 | 1850 |
| E-1 | 240 V 2-pole circuit from LP-2 with outdoor disconnect, 15 or 20 A, for C-3 to C-5 |   |   | 0 | 640 |
| E-2 | Added 20 A 120 V dedicated receptacle, if wanted |   |   | 0 | 310 |
| H-1 | Household dehumidifier, 30 pint AHAM. Bucket or gravity hose, mesh filter, auto restart | 115 V, 3.4 A, 370 W | Stock | 0 | 249 |
| H-2 | Household dehumidifier, 50 pint AHAM. Bucket or gravity hose, mesh filter, auto restart | 115 V, 4.9 A, 545 W | Stock | 0 | 329 |
| H-3 | Commercial dehumidifier, 50 pint AHAM. Built-in pump, 20 ft hose, MERV 8 filter, auto restart. 23 x 13 x 17 in, 49 dBA | 115 V, 4.8 A, 540 W | 5 | 5 | 1145 |
| H-4 | Commercial dehumidifier, 70 pint AHAM. Built-in pump, 20 ft hose, MERV 8 filter, auto restart. 25 x 14 x 18 in, 52 dBA | 115 V, 6.2 A, 690 W | 5 | 5 | 1395 |
| H-3F | MERV 8 filters for H-3 or H-4, pack of 3 |   | Stock | 0 | 39 |
| A-1 | Household HEPA purifier, 80 / 120 CFM, 41 / 54 dBA. One-piece filter, no separate prefilter | 115 V, 55 W on high | Stock | 0 | 229 |
| A-2 | Commercial room air cleaner, pleated prefilter + HEPA. 150 / 225 / 300 CFM at 47 / 52 / 60 dBA. 16 x 16 x 28 in | 115 V, 95 / 120 / 160 W, 1.4 A max | 7 | 7 | 880 |
| A-3 | Hanging shop air cleaner, MERV 11 bag. 400 / 550 / 700 CFM at 61 / 65 / 69 dBA | 115 V, 210 W on low | Stock | 0 | 429 |
| A-4 | Portable HEPA scrubber, prefilter + HEPA. 500 CFM, one speed, 67 dBA | 115 V, 290 W | 7 | 7 | 1240 |
| A-2P | Prefilters for A-2, pack of 6 |   | Stock | 0 | 48 |
| A-2H | HEPA filter for A-2, each |   | 7 | 7 | 165 |
| P-1 | Filtered fresh-air fan, 80 CFM, MERV 8 + MERV 13, hard wired. Brings in about 4,600 BTU/h on a 95 F day | 115 V, 85 W | 15 | 15 | 1620 |
| P-INST | Install P-1, north wall, with hood and wiring |   |   | 0 | 680 |
| S-1 | Door gasket and sweep kit, 36 x 80, installed |   | Stock | 0 | 118 |
| S-2 | Hydraulic door closer, exterior, installed |   | Stock | 0 | 164 |
| S-3 | Conduit and wall penetration sealing, up to 6, installed |   | Stock | 0 | 62 |
| S-4 | Scraper mat, 3 x 5 ft |   | Stock | 0 | 89 |
| S-5 | Take out window unit, haul off, close opening with insulated panel and steel, caulked |   | Stock | 0 | 285 |
| M-1 | Temperature and humidity monitor, Ethernet or Wi-Fi. 12 months of readings on board, text and email alarms | PoE or plug adapter (included), 2 W | 3 | 3 | 238 |
| M-2 | Wall display, temperature and humidity, no log | Battery | Stock | 0 | 42 |

**Sheet: Logger data**

| Scott's logger, August 4 to 24, 2025, every 15 minutes |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: VV2\_batch\_room\_logger\_Aug2025.csv. Room probe on shelf above old batch PC, 5 ft up; outside probe at north eave. Blue columns are the file as downloaded. |   |   |   |   |   |   |
| Date and time, CDT | Room temp F | Room RH % | Outside temp F | Outside RH % | Date | Hour of day |
| 2025-08-04 | 80.1 | 57.4 | 69.5 | 77.9 | 2025-08-04 | 0 |
| 2025-08-04 00:15 | 79.5 | 58.3 | 68.9 | 79.8 | 2025-08-04 | 0 |
| 2025-08-04 00:30 | 78.9 | 58.7 | 68.8 | 79.2 | 2025-08-04 | 0 |
| 2025-08-04 00:45 | 78.2 | 60 | 67.7 | 84.2 | 2025-08-04 | 0 |
| 2025-08-04 01:00 | 77.3 | 61.2 | 66.7 | 86.7 | 2025-08-04 | 1 |
| 2025-08-04 01:15 | 76.5 | 62.9 | 66.3 | 88.2 | 2025-08-04 | 1 |
| 2025-08-04 01:30 | 75.7 | 65 | 66.1 | 88.6 | 2025-08-04 | 1 |
| 2025-08-04 01:45 | 75 | 66.5 | 66.4 | 88.5 | 2025-08-04 | 1 |
| 2025-08-04 02:00 | 74.4 | 67.8 | 65.8 | 91.3 | 2025-08-04 | 2 |
| 2025-08-04 02:15 | 73.8 | 69.3 | 65.2 | 95.3 | 2025-08-04 | 2 |
| 2025-08-04 02:30 | 73 | 71.6 | 64.3 | 97.8 | 2025-08-04 | 2 |
| 2025-08-04 02:45 | 72.7 | 72.6 | 64 | 99 | 2025-08-04 | 2 |
| 2025-08-04 03:00 | 72.2 | 74.2 | 63.8 | 99 | 2025-08-04 | 3 |
| 2025-08-04 03:15 | 71.7 | 75.4 | 63.7 | 99 | 2025-08-04 | 3 |
| 2025-08-04 03:30 | 71.5 | 75.7 | 63.3 | 99 | 2025-08-04 | 3 |
| 2025-08-04 03:45 | 71.1 | 76.3 | 62.8 | 99 | 2025-08-04 | 3 |
| 2025-08-04 04:00 | 70.7 | 77.1 | 62.5 | 98.9 | 2025-08-04 | 4 |
| 2025-08-04 04:15 | 70 | 77.7 | 61.7 | 98.9 | 2025-08-04 | 4 |
| 2025-08-04 04:30 | 69.7 | 77.4 | 61.3 | 98.9 | 2025-08-04 | 4 |
| 2025-08-04 04:45 | 69.7 | 76.3 | 61.1 | 98.9 | 2025-08-04 | 4 |
| 2025-08-04 05:00 | 69.4 | 76.5 | 60.9 | 98.9 | 2025-08-04 | 5 |
| 2025-08-04 05:15 | 69 | 77 | 61.4 | 98.9 | 2025-08-04 | 5 |
| 2025-08-04 05:30 | 69.4 | 76.4 | 61.7 | 98.9 | 2025-08-04 | 5 |
| 2025-08-04 05:45 | 69.7 | 76.1 | 62.4 | 98.9 | 2025-08-04 | 5 |
| 2025-08-04 06:00 | 69.9 | 76.1 | 62.9 | 97 | 2025-08-04 | 6 |
| 2025-08-04 06:15 | 69.9 | 76.7 | 62.9 | 96.4 | 2025-08-04 | 6 |
| 2025-08-04 06:30 | 70.1 | 75.9 | 63.7 | 93.9 | 2025-08-04 | 6 |
| 2025-08-04 06:45 | 70.4 | 75.4 | 63.6 | 94.1 | 2025-08-04 | 6 |
| 2025-08-04 07:00 | 70.6 | 75.2 | 63.6 | 91.9 | 2025-08-04 | 7 |
| 2025-08-04 07:15 | 70.9 | 74.3 | 63.7 | 91.8 | 2025-08-04 | 7 |
| 2025-08-04 07:30 | 71 | 73.8 | 64 | 91 | 2025-08-04 | 7 |
| 2025-08-04 07:45 | 71.4 | 72.6 | 65 | 87.4 | 2025-08-04 | 7 |
| 2025-08-04 08:00 | 71.8 | 71.4 | 65.9 | 84.5 | 2025-08-04 | 8 |
| 2025-08-04 08:15 | 72.1 | 70.8 | 66.2 | 85.2 | 2025-08-04 | 8 |
| 2025-08-04 08:30 | 72.3 | 70.2 | 66.9 | 83.1 | 2025-08-04 | 8 |
| 2025-08-04 08:45 | 72.8 | 69.4 | 68.2 | 79.1 | 2025-08-04 | 8 |
| 2025-08-04 09:00 | 73 | 68.8 | 68.6 | 78.1 | 2025-08-04 | 9 |
| 2025-08-04 09:15 | 73.2 | 68.1 | 68.2 | 79 | 2025-08-04 | 9 |
| 2025-08-04 09:30 | 73.6 | 67.4 | 69.3 | 76.4 | 2025-08-04 | 9 |
| 2025-08-04 09:45 | 74 | 67.2 | 69.8 | 75.8 | 2025-08-04 | 9 |
| 2025-08-04 10:00 | 74.7 | 65.9 | 70.6 | 73.1 | 2025-08-04 | 10 |
| 2025-08-04 10:15 | 74.6 | 64.6 | 71.2 | 70.2 | 2025-08-04 | 10 |
| 2025-08-04 10:30 | 74.4 | 64.3 | 72.2 | 67.4 | 2025-08-04 | 10 |
| 2025-08-04 10:45 | 74.1 | 63.6 | 72.9 | 66.8 | 2025-08-04 | 10 |
| 2025-08-04 11:00 | 74.4 | 61.8 | 74.1 | 63 | 2025-08-04 | 11 |
| 2025-08-04 11:15 | 74.6 | 60.4 | 74.9 | 60.9 | 2025-08-04 | 11 |
| 2025-08-04 11:30 | 74.9 | 59.5 | 75.6 | 59.6 | 2025-08-04 | 11 |
| 2025-08-04 11:45 | 75.2 | 58.6 | 76.5 | 58.5 | 2025-08-04 | 11 |
| 2025-08-04 12:00 | 75.4 | 57.7 | 77.1 | 58.3 | 2025-08-04 | 12 |
| 2025-08-04 12:15 | 75.5 | 57.2 | 77.4 | 57.2 | 2025-08-04 | 12 |
| 2025-08-04 12:30 | 75.5 | 56.9 | 78.6 | 55.4 | 2025-08-04 | 12 |
| 2025-08-04 12:45 | 76.2 | 55.6 | 80 | 53.6 | 2025-08-04 | 12 |
| 2025-08-04 13:00 | 77.1 | 54 | 80.4 | 54.5 | 2025-08-04 | 13 |
| 2025-08-04 13:15 | 77.7 | 53.5 | 80.8 | 53.7 | 2025-08-04 | 13 |
| 2025-08-04 13:30 | 78.5 | 52.2 | 80.5 | 54.3 | 2025-08-04 | 13 |
| 2025-08-04 13:45 | 78.9 | 51.5 | 81.1 | 52.9 | 2025-08-04 | 13 |
| 2025-08-04 14:00 | 79.7 | 50.6 | 81.8 | 51.5 | 2025-08-04 | 14 |

… (1,959 more rows in the original file)

**Sheet: Dust data**

| Scott's dust readings, May 6, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: VV2\_dust\_readings\_2026-05-06.csv. Handheld photometer S/N 4417, PM10 inlet, 1-minute averages, zeroed 08:05. |   |   |   |   |   |   |
| Time | Spot | Plant | Door | Window unit | PM10 mg/m3 | Remark |
| 08:20 | Room, operator chair | idle | closed | off | 0.043 | before first load |
| 08:21 | Room, operator chair | idle | closed | off | 0.055 |   |
| 08:22 | Room, operator chair | idle | closed | off | 0.062 |   |
| 08:23 | Room, operator chair | idle | closed | off | 0.059 |   |
| 08:24 | Room, operator chair | idle | closed | off | 0.065 |   |
| 08:25 | Room, operator chair | idle | closed | off | 0.06 |   |
| 08:26 | Room, operator chair | idle | closed | off | 0.066 |   |
| 08:27 | Room, operator chair | idle | closed | off | 0.052 |   |
| 08:28 | Room, operator chair | idle | closed | off | 0.055 |   |
| 08:29 | Room, operator chair | idle | closed | off | 0.055 |   |
| 08:30 | Room, operator chair | idle | closed | off | 0.054 |   |
| 08:31 | Room, operator chair | idle | closed | off | 0.061 |   |
| 08:50 | Outside, stair landing | batching |   |   | 1.91 | two trucks in this stretch |
| 08:51 | Outside, stair landing | batching |   |   | 1.572 |   |
| 08:52 | Outside, stair landing | batching |   |   | 1.71 |   |
| 08:53 | Outside, stair landing | batching |   |   | 2.428 |   |
| 08:54 | Outside, stair landing | batching |   |   | 1.287 |   |
| 08:55 | Outside, stair landing | batching |   |   | 1.56 |   |
| 08:56 | Outside, stair landing | batching |   |   | 1.623 |   |
| 08:57 | Outside, stair landing | batching |   |   | 1.55 |   |
| 08:58 | Outside, stair landing | batching |   |   | 0.982 |   |
| 08:59 | Outside, stair landing | batching |   |   | 1.815 |   |
| 09:00 | Outside, stair landing | batching |   |   | 1.498 |   |
| 09:01 | Outside, stair landing | batching |   |   | 1.623 |   |
| 09:02 | Outside, stair landing | batching |   |   | 1.397 |   |
| 09:03 | Outside, stair landing | batching |   |   | 1.002 |   |
| 09:04 | Outside, stair landing | batching |   |   | 1.64 |   |
| 09:05 | Outside, stair landing | batching |   |   | 2.224 |   |
| 09:06 | Outside, stair landing | batching |   |   | 1.141 |   |
| 09:07 | Outside, stair landing | batching |   |   | 1.496 |   |
| 09:08 | Outside, stair landing | batching |   |   | 0.989 |   |
| 09:09 | Outside, stair landing | batching |   |   | 1.34 |   |
| 09:20 | Room, operator chair | batching | closed | on | 0.237 | normal running |
| 09:21 | Room, operator chair | batching | closed | on | 0.286 |   |
| 09:22 | Room, operator chair | batching | closed | on | 0.36 |   |
| 09:23 | Room, operator chair | batching | closed | on | 0.263 |   |
| 09:24 | Room, operator chair | batching | closed | on | 0.248 |   |
| 09:25 | Room, operator chair | batching | closed | on | 0.269 |   |
| 09:26 | Room, operator chair | batching | closed | on | 0.246 |   |
| 09:27 | Room, operator chair | batching | closed | on | 0.258 |   |
| 09:28 | Room, operator chair | batching | closed | on | 0.248 |   |
| 09:29 | Room, operator chair | batching | closed | on | 0.318 |   |
| 09:30 | Room, operator chair | batching | closed | on | 0.284 |   |
| 09:31 | Room, operator chair | batching | closed | on | 0.313 |   |
| 09:32 | Room, operator chair | batching | closed | on | 0.238 |   |
| 09:33 | Room, operator chair | batching | closed | on | 0.277 |   |
| 09:34 | Room, operator chair | batching | closed | on | 0.257 |   |
| 09:35 | Room, operator chair | batching | closed | on | 0.364 |   |
| 09:36 | Room, operator chair | batching | closed | on | 0.17 |   |
| 09:37 | Room, operator chair | batching | closed | on | 0.313 |   |
| 09:38 | Room, operator chair | batching | closed | on | 0.392 |   |
| 09:39 | Room, operator chair | batching | closed | on | 0.361 |   |
| 09:40 | Room, operator chair | batching | closed | on | 0.253 |   |
| 09:41 | Room, operator chair | batching | closed | on | 0.288 |   |
| 09:42 | Room, operator chair | batching | closed | on | 0.277 |   |
| 09:43 | Room, operator chair | batching | closed | on | 0.336 |   |
| 09:44 | Room, operator chair | batching | closed | on | 0.367 |   |

… (55 more rows in the original file)

## Volga\_Valley\_Plant\_2\_batch\_room\_recommendation.docx

[Open the file](output/Volga_Valley_Plant_2_batch_room_recommendation.docx) · Word document, 75 KB

**Turkey River Batch Systems LLC**

Elkader, Iowa

May 20, 2026

Silvia Walker  
Volga Valley Ready Mix, Inc.  
Fayette, Iowa

cc: Carl Kelly

**Plant 2 batch room: what to buy**

Dear Silvia,

Please order the 13 items in the table below from Driftless Heating & Electric. They come to **\$7,396 before tax**, with installation and the first year of filters included. That is \$1,104 under your \$8,500. You can order straight from the table.

**Please send the order by Thursday, May 21.** The last day that still holds our June 15 hardware date is **Tuesday, May 26**, the day you are back, and Driftless has to have it that day. An order that day leaves no spare time at all. Thursday leaves two days.

##### What to order

Driftless price sheet DHE-26-0517, good through June 13. Send it to bhoward@driftlessheatelectric.com.

| **Item**                            | **What it is**                                               | **Qty** | **Price** | **Amount**  |
|-------------------------------------|--------------------------------------------------------------|---------|-----------|-------------|
| **Cooling, subtotal**               |                                                              |         |           | **\$4,280** |
| C-4                                 | Ductless wall-mount heat pump, 15,000 BTU/h                  | 1       | \$1,790   | \$1,790     |
| C-INST                              | Installation of C-4 on the north wall                        | 1       | \$1,850   | \$1,850     |
| E-1                                 | 240 V circuit from panel LP-2, 20 A, with outdoor disconnect | 1       | \$640     | \$640       |
| **Humidity, subtotal**              |                                                              |         |           | **\$1,145** |
| H-3                                 | Commercial dehumidifier, 50 pint, with built-in pump         | 1       | \$1,145   | \$1,145     |
| **Dust, subtotal**                  |                                                              |         |           | **\$1,598** |
| S-5                                 | Take out the window unit, close and insulate the opening     | 1       | \$285     | \$285       |
| S-1                                 | Door gasket and sweep, installed                             | 1       | \$118     | \$118       |
| S-2                                 | Door closer, installed                                       | 1       | \$164     | \$164       |
| S-3                                 | Seal the three open conduits                                 | 1       | \$62      | \$62        |
| S-4                                 | Scraper mat, 3 x 5 ft                                        | 1       | \$89      | \$89        |
| A-2                                 | Room air cleaner, prefilter and HEPA                         | 1       | \$880     | \$880       |
| **Monitoring, subtotal**            |                                                              |         |           | **\$238**   |
| M-1                                 | Temperature and humidity monitor with text and email alarms  | 1       | \$238     | \$238       |
| **First year of filters, subtotal** |                                                              |         |           | **\$135**   |
| A-2P                                | Prefilters for the air cleaner, pack of 6                    | 2       | \$48      | \$96        |
| H-3F                                | Filters for the dehumidifier, pack of 3                      | 1       | \$39      | \$39        |
| **Total before tax**                |                                                              |         |           | **\$7,396** |

Delivery to West Union is free at this size, and terms are net 30. Sales tax is extra. Please put these three lines on the order:

- Make E-1 the 20 A version.

- Hold Monday, June 8 and Tuesday, June 9 for the two-day install. If the order goes in on May 26, hold June 10 and 11.

- Run the dehumidifier hose out the same wall sleeve as C-4, at no charge, and keep it away from the electronics at the east end of the north wall.

##### Why this equipment

Scott’s logger ran in the room for three weeks last August. The room was inside our limits for both temperature and humidity only 11 percent of the time. It got as hot as 95 F.

- **Heat.** On a hot afternoon the sun, the people and the equipment put about 12,300 BTU/h into the room. With our 20 percent margin, the right unit is between 14,800 and 17,300. C-4 is the only one on Brian’s sheet in that range.

- **Damp.** The room was over our 60 percent humidity limit for 53 percent of the readings. Between midnight and 8 AM it was over nearly all the time. A room this size then needs 45 pints a day. H-3 pumps its water outside, so there is no bucket, and it restarts by itself after a power loss.

- **Dust.** With the plant running and the door shut, the air held 0.29 mg/m³ of dust. Our limit is 0.10. Sealing comes first, because the openings are how it gets in. The air cleaner takes out what still gets through.

- **Monitor.** It warns you if the room drifts. We also need at least 72 hours of readings from it, with everything running, before we set hardware.

##### Carl’s question: why not a bigger window unit in the same hole?

Carl, it would be about \$4,200 cheaper up front and you could have it in by noon. It would not fix this room, for three reasons.

- **The hole is a big part of the dust problem.** The fill pipe is 20 feet away on that side. When Scott taped over the window unit, the dust dropped by almost half. The old unit’s coil is packed with cement, and a new one would sit in the same spot.

(picture: Bar chart of average dust with the plant running: 0.61 with the door propped, 0.29 with the door shut, 0.16 with the door shut and the window unit opening taped over. The limit is 0.10.)

*Average dust at the operator’s chair with the plant running, mg/m³, May 6*

- **12,000 is too small.** The new room needs at least 14,800 on a hot afternoon.

- **It does not dry the room at night.** That is when the room is dampest, and when the old unit gets shut off.

The ductless unit only moves the room’s own air, so it leaves no opening to the yard. It goes on the north wall, so the west window stays clear. It runs at 43 dBA on high, against 57 for the 12,000 window unit on Brian’s sheet. The dehumidifier is 49 and the air cleaner is 52, so the operator should still hear the radio.

##### What you can skip

Everything in the order table is needed. These are not:

| **Item**                      | **Price**  | **Why you can skip it**                                                                                                                  |
|-------------------------------|------------|------------------------------------------------------------------------------------------------------------------------------------------|
| P-1 and P-INST, fresh-air fan | \$2,300    | The outside heat it brings in would push the room past the biggest cooling unit on the sheet. It would also arrive too late for June 15. |
| C-5, the 18,000 ductless      | \$270 more | Too big. It would cool in short bursts and leave the room damp.                                                                          |
| H-4, the 70 pint dehumidifier | \$250 more | More than the room needs, and it adds heat.                                                                                              |
| E-2, extra 120 V outlet       | \$310      | The old window unit’s circuit can carry both plug-in units. See the one check for Carl below.                                            |
| A-2H, spare HEPA filter       | \$165      | The one in the air cleaner lasts the first year. Buy it in June 2027.                                                                    |
| M-2, wall display             | \$42       | Nice to have only. M-1 does the job.                                                                                                     |

The cheaper dehumidifiers and air cleaners would not work here. H-2 has no pump and only a mesh filter. A-1 does not move enough air, and A-3 is too loud and its filter is too coarse.

##### For Carl

**Filters for the Monday list**

| **Filter**                            | **How often**                      | **First change** |
|---------------------------------------|------------------------------------|------------------|
| A-2P, air cleaner prefilter           | First Monday of every month        | July 6, 2026     |
| H-3F, dehumidifier filter             | Every three months                 | September 2026   |
| A-2H, air cleaner HEPA                | Once a year                        | June 2027        |
| C-4, washable screen (nothing to buy) | Look at it monthly, wash when gray | July 6, 2026     |

From the second year, filters will run about \$340 a year at today’s prices.

- **Check one thing this week, please.** The air cleaner goes in the corner by the fridge. Is there an outlet on that side it can use? It draws 1.4 amps at most. A cord cannot cross the doorway from the old window unit outlet. If there is no outlet, add E-2. The total becomes \$7,706, still under budget.

- **Leave everything on, nights and weekends too.** Set cooling to 75 F, the dehumidifier to 50 percent and the air cleaner to medium. Low is not quite enough air, and high is too loud.

- **Keep the door shut.** With it propped open, the dust was twice as high.

- **Clean the room after Driftless finishes and before June 15.** Use a HEPA vacuum and a damp wipe. Please do not blow it down.

- **Do not drop the heat to 55 in the winter shutdown.** The new equipment stays on all year and needs at least 64 F. Set the baseboard at 65.

We expect this to bring the dust under our limit, but only the meter can prove it. We will take the same readings again once everything is running, with the plant batching.

Thank you, Silvia. Please call or write with any questions.

Sincerely,

Amber Daniels  
Turkey River Batch Systems LLC
