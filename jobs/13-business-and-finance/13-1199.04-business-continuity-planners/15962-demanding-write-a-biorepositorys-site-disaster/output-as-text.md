# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## INTERNAL\_Note\_to\_Marvin.docx

[Open the file](output/INTERNAL_Note_to_Marvin.docx) · Word document, 38 KB

**Note to Marvin Nguyen. Before the disaster recovery plan goes to Crystal**

**Internal. Names other depositors. Please do not forward.**

The plan works on paper, but two pieces are missing this month: a full fuel tank, and someone to switch on hall cooling while Roy is away. Both can be fixed by Friday 26 June. I would send the plan to Crystal once they are, and once you have decided the four points below.

##### Two things to start today

- **Fuel.** The tank read 71% on 15 June. That runs out at about hour 29, and Twin Creek may take until hour 37. At 90% we make it. A top-off is the fuel plus a \$45 trip charge.

- **Backup passphrase.** Both copies are in the building: one in the password vault, one in the Room 104 fire safe. After a fire nobody, including Ridgeline, could open our backups. Put sealed copies in two other places.

##### Four decisions

| **Decision**                                          | **Why**                                                                                                                                                                                                   | **What I suggest**                                                                                                                                                                                                        |
|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Who switches hall cooling, 27 June to 12 July?** | The generator does not cool the freezer hall until someone moves a hand switch. In August 2024 the hall hit 90 F in an hour. Roy is the only one in date, and he is away. Linden can take 4 hours.        | Renew Dwight's training (lapsed November 2025) by 26 June, and test the switch that day. It was left out of the May load test. Leaving it on generator in advance is not safe: that is a 78 kW block, and Hollis says 60. |
| **2. Set Class A freezers back to −80 C?**            | The October energy program took hours off our margin. If the generator fails now, 9 of 16 Class A freezers pass their limit before dry ice can arrive, **including 5 of MVOTN's 7**. Two have 40 minutes. | Yes, by 29 June. Also merge three part-loaded freezers. All 16 become 13, each good for over 4 hours, with no extra generator load. Check the rebate terms first.                                                         |
| **3. Who can spend money at 2 a.m.?**                 | Tri-State charges its fee even if the truck goes back. Only you and Omar can call it. You are away 3 to 7 August.                                                                                         | Pre-approve Omar for Tri-State, and the on-call person for dry ice. Add a third Tri-State name. The fees are in the finance folder; I have not seen them.                                                                 |
| **4. What to ask Crystal for?**                       | Her contract allows only Stanley Avenue and Bellbrook, and her office takes a business day to approve anything else.                                                                                      | Written OK in advance for Tri-State, and a night phone number. We have none on file.                                                                                                                                      |

##### What you should know before her committee asks

- **Send only the Word plan.** Larch's contract (8.1) bars us from telling other depositors that we hold its material, what it is or where. The plan names no depositor but MVOTN, and sends all of Class B to Tri-State so that Larch's three freezers do not stand out. Bellbrook will not take them. The workbook and this note name everyone.

- **Two past outages.** MVOTN must be phoned within 4 hours when power is out over 2 hours. The event log shows 2 h 45 min on 3 August 2024 and 2 h 10 min on 5 April 2025, and no call to MVOTN. Ask Christian whether one was made.

- **The plan admits what we miss.** LIMS back in 9 h 20 min against 8. Records up to 39 hours old against 24. The two storage sites are one freezer short, and nobody has agreed to take the nitrogen vessels, one of which is MVOTN's. Each has a name and date. If decision 2 is done by the 30th, tell her committee so; the new numbers are on page 18.

- **Class C is given up at hour 4** of a long outage: our own kits, controls and released material. The board committee accepted that in March.

##### What I assumed

Names and dates in the action list are my proposals; nobody has agreed to them yet. Freezer times for units set at −70 C are read off test runs that started at −80 C. Hall cooling is counted as running nonstop, which is cautious. Not in the folder, so left open: ceiling height, the utility's and Ridgeline's phone numbers, who holds keys, and whether the dock door opens without power.

## INTERNAL\_Recovery\_Workbook.xlsx

[Open the file](output/INTERNAL_Recovery_Workbook.xlsx) · Excel workbook, 82 KB

**Sheet: Read me**

| Workbook behind the disaster recovery plan, 1870 Stanley Avenue |   |   |   |
|---|---|---|---|
| INTERNAL. This file names every depositor. The Larch agreement (8.1) bars us from telling other depositors what it holds. Do not send this file to MVOTN. |   |   |   |
| The numbers the plan rests on |   |   |   |
| Result | Value | Unit | Sheet |
| Generator load with hall cooling on, from hour 4 | 65.18 | kW | Load and fuel |
| Engine stops if the tank starts at 90% | 38.4758 | hours | Load and fuel |
| Engine stops if the tank starts at today's gauge | 29.2909 | hours | Load and fuel |
| Fuel truck may take until | 37 | hours | Load and fuel |
| Gauge we need on an ordinary day to reach the truck | 86.9471 | % | Load and fuel |
| Class A and B freezers | 36 | freezers | Freezers |
| Past their limit before dry ice can arrive, as set now | 23 | freezers | Freezers, column U |
| Of those, MVOTN (7 freezers in all) | 5 | freezers | Fixes |
| Shortest MVOTN time, as set now | 40 | minutes | Fixes |
| Shortest Class A time, after the fixes | 250 | minutes | Fixes |
| LIMS usable after the call to Ridgeline, building lost | 9.3125 | hours | IT recovery |
| Same, with temperature history split out | 6.1875 | hours | IT recovery |
| Oldest the offsite copy can be | 38.6667 | hours | IT recovery |
| Boxes with no place if the building is lost | 186 | boxes | Moves |
| Sheets |   |   |   |
| Sheet | Who should check it |   | What it does |
| Inputs | Roy, Omar |   | Planning numbers and where each came from |
| Freezers | Omar |   | All 44 units: time to limit, dry ice order, destination |
| Holdover | Omar |   | How the study log was turned into times |
| Dry ice | Omar |   | Charging order against the clock, and carbon dioxide in the hall |
| Load and fuel | Roy |   | Generator load for each choice, fuel hours |
| Fuel hour by hour | Roy |   | Gauge over 72 hours |
| Restart | Roy |   | Blocks for putting load back |
| Moves | Omar |   | Destinations, space, van and truck loads |
| Fixes | Omar |   | Class A back to -80 C and three merges |
| IT recovery | Bryan |   | Restore times and age of the offsite copy |
| People | Marvin |   | Cover for each week of the rota |
| Other cold storage | Omar |   | Walk-ins and liquid nitrogen |
| Checks | Anyone |   | Ties back to the source documents |
| Study log | Omar |   | Raw readings, for the formulas |
| Assumptions to challenge |   |   |   |
| 1. Freezer times: doors shut, hall at 70 F when power fails. Take a fifth off above 80 F. |   |   |   |
| 2. Dry ice holds a freezer that is at -70 C as well as it held the test unit at -80 C. This has not been tested. |   |   |   |
| 3. Two people empty a freezer in 35 minutes. One event in 2019 is the only evidence. |   |   |   |
| 4. RTU-3 runs without a break and draws its measured 19.4 kW. Its starting surge on this generator has not been tested. |   |   |   |
| 5. Hall ceiling is 10 ft. |   |   |   |
| 6. A "regional emergency" is in effect, so fuel takes up to 36 hours. In a local outage with no emergency declared, Twin Creek only promises next business day, which over a weekend is longer. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells are the only typed-in planning numbers. Change one and the other sheets follow. |   |   |   |
| Input | Value | Unit | Where it comes from |
| Tank size | 250 | gal | Hollis report, 12 May 2026 |
| Gauge today | 71 | % | Generator weekly log, 15 June 2026 |
| Gauge when the truck stops filling | 90 | % | Twin Creek 1.4 and Hollis report |
| Gauge when the engine shuts down | 10 | % | Hollis report |
| Most the generator should hold over an hour | 80 | kW | Hollis advice 1 |
| Most to add in one block | 60 | kW | Hollis advice 2 |
| Hour the fuel order is placed | 1 | h | Planning choice. The order can be canceled free until the truck is loaded (Twin Creek 1.3) |
| Longest wait for fuel in a regional emergency | 36 | h | Twin Creek 1.2, Group 2 |
| Hour hall cooling is back on (MTS-1) | 1 | h | Hall reached the 90 F maker's limit 60 min into the 3 August 2024 outage |
| Hour Class C loads are cut | 4 | h | Planning choice. Avoids losing in-house stock in a short outage |
| Minutes from power loss to the dry ice call | 10 | min | Planning choice. Made from home, before driving in |
| Longest wait for dry ice | 180 | min | Edgemont 2.2 |
| Emergency dry ice delivery | 2000 | lb | Edgemont 2.2. Same again every 12 h if asked for in the first call |
| Dry ice per freezer | 75 | lb | Holdover study, Run 5. No other amount was tried |
| Minutes to bring the ice in before the first freezer | 10 | min | Assumption |
| Minutes for two people to charge one freezer | 10 | min | Holdover study, Run 5 remark |
| Recharge interval used in the plan | 12 | h | Study allows 14 h. At 14 h Run 5 was at -65.8 C, only 0.8 C inside the MVOTN limit, so the plan uses 12 h. It also matches the delivery interval |
| Boxes per freezer | 480 | boxes | Register header |
| Minutes for two people to empty one freezer | 35 | min | Event log, 12 November 2019 |
| Hours until Ridgeline servers are ready | 2 | h | Ridgeline contract |
| Restore speed | 160 | GB/h | Ridgeline contract |
| Checks before anyone uses the LIMS | 1 | h | IT systems sheet |
| Temperature history inside SQL01 | 500 | GB | IT systems sheet |
| Freezer hall ceiling height | 10 | ft | ASSUMPTION. Not on the floor plan. Measure it |
| Generator fuel use, load bank test 12 May 2026 |   |   |   |
| Load (kW) | gal per hour |   |   |
| 25 | 2.6 |   |   |
| 50 | 4.2 |   |   |
| 75 | 5.8 |   |   |
| 100 | 7.4 |   |   |
| Straight line: gal/h at zero load | 1 |   |   |
| Straight line: gal/h for each kW | 0.064 |   |   |

**Sheet: Freezers**

