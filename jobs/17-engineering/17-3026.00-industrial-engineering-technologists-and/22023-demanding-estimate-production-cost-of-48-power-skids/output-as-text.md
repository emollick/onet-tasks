# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Culebra\_Creek\_Phase2\_Cost\_Estimate.xlsx

[Open the file](output/Culebra_Creek_Phase2_Cost_Estimate.xlsx) · Excel workbook, 414 KB

**Sheet: Summary**

| Culebra Creek Phase 2: 48 PS-750 skids, Rev C. Production cost estimate |   |   |   |   |   |
|---|---|---|---|---|---|
| Cost to build and crate at the dock, per IE-M-07 Section 7. Excludes SG&amp;A, warranty reserve, freight out and profit (7.1). All figures are live links. |   |   |   |   |   |
| 1. Cost of the order |   |   |   |   |   |
|   | Full cost, per skid | Full cost, order | Out-of-pocket, per skid | Out-of-pocket, order |   |
| 48 PS-750 skids, Rev C | 121584 | 5836000 | 107436 | 5156900 |   |
| Range on the restart: low |   | 5745700 |   | 5110000 |   |
| Range on the restart: high |   | 5906400 |   | 5193400 |   |
| 2. How we build it: one ten-person day crew, Brazos harnesses on the first 12 skids, ten-hour days through March 5 |   |   |   |   |   |
| Recommended plan | Ship 1 | Ship 2 | Ship 3 | Ship 4 | Ship 5 |
| Ship date | 2026-12-18 | 2027-01-29 | 2027-02-26 | 2027-03-25 | 2027-04-30 |
| Skids due to date | 11 | 20 | 29 | 38 | 48 |
| Hours available | 2464 | 4488 | 6248 | 7761.6 | 9451.2 |
| Hours needed | 2306.13 | 4245.02 | 5977.45 | 7561.13 | 9203.14 |
| Margin | 157.872 | 242.975 | 270.552 | 200.472 | 248.064 |
| Makes the date? | YES | YES | YES | YES | YES |
| Plans | A. No harness sets | B. Recommended | C. Second shift | D. 48 sets | E. 24 sets |
| Makes all five dates? | NO | YES | YES | YES | YES |
| Cell 4 hours, order | 9534.74 | 9203.14 | 10674.3 | 7793.57 | 8831.53 |
| Out-of-pocket against B | -13139.6 | 0 | 52268.1 | 19877.7 | 9577.51 |
| Full cost against B | -111.846 | 0 | 114526 | -37442.3 | -5262.36 |
| Plan C makes 12/18 only if the night crew starts as far along as days. If not, skids ahead at 12/18: |   |   |   |   | -2 |
| 3. The 160 hours |   |   |   |   |   |
| Average Cell 4 hours per skid we can stand behind | 192 |   |   |   |   |
| Order hours | 9203.14 |   |   |   |   |
| Hours short at 160 flat, order | 1523.14 |   |   |   |   |
| value at full cost | 136900 |   |   |   |   |
| value out-of-pocket | 71100 |   |   |   |   |
| 4. Copper, \$0.50 a pound |   |   |   |   |   |
| Full cost, order | 37400 |   |   |   |   |
| Out-of-pocket, order | 36100 |   |   |   |   |
| Checks (all should read OK) |   |   |   |   |   |
| Ticket hours in = hours used by job, operation and burden codes | OK |   |   |   |   |
| Cell 4 hours on Estimate = Cell4\_Hours | OK |   |   |   |   |
| Closed-form order hours = skid-by-skid sum | OK |   |   |   |   |
| Plan B on Plans = Estimate | OK |   |   |   |   |
| All 48 skids complete in Daily\_Build and on time | OK |   |   |   |   |
| No day over the hours available in Daily\_Build | OK |   |   |   |   |
| Harness sets at or above the 12-set minimum | OK |   |   |   |   |
| Sheet guide |   |   |   |   |   |
| Inputs and In\_ sheets | Every input, once, with its source |   |   |   |   |
| History, Learning, BCM\_Std, Material, Copper | How each piece of the cost is built |   |   |   |   |
| Cell4\_Hours, Ship\_Dates, Daily\_Build | Skid by skid hours; hours needed against available; the day-by-day proof |   |   |   |   |
| Plan\_Hours, Plans | Plans compared on dates and dollars |   |   |   |   |
| Estimate, Hours\_160, Assumptions | The answer, the 160 reply, and what each assumption is worth |   |   |   |   |
| Memo\_Tie | Every memo figure and its cell |   |   |   |   |

**Sheet: Inputs**

| Inputs. Every input is entered once, here or on the In\_ data sheets |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Blue on yellow = input. Everything else in the workbook is a formula. Raw data sheets: In\_BOM, In\_TimeStudy, In\_Tickets, In\_SerialLog, In\_Calendar. |   |   |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   | Source and note |   |
| 1. Order and dates |   |   |   |   |   |   |   |   |
| Skids on the order | 48 | skids |   |   |   |   | Huang memo 7/15/2026; Kelley e-mail 7/14/2026 |   |
| First serial number | 27 | PS750-0xx |   |   |   |   | ECN-2291 effectivity: PS750-027 and up |   |
| Cell 4 start | 2026-11-02 |   |   |   |   |   | Shaw memo 7/10/2026: PS-500 has the cell through 10/30, nothing staged before 11/2 |   |
| Skid out of Cell 4 before ship date | 5 | working days |   |   |   |   | Shaw memo 7/10/2026. Counted on the plant calendar, holidays skipped |   |
| Ship dates and cumulative skids |   |   |   |   |   |   |   | Group starts after |
| Ship date 1 / skids to date | 2026-12-18 | 11 |   |   |   |   | Kelley e-mail 7/14/2026. Quantities are to date, not per month. Early is fine. | 0 |
| Ship date 2 / skids to date | 2027-01-29 | 20 |   |   |   |   |   | 11 |
| Ship date 3 / skids to date | 2027-02-26 | 29 |   |   |   |   |   | 20 |
| Ship date 4 / skids to date | 2027-03-25 | 38 |   |   |   |   |   | 29 |
| Ship date 5 / skids to date | 2027-04-30 | 48 |   |   |   |   |   | 38 |
| 2. Cell 4 capacity |   |   |   |   |   |   |   |   |
| People on days, maximum | 10 | people |   |   |   |   | Shaw memo 7/10/2026 |   |
| Straight-time day | 8 | paid hr/person |   |   |   |   | Shaw memo 7/10/2026 |   |
| Overtime limit | 2 | paid hr/person/day |   |   |   |   | Shaw memo 7/10/2026. Monday to Friday only, no weekends, no day over ten hours |   |
| Paid hours that land on tickets | 0.88 | of paid hours |   |   |   |   | Shaw memo 7/10/2026, straight time and overtime both. The rest is in variable burden |   |
| Skids in the cell at once, maximum | 4 | skids |   |   |   |   | In\_Tickets: never more than 4 skids ticketed on one day across both jobs |   |
| Full-time people on one skid, maximum | 4 | people |   |   |   |   | Judgment. Two-skid days 3/2 to 3/5/2026 booked 42 to 58 hr, or 3 to 4 full-time people on each skid |   |
| Margin wanted at each date for skids in process | 150 | ticket hr |   |   |   |   | Judgment. Hours on later skids when S/N 024 and 025 left the cell were 146 and 182; Daily\_Build shows 156 on 12/11 |   |
| 3. Recommended plan settings |   |   |   |   |   |   |   |   |
| Brazos harness sets, first skids on the order | 12 | sets |   |   |   |   | Decision. 12 is the minimum order, and every skid in the first shipment needs one |   |
| Last ten-hour day | 2027-03-05 |   |   |   |   |   | Decision. Ten-hour days from 11/2 through this date, then eights. Keeps the margin above at every date |   |
| 4. Labor and burden rates |   |   |   |   |   |   |   |   |
| Department | Base wage \$/hr | Payroll tax | Benefits \$/hr | Variable burden \$/hr | Fixed burden \$/hr |   |   |   |
| 20 Fabrication | 26.1 | 0.082 | 6.85 | 14.8 | 52.4 |   | FY26\_labor\_and\_burden\_rates.xlsx, reissued 6/30/2026. Charged on ticket hours, codes 10 and 20 (note 1) |   |
| 44 Cell 4 | 27.4 | 0.082 | 6.85 | 9.6 | 43.2 |   |   |   |
| 60 Production test | 34.5 | 0.082 | 6.85 | 8.1 | 47.9 |   |   |   |
| 70 Ship | 22.3 | 0.082 | 6.85 | 5.2 | 21.5 |   |   |   |
| General wage increase on base wage | 0.03 |   |   |   |   |   | FY26\_labor\_and\_burden\_rates.xlsx note 2. Benefits and burden do not move |   |
| Effective date of increase | 2027-01-04 |   |   |   |   |   | FY26\_labor\_and\_burden\_rates.xlsx note 2 |   |
| Overtime half-time premium | 0.5 | of base wage |   |   |   |   | FY26\_labor\_and\_burden\_rates.xlsx note 6. Carries payroll tax only. Charged to the order because the order causes it |   |
| Second-shift differential | 1.9 | \$/hr |   |   |   |   | FY26\_labor\_and\_burden\_rates.xlsx note 8, added to base wage |   |
| Material burden | 0.035 | of purchases |   |   |   |   | FY26\_labor\_and\_burden\_rates.xlsx note 7. Salaried and permanent positions, so full cost only |   |
| 5. Learning, rework, test |   |   |   |   |   |   |   |   |
| Restart unit for Phase 2 | 5 | unit |   |   |   |   | Judgment. J-43052 restarted at unit 4.8 after six months away with 5 of 10 people back (Learning). Phase 2: eight months, 4 of 10 back |   |
| Crew returning: J-41877 to J-43052 | 5 | of 10 |   |   |   |   | In\_Tickets badges on both jobs: 4139, 4188, 4226, 4260, 4291 |   |
| Crew returning: J-43052 to Phase 2 | 4 | of 10 |   |   |   |   | Shaw memo 7/10/2026: 4139, 4226, 4347, 4368. The other six have never worked on a PS-750 |   |
| BCM: first Phase 2 skid is unit | 1 | unit |   |   |   |   | New work. Nobody has built it on the floor; two lab mock-ups not counted |   |
| Unit at which a standard applies | 100 | unit |   |   |   |   | IE-M-07 Section 7, 7.3 |   |
| Personal, fatigue and delay allowance | 0.14 | of normal |   |   |   |   | IE-M-07 Section 7, 7.3, on all attended work |   |
| Purchased harness skids teach harness building? (0 = no, 1 = yes) | 0 | switch |   |   |   |   | Judgment. Harness building starts at the restart unit on the first skid we wire ourselves. See Assumptions 5 |   |
| Exclude NCR 25-0417 hours from rework? (1 = yes) | 1 | switch |   |   |   |   | Vendor bus fault, vendor paid, suspect lot ended at S/N 007. All other rework stays |   |
| BCM channel check added to Op 70 | 1.5 | ticket hr/skid |   |   |   |   | ECN-2291 section 4. Measured ticket time, so no realization factor |   |
| Working days: fabrication start before Cell 4 start | 9 | working days |   |   |   |   | In\_Tickets: about nine days on J-43052. Used only to place fabrication hours before or after the wage increase |   |
| 6. Copper |   |   |   |   |   |   |   |   |
| COMEX average, June 2026 | 5.64 | \$/lb |   |   |   |   | Quote packet cover, A. Romero 7/13/2026 |   |
| Transformer copper base | 5.25 | \$/lb |   |   |   |   | Hill Country HCM-26-1174 |   |
| Transformer adjustment per \$0.01/lb | 11.5 | \$/unit |   |   |   |   | Hill Country HCM-26-1174, up or down |   |
| Bus conversion and plating | 1.72 | \$/lb |   |   |   |   | Gulf Bend GBC-5508, on gross shipped weight |   |
| Return on clean drops | 0.72 | of COMEX |   |   |   |   | Gulf Bend GBC-5508 |   |
| Finished bus weight | 331 | lb/skid |   |   |   |   | BOM line 90: gross 412 lb, finished 331 lb. Gross is on In\_BOM |   |
| Copper move to test | 0.5 | \$/lb |   |   |   |   | Huang memo 7/15/2026 |   |
| 7. Quotes, unit price by total order quantity |   |   |   |   |   |   |   |   |
| Item | From qty | Price | From qty | Price | From qty | Price | Source |   |
| TX-750-K13 | 1 | 24600 |   |   |   |   | Hill Country HCM-26-1174, valid to 9/11/2026, 12 weeks to first six. Before copper adjustment |   |
| STS-1200-3P | 1 | 19480 | 24 | 18950 |   |   | Kestrel K-40916, firm, valid to 10/5/2026 |   |
| CB-1200-LSIG | 1 | 3790 |   |   |   |   | Mission MES-772310, valid to 9/30/2026, firm through 4/30/2027 |   |

