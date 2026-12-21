# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Log\_Rules.docx

[Open the file](inputs/Log_Rules.docx) · Word document, 38 KB

#### Keeping the maintenance log

Pequonnock Healthcare Linen Services, Bridgeport plant. Revised January 2026. V. Burns

##### Repair Log

- One line for each job, in the order the jobs started, next number up.

- A job passed from one shift to the next stays one line. Name everyone who worked on it and add their hours together. A machine that sits down waiting for a part is also one job and one line.

- If somebody looked at a machine, found nothing and did nothing, it does not get a line. PMs go in the PM Record.

- Use the equipment number from the Equipment tab. The old tags are still painted on the machines and people still write them.

- Down is when it stopped, or when it was noted if it kept running. Up is when it went back in service. Leave Up blank if it never came out of production, and for Sunday jobs.

- Shift is 1, 2 or S (Sunday), whichever shift the job started on.

- Parts and cost come from the storeroom issue report: part number, quantity after returns, at the issue cost. Bench stock has no cost. Write "bench stock" in Remarks. Anything charged to SHOP stays out of the log.

- Initials: GR George Reynolds, CR Cheyenne Roberts, DE Dennis Edwards, CL Chris Lawrence.

##### Downtime minutes

- Count only scheduled production hours: Monday to Friday 5:00 AM to 9:30 PM, Saturday 5:00 AM to 1:15 PM. Nothing on Sunday.

- Count the whole time the machine was out, including waiting on parts. Breaks do not come out.

- Standby machines count like any other. Running slow is 0 minutes; say so in Remarks. PM time is not downtime.

##### Codes

Code what failed first, not everything that got changed while you were in there.

| Code | Covers                                                                       |
|------|------------------------------------------------------------------------------|
| BRG  | Bearings, bushings, support wheels, trolleys                                 |
| DRV  | Belts, belt lacing, chains, sprockets, couplings, gearboxes and their seals  |
| HYD  | Hydraulic pumps, hoses, valves, filters                                      |
| PNE  | Air cylinders, air valves, lines, drains                                     |
| ELE  | Motors (windings), starters, sensors, switches, controls, wiring             |
| HTG  | Burners and ignition, steam, traps, rotary joints                            |
| WTR  | Water valves, drains, pumps and pump seals, dosing, tunnel compartment seals |
| FIN  | Ironer pads, covers, guide tapes, spreader clamps                            |
| JAM  | Linen jam, wrap or foreign object                                            |
| ADJ  | Cleaned, reset or adjusted, no part failed                                   |

##### Status and open items

- C: fixed. T: temporary, or running but needs a proper repair. W: not worked on yet, waiting on a part, a date or a contractor.

- Every T and W gets a line in Open Items. So does anything found on a PM that needs fixing; put the PM number under From.

- When the follow-up is done it gets its own line in the Repair Log, and the open item is closed with that log number. The first line keeps its T or W.

##### PM Record, PM Schedule and meters

- One line for each PM done, with the hour meter if the machine has one.

- Lube goes in as total ounces. Our grease guns put out 0.05 oz a stroke.

- Next due: run-hour PMs are the meter at the PM plus the interval. Weekly ones are the date plus the interval.

- Bring Last done and Next due up to date in the PM Schedule. Enter the Sunday readings in Meter Readings.

##### Week tab

- One tab a week, same layout as the week before. It goes to the production meeting.

- PMs due are the ones whose next due date or meter was reached by Sunday, counting anything left over from before. One done ahead of time goes under Done early and stays out of the percentage.

- PMs that were missed are listed here, not in Open Items.

- A stop is a Repair Log line with downtime over 0. List the five longest.

- Finish with two or three notes in plain words: what hurt production, anything that keeps coming back, what is coming up.

## Maint\_Log\_2026.xlsx

[Open the file](inputs/Maint_Log_2026.xlsx) · Excel workbook, 40 KB

**Sheet: Repair Log**