| Freezer by freezer, all 44 ultra-low freezers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Register of 12 June 2026 in columns A to H, O to R and AA. Everything else is worked out here. Times are from the moment the freezer loses power, doors shut, room at 70 F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Model | Insulation | Row | Setpoint (C) | Fill | Boxes | Collection | Class | Limit (C) | Fill band | Study run | Minutes to limit, as set now | Time to limit, as set now | Average kW | Running kW |
| ULT-01 | Keldane VX-700 | Vacuum panel | A | -70 | 0.84 | 403 | C-04 | B | -60 | Full | 1 | 275 | 4 h 35 | 0.38 | 1 |
| ULT-02 | Borea 86-F | Foam | A | -70 | 0.71 | 341 | C-02 | A | -60 | Full | 2 | 180 | 3 h 00 | 0.81 | 1.51 |
| ULT-03 | Borea 86-F | Foam | A | -70 | 0.88 | 422 | C-01 | A | -65 | Full | 2 | 85 | 1 h 25 | 0.75 | 1.49 |
| ULT-04 | Keldane VX-700 | Vacuum panel | A | -70 | 0.46 | 221 | C-04 | B | -60 | Part | 3 | 150 | 2 h 30 | 0.36 | 0.96 |
| ULT-05 | Borea 86-F | Foam | A | -70 | 0.29 | 139 | C-06 | B | -60 | Part | 4 | 90 | 1 h 30 | 0.75 | 1.55 |
| ULT-06 | Keldane VX-700 | Vacuum panel | A | -80 | 0.93 | 446 | C-02 | A | -60 | Full | 1 | 525 | 8 h 45 | 0.53 | 1.02 |
| ULT-07 | Borea 86-F | Foam | A | -70 | 0.34 | 163 | C-01 | A | -65 | Part | 4 | 40 | 0 h 40 | 0.77 | 1.54 |
| ULT-08 | Borea 86-F | Foam | A | -80 | 0.82 | 394 | C-05 | B | -60 | Full | 2 | 340 | 5 h 40 | 1.07 | 1.53 |
| ULT-09 | Borea 86-F | Foam | A | -70 | 0.38 | 182 | C-04 | B | -60 | Part | 4 | 90 | 1 h 30 | 0.74 | 1.59 |
| ULT-10 | Keldane VX-700 | Vacuum panel | A | -80 | 0 | 0 | C-99 | C | -60 | Part | 3 | 290 | 4 h 50 | 0.51 | 0.97 |
| ULT-11 | Borea 86-F | Foam | A | -70 | 0.67 | 322 | C-04 | B | -60 | Full | 2 | 180 | 3 h 00 | 0.74 | 1.5 |
| ULT-12 | Keldane VX-700 | Vacuum panel | B | -80 | 0.91 | 437 | C-01 | A | -65 | Full | 1 | 385 | 6 h 25 | 0.53 | 0.97 |
| ULT-13 | Borea 86-F | Foam | B | -70 | 0.55 | 264 | C-90 | C | -60 | Part | 4 | 90 | 1 h 30 | 0.79 | 1.61 |
| ULT-14 | Borea 86-F | Foam | B | -80 | 0.44 | 211 | C-06 | B | -60 | Part | 4 | 170 | 2 h 50 | 0.99 | 1.54 |
| ULT-15 | Keldane VX-700 | Vacuum panel | B | -70 | 0.64 | 307 | C-04 | B | -60 | Full | 1 | 275 | 4 h 35 | 0.38 | 1.03 |
| ULT-16 | Borea 86-F | Foam | B | -80 | 0.76 | 365 | C-02 | A | -60 | Full | 2 | 340 | 5 h 40 | 1.01 | 1.52 |
| ULT-17 | Borea 86-F | Foam | B | -70 | 0.31 | 149 | C-02 | A | -60 | Part | 4 | 90 | 1 h 30 | 0.76 | 1.49 |
| ULT-18 | Borea 86-F | Foam | B | -70 | 0.62 | 298 | C-91 | C | -60 | Full | 2 | 180 | 3 h 00 | 0.8 | 1.59 |
| ULT-19 | Keldane VX-700 | Vacuum panel | B | -70 | 0.72 | 346 | C-01 | A | -65 | Full | 1 | 135 | 2 h 15 | 0.38 | 0.96 |
| ULT-20 | Keldane VX-700 | Vacuum panel | B | -70 | 0.35 | 168 | C-06 | B | -60 | Part | 3 | 150 | 2 h 30 | 0.39 | 1.02 |
| ULT-21 | Borea 86-F | Foam | B | -70 | 0.9 | 432 | C-04 | B | -60 | Full | 2 | 180 | 3 h 00 | 0.79 | 1.53 |
| ULT-22 | Borea 86-F | Foam | B | -70 | 0.48 | 230 | C-91 | C | -60 | Part | 4 | 90 | 1 h 30 | 0.81 | 1.57 |
| ULT-23 | Keldane VX-700 | Vacuum panel | C | -70 | 0.79 | 379 | C-03 | A | -60 | Full | 1 | 275 | 4 h 35 | 0.38 | 1 |
| ULT-24 | Borea 86-F | Foam | C | -70 | 0.69 | 331 | C-05 | B | -60 | Full | 2 | 180 | 3 h 00 | 0.76 | 1.54 |
| ULT-25 | Keldane VX-700 | Vacuum panel | C | -80 | 0.88 | 422 | C-04 | B | -60 | Full | 1 | 525 | 8 h 45 | 0.52 | 1.01 |
| ULT-26 | Borea 86-F | Foam | C | -70 | 0.41 | 197 | C-01 | A | -65 | Part | 4 | 40 | 0 h 40 | 0.77 | 1.59 |
| ULT-27 | Borea 86-F | Foam | C | -70 | 0.33 | 158 | C-04 | B | -60 | Part | 4 | 90 | 1 h 30 | 0.81 | 1.49 |
| ULT-28 | Keldane VX-700 | Vacuum panel | C | -70 | 0.52 | 250 | C-02 | A | -60 | Part | 3 | 150 | 2 h 30 | 0.36 | 0.98 |
| ULT-29 | Borea 86-F | Foam | C | -80 | 0.74 | 355 | C-06 | B | -60 | Full | 2 | 340 | 5 h 40 | 0.99 | 1.58 |
| ULT-30 | Keldane VX-700 | Vacuum panel | C | -70 | 0.4 | 192 | C-90 | C | -60 | Part | 3 | 150 | 2 h 30 | 0.39 | 1 |
| ULT-31 | Borea 86-F | Foam | C | -70 | 0.26 | 125 | C-04 | B | -60 | Part | 4 | 90 | 1 h 30 | 0.83 | 1.53 |
| ULT-32 | Keldane VX-700 | Vacuum panel | C | -80 | 0.37 | 178 | C-03 | A | -60 | Part | 3 | 290 | 4 h 50 | 0.48 | 0.97 |
| ULT-33 | Keldane VX-700 | Vacuum panel | C | -70 | 0.38 | 182 | C-01 | A | -65 | Part | 3 | 75 | 1 h 15 | 0.37 | 1.03 |
| ULT-34 | Borea 86-F | Foam | D | -70 | 0.63 | 302 | C-04 | B | -60 | Full | 2 | 180 | 3 h 00 | 0.79 | 1.5 |
| ULT-35 | Borea 86-F | Foam | D | -70 | 0.27 | 130 | C-91 | C | -60 | Part | 4 | 90 | 1 h 30 | 0.77 | 1.49 |
| ULT-36 | Keldane VX-700 | Vacuum panel | D | -70 | 0.47 | 226 | C-06 | B | -60 | Part | 3 | 150 | 2 h 30 | 0.39 | 0.97 |
| ULT-37 | Borea 86-F | Foam | D | -70 | 0.87 | 418 | C-03 | A | -60 | Full | 2 | 180 | 3 h 00 | 0.75 | 1.57 |
| ULT-38 | Borea 86-F | Foam | D | -80 | 0.93 | 446 | C-01 | A | -65 | Full | 2 | 250 | 4 h 10 | 1.09 | 1.56 |
| ULT-39 | Borea 86-F | Foam | D | -80 | 0.36 | 173 | C-05 | B | -60 | Part | 4 | 170 | 2 h 50 | 1.02 | 1.57 |
| ULT-40 | Keldane VX-700 | Vacuum panel | D | -70 | 0.66 | 317 | C-04 | B | -60 | Full | 1 | 275 | 4 h 35 | 0.37 | 0.96 |
| ULT-41 | Borea 86-F | Foam | D | -80 | 0 | 0 | C-99 | C | -60 | Part | 4 | 170 | 2 h 50 | 1.02 | 1.57 |
| ULT-42 | Keldane VX-700 | Vacuum panel | D | -70 | 0.45 | 216 | C-06 | B | -60 | Part | 3 | 150 | 2 h 30 | 0.39 | 0.98 |
| ULT-43 | Borea 86-F | Foam | D | -70 | 0.58 | 278 | C-90 | C | -60 | Part | 4 | 90 | 1 h 30 | 0.81 | 1.59 |
| ULT-44 | Keldane VX-700 | Vacuum panel | D | -70 | 0.68 | 326 | C-02 | A | -60 | Full | 1 | 275 | 4 h 35 | 0.37 | 1.04 |
| Total |   |   |   |   |   | 11841 |   |   |   |   |   |   |   | 29.47 | 58.01 |
| By class |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class | Freezers |   |   |   |   | Boxes |   |   |   |   |   |   | Past limit before ice | Average kW | Running kW |
| A | 16 |   |   |   |   | 5045 |   |   |   |   |   |   | 9 | 10.11 | 20.24 |
| B | 20 |   |   |   |   | 5404 |   |   |   |   |   |   | 14 | 13.46 | 26.38 |
| C | 8 |   |   |   |   | 1392 |   |   |   |   |   |   | 0 | 5.9 | 11.39 |
| How to read it. Fill of 60% or more uses the full-load runs, below 60% the part-load runs, as the study says. A freezer set at -70 C starts partway up the curve, so its time is counted from the minute the test unit passed -70 C, not from the -80 C start in the study summary. Times are rounded down … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Holdover**