… (29 more rows in the original file)

**Sheet: In\_BOM**

| Input: PS-750 Rev C BOM export, run 7/13/2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source: PS750\_BOM\_RevC\_export.xlsx. Quantities per skid and January standards as exported. |   |   |   |   |   |   |   |   |
| Line | Item | Description | Rev C change | Qty per skid | UM | Std cost \$/UM (1/5/2026) | Class | Make/buy |
| 10 | TX-750-K13 | Transformer, 750 kVA, 480-415Y/240, K-13, Cu wound, 150C rise |   | 1 | EA | 23150 | XFMR | B |
| 20 | STS-1200-3P | Static transfer switch module, 1200 A, 3-pole |   | 1 | EA | 18400 | STS | B |
| 30 | CB-1200-LSIG | MCCB 1200 A, 65 kA, LSIG electronic trip |   | 2 | EA | 3865 | GEAR | B |
| 40 | CB-0400-TM | MCCB 400 A, 65 kA, thermal-mag |   | 4 | EA | 1012 | GEAR | B |
| 50 | CB-0225-TM | MCCB 225 A, 65 kA, thermal-mag |   | 6 | EA | 584 | GEAR | B |
| 60 | PNL-42-400 | Panelboard interior, 42-circuit, 400 A, Cu bus |   | 4 | EA | 1178 | GEAR | B |
| 70 | BCB-1P20 | Branch breaker, bolt-on, 1P 20 A, 22 kA |   | 96 | EA | 18.6 | GEAR | B |
| 80 | BCB-3P60 | Branch breaker, bolt-on, 3P 60 A, 22 kA |   | 24 | EA | 121.5 | GEAR | B |
| 90 | BUS-CU-SP | Bus bar, copper C110, silver plated, cut from stock bar. Gross 412 lb, finished 331 lb per skid |   | 412 | LB | 6.05 | COPPER | B |
| 100 | SPD-200 | Surge protective device, 200 kA/mode, UL 1449 Type 2 |   | 1 | EA | 1265 | ELEC | B |
| 110 | EPO-KIT | Emergency power off station and relay kit |   | 1 | EA | 348 | ELEC | B |
| 120 | PLC-MON-01 | Skid monitoring controller, 24 VDC |   | 1 | EA | 1490 | ELEC | B |
| 130 | HMI-10 | Operator panel, 10 in |   | 1 | EA | 865 | ELEC | B |
| 140 | PWR-24-10 | Power supply, 24 VDC 10 A, DIN |   | 2 | EA | 142 | ELEC | B |
| 150 | MTR-PQ-3 | Power quality meter, 3-phase, main |   | 2 | EA | 932 | ELEC | B |
| 160 | MTR-PNL-1 | Panel kWh meter, single point | DELETED ECN-2291 | 4 | EA | 268 | ELEC | B |
| 170 | CT-1200-5 | Current transformer, 1200:5, main |   | 6 | EA | 61 | ELEC | B |
| 180 | CT-0400-5 | Current transformer, 400:5, panel feed | DELETED ECN-2291 | 12 | EA | 27.5 | ELEC | B |
| 190 | PT-480-120 | Control power transformer, 480-120 V, 1 kVA |   | 2 | EA | 198 | ELEC | B |
| 200 | CBL-535-DLO | Power cable, DLO 535 kcmil, 2 kV, incl. cut loss |   | 186 | FT | 14.35 | CABLE | B |
| 210 | CBL-4/0-DLO | Power cable, DLO 4/0, 2 kV, incl. cut loss |   | 142 | FT | 6.1 | CABLE | B |
| 220 | CBL-2-THHN | Wire, 2 AWG THHN Cu, incl. cut loss |   | 260 | FT | 1.38 | CABLE | B |
| 230 | LUG-535-2H | Compression lug, 535 kcmil, 2-hole |   | 44 | EA | 16.9 | HDWE | B |
| 240 | LUG-4/0-2H | Compression lug, 4/0, 2-hole |   | 52 | EA | 6.35 | HDWE | B |
| 250 | WIR-CTL-KIT | Control wire, ferrules and markers, harness W1-W14, kitted by stores |   | 1 | KIT | 146 | CTRL | B |
| 260 | TB-DIN-4 | Terminal block, DIN, 4 mm2 |   | 212 | EA | 1.16 | CTRL | B |
| 270 | RLY-ICE-24 | Interface relay, 24 VDC, with socket |   | 18 | EA | 11.8 | CTRL | B |
| 280 | DUCT-2X3 | Wire duct, 2 x 3 in, with cover |   | 64 | FT | 3.45 | CTRL | B |
| 290 | FRM-STL-A36 | Base frame steel, A36 tube and channel |   | 1480 | LB | 0.94 | STEEL | B |
| 300 | SHT-GALV-12 | Sheet, 12 ga galvannealed, enclosure |   | 1165 | LB | 0.88 | STEEL | B |
| 310 | DR-GSK-EP | Door gasket, EPDM |   | 74 | FT | 1.22 | HDWE | B |
| 320 | LATCH-3PT | Three-point latch with handle |   | 6 | EA | 47.5 | HDWE | B |
| 330 | HNG-CONC | Concealed hinge, steel |   | 18 | EA | 9.4 | HDWE | B |
| 340 | INS-STD-2.5 | Standoff insulator, 2.5 in, glass polyester |   | 68 | EA | 7.85 | HDWE | B |
| 350 | BRR-GPO3 | Barrier sheet, GPO-3, 1/4 in |   | 46 | SF | 13.2 | HDWE | B |
| 360 | HW-GR5-BUS | Bus joint hardware kit, Gr 5, Belleville washers |   | 1 | KIT | 318 | HDWE | B |
| 370 | FAN-EC-250 | Fan, EC, 250 mm, with guard |   | 6 | EA | 172 | ELEC | B |
| 380 | FLT-PL-20 | Filter, pleated, 20 x 20 |   | 4 | EA | 11.6 | HDWE | B |
| 390 | PNT-PWD-61 | Powder coat, ANSI 61 gray |   | 38 | LB | 4.75 | STEEL | B |
| 400 | LBL-SET-B | Label and nameplate set, UL 891 |   | 1 | SET | 124 | HDWE | B |
| 410 | CRATE-PS | Export crate and shrink wrap, PS-series |   | 1 | EA | 685 | PACK | B |
| 420 | SHK-TILT | Shock and tilt indicators |   | 4 | EA | 12.4 | PACK | B |
| 430 | BCM-42 | Branch circuit monitor board, 42-channel | ADDED ECN-2291 | 4 | EA |   | BCM | B |
| 440 | CTS-21 | Split-core CT strip, 21-position | ADDED ECN-2291 | 8 | EA |   | BCM | B |
| 450 | CBL-BCM-RJ | BCM comm cable, shielded, 10 ft | ADDED ECN-2291 | 5 | EA |   | BCM | B |
| 460 | BRK-BCM | BCM mounting bracket, 14 ga | ADDED ECN-2291 | 4 | EA | 13.8 | HDWE | B |
| Deleted lines stay on the export at their Rev B quantity until the ECN closes. They are priced at zero on the Material sheet. Lines 430 to 450 have no standard and are quoted by Trellis. |   |   |   |   |   |   |   |   |

**Sheet: In\_TimeStudy**

| Input: time study TS-26-031 readings, decimal minutes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: TS-26-031\_BCM\_time\_study.xlsx. Flagged readings kept in their own columns so the averages skip them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| El. | Element | Unit | Units per skid | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| 1 | Read redline, lay out panel and gather parts (last part on bench) | panel | 4 | 5.97 | 6.36 | 5.99 | 5.94 | 5.63 | 5.99 | 6.66 | 6.31 | 6.62 | 6.22 | 6.3 | 6.19 |
| 2 | Mount CT strip on panel bus cover, 4 screws (driver down) | strip | 8 | 3.43 | 4.06 | 3.98 | 3.97 | 3.43 | 3.41 | 6.90\* | 3.73 | 3.93 | 3.84 | 3.98 | 3.69 |
| 3 | Mount BCM board and bracket, bond ground (torque click) | board | 4 | 7.42 | 7.46 | 7.04 | 7.99 | 7.52 | 7.78 | 7.05 | 7 | 7.16 | 7.26 | 7.55 | 7.4 |
| 4 | Pass breaker lead through CT window, dress and tie (tie cut) | lead | 168 | 0.6 | 0.57 | 0.59 | 2.35\* | 0.58 | 0.63 | 0.64 | 0.55 | 0.62 | 0.69 | 0.52 | 0.6 |
| 5 | Strip, ferrule, land and mark one BCM conductor (tug test) | conductor | 186 | 0.7 | 0.66 | 0.74 | 0.71 | 0.62 | 0.76 | 0.75 | 0.77 | 0.8 | 1.94\* | 0.72 | 0.63 |
| 6 | Run and dress comm cable between boards (plug seated) | cable | 5 | 5.12 | 4.69 | 4.74 | 4.46 | 4.56 | 4.71 | 5.35 | 4.19 | 4.39 | 4.98 | 5.41 | 5.1 |
| 7 | Firmware load and auto-address, laptop connected (PASS on screen) | board | 4 | 17.67 | 17.6 | 17.94 | 17.81 | 17.77 | 18.02 | 18.03 | 17.92 | 17.93 | 17.95 | 18.09 | 17.97 |
| 8 | Point-to-point check of BCM conductors, read back (initial sheet) | conductor | 186 | 0.2 | 0.2 | 0.16 | 0.22 | 0.21 | 0.2 | 0.15 | 0.18 | 0.21 | 0.15 | 0.19 | 0.21 |
| Starred readings are stored as text, so AVERAGE skips them: element 2 reading 7 (dropped screw), element 4 reading 4 (stopped for supervisor), element 5 reading 10 (ferrule box empty). Interruptions are what the 14% allowance covers; counting them too would pay for them twice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Element 7 is a machine cycle. The operator watches it and cannot speed it up, so it is rated 100%, not 110%. The operator is there the whole time, so it stays in the standard and takes the 14%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: History**