| Repair log 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bridgeport plant. Weeks 1 to 8 are filed in Maint\_Log\_2026\_wk01-08. Log numbers carry on from there. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log no. | Wk | Date | Shift | Equip | Line | Down / noted | Up | Down min | Problem | Cause | Work done | Code | By | Labor hr | Parts used |
| 26-0163 | 9 | 2026-02-23 | 1 | IR-03 | IR3 | 2026-02-23 05:15 | 2026-02-23 05:50 | 35 | Guide tapes off at roll 3 exit | Tape lacing worn through, 2 tapes wrapped | Cut out wrap, replaced 4 tapes | FIN | GR | 0.75 | GT-150 x4 |
| 26-0164 | 9 | 2026-02-23 | 1 | DR-03 | DRY | 2026-02-23 09:00 | 2026-02-23 09:40 | 40 | Burner locks out on light-off | Flame rod coated with lint | Cleaned rod and burner tube, reset, 3 good starts | ADJ | GR | 0.75 |   |
| 26-0165 | 9 | 2026-02-23 | 2 | WX-02 | WX | 2026-02-23 15:20 | 2026-02-23 16:10 | 50 | Will not drain, high level alarm | Drain valve diaphragm split | Replaced diaphragm kit, checked open and close | WTR | CR | 1 | DV-3K x1 |
| 26-0166 | 9 | 2026-02-24 | 1 | TW-01 | T1 | 2026-02-24 06:40 | 2026-02-24 07:30 | 50 | Stops before transfer, no drum position signal | Prox sensor failed | Replaced sensor, set gap 5 mm | ELE | GR | 1 | PX-18M x1 |
| 26-0167 | 9 | 2026-02-24 | 1 | SP-02 | SP | 2026-02-24 10:15 | 2026-02-24 10:40 | 25 | Pieces skewing at first fold | Two infeed belts glazed and stretched | Replaced both belts | DRV | GR | 0.5 | FB-220 x2 |
| 26-0168 | 9 | 2026-02-24 | 2 | FF-01 | IR1 | 2026-02-24 17:05 | 2026-02-24 17:30 | 25 | Fold length drifting | Measuring wheel lint-packed | Cleaned wheel, reset fold length | ADJ | CR | 0.5 |   |
| 26-0169 | 9 | 2026-02-25 | 1 | SL-01 | SUP | 2026-02-25 05:50 | 2026-02-25 06:05 | 15 | Belt stalled | Blanket wrapped on tail pulley | Locked out, cut out blanket, tracked belt | JAM | GR | 0.25 |   |
| 26-0170 | 9 | 2026-02-25 | 1 | PX-02 | T2 | 2026-02-25 08:30 | 2026-02-25 09:45 | 75 | Press dropped pressure, oil on floor | Cylinder supply hose burst at crimp | Replaced hose, added oil, bled, 3 cycles at pressure | HYD | GR | 1.5 | HH-2212 x1, OIL-AW46 x6 |
| 26-0171 | 9 | 2026-02-25 | 2 | IR-01 | IR1 | 2026-02-25 14:20 | 2026-02-25 15:10 | 50 | Roll 2 not turning | Drive chain parted at connecting link | Replaced link, set chain slack 1/2 in | DRV | CR | 1 | CL-60 x1 |
| 26-0172 | 9 | 2026-02-25 | 2 | DR-08 | DRY | 2026-02-25 19:10 | 2026-02-25 20:00 | 50 | Drum not turning, motor runs | Drive belts broken | Replaced belt set, set tension | DRV | CR | 1 | VB-B85 x2 |
| 26-0173 | 9 | 2026-02-26 | 1 | AC-01 | SUP | 2026-02-26 07:00 |   | 0 | Water in air line at folders | Auto drain stuck shut | Replaced auto drain, blew down header | PNE | GR | 0.5 | DRN-1 x1 |
| 26-0174 | 9 | 2026-02-26 | 1 | SF-02 | IR2 | 2026-02-26 11:10 | 2026-02-26 11:40 | 30 | Clamps dropping sheet corners | Clamp pads worn smooth | Replaced 4 pads | FIN | GR | 0.5 | CP-20 x4 |
| 26-0175 | 9 | 2026-02-26 | 2 | TW-02 | T2 | 2026-02-26 16:00 | 2026-02-26 16:25 | 25 | Load chute blocked | Double sling drop | Cleared chute, restarted | JAM | CR | 0.5 |   |
| 26-0176 | 9 | 2026-02-26 | 2 | CW-01 | SUP | 2026-02-26 18:30 | 2026-02-26 19:15 | 45 | Carts coming out dirty | Spray header plugged | Pulled and cleaned nozzles | ADJ | CR | 0.75 |   |
| 26-0177 | 9 | 2026-02-27 | 1 | ML-01 | SUP | 2026-02-27 06:20 | 2026-02-27 06:45 | 25 | Sling hung up at switch 4 | Trolley wheel seized | Swapped trolley | BRG | GR | 0.5 | TR-118 x1 |
| 26-0178 | 9 | 2026-02-27 | 1 | DR-01 | DRY | 2026-02-27 10:10 |   | 0 | Slow to heat | Exhaust damper actuator sticking | Freed and lubed actuator, strokes but slow | PNE | GR | 0.5 |   |
| 26-0179 | 9 | 2026-02-27 | 2 | SP-04 | SP | 2026-02-27 15:30 | 2026-02-27 16:00 | 30 | No air blast on second fold | Solenoid valve failed | Replaced valve | PNE | CR | 0.5 | SV-024 x1 |
| 26-0180 | 9 | 2026-02-27 | 2 | FF-03 | IR3 | 2026-02-27 20:10 | 2026-02-28 06:00 | 140 | Crossfold conveyor noisy, then stopped | Drive shaft flange bearing failed | Pulled shaft Fri night. Fitted new bearing Sat, aligned, greased | BRG | CR, DE | 2.75 | BRG-F210 x1 |
| 26-0181 | 9 | 2026-02-28 | 1 | DR-05 | DRY | 2026-02-28 08:00 | 2026-02-28 08:50 | 50 | No ignition | Electrode cracked | Replaced electrode, gap 1/8 in | HTG | DE | 1 | DR-4417 x1 |
| 26-0182 | 9 | 2026-03-01 | S | BR-02 | SUP | 2026-03-01 09:30 |   | 0 | Feedwater check valve chatters at low fire | Valve seat worn | Observed only. Boiler contractor job | WTR | DE | 0.25 |   |
| 26-0183 | 10 | 2026-03-02 | 1 | IR-01 | IR1 | 2026-03-02 05:10 | 2026-03-02 05:40 | 30 | Sheets rolling to one side | Roll 1 pressure uneven | Reset air pressure both ends, ran test sheets | ADJ | GR | 0.5 |   |
| 26-0184 | 10 | 2026-03-02 | 1 | TW-02 | T2 | 2026-03-02 07:55 | 2026-03-02 09:05 | 70 | Recirc pump dead, tunnel alarmed out | Pump contactor burned | Replaced contactor, checked amps and overload | ELE | GR | 1.25 | CT-3P x1 |
| 26-0185 | 10 | 2026-03-02 | 2 | DR-06 | DRY | 2026-03-02 16:15 | 2026-03-02 17:00 | 45 | Thumping when loaded | Drum support wheel flat-spotted | Replaced wheel, checked drum level | BRG | CR | 1 | DW-0810 x1 |
| 26-0186 | 10 | 2026-03-03 | 1 | TW-01 | T1 | 2026-03-03 06:05 | 2026-03-03 08:15 | 130 | Drum stopped, motor turning | Gearmotor coupling insert sheared | Replaced insert, aligned coupling, ran empty 10 min | DRV | GR, CL | 4.25 | CPL-7 x1 |
| 26-0187 | 10 | 2026-03-03 | 1 | SP-03 | SP | 2026-03-03 12:00 | 2026-03-03 12:20 | 20 | Miscounting stacks | Photo-eye dirty | Cleaned and realigned eye | ADJ | GR | 0.25 |   |
| 26-0188 | 10 | 2026-03-03 | 2 | IR-02 | IR2 | 2026-03-03 14:30 | 2026-03-03 15:05 | 35 | Guide tapes wrapped roll 2 | Tape broke at lacing | Cut out wrap, replaced 3 tapes | FIN | CR | 0.75 | GT-150 x3 |
| 26-0189 | 10 | 2026-03-03 | 2 | IR-02 | IR2 | 2026-03-03 19:30 |   | 0 | Oil dripping under roll 3 gearbox | Input shaft seal worn | Topped up gearbox 1 qt, set drip pan | DRV | CR | 0.5 | OIL-GL220 x1 |
| 26-0190 | 10 | 2026-03-04 | 1 | SL-01 | SUP | 2026-03-04 07:05 | 2026-03-04 07:20 | 15 | Belt stalled | Gown ties wound on drive pulley | Locked out, cut out, restarted | JAM | GR | 0.25 |   |
| 26-0191 | 10 | 2026-03-04 | 1 | LC-01 | SUP | 2026-03-04 09:20 | 2026-03-04 10:00 | 40 | Shaker not running, high back-pressure | Starter overload tripped, loose terminal | Tightened terminal, reset, checked amps | ELE | GR | 0.75 |   |
| 26-0192 | 10 | 2026-03-04 | 2 | WX-01 | WX | 2026-03-04 16:40 | 2026-03-04 17:25 | 45 | Will not reach extract speed | Drive belts slipping, worn | Replaced belt set | DRV | CR | 1 | VB-B85 x4 |
| 26-0193 | 10 | 2026-03-04 | 2 | CW-01 | SUP | 2026-03-04 18:10 |   | 0 | Spray pump dripping at shaft | Pump seal worn | Snugged up, still drips. Needs seal | WTR | CR | 0.25 |   |
| 26-0194 | 10 | 2026-03-05 | 1 | PX-01 | T1 | 2026-03-05 07:20 | 2026-03-05 07:45 | 25 | Slow to reach pressure | Air in hydraulic oil after low level | Bled cylinder, level OK | ADJ | GR | 0.5 |   |
| 26-0195 | 10 | 2026-03-05 | 1 | DR-07 | DRY | 2026-03-05 10:30 | 2026-03-05 11:15 | 45 | Overheats, scorched load | Outlet temp probe reading low | Replaced RTD, checked against thermometer | ELE | GR | 1 | RTD-6 x1 |
| 26-0196 | 10 | 2026-03-05 | 2 | IR-03 | IR3 | 2026-03-05 13:50 | 2026-03-05 15:20 | 90 | Marks on sheets from roll 3 | Cover torn | Replaced cover, waxed, ran in | FIN | CR, CL | 3 | CV-32120 x1 |
| 26-0197 | 10 | 2026-03-05 | 2 | FF-02 | IR2 | 2026-03-05 19:00 | 2026-03-05 19:25 | 25 | Folder not seeing sheets | Infeed photo-eye out of line | Realigned eye | ADJ | CR | 0.5 |   |
| 26-0198 | 10 | 2026-03-06 | 1 | ML-01 | SUP | 2026-03-06 06:10 | 2026-03-06 06:30 | 20 | Sling jam at lift | Two slings tangled | Cleared, restarted | JAM | GR | 0.25 |   |
| 26-0199 | 10 | 2026-03-06 | 1 | SF-03 | IR3 | 2026-03-06 08:45 | 2026-03-06 09:20 | 35 | Right carriage not returning | Solenoid valve sticking | Replaced valve | PNE | GR | 0.5 | SV-024 x1 |
| 26-0200 | 10 | 2026-03-06 | 2 | TW-02 | T2 | 2026-03-06 17:10 | 2026-03-06 17:40 | 30 | Compartment 1 slow to fill | Fill valve coil weak | Replaced coil kit | WTR | CR | 0.5 | FV-15 x1 |
| 26-0201 | 10 | 2026-03-07 | 1 | DR-03 | DRY | 2026-03-07 07:15 | 2026-03-07 07:55 | 40 | No ignition | Ignition lead burned through | Replaced lead | HTG | DE | 0.75 | IW-36 x1 |
| 26-0202 | 10 | 2026-03-07 | 1 | SP-01 | SP | 2026-03-07 10:20 | 2026-03-07 10:35 | 15 | Pieces jammed at stacker | Torn towel in belts | Cleared | JAM | DE | 0.25 |   |
| 26-0203 | 10 | 2026-03-08 | S | PX-02 | T2 | 2026-03-08 08:00 |   | 0 | Relief valve leaking by (OI-10) | Relief cartridge seat worn | Replaced cartridge, set pressure, 5 test cycles | HYD | DE | 1.5 | RV-210 x1 |

… (more columns in the original file)

**Sheet: PM Record**