| How long a freezer holds, from the 2025 study |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Minutes at which each test unit passed each temperature, read off the study log between 5-minute readings. |   |   |   |   |   |   |   |
| Run | Passed -70 C (min) | Passed -65 C (min) | Passed -60 C (min) | -70 to -65 C (min) | -70 to -60 C (min) | -80 to -65 C (min) | -80 to -60 C (min) |
| Run 1, Keldane VX-700, full | 250 | 385 | 527.5 | 135 | 277.5 | 385 | 527.5 |
| Run 2, Borea 86-F, full | 162.5 | 251.667 | 343.333 | 89.1667 | 180.833 | 251.667 | 343.333 |
| Run 3, Keldane VX-700, part load | 137.5 | 213.333 | 291.25 | 75.8333 | 153.75 | 213.333 | 291.25 |
| Run 4, Borea 86-F, part load | 81.4286 | 125 | 172 | 43.5714 | 90.5714 | 125 | 172 |
| Run 5, Borea full with 75 lb dry ice | 755 | 853.333 | 928.75 | 98.3333 | 173.75 | 853.333 | 928.75 |
| Pulling back down: Run 6, Borea, full |   |   |   |   |   |   |   |
| Minutes from -60 C to -70 C | 110 |   |   |   |   |   |   |
| Minutes from -60 C to -80 C | 395 |   |   |   |   |   |   |
| Minutes from -70 C to -80 C | 285 |   |   |   |   |   |   |
| Run 5 reading at 12 h (C) | -71.4 |   |   |   |   |   |   |
| Run 5 reading at 14 h (C) | -65.8 |   |   |   |   |   |   |
| Limits of the study. Four power-off runs, one unit each, room at 70 F. Nobody has timed a freezer that started out steady at -70 C, and dry ice was tried only on a full Borea that started at -80 C. A hotter room shortens every time: heat gain rises with the gap between room and shelf, about 13% … |   |   |   |   |   |   |   |
| Extra heat gain at 90 F, shelf at -65 C | 0.129 |   |   |   |   |   |   |
| Extra heat gain at 99 F, shelf at -65 C | 0.1871 |   |   |   |   |   |   |

**Sheet: Dry ice**

| Dry ice: who gets it, in what order |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Case shown: the generator stops or never starts, dry ice is ordered 10 minutes later and takes the full 3 hours. Nothing has been fixed yet. |   |   |   |   |   |   |   |   |   |
| Order | Unit | Class | Collection | Minutes to limit | Past limit before ice? | Two teams: charged by (min) | Two teams: in time? | One team: charged by (min) | One team: in time? |
| 1 | ULT-38 | A | C-01 | 250 | No | 210 | Yes | 210 | Yes |
| 2 | ULT-23 | A | C-03 | 275 | No | 210 | Yes | 220 | Yes |
| 3 | ULT-44 | A | C-02 | 275 | No | 220 | Yes | 230 | Yes |
| 4 | ULT-01 | B | C-04 | 275 | No | 220 | Yes | 240 | Yes |
| 5 | ULT-15 | B | C-04 | 275 | No | 230 | Yes | 250 | Yes |
| 6 | ULT-40 | B | C-04 | 275 | No | 230 | Yes | 260 | Yes |
| 7 | ULT-32 | A | C-03 | 290 | No | 240 | Yes | 270 | Yes |
| 8 | ULT-16 | A | C-02 | 340 | No | 240 | Yes | 280 | Yes |
| 9 | ULT-08 | B | C-05 | 340 | No | 250 | Yes | 290 | Yes |
| 10 | ULT-29 | B | C-06 | 340 | No | 250 | Yes | 300 | Yes |
| 11 | ULT-12 | A | C-01 | 385 | No | 260 | Yes | 310 | Yes |
| 12 | ULT-06 | A | C-02 | 525 | No | 260 | Yes | 320 | Yes |
| 13 | ULT-25 | B | C-04 | 525 | No | 270 | Yes | 330 | Yes |
| 14 | ULT-19 | A | C-01 | 135 | Yes | 270 | No | 340 | No |
| 15 | ULT-02 | A | C-02 | 180 | Yes | 280 | No | 350 | No |
| 16 | ULT-03 | A | C-01 | 85 | Yes | 280 | No | 360 | No |
| 17 | ULT-37 | A | C-03 | 180 | Yes | 290 | No | 370 | No |
| 18 | ULT-28 | A | C-02 | 150 | Yes | 290 | No | 380 | No |
| 19 | ULT-33 | A | C-01 | 75 | Yes | 300 | No | 390 | No |
| 20 | ULT-07 | A | C-01 | 40 | Yes | 300 | No | 400 | No |
| 21 | ULT-17 | A | C-02 | 90 | Yes | 310 | No | 410 | No |
| 22 | ULT-26 | A | C-01 | 40 | Yes | 310 | No | 420 | No |
| 23 | ULT-11 | B | C-04 | 180 | Yes | 320 | No | 430 | No |
| 24 | ULT-21 | B | C-04 | 180 | Yes | 320 | No | 440 | No |
| 25 | ULT-24 | B | C-05 | 180 | Yes | 330 | No | 450 | No |
| 26 | ULT-34 | B | C-04 | 180 | Yes | 330 | No | 460 | No |
| 27 | ULT-14 | B | C-06 | 170 | Yes | No ice left | No | No ice left | No |
| 28 | ULT-39 | B | C-05 | 170 | Yes | No ice left | No | No ice left | No |
| 29 | ULT-04 | B | C-04 | 150 | Yes | No ice left | No | No ice left | No |
| 30 | ULT-20 | B | C-06 | 150 | Yes | No ice left | No | No ice left | No |
| 31 | ULT-36 | B | C-06 | 150 | Yes | No ice left | No | No ice left | No |
| 32 | ULT-42 | B | C-06 | 150 | Yes | No ice left | No | No ice left | No |
| 33 | ULT-05 | B | C-06 | 90 | Yes | No ice left | No | No ice left | No |
| 34 | ULT-09 | B | C-04 | 90 | Yes | No ice left | No | No ice left | No |
| 35 | ULT-27 | B | C-04 | 90 | Yes | No ice left | No | No ice left | No |
| 36 | ULT-31 | B | C-04 | 90 | Yes | No ice left | No | No ice left | No |
| Freezers one delivery can charge |   |   |   | 26 |   |   |   |   |   |
| Class A and B freezers |   |   |   | 36 |   |   |   |   |   |
| Left without ice |   |   |   | 10 |   |   |   |   |   |
| Charged inside their limit, two teams |   |   |   | 13 |   |   |   |   |   |
| Charged inside their limit, one team |   |   |   | 13 |   |   |   |   |   |
| Order rule. First the freezers still inside their limit, shortest time first. Then those already past it, Class A before Class B, coldest first, to keep them frozen while power is found. The dock bin (100 to 300 lb, so 1 to 4 freezers) is extra and goes in on arrival. |   |   |   |   |   |   |   |   |   |
| Carbon dioxide in the hall with every delivered charge in place |   |   |   |   |   |   |   |   |   |
| Dry ice lost per hour, all charged freezers (lb) |   |   |   | 162.5 |   |   |   |   |   |
| CO2 gas per hour (cubic feet, 8.7 per lb) |   |   |   | 1413.75 |   |   |   |   |   |
| Hall volume, 62 x 42 ft x ceiling (cubic feet) |   |   |   | 26040 |   |   |   |   |   |
| Rise per hour with no fresh air |   |   |   | 0.0543 |   |   |   |   |   |
| Minutes to 3% (short-term exposure limit) |   |   |   | 33.1544 |   |   |   |   |   |
| Minutes to 0.5% (8-hour exposure limit) |   |   |   | 5.5257 |   |   |   |   |   |
| The portable oxygen meter will not warn of this. At 3% CO2 the oxygen reading has only dropped from 20.9% to about 20.3%. |   |   |   |   |   |   |   |   |   |

**Sheet: Load and fuel**

| What the generator carries, and how long the fuel lasts |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 1 means on, 0 means off. Change a flag to test another choice. Loads are measured averages, except the last column, which is the worst case with every compressor running. |   |   |   |   |   |   |   |   |   |
| Load | Average kW | Running kW | Nobody acts: cooling stays off | Cooling on, all of MP-2 on | Cooling on, RTU-2 and WH-1 off | Hour 1: also lab and Host C off | Hour 4 on: also Class C off | Hour 4 on, after the fixes | Late switch, all compressors running |
| Class A freezers (16) | 10.11 | 20.24 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Class B freezers, collection C-04 (11) | 6.71 | 14.1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Class B freezers, C-05 and C-06 (9) | 6.75 | 12.28 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| Class C freezers ULT-13, -18, -22, -30, -35, -41, -43 | 5.39 | 10.42 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| Standby freezer ULT-10, kept cold | 0.51 | 0.97 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| WIF-1 walk-in freezer | 5.8 | 7.9 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| WIC-1 walk-in cooler | 3.4 | 3.4 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| Sample lab outlets | 3 | 3 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| Server room on UPS-1, less Host C | 4.5 | 4.5 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Host C (test LIMS, old archive) | 1.1 | 1.1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| CRAC-1 server room cooling | 4.2 | 4.2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| LN2 fill controllers | 0.1 | 0.1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Panel LS life safety | 3.2 | 3.2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| RTU-3 freezer hall cooling | 19.4 | 19.4 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| RTU-2 offices and lab cooling | 13.2 | 13.2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| WH-1 water heater | 4.5 | 4.5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| EF-4 LN2 room exhaust fan | 1.5 | 1.5 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| OM-1 LN2 room oxygen alarm | 0.1 | 0.1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| SP-1 sump pump | 1.1 | 1.1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| Dock door and lights | 1.2 | 1.2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| Change from the fixes (see Fixes sheet) | -0.89 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Generator load (kW) |   |   | 54.77 | 95.77 | 78.07 | 73.97 | 65.18 | 64.29 | 78.51 |
| Under the 80 kW limit? |   |   | Yes | NO | Yes | Yes | Yes | Yes | Yes |
| Fuel, gal per hour |   |   | 4.5053 | 7.1293 | 5.9965 | 5.7341 | 5.1715 | 5.1146 | 6.0246 |
| Gauge points per hour |   |   | 1.8021 | 2.8517 | 2.3986 | 2.2936 | 2.0686 | 2.0458 | 2.4099 |
| Hours from a 90% gauge |   |   | 44.3924 | 28.0533 | 33.3529 | 34.8792 | 38.6733 | 39.104 | 33.197 |
| Hours from today's gauge |   |   | 33.8492 | 21.3907 | 25.4316 | 26.5954 | 29.4884 | 29.8168 | 25.3127 |
| MTS-1 feeder amps, power factor 0.85 (100 A breaker) |   |   | 0 | 133.892 | 76.0897 | 76.0897 | 76.0897 | 76.0897 | 76.0897 |
| From staged cuts: cooling on at hour 1, Class C off at hour 4 |   |   |   |   |   |   |   |   |   |
| Gallons used in the first 4 hours | 21.7075 |   |   |   |   |   |   |   |   |
| Engine stops, starting at 90% (hour) | 38.4758 |   |   |   |   |   |   |   |   |
| Engine stops, starting at today's gauge (hour) | 29.2909 |   |   |   |   |   |   |   |   |
| Fuel truck here by (hour) | 37 |   |   |   |   |   |   |   |   |
| Hours short at today's gauge | 7.7091 |   |   |   |   |   |   |   |   |
| Gauge needed at the start to reach the truck (%) | 86.9471 |   |   |   |   |   |   |   |   |
| Cautious by design: RTU-3 is counted as running all the time. It is a 25 ton unit on about 8 tons of freezer heat, so in practice it will cycle and fuel will last longer. How much longer has never been measured, so the plan does not count on it. Building load without MP-2 comes to the same 54 to 56 … |   |   |   |   |   |   |   |   |   |