| Job history: Cell 4 ticket hours by skid, J-41877 and J-43052 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SUMIFS on In\_Tickets. Code 10 = direct, code 20 = rework. Codes 70-72 are variable burden and are not job hours (7.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Job | Build no. | Op 30 | Op 40 | Op 50 | Op 60 | Direct (code 10) | Rework all (code 20) | of which NCR 25-0417 | Rework carried | All in: 10 + 20 | Vendor harness? | Op 10 | Op 20 | Op 70 |
| PS750-001 | J-41877 | 1 | 103.5 | 84.5 | 54.6 | 158.1 | 400.7 | 25.1 | 0 | 25.1 | 425.8 | 0 | 22.4 | 9.3 | 14.2 |
| PS750-002 | J-41877 | 2 | 89.1 | 72.6 | 44.6 | 122.6 | 328.9 | 16.5 | 0 | 16.5 | 345.4 | 0 | 21.4 | 9.7 | 14.3 |
| PS750-003 | J-41877 | 3 | 80.5 | 64.5 | 42.4 | 102.3 | 289.7 | 49.7 | 26.5 | 23.2 | 339.4 | 0 | 21.3 | 10.5 | 14.3 |
| PS750-004 | J-41877 | 4 | 79.5 | 57.2 | 39.6 | 95.7 | 272 | 40.4 | 24 | 16.4 | 312.4 | 0 | 21.2 | 9.6 | 13.8 |
| PS750-005 | J-41877 | 5 | 71.8 | 56.5 | 40.3 | 86.1 | 254.7 | 39.1 | 21.5 | 17.6 | 293.8 | 0 | 22.8 | 9.6 | 14 |
| PS750-006 | J-41877 | 6 | 70.4 | 51.4 | 38 | 78.7 | 238.5 | 30.5 | 17 | 13.5 | 269 | 0 | 22.3 | 10.2 | 14 |
| PS750-007 | J-41877 | 7 | 67.4 | 51.3 | 36.9 | 76.5 | 232.1 | 32.1 | 13.5 | 18.6 | 264.2 | 0 | 20.7 | 10.1 | 14.3 |
| PS750-008 | J-41877 | 8 | 66.6 | 49.1 | 35.9 | 73.6 | 225.2 | 14.4 | 0 | 14.4 | 239.6 | 0 | 21.8 | 9.9 | 14.2 |
| PS750-009 | J-41877 | 9 | 64.2 | 49.6 | 33.9 | 70.5 | 218.2 | 15.5 | 0 | 15.5 | 233.7 | 0 | 22 | 9.7 | 14.1 |
| PS750-010 | J-41877 | 10 | 64.4 | 46.9 | 34.1 | 64.7 | 210.1 | 15.7 | 0 | 15.7 | 225.8 | 0 | 21.2 | 9.7 | 14.4 |
| PS750-011 | J-41877 | 11 | 61.3 | 46.5 | 32.5 | 63.9 | 204.2 | 13.6 | 0 | 13.6 | 217.8 | 0 | 22.2 | 9.6 | 14.2 |
| PS750-012 | J-41877 | 12 | 61.4 | 45 | 33.2 | 63.8 | 203.4 | 10.9 | 0 | 10.9 | 214.3 | 0 | 20.5 | 9.7 | 13.8 |
| PS750-013 | J-41877 | 13 | 59.4 | 44.9 | 31.5 | 59.3 | 195.1 | 13.7 | 0 | 13.7 | 208.8 | 0 | 21.5 | 10.3 | 14.6 |
| PS750-014 | J-41877 | 14 | 58.5 | 42.3 | 31.3 | 57.5 | 189.6 | 9.8 | 0 | 9.8 | 199.4 | 0 | 19.5 | 9.5 | 14.5 |
| PS750-015 | J-43052 | 15 | 73.4 | 56.6 | 39.7 | 87.7 | 257.4 | 17.2 | 0 | 17.2 | 274.6 | 0 | 21.5 | 9.3 | 13.9 |
| PS750-016 | J-43052 | 16 | 70 | 54.3 | 39.4 | 79.2 | 242.9 | 16.8 | 0 | 16.8 | 259.7 | 0 | 21.9 | 9.3 | 14.5 |
| PS750-017 | J-43052 | 17 | 66.5 | 51.6 | 36.2 | 76.8 | 231.1 | 13.7 | 0 | 13.7 | 244.8 | 0 | 21.7 | 9.3 | 14 |
| PS750-018 | J-43052 | 18 | 66.5 | 48.1 | 34.1 | 75.1 | 223.8 | 11.2 | 0 | 11.2 | 235 | 0 | 22.6 | 9.4 | 14.5 |
| PS750-019 | J-43052 | 19 | 66.9 | 46.6 | 34.7 | 65.4 | 213.6 | 11.5 | 0 | 11.5 | 225.1 | 0 | 22.3 | 10.3 | 14.4 |
| PS750-020 | J-43052 | 20 | 64.2 | 47.8 | 34.9 | 64.2 | 211.1 | 16.1 | 0 | 16.1 | 227.2 | 0 | 23 | 10 | 14.3 |
| PS750-021 | J-43052 | 21 | 63.6 | 46.1 | 34.2 | 63.8 | 207.7 | 14.6 | 0 | 14.6 | 222.3 | 0 | 21.4 | 9.6 | 14.4 |
| PS750-022 | J-43052 | 22 | 61.3 | 45.3 | 33.8 | 62.8 | 203.2 | 14.3 | 0 | 14.3 | 217.5 | 0 | 21.1 | 9.9 | 14.1 |
| PS750-023 | J-43052 | 23 | 59.9 | 43.8 | 31.6 | 18.4 | 153.7 | 8.7 | 0 | 8.7 | 162.4 | 1 | 21.7 | 9.8 | 14.2 |
| PS750-024 | J-43052 | 24 | 59.5 | 43.8 | 32.2 | 17.6 | 153.1 | 8.8 | 0 | 8.8 | 161.9 | 1 | 22.3 | 9.4 | 14.3 |
| PS750-025 | J-43052 | 25 | 59.8 | 42.5 | 31.2 | 55.7 | 189.2 | 13.8 | 0 | 13.8 | 203 | 0 | 20.9 | 9.6 | 14.2 |
| PS750-026 | J-43052 | 26 | 55.1 | 42.3 | 31.1 | 56.3 | 184.8 | 8.8 | 0 | 8.8 | 193.6 | 0 | 21.5 | 10.1 | 14.2 |
| Total |   |   | 1764.7 | 1331.1 | 941.9 | 1896.3 | 5934 | 482.5 | 102.5 | 380 | 6416.5 | 2 | 562.7 | 253.4 | 369.7 |
| Average |   |   |   |   |   |   |   |   |   |   |   |   | 21.6423 | 9.7462 | 14.2192 |
| Slope check, units 1 to 26 |   |   |   |   |   |   |   |   |   |   |   |   | 0.9979 | 0.9991 | 1.0024 |
| Rework carried in the estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rework excluding NCR 25-0417, % of Cell 4 direct hours |   |   |   |   |   |   | 0.064 |   |   |   |   |   |   |   |   |
| J-41877 alone |   |   |   |   |   |   | 0.0648 |   |   |   |   |   |   |   |   |
| J-43052 alone |   |   |   |   |   |   | 0.0629 |   |   |   |   |   |   |   |   |
| NCR 25-0417 share of all rework hours |   |   |   |   |   |   | 0.2124 |   |   |   |   |   |   |   |   |
| Rework including NCR 25-0417 |   |   |   |   |   |   | 0.0813 |   |   |   |   |   |   |   |   |
| NCR 25-0417 hours are identified by ticket comment and fall only on S/N 003 to 007. The rest (loose ferrules, reversed pairs, splice realign, cracked housings) ran at the same rate on both jobs, including the second, which had no suspect bus. It is ours and stays in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ops 10, 20, 70 and 80 show no learning over 26 skids (slope check about 100%), so the estimate carries the average of all 26. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Learning**

| Learning curves: unit form, hours for unit n = a x n^b, slope = 2^b |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fitted on J-41877 units 1 to 14, direct hours, log-log least squares. J-43052 is used to measure the restart. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operation | Units fitted | a (unit 1 hr) | b | Slope 2^b | R squared | Std error of fit | Restart unit measured on J-43052 |   |   |   |   |   |   |   |   |
| Op 30 | 1 to 14 | 103.373 | -0.2141 | 0.8621 | 0.9927 | 0.0148 | 4.7238 |   |   |   |   |   |   |   |   |
| Op 40 | 1 to 14 | 84.538 | -0.2554 | 0.8378 | 0.9889 | 0.0218 | 4.8709 |   |   |   |   |   |   |   |   |
| Op 50 | 1 to 14 | 53.3631 | -0.1986 | 0.8714 | 0.9783 | 0.0239 | 4.4168 |   |   |   |   |   |   |   |   |
| Op 60 | 1 to 14 | 158.297 | -0.3776 | 0.7697 | 0.9962 | 0.0188 | 5.1371 |   |   |   |   |   |   |   |   |
| Average |   |   |   |   |   |   | 4.7871 |   |   |   |   |   |   |   |   |
| Where does Phase 2 restart? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Experience retained into J-43052, units (measured restart less 1) |   |   |   |   |   |   |   |   | 3.7871 |   |   |   |   |   |   |
| as share of the 14 units built on J-41877 |   |   |   |   |   |   |   |   | 0.2705 |   |   |   |   |   |   |
| Equivalent units of experience at the end of J-43052 (retained + 12 built) |   |   |   |   |   |   |   |   | 15.7871 |   |   |   |   |   |   |
| Same share retained, scaled for 4 of 10 people back instead of 5 |   |   |   |   |   |   |   |   | 3.4165 |   |   |   |   |   |   |
| Restart unit that implies |   |   |   |   |   |   |   |   | 4.4165 |   |   |   |   |   |   |
| Restart unit used (Inputs) |   |   |   |   |   |   |   |   | 5 |   |   |   |   |   |   |
| J-41877 closed 6/30/2025 at 190 direct hours. J-43052 opened 1/12/2026 at 257, level with unit 5 of the first job. Phase 2 opens 11/2/2026 after a longer break (3/9 to 11/2) with fewer of the crew. It will not pick up where S/N 026 left off. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Landing share: S/N 023 and 024 had a Brazos harness. The Op 60 hours left to do, as a share of the in-house curve at the same unit: |   |   |   |   |   |   |   |   |   |   |   | S/N 023 | 0.3042 | S/N 024 | 0.2994 |
| Fit data: J-41877 (units 1 to 14) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Curve total = sum of the four operation curves. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Unit n | Op 30 | Op 40 | Op 50 | Op 60 | Total | Curve total | Error |   |   |   | ln n | ln Op 30 | ln Op 40 | ln Op 50 |
| PS750-001 | 1 | 103.5 | 84.5 | 54.6 | 158.1 | 400.7 | 399.571 | -0.0028 |   |   |   | 0 | 4.6396 | 4.4368 | 4 |
| PS750-002 | 2 | 89.1 | 72.6 | 44.6 | 122.6 | 328.9 | 328.289 | -0.0019 |   |   |   | 0.6931 | 4.4898 | 4.285 | 3.7977 |
| PS750-003 | 3 | 80.5 | 64.5 | 42.4 | 102.3 | 289.7 | 293.02 | 0.0115 |   |   |   | 1.0986 | 4.3883 | 4.1667 | 3.7471 |
| PS750-004 | 4 | 79.5 | 57.2 | 39.6 | 95.7 | 272 | 270.474 | -0.0056 |   |   |   | 1.3863 | 4.3758 | 4.0466 | 3.6788 |
| PS750-005 | 5 | 71.8 | 56.5 | 40.3 | 86.1 | 254.7 | 254.269 | -0.0017 |   |   |   | 1.6094 | 4.2739 | 4.0342 | 3.6964 |
| PS750-006 | 6 | 70.4 | 51.4 | 38 | 78.7 | 238.5 | 241.802 | 0.0138 |   |   |   | 1.7918 | 4.2542 | 3.9396 | 3.6376 |
| PS750-007 | 7 | 67.4 | 51.3 | 36.9 | 76.5 | 232.1 | 231.773 | -0.0014 |   |   |   | 1.9459 | 4.2106 | 3.9377 | 3.6082 |
| PS750-008 | 8 | 66.6 | 49.1 | 35.9 | 73.6 | 225.2 | 223.446 | -0.0078 |   |   |   | 2.0794 | 4.1987 | 3.8939 | 3.5807 |
| PS750-009 | 9 | 64.2 | 49.6 | 33.9 | 70.5 | 218.2 | 216.368 | -0.0084 |   |   |   | 2.1972 | 4.162 | 3.904 | 3.5234 |
| PS750-010 | 10 | 64.4 | 46.9 | 34.1 | 64.7 | 210.1 | 210.24 | 0.0007 |   |   |   | 2.3026 | 4.1651 | 3.848 | 3.5293 |
| PS750-011 | 11 | 61.3 | 46.5 | 32.5 | 63.9 | 204.2 | 204.856 | 0.0032 |   |   |   | 2.3979 | 4.1158 | 3.8395 | 3.4812 |
| PS750-012 | 12 | 61.4 | 45 | 33.2 | 63.8 | 203.4 | 200.071 | -0.0164 |   |   |   | 2.4849 | 4.1174 | 3.8067 | 3.5025 |
| PS750-013 | 13 | 59.4 | 44.9 | 31.5 | 59.3 | 195.1 | 195.775 | 0.0035 |   |   |   | 2.5649 | 4.0843 | 3.8044 | 3.45 |
| PS750-014 | 14 | 58.5 | 42.3 | 31.3 | 57.5 | 189.6 | 191.885 | 0.0121 |   |   |   | 2.6391 | 4.069 | 3.7448 | 3.4436 |
| Restart check: J-43052. Equivalent unit = (hours/a)^(1/b), less skids already built on the job |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial | Skid on job | Op 30 | Op 40 | Op 50 | Total | Op 60 | Curve, restart at 5 | Restart: Op 30 | Restart: Op 40 | Restart: Op 50 | Restart: Op 60 | Curve error |   |   |   |
| PS750-015 | 1 | 73.4 | 56.6 | 39.7 | 257.4 | 87.7 | 254.269 | 4.9513 | 4.8115 | 4.4339 | 4.7783 | -0.0122 |   |   |   |
| PS750-016 | 2 | 70 | 54.3 | 39.4 | 242.9 | 79.2 | 241.802 | 5.1794 | 4.6602 | 3.6065 | 5.2595 | -0.0045 |   |   |   |
| PS750-017 | 3 | 66.5 | 51.6 | 36.2 | 231.1 | 76.8 | 231.773 | 5.8526 | 4.9115 | 5.0568 | 4.791 | 0.0029 |   |   |   |
| PS750-018 | 4 | 66.5 | 48.1 | 34.1 | 223.8 | 75.1 | 223.446 | 4.8526 | 6.0996 | 6.5345 | 4.2058 | -0.0016 |   |   |   |
| PS750-019 | 5 | 66.9 | 46.6 | 34.7 | 213.6 | 65.4 | 216.368 | 3.6356 | 6.3016 | 4.7328 | 6.3934 | 0.013 |   |   |   |
| PS750-020 | 6 | 64.2 | 47.8 | 34.9 | 211.1 | 64.2 | 210.24 | 4.2561 | 4.3253 | 3.4837 | 5.9158 | -0.0041 |   |   |   |
| PS750-021 | 7 | 63.6 | 46.1 | 34.2 | 207.7 | 63.8 | 204.856 | 3.6711 | 4.7461 | 3.3949 | 5.098 | -0.0137 |   |   |   |
| PS750-022 | 8 | 61.3 | 45.3 | 33.8 | 203.2 | 62.8 | 200.071 | 4.487 | 4.5086 | 2.9683 | 4.5723 | -0.0154 |   |   |   |
| PS750-023 | 9 | 59.9 | 43.8 | 31.6 | 153.7 | 18.4 | 195.775 | 4.7962 | 5.1307 | 5.9895 | harness | harness |   |   |   |
| PS750-024 | 10 | 59.5 | 43.8 | 32.2 | 153.1 | 17.6 | 191.885 | 4.2031 | 4.1307 | 3.7253 | harness | harness |   |   |   |
| PS750-025 | 11 | 59.8 | 42.5 | 31.2 | 189.2 | 55.7 | 188.339 | 2.8965 | 4.775 | 4.9162 | 5.9008 | -0.0046 |   |   |   |
| PS750-026 | 12 | 55.1 | 42.3 | 31.1 | 184.8 | 56.3 | 185.084 | 7.9037 | 4.0504 | 4.1593 | 4.4559 | 0.0015 |   |   |   |
| S/N 023 and 024 were built with a purchased harness (PO 88214). Their Op 60 hours are left out of the restart measure. The curve restarted at unit 5 predicts the other ten skids within about 2%. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plot data: all-in Cell 4 hours per skid (direct plus carried rework; forecast includes BCM) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Build no. | J-41877 actual | J-43052 actual | S/N 023, 024 (bought harness) | Curve less harness skids | Phase 2, first 12 (bought harness) | Phase 2, wired in-house | 160 asked |   |   |   |   |   |   |   |   |
| 1 | 425.8 |   |   | 425.158 |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 345.4 |   |   | 349.312 |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 312.9 |   |   | 311.785 |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 288.4 |   |   | 287.794 |   |   |   |   |   |   |   |   |   |   |   |
| 5 | 272.3 |   |   | 270.552 |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 252 |   |   | 257.286 |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 250.7 |   |   | 246.615 |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 239.6 |   |   | 237.755 |   |   |   |   |   |   |   |   |   |   |   |
| 9 | 233.7 |   |   | 230.224 |   |   |   |   |   |   |   |   |   |   |   |

… (65 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: BCM\_Std**

| Branch monitoring standard: time study TS-26-031 extended |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Normal = mean good reading x rating. Standard = normal + 14% (7.3). Put at unit 100 and taken back up the Op 60 slope. |   |   |   |   |   |   |   |   |   |
| El. | Element | Unit | Units per skid | Good readings | Mean reading, min | Rating used | Normal, min/unit | Normal, min/skid | Treatment |
| 1 | Read redline, lay out panel and gather parts (last part on bench) | panel | 4 | 12 | 6.1817 | 1.1 | 6.7998 | 27.1993 |   |
| 2 | Mount CT strip on panel bus cover, 4 screws (driver down) | strip | 8 | 11 | 3.7682 | 1.05 | 3.9566 | 31.6527 | Reading 7 dropped: screw fell in the panel |
| 3 | Mount BCM board and bracket, bond ground (torque click) | board | 4 | 12 | 7.3858 | 1.1 | 8.1244 | 32.4977 |   |
| 4 | Pass breaker lead through CT window, dress and tie (tie cut) | lead | 168 | 11 | 0.5991 | 1.1 | 0.659 | 110.712 | Reading 4 dropped: stopped for supervisor |
| 5 | Strip, ferrule, land and mark one BCM conductor (tug test) | conductor | 186 | 11 | 0.7145 | 1.15 | 0.8217 | 152.841 | Reading 10 dropped: ferrule box empty |
| 6 | Run and dress comm cable between boards (plug seated) | cable | 5 | 12 | 4.8083 | 1.1 | 5.2892 | 26.4458 |   |
| 7 | Firmware load and auto-address, laptop connected (PASS on screen) | board | 4 | 12 | 17.8917 | 1 | 17.8917 | 71.5667 | Machine cycle: 100%, not 110%. Attended, so it stays in |
| 8 | Point-to-point check of BCM conductors, read back (initial sheet) | conductor | 186 | 12 | 0.19 | 1.1 | 0.209 | 38.874 |   |
|   | Normal time, min per skid |   |   |   |   |   |   | 491.789 |   |
|   | Allowance |   |   |   |   |   |   | 68.8505 |   |
|   | Standard time, min per skid |   |   |   |   |   |   | 560.64 |   |
|   | Standard, hours per skid (unit 100) |   |   |   |   |   |   | 9.34 |   |
| From the standard to ticket hours on this order |   |   |   |   |   |   |   |   |   |
|   | Slope, from Op 60 control wiring (most similar work with history) |   |   |   |   |   |   | 0.7697 |   |
|   | Hours on skid 1 (PS750-027) |   |   |   |   |   |   | 53.1476 |   |
|   | Hours on skid 48 (PS750-074) |   |   |   |   |   |   | 12.3225 |   |
|   | Average over 48 skids, before rework |   |   |   |   |   |   | 18.7337 |   |
|   | Order total, before rework |   |   |   |   |   |   | 899.216 |   |
|   | If the standard were used flat with no curve |   |   |   |   |   |   | 448.32 |   |
| The department realization factors in 7.3 are for work with no learning, and none is given for Cell 4. They are not used here. No credit is taken for the deleted panel meters (ECN-2291 section 3). |   |   |   |   |   |   |   |   |   |

**Sheet: Material**

| Purchased material: quotes for 48 skids, January standard + 3.2% where not quoted |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Full order quantity pricing (7.5). Deleted Rev B lines carry zero. |   |   |   |   |   |   |   |   |   |   |
| Line | Item | Description | Qty per skid | UM | Order qty | Jan std | Basis | Unit price | Per skid | Order |
| 10 | TX-750-K13 | Transformer, 750 kVA, 480-415Y/240, K-13, Cu wound, 150C rise | 1 | EA | 48 | 23150 | Quote + copper adjustment | 25048.5 | 25048.5 | 1202328 |
| 20 | STS-1200-3P | Static transfer switch module, 1200 A, 3-pole | 1 | EA | 48 | 18400 | Quote at order qty | 18950 | 18950 | 909600 |
| 30 | CB-1200-LSIG | MCCB 1200 A, 65 kA, LSIG electronic trip | 2 | EA | 96 | 3865 | Quote at order qty | 3790 | 7580 | 363840 |
| 40 | CB-0400-TM | MCCB 400 A, 65 kA, thermal-mag | 4 | EA | 192 | 1012 | Quote at order qty | 1046 | 4184 | 200832 |
| 50 | CB-0225-TM | MCCB 225 A, 65 kA, thermal-mag | 6 | EA | 288 | 584 | Quote at order qty | 602 | 3612 | 173376 |
| 60 | PNL-42-400 | Panelboard interior, 42-circuit, 400 A, Cu bus | 4 | EA | 192 | 1178 | Quote at order qty | 1214 | 4856 | 233088 |
| 70 | BCB-1P20 | Branch breaker, bolt-on, 1P 20 A, 22 kA | 96 | EA | 4608 | 18.6 | Quote at order qty | 19.1 | 1833.6 | 88012.8 |
| 80 | BCB-3P60 | Branch breaker, bolt-on, 3P 60 A, 22 kA | 24 | EA | 1152 | 121.5 | Quote at order qty | 125.9 | 3021.6 | 145037 |
| 90 | BUS-CU-SP | Bus bar, copper C110, silver plated, cut from stock bar. Gross 412 lb, finished 331 lb per skid | 412 | LB | 19776 | 6.05 | COMEX + \$1.72, gross lb | 7.36 | 3032.32 | 145551 |
| 100 | SPD-200 | Surge protective device, 200 kA/mode, UL 1449 Type 2 | 1 | EA | 48 | 1265 | Jan std x 1.032 | 1305.48 | 1305.48 | 62663 |
| 110 | EPO-KIT | Emergency power off station and relay kit | 1 | EA | 48 | 348 | Jan std x 1.032 | 359.136 | 359.136 | 17238.5 |
| 120 | PLC-MON-01 | Skid monitoring controller, 24 VDC | 1 | EA | 48 | 1490 | Jan std x 1.032 | 1537.68 | 1537.68 | 73808.6 |
| 130 | HMI-10 | Operator panel, 10 in | 1 | EA | 48 | 865 | Jan std x 1.032 | 892.68 | 892.68 | 42848.6 |
| 140 | PWR-24-10 | Power supply, 24 VDC 10 A, DIN | 2 | EA | 96 | 142 | Jan std x 1.032 | 146.544 | 293.088 | 14068.2 |
| 150 | MTR-PQ-3 | Power quality meter, 3-phase, main | 2 | EA | 96 | 932 | Jan std x 1.032 | 961.824 | 1923.65 | 92335.1 |
| 160 | MTR-PNL-1 | Panel kWh meter, single point | 0 | EA | 0 | 268 | Deleted, ECN-2291 | 0 | 0 | 0 |
| 170 | CT-1200-5 | Current transformer, 1200:5, main | 6 | EA | 288 | 61 | Jan std x 1.032 | 62.952 | 377.712 | 18130.2 |
| 180 | CT-0400-5 | Current transformer, 400:5, panel feed | 0 | EA | 0 | 27.5 | Deleted, ECN-2291 | 0 | 0 | 0 |
| 190 | PT-480-120 | Control power transformer, 480-120 V, 1 kVA | 2 | EA | 96 | 198 | Jan std x 1.032 | 204.336 | 408.672 | 19616.3 |
| 200 | CBL-535-DLO | Power cable, DLO 535 kcmil, 2 kV, incl. cut loss | 186 | FT | 8928 | 14.35 | Jan std x 1.032 | 14.8092 | 2754.51 | 132217 |
| 210 | CBL-4/0-DLO | Power cable, DLO 4/0, 2 kV, incl. cut loss | 142 | FT | 6816 | 6.1 | Jan std x 1.032 | 6.2952 | 893.918 | 42908.1 |
| 220 | CBL-2-THHN | Wire, 2 AWG THHN Cu, incl. cut loss | 260 | FT | 12480 | 1.38 | Jan std x 1.032 | 1.4242 | 370.282 | 17773.5 |
| 230 | LUG-535-2H | Compression lug, 535 kcmil, 2-hole | 44 | EA | 2112 | 16.9 | Jan std x 1.032 | 17.4408 | 767.395 | 36835 |
| 240 | LUG-4/0-2H | Compression lug, 4/0, 2-hole | 52 | EA | 2496 | 6.35 | Jan std x 1.032 | 6.5532 | 340.766 | 16356.8 |
| 250 | WIR-CTL-KIT | Control wire, ferrules and markers, harness W1-W14, kitted by stores | 1 | KIT | 36 | 146 | Jan std x 1.032, in-house skids | 150.672 | 113.004 | 5424.19 |
| 260 | TB-DIN-4 | Terminal block, DIN, 4 mm2 | 212 | EA | 10176 | 1.16 | Jan std x 1.032 | 1.1971 | 253.789 | 12181.9 |
| 270 | RLY-ICE-24 | Interface relay, 24 VDC, with socket | 18 | EA | 864 | 11.8 | Jan std x 1.032 | 12.1776 | 219.197 | 10521.4 |
| 280 | DUCT-2X3 | Wire duct, 2 x 3 in, with cover | 64 | FT | 3072 | 3.45 | Jan std x 1.032 | 3.5604 | 227.866 | 10937.5 |
| 290 | FRM-STL-A36 | Base frame steel, A36 tube and channel | 1480 | LB | 71040 | 0.94 | Jan std x 1.032 | 0.9701 | 1435.72 | 68914.5 |
| 300 | SHT-GALV-12 | Sheet, 12 ga galvannealed, enclosure | 1165 | LB | 55920 | 0.88 | Jan std x 1.032 | 0.9082 | 1058.01 | 50784.3 |
| 310 | DR-GSK-EP | Door gasket, EPDM | 74 | FT | 3552 | 1.22 | Jan std x 1.032 | 1.259 | 93.169 | 4472.11 |
| 320 | LATCH-3PT | Three-point latch with handle | 6 | EA | 288 | 47.5 | Jan std x 1.032 | 49.02 | 294.12 | 14117.8 |
| 330 | HNG-CONC | Concealed hinge, steel | 18 | EA | 864 | 9.4 | Jan std x 1.032 | 9.7008 | 174.614 | 8381.49 |
| 340 | INS-STD-2.5 | Standoff insulator, 2.5 in, glass polyester | 68 | EA | 3264 | 7.85 | Jan std x 1.032 | 8.1012 | 550.882 | 26442.3 |
| 350 | BRR-GPO3 | Barrier sheet, GPO-3, 1/4 in | 46 | SF | 2208 | 13.2 | Jan std x 1.032 | 13.6224 | 626.63 | 30078.3 |
| 360 | HW-GR5-BUS | Bus joint hardware kit, Gr 5, Belleville washers | 1 | KIT | 48 | 318 | Jan std x 1.032 | 328.176 | 328.176 | 15752.4 |
| 370 | FAN-EC-250 | Fan, EC, 250 mm, with guard | 6 | EA | 288 | 172 | Jan std x 1.032 | 177.504 | 1065.02 | 51121.2 |
| 380 | FLT-PL-20 | Filter, pleated, 20 x 20 | 4 | EA | 192 | 11.6 | Jan std x 1.032 | 11.9712 | 47.8848 | 2298.47 |
| 390 | PNT-PWD-61 | Powder coat, ANSI 61 gray | 38 | LB | 1824 | 4.75 | Jan std x 1.032 | 4.902 | 186.276 | 8941.25 |
| 400 | LBL-SET-B | Label and nameplate set, UL 891 | 1 | SET | 48 | 124 | Jan std x 1.032 | 127.968 | 127.968 | 6142.46 |
| 410 | CRATE-PS | Export crate and shrink wrap, PS-series | 1 | EA | 48 | 685 | Jan std x 1.032 | 706.92 | 706.92 | 33932.2 |
| 420 | SHK-TILT | Shock and tilt indicators | 4 | EA | 192 | 12.4 | Jan std x 1.032 | 12.7968 | 51.1872 | 2456.99 |
| 430 | BCM-42 | Branch circuit monitor board, 42-channel | 4 | EA | 192 |   | Quote at order qty | 318 | 1272 | 61056 |
| 440 | CTS-21 | Split-core CT strip, 21-position | 8 | EA | 384 |   | Quote at order qty | 149 | 1192 | 57216 |
| 450 | CBL-BCM-RJ | BCM comm cable, shielded, 10 ft | 5 | EA | 240 |   | Quote at order qty | 24.75 | 123.75 | 5940 |
| 460 | BRK-BCM | BCM mounting bracket, 14 ga | 4 | EA | 192 | 13.8 | Jan std x 1.032 | 14.2416 | 56.9664 | 2734.39 |
|   | BWH harness | Brazos harness set, W1-W14 sheets 1 to 13 |   | SET | 12 |   | Quote at order qty | 3240 | 810 | 38880 |
|   |   | Purchased material |   |   |   |   |   |   | 95358.1 | 4,577,190.59 |
|   |   | Less: clean drops returned, 72% of COMEX | 81 | LB | 3888 |   |   | -4.0608 | -328.925 | -15788.4 |
|   |   | Net purchased material |   |   |   |   |   |   | 95029.2 | 4,561,402.20 |
|   |   | Share of purchases on current quotes |   |   |   |   |   |   |   | 0.7919 |
| Material burden is charged on purchases before the drop return. The return is a credit to the job (7.5), not a purchase. Buying 250 BCM cables at \$23.50 would cost \$65 less than 240 at \$24.75; worth doing, not counted. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cell4\_Hours**

| Cell 4 hours skid by skid, all 48: recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ticket hours (codes 10 and 20). Dates come from Daily\_Build. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hours = a x unit^b by operation (Learning). Harness-build unit counts only the skids we wire ourselves. BCM starts at unit 1. Rework is the history percent on all direct hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Skid | Serial | Ship group | Unit on curve | Bought harness? | Harness-build unit | Op 30 | Op 40 | Op 50 | Op 60 land, dress, check | Op 60 build harness | Op 60 BCM | Direct hours | Rework | Cell 4 hours | Running total |
| 1 | PS750-027 | 1 | 5 | 1 |   | 73.2463 | 56.0474 | 38.7638 | 26.0211 | 0 | 53.1476 | 247.226 | 15.8318 | 263.058 | 263.058 |
| 2 | PS750-028 | 1 | 6 | 1 |   | 70.4428 | 53.4977 | 37.3854 | 24.2901 | 0 | 40.9095 | 226.525 | 14.5062 | 241.032 | 504.09 |
| 3 | PS750-029 | 1 | 7 | 1 |   | 68.1563 | 51.4326 | 36.2582 | 22.9168 | 0 | 35.1025 | 213.866 | 13.6955 | 227.562 | 731.652 |
| 4 | PS750-030 | 1 | 8 | 1 |   | 66.2358 | 49.7083 | 35.3093 | 21.79 | 0 | 31.4894 | 204.533 | 13.0978 | 217.631 | 949.282 |
| 5 | PS750-031 | 1 | 9 | 1 |   | 64.5867 | 48.2354 | 34.4929 | 20.8422 | 0 | 28.9451 | 197.102 | 12.622 | 209.724 | 1159.01 |
| 6 | PS750-032 | 1 | 10 | 1 |   | 63.1464 | 46.9549 | 33.7787 | 20.0294 | 0 | 27.0196 | 190.929 | 12.2267 | 203.156 | 1362.16 |
| 7 | PS750-033 | 1 | 11 | 1 |   | 61.8711 | 45.8259 | 33.1453 | 19.3214 | 0 | 25.4919 | 185.656 | 11.889 | 197.544 | 1559.71 |
| 8 | PS750-034 | 1 | 12 | 1 |   | 60.7294 | 44.8188 | 32.5775 | 18.6969 | 0 | 24.2385 | 181.061 | 11.5948 | 192.656 | 1752.36 |
| 9 | PS750-035 | 1 | 13 | 1 |   | 59.6978 | 43.912 | 32.0637 | 18.1403 | 0 | 23.1842 | 176.998 | 11.3346 | 188.333 | 1940.7 |
| 10 | PS750-036 | 1 | 14 | 1 |   | 58.7582 | 43.0888 | 31.5953 | 17.6398 | 0 | 22.28 | 173.362 | 11.1017 | 184.464 | 2125.16 |
| 11 | PS750-037 | 1 | 15 | 1 |   | 57.8968 | 42.3363 | 31.1653 | 17.1862 | 0 | 21.4925 | 170.077 | 10.8914 | 180.969 | 2306.13 |
| 12 | PS750-038 | 2 | 16 | 1 |   | 57.1025 | 41.6442 | 30.7684 | 16.7725 | 0 | 20.7979 | 167.085 | 10.6998 | 177.785 | 2483.91 |
| 13 | PS750-039 | 2 | 17 | 0 | 5 | 56.3663 | 41.0045 | 30.4002 | 16.3929 | 60.1901 | 20.1787 | 224.533 | 14.3786 | 238.911 | 2722.82 |
| 14 | PS750-040 | 2 | 18 | 0 | 6 | 55.6808 | 40.4103 | 30.057 | 16.0429 | 56.186 | 19.6219 | 217.999 | 13.9602 | 231.959 | 2954.78 |
| 15 | PS750-041 | 2 | 19 | 0 | 7 | 55.0401 | 39.8562 | 29.736 | 15.7188 | 53.0092 | 19.1174 | 212.478 | 13.6066 | 226.084 | 3180.87 |
| 16 | PS750-042 | 2 | 20 | 0 | 8 | 54.4391 | 39.3375 | 29.4347 | 15.4173 | 50.4029 | 18.6572 | 207.689 | 13.2999 | 220.988 | 3401.86 |
| 17 | PS750-043 | 2 | 21 | 0 | 9 | 53.8735 | 38.8504 | 29.1508 | 15.1359 | 48.2105 | 18.235 | 203.456 | 13.0289 | 216.485 | 3618.34 |
| 18 | PS750-044 | 2 | 22 | 0 | 10 | 53.3397 | 38.3916 | 28.8827 | 14.8723 | 46.3303 | 17.8457 | 199.662 | 12.7859 | 212.448 | 3830.79 |
| 19 | PS750-045 | 2 | 23 | 0 | 11 | 52.8346 | 37.9583 | 28.6289 | 14.6248 | 44.6927 | 17.485 | 196.224 | 12.5658 | 208.79 | 4039.58 |
| 20 | PS750-046 | 2 | 24 | 0 | 12 | 52.3554 | 37.548 | 28.3879 | 14.3917 | 43.2483 | 17.1497 | 193.081 | 12.3645 | 205.445 | 4245.02 |
| 21 | PS750-047 | 3 | 25 | 0 | 13 | 51.8999 | 37.1586 | 28.1587 | 14.1716 | 41.9608 | 16.8366 | 190.186 | 12.1791 | 202.365 | 4447.39 |
| 22 | PS750-048 | 3 | 26 | 0 | 14 | 51.466 | 36.7882 | 27.9402 | 13.9632 | 40.803 | 16.5435 | 187.504 | 12.0073 | 199.512 | 4646.9 |
| 23 | PS750-049 | 3 | 27 | 0 | 15 | 51.0519 | 36.4354 | 27.7316 | 13.7657 | 39.7538 | 16.2682 | 185.007 | 11.8474 | 196.854 | 4843.76 |
| 24 | PS750-050 | 3 | 28 | 0 | 16 | 50.656 | 36.0986 | 27.532 | 13.5779 | 38.7968 | 16.0088 | 182.67 | 11.6978 | 194.368 | 5038.12 |
| 25 | PS750-051 | 3 | 29 | 0 | 17 | 50.277 | 35.7765 | 27.3408 | 13.3992 | 37.9188 | 15.764 | 180.476 | 11.5573 | 192.034 | 5230.16 |
| 26 | PS750-052 | 3 | 30 | 0 | 18 | 49.9134 | 35.4681 | 27.1574 | 13.2288 | 37.1093 | 15.5323 | 178.409 | 11.4249 | 189.834 | 5419.99 |
| 27 | PS750-053 | 3 | 31 | 0 | 19 | 49.5643 | 35.1724 | 26.9811 | 13.066 | 36.3594 | 15.3125 | 176.456 | 11.2998 | 187.756 | 5607.75 |
| 28 | PS750-054 | 3 | 32 | 0 | 20 | 49.2286 | 34.8884 | 26.8115 | 12.9104 | 35.662 | 15.1037 | 174.605 | 11.1813 | 185.786 | 5793.53 |
| 29 | PS750-055 | 3 | 33 | 0 | 21 | 48.9054 | 34.6153 | 26.6482 | 12.7612 | 35.0111 | 14.9049 | 172.846 | 11.0687 | 183.915 | 5977.45 |
| 30 | PS750-056 | 4 | 34 | 0 | 22 | 48.5939 | 34.3524 | 26.4906 | 12.6182 | 34.4015 | 14.7153 | 171.172 | 10.9615 | 182.133 | 6159.58 |
| 31 | PS750-057 | 4 | 35 | 0 | 23 | 48.2933 | 34.099 | 26.3386 | 12.4808 | 33.8289 | 14.5343 | 169.575 | 10.8592 | 180.434 | 6340.02 |
| 32 | PS750-058 | 4 | 36 | 0 | 24 | 48.003 | 33.8546 | 26.1916 | 12.3488 | 33.2897 | 14.3611 | 168.049 | 10.7615 | 178.81 | 6518.83 |
| 33 | PS750-059 | 4 | 37 | 0 | 25 | 47.7223 | 33.6186 | 26.0495 | 12.2217 | 32.7805 | 14.1952 | 166.588 | 10.6679 | 177.256 | 6696.08 |
| 34 | PS750-060 | 4 | 38 | 0 | 26 | 47.4506 | 33.3904 | 25.9119 | 12.0993 | 32.2987 | 14.0361 | 165.187 | 10.5782 | 175.765 | 6871.85 |
| 35 | PS750-061 | 4 | 39 | 0 | 27 | 47.1875 | 33.1696 | 25.7786 | 11.9812 | 31.8417 | 13.8833 | 163.842 | 10.4921 | 174.334 | 7046.18 |
| 36 | PS750-062 | 4 | 40 | 0 | 28 | 46.9325 | 32.9559 | 25.6493 | 11.8672 | 31.4074 | 13.7364 | 162.549 | 10.4092 | 172.958 | 7219.14 |
| 37 | PS750-063 | 4 | 41 | 0 | 29 | 46.6851 | 32.7487 | 25.5238 | 11.7571 | 30.9941 | 13.595 | 161.304 | 10.3295 | 171.633 | 7390.77 |
| 38 | PS750-064 | 4 | 42 | 0 | 30 | 46.4449 | 32.5478 | 25.4019 | 11.6506 | 30.5999 | 13.4588 | 160.104 | 10.2527 | 170.357 | 7561.13 |
| 39 | PS750-065 | 5 | 43 | 0 | 31 | 46.2115 | 32.3528 | 25.2835 | 11.5475 | 30.2234 | 13.3275 | 158.946 | 10.1786 | 169.125 | 7730.25 |
| 40 | PS750-066 | 5 | 44 | 0 | 32 | 45.9847 | 32.1634 | 25.1683 | 11.4477 | 29.8632 | 13.2007 | 157.828 | 10.107 | 167.935 | 7898.19 |
| 41 | PS750-067 | 5 | 45 | 0 | 33 | 45.764 | 31.9794 | 25.0563 | 11.351 | 29.5183 | 13.0782 | 156.747 | 10.0377 | 166.785 | 8064.97 |
| 42 | PS750-068 | 5 | 46 | 0 | 34 | 45.5492 | 31.8004 | 24.9471 | 11.2572 | 29.1874 | 12.9597 | 155.701 | 9.9707 | 165.672 | 8230.64 |
| 43 | PS750-069 | 5 | 47 | 0 | 35 | 45.34 | 31.6262 | 24.8408 | 11.1662 | 28.8697 | 12.8451 | 154.688 | 9.9059 | 164.594 | 8395.24 |
| 44 | PS750-070 | 5 | 48 | 0 | 36 | 45.1361 | 31.4566 | 24.7372 | 11.0778 | 28.5643 | 12.7341 | 153.706 | 9.843 | 163.549 | 8558.79 |
| 45 | PS750-071 | 5 | 49 | 0 | 37 | 44.9373 | 31.2914 | 24.6361 | 10.9918 | 28.2703 | 12.6265 | 152.754 | 9.782 | 162.535 | 8721.32 |
| 46 | PS750-072 | 5 | 50 | 0 | 38 | 44.7434 | 31.1304 | 24.5374 | 10.9083 | 27.9871 | 12.5221 | 151.829 | 9.7228 | 161.552 | 8882.87 |
| 47 | PS750-073 | 5 | 51 | 0 | 39 | 44.5542 | 30.9734 | 24.4411 | 10.8271 | 27.7139 | 12.4209 | 150.93 | 9.6652 | 160.596 | 9043.47 |
| 48 | PS750-074 | 5 | 52 | 0 | 40 | 44.3694 | 30.8202 | 24.347 | 10.748 | 27.4503 | 12.3225 | 150.057 | 9.6093 | 159.667 | 9203.14 |
| Order |   |   |   | 12 |   | 2528.67 | 1819.59 | 1369.61 | 707.435 | 1324.74 | 899.216 | 8649.26 | 553.879 | 9203.14 |   |
| Average |   |   |   |   |   | 52.6805 | 37.9082 | 28.5336 | 14.7382 | 27.5986 | 18.7337 | 180.193 | 11.5391 | 191.732 |   |

… (more columns in the original file)

**Sheet: Ship\_Dates**

| Hours needed against hours available at each ship date: recommended plan |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Available = people x paid hours x 88% x working days from 11/2/2026 to the day the skids must be out of the cell. |   |   |   |   |   |   |
|   | Ship 1 | Ship 2 | Ship 3 | Ship 4 | Ship 5 | Note |
| Ship date | 2026-12-18 | 2027-01-29 | 2027-02-26 | 2027-03-25 | 2027-04-30 | Will not move (Kelley) |
| Skids due, to date | 11 | 20 | 29 | 38 | 48 |   |
| Skids must be out of Cell 4 by | 2026-12-11 | 2027-01-22 | 2027-02-19 | 2027-03-18 | 2027-04-22 | Five working days before ship. 3/26 (Good Friday) and 4/23 (Battle of Flowers) are skipped |
| Working days in the cell, to date | 28 | 51 | 71 | 90 | 114 | Thanksgiving and the 12/24 to 1/1 shutdown are out |
| of which ten-hour days | 28 | 51 | 71 | 81 | 81 | 11/2/2026 through the last ten-hour day on Inputs |
| Straight-time hours available | 1971.2 | 3590.4 | 4998.4 | 6336 | 8025.6 | Ticket hours, after the 88% |
| Overtime hours available, as planned | 492.8 | 897.6 | 1249.6 | 1425.6 | 1425.6 |   |
| Hours available | 2464 | 4488 | 6248 | 7761.6 | 9451.2 |   |
| Hours needed for the skids due | 2306.13 | 4245.02 | 5977.45 | 7561.13 | 9203.14 | Running total from Cell4\_Hours |
| Margin, hours | 157.872 | 242.975 | 270.552 | 200.472 | 248.064 | Goes to skids already started for the next date |
| Margin, ten-person days at the pace then running | 1.794 | 2.7611 | 3.0745 | 2.8476 | 3.5236 |   |
| Straight time alone would be short by | 334.928 | 654.625 | 979.048 | 1225.13 | 1177.54 | Why overtime is in the plan |
| Most the cell could give: ten-hour days throughout | 2464 | 4488 | 6248 | 7920 | 10032 | After 3/5 this is the reserve |
| Unused overtime still in reserve, hours | 0 | 0 | 0 | 158.4 | 580.8 | None before 12/18 |
| Last skid due leaves the cell (Daily\_Build) | 2026-12-11 | 2027-01-21 | 2027-02-18 | 2027-03-18 | 2027-04-21 | With four skids in the cell and work in process counted |
| Working days early | 0 | 1 | 1 | 0 | 1 | 0 = leaves the cell on the last allowed day |
| Makes the date? | YES | YES | YES | YES | YES | Hours margin at or above the Inputs figure and Daily\_Build on time |
| How thin is December 18? |   |   |   |   |   |   |
| Hours needed for 11 skids if the restart is at unit 4 instead of 5 | 2366.15 | fits, 98 hr left |   |   |   |   |
| Hours needed for 11 skids if the restart is at unit 3 | 2439.51 | fits, 24 hr left |   |   |   |   |
| Hours needed for 11 skids if nothing was retained (unit 1) | 2675.34 | short 211 hr |   |   |   |   |
| Orders that have to go out to hold the November 2 start |   |   |   |   |   |   |
| Brazos harness order: latest day for delivery before 11/2 (11 weeks) | 2026-08-17 | Sets ship 11 weeks after the order |   |   |   |   |
| Brazos quote runs out | 2026-08-14 | This governs. Order by this date and sets ship 10/30 |   |   |   |   |
| Sets ship if ordered on the last day of the quote | 2026-10-30 | Control wiring starts about a week into each skid, so this holds |   |   |   |   |
| Transformer order: latest day for first six to land 10/26 | 2026-08-03 | 12 weeks |   |   |   |   |
| Skid 7 (second transformer release) starts in the cell | 2026-11-19 | The first release is six. The second release has to land before this date, and eleven are needed by early December |   |   |   |   |

**Sheet: Daily\_Build**

| Day-by-day build: cumulative ticket hours booked on each skid, recommended plan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Oldest skid first, at most 4 skids in the cell, at most 4 full-time people on one skid. Proves the dates with work in process counted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Yellow = in process, green = complete. Hours not used go back to the plant pool; they come from the four-skid and four-person limits. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Serial |   |   |   |   |   | PS750-027 | PS750-028 | PS750-029 | PS750-030 | PS750-031 | PS750-032 | PS750-033 | PS750-034 | PS750-035 | PS750-036 |
| Cell 4 hours |   |   |   |   |   | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| Date | Day | Paid hr/ person | Hours available | Hours used | Hours not used | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 2026-11-02 | 1 | 10 | 88 | 88 | 0 | 35.2 | 35.2 | 17.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-03 | 2 | 10 | 88 | 88 | 0 | 70.4 | 70.4 | 35.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-04 | 3 | 10 | 88 | 88 | 0 | 105.6 | 105.6 | 52.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-05 | 4 | 10 | 88 | 88 | 0 | 140.8 | 140.8 | 70.4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-06 | 5 | 10 | 88 | 88 | 0 | 176 | 176 | 88 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-09 | 6 | 10 | 88 | 88 | 0 | 211.2 | 211.2 | 105.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-10 | 7 | 10 | 88 | 88 | 0 | 246.4 | 241.032 | 128.568 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-11 | 8 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 163.768 | 35.2 | 0.9419 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-12 | 9 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 198.968 | 70.4 | 18.5419 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-13 | 10 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 105.6 | 42.7483 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-16 | 11 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 140.8 | 77.9483 | 17.6 | 0 | 0 | 0 | 0 |
| 2026-11-17 | 12 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 176 | 113.148 | 35.2 | 0 | 0 | 0 | 0 |
| 2026-11-18 | 13 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 211.2 | 148.348 | 52.8 | 0 | 0 | 0 | 0 |
| 2026-11-19 | 14 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 183.548 | 88 | 11.1694 | 0 | 0 | 0 |
| 2026-11-20 | 15 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 123.2 | 37.7933 | 0 | 0 | 0 |
| 2026-11-23 | 16 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 158.4 | 72.9933 | 17.6 | 0 | 0 |
| 2026-11-24 | 17 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 193.6 | 108.193 | 35.2 | 0 | 0 |
| 2026-11-25 | 18 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 143.393 | 70.4 | 8.0444 | 0 |
| 2026-11-30 | 19 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 178.593 | 105.6 | 25.6444 | 0 |
| 2026-12-01 | 20 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 140.8 | 59.4932 | 0 |
| 2026-12-02 | 21 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 176 | 94.6932 | 17.6 |
| 2026-12-03 | 22 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 129.893 | 52.8 |
| 2026-12-04 | 23 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 165.093 | 88 |
| 2026-12-07 | 24 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 123.2 |
| 2026-12-08 | 25 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 158.4 |
| 2026-12-09 | 26 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-10 | 27 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-11 | 28 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-14 | 29 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-15 | 30 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-16 | 31 | 10 | 88 | 88 | -0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-17 | 32 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-18 | 33 | 10 | 88 | 88 | -0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-21 | 34 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-22 | 35 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2026-12-23 | 36 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-04 | 37 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-05 | 38 | 10 | 88 | 88 | -0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-06 | 39 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-07 | 40 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-08 | 41 | 10 | 88 | 88 | -0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-11 | 42 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-12 | 43 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-13 | 44 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-14 | 45 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-15 | 46 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-18 | 47 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-19 | 48 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-20 | 49 | 10 | 88 | 88 | -0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-21 | 50 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-22 | 51 | 10 | 88 | 88 | -0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-25 | 52 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-26 | 53 | 10 | 88 | 88 | -0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |
| 2027-01-27 | 54 | 10 | 88 | 88 | 0 | 263.058 | 241.032 | 227.562 | 217.631 | 209.724 | 203.156 | 197.544 | 192.656 | 188.333 | 184.464 |

… (65 more rows and more columns in the original file)

**Sheet: Plan\_Hours**

| Cell 4 hours by skid for every plan compared |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same curves, same rework, same BCM. Only harness sets, crews and restart points differ. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | A. Days + overtime, no harness |   | B. Recommended: 12 harness sets |   | C. Second shift: day crew |   | C. Night crew, favorable start |   | C. Night crew, no experience |   | D. All 48 harness sets |   | E. 24 harness sets |   |
| Harness sets | 0 |   | 12 |   | 0 |   | 0 |   | 0 |   | 48 |   | 24 |   |
| Restart unit | 5 |   | 5 |   | 5 |   | 5 |   | 1 |   | 5 |   | 5 |   |
| Skid | Hours | Running total | Hours | Running total | Hours | Running total | Hours | Running total | Hours | Running total | Hours | Running total | Hours | Running total |
| 1 | 327.103 | 327.103 | 263.058 | 263.058 | 327.103 | 327.103 | 327.103 | 327.103 | 481.709 | 481.709 | 263.058 | 263.058 | 263.058 | 263.058 |
| 2 | 300.816 | 627.918 | 241.032 | 504.09 | 300.816 | 627.918 | 300.816 | 627.918 | 392.841 | 874.55 | 241.032 | 504.09 | 241.032 | 504.09 |
| 3 | 283.966 | 911.884 | 227.562 | 731.652 | 283.966 | 911.884 | 283.966 | 911.884 | 349.135 | 1223.69 | 227.562 | 731.652 | 227.562 | 731.652 |
| 4 | 271.261 | 1183.15 | 217.631 | 949.282 | 271.261 | 1183.15 | 271.261 | 1183.15 | 321.3 | 1544.99 | 217.631 | 949.282 | 217.631 | 949.282 |
| 5 | 261.022 | 1444.17 | 209.724 | 1159.01 | 261.022 | 1444.17 | 261.022 | 1444.17 | 301.35 | 1846.34 | 209.724 | 1159.01 | 209.724 | 1159.01 |
| 6 | 252.453 | 1696.62 | 203.156 | 1362.16 | 252.453 | 1696.62 | 252.453 | 1696.62 | 286.036 | 2132.37 | 203.156 | 1362.16 | 203.156 | 1362.16 |
| 7 | 245.099 | 1941.72 | 197.544 | 1559.71 | 245.099 | 1941.72 | 245.099 | 1941.72 | 273.74 | 2406.11 | 197.544 | 1559.71 | 197.544 | 1559.71 |
| 8 | 238.674 | 2180.39 | 192.656 | 1752.36 | 238.674 | 2180.39 | 238.674 | 2180.39 | 263.546 | 2669.66 | 192.656 | 1752.36 | 192.656 | 1752.36 |
| 9 | 232.981 | 2413.37 | 188.333 | 1940.7 | 232.981 | 2413.37 | 232.981 | 2413.37 | 254.892 | 2924.55 | 188.333 | 1940.7 | 188.333 | 1940.7 |
| 10 | 227.88 | 2641.25 | 184.464 | 2125.16 | 227.88 | 2641.25 | 227.88 | 2641.25 | 247.41 | 3171.96 | 184.464 | 2125.16 | 184.464 | 2125.16 |
| 11 | 223.268 | 2864.52 | 180.969 | 2306.13 | 223.268 | 2864.52 | 223.268 | 2864.52 | 240.844 | 3412.8 | 180.969 | 2306.13 | 180.969 | 2306.13 |
| 12 | 219.067 | 3083.59 | 177.785 | 2483.91 | 219.067 | 3083.59 | 219.067 | 3083.59 | 235.013 | 3647.82 | 177.785 | 2483.91 | 177.785 | 2483.91 |
| 13 | 215.214 | 3298.8 | 238.911 | 2722.82 | 215.214 | 3298.8 | 215.214 | 3298.8 | 229.783 | 3877.6 | 174.867 | 2658.78 | 174.867 | 2658.78 |
| 14 | 211.661 | 3510.46 | 231.959 | 2954.78 | 211.661 | 3510.46 | 211.661 | 3510.46 | 225.052 | 4102.65 | 172.175 | 2830.95 | 172.175 | 2830.95 |
| 15 | 208.368 | 3718.83 | 226.084 | 3180.87 | 208.368 | 3718.83 | 208.368 | 3718.83 | 220.741 | 4323.39 | 169.68 | 3000.64 | 169.68 | 3000.64 |
| 16 | 205.304 | 3924.13 | 220.988 | 3401.86 | 205.304 | 3924.13 | 205.304 | 3924.13 | 216.789 | 4540.18 | 167.358 | 3167.99 | 167.358 | 3167.99 |
| 17 | 202.44 | 4126.57 | 216.485 | 3618.34 | 202.44 | 4126.57 | 202.44 | 4126.57 | 213.146 | 4753.33 | 165.187 | 3333.18 | 165.187 | 3333.18 |
| 18 | 199.756 | 4326.33 | 212.448 | 3830.79 | 199.756 | 4326.33 | 199.756 | 4326.33 | 209.771 | 4963.1 | 163.151 | 3496.33 | 163.151 | 3496.33 |
| 19 | 197.231 | 4523.56 | 208.79 | 4039.58 | 197.231 | 4523.56 | 197.231 | 4523.56 | 206.631 | 5169.73 | 161.235 | 3657.57 | 161.235 | 3657.57 |
| 20 | 194.849 | 4718.41 | 205.445 | 4245.02 | 194.849 | 4718.41 | 194.849 | 4718.41 | 203.7 | 5373.43 | 159.428 | 3816.99 | 159.428 | 3816.99 |
| 21 | 192.597 | 4911.01 | 202.365 | 4447.39 | 192.597 | 4911.01 | 192.597 | 4911.01 | 200.952 | 5574.38 | 157.717 | 3974.71 | 157.717 | 3974.71 |
| 22 | 190.463 | 5101.47 | 199.512 | 4646.9 | 190.463 | 5101.47 | 190.463 | 5101.47 | 198.37 | 5772.75 | 156.096 | 4130.81 | 156.096 | 4130.81 |
| 23 | 188.435 | 5289.9 | 196.854 | 4843.76 | 188.435 | 5289.9 | 188.435 | 5289.9 | 195.936 | 5968.69 | 154.554 | 4285.36 | 154.554 | 4285.36 |
| 24 | 186.506 | 5476.41 | 194.368 | 5038.12 | 186.506 | 5476.41 | 186.506 | 5476.41 | 193.635 | 6162.32 | 153.087 | 4438.45 | 153.087 | 4438.45 |
| 25 | 184.665 | 5661.08 | 192.034 | 5230.16 | 184.665 | 5661.08 | 184.665 | 5661.08 | 191.456 | 6353.78 | 151.687 | 4590.14 | 215.731 | 4654.18 |
| 26 | 182.908 | 5843.98 | 189.834 | 5419.99 | 182.908 | 5843.98 | 182.908 | 5843.98 | 189.387 | 6543.16 | 150.349 | 4740.48 | 210.133 | 4864.31 |
| 27 | 181.227 | 6025.21 | 187.756 | 5607.75 | 181.227 | 6025.21 | 181.227 | 6025.21 | 187.418 | 6730.58 | 149.068 | 4889.55 | 205.472 | 5069.78 |
| 28 | 179.616 | 6204.83 | 185.786 | 5793.53 | 179.616 | 6204.83 | 179.616 | 6204.83 | 185.542 | 6916.12 | 147.84 | 5037.39 | 201.471 | 5271.25 |
| 29 | 178.07 | 6382.9 | 183.915 | 5977.45 | 178.07 | 6382.9 | 178.07 | 6382.9 | 183.751 | 7099.87 | 146.662 | 5184.05 | 197.959 | 5469.21 |
| 30 | 176.585 | 6559.48 | 182.133 | 6159.58 | 176.585 | 6559.48 | 176.585 | 6559.48 | 182.039 | 7281.91 | 145.529 | 5329.58 | 194.826 | 5664.04 |
| 31 | 175.157 | 6734.64 | 180.434 | 6340.02 | 175.157 | 6734.64 | 175.157 | 6734.64 | 180.399 | 7462.31 | 144.439 | 5474.02 | 191.994 | 5856.03 |
| 32 | 173.782 | 6908.42 | 178.81 | 6518.83 | 173.782 | 6908.42 | 173.782 | 6908.42 | 178.826 | 7641.14 | 143.389 | 5617.41 | 189.406 | 6045.44 |
| 33 | 172.457 | 7080.88 | 177.256 | 6696.08 | 172.457 | 7080.88 | 172.457 | 7080.88 | 177.315 | 7818.45 | 142.376 | 5759.79 | 187.024 | 6232.46 |
| 34 | 171.177 | 7252.06 | 175.765 | 6871.85 | 171.177 | 7252.06 | 171.177 | 7252.06 | 175.863 | 7994.32 | 141.398 | 5901.18 | 184.814 | 6417.28 |
| 35 | 169.942 | 7422 | 174.334 | 7046.18 | 169.942 | 7422 | 169.942 | 7422 | 174.465 | 8168.78 | 140.453 | 6041.64 | 182.753 | 6600.03 |
| 36 | 168.747 | 7590.74 | 172.958 | 7219.14 | 168.747 | 7590.74 | 168.747 | 7590.74 | 173.118 | 8341.9 | 139.539 | 6181.18 | 180.821 | 6780.85 |
| 37 | 167.591 | 7758.34 | 171.633 | 7390.77 | 167.591 | 7758.34 | 167.591 | 7758.34 | 171.818 | 8513.72 | 138.654 | 6319.83 | 179.001 | 6959.85 |
| 38 | 166.472 | 7924.81 | 170.357 | 7561.13 | 166.472 | 7924.81 | 166.472 | 7924.81 | 170.563 | 8684.28 | 137.797 | 6457.63 | 177.283 | 7137.14 |
| 39 | 165.387 | 8090.2 | 169.125 | 7730.25 | 165.387 | 8090.2 | 165.387 | 8090.2 | 169.35 | 8853.63 | 136.966 | 6594.59 | 175.654 | 7312.79 |
| 40 | 164.335 | 8254.53 | 167.935 | 7898.19 | 164.335 | 8254.53 | 164.335 | 8254.53 | 168.177 | 9021.81 | 136.159 | 6730.75 | 174.105 | 7486.89 |
| 41 | 163.314 | 8417.84 | 166.785 | 8064.97 | 163.314 | 8417.84 | 163.314 | 8417.84 | 167.042 | 9188.85 | 135.376 | 6866.13 | 172.629 | 7659.52 |
| 42 | 162.322 | 8580.17 | 165.672 | 8230.64 | 162.322 | 8580.17 | 162.322 | 8580.17 | 165.941 | 9354.79 | 134.615 | 7000.74 | 171.22 | 7830.74 |
| 43 | 161.358 | 8741.52 | 164.594 | 8395.24 | 161.358 | 8741.52 | 161.358 | 8741.52 | 164.874 | 9519.66 | 133.875 | 7134.62 | 169.871 | 8000.61 |
| 44 | 160.421 | 8901.94 | 163.549 | 8558.79 | 160.421 | 8901.94 | 160.421 | 8901.94 | 163.839 | 9683.5 | 133.155 | 7267.78 | 168.577 | 8169.19 |
| 45 | 159.508 | 9061.45 | 162.535 | 8721.32 | 159.508 | 9061.45 | 159.508 | 9061.45 | 162.833 | 9846.33 | 132.455 | 7400.23 | 167.334 | 8336.53 |
| 46 | 158.62 | 9220.07 | 161.552 | 8882.87 | 158.62 | 9220.07 | 158.62 | 9220.07 | 161.856 | 10008.2 | 131.772 | 7532 | 166.139 | 8502.66 |
| 47 | 157.755 | 9377.83 | 160.596 | 9043.47 | 157.755 | 9377.83 | 157.755 | 9377.83 | 160.907 | 10169.1 | 131.107 | 7663.11 | 164.988 | 8667.65 |
| 48 | 156.912 | 9534.74 | 159.667 | 9203.14 | 156.912 | 9534.74 | 156.912 | 9534.74 | 159.983 | 10329.1 | 130.458 | 7793.57 | 163.877 | 8831.53 |
| Nights would build their own skids start to finish, so each crew climbs its own curve. Night BCM also starts at unit 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (9 more sheets in the original file: Plans, Estimate, Copper, Hours\_160, Assumptions, Memo\_Tie, In\_Tickets, In\_SerialLog, In\_Calendar)

## Culebra\_Creek\_Phase2\_Memo\_to\_Taylor.docx

[Open the file](output/Culebra_Creek_Phase2_Memo_to_Taylor.docx) · Word document, 102 KB

**MEMO**

**To:** Janet Taylor **From:** Industrial Engineering **Cc:** Lauren Huang **Date:** July 21, 2026

**Subject:** Culebra Creek Phase 2, 48 PS-750 Rev C skids: cost, build plan and the 160-hour request

The order costs **\$5,836,000 at full cost (\$121,584 a skid) and \$5,156,900 out-of-pocket (\$107,436 a skid)**. Build it with one ten-person day crew, purchased control harnesses on the first 12 skids, and ten-hour days through March 5. That plan makes all five ship dates. Do not accept 160 Cell 4 hours. **Offer 192 hours a skid, as an average over the 48.** The December 18 date holds only if two purchase orders go out early: transformers by August 3 and harnesses by August 14.

##### 1. What it costs

|                                                | **Full cost, per skid** | **Full cost, order** | **Out-of-pocket, per skid** | **Out-of-pocket, order** |
|------------------------------------------------|-------------------------|----------------------|-----------------------------|--------------------------|
| Purchased material, less copper drops returned | \$95,029                | \$4,561,400          | \$95,029                    | \$4,561,400              |
| Material burden                                | \$3,338                 | \$160,200            | \-                          | \-                       |
| Direct labor, payroll tax and benefits         | \$9,125                 | \$438,000            | \$9,125                     | \$438,000                |
| Variable burden                                | \$2,464                 | \$118,300            | \$2,464                     | \$118,300                |
| Fixed burden                                   | \$10,811                | \$518,900            | \-                          | \-                       |
| Overtime premium                               | \$509                   | \$24,400             | \$509                       | \$24,400                 |
| Nonrecurring: test program and fixtures        | \$308                   | \$14,800             | \$308                       | \$14,800                 |
| **Total**                                      | **\$121,584**           | **\$5,836,000**      | **\$107,436**               | **\$5,156,900**          |

Full cost is the base for the price; Finance still adds SG&A, warranty, freight out and profit. Out-of-pocket is the floor in a negotiation. Each skid takes 245 hours: 192 in Cell 4, 31 in fabrication, 16 in test and 6 in shipping. Full cost could run from \$5,745,700 to \$5,906,400, depending on how much the crew has forgotten since March. The \$16,600 already spent on prototypes is in neither figure.

##### 2. How to build it

| **Ship date**                 | **Dec 18** | **Jan 29** | **Feb 26** | **Mar 25** | **Apr 30** |
|-------------------------------|------------|------------|------------|------------|------------|
| Skids due, to date            | 11         | 20         | 29         | 38         | 48         |
| Must be out of Cell 4 by      | Dec 11     | Jan 22     | Feb 19     | Mar 18     | Apr 22     |
| Cell 4 hours needed           | 2,306      | 4,245      | 5,977      | 7,561      | 9,203      |
| Cell 4 hours available        | 2,464      | 4,488      | 6,248      | 7,762      | 9,451      |
| **Margin, hours**             | **158**    | **243**    | **271**    | **200**    | **248**    |
| Last skid due leaves the cell | Dec 11     | Jan 21     | Feb 18     | Mar 18     | Apr 21     |

| **Plan**                                           | **Makes the dates?**    | **Cell 4 hours** | **Out-of-pocket against our plan** | **Full cost against our plan** |
|----------------------------------------------------|-------------------------|------------------|------------------------------------|--------------------------------|
| **Day crew, overtime, 12 harness sets (our plan)** | **Yes**                 | **9,203**        | **base**                           | **base**                       |
| Day crew, overtime, all harnesses built here       | No, 401 hr short Dec 18 | 9,535            | -\$13,100                          | -\$100                         |
| Second shift, no overtime                          | Only in the best case   | 10,674           | +\$52,300                          | +\$114,500                     |
| Harness sets on 24 skids                           | Yes                     | 8,832            | +\$9,600                           | -\$5,300                       |
| Harness sets on all 48                             | Yes                     | 7,794            | +\$19,900                          | -\$37,400                      |

The last row of the first table comes from a day-by-day build with at most four skids in the cell, so it counts work in process. The plan uses 1,620 paid hours of overtime.

**Second shift.** Shirley prefers it. It costs \$52,300 more because two crews each have to learn the skid. It makes December 18 only if a night crew that has never built a PS-750 starts as far along as days. If it starts from nothing, it is 2 skids short on that date unless days also work overtime.

**Harnesses on all 48.** At the shop rate, 36 more sets save \$127,100 against \$102,100 in added price, so they look worth buying. But the shop rate includes fixed burden that we pay anyway. The cash saving is \$82,200, less than the sets cost. The first 12 are worth it because nothing else in the day plan makes December 18.

**December 18 is tight.** The eleventh skid leaves the cell on the last allowed day, with the crew already at ten hours. The margin is 158 hours. Five skids should be out of the cell by November 20; if not, we are behind with no overtime left. The cheapest protection is people: badges 4188 and 4291 built both earlier jobs and are staying on PS-500. Ask for them in place of two pool people.

##### 3. The answer on 160 hours

(picture: Cell 4 hours per skid by serial number: Phase 1A and 1B actual, Phase 2 estimate, and the 160 hours requested)

What Layla can tell Culebra Creek: “Your inspector's 162 hours on S/N 024 is right, but that skid is not a Phase 2 skid. Its control harness came ready-made from an outside shop, which took 44 hours out of our cell. It had no branch monitoring, which adds 20. And it was the tenth skid in a row for its crew. The curve goes down only while a crew keeps building. After six months away in 2025, hours went from 199 on the last skid to 275 on the next. Phase 2 starts after eight months away, with four of the ten people back. Averaged over 48 skids, less what we gain from the longer run (27 hours) and from buying the first 12 harnesses (7), that comes to 192.”

Write it as an average, audited on the order total of 9,203 hours, not as a cap on each skid. We expect 263 hours on the first skid, 239 on S/N 039 (the first we wire ourselves) and 160 on the last, the only one at 160. Agreeing to 160 would leave us 1,523 hours short, worth \$136,900 at full cost and \$71,100 out-of-pocket. Even if the crew had forgotten nothing, the average would be 171. The 192 is our estimate with no cushion in it. A slightly slower restart would make it 195.

##### 4. Copper

A \$0.50 a pound move changes the order by **\$37,400 at full cost and \$36,100 out-of-pocket**, up or down (\$779 and \$752 a skid). About 76% of that is in the transformers. The estimate uses the June average of \$5.64. Both suppliers settle on the month before each shipment, so we carry this risk unless the price has a copper clause. We recommend asking for one.

##### 5. Assumptions that matter most

- **Restart.** The crew starts Phase 2 as if it had already built four skids, which is where it restarted in January. If it is one skid worse, add 141 hours and \$12,700 at full cost; December 18 still holds. If the crew remembers nothing, the order costs \$5,906,400 and December 18 is missed. Shirley expects no loss at all (\$5,745,700). January says otherwise.

- **Rework stays in at 6.4% of direct hours.** Shirley asked to drop it. The bad bus was 21% of rework, and that part is out. The rest ran at the same rate on both jobs. Dropping it would hide \$49,800.

- **Branch monitoring** has a standard of 9.34 hours from Olga's study, but new work takes longer at first. We carry an average of 19. Using the standard flat would understate the order by \$43,100.

- **Harness learning.** We assume the crew gains no harness practice on the 12 bought sets. If that is too cautious, the order is \$24,100 lower.

##### 6. What we need from you on July 23

1.  Approve the plan and the harness order (\$38,900) by August 14, when the quote expires. It cannot be cancelled once wire is cut. Without it, do not commit to December 18.

2.  Release the transformer order by August 3 to land the first six on October 26. The next release must arrive before November 19, when the seventh skid starts.

3.  If Culebra Creek will not have signed by then, decide whether we order at our own risk.