| PM and lube record 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for each PM done. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Wk | PM no. | Equip | By | Hour meter | Lube used | Labor hr | Parts used | Parts \$ | Found / remarks | Next due date | Next due meter |
| 2026-02-23 | 9 | PM-203 | AC-01 | GR | 52145 |   | 0.25 |   | 0 | OK | 2026-03-02 |   |
| 2026-02-23 | 9 | PM-204 | AC-02 | GR | 64321 |   | 0.25 |   | 0 | OK | 2026-03-02 |   |
| 2026-02-23 | 9 | PM-211 | BR-01 | GR |   |   | 0.25 |   | 0 | OK | 2026-03-02 |   |
| 2026-02-23 | 9 | PM-212 | BR-02 | GR |   |   | 0.25 |   | 0 | OK | 2026-03-02 |   |
| 2026-02-25 | 9 | PM-221 | LC-01 | GR |   |   | 0.5 | FS-608 x1 | 19.8 | 1 sock torn, changed | 2026-03-04 |   |
| 2026-02-26 | 9 | PM-191 | ML-01 | GR |   | Chain oil | 0.5 |   | 0 | OK | 2026-03-12 |   |
| 2026-02-28 | 9 | PM-161 | IR-01 | DE | 71549 | Ironer HT, 2.4 oz | 0.25 |   | 0 | OK | 2026-03-07 |   |
| 2026-02-28 | 9 | PM-162 | IR-02 | DE | 70898 | Ironer HT, 2.4 oz | 0.25 |   | 0 | OK | 2026-03-07 |   |
| 2026-02-28 | 9 | PM-163 | IR-03 | DE | 33324 | Ironer HT, 2.4 oz | 0.25 |   | 0 | OK, all warm | 2026-03-07 |   |
| 2026-03-01 | 9 | PM-111 | TW-02 | DE | 61961 | EP-2, 4.0 oz | 0.5 |   | 0 | OK |   | 62211 |
| 2026-03-01 | 9 | PM-131 | SC-01 | DE |   | Chain oil | 0.5 |   | 0 | OK | 2026-03-08 |   |
| 2026-03-01 | 9 | PM-142 | WX-02 | DE | 46152 | EP-2, 2.0 oz | 0.5 |   | 0 | OK |   | 46352 |
| 2026-03-01 | 9 | PM-151 | DR-01 | DE | 88486 | EP-2, 0.5 oz | 1 |   | 0 | Cleaned. Damper slow, OI-11 |   | 88986 |
| 2026-03-01 | 9 | PM-166 | IR-03 | DE | 33324 | ISO 220 | 1 |   | 0 | OK |   | 33824 |
| 2026-03-01 | 9 | PM-172 | FF-02 | DE | 48860 | EP-2, 1.0 oz | 0.5 |   | 0 | OK |   | 49110 |
| 2026-03-01 | 9 | PM-181 | SP-01 | DE | 40200 | EP-2, 0.8 oz | 0.5 |   | 0 | OK |   | 40700 |
| 2026-03-02 | 10 | PM-203 | AC-01 | GR | 52264 |   | 0.25 |   | 0 | OK | 2026-03-09 |   |
| 2026-03-02 | 10 | PM-204 | AC-02 | GR | 64395 |   | 0.25 |   | 0 | OK | 2026-03-09 |   |
| 2026-03-02 | 10 | PM-211 | BR-01 | GR |   |   | 0.25 |   | 0 | OK | 2026-03-09 |   |
| 2026-03-02 | 10 | PM-212 | BR-02 | GR |   |   | 0.25 |   | 0 | OK. Check valve chattering, OI-12 | 2026-03-09 |   |
| 2026-03-04 | 10 | PM-221 | LC-01 | GR |   |   | 0.5 |   | 0 | OK | 2026-03-11 |   |
| 2026-03-04 | 10 | PM-231 | SL-01 | GR |   | EP-2, 1.2 oz | 0.5 |   | 0 | OK | 2026-03-18 |   |
| 2026-03-07 | 10 | PM-161 | IR-01 | DE | 71633 | Ironer HT, 2.4 oz | 0.25 |   | 0 | OK | 2026-03-14 |   |
| 2026-03-07 | 10 | PM-162 | IR-02 | DE | 70981 | Ironer HT, 2.4 oz | 0.25 |   | 0 | OK | 2026-03-14 |   |
| 2026-03-07 | 10 | PM-163 | IR-03 | DE | 33407 | Ironer HT, 2.4 oz | 0.25 |   | 0 | OK | 2026-03-14 |   |
| 2026-03-08 | 10 | PM-124 | PX-02 | DE | 58584 | EP-2, 1.6 oz | 0.5 |   | 0 | OK |   | 58834 |
| 2026-03-08 | 10 | PM-131 | SC-01 | DE |   | Chain oil | 0.5 |   | 0 | OK, take-up near the end | 2026-03-15 |   |
| 2026-03-08 | 10 | PM-155 | DR-05 | DE | 41385 | EP-2, 0.5 oz | 1 |   | 0 | Cleaned, OK |   | 41885 |
| 2026-03-08 | 10 | PM-173 | FF-03 | DE | 33081 | EP-2, 1.0 oz | 0.5 |   | 0 | Bearing replaced 2/28 good |   | 33331 |

**Sheet: PM Schedule**

| PM schedule |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Last done and next due are updated each week from the PM record. |   |   |   |   |   |   |   |   |   |   |
| PM no. | Equip | Task | Lube | Amount | Interval | Unit | Last done | Last done meter | Next due date | Next due meter |
| PM-101 | TW-01 | Grease drum support roller bearings, check rollers | EP-2 | 8 pts x 0.50 oz | 250 | run hr | 2026-02-21 | 38196 |   | 38446 |
| PM-102 | TW-01 | Change gearmotor oil | ISO 220 | 6 gal | 4000 | run hr | 2025-07-02 | 35368 |   | 39368 |
| PM-111 | TW-02 | Grease drum support roller bearings, check rollers | EP-2 | 8 pts x 0.50 oz | 250 | run hr | 2026-03-01 | 61961 |   | 62211 |
| PM-112 | TW-02 | Change gearmotor oil | ISO 220 | 5 gal | 4000 | run hr | 2025-08-11 | 59575 |   | 63575 |
| PM-121 | PX-01 | Change hydraulic return filter, sample oil | - | - | 1000 | run hr | 2026-01-16 | 36508 |   | 37508 |
| PM-122 | PX-01 | Grease guide columns, check hoses and fittings | EP-2 | 4 pts x 0.40 oz | 250 | run hr | 2026-02-19 | 36906 |   | 37156 |
| PM-123 | PX-02 | Change hydraulic return filter, sample oil | - | - | 1000 | run hr | 2025-12-29 | 57783 |   | 58783 |
| PM-124 | PX-02 | Grease guide columns, check hoses and fittings | EP-2 | 4 pts x 0.40 oz | 250 | run hr | 2026-03-08 | 58584 |   | 58834 |
| PM-131 | SC-01 | Oil drive and lift chains, check sprockets and wheels | Chain oil | light coat | 1 | wk | 2026-03-08 |   | 2026-03-15 |   |
| PM-141 | WX-01 | Grease main bearings, check belts and door gasket | EP-2 | 2 pts x 1.00 oz | 200 | run hr | 2026-02-17 | 47265 |   | 47465 |
| PM-142 | WX-02 | Grease main bearings, check belts and door gasket | EP-2 | 2 pts x 1.00 oz | 200 | run hr | 2026-03-01 | 46152 |   | 46352 |
| PM-151 | DR-01 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-03-01 | 88486 |   | 88986 |
| PM-152 | DR-02 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-02-16 | 87852 |   | 88352 |
| PM-153 | DR-03 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-01-26 | 87806 |   | 88306 |
| PM-154 | DR-04 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-02-11 | 86619 |   | 87119 |
| PM-155 | DR-05 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-03-08 | 41385 |   | 41885 |
| PM-156 | DR-06 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-01-31 | 40755 |   | 41255 |
| PM-157 | DR-07 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-02-21 | 41458 |   | 41958 |
| PM-158 | DR-08 | Clean burner and ducts, check belts and wheels, grease blower | EP-2 | 2 pts x 0.25 oz | 500 | run hr | 2026-01-26 | 40220 |   | 40720 |
| PM-161 | IR-01 | Grease roll bearings | Ironer HT | 6 pts x 0.40 oz | 1 | wk | 2026-03-07 | 71633 | 2026-03-14 |   |
| PM-162 | IR-02 | Grease roll bearings | Ironer HT | 6 pts x 0.40 oz | 1 | wk | 2026-03-07 | 70981 | 2026-03-14 |   |
| PM-163 | IR-03 | Grease roll bearings | Ironer HT | 6 pts x 0.40 oz | 1 | wk | 2026-03-07 | 33407 | 2026-03-14 |   |
| PM-164 | IR-01 | Oil drive chains, check gearbox levels, clean vacuum ducts | ISO 220 | top up | 500 | run hr | 2026-02-17 | 71402 |   | 71902 |
| PM-165 | IR-02 | Oil drive chains, check gearbox levels, clean vacuum ducts | ISO 220 | top up | 500 | run hr | 2026-01-30 | 70539 |   | 71039 |
| PM-166 | IR-03 | Oil drive chains, check gearbox levels, clean vacuum ducts | ISO 220 | top up | 500 | run hr | 2026-03-01 | 33324 |   | 33824 |
| PM-171 | FF-01 | Grease shaft bearings, check belts and blades | EP-2 | 10 pts x 0.10 oz | 250 | run hr | 2026-02-20 | 49869 |   | 50119 |
| PM-172 | FF-02 | Grease shaft bearings, check belts and blades | EP-2 | 10 pts x 0.10 oz | 250 | run hr | 2026-03-01 | 48860 |   | 49110 |
| PM-173 | FF-03 | Grease shaft bearings, check belts and blades | EP-2 | 10 pts x 0.10 oz | 250 | run hr | 2026-03-08 | 33081 |   | 33331 |
| PM-181 | SP-01 | Clean, check belts and air system, grease shaft bearings | EP-2 | 8 pts x 0.10 oz | 500 | run hr | 2026-03-01 | 40200 |   | 40700 |
| PM-182 | SP-02 | Clean, check belts and air system, grease shaft bearings | EP-2 | 8 pts x 0.10 oz | 500 | run hr | 2026-01-19 | 39095 |   | 39595 |
| PM-183 | SP-03 | Clean, check belts and air system, grease shaft bearings | EP-2 | 8 pts x 0.10 oz | 500 | run hr | 2026-01-27 | 26743 |   | 27243 |
| PM-184 | SP-04 | Clean, check belts and air system, grease shaft bearings | EP-2 | 8 pts x 0.10 oz | 500 | run hr | 2026-02-19 | 26445 |   | 26945 |
| PM-191 | ML-01 | Oil trolley chain, check switches and stops | Chain oil | light coat | 2 | wk | 2026-02-26 |   | 2026-03-12 |   |
| PM-201 | AC-01 | Change oil, oil filter, separator | ISO 46 RS | 5 gal | 2000 | run hr | 2026-01-05 | 51332 |   | 53332 |
| PM-202 | AC-02 | Change oil, oil filter, separator | ISO 46 RS | 5 gal | 2000 | run hr | 2025-08-30 | 62499 |   | 64499 |
| PM-203 | AC-01 | Check oil level, drains, temp and pressure | - | - | 1 | wk | 2026-03-02 | 52264 | 2026-03-09 |   |
| PM-204 | AC-02 | Check oil level, drains, temp and pressure | - | - | 1 | wk | 2026-03-02 | 64395 | 2026-03-09 |   |
| PM-211 | BR-01 | Test low-water cutoff, blow down | - | - | 1 | wk | 2026-03-02 |   | 2026-03-09 |   |
| PM-212 | BR-02 | Test low-water cutoff, blow down | - | - | 1 | wk | 2026-03-02 |   | 2026-03-09 |   |
| PM-221 | LC-01 | Check shaker, inspect filter socks | - | - | 1 | wk | 2026-03-04 |   | 2026-03-11 |   |
| PM-231 | SL-01 | Grease head and tail pulley bearings, check tracking | EP-2 | 4 pts x 0.30 oz | 2 | wk | 2026-03-04 |   | 2026-03-18 |   |