**Sheet: Fuel hour by hour**

| Tank gauge, hour by hour for 72 hours |   |   |   |   |   |
|---|---|---|---|---|---|
| First order at hour 1, truck takes the full 36 hours, second order placed when the first truck leaves. |   |   |   |   |   |
| Hour | Load (kW) | Gal per hour | Gauge, starting at 90% | Gauge, starting at today's level | What happens |
| 0 | 54.77 | 4.5053 | 90 | 71 | Utility lost. Generator picks up in 10 s |
| 1 | 73.97 | 5.7341 | 88.1979 | 69.1979 | Hall cooling on. Fuel ordered |
| 2 | 73.97 | 5.7341 | 85.9043 | 66.9043 |   |
| 3 | 73.97 | 5.7341 | 83.6106 | 64.6106 |   |
| 4 | 65.18 | 5.1715 | 81.317 | 62.317 | Class C loads cut |
| 5 | 65.18 | 5.1715 | 79.2484 | 60.2484 |   |
| 6 | 65.18 | 5.1715 | 77.1798 | 58.1798 |   |
| 7 | 65.18 | 5.1715 | 75.1112 | 56.1112 |   |
| 8 | 65.18 | 5.1715 | 73.0426 | 54.0426 |   |
| 9 | 65.18 | 5.1715 | 70.974 | 51.974 |   |
| 10 | 65.18 | 5.1715 | 68.9053 | 49.9053 |   |
| 11 | 65.18 | 5.1715 | 66.8367 | 47.8367 |   |
| 12 | 65.18 | 5.1715 | 64.7681 | 45.7681 | Oil and coolant check |
| 13 | 65.18 | 5.1715 | 62.6995 | 43.6995 |   |
| 14 | 65.18 | 5.1715 | 60.6309 | 41.6309 |   |
| 15 | 65.18 | 5.1715 | 58.5623 | 39.5623 |   |
| 16 | 65.18 | 5.1715 | 56.4937 | 37.4937 |   |
| 17 | 65.18 | 5.1715 | 54.4251 | 35.4251 |   |
| 18 | 65.18 | 5.1715 | 52.3565 | 33.3565 |   |
| 19 | 65.18 | 5.1715 | 50.2879 | 31.2879 |   |
| 20 | 65.18 | 5.1715 | 48.2193 | 29.2193 |   |
| 21 | 65.18 | 5.1715 | 46.1507 | 27.1507 |   |
| 22 | 65.18 | 5.1715 | 44.082 | 25.082 |   |
| 23 | 65.18 | 5.1715 | 42.0134 | 23.0134 |   |
| 24 | 65.18 | 5.1715 | 39.9448 | 20.9448 | Oil and coolant check |
| 25 | 65.18 | 5.1715 | 37.8762 | 18.8762 |   |
| 26 | 65.18 | 5.1715 | 35.8076 | 16.8076 |   |
| 27 | 65.18 | 5.1715 | 33.739 | 14.739 |   |
| 28 | 65.18 | 5.1715 | 31.6704 | 12.6704 |   |
| 29 | 65.18 | 5.1715 | 29.6018 | 10.6018 |   |
| 30 | 65.18 | 5.1715 | 27.5332 | 10 |   |
| 31 | 65.18 | 5.1715 | 25.4646 | 10 |   |
| 32 | 65.18 | 5.1715 | 23.396 | 10 |   |
| 33 | 65.18 | 5.1715 | 21.3274 | 10 |   |
| 34 | 65.18 | 5.1715 | 19.2588 | 10 |   |
| 35 | 65.18 | 5.1715 | 17.1901 | 10 |   |
| 36 | 65.18 | 5.1715 | 15.1215 | 10 | Oil and coolant check |
| 37 | 65.18 | 5.1715 | 90 | 90 | First truck here by now. Second order placed |
| 38 | 65.18 | 5.1715 | 87.9314 | 87.9314 |   |
| 39 | 65.18 | 5.1715 | 85.8628 | 85.8628 |   |
| 40 | 65.18 | 5.1715 | 83.7942 | 83.7942 |   |
| 41 | 65.18 | 5.1715 | 81.7256 | 81.7256 |   |
| 42 | 65.18 | 5.1715 | 79.657 | 79.657 |   |
| 43 | 65.18 | 5.1715 | 77.5884 | 77.5884 |   |
| 44 | 65.18 | 5.1715 | 75.5197 | 75.5197 |   |
| 45 | 65.18 | 5.1715 | 73.4511 | 73.4511 |   |
| 46 | 65.18 | 5.1715 | 71.3825 | 71.3825 |   |
| 47 | 65.18 | 5.1715 | 69.3139 | 69.3139 |   |
| 48 | 65.18 | 5.1715 | 67.2453 | 67.2453 | Oil and coolant check |
| 49 | 65.18 | 5.1715 | 65.1767 | 65.1767 |   |
| 50 | 65.18 | 5.1715 | 63.1081 | 63.1081 |   |
| 51 | 65.18 | 5.1715 | 61.0395 | 61.0395 |   |
| 52 | 65.18 | 5.1715 | 58.9709 | 58.9709 |   |
| 53 | 65.18 | 5.1715 | 56.9023 | 56.9023 |   |
| 54 | 65.18 | 5.1715 | 54.8337 | 54.8337 |   |
| 55 | 65.18 | 5.1715 | 52.7651 | 52.7651 |   |
| 56 | 65.18 | 5.1715 | 50.6964 | 50.6964 |   |

… (17 more rows in the original file)

(1 chart on this sheet)

**Sheet: Restart**

| Bringing load back after the generator has been off |   |   |   |   |   |
|---|---|---|---|---|---|
| Warm freezers run both compressors until they are cold again (study Run 6), so running kW applies, not the average. |   |   |   |   |   |
| Block | What goes on | This block (kW) | Total (kW) | Inside limits? | Breakers |
| 1 | Life safety, server room less Host C, CRAC-1, LN2 controllers, WIF-1, and from MP-2 the exhaust fan, oxygen alarm, sump pump and dock | 23.8 | 23.8 | Yes | Leave these closed. EP-1: 25/27, 26/28, 30. EP-2: 25/26/28, 31/33/35. MP-2: 6, 8, 10, 12 |
| 2 | Class A freezers (16) | 20.24 | 44.04 | Yes | EP-1: 2, 3, 6, 7, 12, 16, 17, 19. EP-2: 1, 4, 6, 10, 11, 15, 16, 22 |
| 3 | RTU-3 freezer hall cooling | 19.4 | 63.44 | Yes | MP-2: 1/3/5 |
| 4 | Class B freezers, first group (11, collection C-04) | 14.1 | 77.54 | Yes | EP-1: 1, 4, 9, 11, 15, 21. EP-2: 3, 5, 9, 12, 18 |
| 5 | Class B freezers, second group (9, C-05 and C-06). Only when the display reads 67 kW or less | 12.28 | 89.82 | Wait: over 80 kW | EP-1: 5, 8, 14, 20. EP-2: 2, 7, 14, 17, 20 |
|   | Everything at once, nothing opened first | 85.41 | 85.41 | NO. Over 60 kW in one block | This is what ATS-E and ATS-L would see if nobody opens breakers first |
|   | Same, with MTS-1 left on GENERATOR and RTU-3 closed | 108.71 | 108.71 | NO. Over 60 kW in one block |   |
|   | Cold freezers, MTS-1 left on GENERATOR in advance (the idea for while Roy is away) | 78.07 | 78.07 | NO. Over 60 kW in one block | Average loads. Hollis saw contactors chatter at a 75 kW block |
| After block 4, a freezer set at -70 C that had warmed to -60 C takes about 1 h 50 min to get back to -70 C, and one set at -80 C about 6 h 35 min. The load falls as they cycle off. UPS-1 recharging is not in these numbers because nobody has measured it. |   |   |   |   |   |

**Sheet: Moves**

| Where everything goes if the building is lost |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts are boxes in the register of 12 June 2026. Destinations follow the depositor terms. |   |   |   |   |   |
| Who may go where |   |   |   |   |   |
| Collection | Class | Boxes | Bellbrook? | Tri-State? | Why |
| C-01 MVOTN | A | 2193 | Yes | Only with written OK | Exhibit B lists Stanley Avenue and Bellbrook. Anything else needs MVOTN Quality in writing, within one business day (6.1). No sharing a freezer (4.5) |
| C-02 Dunmore | A | 1877 | Yes | Yes | Any accredited biorepository (3.4). May share with other Class A if racks are labeled (3.6) |
| C-03 Carillon | A | 975 | Yes | Yes | Any accredited biorepository (5.3) |
| C-04 Upper Valley | B | 3191 | Yes | Yes | Any accredited biorepository (2.5) |
| C-05 Larch | B | 898 | NO | Yes | Bellbrook does not take reactive material (Bellbrook 7.4). Tri-State takes it packed as UN3373 Category B (8.3). Keep it in its own freezers |
| C-06 Penhallow | B | 1315 | Yes | Yes | Any accredited biorepository (4.4). Quality hold until Penhallow releases it |
| Class A and B total |   | 10449 |   |   |   |
| Is there room? |   |   |   |   |   |
| Place | Freezers | Boxes | Boxes we send | Left over | Notes |
| Bellbrook, for MVOTN | 5 | 2400 | 2193 | 207 | Five freezers, because MVOTN cannot share. The leftover space cannot be used by anyone else |
| Bellbrook, sixth freezer | 1 | 480 | 475 | 5 | ULT-17 and ULT-44, both Dunmore |
| Tri-State, other Class A | 5 | 2400 | 2377 | 23 | Dunmore and Carillon, racks labeled |
| Tri-State, C-05 | 2 | 960 | 898 | 62 | Own freezers |
| Tri-State, rest of Class B | 9 | 4320 | 4506 | -186 | Negative means boxes with nowhere to go |
| Boxes short |   |   |   | 186 | About one freezer. ULT-42 (216 boxes) stays last, on dry ice, until a place is found |
| If everyone could share | 22 | 10560 | 10449 | 111 | The raw totals look as if they fit. They do not, once the sharing rules are applied |
| Loads |   |   |   |   |   |
| Load | Boxes | Limit | Fits? | Earliest start (h after the call) | What is on it |
| Van 1, to a running freezer | 408 | 480 | Yes | 1 | ULT-07, ULT-26, 48 boxes from ULT-33 |
| Van 2, to a running freezer | 422 | 480 | Yes | 1 | ULT-03 |
| Van 3 | 437 | 480 | Yes | 10 | ULT-12 |
| Van 4 | 446 | 480 | Yes | 10 | ULT-38 |
| Van 5 | 480 | 480 | Yes | 10 | ULT-19, 134 boxes from ULT-33 |
| Van 6 | 475 | 480 | Yes | 10 | ULT-17, ULT-44 |
| Van, DNA carts | 6 carts | 8 carts | Yes | 1 | WIF-1 to the Bellbrook walk-in. Inside 11 h of losing power. How many carts fit in the van is not recorded |
| Truck 1, Tri-State | 3793 | 3840 | Yes | 12 | ULT-02, ULT-06, ULT-16, ULT-28, ULT-23, ULT-32, ULT-37, ULT-08, ULT-24, ULT-39, ULT-05, ULT-14, ULT-20 |
| Truck 2, Tri-State | 3772 | 3840 | Yes | 20 | ULT-01, ULT-04, ULT-09, ULT-11, ULT-15, ULT-21, ULT-25, ULT-27, ULT-29, ULT-31, ULT-34, ULT-36, ULT-40 |
| Held back | 216 |   |   |   | ULT-42 |
| Total of all loads | 10449 | 10449 | Yes |   | Must equal Class A and B total |
| Hours to empty the Truck 1 freezers | 3.7917 |   |   |   | 13 freezers, two pairs of packers, 35 min a freezer |
| Hours for one van round trip | 2 |   |   |   | Pack 35 min, drive 25, unload 35, drive 25 |
| Liquid nitrogen vessels are not in this table. Neither agreement offers vapor-phase storage. See Other cold storage. |   |   |   |   |   |