**Sheet: Meter Readings**

| Hour meter readings |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Read Sunday after the PM work. |   |   |   |   |   |   |   |
| Equip | Sun 2/22 | Sun 3/1 | Wk 9 hr | Sun 3/8 | Wk 10 hr | Sun 3/15 | Wk 11 hr |
| TW-01 | 38214 | 38300 | 86 | 38383 | 83 |   |   |
| TW-02 | 61877 | 61961 | 84 | 62044 | 83 |   |   |
| PX-01 | 36950 | 37033 | 83 | 37115 | 82 |   |   |
| PX-02 | 58420 | 58502 | 82 | 58584 | 82 |   |   |
| WX-01 | 47312 | 47379 | 67 | 47446 | 67 |   |   |
| WX-02 | 46088 | 46152 | 64 | 46218 | 66 |   |   |
| DR-01 | 88410 | 88486 | 76 | 88563 | 77 |   |   |
| DR-02 | 87922 | 87997 | 75 | 88073 | 76 |   |   |
| DR-03 | 88105 | 88183 | 78 | 88260 | 77 |   |   |
| DR-04 | 86740 | 86817 | 77 | 86894 | 77 |   |   |
| DR-05 | 41230 | 41307 | 77 | 41385 | 78 |   |   |
| DR-06 | 40987 | 41063 | 76 | 41139 | 76 |   |   |
| DR-07 | 41466 | 41543 | 77 | 41619 | 76 |   |   |
| DR-08 | 40512 | 40586 | 74 | 40660 | 74 |   |   |
| IR-01 | 71466 | 71549 | 83 | 71633 | 84 |   |   |
| FF-01 | 49903 | 49986 | 83 | 50070 | 84 |   |   |
| IR-02 | 70815 | 70898 | 83 | 70981 | 83 |   |   |
| FF-02 | 48777 | 48860 | 83 | 48942 | 82 |   |   |
| IR-03 | 33240 | 33324 | 84 | 33407 | 83 |   |   |
| FF-03 | 32916 | 32998 | 82 | 33081 | 83 |   |   |
| SP-01 | 40122 | 40200 | 78 | 40277 | 77 |   |   |
| SP-02 | 39460 | 39535 | 75 | 39610 | 75 |   |   |
| SP-03 | 27035 | 27114 | 79 | 27192 | 78 |   |   |
| SP-04 | 26481 | 26558 | 77 | 26635 | 77 |   |   |
| AC-01 | 52140 | 52254 | 114 | 52373 | 119 |   |   |
| AC-02 | 64318 | 64388 | 70 | 64462 | 74 |   |   |

**Sheet: Open Items**

| Open items 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| T = temporary repair, W = waiting, or found on a PM. |   |   |   |   |   |   |   |   |
| Item | Opened | From | Equip | What it needs | Parts / date | Status | Closed | Closed by log no. |
| OI-01 | 2026-01-07 | 26-0009 | SP-04 | Replace stacker belt |   | Closed | 2026-01-11 | 26-0016 |
| OI-02 | 2026-01-12 | PM-111 | TW-02 | Replace worn drum roller, position 3 |   | Closed | 2026-01-25 | 26-0058 |
| OI-03 | 2026-01-15 | 26-0031 | SF-01 | Replace frayed carriage cable |   | Closed | 2026-01-18 | 26-0039 |
| OI-04 | 2026-01-20 | 26-0044 | DR-05 | Replace door gasket |   | Closed | 2026-01-25 | 26-0060 |
| OI-05 | 2026-01-28 | 26-0071 | ML-01 | Straighten rail at lift 2 |   | Closed | 2026-02-01 | 26-0083 |
| OI-06 | 2026-02-03 | 26-0090 | IR-01 | Replace roll 3 vacuum hose |   | Closed | 2026-02-08 | 26-0107 |
| OI-07 | 2026-02-05 | PM-164 | IR-01 | Replace gearbox vent plug |   | Closed | 2026-02-08 | 26-0108 |
| OI-08 | 2026-02-11 | 26-0119 | LC-01 | Replace shaker springs |   | Closed | 2026-02-15 | 26-0131 |
| OI-09 | 2026-02-13 | 26-0126 | WX-02 | Replace cracked door handle |   | Closed | 2026-02-22 | 26-0160 |
| OI-10 | 2026-02-19 | 26-0151 | PX-02 | Replace relief valve cartridge | RV-210 due 3/6 | Closed | 2026-03-08 | 26-0203 |
| OI-11 | 2026-02-27 | 26-0178 | DR-01 | Replace exhaust damper actuator | Actuator due 3/27 | Open |   |   |
| OI-12 | 2026-03-01 | 26-0182 | BR-02 | Rebuild feedwater check valve | Contractor booked Thu 4/2 | Open |   |   |
| OI-13 | 2026-03-03 | 26-0189 | IR-02 | Replace roll 3 gearbox input seal | CR-225 due 3/12 | Open |   |   |
| OI-14 | 2026-03-04 | 26-0193 | CW-01 | Replace spray pump seal | PS-114 due 3/12 | Open |   |   |

**Sheet: Wk 09**

| Week 9 production and maintenance |   |   |   |   |   |   |   |   | Wk no. | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Monday 2/23/2026 to Sunday 3/1/2026    Bridgeport plant |   |   |   |   |   |   |   |   |   |   |
| 1. Production |   |   |   |   |   |   |   |   |   |   |
| Line | Unit | Mon 2/23 | Tue 2/24 | Wed 2/25 | Thu 2/26 | Fri 2/27 | Sat 2/28 | Week | Last week | Change |
| Tunnel 1 | lb | 58200 | 54450 | 56850 | 57000 | 54750 | 28350 | 309600 | 306450 | 0.0103 |
| Tunnel 2 | lb | 39490 | 39270 | 36520 | 37400 | 38720 | 19360 | 210760 | 211420 | -0.0031 |
| Washer-extractors | lb | 12150 | 12600 | 12600 | 12600 | 12600 | 6750 | 69300 | 69750 | -0.0065 |
| Total washed | lb | 109840 | 106320 | 105970 | 107000 | 106070 | 54460 | 589660 | 587620 | 0.0035 |
| Ironer line 1 | pc | 13615 | 13831 | 13059 | 14147 | 13991 | 7114 | 75757 | 75120 | 0.0085 |
| Ironer line 2 | pc | 13591 | 13281 | 13659 | 13493 | 13508 | 6626 | 74158 | 73985 | 0.0023 |
| Ironer line 3 | pc | 14192 | 14689 | 14849 | 14474 | 14074 | 6761 | 79039 | 78240 | 0.0102 |
| Total ironed | pc | 41398 | 41801 | 41567 | 42114 | 41573 | 20501 | 228954 | 227345 | 0.0071 |
| Small piece | pc | 71584 | 71274 | 73195 | 72761 | 71678 | 35498 | 395990 | 391560 | 0.0113 |
| 2. Downtime by line (scheduled production hours only) |   |   |   |   |   |   |   |   |   |   |
| Line | Stops | Down min | Sched min | % up | Output per run hour | Unit |   |   |   |   |
| Tunnel 1 | 1 | 50 | 5445 | 0.9908 | 3443.19 | lb |   |   |   |   |
| Tunnel 2 | 2 | 100 | 5445 | 0.9816 | 2365.87 | lb |   |   |   |   |
| Ironer line 1 | 2 | 75 | 5445 | 0.9862 | 846.447 | pc |   |   |   |   |
| Ironer line 2 | 1 | 30 | 5445 | 0.9945 | 821.695 | pc |   |   |   |   |
| Ironer line 3 | 2 | 175 | 5445 | 0.9679 | 899.875 | pc |   |   |   |   |
| Washer-extractors | 1 | 50 |   |   |   |   |   |   |   |   |
| Dryers and shuttle | 3 | 140 |   |   |   |   |   |   |   |   |
| Small piece | 2 | 55 |   |   |   |   |   |   |   |   |
| Support | 3 | 85 |   |   |   |   |   |   |   |   |
| Total | 17 | 760 |   |   |   |   |   |   |   |   |
| 3. Downtime by code |   |   |   |   | 4. Longest stops |   |   |   |   |   |
| Code | Stops | Down min | % of total |   | Log no. | Equip | Min | What failed |   |   |
| BRG | 2 | 165 | 0.2171 |   | 26-0180 | FF-03 | 140 | Drive shaft flange bearing failed |   |   |
| DRV | 3 | 125 | 0.1645 |   | 26-0170 | PX-02 | 75 | Cylinder supply hose burst at crimp |   |   |
| HYD | 1 | 75 | 0.0987 |   | 26-0165 | WX-02 | 50 | Drain valve diaphragm split |   |   |
| PNE | 1 | 30 | 0.0395 |   | 26-0166 | TW-01 | 50 | Prox sensor failed |   |   |
| ELE | 1 | 50 | 0.0658 |   | 26-0171 | IR-01 | 50 | Drive chain parted at connecting link |   |   |
| HTG | 1 | 50 | 0.0658 |   |   |   |   |   |   |   |
| WTR | 1 | 50 | 0.0658 |   |   |   |   |   |   |   |
| FIN | 2 | 65 | 0.0855 |   |   |   |   |   |   |   |
| JAM | 2 | 40 | 0.0526 |   |   |   |   |   |   |   |
| ADJ | 3 | 110 | 0.1447 |   |   |   |   |   |   |   |
| 5. PMs |   |   |   |   | 6. Labor and parts |   |   |   |   |   |
| Due this week | 16 |   |   |   |   | Repairs | PMs | Total |   |   |
| Due and done | 16 |   |   |   | Labor hr | 16 | 7.25 | 23.25 |   |   |
| % done | 1 |   |   |   | Parts \$ | 699.1 | 19.8 | 718.9 |   |   |
| Not done | None |   |   |   |   |   |   |   |   |   |
| Done early | None |   |   |   |   |   |   |   |   |   |
| 7. Open items |   |   |   |   |   |   |   |   |   |   |
| Opened | 2 |   |   |   |   |   |   |   |   |   |
| Closed | 0 |   |   |   |   |   |   |   |   |   |
| Still open | 3 |   |   |   |   |   |   |   |   |   |
| Open now | OI-10, OI-11, OI-12 |   |   |   |   |   |   |   |   |   |
| 8. Notes for the meeting |   |   |   |   |   |   |   |   |   |   |
| Folder 3 was down 140 min Friday night into Saturday with a failed drive shaft bearing. New bearing in, running quiet. |   |   |   |   |   |   |   |   |   |   |
| Press 2 burst a hose Wednesday and cost tunnel 2 75 min. Hoses on both presses get checked at the next PM. |   |   |   |   |   |   |   |   |   |   |
| Coming: boiler contractor for the boiler 2 check valve, date to be set. Dryer 1 damper actuator on order. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wk 10**

| Week 10 production and maintenance |   |   |   |   |   |   |   |   | Wk no. | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Monday 3/2/2026 to Sunday 3/8/2026    Bridgeport plant |   |   |   |   |   |   |   |   |   |   |
| 1. Production |   |   |   |   |   |   |   |   |   |   |
| Line | Unit | Mon 3/2 | Tue 3/3 | Wed 3/4 | Thu 3/5 | Fri 3/6 | Sat 3/7 | Week | Last week | Change |
| Tunnel 1 | lb | 57900 | 50400 | 55650 | 56550 | 58650 | 28500 | 307650 | 309600 | -0.0063 |
| Tunnel 2 | lb | 36630 | 38280 | 38500 | 39270 | 37840 | 19030 | 209550 | 210760 | -0.0057 |
| Washer-extractors | lb | 12600 | 12600 | 12150 | 12600 | 12600 | 6300 | 68850 | 69300 | -0.0065 |
| Total washed | lb | 107130 | 101280 | 106300 | 108420 | 109090 | 53830 | 586050 | 589660 | -0.0061 |
| Ironer line 1 | pc | 13550 | 13970 | 14164 | 14093 | 14137 | 7106 | 77020 | 75757 | 0.0167 |
| Ironer line 2 | pc | 13560 | 13159 | 13736 | 12826 | 13726 | 6894 | 73901 | 74158 | -0.0035 |
| Ironer line 3 | pc | 15039 | 14736 | 14828 | 13234 | 14285 | 7601 | 79723 | 79039 | 0.0087 |
| Total ironed | pc | 42149 | 41865 | 42728 | 40153 | 42148 | 21601 | 230644 | 228954 | 0.0074 |
| Small piece | pc | 72252 | 71455 | 72189 | 71872 | 72062 | 36321 | 396151 | 395990 | 0.0004 |
| 2. Downtime by line (scheduled production hours only) |   |   |   |   |   |   |   |   |   |   |
| Line | Stops | Down min | Sched min | % up | Output per run hour | Unit |   |   |   |   |
| Tunnel 1 | 2 | 155 | 5445 | 0.9715 | 3489.41 | lb |   |   |   |   |
| Tunnel 2 | 2 | 100 | 5445 | 0.9816 | 2352.29 | lb |   |   |   |   |
| Ironer line 1 | 1 | 30 | 5445 | 0.9945 | 853.407 | pc |   |   |   |   |
| Ironer line 2 | 2 | 60 | 5445 | 0.989 | 823.409 | pc |   |   |   |   |
| Ironer line 3 | 2 | 125 | 5445 | 0.977 | 899.132 | pc |   |   |   |   |
| Washer-extractors | 1 | 45 |   |   |   |   |   |   |   |   |
| Dryers and shuttle | 3 | 130 |   |   |   |   |   |   |   |   |
| Small piece | 2 | 35 |   |   |   |   |   |   |   |   |
| Support | 3 | 75 |   |   |   |   |   |   |   |   |
| Total | 18 | 755 |   |   |   |   |   |   |   |   |
| 3. Downtime by code |   |   |   |   | 4. Longest stops |   |   |   |   |   |
| Code | Stops | Down min | % of total |   | Log no. | Equip | Min | What failed |   |   |
| BRG | 1 | 45 | 0.0596 |   | 26-0186 | TW-01 | 130 | Gearmotor coupling insert sheared |   |   |
| DRV | 2 | 175 | 0.2318 |   | 26-0196 | IR-03 | 90 | Cover torn |   |   |
| HYD | 0 | 0 | 0 |   | 26-0184 | TW-02 | 70 | Pump contactor burned |   |   |
| PNE | 1 | 35 | 0.0464 |   | 26-0185 | DR-06 | 45 | Drum support wheel flat-spotted |   |   |
| ELE | 3 | 155 | 0.2053 |   | 26-0192 | WX-01 | 45 | Drive belts slipping, worn |   |   |
| HTG | 1 | 40 | 0.053 |   |   |   |   |   |   |   |
| WTR | 1 | 30 | 0.0397 |   |   |   |   |   |   |   |
| FIN | 2 | 125 | 0.1656 |   |   |   |   |   |   |   |
| JAM | 3 | 50 | 0.0662 |   |   |   |   |   |   |   |
| ADJ | 4 | 100 | 0.1325 |   |   |   |   |   |   |   |
| 5. PMs |   |   |   |   | 6. Labor and parts |   |   |   |   |   |
| Due this week | 14 |   |   |   |   | Repairs | PMs | Total |   |   |
| Due and done | 13 |   |   |   | Labor hr | 19.5 | 5.25 | 24.75 |   |   |
| % done | 0.9286 |   |   |   | Parts \$ | 955.3 | 0 | 955.3 |   |   |
| Not done | PM-182 |   |   |   |   |   |   |   |   |   |
| Done early | None |   |   |   |   |   |   |   |   |   |
| 7. Open items |   |   |   |   |   |   |   |   |   |   |
| Opened | 2 |   |   |   |   |   |   |   |   |   |
| Closed | 1 |   |   |   |   |   |   |   |   |   |
| Still open | 4 |   |   |   |   |   |   |   |   |   |
| Open now | OI-11, OI-12, OI-13, OI-14 |   |   |   |   |   |   |   |   |   |
| 8. Notes for the meeting |   |   |   |   |   |   |   |   |   |   |
| Tunnel 1 lost 130 min Tuesday to a sheared coupling insert. Coupling aligned, no trouble since. |   |   |   |   |   |   |   |   |   |   |
| Ironer 3 was down 90 min Thursday for a torn roll 3 cover. |   |   |   |   |   |   |   |   |   |   |
| Coming: ironer 2 gearbox seal and cart washer pump seal, parts for both due Thursday 3/12. PM-182 was missed and is first up. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Equipment**