**Sheet: Fixes**

| What changes if Class A goes back to -80 C and three part-loaded freezers are merged |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No purchase needed. Moves stay inside one depositor each time. Merging ULT-07, -26 and -17 frees three freezers. |   |   |   |   |   |   |   |
| Unit | Collection | Boxes now | Boxes after | Minutes to limit now | Minutes to limit after | kW change | What happens |
| ULT-02 | C-02 | 341 | 341 | 180 | 340 | 0.27 | Set to -80 C |
| ULT-03 | C-01 | 422 | 422 | 85 | 250 | 0.27 | Set to -80 C |
| ULT-06 | C-02 | 446 | 446 | 525 | 525 | 0 | Already at -80 C. No change |
| ULT-07 | C-01 | 163 | 0 | 40 | n/a | -0.77 | All 163 boxes to ULT-33. Switch off |
| ULT-12 | C-01 | 437 | 437 | 385 | 385 | 0 | Already at -80 C. No change |
| ULT-16 | C-02 | 365 | 365 | 340 | 340 | 0 | Already at -80 C. No change |
| ULT-17 | C-02 | 149 | 0 | 90 | n/a | -0.76 | All 149 boxes to ULT-44. Switch off |
| ULT-19 | C-01 | 346 | 480 | 135 | 385 | 0.12 | Takes 134 from ULT-26. Now full. Set to -80 C |
| ULT-23 | C-03 | 379 | 379 | 275 | 525 | 0.12 | Set to -80 C |
| ULT-26 | C-01 | 197 | 0 | 40 | n/a | -0.77 | 134 boxes to ULT-19, 63 to ULT-33. Switch off |
| ULT-28 | C-02 | 250 | 250 | 150 | 290 | 0.12 | Set to -80 C |
| ULT-32 | C-03 | 178 | 178 | 290 | 290 | 0 | Already at -80 C. No change |
| ULT-33 | C-01 | 182 | 408 | 75 | 385 | 0.12 | Takes 163 from ULT-07 and 63 from ULT-26. Set to -80 C |
| ULT-37 | C-03 | 418 | 418 | 180 | 340 | 0.27 | Set to -80 C |
| ULT-38 | C-01 | 446 | 446 | 250 | 250 | 0 | Already at -80 C. No change |
| ULT-44 | C-02 | 326 | 475 | 275 | 525 | 0.12 | Takes 149 from ULT-17. Now 475 of 480. Set to -80 C |
| Total |   | 5045 | 5045 |   |   | -0.89 |   |
| Shortest |   |   |   | 40 | 250 |   | Compare with dry ice at 190 minutes |
| Past limit before ice |   |   |   | 9 | 0 |   |   |
| MVOTN: past limit before ice |   |   |   | 5 | 0 |   |   |
| Extra power at -80 C, from the October 2025 branch meters |   |   |   |   |   |   |   |
| Borea |   | 0.27 |   |   |   |   |   |
| Keldane |   | 0.12 |   |   |   |   |   |
| Whole change on the generator |   |   |   |   |   |   |   |
| kW |   | -0.89 |   |   |   |   |   |
| If Class B went back to -80 C as well |   |   |   |   |   |   |   |
| Borea units |   | 8 |   |   |   |   |   |
| Keldane units |   | 7 |   |   |   |   |   |
| Extra kW |   | 3 |   |   |   |   |   |
| Hours of fuel lost, 90% start |   | 1.4148 |   |   |   |   |   |
| Class B past limit before ice, now |   | 14 |   |   |   |   |   |
| Class B past limit before ice, at -80 C |   | 6 |   |   |   |   |   |
| Check the utility rebate terms first. The rebate was paid in December 2025 for running 32 freezers at -70 C. Eight of them would go back to -80 C and three would be switched off. ULT-07 is still receiving; after the merge ULT-33 has room for 72 more boxes and the five MVOTN freezers for 207 between … |   |   |   |   |   |   |   |

**Sheet: IT recovery**

| Getting the servers back from Ridgeline |   |   |   |   |   |
|---|---|---|---|---|---|
| One system restores at a time, in the order given. Hours are counted from the call to Ridgeline. |   |   |   |   |   |
| Order 1. Building lost: box positions first |   |   |   |   |   |
| System | Size (GB) | Restored at (h) | Usable at (h) | Target (h), BIA |   |
| DC01 | 90 | 2.5625 | 2.5625 | As the LIMS needs |   |
| SQL01 | 780 | 7.4375 | 7.4375 | As the LIMS needs |   |
| LIMS01 | 140 | 8.3125 | 9.3125 | 8 |   |
| KEY01 | 40 | 8.5625 | 8.5625 |   |   |
| MON01 | 60 | 8.9375 | 8.9375 | 1 |   |
| FS01 | 2900 | 27.0625 | 27.0625 | 72 |   |
| Order 2. Freezers still running, servers lost: alarms first |   |   |   |   |   |
| System | Size (GB) | Restored at (h) | Usable at (h) | Target (h), BIA |   |
| DC01 | 90 | 2.5625 | 2.5625 | As the LIMS needs |   |
| MON01 | 60 | 2.9375 | 2.9375 | 1 |   |
| SQL01 | 780 | 7.8125 | 7.8125 | As the LIMS needs |   |
| LIMS01 | 140 | 8.6875 | 9.6875 | 8 |   |
| KEY01 | 40 | 8.9375 | 8.9375 |   |   |
| FS01 | 2900 | 27.0625 | 27.0625 | 72 |   |
| Order 1 after temperature history is split out of SQL01 |   |   |   |   |   |
| System | Size (GB) | Restored at (h) | Usable at (h) | Target (h), BIA |   |
| DC01 | 90 | 2.5625 | 2.5625 | As the LIMS needs |   |
| SQL01 | 280 | 4.3125 | 4.3125 | As the LIMS needs |   |
| LIMS01 | 140 | 5.1875 | 6.1875 | 8 |   |
| KEY01 | 40 | 5.4375 | 5.4375 |   |   |
| MON01 | 60 | 5.8125 | 5.8125 | 1 |   |
| FS01 | 2900 | 23.9375 | 23.9375 | 72 |   |
| PRT01 will not come back this way. Its license key is a USB stick in Host B. Use handwritten labels with two initials. MON01 at Ridgeline helps only if the loggers can reach it over the internet. Nobody has tried. No full restore has ever been tested. |   |   |   |   |   |
| How old the offsite copy is |   |   |   |   |   |
| Night of | Backup starts | Offsite copy ends | Copy finished after (h) | Oldest we would have to fall back to (h) | Over 24 h target? |
| 2026-05-16 | 2026-05-16 22:00 | 2026-05-17 11:41 | 13.6833 |   |   |
| 2026-05-17 | 2026-05-17 22:00 | 2026-05-18 10:44 | 12.7333 | 36.7333 | Yes |
| 2026-05-18 | 2026-05-18 22:00 | 2026-05-19 11:38 | 13.6333 | 37.6333 | Yes |
| 2026-05-19 | 2026-05-19 22:00 | 2026-05-20 09:13 | 11.2167 | 35.2167 | Yes |
| 2026-05-20 | 2026-05-20 22:00 | 2026-05-21 11:31 | 13.5167 | 37.5167 | Yes |
| 2026-05-21 | 2026-05-21 22:00 | 2026-05-22 12:13 | 14.2167 | 38.2167 | Yes |
| 2026-05-22 | 2026-05-22 22:00 | 2026-05-23 11:30 | 13.5 | 37.5 | Yes |
| 2026-05-23 | 2026-05-23 22:00 | 2026-05-24 11:53 | 13.8833 | 37.8833 | Yes |
| 2026-05-24 | 2026-05-24 22:00 | 2026-05-25 11:52 | 13.8667 | 37.8667 | Yes |
| 2026-05-25 | 2026-05-25 22:00 | 2026-05-26 11:23 | 13.3833 | 37.3833 | Yes |
| 2026-05-26 | 2026-05-26 22:00 | 2026-05-27 09:13 | 11.2167 | 35.2167 | Yes |
| 2026-05-27 | 2026-05-27 22:00 | 2026-05-28 11:41 | 13.6833 | 37.6833 | Yes |
| 2026-05-28 | 2026-05-28 22:00 | 2026-05-29 09:17 | 11.2833 | 35.2833 | Yes |
| 2026-05-29 | 2026-05-29 22:00 | 2026-05-30 11:42 | 13.7 | 37.7 | Yes |
| 2026-05-30 | 2026-05-30 22:00 | 2026-05-31 10:59 | 12.9833 | 36.9833 | Yes |
| 2026-05-31 | 2026-05-31 22:00 | 2026-06-01 11:37 | 13.6167 | 37.6167 | Yes |
| 2026-06-01 | 2026-06-01 22:00 | 2026-06-02 10:43 | 12.7167 | 36.7167 | Yes |
| 2026-06-02 | 2026-06-02 22:00 | 2026-06-03 12:40 | 14.6667 | 38.6667 | Yes |
| 2026-06-03 | 2026-06-03 22:00 | 2026-06-04 10:05 | 12.0833 | 36.0833 | Yes |
| 2026-06-04 | 2026-06-04 22:00 | 2026-06-05 11:01 | 13.0167 | 37.0167 | Yes |
| 2026-06-05 | 2026-06-05 22:00 | 2026-06-06 11:19 | 13.3167 | 37.3167 | Yes |
| 2026-06-06 | 2026-06-06 22:00 | 2026-06-07 10:39 | 12.65 | 36.65 | Yes |
| 2026-06-07 | 2026-06-07 22:00 | 2026-06-08 10:54 | 12.9 | 36.9 | Yes |
| 2026-06-08 | 2026-06-08 22:00 | 2026-06-09 10:36 | 12.6 | 36.6 | Yes |
| 2026-06-09 | 2026-06-09 22:00 | 2026-06-10 10:21 | 12.35 | 36.35 | Yes |
| 2026-06-10 | 2026-06-10 22:00 | 2026-06-11 10:33 | 12.55 | 36.55 | Yes |
| 2026-06-11 | 2026-06-11 22:00 | 2026-06-12 11:36 | 13.6 | 37.6 | Yes |
| 2026-06-12 | 2026-06-12 22:00 | 2026-06-13 12:12 | 14.2 | 38.2 | Yes |
| 2026-06-13 | 2026-06-13 22:00 | 2026-06-14 11:36 | 13.6 | 37.6 | Yes |
| 2026-06-14 | 2026-06-14 22:00 | 2026-06-15 09:41 | 11.6833 | 35.6833 | Yes |
| Shortest |   |   | 11.2167 | 35.2167 |   |