| Equipment list |   |   |   |   |   |
|---|---|---|---|---|---|
| Equip no. | Description | Area | Line | Old tag | In service |
| TW-01 | Tunnel washer 1, 14 compartment, 150 lb batch | Wash aisle | T1 | W-21 | 2014 |
| TW-02 | Tunnel washer 2, 12 compartment, 110 lb batch | Wash aisle | T2 | W-22 | 2008 |
| PX-01 | Extraction press, tunnel 1 | Wash aisle | T1 | P-21 | 2014 |
| PX-02 | Extraction press, tunnel 2 | Wash aisle | T2 | P-22 | 2008 |
| WX-01 | Washer-extractor, 450 lb | Wash aisle | WX | W-11 | 2003 |
| WX-02 | Washer-extractor, 450 lb | Wash aisle | WX | W-12 | 2003 |
| SC-01 | Shuttle conveyor, presses to dryers | Dryer bank | DRY | C-3 | 2014 |
| DR-01 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 1 | 2008 |
| DR-02 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 2 | 2008 |
| DR-03 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 3 | 2008 |
| DR-04 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 4 | 2008 |
| DR-05 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 5 | 2014 |
| DR-06 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 6 | 2014 |
| DR-07 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 7 | 2014 |
| DR-08 | Pass-through gas dryer, 300 lb | Dryer bank | DRY | Dryer 8 | 2014 |
| SF-01 | Spreader-feeder, ironer line 1 | Flatwork | IR1 | #1 feeder | 2011 |
| IR-01 | Ironer, 3 roll, line 1 | Flatwork | IR1 | #1 ironer | 2005 |
| FF-01 | Folder-crossfolder, line 1 | Flatwork | IR1 | #1 folder | 2011 |
| SF-02 | Spreader-feeder, ironer line 2 | Flatwork | IR2 | #2 feeder | 2011 |
| IR-02 | Ironer, 3 roll, line 2 | Flatwork | IR2 | #2 ironer | 2005 |
| FF-02 | Folder-crossfolder, line 2 | Flatwork | IR2 | #2 folder | 2011 |
| SF-03 | Spreader-feeder, ironer line 3 | Flatwork | IR3 | #3 feeder | 2016 |
| IR-03 | Ironer, 3 roll, line 3 | Flatwork | IR3 | #3 ironer | 2016 |
| FF-03 | Folder-crossfolder, line 3 | Flatwork | IR3 | #3 folder | 2016 |
| SP-01 | Small-piece folder | Small piece | SP | F-1 | 2012 |
| SP-02 | Small-piece folder | Small piece | SP | F-2 | 2012 |
| SP-03 | Small-piece folder | Small piece | SP | F-3 | 2017 |
| SP-04 | Small-piece folder | Small piece | SP | F-4 | 2017 |
| SL-01 | Soil sort belt conveyor | Soil side | SUP | C-1 | 2008 |
| ML-01 | Monorail and sling system | Soil side | SUP | C-2 | 2008 |
| CW-01 | Cart washer | Soil side | SUP | W-30 | 2010 |
| LC-01 | Lint collector, dryer exhaust | Roof/mech room | SUP | LC | 2014 |
| AC-01 | Air compressor, rotary screw, lead | Mech room | SUP | Comp 1 | 2018 |
| AC-02 | Air compressor, rotary screw, standby | Mech room | SUP | Comp 2 | 2009 |
| BR-01 | Steam boiler 1 | Boiler room | SUP | Boiler 1 | 2001 |
| BR-02 | Steam boiler 2 | Boiler room | SUP | Boiler 2 | 2001 |

## Production\_Counts\_Wk11.csv

[Open the file](inputs/Production_Counts_Wk11.csv) · CSV table, 4 KB

| Date | Shift | Machine | Count | Unit | Soil Lb |
|---|---|---|---|---|---|
| 03/09/2026 | 1 | TW-01 | 158 | batch | 23700 |
| 03/09/2026 | 1 | TW-02 | 173 | batch | 19030 |
| 03/09/2026 | 1 | WX-01 | 7 | load | 3150 |
| 03/09/2026 | 1 | WX-02 | 7 | load | 3150 |
| 03/09/2026 | 1 | IR-01 | 6912 | pc |   |
| 03/09/2026 | 1 | IR-02 | 6142 | pc |   |
| 03/09/2026 | 1 | IR-03 | 7709 | pc |   |
| 03/09/2026 | 1 | SP-01 | 8499 | pc |   |
| 03/09/2026 | 1 | SP-02 | 8561 | pc |   |
| 03/09/2026 | 1 | SP-03 | 9931 | pc |   |
| 03/09/2026 | 1 | SP-04 | 9428 | pc |   |
| 03/09/2026 | 2 | TW-01 | 181 | batch | 27150 |
| 03/09/2026 | 2 | TW-02 | 134 | batch | 14740 |
| 03/09/2026 | 2 | WX-01 | 7 | load | 3150 |
| 03/09/2026 | 2 | WX-02 | 7 | load | 3150 |
| 03/09/2026 | 2 | IR-01 | 6679 | pc |   |
| 03/09/2026 | 2 | IR-02 | 6460 | pc |   |
| 03/09/2026 | 2 | IR-03 | 7536 | pc |   |
| 03/09/2026 | 2 | SP-01 | 8720 | pc |   |
| 03/09/2026 | 2 | SP-02 | 8629 | pc |   |
| 03/09/2026 | 2 | SP-03 | 8959 | pc |   |
| 03/09/2026 | 2 | SP-04 | 9550 | pc |   |
| 03/10/2026 | 1 | TW-01 | 194 | batch | 29100 |
| 03/10/2026 | 1 | TW-02 | 128 | batch | 14080 |
| 03/10/2026 | 1 | WX-01 | 7 | load | 3150 |
| 03/10/2026 | 1 | WX-02 | 7 | load | 3150 |
| 03/10/2026 | 1 | IR-01 | 6560 | pc |   |
| 03/10/2026 | 1 | IR-02 | 6760 | pc |   |
| 03/10/2026 | 1 | IR-03 | 7436 | pc |   |
| 03/10/2026 | 1 | SP-01 | 8581 | pc |   |
| 03/10/2026 | 1 | SP-02 | 8556 | pc |   |
| 03/10/2026 | 1 | SP-03 | 9711 | pc |   |
| 03/10/2026 | 1 | SP-04 | 9740 | pc |   |
| 03/10/2026 | 2 | TW-01 | 195 | batch | 29250 |
| 03/10/2026 | 2 | TW-02 | 169 | batch | 18590 |
| 03/10/2026 | 2 | WX-01 | 7 | load | 3150 |
| 03/10/2026 | 2 | WX-02 | 7 | load | 3150 |
| 03/10/2026 | 2 | IR-01 | 6686 | pc |   |
| 03/10/2026 | 2 | IR-02 | 6449 | pc |   |
| 03/10/2026 | 2 | IR-03 | 5741 | pc |   |
| 03/10/2026 | 2 | SP-01 | 8444 | pc |   |
| 03/10/2026 | 2 | SP-02 | 8025 | pc |   |
| 03/10/2026 | 2 | SP-03 | 9120 | pc |   |
| 03/10/2026 | 2 | SP-04 | 9675 | pc |   |
| 03/11/2026 | 1 | TW-01 | 195 | batch | 29250 |
| 03/11/2026 | 1 | TW-02 | 174 | batch | 19140 |
| 03/11/2026 | 1 | WX-01 | 8 | load | 3600 |
| 03/11/2026 | 1 | WX-02 | 7 | load | 3150 |
| 03/11/2026 | 1 | IR-01 | 5248 | pc |   |
| 03/11/2026 | 1 | IR-02 | 6902 | pc |   |
| 03/11/2026 | 1 | IR-03 | 7222 | pc |   |
| 03/11/2026 | 1 | SP-01 | 8748 | pc |   |
| 03/11/2026 | 1 | SP-02 | 8350 | pc |   |
| 03/11/2026 | 1 | SP-03 | 10020 | pc |   |
| 03/11/2026 | 1 | SP-04 | 9511 | pc |   |
| 03/11/2026 | 2 | TW-01 | 174 | batch | 26100 |
| 03/11/2026 | 2 | TW-02 | 179 | batch | 19690 |
| 03/11/2026 | 2 | WX-01 | 7 | load | 3150 |
| 03/11/2026 | 2 | WX-02 | 3 | load | 1350 |

… (62 more rows in the original file)

## Shift\_Sheets\_Wk11.pdf

[Open the file](inputs/Shift_Sheets_Wk11.pdf) · PDF, 56 KB

```
--- page 1 of 13 ---
Form MS-4
Week 11, page 1
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Monday 3/9/2026
Shift
1st
Mechanic
George Reynolds
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
5:40
6:25
#2 ironer
Guide tapes broke at the lacing on roll 1 exit, 3 gone and wrapped
up. Cut the mess out. Put on 6 new, the other 3 were about to go.
.75
8:10
9:20
Dryer 4
No flame. Electrode burned back to nothing. New one in, gap 1/8.
Lit off 3 times good.
1.25
10:35
11:50
P-21
Cylinder hose let go at the crimp. Oil all over the floor, mopped and
dried before restart. New hose, 5 gal oil in, bled it, 4 cycles up to
pressure no leaks.
1.5
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-211
Boiler 1
LWCO tripped OK, blew down
.25
PM-212
Boiler 2
LWCO tripped OK, blew down. Check valve still chattering
.25
PM-203
Comp 1
52,384
Oil OK, 187 deg, 108 psi
.25
PM-204
Comp 2
64,469
Oil OK. Cooler getting linty
.25
For the next shift
P-21 hose is done, keep an eye on the oil level.

--- page 2 of 13 ---
Form MS-4
Week 11, page 2
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Monday 3/9/2026
Shift
2nd
Mechanic
Cheyenne Roberts
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
2:05 PM
2:35 PM
SP-03
No air on the first fold. Solenoid valve stuck, would not shift with 24
V on it. New valve, folds fine.
.5
7:50 PM
still down
10:00 PM
TW-02
Drum stops mid transfer and the drive faults on overcurrent. Reset
it twice, tripped again both times. Dropped the belts and turned
the motor by hand: drive-end bearing is gone, grinds and has play.
Pulled the motor, it is on the bench with the old bearings off.
Storeroom shuts at 8 so no 6310s till morning. Disconnect is locked
and tagged.
2.25
PMs done
None this shift
For the next shift
TW-02: motor needs 2 bearings and then back in. Belts are cracked, I would change the set while they are off. My lock
comes off when George puts his on.

--- page 3 of 13 ---
Form MS-4
Week 11, page 3
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Tuesday 3/10/2026
Shift
1st
Mechanic
George Reynolds
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
from last
night
7:15
W-22
Finished Cheyenne's motor. New bearings both ends, motor back
in, 4 new belts, sheaves lined up with a straightedge. Pulls 24 amps
loaded, plate is 35. Running 7:15.
2.25
9:30
9:50
#1 feeder
Dropping corners left side. Clamp pads worn smooth, changed 2.
.5
10:30
#2 ironer
Olga thought the roll 3 gearbox was noisy. Stood with it 10 min,
sounds normal. Same drip as before, pan is fine. Did nothing.
11:20
12:10
Dryer 7
Squealing and thumping. One drum support wheel has a flat on it.
Changed it, drum sits level.
1
PMs done
None this shift
For the next shift
Nothing open.

--- page 4 of 13 ---
Form MS-4
Week 11, page 4
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Tuesday 3/10/2026
Shift
2nd
Mechanic
Cheyenne Roberts
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
3:10 PM
4:45 PM
IR-03
Steam blowing at the roll 2 rotary joint. Shut steam off and let it
cool down. Carbon seal worn to the holder. Put in a seal kit,
warmed up slow, no leak at full pressure.
1.75
6:20 PM
6:40 PM
FF-03
Folder not seeing sheets. Eye was dirty and knocked out of line.
Cleaned it, lined it up.
.25
7:15 PM
9:00 PM
SC-01
Shuttle stopped dead between dryers 5 and 6. Drive chain came
apart at the connecting link. New link and took up the slack. Chain
is stretched about 3% and the take-up is at the end, so this is a
patch. Needs a whole new chain, about 20 ft of RC60.
1.75
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-141
WX-01
47,467
Between loads, 5:15 PM. 20 strokes each bearing. Belts and gasket OK
.5
For the next shift
SC-01 will run but it needs the chain. Asked Jacob to get it in by Friday for Sunday.

--- page 5 of 13 ---
Form MS-4
Week 11, page 5
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Wednesday 3/11/2026
Shift
1st
Mechanic
George Reynolds
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
6:00
6:35
C-2
Sling stuck at switch 2. Trolley bearing seized. Swapped the trolley.
.5
7:50
8:30
Dryer 2
Tripping on high limit. Lint screen and the duct behind it packed
solid. Cleaned it all out, reset, runs 2 loads fine.
.75
10:15
12:30
#1 ironer
Roll 2 scorching sheets. Pad worn through to the springs at the
middle. New pad and cover. Chris Lawrence helped, 2 hrs for him,
2.25 me.
4.25
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-221
LC
Shaker OK. 2 socks torn, changed them
.5
For the next shift
Cover on #1 will want a snug up once it beds in.

--- page 6 of 13 ---
Form MS-4
Week 11, page 6
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Wednesday 3/11/2026
Shift
2nd
Mechanic
Cheyenne Roberts
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
2:40 PM
3:05 PM
TW-01
Low level alarm on compartment 9 but the water was there. Level
tube plugged with lint. Blew it out, reads right.
.5
4:30 PM
still down
10:00 PM
WX-02
Door shuts but will not prove locked. Interlock switch is broken
inside. None on the shelf. Not jumping out a door switch, so it is
locked out until we have one. Jacob has it coming tomorrow.
1
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-182
SP-02
39,651
Left over from last week. Cleaned, belts OK, 2 strokes each bearing
.5
For the next shift
WX-02 stays locked out. Loads are going to WX-01.

--- page 7 of 13 ---
Form MS-4
Week 11, page 7
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Thursday 3/12/2026
Shift
1st
Mechanic
George Reynolds
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
5:20
5:45
C-1
Belt stalled, scrub pants wound around the tail pulley. Locked out
and cut them out. Tracks fine.
.5
9:05
9:50
P-22
Slow to make pressure. Return filter plugged, indicator in the red.
Changed the element, back to normal.
.75
11:10
11:25
F-1
Folds uneven. Belt slipping, took it up. Belt itself is good.
.25
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-191
C-2
Oiled the chain all the way round. Switches and stops OK
.75
For the next shift
W-12 switch did not come on the morning truck.

--- page 8 of 13 ---
Form MS-4
Week 11, page 8
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Thursday 3/12/2026
Shift
2nd
Mechanic
Cheyenne Roberts
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
from Wed
2:20 PM
WX-02
Switch came in at 1:45. Put it in, checked it will not start with the
door open and will not open with the drum turning. Back in service.
.75
5:30 PM
kept running
IR-02
Chest 2 is cold, sheets coming off damp. Trap failed shut. Operators
slowed to 24 ft/min from 32 and ran that way to the end of shift.
Changed the trap after shutdown, 9:35 to 10:30. Chest comes up
even now.
1.25
7:00 PM
8:10 PM
DR-06
Drum stopped, both drive belts broken. Put on 2 new. Took 3 from
the storeroom, one goes back.
1.25
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-156
DR-06
41,193
Not due yet but I had just been in it. 9:00 PM after its last load. Cleaned
burner and ducts, wheels OK, 5 strokes each blower bearing
.5
For the next shift
Spare B85 belt is on the bench for Jacob.

--- page 9 of 13 ---
Form MS-4
Week 11, page 9
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Friday 3/13/2026
Shift
1st
Mechanic
George Reynolds
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
6:15
8:05
Comp 2
Tripped on high temp. Comp 1 carried the plant, never lost air.
Cooler packed with lint. Blew it out and washed it, let it dry,
running 188 deg.
1.5
8:40
9:30
#2 folder
Crossfold blade slow and not finishing. Cylinder blowing by. New
cylinder.
1
10:45
kept running
#3 ironer
Roll 1 bearing, drive side, rumbling and 40 deg hotter than the rest.
Greased it and it came down some but still rough. Wants a new
bearing before it quits. Jacob says one can be here Thu 3/19. Do it
Sunday 3/22.
.5
12:00
1:00
W-30
Seal came in for the spray pump. Changed it, no drip.
1
PMs done
None this shift
For the next shift
#3 ironer roll 1 bearing: feel it every shift.

--- page 10 of 13 ---
Form MS-4
Week 11, page 10
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Friday 3/13/2026
Shift
2nd
Mechanic
Cheyenne Roberts
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
3:25 PM
4:05 PM
DR-04
No flame again, second time this week. Electrode George put in is
fine. The ignition lead was cracked and arcing to the frame. New
lead, 5 good starts.
.75
5:50 PM
6:35 PM
WX-01
Would not fill, water going straight down the drain. Drain valve
diaphragm torn. New diaphragm kit.
1
8:40 PM
kept running
TW-01
Leak at the compartment 6 seal, about a gallon a minute to the
trench. Level holds so it stayed on. Nothing done to it. Needs a seal,
Jacob ordered it, due 3/20. Sunday 3/22 job.
.25
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-171
FF-01
50,145
2 strokes each bearing. Belts and blades OK
.5
For the next shift
Chain, gearbox seal and compressor parts are on the cart for Sunday.

--- page 11 of 13 ---
Form MS-4
Week 11, page 11
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Saturday 3/14/2026
Shift
1st
Mechanic
Dennis Edwards
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
7:20
7:50
TW-02
Load chute blocked by a blanket. Cleared it and restarted.
.5
9:00
9:25
SP-04
Infeed belt open at the lacing. Relaced with bench stock. Belt is
good.
.5
11:40
12:00
IR-01
Creases from roll 2. New cover had bedded in and gone slack.
Pulled it tight, test sheets flat.
.5
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-161
IR-01
71,715
8 strokes each bearing, all warm
.25
PM-162
IR-02
71,064
8 strokes each bearing
.25
PM-163
IR-03
33,490
8 strokes each bearing. Roll 1 drive side still rough
.25
PM-101
TW-01
38,468
10 strokes each point. Rollers OK
.5
PM-122
PX-01
37,198
8 strokes each point. Monday's new hose dry
.5
For the next shift
Sunday list is on the board.

--- page 12 of 13 ---
Form MS-4
Week 11, page 12
Maintenance Shift Sheet
Pequonnock Healthcare Linen Services, Bridgeport plant
Date
Sunday 3/15/2026
Shift
PM crew
Mechanic
Dennis Edwards, Cheyenne Roberts (7:00 to
9:00)
Repairs and calls
Down
Up
Machine
What it was and what I did
Hours
7:15 to 8:45
SC-01
New drive chain on, 20 ft. Sprockets are good. Take-up is back near
the start. Both of us, 1.5 each.
3
9:00 to
11:30
IR-02
Roll 3 gearbox input seal. Coupling off, new seal in, shaft is clean. 2
qt gear oil. Ran 20 min, dry. Pan is gone.
2.5
PMs done
PM no.
Machine
Meter
Notes
Hours
PM-202
AC-02
64,534
Oil, oil filter and separator changed, 5 gal. No leaks
1.5
PM-131
SC-01
Oiled the new chain and the lift chains. Wheels OK
.25
PM-153
DR-03
88,338
Cleaned burner and ducts, 5 strokes each blower bearing. Wheels OK.
Drive belts are cracked all the way round, they run but need changing.
Belts are on the shelf, do it Sunday 3/22
1
PM-165
IR-02
71,064
Chains oiled, levels OK, ducts cleaned
1
Left over
Did not get to PM-158 (DR-08) or PM-183 (SP-03). First thing next Sunday, 3/22.

--- page 13 of 13 ---
Form MS-4
Week 11, page 13
Sunday Hour Meter Readings
Pequonnock Healthcare Linen Services, Bridgeport plant
Read Sunday 3/15/2026, 4:00 PM, after the PMs. Dennis Edwards
Machine
Reading
Machine
Reading
TW-01
38,468
DR-08
40,735
TW-02
62,125
IR-01
71,715
PX-01
37,198
FF-01
50,153
PX-02
58,663
IR-02
71,064
WX-01
47,512
FF-02
49,024
WX-02
46,273
IR-03
33,490
DR-01
88,639
FF-03
33,164
DR-02
88,147
SP-01
40,355
DR-03
88,338
SP-02
39,685
DR-04
86,969
SP-03
27,271
DR-05
41,463
SP-04
26,712
DR-06
41,214
AC-01
52,492
DR-07
41,696
AC-02
64,536
```