… (3 more rows in the original file)

**Sheet: People**

| Who can do what, week by week |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the rota, the away dates and the training matrix. Training that has lapsed does not count. |   |   |   |   |   |   |   |
| Week of | On-call phone | Backup | Away | Can switch MTS-1 and panels | Can activate Tri-State | Can call Linden, Hollis, Valley Pike | Liquid nitrogen, trained |
| 22 June | Dwight Lindqvist | Henry Martinez | Roy from Saturday 27 | Roy to Friday 26, then nobody | Marvin, Omar | Roy to Friday 26, then Marvin | Omar, Dwight |
| 29 June | Omar White | Douglas Williams | Roy | NOBODY | Marvin, Omar | Marvin only | Omar, Dwight |
| 6 July | Henry Martinez | Dwight Lindqvist | Roy (to Sunday 12) | NOBODY | Marvin, Omar | Marvin only | Omar, Dwight |
| 13 July | Omar White | Douglas Williams | Henry | Roy only | Marvin, Omar | Roy, Marvin | Omar, Dwight |
| 20 July | Douglas Williams | Henry Martinez | Dwight | Roy only | Marvin, Omar | Roy, Marvin | Omar only. No second person |
| 27 July | Henry Martinez | Omar White | Nobody | Roy only | Marvin, Omar | Roy, Marvin | Omar, Dwight |
| 3 August | Dwight Lindqvist | Douglas Williams | Marvin | Roy only | Omar only | Roy only | Omar, Dwight |
| Can Roy get there in time? |   |   |   |   |   |   |   |
| Call reaches Roy (min after power loss) | 5 |   |   |   |   |   |   |
| Roy door to building (min) | 35 |   |   |   |   |   |   |
| Switching steps (min), assumption | 15 |   |   |   |   |   |   |
| Cooling back on (min) | 55 |   |   |   |   |   |   |
| Hall at 90 F (min, August 2024) | 60 |   |   |   |   |   |   |
| Minutes to spare | 5 |   |   |   |   |   |   |
| Hall temperature in the 3 August 2024 outage, cooling not switched over |   |   |   |   |   |   |   |
| Minutes | Hall (F) |   |   |   |   |   |   |
| 0 | 70 |   |   |   |   |   |   |
| 15 | 75 |   |   |   |   |   |   |
| 30 | 81 |   |   |   |   |   |   |
| 45 | 86 |   |   |   |   |   |   |
| 60 | 90 |   |   |   |   |   |   |
| 75 | 94 |   |   |   |   |   |   |
| 90 | 97 |   |   |   |   |   |   |
| 105 | 99 |   |   |   |   |   |   |
| That day the freezers were set at -80 C. ULT-21, -34 and -37 drifted to -66 C, a rise of 14 C in 2 h 45 min. All three are now set at -70 C with a limit of -60 C. The same rise would take them to about -56 C. |   |   |   |   |   |   |   |

… (3 more sheets in the original file: Other cold storage, Checks, Study log)

## Stillwater\_Disaster\_Recovery\_Plan.docx

[Open the file](output/Stillwater_Disaster_Recovery_Plan.docx) · Word document, 349 KB

Stillwater Biorepository, 1870 Stanley Avenue, Dayton. On-call phone **937-555-0140**

[TABLE]

##### Before you leave home. Four calls, five minutes

[TABLE]

##### Then pick your card