## Storeroom\_Issues\_Wk11.csv

[Open the file](inputs/Storeroom_Issues_Wk11.csv) · CSV table, 4 KB

| Issue No | Date | Time | Part No | Description | Qty | UOM | Unit Cost | Ext Cost | Issued To | Charge To | Type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 60419 | 03/09/2026 | 05:06 | GLV-NIT-L | GLOVES NITRILE L BOX | 1 | BX | 13.20 | 13.20 | G REYNOLDS | SHOP | ISSUE |
| 60420 | 03/09/2026 | 05:52 | GT-150 | GUIDE TAPE IRONER 1.5IN LACED | 6 | EA | 6.85 | 41.10 | G REYNOLDS | IR-02 | ISSUE |
| 60421 | 03/09/2026 | 08:22 | DR-4417 | ELECTRODE IGNITION DRYER | 1 | EA | 48.20 | 48.20 | G REYNOLDS | DR-04 | ISSUE |
| 60422 | 03/09/2026 | 10:52 | HH-2212 | HYD HOSE ASSY 3/4 X 36 | 1 | EA | 118.75 | 118.75 | G REYNOLDS | PX-01 | ISSUE |
| 60422 | 03/09/2026 | 10:52 | OIL-AW46 | HYD OIL ISO 46 | 5 | GAL | 14.60 | 73.00 | G REYNOLDS | PX-01 | ISSUE |
| 60423 | 03/09/2026 | 10:58 | ABS-PAD | ABSORBENT PADS OIL 100CT | 1 | BX | 46.00 | 46.00 | G REYNOLDS | SHOP | ISSUE |
| 60424 | 03/09/2026 | 14:16 | SV-024 | SOLENOID VALVE 24VDC 1/4 | 1 | EA | 62.30 | 62.30 | C ROBERTS | SP-03 | ISSUE |
| 60425 | 03/10/2026 | 05:08 | BRG-6310 | BEARING 6310-2RS | 2 | EA | 38.90 | 77.80 | G REYNOLDS | TW-02 | ISSUE |
| 60425 | 03/10/2026 | 05:08 | VB-5VX1000 | V-BELT 5VX1000 | 4 | EA | 41.15 | 164.60 | G REYNOLDS | TW-02 | ISSUE |
| 60426 | 03/10/2026 | 09:45 | CP-20 | CLAMP PAD SPREADER | 2 | EA | 9.75 | 19.50 | G REYNOLDS | SF-01 | ISSUE |
| 60427 | 03/10/2026 | 11:33 | DW-0810 | DRUM SUPPORT WHEEL DRYER | 1 | EA | 164.00 | 164.00 | G REYNOLDS | DR-07 | ISSUE |
| 60428 | 03/10/2026 | 13:48 | GRS-EP2 | GREASE EP-2 14OZ CARTRIDGE | 2 | EA | 5.40 | 10.80 | C ROBERTS | SHOP | ISSUE |
| 60429 | 03/10/2026 | 15:26 | RJ-200K | ROTARY JOINT SEAL KIT 2IN | 1 | EA | 137.50 | 137.50 | C ROBERTS | IR-03 | ISSUE |
| 60430 | 03/10/2026 | 19:25 | CL-60 | CONNECTING LINK RC60 | 1 | EA | 2.35 | 2.35 | C ROBERTS | SC-01 | ISSUE |
| 60431 | 03/11/2026 | 05:04 | RAG-25 | WIPING RAGS 25LB | 1 | BX | 31.50 | 31.50 | G REYNOLDS | SHOP | ISSUE |
| 60432 | 03/11/2026 | 06:13 | TR-118 | MONORAIL TROLLEY | 1 | EA | 33.60 | 33.60 | G REYNOLDS | ML-01 | ISSUE |
| 60433 | 03/11/2026 | 10:31 | PD-32120 | IRONER PAD 32 X 120 | 1 | EA | 286.00 | 286.00 | G REYNOLDS | IR-01 | ISSUE |
| 60433 | 03/11/2026 | 10:31 | CV-32120 | IRONER COVER 32 X 120 | 1 | EA | 174.50 | 174.50 | G REYNOLDS | IR-01 | ISSUE |
| 60434 | 03/11/2026 | 13:04 | FS-608 | LINT FILTER SOCK | 2 | EA | 19.80 | 39.60 | G REYNOLDS | LC-01 | ISSUE |
| 60435 | 03/12/2026 | 09:17 | HF-330 | HYD RETURN FILTER ELEMENT | 1 | EA | 72.15 | 72.15 | G REYNOLDS | PX-02 | ISSUE |
| 60436 | 03/12/2026 | 12:22 | CHN-OIL | CHAIN OIL SPRAY 12OZ | 3 | EA | 9.10 | 27.30 | G REYNOLDS | SHOP | ISSUE |
| 60437 | 03/12/2026 | 13:50 | DS-441 | DOOR INTERLOCK SWITCH | 1 | EA | 96.40 | 96.40 | C ROBERTS | WX-02 | ISSUE |
| 60438 | 03/12/2026 | 16:40 | PEN-OIL | PENETRATING OIL 11OZ | 2 | EA | 7.85 | 15.70 | C ROBERTS | SHOP | ISSUE |
| 60439 | 03/12/2026 | 18:05 | ST-075 | STEAM TRAP F&amp;T 3/4 | 1 | EA | 189.00 | 189.00 | C ROBERTS | IR-02 | ISSUE |
| 60440 | 03/12/2026 | 19:09 | VB-B85 | V-BELT B85 | 3 | EA | 16.90 | 50.70 | C ROBERTS | DR-06 | ISSUE |
| 60441 | 03/13/2026 | 05:21 | VB-B85 | V-BELT B85 | -1 | EA | 16.90 | -16.90 | G REYNOLDS | DR-06 | RETURN |
| 60442 | 03/13/2026 | 08:56 | CYL-4010 | AIR CYL 40 X 100 | 1 | EA | 88.25 | 88.25 | G REYNOLDS | FF-02 | ISSUE |
| 60443 | 03/13/2026 | 12:09 | PS-114 | PUMP SEAL 1-1/4 | 1 | EA | 46.80 | 46.80 | G REYNOLDS | CW-01 | ISSUE |
| 60444 | 03/13/2026 | 14:20 | RC60-10 | ROLLER CHAIN 60 10FT BOX | 2 | BX | 57.80 | 115.60 | D EDWARDS | SC-01 | ISSUE |
| 60445 | 03/13/2026 | 14:22 | CR-225 | OIL SEAL GEARBOX INPUT | 1 | EA | 21.35 | 21.35 | D EDWARDS | IR-02 | ISSUE |
| 60445 | 03/13/2026 | 14:22 | OIL-GL220 | GEAR OIL ISO 220 | 2 | QT | 7.90 | 15.80 | D EDWARDS | IR-02 | ISSUE |
| 60446 | 03/13/2026 | 14:26 | OIL-RS46 | COMPRESSOR OIL ISO 46 | 5 | GAL | 36.50 | 182.50 | D EDWARDS | AC-02 | ISSUE |
| 60446 | 03/13/2026 | 14:26 | FLT-OC12 | OIL FILTER COMPRESSOR | 1 | EA | 38.25 | 38.25 | D EDWARDS | AC-02 | ISSUE |
| 60446 | 03/13/2026 | 14:26 | FLT-SEP12 | SEPARATOR ELEMENT COMPRESSOR | 1 | EA | 142.00 | 142.00 | D EDWARDS | AC-02 | ISSUE |
| 60447 | 03/13/2026 | 14:30 | GRS-HT | GREASE IRONER HT 14OZ CARTRIDGE | 1 | EA | 18.75 | 18.75 | D EDWARDS | SHOP | ISSUE |
| 60447 | 03/13/2026 | 14:30 | GRS-EP2 | GREASE EP-2 14OZ CARTRIDGE | 2 | EA | 5.40 | 10.80 | D EDWARDS | SHOP | ISSUE |
| 60448 | 03/13/2026 | 15:36 | IW-36 | IGNITION LEAD 36IN | 1 | EA | 27.40 | 27.40 | C ROBERTS | DR-04 | ISSUE |
| 60449 | 03/13/2026 | 18:04 | DV-3K | DRAIN VALVE DIAPHRAGM KIT 3IN | 1 | EA | 54.60 | 54.60 | C ROBERTS | WX-01 | ISSUE |