| **What you see**                                                           | **Go to**  | **Page**                                         |
|----------------------------------------------------------------------------|------------|--------------------------------------------------|
| Power is out. Generator is running                                         | **Card A** | [2](#card-a.-power-out-generator-running)        |
| Power is out. Generator is not running, or it stops                        | **Card B** | [5](#card-b.-generator-stopped-or-never-started) |
| We cannot use the building: fire, tornado, or water in the electrical room | **Card C** | [7](#card-c.-losing-the-building)                |
| Servers, temperature alarms or internet are down                           | **Card D** | [9](#card-d.-servers-alarms-and-records)         |

In the cards, times are hours and minutes since the power went out. The plan covers a 72-hour summer outage in a regional emergency, a generator failure inside it, and the loss of the building.

**Look-up pages:** switching and restart [4](#switching-mts-1-and-restarting) · freezer clocks and ice order [10](#freezer-clocks-and-ice-order) · dry ice rules [11](#dry-ice-rules) · fuel [12](#fuel-and-generator-load) · who decides, phones and cover [13](#who-decides-phones-and-cover) · where specimens go, who to tell [14](#where-specimens-go-and-who-to-tell) · answers for depositors [15](#four-questions-straight-answers) · actions [17](#actions) · forms [19](#hand-temperature-readings)

#### Card A. Power out, generator running

**Two things must happen in the first hour: hall cooling switched on, and fuel ordered.** The generator does neither for you.

| **Runs by itself within 10 seconds**                                                                                        | **Stays off until Roy switches MTS-1**                                                                                              | **Stays off**                                                                                             |
|-----------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| All 44 freezers, walk-in freezer and cooler, server room and its cooling, lab outlets, exit lights, fire alarm, door badges | **Freezer hall cooling (RTU-3)**, nitrogen room exhaust fan and oxygen alarm, electrical room sump pump, dock door motor and lights | Office lights and outlets, Room 104, lobby. Also keep off: office cooling (RTU-2) and water heater (WH-1) |

##### First hour

|     | **When**   | **Do this**                                                                                                                                                                                                           | **Who**              |
|-----|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------|
| ☐   | On arrival | Read the generator display. **54 to 56 kW is normal.** Write down the time, kW and tank gauge. Engine stopped: go to Card B.                                                                                          | On-call              |
| ☐   | On arrival | Walk the hall. Shut every door. Write down the hall temperature. Stay out of the nitrogen room.                                                                                                                       | On-call              |
| ☐   | By 1:00    | **Switch MTS-1.** Steps on page [4](#switching-mts-1-and-restarting). Nobody without current switching training touches a panel, even with Roy on the phone.                                                          | Roy                  |
| ☐   | By 1:00    | **Order fuel.** Twin Creek 937-555-0171. "Emergency delivery, fill to 90%." Write down the time. In a regional emergency it can take 36 hours. Orders can be canceled free until the truck is loaded, so do not wait. | Marvin, Roy or Henry |
| ☐   | By 1:30    | Print the box list for every freezer while the LIMS is up. Two copies: one in Room 104, one in the van. No boxes can leave without it.                                                                                | Douglas              |
| ☐   | By 1:30    | Shut down server Host C. Nothing on it is needed.                                                                                                                                                                     | Bryan                |

[TABLE]

##### Hours 1 to 4

|     | **When** | **Do this**                                                                                                                                                                                                                                                                                                                                          | **Who**             |
|-----|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| ☐   | 1:15     | Hall temperature falling? Nitrogen room fan running and oxygen alarm lit? Sump pump ready? If the hall is still warming, call Roy back.                                                                                                                                                                                                              | On-call             |
| ☐   | 2:00     | **Phone MVOTN Quality** if the power is still out. We owe them a call within 4 hours for any outage over 2 hours. See page [14](#who-to-tell-and-by-when).                                                                                                                                                                                           | Marvin or Christian |
| ☐   | 2:00     | Call the electric utility for a return time. Write it down. Ask again every 4 hours.                                                                                                                                                                                                                                                                 | On-call             |
| ☐   | 4:00     | No return time inside 2 hours: **cut the Class C loads** at the panels (page [4](#switching-mts-1-and-restarting)). That stock may be lost. The board committee has accepted this. Display should fall to about 65 kW.                                                                                                                               | Roy                 |
| ☐   | 4:00     | Any Class A freezer still set at −70 C: once the hall is under 75 F and the display is at 70 kW or less, **set it to −80 C**. It takes about 5 hours and buys hours if the generator fails. Until it is done, dry ice cannot arrive in time for nine Class A freezers, so if no return time is in sight, order one load now and hold it at the dock. | Omar                |

##### Every shift until the power is back

|     | **When**          | **Do this**                                                                                                                                                                | **Who**                             |
|-----|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| ☐   | Every hour        | Walk the hall and read the hall temperature. If text alarms are not working, read every freezer **every 30 minutes** on the form on page [19](#hand-temperature-readings). | On-call                             |
| ☐   | Every 2 h         | Read the gauge and kW. **Hours of fuel left = (gauge minus 10), divided by 2.** Compare with the hours until the truck.                                                    | On-call                             |
| ☐   | Every 12 h        | Check engine oil and coolant. Oil can be checked while it runs. Top up with 15W-40.                                                                                        | Roy                                 |
| ☐   | Truck arrives     | Unlock the fill cap. Fill to 90%. **Order the next load before the truck leaves.** Twin Creek takes one open order at a time.                                              | On-call; Marvin, Roy or Henry order |
| ☐   | One freezer fails | Move its boxes to ULT-10, which is kept empty and cold. About 35 minutes. Never mix MVOTN boxes with anyone else's.                                                        | Omar                                |

[TABLE]

##### When the utility comes back

|     | **When**   | **Do this**                                                                                                                                             | **Who**                |
|-----|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| ☐   | Automatic  | The automatic switches go back 30 minutes after the utility is steady. The engine then stops.                                                           | Nobody                 |
| ☐   | After that | At MP-2 open RTU-3. Move MTS-1 to UTILITY and padlock it. Close RTU-3, then RTU-2, WH-1, the lab and the Class C breakers.                              | Roy                    |
| ☐   | Same day   | Read every freezer, both walk-ins and, as a pair, every nitrogen vessel. Pull 30-day readings from the loggers. List anything that went over its limit. | Omar                   |
| ☐   | Same day   | Order a top-off to 90%. Tell depositors (page [14](#who-to-tell-and-by-when)). Write up the event log. Review within 5 working days.                    | Roy, Christian, Marvin |

#### Switching MTS-1 and restarting

For Roy, a Linden electrician, or anyone whose switching training is in date. **Dry floor only.** The MTS-1 key is in the electrical room key box. Limits from Hollis: hold no more than **80 kW**, add no more than **60 kW** at once.

##### Turn hall cooling on

|     | **Step**                                                                                                                           |
|-----|------------------------------------------------------------------------------------------------------------------------------------|
| ☐   | Generator display reads **56 kW or less**. Hall cooling and its neighbors add 23 kW. If it reads more, use "Late switch" below.    |
| ☐   | Panel EP-2: open **30/32/34** (lab outlets). Check **31/33/35** (feed to MTS-1) is closed.                                         |
| ☐   | Panel MP-2: open **1/3/5** (RTU-3), **7/9/11** (RTU-2) and **2/4** (WH-1).                                                         |
| ☐   | Unlock MTS-1. Move it from UTILITY to GENERATOR.                                                                                   |
| ☐   | Check the nitrogen room fan is running, its oxygen alarm is lit and the sump pump has power.                                       |
| ☐   | Panel MP-2: close **1/3/5** (RTU-3). Display should settle near **75 kW**. Over 80: open it again and cut Class C first.           |
| ☐   | Tag RTU-2 and WH-1 "Stay off". With them on, the panel draws 41 kW. That trips the 100 A breaker and takes the generator to 96 kW. |

**Late switch.** If the hall has been hot for an hour or more, every compressor is running and the generator is already near its limit. First open Class C, the cooler and Class B group 2 (below). Then do the steps above. Expect about 79 kW. Close group 2 again when the display falls to 67 kW, and within 1 hour in any case. If you cannot get to 56 kW, leave RTU-3 open and switch only the fan, alarm and pump.

##### Cut Class C

| **Panel** | **Open these breakers** | **What they are**                                         |
|-----------|-------------------------|-----------------------------------------------------------|
| EP-1      | 13, 18, 22              | ULT-13, ULT-18, ULT-22                                    |
| EP-2      | 8, 13, 19, 21           | ULT-30, ULT-35, ULT-41, ULT-43                            |
| EP-2      | 27/29                   | Walk-in cooler WIC-1. Kits and media, worth about \$6,000 |

Leave **EP-1 breaker 10** closed. ULT-10 is the cold spare.

##### Restart after the generator has been off

**Before anyone starts the engine, open the breakers for Blocks 2 to 5 and Class C.** If Roy is away, wait for Linden. If everything comes back at once the generator sees about 85 kW in one block. At 75 kW in May the contactors chattered.

| **Block** | **Put on**                                                                                                               | **Adds** | **Total** | **Breakers**                                                        |
|-----------|--------------------------------------------------------------------------------------------------------------------------|----------|-----------|---------------------------------------------------------------------|
| 1         | Life safety, servers, nitrogen controllers, walk-in freezer. Also the fan, alarm, pump and dock if MTS-1 is on GENERATOR | 24 kW    | 24        | Left closed from the start                                          |
| 2         | Class A freezers (16)                                                                                                    | 20 kW    | 44        | EP-1: 2, 3, 6, 7, 12, 16, 17, 19. EP-2: 1, 4, 6, 10, 11, 15, 16, 22 |
| 3         | Hall cooling, RTU-3                                                                                                      | 19 kW    | 63        | MP-2: 1/3/5                                                         |
| 4         | Class B group 1 (11)                                                                                                     | 14 kW    | 78        | EP-1: 1, 4, 9, 11, 15, 21. EP-2: 3, 5, 9, 12, 18                    |
| 5         | Class B group 2 (9). **Wait until the display reads 67 kW or less**                                                      | 12 kW    |           | EP-1: 5, 8, 14, 20. EP-2: 2, 7, 14, 17, 20                          |

Let the display settle between blocks. A freezer that has warmed to −60 C takes about 2 hours to get back to −70 C, and 6 h 35 min to −80 C. Leave Class C off. Add ULT-10 last.

#### Card B. Generator stopped or never started

[TABLE]

##### First 10 minutes. Phone first, then go in

|     | **When**    | **Do this**                                                                                                                                                                                                                                          | **Who**                 |
|-----|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| ☐   | 0:00        | **Edgemont, 937-555-0172.** Say: "Stillwater Biorepository, emergency order. Two thousand pounds to our dock now, **and two thousand more every 12 hours until we cancel.**" The follow-on loads come only if you ask in this first call.            | On-call                 |
| ☐   | 0:00        | **Roy** (0142), and **Hollis, 937-555-0177**: "Generator will not run." A technician comes within 4 hours. Roy or Marvin makes the Hollis call. **If Roy is away, Marvin calls Linden (0176) too:** someone has to open breakers before any restart. | Roy or Marvin           |
| ☐   | 0:05        | Call in **Omar, Dwight, Douglas and Henry**. Charging takes two pairs.                                                                                                                                                                               | On-call                 |
| ☐   | 0:10        | **Bellbrook, 937-555-0178.** "Start our four spare freezers and stand by." They need 10 hours to get cold.                                                                                                                                           | Omar, Douglas or Marvin |
| ☐   | Inside 0:15 | Servers have **20 minutes** of battery. Bryan shuts them down. See Card D.                                                                                                                                                                           | Bryan                   |

##### First hour, at the building

|     | **When**   | **Do this**                                                                                                                                                                                                                                                                             | **Who**             |
|-----|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| ☐   | On arrival | Look at the generator. Gauge above 10%? Emergency stop pressed? Any message on the display? Read it to Roy or Hollis. Engine running but freezers dead: that is a transfer switch, call Roy.                                                                                            | On-call             |
| ☐   | On arrival | **Keep freezer doors shut.** One minute open costs 20 to 40 minutes. Start reading displays every 30 minutes.                                                                                                                                                                           | On-call             |
| ☐   | Right away | **Use the dock bin.** Read page [11](#dry-ice-rules) first. It holds 100 to 300 lb, enough for 1 to 4 freezers at 75 lb each. Charge the first one on this list you can still reach in time: ULT-07 and ULT-26 by 0:40, ULT-33 by 1:15, ULT-03 by 1:25, ULT-17 by 1:30, ULT-19 by 2:15. | Two dry-ice trained |
| ☐   | 0:55       | Power or generator back and steady? Cancel the ice. After 60 minutes it is billed in full.                                                                                                                                                                                              | On-call             |

##### From hour 1

|     | **When**   | **Do this**                                                                                                                                                                                                                                                                                          | **Who**             |
|-----|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| ☐   | 1:00       | No power, and no firm fix inside 3 hours: **Marvin or Omar activates Tri-State**, 513-555-0179. Their −80 C truck comes within 12 hours. The fee is due even if we send it back.                                                                                                                     | Marvin or Omar only |
| ☐   | 1:00       | **Valley Pike**, 937-555-0175: send the 125 kW unit. Then **Linden**, 937-555-0176, to wire it. We have no connection point, so allow 24 hours for delivery plus 6 to 8 to connect. In a regional emergency there is no promised time. Do not count on it for day one.                               | Roy or Marvin       |
| ☐   | Within 4 h | **Phone MVOTN Quality.** Required within 4 hours of any reading over their limit.                                                                                                                                                                                                                    | Marvin or Christian |
| ☐   | About 3:10 | **Ice arrives.** Open the dock door by hand; its motor has no power. Read the rules on page [11](#dry-ice-rules). Charge in the order on page [10](#freezer-clocks-and-ice-order). Two pairs finish the first 13 freezers about 80 minutes after the truck pulls in, and all 26 in about 2 h 20 min. | Omar leads          |
| ☐   | By 8:00    | Walk-in freezer WIF-1 holds **11 hours**. If no power is expected, start its six carts to Bellbrook's walk-in now.                                                                                                                                                                                   | Henry               |
| ☐   | 8:00       | **Decide whether to move.** No power expected by hour 12: start the loads in Card C, in that order.                                                                                                                                                                                                  | Marvin, then Omar   |
| ☐   | Every 12 h | **Recharge the same freezers in the same order.** At 14 hours the test freezer was within 1 C of the MVOTN limit, so do not stretch it.                                                                                                                                                              | Omar                |

**Ten Class B freezers get no ice from the first load.** They are the last ten in the table that starts on page [10](#freezer-clocks-and-ice-order). Keep them shut. The Tri-State truck takes four of them in its first load.

**Nitrogen vessels:** do nothing. They hold at least 6 days without power or filling. Keep out of the room.

**When the generator comes back,** use the restart blocks on page [4](#restart-after-the-generator-has-been-off). Leave the dry ice in place and keep the hall doors open until the air is clear.

#### Card C. Losing the building

Use this when people cannot work in the building, or when its power cannot be put right in time. Both automatic switches, MTS-1 and the servers are in the lower level, so **a flood there loses the building's power even if the freezer hall is dry**.

[TABLE]

##### First hour

|     | **When**   | **Do this**                                                                                                                                                         | **Who**                 |
|-----|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| ☐   | 0:00       | Everyone out. **911.** Meet on the Stanley Avenue sidewalk, clear of the building and the nitrogen tank on the north side. Count heads.                             | Whoever is there        |
| ☐   | 0:05       | Tell the fire crew: liquid nitrogen room and bulk tank, dry ice, frozen human specimens. They walked the site in October 2025. The lobby Knox box has a master key. | On-call                 |
| ☐   | 0:10       | Call Marvin. **Marvin declares the building lost.** No answer in 15 minutes: Omar does.                                                                             | On-call                 |
| ☐   | 0:15       | **Bellbrook, 937-555-0178:** start the four spare freezers, send a technician to the dock. Two freezers are already cold.                                           | Omar, Douglas or Marvin |
| ☐   | 0:15       | **Tri-State, 513-555-0179:** activate. First truck within 12 hours, second load 8 hours after the first.                                                            | Marvin or Omar only     |
| ☐   | 0:15       | **Edgemont, 937-555-0172:** 2,000 lb and 2,000 lb every 12 hours, if our dock can be reached.                                                                       | On-call                 |
| ☐   | 0:30       | **Ridgeline:** start the restore, Order 1 on Card D. It is the only way to get a box list if we have no printed one.                                                | Bryan or Marvin         |
| ☐   | Within 4 h | **Phone MVOTN Quality,** before their specimens move if you can.                                                                                                    | Marvin or Christian     |

##### When the fire officer lets you in

|     | **When**  | **Do this**                                                                                                                                         | **Who**       |
|-----|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| ☐   | First     | Pairs only. Check the air. Freezers on power or still cold: leave shut until their load is ready.                                                   | Omar          |
| ☐   | Each load | **Box list first**, with positions. Neither site takes a box without one, and the MVOTN contract requires it. Pack, label, check the list, sign it. | Douglas       |
| ☐   | Each load | Handle every box as infectious: gloves, coat, eye protection. Pack every Tri-State box as UN3373 Category B.                                        | Packing pairs |
| ☐   | Driving   | Omar, Dwight or Henry. Cargo vent open, nobody in the back. About 25 minutes to Bellbrook, about 2 hours for a round trip.                          | Driver        |

##### What moves, and in what order

| **Load**   | **Freezers**                                                                                           | **Boxes** | **To**            | **Earliest**      |
|------------|--------------------------------------------------------------------------------------------------------|-----------|-------------------|-------------------|
| Van 1      | ULT-07, ULT-26, and 48 boxes from ULT-33                                                               | 408       | Bellbrook         | 1 h               |
| Van 2      | ULT-03                                                                                                 | 422       | Bellbrook         | 1 h               |
| Van, carts | Six carts from WIF-1, as many as fit each trip                                                         | 6 carts   | Bellbrook walk-in | 1 h, done by 11 h |
| Van 3      | ULT-12                                                                                                 | 437       | Bellbrook         | 10 h              |
| Van 4      | ULT-38                                                                                                 | 446       | Bellbrook         | 10 h              |
| Van 5      | ULT-19, and the other 134 from ULT-33                                                                  | 480       | Bellbrook         | 10 h              |
| Van 6      | ULT-17 and ULT-44. Own freezer, not with MVOTN                                                         | 475       | Bellbrook         | 10 h              |
| Truck 1    | ULT-02, ULT-06, ULT-16, ULT-28, ULT-23, ULT-32, ULT-37, ULT-08, ULT-24, ULT-39, ULT-05, ULT-14, ULT-20 | 3,793     | Tri-State         | 12 h              |
| Truck 2    | ULT-01, ULT-04, ULT-09, ULT-11, ULT-15, ULT-21, ULT-25, ULT-27, ULT-29, ULT-31, ULT-34, ULT-36, ULT-40 | 3,772     | Tri-State         | 20 h              |
| Last       | ULT-42. Stays on dry ice until a place is found                                                        | 216       | See below         |                   |

- **Shaded loads are MVOTN.** Their specimens go to Bellbrook and nowhere else without written OK from MVOTN Quality. They never share a freezer.

- **Do not swap destinations,** even if there is room. Each follows a contract. Only Marvin or Omar may change one.

- **We are about one freezer short.** With the sharing rules applied, the two sites hold all but 186 boxes. ULT-42 waits on dry ice while Marvin asks both sites for one more.

- **Class C stays behind.**

- **Nitrogen vessels stay where they are.** They need no power and hold 6 to 9 days from the low-fill mark. Two trained people fill them by hand once the room is safe. Moraine can refill the bulk tank within 48 hours (937-555-0174). We have **no agreed place to move them to**; finding one is action 12.

##### If nobody can get back in

Freezers without power hold only as long as the clocks on page [10](#freezer-clocks-and-ice-order). Say so plainly to depositors. When entry is allowed, read and photograph every display, keep everything frozen, and **throw nothing away**. The depositor decides what is still usable.

##### The days after

- **Working from:** home, by internet to Ridgeline. Email and phones are outside the building and keep working. We can go four weeks without new receipts.

- **Bellbrook space lasts 30 days.** By day 10 Marvin decides: repair, or find longer storage.

- **Coming back:** power and cooling steady for 48 hours, freezers empty and at temperature for 24 hours, alarms tested to the on-call phone. Then return by depositor, Class A first, each box checked against its list. Christian releases each collection.

#### Card D. Servers, alarms and records

**Temperature alarms come back first by hand, not by computer.** If texts stop for any reason, start reading displays every 30 minutes. The loggers keep their own readings for 30 days, so the record is not lost.

| **What happened**                                | **Do this**                                                                                                                                                                                                                                     | **Who** |
|--------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| **Generator failed.** Battery runs 20 minutes    | Shut down in this order: Host C, PRT01, LIMS01, FS01, SQL01, KEY01, MON01, DC01 last. Start hand readings. If no power is expected within 4 hours and we have no printed box list, start a Ridgeline restore and use it to look things up only. | Bryan   |
| **Internet is down.** Alarms run but cannot text | Hand readings every 30 minutes until a test text reaches the on-call phone. This happened for 3 hours in August 2023.                                                                                                                           | On-call |
| **Server room lost,** freezers still running     | Hand readings. Call Ridgeline, Order 2.                                                                                                                                                                                                         | Bryan   |
| **Building lost**                                | Call Ridgeline, Order 1.                                                                                                                                                                                                                        | Bryan   |

##### Restoring from Ridgeline Backup

Only **Bryan (0144) or Marvin** can ask. Ridgeline restores one system at a time to its own servers in Indiana, and staff connect over the internet. They cannot open our copies without our passphrase. **Today both copies of the passphrase are inside the building. Get it out (action 4), or a lost building means lost records.**

| **Order 1. Building lost**        | **Ready after the call** | **Order 2. Freezers still running** | **Ready after the call** | **Our target**  |
|-----------------------------------|--------------------------|-------------------------------------|--------------------------|-----------------|
| 1 DC01 sign-on                    | 2 h 35                   | 1 DC01 sign-on                      | 2 h 35                   |                 |
| 2 SQL01 databases                 | 7 h 30                   | 2 **MON01 alarms**                  | 3 h 00                   | 1 h, **missed** |
| 3 **LIMS01, after 1 h of checks** | **9 h 20**               | 3 SQL01 databases                   | 7 h 50                   |                 |
| 4 KEY01 passwords                 | 8 h 35                   | 4 **LIMS01, after 1 h of checks**   | **9 h 45**               | 8 h, **missed** |
| 5 MON01 alarms                    | 9 h 00                   | 5 KEY01 passwords                   | 9 h 00                   |                 |
| 6 FS01 file shares                | 27 h 05                  | 6 FS01 file shares                  | 27 h 05                  | 72 h, met       |

Whether the loggers can reach MON01 at Ridgeline has not been tried, so keep hand readings going until a test text comes through. No full restore has been tested. Treat these times as best case.

##### Until the LIMS is back

- No pulls and no receipts. Only moves in Cards B and C, each written on the box list and signed by two people.

- Handwritten labels with two initials. The label printer license is a USB stick in Host B and will not come back with the restore.

- **Expect a gap in the records.** The offsite copy is between 11 and 39 hours old, depending on the time of day. Re-enter from paper: Douglas enters, a second person checks.

- If the servers were only switched off, use the LIMS here when power returns. Do not enter anything new at Ridgeline in the meantime.

#### Freezer clocks and ice order

Hours and minutes from losing power to the depositor's limit, at today's settings. Doors shut, hall at 70 F. **Hall above 80 F: take a fifth off.** Limits: **−65 C for MVOTN, −60 C for everyone else**, at the warmest shelf.

(picture)

"Set at" was right on 12 June. Read the display. If it says −80, use the last clock column. ULT-12 reads 1 C warm; act on what it shows. Charge from the top, 75 lb each. One load does 26. Shaded rows are MVOTN.

| **Ice order** | **Freezer**                                                                       | **Row** | **Held for** | **Class** | **Set at** | **Clock now** | **Clock at −80** | **Goes to** |
|---------------|-----------------------------------------------------------------------------------|---------|--------------|-----------|------------|---------------|------------------|-------------|
|               | **Still inside the limit when ice arrives at 3:10. Charge these first**           |         |              |           |            |               |                  |             |
| 1             | **ULT-38**                                                                        | D       | MVOTN        | A         | −80 C      | 4:10          | 4:10             | Bellbrook   |
| 2             | **ULT-23**                                                                        | C       | Other        | A         | −70 C      | 4:35          | 8:45             | Tri-State   |
| 3             | **ULT-44**                                                                        | D       | Other        | A         | −70 C      | 4:35          | 8:45             | Bellbrook   |
| 4             | **ULT-01**                                                                        | A       | Other        | B         | −70 C      | 4:35          | 8:45             | Tri-State   |
| 5             | **ULT-15**                                                                        | B       | Other        | B         | −70 C      | 4:35          | 8:45             | Tri-State   |
| 6             | **ULT-40**                                                                        | D       | Other        | B         | −70 C      | 4:35          | 8:45             | Tri-State   |
| 7             | **ULT-32**                                                                        | C       | Other        | A         | −80 C      | 4:50          | 4:50             | Tri-State   |
| 8             | **ULT-16**                                                                        | B       | Other        | A         | −80 C      | 5:40          | 5:40             | Tri-State   |
| 9             | **ULT-08**                                                                        | A       | Other        | B         | −80 C      | 5:40          | 5:40             | Tri-State   |
| 10            | **ULT-29**                                                                        | C       | Other        | B         | −80 C      | 5:40          | 5:40             | Tri-State   |
| 11            | **ULT-12**                                                                        | B       | MVOTN        | A         | −80 C      | 6:25          | 6:25             | Bellbrook   |
| 12            | **ULT-06**                                                                        | A       | Other        | A         | −80 C      | 8:45          | 8:45             | Tri-State   |
| 13            | **ULT-25**                                                                        | C       | Other        | B         | −80 C      | 8:45          | 8:45             | Tri-State   |
|               | **Past the limit by then. Charge next, to keep them frozen**                      |         |              |           |            |               |                  |             |
| 14            | **ULT-19**                                                                        | B       | MVOTN        | A         | −70 C      | 2:15          | 6:25             | Bellbrook   |
| 15            | **ULT-02**                                                                        | A       | Other        | A         | −70 C      | 3:00          | 5:40             | Tri-State   |
| 16            | **ULT-03**                                                                        | A       | MVOTN        | A         | −70 C      | 1:25          | 4:10             | Bellbrook   |
| 17            | **ULT-37**                                                                        | D       | Other        | A         | −70 C      | 3:00          | 5:40             | Tri-State   |
| 18            | **ULT-28**                                                                        | C       | Other        | A         | −70 C      | 2:30          | 4:50             | Tri-State   |

… (the rest is in the original file)
