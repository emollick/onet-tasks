# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Equipment\_Record\_2026-Q1.xlsx

[Open the file](output/Equipment_Record_2026-Q1.xlsx) · Excel workbook, 129 KB

**Sheet: Start here**

| Quarterly equipment record, 1 January to 31 March 2026 |   |   |
|---|---|---|
| Dry Creek Preclinical Histology, LLC, Fresno, California. Compiled under EQ-004 Rev 7, section 10.2. For issue 15 April 2026. |   |   |
| What the quarter shows |   |   |
| •  Three items need action before study use: TP-01 (station 3 fills more slowly each week), FH-01 (weak airflow), BL-01 (calibration lapsed). |   |   |
| •  OV-01 is sound. The fault was in the reference thermometer TH-01, which read low from about 29 January to 13 March. |   |   |
| •  A power loss on 14 and 15 February warmed FZ-01 and left RF-01 frozen for two days. Frozen reagents then lowered the scores of three IHC batches (134 slides). |   |   |
| •  34 of 484 scheduled checks, care tasks and services have no record. Nothing has been filled in afterwards. |   |   |
| How to trace an entry |   |   |
| 1.  Find the item on "Summary", then its block on "Item record". |   |   |
| 2.  Filter "Entries" by item. Each line gives the source file and the cell, row or line it came from. |   |   |
| 3.  Open the file named in the table below. Line numbers count the first line of a .csv file as 1. |   |   |
| 4.  The "Finding" column leads to the sheet "Findings". |   |   |
| Sheets |   |   |
| Sheet | Content | Note |
| Summary | Condition, service dates and gaps, one line per item |   |
| Item record | Scheduled work, results, repairs and events for each item | Main record |
| Entries | Every single entry with its source | Filter by item, date or result |
| Findings | 21 findings with evidence, action, person and date |   |
| TH-01 evaluation | Corrected readings, 29 January to 13 March | Required by EQ-004, 7.3 |
| Logger review | Monthly results, excursions and charts | Local time; UTC also shown |
| TP-01 runs | 44 runs, fill times, reagent counts, H&amp;E grades |   |
| Study material | Effect on each study, IHC batch and stored item |   |
| Service calendar | 13 April to 29 May 2026 | Plan |
| Logger event data | Logger readings for 14 to 17 February | Supports the charts |
| Sources |   |   |
| Name used here | File | What it is |
| EQ-004 Rev 7 | EQ-004\_Equipment\_Care\_and\_Service\_Rev7.docx | Procedure: schedule, limits, rules |
| Register EQ-R-01 | Equipment\_Register\_EQ-R-01.xlsx | Register, updated 7 April 2026 |
| EQ-F-11 Check Log | EQ-F-11\_Check\_Log\_2026Q1.xlsx | Checks, care and bench notes. A transcription; the original bench sheets were not in the folder |
| TP-01 Run Export | TP-01\_Run\_Export\_2026Q1.csv | Processor runs and reagent changes, local time |
| DL-01 Logger Export | DL-01\_Logger\_Export\_2026Q1.csv | Temperatures every 15 minutes, UTC |
| TH-01 Certificate VSL-25-0871 | TH-01\_Certificate\_VSL-25-0871.pdf | Calibration, 17 March 2025 |
| TH-01 Certificate VSL-26-0912 | TH-01\_Certificate\_VSL-26-0912.pdf | Calibration, 23 March 2026 |
| TH-02 Certificate VSL-25-3316 | TH-02\_Certificate\_VSL-25-3316.pdf | Calibration, 3 November 2025 |
| FH-01 Hood Survey IAC-26-0447 | FH-01\_Hood\_Survey\_IAC-26-0447.pdf | Survey, 11 February 2026 |
| TP-01 Service Report BIS-2611 | TP-01\_Service\_Report\_BIS-2611.pdf | Repair, 26 February 2026 |
| Study Register and QC | Study\_Register\_and\_QC.xlsx | Studies, H&amp;E and IHC quality control, cold storage, booked work |
| Bowman email | Bowman\_Service\_Dates\_2026-04-08.eml | Visit dates and conditions |
| Conventions |   |   |
| •  "Result as recorded" follows the source and is never altered; "(reading only)" means the form has no result column. "Reassessed value" and "Result on review" are added by this record. |   |   |
| •  NOT RECORDED means no entry was found. It does not prove that the work was not done. |   |   |
| •  Working days: 61 (Monday to Friday, closed 1 January, 19 January and 16 February). Weeks: 13, beginning 5 January to 30 March. Monthly tasks: 3. |   |   |
| •  A monthly check or care task with no date is listed on the last day of its month. |   |   |
| •  CM: C. Miller. HS: H. Sanchez. MP: M. Pruitt. The monthly form gives no initials for the readings. |   |   |
| •  Not in the folder: forms EQ-F-14 and EQ-F-15, deviations, the DL-01 certificate, original bench sheets, and any check, logger or processor data after 31 March. |   |   |
| Sign-off |   |   |
| Role | Name and signature | Date |
| Compiled by, Senior Histotechnologist |   |   |
| Reviewed by, Quality Assurance |   |   |
| Accepted by, Laboratory Director |   |   |

**Sheet: Summary**

| Summary: condition of each item |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Assessment at 10 April 2026, from records to 31 March and the register of 7 April. Processor runs and checks made after 31 March were not in the folder. |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Condition | Reason | Checks and care needed | Not recorded | Last service or calibration | Due | Window opens (-30 d) | Window closes (+30 d) | Planned | Findings |
| TP-01 | Enclosed vacuum tissue processor, 13 stations | RESTRICT | No study tissue until station 3 fills in 80 s or less and a control run passes. | 108 | 16 | 2025-04-08 | 2026-04-08 | 2026-03-09 | 2026-05-08 | 20 May (deviation) | F-02, 05, 06, 07, 14, 19 |
| EC-01 | Embedding center, hot and cold plates | FIT | In limits. | 26 | 1 | – | – | – | – | – | F-16 |
| WB-01 | Flotation bath | FIT | In limits. | 13 | 0 | – | – | – | – | – | – |
| WB-02 | Flotation bath, dial control | FIT | In limits at dial 5 since 16 March. | 13 | 0 | – | – | – | – | – | F-03 |
| OV-01 | Slide-drying oven | RELEASE | Sound. Tagged out on false readings. | 13 | 0 | – | – | – | – | – | F-04, 08 |
| MT-01 | Rotary microtome | FIT | Service due 22 April; planned 16 April. | 13 | 0 | 2025-04-22 | 2026-04-22 | 2026-03-23 | 2026-05-22 | 16 April | – |
| MT-02 | Rotary microtome | FIT | Service due 22 April; planned 16 April. | 13 | 1 | 2025-04-22 | 2026-04-22 | 2026-03-23 | 2026-05-22 | 16 April | F-16 |
| CR-01 | Cryostat | FIT | In limits. Service past its due date, inside the window to 3 May. | 77 | 3 | 2025-04-03 | 2026-04-03 | 2026-03-04 | 2026-05-03 | 5 May (deviation) | F-08, 13, 16, 17 |
| ST-01 | Linear slide stainer with oven station | FIT | Service due 6 May; planned 16 April. | 74 | 2 | 2025-05-06 | 2026-05-06 | 2026-04-06 | 2026-06-05 | 16 April | F-16 |
| FH-01 | Fume hood, 48 in sash, constant volume | RESTRICT | Airflow below California minimum. Sash at 15 in or lower, once confirmed by a reading. | 1 | 0 | 2026-02-11 | 2027-02-11 | 2027-01-12 | 2027-03-13 | Repair, resurvey by 30 April | F-15 |
| FZ-01 | Ultra-low freezer, -80 °C | FIT | In limits since 15 February. | 61 | 3 | 2025-09-16 | 2026-09-16 | 2026-08-17 | 2026-10-16 | – | F-08, 16 |
| RF-01 | Reagent refrigerator, 2 to 8 °C | FIT | In limits since 17 February. Five frozen lots to be taken out. | 61 | 4 | – | – | – | – | – | F-09, 10, 16 |
| BL-01 | Analytical balance, 120 g | TAG OUT | Calibration window closed 2 April. | 4 | 1 | 2025-03-03 | 2026-03-03 | 2026-02-01 | 2026-04-02 | Visit needed by 24 April | F-12 |
| TH-01 | Reference thermometer, handheld with probe | FIT | Adjusted 23 March; in use since 30 March. | 4 | 0 | 2026-03-23 | 2027-03-23 | 2027-02-21 | 2027-04-22 | – | F-01 |
| TH-02 | Standby reference thermometer | FIT, COLD ONLY | Certified -30 to 25 °C only. | 0 | 0 | 2025-11-03 | 2026-11-03 | 2026-10-04 | 2026-12-03 | – | F-18 |
| DL-01 | Temperature logger, 4 channel, battery backed | FIT | In calibration to 12 August 2026. | 3 | 3 | 2025-08-12 | 2026-08-12 | 2026-07-13 | 2026-09-11 | – | F-11, 20 |
| Total |   |   |   | 484 | 34 |   |   |   |   |   |   |
| FIT: use normally.  RELEASE: remove the tag.  RESTRICT: use only as stated.  TAG OUT: do not use for study work.  Due dates are from the register; windows follow EQ-004, 3.4. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Item record**

| Record by item |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One block for each item on register EQ-R-01. Counts are live and come from the sheet "Entries", where each single entry and its place in the source can be found. |   |   |   |   |   |   |   |   |   |
| Item | Kind | Scheduled task, or date and event | Frequency | Needed | Recorded | Not recorded | Readings, results and what was done | Source | Finding |
| TP-01   Enclosed vacuum tissue processor, 13 stations.  Halvorsen VP-13, serial VP13-06622.  Processing.  In service since 14 May 2018.  Provider: L. Bowman, Bowman Instrument Service.  (Register EQ-R-01, row 5) |   |   |   |   |   |   |   |   |   |
| TP-01 | Check | Reagent levels | Daily | 61 | 57 | 4 | All recorded entries OK. | EQ-F-11 Check Log: Daily, column E | F-16 |
| TP-01 | Check | Temperature with reference thermometer | Weekly | 13 | 13 | 0 | Wax recorded 58.7 to 59.1 °C after adjustment. Six PASSes from 2 Feb to 9 Mar were truly about 61.4 to 61.6 °C. FAIL on 2 Feb was false; FAIL on 16 Mar (61.6) was true. In limits since 16 Mar (59.1). | EQ-F-11 Check Log: Weekly temperatures; "TH-01 evaluation" | F-01, F-02, F-18 |
| TP-01 | Care | Wipe down retort and lid gasket | Weekly | 13 | 13 | 0 | Done every week. | EQ-F-11 Check Log: Weekly tasks Rev 4, Rev 5 |   |
| TP-01 | Care | Warm-water flush, stations 1 to 4 | Weekly | 13 | 1 | 12 | Done 9 January only. | EQ-F-11 Check Log: Weekly tasks Rev 4!F5; Rev 5 has no column | F-05 |
| TP-01 | Check | Highest station fill time | Monthly | 3 | 3 | 0 | 79, 85 and 101 s (limit 120). Rising; station 3. | EQ-F-11 Check Log: Monthly, column G; "TP-01 runs" | F-05 |
| TP-01 | Care | Reagents changed and rotated | 8 runs, max 10 | 5 | 5 | 0 | Changed 5 and 21 Jan, 5 Feb, 4 and 17 Mar, after 8, 9, 13 and 8 runs. | TP-01 Run Export lines 2, 11, 21, 35, 44 | F-07 |
| TP-01 | Event | 12 Jan 2026. Check-log form changed |   |   |   |   | EQ-F-11 Rev 5 in use from today. Layout tightened so the weekly page prints on one sheet. | E-0013. EQ-F-11 Check Log: Notes!B5 | F-05 |
| TP-01 | Event | 2 Feb 2026. Wax set point changed |   |   |   |   | TP-01 wax set point changed, see weekly sheet. | E-0039. EQ-F-11 Check Log: Notes!B8 | F-02 |
| TP-01 | Event | 24 Feb 2026. Station 3 filling slowly |   |   |   |   | TP-01 station 3 filling noticeably slower than in January. Seen while loading tonight's run. Told L. Bowman, coming Thursday. | E-0067. EQ-F-11 Check Log: Notes!B12 | F-05, F-06 |
| TP-01 | Event | 26 Feb 2026. Engineer on site; returned to use same day |   |   |   |   | L. Bowman on site for TP-01. See his report. Back in use for tonight. | E-0070. EQ-F-11 Check Log: Notes!B13 | F-06 |
| TP-01 | Repair | 26 Feb 2026. Pump diaphragm and charcoal filter replaced |   |   |   |   | 10:10 to 13:25. Leak test held 10 min. Cold fill timed from stations 5 and 7 only (54 and 53 s); station 3 was not timed. \$889.25. Reading: 41 before; 33 after s to vacuum. | E-0071. TP-01 Service Report BIS-2611: page 1 | F-06 |
| TP-01 | Check | 26 Feb 2026. Control-tissue run after repair (EQ-004, 8.3) |   |   |   |   | The next run, 26-028, carried 88 DCP-2602 cassettes. No control run appears in the export. | E-0073. TP-01 Run Export: line 32 | F-06 |
| TP-01 | Service | Outside service position |   |   |   |   | Annual service: last 8 Apr 2025, due 8 Apr 2026, window to 8 May. Not due in the quarter. Planned 20 May under deviation. | Register EQ-R-01, row 5; Bowman email, 8 April | F-14 |
| TP-01 | Condition | RESTRICT |   |   |   |   | No study tissue until station 3 fills in 80 s or less and a control run passes. | Assessment at 10 April 2026 |   |
| EC-01   Embedding center, hot and cold plates.  Halvorsen EM-2, serial EM2-01190.  Embedding.  In service since 14 May 2018.  Provider: In house.  (Register EQ-R-01, row 6) |   |   |   |   |   |   |   |   |   |
| EC-01 | Check | Temperature with reference thermometer | Weekly | 13 | 13 | 0 | 59.1 to 62.1 °C as recorded; 61.7 to 62.2 °C corrected. In limits all quarter. | EQ-F-11 Check Log: Weekly temperatures | F-01, F-18 |
| EC-01 | Care | Clean wax trays | Weekly | 13 | 12 | 1 | Missing week of 23 March. | EQ-F-11 Check Log: Weekly tasks Rev 4, Rev 5 | F-16 |
| EC-01 | Service | Outside service position |   |   |   |   | No outside service required. | Register EQ-R-01, row 6 |   |
| EC-01 | Condition | FIT |   |   |   |   | In limits. | Assessment at 10 April 2026 |   |
| WB-01   Flotation bath.  Corley 1451, serial 14511-882.  Microtomy bench 1.  In service since 1 Feb 2019.  Provider: In house.  (Register EQ-R-01, row 7) |   |   |   |   |   |   |   |   |   |
| WB-01 | Check | Temperature with reference thermometer | Weekly | 13 | 13 | 0 | 43.2 to 45.4 °C as recorded; 45.1 to 45.5 °C corrected. In limits all quarter. | EQ-F-11 Check Log: Weekly temperatures | F-01, F-18 |
| WB-01 | Service | Outside service position |   |   |   |   | No outside service required. | Register EQ-R-01, row 7 |   |
| WB-01 | Condition | FIT |   |   |   |   | In limits. | Assessment at 10 April 2026 |   |
| WB-02   Flotation bath, dial control.  Corley 1451, serial 14511-907.  Microtomy bench 2.  In service since 1 Feb 2019.  Provider: In house.  (Register EQ-R-01, row 8) |   |   |   |   |   |   |   |   |   |
| WB-02 | Check | Temperature with reference thermometer | Weekly | 13 | 13 | 0 | About 47.8 °C from 9 Feb to 16 Mar (limit 47.0). 45.3 °C after the dial went back to 5. | EQ-F-11 Check Log: Weekly temperatures | F-01, F-03, F-18 |
| WB-02 | Service | Outside service position |   |   |   |   | No outside service required. | Register EQ-R-01, row 8 |   |
| WB-02 | Condition | FIT |   |   |   |   | In limits at dial 5 since 16 March. | Assessment at 10 April 2026 |   |
| OV-01   Slide-drying oven.  Penrose 30GC, serial 30-77154.  Staining.  In service since 20 Sep 2016.  Provider: In house.  (Register EQ-R-01, row 9) |   |   |   |   |   |   |   |   |   |
| OV-01 | Check | Temperature with reference thermometer | Weekly | 13 | 13 | 0 | Six FAILs, 2 Feb to 9 Mar, all false. Corrected values 59.9 to 60.3 °C. | EQ-F-11 Check Log: Weekly temperatures; DL-01 channel 4 | F-01, F-04, F-18 |
| OV-01 | Event | 9 Feb 2026. Tagged out |   |   |   |   | OV-01 tagged out. | E-0176. EQ-F-11 Check Log: Notes!B9 | F-04 |
| OV-01 | Event | 14 Feb 2026. Cooled, power loss |   |   |   |   | Below 58 °C for 7 h. Extreme 25.7 °C at 03:45. Oven was tagged out and no slides are recorded in it. | E-0178. DL-01 Logger Export: lines 4317 to 4345 | F-08 |
| OV-01 | Service | Outside service position |   |   |   |   | No outside service required. Thermostat request of \$1,850 open. | Register EQ-R-01, row 9 |   |
| OV-01 | Condition | RELEASE |   |   |   |   | Sound. Tagged out on false readings. | Assessment at 10 April 2026 |   |
| MT-01   Rotary microtome.  Ardent R4, serial R4-20331.  Microtomy bench 1.  In service since 6 Mar 2017.  Provider: L. Bowman, Bowman Instrument Service.  (Register EQ-R-01, row 10) |   |   |   |   |   |   |   |   |   |
| MT-01 | Care | Clean and oil | Weekly | 13 | 13 | 0 | Done every week. | EQ-F-11 Check Log: Weekly tasks Rev 4, Rev 5 |   |
| MT-01 | Service | Outside service position |   |   |   |   | Annual service: last 22 Apr 2025, due 22 Apr 2026. Not due in the quarter. Planned 16 April. | Register EQ-R-01, row 10; Bowman email, 8 April |   |
| MT-01 | Condition | FIT |   |   |   |   | Service due 22 April; planned 16 April. | Assessment at 10 April 2026 |   |
| MT-02   Rotary microtome.  Ardent R4, serial R4-20332.  Microtomy bench 2.  In service since 6 Mar 2017.  Provider: L. Bowman, Bowman Instrument Service.  (Register EQ-R-01, row 11) |   |   |   |   |   |   |   |   |   |
| MT-02 | Care | Clean and oil | Weekly | 13 | 12 | 1 | Missing week of 9 March. | EQ-F-11 Check Log: Weekly tasks Rev 4, Rev 5 | F-16 |
| MT-02 | Care | 15 Jan 2026. Blade holder clamp freed and oiled |   |   |   |   | MT-02 blade holder clamp stiff, freed and oiled. | E-0201. EQ-F-11 Check Log: Notes!B6 |   |
| MT-02 | Service | Outside service position |   |   |   |   | Annual service: last 22 Apr 2025, due 22 Apr 2026. Not due in the quarter. Planned 16 April. | Register EQ-R-01, row 11; Bowman email, 8 April |   |
| MT-02 | Condition | FIT |   |   |   |   | Service due 22 April; planned 16 April. | Assessment at 10 April 2026 |   |
| CR-01   Cryostat.  Ardent CS-50, serial CS50-4419.  Frozen room.  In service since 12 Oct 2020.  Provider: L. Bowman, Bowman Instrument Service.  (Register EQ-R-01, row 12) |   |   |   |   |   |   |   |   |   |
| CR-01 | Check | Display temperature | Daily | 61 | 59 | 2 | -21 to -19 °C. | EQ-F-11 Check Log: Daily, column D | F-16 |
| CR-01 | Check | Temperature with reference thermometer | Weekly | 13 | 13 | 0 | One FAIL on 23 Feb, -17.6 °C (window open); corrected -18.3 °C, and in limits by the logger. Re-read -19.3 at 10:00. | EQ-F-11 Check Log: Weekly temperatures | F-01, F-17 |
| CR-01 | Care | Defrost and decontaminate | Monthly | 3 | 2 | 1 | Done 29 Jan and 26 Mar by the log; not corroborated by the logger. February missing. | EQ-F-11 Check Log: Monthly, column F | F-16, F-17 |
| CR-01 | Event | 14 Feb 2026. Warm-up, power loss |   |   |   |   | Chamber warmer than -18 °C for 7 h. Extreme -0.6 °C at 03:45. Back in limits before opening on 17 Feb. No tissue is recorded as held in the chamber. | E-0250. DL-01 Logger Export: lines 4318 to 4346 | F-08 |
| CR-01 | Service | Outside service position |   |   |   |   | Annual service: last 3 Apr 2025, due 3 Apr 2026, window to 3 May. Not due in the quarter. Planned 5 May under deviation. | Register EQ-R-01, row 12; Bowman email, 8 April | F-13 |
| CR-01 | Condition | FIT |   |   |   |   | In limits. Service past its due date, inside the window to 3 May. | Assessment at 10 April 2026 |   |
| ST-01   Linear slide stainer with oven station.  Halvorsen LS-24, serial LS24-3308.  Staining.  In service since 14 May 2018.  Provider: L. Bowman, Bowman Instrument Service.  (Register EQ-R-01, row 13) |   |   |   |   |   |   |   |   |   |
| ST-01 | Check | H&amp;E control slide | Daily | 61 | 60 | 1 | All recorded entries OK. | EQ-F-11 Check Log: Daily, column F | F-16 |
| ST-01 | Care | Clean wash stations | Weekly | 13 | 12 | 1 | Missing week of 17 February. | EQ-F-11 Check Log: Weekly tasks Rev 4, Rev 5 | F-16 |
| ST-01 | Event | 17 Feb 2026. Clock lost; reset |   |   |   |   | ST-01 display and microwave clock flashing 12:00 on arrival. Reset. | E-0328. EQ-F-11 Check Log: Notes!B11 | F-08 |
| ST-01 | Care | 9 Mar 2026. Clock moved to daylight time |   |   |   |   | Wall clock and ST-01 changed. TP-01 is not mentioned; its clock should be confirmed. | E-0346. EQ-F-11 Check Log: Daily!G49 | F-19 |
| ST-01 | Service | Outside service position |   |   |   |   | Annual service: last 6 May 2025, due 6 May 2026. Not due in the quarter. Planned 16 April. | Register EQ-R-01, row 13; Bowman email, 8 April |   |
| ST-01 | Condition | FIT |   |   |   |   | Service due 6 May; planned 16 April. | Assessment at 10 April 2026 |   |

… (41 more rows in the original file)

**Sheet: Entries**

| Every entry, January to March 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 512 lines: each check, care task, service, repair and event, sorted by item and date. Use the filters in row 4. Runs of the processor are on the sheet "TP-01 runs". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entry | Item | Date | Time (local) | Type | Task or event | Reference used | Limit or requirement | Reading as recorded | Unit | Result as recorded | Reassessed value | Result on review | What was done / remark | By | Source file |
| E-0001 | TP-01 | 2026-01-02 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0002 | TP-01 | 2026-01-05 |   | Care | Wipe down retort and lid gasket |   | Weekly | Done |   | Done |   | Met | Week starting on the date shown. | HS | EQ-F-11 Check Log |
| E-0003 | TP-01 | 2026-01-05 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0004 | TP-01 | 2026-01-05 | 09:12 | Check | Temperature with reference thermometer | TH-01 | 57.5 to 60.5 °C | 58.8 | °C | PASS |   | Met | Set point 59. | HS | EQ-F-11 Check Log |
| E-0005 | TP-01 | 2026-01-05 | 14:55 | Care | Reagents changed and rotated | Controller | After 8 runs, never more than 10 |   | runs | Rotated |   | Met | First change of the quarter; earlier runs are in the Q4 2025 export. | (instrument) | TP-01 Run Export |
| E-0006 | TP-01 | 2026-01-06 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | CM | EQ-F-11 Check Log |
| E-0007 | TP-01 | 2026-01-07 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0008 | TP-01 | 2026-01-08 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0009 | TP-01 | 2026-01-09 |   | Check | Reagent levels |   | Reviewed and recorded daily |   |   | NOT RECORDED |   | Not recorded | No entry on the form. | HS | EQ-F-11 Check Log |
| E-0010 | TP-01 | 2026-01-09 |   | Care | Warm-water flush, stations 1 to 4 |   | Weekly | Done |   | Done |   | Met | Done 9 January, week of 5 January. | HS | EQ-F-11 Check Log |
| E-0011 | TP-01 | 2026-01-12 |   | Care | Wipe down retort and lid gasket |   | Weekly | Done |   | Done |   | Met | Week starting on the date shown. | MP | EQ-F-11 Check Log |
| E-0012 | TP-01 | 2026-01-12 |   | Care | Warm-water flush, stations 1 to 4 |   | Weekly |   |   | NOT RECORDED |   | Not recorded | Week starting on the date shown. Form Rev 5 has no column for this task. | (no column) | EQ-F-11 Check Log |
| E-0013 | TP-01 | 2026-01-12 |   | Event | Check-log form changed |   |   |   |   |   |   | See finding | EQ-F-11 Rev 5 in use from today. Layout tightened so the weekly page prints on one sheet. | CM | EQ-F-11 Check Log |
| E-0014 | TP-01 | 2026-01-12 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0015 | TP-01 | 2026-01-12 | 09:08 | Check | Temperature with reference thermometer | TH-01 | 57.5 to 60.5 °C | 58.9 | °C | PASS |   | Met | Set point 59. | MP | EQ-F-11 Check Log |
| E-0016 | TP-01 | 2026-01-13 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | CM | EQ-F-11 Check Log |
| E-0017 | TP-01 | 2026-01-14 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0018 | TP-01 | 2026-01-15 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0019 | TP-01 | 2026-01-16 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0020 | TP-01 | 2026-01-20 |   | Care | Wipe down retort and lid gasket |   | Weekly | Done |   | Done |   | Met | Week starting on the date shown. | HS | EQ-F-11 Check Log |
| E-0021 | TP-01 | 2026-01-20 |   | Care | Warm-water flush, stations 1 to 4 |   | Weekly |   |   | NOT RECORDED |   | Not recorded | Week starting on the date shown. Form Rev 5 has no column for this task. | (no column) | EQ-F-11 Check Log |
| E-0022 | TP-01 | 2026-01-20 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0023 | TP-01 | 2026-01-20 | 09:11 | Check | Temperature with reference thermometer | TH-01 | 57.5 to 60.5 °C | 59 | °C | PASS |   | Met | Set point 59. | HS | EQ-F-11 Check Log |
| E-0024 | TP-01 | 2026-01-21 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | CM | EQ-F-11 Check Log |
| E-0025 | TP-01 | 2026-01-21 | 15:05 | Care | Reagents changed and rotated | Controller | After 8 runs, never more than 10 | 8 | runs | Rotated |   | Met | 8 runs since the last change. | (instrument) | TP-01 Run Export |
| E-0026 | TP-01 | 2026-01-22 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0027 | TP-01 | 2026-01-23 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0028 | TP-01 | 2026-01-26 |   | Care | Wipe down retort and lid gasket |   | Weekly | Done |   | Done |   | Met | Week starting on the date shown. | MP | EQ-F-11 Check Log |
| E-0029 | TP-01 | 2026-01-26 |   | Care | Warm-water flush, stations 1 to 4 |   | Weekly |   |   | NOT RECORDED |   | Not recorded | Week starting on the date shown. Form Rev 5 has no column for this task. | (no column) | EQ-F-11 Check Log |
| E-0030 | TP-01 | 2026-01-26 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0031 | TP-01 | 2026-01-26 | 09:09 | Check | Temperature with reference thermometer | TH-01 | 57.5 to 60.5 °C | 58.8 | °C | PASS |   | Met | Set point 59. | MP | EQ-F-11 Check Log |
| E-0032 | TP-01 | 2026-01-27 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0033 | TP-01 | 2026-01-28 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | CM | EQ-F-11 Check Log |
| E-0034 | TP-01 | 2026-01-29 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0035 | TP-01 | 2026-01-30 |   | Check | Highest station fill time | Controller | Not more than 120 s | 79 | s | (reading only) |   | Met | Station 13 was highest. | (no initials) | EQ-F-11 Check Log |
| E-0036 | TP-01 | 2026-01-30 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0037 | TP-01 | 2026-02-02 |   | Care | Wipe down retort and lid gasket |   | Weekly | Done |   | Done |   | Met | Week starting on the date shown. | HS | EQ-F-11 Check Log |
| E-0038 | TP-01 | 2026-02-02 |   | Care | Warm-water flush, stations 1 to 4 |   | Weekly |   |   | NOT RECORDED |   | Not recorded | Week starting on the date shown. Form Rev 5 has no column for this task. | (no column) | EQ-F-11 Check Log |
| E-0039 | TP-01 | 2026-02-02 |   | Event | Wax set point changed |   |   |   |   |   |   | See finding | TP-01 wax set point changed, see weekly sheet. | HS | EQ-F-11 Check Log |
| E-0040 | TP-01 | 2026-02-02 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0041 | TP-01 | 2026-02-02 | 09:11 | Check | Temperature with reference thermometer | TH-01 | 57.5 to 60.5 °C | 56.4 | °C | FAIL | 58.9545 | Recorded FAIL; true value in limits | Set point 59. Low. Set point raised 59.0 to 61.5 at 09:40. | HS | EQ-F-11 Check Log |
| E-0042 | TP-01 | 2026-02-02 | 11:05 | Check | Temperature with reference thermometer | TH-01 | 57.5 to 60.5 °C | 58.8 | °C | PASS | 61.4636 | Recorded PASS; true value out of limits | Set point 61.5. Re-check after adjustment. | HS | EQ-F-11 Check Log |
| E-0043 | TP-01 | 2026-02-03 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0044 | TP-01 | 2026-02-04 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | CM | EQ-F-11 Check Log |
| E-0045 | TP-01 | 2026-02-05 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0046 | TP-01 | 2026-02-05 | 15:02 | Care | Reagents changed and rotated | Controller | After 8 runs, never more than 10 | 9 | runs | Rotated |   | Met (1 run late) | 9 runs since the last change. | (instrument) | TP-01 Run Export |
| E-0047 | TP-01 | 2026-02-06 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0048 | TP-01 | 2026-02-09 |   | Care | Wipe down retort and lid gasket |   | Weekly | Done |   | Done |   | Met | Week starting on the date shown. | MP | EQ-F-11 Check Log |
| E-0049 | TP-01 | 2026-02-09 |   | Care | Warm-water flush, stations 1 to 4 |   | Weekly |   |   | NOT RECORDED |   | Not recorded | Week starting on the date shown. Form Rev 5 has no column for this task. | (no column) | EQ-F-11 Check Log |
| E-0050 | TP-01 | 2026-02-09 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0051 | TP-01 | 2026-02-09 | 09:08 | Check | Temperature with reference thermometer | TH-01 | 57.5 to 60.5 °C | 58.8 | °C | PASS | 61.4636 | Recorded PASS; true value out of limits | Set point 61.5. | MP | EQ-F-11 Check Log |
| E-0052 | TP-01 | 2026-02-10 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | HS | EQ-F-11 Check Log |
| E-0053 | TP-01 | 2026-02-11 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | CM | EQ-F-11 Check Log |
| E-0054 | TP-01 | 2026-02-12 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0055 | TP-01 | 2026-02-13 | about 08:00 | Check | Reagent levels |   | Reviewed and recorded daily | OK |   | OK |   | Met |   | MP | EQ-F-11 Check Log |
| E-0056 | TP-01 | 2026-02-17 |   | Care | Wipe down retort and lid gasket |   | Weekly | Done |   | Done |   | Met | Week starting on the date shown. | MP | EQ-F-11 Check Log |
| E-0057 | TP-01 | 2026-02-17 |   | Care | Warm-water flush, stations 1 to 4 |   | Weekly |   |   | NOT RECORDED |   | Not recorded | Week starting on the date shown. Form Rev 5 has no column for this task. | (no column) | EQ-F-11 Check Log |

… (455 more rows and more columns in the original file)

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Action dates are proposals until the Laboratory Director approves them. |   |   |   |   |   |   |   |
| No. | Item | Finding | EQ-004 clause | Evidence and where it is | Recommended action | Who | By |
| F-01 | TH-01 | Reference thermometer read up to 2.6 °C low in the warm range from about 29 January to 13 March. 38 weekly readings are affected. The monthly ice point cannot show this fault. | 6; 7.3 | Certificate VSL-26-0912, as found. Drop on 29 Jan: Check Log, Notes!B7. Independent comparison with DL-01 channel 4: sheet "TH-01 evaluation". | File the evaluation with the certificate. Add a 60 °C comparison (TH-01 against DL-01 in OV-01) to the monthly check, and after any drop. | Senior Histotechnologist | 2026-04-17 |
| F-02 | TP-01 | Wax ran at about 61.5 °C (limit 60.5) from 2 February 09:40 to 16 March 09:35. The set point was raised from 59.0 to 61.5 on a false low reading. 22 runs, 1,480 cassettes. | 6; 8.1 | Check Log, Weekly temperatures rows 29, 30 and 67. TH-02 read 61.6 on 16 March. Runs: "TP-01 runs", column V. | Deviation. Accept the H&amp;E on its quality control grades; state the deviation in four study files. | Dr. Coleman; study directors | 2026-04-17 |
| F-03 | WB-02 | Bath ran at about 47.8 °C (limit 47.0) from 9 February to 16 March, after the dial was turned from 5 to 6 on a false low reading. | 6; 8.1 | Check Log, Weekly temperatures rows 39, 40, 46, 52, 58, 64, 71. | Deviation. Record the bench on the sectioning sheet from now on. Mark dial 5. | Senior Histotechnologist | 2026-04-17 |
| F-04 | OV-01 | The oven was tagged out from 9 February on false readings. It held 59.7 to 60.5 °C all quarter except during the power loss. | 8.1 | DL-01 channel 4 (calibrated at 60 °C). TH-02 60.2 and 60.4; TH-01 after adjustment 60.1 (Weekly temperatures rows 73, 79, 85). | Do not buy the thermostat (\$1,850, not returnable). Remove the tag after one TH-01 check in limits. | Dr. Coleman; M. Pruitt | 2026-04-15 |
| F-05 | TP-01 | Station 3 fill time rose from 57 s to 101 s; the controller aborts at 120 s. The weekly warm-water flush of stations 1 to 4 was last recorded on 9 January. Form Rev 5, in use from 12 January, has no column for it. 12 of 13 weeks have no record. | 5; 6 | TP-01 Run Export, column st03\_fill\_s. Weekly tasks Rev 4!F5; Rev 5 headings; Notes!B5. Monthly highest fill of 79, 85 and 101 s each passed. | Restart the flush and restore the column (EQ-F-11 Rev 6). No study tissue until station 3 fills in 80 s or less. Have the line checked on 16 April. Record station 3 after every run. | H. Sanchez; Senior Histotechnologist | 2026-04-17 |
| F-06 | TP-01 | The 26 February repair fixed the pump, not station 3. The engineer timed stations 5 and 7 only. Station 3 was 84 s before and 82 s after, then went on rising. The control-tissue run required after a repair was not made. No form EQ-F-14 is in the folder. | 8.2; 8.3 | Report BIS-2611. Notes!B12 and B13. Export line 32: run 26-028 that evening carried 88 DCP-2602 cassettes (grade 4). | Deviation for the missed run; accept 26-028 on its grade. Find or write EQ-F-14 as a late entry. Tell Mr. Bowman the fault is in line 3. | Senior Histotechnologist | 2026-04-17 |
| F-07 | TP-01 | Reagents were used for 13 runs before the 4 March change (maximum 10). Runs 26-028, 029 and 030 were over the maximum. The 5 February change was one run late. | 5 | Export lines 21 to 35. H&amp;E comments on 26-029 and 26-030 report slightly soft centers. | Deviation. Check the large blocks of 26-029 and the two re-faced blocks of 26-030. Post the run count on the processor. | H. Sanchez | 2026-04-22 |
| F-08 | FZ-01, CR-01, OV-01 | Power was lost for about 6 h from 21:45 on 14 February. FZ-01 was warmer than -60 °C for 3 h; extreme -54.4 °C. | 6; 9.1 | DL-01 export lines 4316 to 4347. ST-01 clock flashing: Notes!B11. Contents: Cold storage rows 6 to 8. | Write up on EQ-F-15 as a late entry. Retain the blocks. Connect FZ-01 and RF-01 to an alarm that calls out at weekends. | Senior Histotechnologist | 2026-04-17 |
| F-09 | RF-01 | RF-01 was above 8 °C for 4 h, then below 0 °C for 50 h, until 17 February. Five lots marked "do not freeze" were inside. The log shows 4.2 °C for that morning, which is the 10:30 re-read; the opening reading was not written down. | 6; 9.1; 10.1 | DL-01 export lines 4327 to 4343 and 4348 to 4554. Daily!C35 and G35. Cold storage rows 11 to 15. | Write up on EQ-F-15. Take KI-4471, CD-2093, PX-88213, CE-6610 and FS-3071 out of use. Correct the 17 February entry under 10.1. | H. Sanchez; M. Pruitt | 2026-04-15 |
| F-10 | RF-01 (IHC) | Three IHC batches were stained with the frozen lots: IHC-26-05, 06 and 07. H-scores are about one third low. 134 study slides. | 9.1 | Study Register and QC, IHC batches rows 19 to 28. Sheet "Study material", part B. | Hold the scores; recut and repeat with new lots. Pass a repeat only if the tonsil control is within 15% of its earlier average (Ki-67 251, so at least 213; CD3 260, so at least 221). | Study directors; H. Sanchez | 2026-04-22 |
| F-11 | DL-01 | No monthly logger review is recorded for January, February or March, and the form has no column for it. Both excursions went unnoticed. No EQ-F-15 and no notice to a study director is in the folder. | 5; 2.4; 9.1 | Check Log, Monthly, row 4 headings. EQ-004 Rev 7 added the review on 2 June 2025. | Add the column (EQ-F-11 Rev 6). Review April on 30 April. Send written notices to Dr. Berry and Mr. Graham. Check July to December 2025 as well. | Senior Histotechnologist | 2026-04-16 |
| F-12 | BL-01 | Calibration was due 3 March. The visit was cancelled; the window closed 2 April with no deviation. The register still shows "In service". | 3.4 | Register row 17. Notes!B14. Check weights passed on 6 Jan, 4 Feb and 4 Mar (Monthly!D5:D7). | Tag out for study work now. Obtain a calibration visit. File a late deviation. List any study weighing since 2 April. | J. Nichols; Senior Histotechnologist | 2026-04-24 |
| F-13 | CR-01 | Annual service was due 3 April; the window closes 3 May. The only workable visit is 5 May, 2 days outside. | 3.4; 8.4 | Bowman email, 8 April. Work booked rows 5 and 12. | Approve a deviation before 3 May. Use normally until shutdown on 4 May. | Dr. Coleman | 2026-04-15 |
| F-14 | TP-01 | Annual service was due 8 April; the window closes 8 May. The only workable visit is 20 May, 12 days outside. | 3.4; 8.3 | Bowman email, 8 April (seal kit lands 29 April). Work booked rows 10 and 11. | Approve a deviation before 8 May. Interim control: station 3 limit of 80 s and the weekly flush. | Dr. Coleman | 2026-04-15 |
| F-15 | FH-01 | Average face velocity 88 fpm and lowest point 66 fpm. The certificate passes it on a company standard of 80 to 120. California requires an average of at least 100 and no point below 70 for a laboratory hood (Title 8, section 5154.1). Flow is 15% down on 2025 and the fan belt was not inspected. | 5 | Survey IAC-26-0447. Average of the 12 points recalculated: 88. The California figures are from professional knowledge; the text was not available to check and should be confirmed. | Inspect the belt and roof termination; resurvey to 100/70 before the 4 May necropsy. Until then work with the sash at 15 in or lower, once a reading confirms it (528 cfm over 5.0 sq ft calculates to 106 fpm). | Dr. Coleman; J. Nichols | 2026-04-30 |
| F-16 | Several | Single checks and care tasks with no record: see "Entries", filter Result as recorded = NOT RECORDED. | 3.1; 5; 10.1 | FZ-01: 23 Jan, 6 Feb, 20 Mar. RF-01: 23 Jan, 6 Feb, 6 Mar, 20 Mar. CR-01: 6 Feb, 20 Mar; February defrost. TP-01 levels: 9 Jan, 20 Feb, 20 Mar, 27 Mar. ST-01: control slide 20 Mar; wash stations week of 17 Feb. MT-02: week of 9 Mar. EC-01 trays: week of 23 Mar. | Leave the gaps as they are; do not fill them in. Ask the operators whether bench sheets exist. Logger readings cover the temperature gaps. | Senior Histotechnologist | 2026-04-22 |
| F-17 | CR-01 | Two entries do not match the logger. (a) 23 February FAIL of -17.6 °C: corrected value -18.3, logger -19.6 to -19.8. (b) Defrosts on 29 January and 26 March show no warm-up. | 5; 8.1 | Weekly temperatures row 54. Monthly!F5 and F7. DL-01 channel 3. | Ask Mr. Sanchez and Mr. Pruitt how the defrosts were done. Make no change to the entries without their evidence. | Senior Histotechnologist | 2026-04-22 |
| F-18 | TH-02 | Certificate covers -30 to 25 °C only, but TH-02 was used at 45 to 62 °C on 16 and 23 March. Its readings agree with DL-01 at 60 °C (within 0.1) and with adjusted TH-01 on 30 March. | 7.1 | Certificate VSL-25-3316. Weekly temperatures rows 67 to 80. | Accept the two weeks. Add 37 and 60 °C points at the next calibration, or before TH-02 is used warm again. | Senior Histotechnologist | 2026-11-03 |
| F-19 | TP-01 | Two runs start before the run ahead of them ends: 26-014 by 2 min and 26-032 by 18 min. One retort cannot do this. The clock change of 9 March does not mention TP-01. | 10.1 | Export lines 16 and 17; 36 and 37. Daily!G49. | Ask Mr. Bowman to check the controller clock and how the export sets the end time. | Senior Histotechnologist | 2026-04-16 |
| F-20 | DL-01 | No data on any channel from 06:15 to 08:45 on Saturday 21 March. | 9.1 | Export lines 7610 to 7620. | No effect on material: units were in limits before and after. Find the cause. | Senior Histotechnologist | 2026-04-30 |
| F-21 | Register | Entries to correct: BL-01 status; OV-01 status and remark once released; TH-02 calibrated range; FH-01 remark. | 2.1 | Register rows 9, 14, 17, 19. | Update EQ-R-01 after the Director's decisions. | Senior Histotechnologist | 2026-04-17 |

**Sheet: TH-01 evaluation**

| Evaluation of readings taken with TH-01 (EQ-004, 7.3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| To be filed with certificate VSL-26-0912. Corrected values are calculated from the as-found points below; change a point and the sheet recalculates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finding | Certificate VSL-26-0912 found TH-01 reading 2.6 °C low at 60 °C, 1.6 °C low at 37 °C and 0.8 °C high at -20 °C (limit ±0.5 °C). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| When it began | Between the check on 26 January and the check on 2 February. TH-01 was knocked off the bench on 29 January (Check Log, Notes!B7). Against DL-01 in OV-01, TH-01 agreed within 0.3 °C on all four checks to 26 January and read 2.4 to 2.7 °C low on all six checks from 2 February to 9 March. DL-01 is … |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Narrowed period | 29 January to 13 March 2026 (38 readings). Readings from 17 March 2025 to 28 January 2026 stand for the part supported by this quarter's comparison; the 2025 readings were not in the folder. Drop as the cause is a judgment: the laboratory found no visible damage. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Method | Error at each reading is interpolated in a straight line between the as-found points. It assumes the error was steady, which the six OV-01 comparisons support. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| As-found point | Reference °C | Item read °C | Error °C |   |   |   |   |   |   |   |   |   |   |   |
| Point 1 | -20 | -19.2 | 0.8 |   | Result of the evaluation<br>- Eight recorded FAILs were in limits: TP-01 on 2 Feb, OV-01 on six dates, CR-01 on 23 Feb.<br>- Eleven recorded PASSes were out of limits: TP-01 wax six times, WB-02 five times. Both followed adjustments made to suit TH-01.<br>- EC-01 and WB-01 were in limits throughout. |   |   |   |   |   |   |   |   |   |
| Point 2 | 0 | -0.1 | -0.1 |   |   |   |   |   |   |   |   |   |   |   |
| Point 3 | 37 | 35.4 | -1.6 |   |   |   |   |   |   |   |   |   |   |   |
| Point 4 | 60 | 57.4 | -2.6 |   |   |   |   |   |   |   |   |   |   |   |
| Date | Time | Item | Reference | Set point | Reading °C | Result recorded | Correction applies? | TH-01 error at this reading °C | Reassessed value °C | Limit low | Limit high | Result on review | DL-01 at the same time °C | Check log row |
| 2026-01-05 | 09:12 | TP-01 | TH-01 | 59 | 58.8 | PASS | No | 0 | 58.8 | 57.5 | 60.5 | Met |   | 5 |
| 2026-01-05 | 09:19 | EC-01 | TH-01 | 62 | 61.8 | PASS | No | 0 | 61.8 | 58 | 65 | Met |   | 6 |
| 2026-01-05 | 09:24 | WB-01 | TH-01 | 45 | 45.1 | PASS | No | 0 | 45.1 | 43 | 47 | Met |   | 7 |
| 2026-01-05 | 09:28 | WB-02 | TH-01 | dial 5 | 45.1 | PASS | No | 0 | 45.1 | 43 | 47 | Met |   | 8 |
| 2026-01-05 | 09:33 | OV-01 | TH-01 | 60 | 60.2 | PASS | No | 0 | 60.2 | 58 | 62 | Met | 60.2 | 9 |
| 2026-01-05 | 09:42 | CR-01 | TH-01 | -20 | -20.1 | PASS | No | 0 | -20.1 | -22 | -18 | Met | -20 | 10 |
| 2026-01-12 | 09:08 | TP-01 | TH-01 | 59 | 58.9 | PASS | No | 0 | 58.9 | 57.5 | 60.5 | Met |   | 11 |
| 2026-01-12 | 09:15 | EC-01 | TH-01 | 62 | 61.8 | PASS | No | 0 | 61.8 | 58 | 65 | Met |   | 12 |
| 2026-01-12 | 09:20 | WB-01 | TH-01 | 45 | 45.3 | PASS | No | 0 | 45.3 | 43 | 47 | Met |   | 13 |
| 2026-01-12 | 09:24 | WB-02 | TH-01 | dial 5 | 45 | PASS | No | 0 | 45 | 43 | 47 | Met |   | 14 |
| 2026-01-12 | 09:29 | OV-01 | TH-01 | 60 | 60 | PASS | No | 0 | 60 | 58 | 62 | Met | 60.3 | 15 |
| 2026-01-12 | 09:38 | CR-01 | TH-01 | -20 | -20 | PASS | No | 0 | -20 | -22 | -18 | Met | -20 | 16 |
| 2026-01-20 | 09:11 | TP-01 | TH-01 | 59 | 59 | PASS | No | 0 | 59 | 57.5 | 60.5 | Met |   | 17 |
| 2026-01-20 | 09:18 | EC-01 | TH-01 | 62 | 61.8 | PASS | No | 0 | 61.8 | 58 | 65 | Met |   | 18 |
| 2026-01-20 | 09:23 | WB-01 | TH-01 | 45 | 45.2 | PASS | No | 0 | 45.2 | 43 | 47 | Met |   | 19 |
| 2026-01-20 | 09:27 | WB-02 | TH-01 | dial 5 | 45 | PASS | No | 0 | 45 | 43 | 47 | Met |   | 20 |
| 2026-01-20 | 09:32 | OV-01 | TH-01 | 60 | 60.4 | PASS | No | 0 | 60.4 | 58 | 62 | Met | 60.4 | 21 |
| 2026-01-20 | 09:41 | CR-01 | TH-01 | -20 | -20.1 | PASS | No | 0 | -20.1 | -22 | -18 | Met | -19.7 | 22 |
| 2026-01-26 | 09:09 | TP-01 | TH-01 | 59 | 58.8 | PASS | No | 0 | 58.8 | 57.5 | 60.5 | Met |   | 23 |
| 2026-01-26 | 09:16 | EC-01 | TH-01 | 62 | 61.7 | PASS | No | 0 | 61.7 | 58 | 65 | Met |   | 24 |
| 2026-01-26 | 09:21 | WB-01 | TH-01 | 45 | 45.1 | PASS | No | 0 | 45.1 | 43 | 47 | Met |   | 25 |
| 2026-01-26 | 09:25 | WB-02 | TH-01 | dial 5 | 45 | PASS | No | 0 | 45 | 43 | 47 | Met |   | 26 |
| 2026-01-26 | 09:30 | OV-01 | TH-01 | 60 | 59.8 | PASS | No | 0 | 59.8 | 58 | 62 | Met | 59.9 | 27 |
| 2026-01-26 | 09:39 | CR-01 | TH-01 | -20 | -19.8 | PASS | No | 0 | -19.8 | -22 | -18 | Met | -19.7 | 28 |
| 2026-02-02 | 09:11 | TP-01 | TH-01 | 59 | 56.4 | FAIL | Yes | -2.5545 | 58.9545 | 57.5 | 60.5 | Recorded FAIL; true value in limits |   | 29 |
| 2026-02-02 | 11:05 | TP-01 | TH-01 | 61.5 | 58.8 | PASS | Yes | -2.6636 | 61.4636 | 57.5 | 60.5 | Recorded PASS; true value out of limits |   | 30 |
| 2026-02-02 | 09:18 | EC-01 | TH-01 | 62 | 59.4 | PASS | Yes | -2.6909 | 62.0909 | 58 | 65 | Met |   | 31 |
| 2026-02-02 | 09:23 | WB-01 | TH-01 | 45 | 43.2 | PASS | Yes | -1.9545 | 45.1545 | 43 | 47 | Met |   | 32 |
| 2026-02-02 | 09:27 | WB-02 | TH-01 | dial 5 | 43.1 | PASS | Yes | -1.95 | 45.05 | 43 | 47 | Met |   | 33 |
| 2026-02-02 | 09:32 | OV-01 | TH-01 | 60 | 57.3 | FAIL | Yes | -2.5955 | 59.8955 | 58 | 62 | Recorded FAIL; true value in limits | 60 | 34 |
| 2026-02-02 | 09:41 | CR-01 | TH-01 | -20 | -19.1 | PASS | Yes | 0.7953 | -19.8953 | -22 | -18 | Met | -19.8 | 35 |
| 2026-02-09 | 09:08 | TP-01 | TH-01 | 61.5 | 58.8 | PASS | Yes | -2.6636 | 61.4636 | 57.5 | 60.5 | Recorded PASS; true value out of limits |   | 36 |
| 2026-02-09 | 09:15 | EC-01 | TH-01 | 62 | 59.1 | PASS | Yes | -2.6773 | 61.7773 | 58 | 65 | Met |   | 37 |
| 2026-02-09 | 09:20 | WB-01 | TH-01 | 45 | 43.5 | PASS | Yes | -1.9682 | 45.4682 | 43 | 47 | Met |   | 38 |
| 2026-02-09 | 09:24 | WB-02 | TH-01 | dial 5 | 43.3 | PASS | Yes | -1.9591 | 45.2591 | 43 | 47 | Met |   | 39 |
| 2026-02-09 | 10:20 | WB-02 | TH-01 | dial 6 | 45.7 | PASS | Yes | -2.0682 | 47.7682 | 43 | 47 | Recorded PASS; true value out of limits |   | 40 |
| 2026-02-09 | 09:29 | OV-01 | TH-01 | 60 | 57.4 | FAIL | Yes | -2.6 | 60 | 58 | 62 | Recorded FAIL; true value in limits | 60.1 | 41 |
| 2026-02-09 | 09:38 | CR-01 | TH-01 | -20 | -19.2 | PASS | Yes | 0.8 | -20 | -22 | -18 | Met | -19.8 | 42 |
| 2026-02-17 | 09:12 | TP-01 | TH-01 | 61.5 | 58.7 | PASS | Yes | -2.6591 | 61.3591 | 57.5 | 60.5 | Recorded PASS; true value out of limits |   | 43 |
| 2026-02-17 | 09:19 | EC-01 | TH-01 | 62 | 59.1 | PASS | Yes | -2.6773 | 61.7773 | 58 | 65 | Met |   | 44 |
| 2026-02-17 | 09:24 | WB-01 | TH-01 | 45 | 43.3 | PASS | Yes | -1.9591 | 45.2591 | 43 | 47 | Met |   | 45 |
| 2026-02-17 | 09:28 | WB-02 | TH-01 | dial 6 | 45.8 | PASS | Yes | -2.0727 | 47.8727 | 43 | 47 | Recorded PASS; true value out of limits |   | 46 |
| 2026-02-17 | 09:33 | OV-01 | TH-01 | 60 | 57.5 | FAIL | Yes | -2.6045 | 60.1045 | 58 | 62 | Recorded FAIL; true value in limits | 60.1 | 47 |
| 2026-02-17 | 09:42 | CR-01 | TH-01 | -20 | -19.1 | PASS | Yes | 0.7953 | -19.8953 | -22 | -18 | Met | -19.8 | 48 |
| 2026-02-23 | 09:09 | TP-01 | TH-01 | 61.5 | 58.7 | PASS | Yes | -2.6591 | 61.3591 | 57.5 | 60.5 | Recorded PASS; true value out of limits |   | 49 |
| 2026-02-23 | 09:16 | EC-01 | TH-01 | 62 | 59.3 | PASS | Yes | -2.6864 | 61.9864 | 58 | 65 | Met |   | 50 |
| 2026-02-23 | 09:21 | WB-01 | TH-01 | 45 | 43.3 | PASS | Yes | -1.9591 | 45.2591 | 43 | 47 | Met |   | 51 |
| 2026-02-23 | 09:25 | WB-02 | TH-01 | dial 6 | 45.7 | PASS | Yes | -2.0682 | 47.7682 | 43 | 47 | Recorded PASS; true value out of limits |   | 52 |

… (34 more rows in the original file)

**Sheet: Logger review**

| Review of logger DL-01, January to March 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Made for this record from the full-quarter export. The export clock is UTC; times here are Fresno local time unless marked UTC. |   |   |   |   |   |   |   |
| Monthly results by channel |   |   |   |   |   |   |   |
| Month | Measure | Ch 1, FZ-01 °C | Ch 2, RF-01 °C | Ch 3, CR-01 °C | Ch 4, OV-01 °C |   |   |
| January | Coldest | -81.4 | 3.3 | -20.9 | 59.7 |   |   |
| January | Warmest | -73 | 6.5 | -10.2 | 60.5 |   |   |
| January | Average | -79.6 | 4.3 | -19.9 | 60.1 |   |   |
| January | Readings / no data | 2976 / 0 | 2976 / 0 | 2976 / 0 | 2976 / 0 |   |   |
| February | Coldest | -81.4 | -5.6 | -20.9 | 25.7 |   |   |
| February | Warmest | -54.4 | 11.1 | -0.6 | 60.5 |   |   |
| February | Average | -79.3 | 3.7 | -19.8 | 59.9 |   |   |
| February | Readings / no data | 2688 / 0 | 2688 / 0 | 2688 / 0 | 2688 / 0 |   |   |
| March | Coldest | -81.5 | 3.2 | -20.9 | 59.7 |   |   |
| March | Warmest | -74.1 | 6.5 | -10.2 | 60.5 |   |   |
| March | Average | -79.6 | 4.3 | -19.9 | 60.1 |   |   |
| March | Readings / no data | 2961 / 11 | 2961 / 11 | 2961 / 11 | 2961 / 11 |   |   |
| CR-01 warms to about -11 °C for 45 minutes every night at 10:00 UTC (02:00 standard, 03:00 daylight time). This is read as the automatic defrost cycle and not as a failure. |   |   |   |   |   |   |   |
| Events against EQ-004 section 6 |   |   |   |   |   |   |   |
| Unit | Event | Start, local | Finish, local | Duration | Extreme | Start, UTC | Where in export, and remark |
| All | Power loss (inferred) | 2026-02-14 21:45 | 2026-02-15 03:45 | 6:00:00 | OV-01 25.7 °C | 2026-02-15 05:45 | Lines 4316 to 4340. All four channels drift together while the battery-backed logger keeps reading. ST-01 clock was flashing on 17 Feb (Notes!B11). |
| FZ-01 | Warmer than -60 °C | 2026-02-15 02:30 | 2026-02-15 05:30 | 3:00:00 | -54.4 °C at 04:00 | 2026-02-15 10:30 | Lines 4335 to 4347. Excursion: more than 60 minutes. |
| RF-01 | Above 8.0 °C | 2026-02-15 00:30 | 2026-02-15 04:30 | 4:00:00 | 11.1 °C at 03:30 | 2026-02-15 08:30 | Lines 4327 to 4343. Excursion. |
| RF-01 | Below 2.0 °C | 2026-02-15 05:45 | 2026-02-17 09:15 | 2 days, 3:30:00 | -5.6 °C at 14:15, 16 Feb | 2026-02-15 13:45 | Lines 4348 to 4554. Excursion. Thermostat found at maximum on 17 Feb. |
| RF-01 | of which below 0 °C | 2026-02-15 06:30 | 2026-02-17 08:45 | 2 days, 2:15:00 | -5.6 °C | 2026-02-15 14:30 | Lines 4351 to 4552. Contents marked "do not freeze". |
| DL-01 | No data, all channels | 2026-03-21 06:15 | 2026-03-21 09:00 | 2:45:00 | None | 2026-03-21 13:15 | Lines 7610 to 7620. Saturday. Readings before and after are in limits. |
| Start is the first reading outside the limit; finish is the first reading back inside. Readings are 15 minutes apart. Neither excursion was written up at the time; no form EQ-F-15 is in the folder. |   |   |   |   |   |   |   |

(2 charts on this sheet)

**Sheet: TP-01 runs**

| TP-01 runs, fill times and reagent changes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fill times in seconds. Limit: not more than 120 s at any station; the controller aborts at 120 s. Wax limit 57.5 to 60.5 °C. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reagent changes (export lines 2, 11, 21, 35, 44) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change | Date and time | Runs before it |   | Review |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 2026-01-05 14:55 | Not in export |   | Start of quarter |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 2026-01-21 15:05 | 8 |   | On schedule |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 2026-02-05 15:02 | 9 |   | One run late, under the maximum of 10 |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 2026-03-04 15:05 | 13 |   | 13 runs: over the maximum of 10 (runs 26-028, 26-029, 26-030) |   |   |   |   |   |   |   |   |   |   |   |
| 5 | 2026-03-17 15:03 | 8 |   | On schedule |   |   |   |   |   |   |   |   |   |   |   |
| Since | to 31 March | 6 |   | Change is due after 2 more runs; runs after 31 March not in folder |   |   |   |   |   |   |   |   |   |   |   |
| Station 3 forecast (straight line through all 44 runs) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Average of first five runs, s |   |   |   |   |   |   | 58.2 |   |   |   |   |   |   |   |   |
| Last run of the quarter, s |   |   |   |   |   |   | 101 |   |   |   |   |   |   |   |   |
| Gain per run, s |   |   |   |   |   |   | 1.0233 |   |   |   |   |   |   |   |   |
| Date the line reaches 120 s |   |   |   |   |   |   | 2026-05-02 13:32 |   |   |   |   |   |   |   |   |
| The date assumes the first-quarter pace of work. It is an estimate, but it falls within days of the DCP-2606 run booked for 5 May. Stations 1, 2 and 4 also rose 4 to 9 s; stations 5 to 13 did not. All four lines belong to the flush that stopped on 9 January. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Started | Ended | Prog. | Study | Cassettes | St 1 | St 2 | St 3 | St 4 | St 5 | St 6 | St 7 | St 8 | St 9 | St 10 |
| 26-001 | 2026-01-05 17:15 | 2026-01-06 06:27 | A | DCP-2511 | 84 | 60 | 61 | 57 | 59 | 58 | 58 | 55 | 57 | 54 | 56 |
| 26-002 | 2026-01-06 17:23 | 2026-01-07 06:35 | A | DCP-2511 | 92 | 61 | 61 | 58 | 60 | 57 | 58 | 56 | 57 | 54 | 56 |
| 26-003 | 2026-01-08 17:06 | 2026-01-09 06:15 | A | DCP-2511 | 78 | 59 | 61 | 57 | 59 | 58 | 59 | 55 | 57 | 55 | 55 |
| 26-004 | 2026-01-12 17:01 | 2026-01-13 06:09 | A | DCP-2601 | 96 | 60 | 62 | 59 | 58 | 57 | 58 | 56 | 56 | 56 | 57 |
| 26-005 | 2026-01-13 17:17 | 2026-01-14 06:22 | A | DCP-2601 | 110 | 60 | 60 | 60 | 60 | 58 | 58 | 57 | 58 | 55 | 55 |
| 26-006 | 2026-01-14 17:11 | 2026-01-15 06:20 | A | DCP-2601 | 104 | 60 | 61 | 61 | 60 | 56 | 58 | 55 | 57 | 55 | 56 |
| 26-007 | 2026-01-15 17:22 | 2026-01-16 06:27 | A | DCP-2511 | 66 | 60 | 61 | 60 | 60 | 56 | 58 | 56 | 57 | 55 | 57 |
| 26-008 | 2026-01-20 17:24 | 2026-01-21 06:29 | A | DCP-2601 | 98 | 61 | 63 | 65 | 60 | 57 | 58 | 56 | 56 | 55 | 56 |
| 26-009 | 2026-01-21 17:25 | 2026-01-22 06:39 | A | DCP-2603 | 48 | 61 | 62 | 65 | 61 | 56 | 58 | 56 | 58 | 55 | 57 |
| 26-010 | 2026-01-22 17:17 | 2026-01-23 06:23 | A | DCP-2601 | 88 | 61 | 62 | 64 | 61 | 57 | 58 | 57 | 57 | 54 | 57 |
| 26-011 | 2026-01-26 17:25 | 2026-01-27 06:33 | A | DCP-2601 | 102 | 60 | 63 | 67 | 63 | 57 | 59 | 56 | 58 | 55 | 55 |
| 26-012 | 2026-01-27 17:00 | 2026-01-28 06:12 | A | DCP-2603 | 52 | 63 | 63 | 68 | 62 | 57 | 58 | 56 | 58 | 55 | 57 |
| 26-013 | 2026-01-28 17:04 | 2026-01-29 06:14 | A | DCP-2601 | 76 | 61 | 64 | 70 | 62 | 57 | 58 | 56 | 57 | 56 | 56 |
| 26-014 | 2026-01-29 06:12 | 2026-01-29 08:47 | B | DCP-2603 | 18 | 63 |   | 70 |   | 58 |   | 55 | 57 | 55 | 57 |
| 26-015 | 2026-02-02 06:18 | 2026-02-02 08:51 | B | DCP-2601 | 24 | 61 |   | 72 |   | 57 |   | 55 | 58 | 56 | 57 |
| 26-016 | 2026-02-02 17:12 | 2026-02-03 06:17 | A | DCP-2601 | 94 | 62 | 64 | 72 | 63 | 57 | 58 | 55 | 57 | 55 | 55 |
| 26-017 | 2026-02-03 17:13 | 2026-02-04 06:24 | A | DCP-2601 | 90 | 62 | 65 | 73 | 64 | 58 | 58 | 56 | 58 | 56 | 55 |
| 26-018 | 2026-02-05 17:22 | 2026-02-06 06:29 | A | DCP-2602 | 72 | 62 | 64 | 74 | 63 | 57 | 58 | 56 | 56 | 55 | 56 |
| 26-019 | 2026-02-09 17:11 | 2026-02-10 06:25 | A | DCP-2602 | 80 | 62 | 63 | 77 | 64 | 56 | 58 | 57 | 58 | 55 | 55 |
| 26-020 | 2026-02-10 17:16 | 2026-02-11 06:22 | A | DCP-2602 | 86 | 64 | 63 | 77 | 64 | 57 | 59 | 57 | 58 | 54 | 55 |
| 26-021 | 2026-02-11 17:23 | 2026-02-12 06:31 | A | DCP-2603 | 44 | 64 | 65 | 77 | 63 | 58 | 59 | 56 | 58 | 55 | 57 |
| 26-022 | 2026-02-12 17:02 | 2026-02-13 06:10 | A | DCP-2601 | 68 | 63 | 66 | 79 | 64 | 56 | 58 | 55 | 56 | 55 | 57 |
| 26-023 | 2026-02-17 17:05 | 2026-02-18 06:19 | A | DCP-2602 | 82 | 63 | 65 | 80 | 64 | 58 | 57 | 55 | 57 | 56 | 56 |
| 26-024 | 2026-02-18 17:15 | 2026-02-19 06:25 | A | DCP-2602 | 78 | 63 | 66 | 82 | 66 | 57 | 58 | 55 | 56 | 54 | 57 |
| 26-025 | 2026-02-19 17:06 | 2026-02-20 06:13 | A | DCP-2511 | 60 | 64 | 65 | 82 | 65 | 56 | 58 | 56 | 57 | 55 | 56 |
| 26-026 | 2026-02-23 17:23 | 2026-02-24 06:35 | A | DCP-2602 | 90 | 64 | 65 | 85 | 65 | 57 | 59 | 56 | 56 | 55 | 55 |
| 26-027 | 2026-02-24 17:24 | 2026-02-25 06:34 | A | DCP-2603 | 56 | 64 | 67 | 84 | 67 | 56 | 58 | 57 | 56 | 56 | 55 |
| 26-028 | 2026-02-26 17:01 | 2026-02-27 06:15 | A | DCP-2602 | 88 | 62 | 63 | 82 | 63 | 54 | 56 | 54 | 54 | 53 | 52 |
| 26-029 | 2026-03-02 17:08 | 2026-03-03 06:21 | A | DCP-2511 | 74 | 62 | 64 | 86 | 66 | 53 | 55 | 52 | 54 | 52 | 53 |
| 26-030 | 2026-03-03 17:12 | 2026-03-04 06:25 | A | DCP-2602 | 70 | 62 | 64 | 86 | 64 | 55 | 55 | 54 | 53 | 53 | 54 |
| 26-031 | 2026-03-04 17:25 | 2026-03-05 06:38 | A | DCP-2603 | 50 | 62 | 65 | 87 | 64 | 54 | 56 | 52 | 55 | 52 | 54 |
| 26-032 | 2026-03-05 06:20 | 2026-03-05 08:53 | B | DCP-2603 | 16 | 62 |   | 88 |   | 55 |   | 52 | 55 | 51 | 52 |
| 26-033 | 2026-03-09 17:16 | 2026-03-10 06:30 | A | DCP-2602 | 84 | 62 | 64 | 91 | 67 | 54 | 55 | 54 | 55 | 51 | 53 |
| 26-034 | 2026-03-10 17:16 | 2026-03-11 06:29 | A | DCP-2602 | 76 | 63 | 64 | 91 | 66 | 53 | 56 | 53 | 55 | 52 | 53 |
| 26-035 | 2026-03-11 17:23 | 2026-03-12 06:29 | A | DCP-2511 | 58 | 61 | 65 | 91 | 66 | 54 | 56 | 53 | 54 | 52 | 52 |
| 26-036 | 2026-03-12 17:01 | 2026-03-13 06:13 | A | DCP-2601 | 42 | 61 | 64 | 92 | 66 | 54 | 54 | 52 | 54 | 52 | 53 |
| 26-037 | 2026-03-16 06:11 | 2026-03-16 08:44 | B | DCP-2602 | 22 | 63 |   | 94 |   | 53 |   | 53 | 54 | 53 | 54 |
| 26-038 | 2026-03-16 17:22 | 2026-03-17 06:35 | A | DCP-2602 | 64 | 64 | 66 | 95 | 68 | 54 | 55 | 54 | 54 | 52 | 53 |
| 26-039 | 2026-03-17 17:23 | 2026-03-18 06:37 | A | DCP-2603 | 54 | 62 | 66 | 96 | 68 | 54 | 55 | 52 | 55 | 52 | 53 |
| 26-040 | 2026-03-19 17:05 | 2026-03-20 06:10 | A | DCP-2602 | 60 | 62 | 65 | 97 | 68 | 55 | 56 | 53 | 55 | 53 | 52 |
| 26-041 | 2026-03-23 17:03 | 2026-03-24 06:17 | A | DCP-2511 | 70 | 64 | 66 | 97 | 68 | 54 | 54 | 52 | 55 | 52 | 52 |
| 26-042 | 2026-03-24 17:03 | 2026-03-25 06:17 | A | DCP-2603 | 46 | 64 | 66 | 100 | 68 | 54 | 55 | 53 | 54 | 52 | 53 |
| 26-043 | 2026-03-25 17:16 | 2026-03-26 06:21 | A | DCP-2602 | 58 | 64 | 66 | 99 | 69 | 55 | 54 | 53 | 54 | 53 | 54 |

… (2 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Study material**

| Study material affected, and how |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every study on the register is listed. Recommendations are for the Laboratory Director and the study directors to accept or change. |   |   |   |   |   |   |   |
| A. By study |   |   |   |   |   |   |   |
| Study | Study director | Material | Count | What happened | Evidence for the effect | Recommendation | Finding |
| DCP-2601 GLP | S. Berry | IHC slides, batches IHC-26-05 and 26-07, from runs 26-008, 010, 013, 022 | 96 slides | Stained with reagents that had been frozen in RF-01 (48 Ki-67, 48 CD3). H-scores are about one third low. | Tonsil control fell from about 251 to 168-171 (Ki-67) and 260 to 179-183 (CD3). Block set 26-008 read 240 in batch 02 and 162 in batch 07. | HOLD the 96 scores. Recut and repeat with lots KI-4529, CD-2140, PX-88947. Keep the first scores in the raw data. Hold the blocks of these four runs until the repeats are accepted. | F-10 |
| DCP-2601 GLP | S. Berry | H&amp;E, all runs | See C | Wax about 61.5 °C, 1 °C over the limit, for 4 runs, 294 cassettes: 26-016, 26-017, 26-022, 26-036 | H&amp;E grades 4, 3, 4, 4. IHC on 26-016, 017 and 036 was normal. 26-022 was stained with frozen reagents. | RELEASE with the deviation stated in the study file. | F-02 |
| DCP-2601 GLP | S. Berry | Frozen liver blocks in FZ-01 | 36 blocks | Warmed to -54.4 °C; 3 h above -60 °C on 15 February. | Well below freezing throughout. No frozen endpoint is listed for this study. | RETAIN. Tell the study director in writing. | F-08 |
| DCP-2602 GLP | C. Graham | IHC slides, batch IHC-26-06, from runs 26-018 and 26-019 | 38 slides | Stained with the same frozen reagents (Ki-67). Scores about one third low. | Tonsil control 164; tissue control 160 and 163. Batches 08 to 10 with new lots: 249-253 and 243-247. | HOLD the 38 scores. Recut and repeat with the new lots. | F-10 |
| DCP-2602 GLP | C. Graham | H&amp;E from 11 runs | 828 cassettes | Wax about 61.5 °C, 1 °C over the limit, for 11 runs, 828 cassettes: 26-018, 26-019, 26-020, 26-023, 26-024, 26-026, 26-028, 26-030, 26-033, 26-034, 26-037 | All accepted (nine grade 4, two grade 3). Ki-67 on 26-020, 023, 026 and 028 was normal (243-247). | RELEASE ten runs with the deviation stated. HOLD the 70 cassettes of 26-030 until the two re-faced blocks are checked. | F-02, F-07 |
| DCP-2602 GLP | C. Graham | Frozen synovium blocks | 28 blocks | In FZ-01 during the excursion, then shipped to the sponsor on 11 March. No notice to the study director is in the folder. | -54.4 °C, 3 h above -60 °C. | Tell Mr. Graham in writing now; he decides on use. | F-08, F-11 |
| DCP-2511 GLP | C. Graham | H&amp;E from 3 runs | 192 cassettes | Wax about 61.5 °C, 1 °C over the limit, for 3 runs, 192 cassettes: 26-025, 26-029, 26-035. Run 26-029 was also run 12 on its reagents. | Grades 4, 3, 4. 26-029: "Center of large pieces slightly soft." | RELEASE 26-025 and 26-035 with the deviation. HOLD the 74 cassettes of 26-029 until the large blocks are checked. | F-02, F-07 |
| DCP-2603 non-GLP | S. Berry | H&amp;E from 4 runs | 166 cassettes | Wax about 61.5 °C, 1 °C over the limit, for 4 runs, 166 cassettes: 26-021, 26-027, 26-031, 26-032 | All grade 4. | RELEASE. Note in the study file. | F-02 |
| DCP-2603 non-GLP | S. Berry | Frozen nasal mucosa | 12 blocks | Not affected. Placed in FZ-01 on 26 February, after the excursion. | Cold storage, row 9. | No action. |   |
| DCP-2604 GLP | S. Berry | Frozen synovium, 40 blocks | 40 blocks | Not affected. Frozen 3 April. | Cold storage, row 10. | Cut by 17 April as booked. |   |
| DCP-2604 GLP | S. Berry | Fluorescent secondary FS-3071 | 1 bottle | Frozen in RF-01, unopened. Reserved for staining the week of 20 April. | In RF-01 from 3 February. Label: do not freeze. | DO NOT USE. Replace before staining; stain CTL-F controls first. | F-09 |
| DCP-2605 GLP | C. Graham | Fixed tissue arriving for 20 to 23 April | About 320 cassettes | Not yet processed. At risk from station 3 of TP-01. | Station 3 at 101 s on 31 March. | Do not load until TP-01 is cleared (calendar, 16 to 17 April). | F-05 |
| DCP-2606 GLP | S. Berry | Necropsy 4 May; run on 5 May | 92 cassettes | At risk. Tissue must start processing between 11:00 on 5 May and 11:00 on 6 May. | Forecast for station 3 reaches 120 s in early May. | No service on TP-01 on 5 May. Agree a written fallback with Dr. Berry before 4 May. | F-05, F-14 |
| DCP-2606 GLP | S. Berry | CD68, lot CE-6610 | 1 bottle | Frozen in RF-01, unopened. | In RF-01 from 20 January. Label: do not freeze. | DO NOT USE. Replace and verify before IHC begins (14 May). | F-09 |
| DCP-2512 non-GLP | C. Graham | Frozen blocks | 24 blocks | Not affected. Left FZ-01 on 10 February, before the excursion. | Cold storage, row 5. | No action. |   |
| All |   | Sections floated on WB-02, 9 February to 16 March | Not known | Bath ran at about 47.8 °C against a limit of 47.0 °C. | The records do not say which bench cut which slide. No H&amp;E comment mentions over-stretching or folds. | No hold. Look for over-stretching when H&amp;E is reviewed. | F-03 |
| B. IHC batches: every line |   |   |   |   |   |   |   |
| Batch | Stained | Marker, primary lot, polymer lot | Slides | Study and source run | Control H-scores: tonsil / tissue | Review | QC row |
| IHC-26-01 | 2026-01-22 | Ki-67, KI-4471, PX-88213 | 16 | DCP-2601, run 26-004 | 251 / 243 | Release: before the freeze | 5 |
| IHC-26-01 | 2026-01-22 | Ki-67, KI-4471, PX-88213 | 18 | DCP-2601, run 26-005 | 251 / 247 | Release: before the freeze | 6 |
| IHC-26-01 | 2026-01-22 | CD3, CD-2093, PX-88213 | 16 | DCP-2601, run 26-004 | 262 / 255 | Release: before the freeze | 7 |
| IHC-26-01 | 2026-01-22 | CD3, CD-2093, PX-88213 | 18 | DCP-2601, run 26-005 | 262 / 251 | Release: before the freeze | 8 |
| IHC-26-02 | 2026-01-29 | Ki-67, KI-4471, PX-88213 | 18 | DCP-2601, run 26-006 | 248 / 245 | Release: before the freeze | 9 |
| IHC-26-02 | 2026-01-29 | Ki-67, KI-4471, PX-88213 | 16 | DCP-2601, run 26-008 | 248 / 240 | Release: before the freeze | 10 |
| IHC-26-02 | 2026-01-29 | CD3, CD-2093, PX-88213 | 18 | DCP-2601, run 26-006 | 259 / 257 | Release: before the freeze | 11 |
| IHC-26-02 | 2026-01-29 | CD3, CD-2093, PX-88213 | 16 | DCP-2601, run 26-008 | 259 / 249 | Release: before the freeze | 12 |
| IHC-26-03 | 2026-02-05 | Ki-67, KI-4471, PX-88213 | 16 | DCP-2601, run 26-011 | 254 / 249 | Release: before the freeze | 13 |
| IHC-26-03 | 2026-02-05 | CD3, CD-2093, PX-88213 | 16 | DCP-2601, run 26-011 | 260 / 253 | Release: before the freeze | 14 |
| IHC-26-04 | 2026-02-12 | Ki-67, KI-4471, PX-88213 | 16 | DCP-2601, run 26-016 | 250 / 246 | Release: before the freeze | 15 |
| IHC-26-04 | 2026-02-12 | Ki-67, KI-4471, PX-88213 | 14 | DCP-2601, run 26-017 | 250 / 244 | Release: before the freeze | 16 |
| IHC-26-04 | 2026-02-12 | CD3, CD-2093, PX-88213 | 16 | DCP-2601, run 26-016 | 257 / 254 | Release: before the freeze | 17 |
| IHC-26-04 | 2026-02-12 | CD3, CD-2093, PX-88213 | 14 | DCP-2601, run 26-017 | 257 / 250 | Release: before the freeze | 18 |
| IHC-26-05 | 2026-02-19 | Ki-67, KI-4471, PX-88213 | 14 | DCP-2601, run 26-010 | 171 / 166 | HOLD: stained after the freeze with the frozen lots | 19 |
| IHC-26-05 | 2026-02-19 | Ki-67, KI-4471, PX-88213 | 12 | DCP-2601, run 26-013 | 171 / 169 | HOLD: stained after the freeze with the frozen lots | 20 |
| IHC-26-05 | 2026-02-19 | CD3, CD-2093, PX-88213 | 14 | DCP-2601, run 26-010 | 183 / 178 | HOLD: stained after the freeze with the frozen lots | 21 |
| IHC-26-05 | 2026-02-19 | CD3, CD-2093, PX-88213 | 12 | DCP-2601, run 26-013 | 183 / 181 | HOLD: stained after the freeze with the frozen lots | 22 |
| IHC-26-06 | 2026-02-26 | Ki-67, KI-4471, PX-88213 | 18 | DCP-2602, run 26-018 | 164 / 160 | HOLD: stained after the freeze with the frozen lots | 23 |
| IHC-26-06 | 2026-02-26 | Ki-67, KI-4471, PX-88213 | 20 | DCP-2602, run 26-019 | 164 / 163 | HOLD: stained after the freeze with the frozen lots | 24 |
| IHC-26-07 | 2026-03-05 | Ki-67, KI-4471, PX-88213 | 10 | DCP-2601, run 26-008 | 168 / 162 | HOLD: stained after the freeze with the frozen lots | 25 |
| IHC-26-07 | 2026-03-05 | Ki-67, KI-4471, PX-88213 | 12 | DCP-2601, run 26-022 | 168 / 165 | HOLD: stained after the freeze with the frozen lots | 26 |
| IHC-26-07 | 2026-03-05 | CD3, CD-2093, PX-88213 | 10 | DCP-2601, run 26-008 | 179 / 175 | HOLD: stained after the freeze with the frozen lots | 27 |
| IHC-26-07 | 2026-03-05 | CD3, CD-2093, PX-88213 | 12 | DCP-2601, run 26-022 | 179 / 173 | HOLD: stained after the freeze with the frozen lots | 28 |
| IHC-26-08 | 2026-03-12 | Ki-67, KI-4529, PX-88947 | 20 | DCP-2602, run 26-020 | 252 / 247 | Release: new lots | 29 |
| IHC-26-08 | 2026-03-12 | Ki-67, KI-4529, PX-88947 | 18 | DCP-2602, run 26-023 | 252 / 244 | Release: new lots | 30 |
| IHC-26-09 | 2026-03-19 | Ki-67, KI-4529, PX-88947 | 22 | DCP-2602, run 26-026 | 249 / 243 | Release: new lots | 31 |
| IHC-26-09 | 2026-03-19 | Ki-67, KI-4529, PX-88947 | 20 | DCP-2602, run 26-028 | 249 / 246 | Release: new lots | 32 |
| IHC-26-10 | 2026-03-26 | Ki-67, KI-4529, PX-88947 | 10 | DCP-2601, run 26-036 | 253 / 248 | Release: new lots | 33 |
| IHC-26-10 | 2026-03-26 | Ki-67, KI-4529, PX-88947 | 16 | DCP-2602, run 26-038 | 253 / 245 | Release: new lots | 34 |
| IHC-26-10 | 2026-03-26 | CD3, CD-2140, PX-88947 | 10 | DCP-2601, run 26-036 | 261 / 256 | Release: new lots | 35 |
|   |   | Slides held | 134 |   |   |   |   |
|   |   | Slides released | 344 |   |   |   |   |
| All ten batches met the written rule (H-score 150 or above). The rule has no check against earlier batches, so a loss of one third passed. No correction factor is proposed: the loss may differ between weak and strong tissue. |   |   |   |   |   |   |   |
| C. Runs made with wax above the limit (2 February 09:40 to 16 March 09:35) |   |   |   |   |   |   |   |
| Study | Runs | Run numbers | Cassettes | Grade 4 / grade 3 |   |   |   |
| DCP-2511 | 3 | 26-025, 26-029, 26-035 | 192 | 2 / 1 |   |   |   |
| DCP-2601 | 4 | 26-016, 26-017, 26-022, 26-036 | 294 | 3 / 1 |   |   |   |

… (20 more rows in the original file)

**Sheet: Service calendar**

| Service calendar, 13 April to 29 May 2026 |   |   |   |   |
|---|---|---|---|---|
| A plan, not a record of work done. Visit dates need Mr. Bowman's confirmation and, for CR-01 and TP-01, the Director's deviation. |   |   |   |   |
| A. Outside service |   |   |   |   |
| Visit | Work | Time and fit | Why this day | Conditions |
| Thu 16 April | MT-01 (1.5 h), MT-02 (1.5 h), ST-01 (2.0 h); then check TP-01 line 3 (up to 2.0 h) | 7.0 of 7.0 h. MT window 23 March to 22 May; ST window 6 April to 5 June. All inside. | CR-01 is cutting DCP-2604 until its 14-day limit on 17 April, so it cannot be serviced. The TP-01 seal kit has not arrived. MT and ST are not needed for booked work that day. | Ask Mr. Bowman to accept the line 3 check; it was not in his list. It is treated as a repair, so a control run follows that night (EQ-004, 8.3). |
| Tue 5 May | CR-01 (3.5 h) | 3.5 of 7.0 h. Window closed 3 May: 2 days outside. | First visit that does not stop DCP-2604. Off 4 May, serviced 5 May, settling 6 May, back 7 May, before cutting on 11 to 13 May. TP-01 cannot be done: a control run that night would be read at noon on 6 May, an hour after the DCP-2606 fixation limit of 11:00. | Deviation signed before 3 May. No one is to work on TP-01 that day. |
| Wed 20 May | TP-01 (5.0 h) | 5.0 of 7.0 h. Window closes 8 May: 12 days outside. | Seal kit in hand from 29 April. DCP-2606 will be through the processor and no run is booked. Control run that night; H&amp;E read by noon on 21 May. | Deviation signed before 8 May. No tissue in TP-01 after 07:30 that day. |
| OV-01 thermostat (1.0 h): not booked. Mr. Bowman needs the three-day plan and the answer on the thermostat by noon on Wednesday 15 April. |   |   |   |   |
| B. Day by day |   |   |   |   |
| Date | Study work already booked | Outside service and equipment out of use | Checks, care and actions | Control points |
| 2026-04-13 | DCP-2604: cryosections, 8 blocks (CR-01) |   | Weekly: TH-01 on TP-01, EC-01, WB-01, WB-02, OV-01, CR-01. Clean and oil MT-01, MT-02; ST-01 wash stations; TP-01 wipe-down and warm-water flush; EC-01 trays. Monthly, if not yet done in April: TH-01 ice point, BL-01 weights. Download DL-01 and the TP-01 runs since 31 March. Rotate TP-01 reagents. … | TP-01 overnight with control tissue only. BL-01 tagged out for study work. |
| 2026-04-14 | DCP-2604: cryosections, 8 blocks (CR-01) |   | Read station 3 from last night's run. Control sections read by noon. | 80 s or less: good. Above 80 s: no study tissue. |
| 2026-04-15 | DCP-2604: cryosections, 8 blocks (CR-01) |   | Record and memorandum to Dr. Coleman. Confirm dates with Mr. Bowman. Order the secondary and CD68. Begin DCP-2601 recuts once Dr. Berry agrees. | NOON: answer due to Mr. Bowman. |
| 2026-04-16 | DCP-2604: cryosections, 8 blocks (CR-01) | L. BOWMAN: MT-01 08:30, MT-02 10:00, ST-01 11:30, TP-01 line 3 13:30 to 15:30. Each is out of use in its slot. | ST-01: control slide after service, before study slides. DCP-2601 recuts on the microtome not in service. TP-01 control run, Program A, about 17:00. | Written notices to Dr. Berry and Mr. Graham sent. |
| 2026-04-17 | DCP-2604: cryosections, 8 blocks (CR-01). Last day allowed (14 days) |   | DCP-2601 IHC repeat 1: 52 slides (replaces batch 05). New secondary on site. | NOON: control H&amp;E read. TP-01 cleared for DCP-2605, or the runs move. |
| 2026-04-20 | DCP-2605: Program A run, about 80 cassettes (TP-01). DCP-2604 staining week |   | Weekly: TH-01 on TP-01, EC-01, WB-01, WB-02, OV-01, CR-01. Clean and oil MT-01, MT-02; ST-01 wash stations; TP-01 wipe-down and warm-water flush; EC-01 trays. Flush before the evening run. DCP-2601 IHC repeat 2: 44 slides (replaces batch 07). | Stain CTL-F with the new secondary first. Read station 3 after each run. |
| 2026-04-21 | DCP-2605: Program A run, about 80 cassettes (TP-01) | CR-01 out of use for defrost | CR-01 April defrost and decontamination (cutting is finished). |   |
| 2026-04-22 | DCP-2605: Program A run, about 80 cassettes (TP-01) |   | DCP-2601 repeat scores complete. Blocks of 26-029 and 26-030 checked. | MT service due date (done 16 April). |
| 2026-04-23 | DCP-2605: Program A run, about 80 cassettes (TP-01) |   | Quality Assurance check of the DCP-2601 repeats. |   |
| 2026-04-24 | DCP-2601: final slides, blocks and IHC scores ship |   | BL-01 calibration visit, target. | Ship the IHC scores and the four held block sets only if the repeats are accepted. |
| 2026-04-27 | DCP-2605: sectioning and H&amp;E (MT-01, MT-02, ST-01) |   | Weekly: TH-01 on TP-01, EC-01, WB-01, WB-02, OV-01, CR-01. Clean and oil MT-01, MT-02; ST-01 wash stations; TP-01 wipe-down and warm-water flush; EC-01 trays. | Audit papers ready. |
| 2026-04-28 | TAMARACK AUDIT. DCP-2605: sectioning and H&amp;E (MT-01, MT-02, ST-01) |   |   |   |
| 2026-04-29 | DCP-2605: sectioning and H&amp;E (MT-01, MT-02, ST-01) |   | Mr. Bowman confirms the seal kit has arrived. |   |
| 2026-04-30 | DCP-2605: sectioning and H&amp;E (MT-01, MT-02, ST-01) | FH-01: repair and resurvey complete, latest | DL-01 April download and review. April highest fill time. | Q1 record due (EQ-004, 10.2). |
| 2026-05-01 | DCP-2605: sectioning and H&amp;E (MT-01, MT-02, ST-01) |   | Rotate TP-01 reagents, so DCP-2606 has fresh reagents. CR-01 emptied. | CR-01 deviation must be signed (window closes Sunday 3 May). TP-01 go or no-go for DCP-2606: station 3 at 80 s or less. |
| 2026-05-04 | DCP-2606: necropsy; all tissue in formalin by 11:00 (FH-01) | CR-01 OFF from 08:30, empty | Weekly: TH-01 on TP-01, EC-01, WB-01, WB-02, OV-01, CR-01. Clean and oil MT-01, MT-02; ST-01 wash stations; TP-01 wipe-down and warm-water flush; EC-01 trays. Check CR-01 before shutdown. TH-01 ice point. BL-01 weights. | FH-01 must meet 100/70 fpm. |
| 2026-05-05 | DCP-2606: Program A run, 92 cassettes, 17:00 (TP-01) | L. BOWMAN: CR-01, 08:30 to 12:00. CR-01 out of use. | CR-01 May decontamination while warm. | No work on TP-01. Start the run between 11:00 today and 11:00 tomorrow (24 to 48 h in formalin). |
| 2026-05-06 |   | CR-01 settling all day. Out of use. | Unload DCP-2606. Read station 3. | ST-01 due date (done 16 April). |
| 2026-05-07 |   | CR-01 back after its checks | CR-01: TH-01 temperature and trial section (EQ-004, 8.4). DCP-2602 IHC repeat: 38 slides, if Mr. Graham agrees. |   |
| 2026-05-08 | DCP-2604: second set of blocks frozen |   |   | TP-01 deviation must be signed (window closes today). |
| 2026-05-11 | DCP-2604: second set of cryosections (CR-01; operator booked these three days only) |   | Weekly: TH-01 on TP-01, EC-01, WB-01, WB-02, OV-01, CR-01. Clean and oil MT-01, MT-02; ST-01 wash stations; TP-01 wipe-down and warm-water flush; EC-01 trays. |   |
| 2026-05-12 | DCP-2604: second set of cryosections (CR-01; operator booked these three days only) |   |   |   |
| 2026-05-13 | DCP-2604: second set of cryosections (CR-01; operator booked these three days only) |   | New CD68 lot verified on tonsil control. |   |
| 2026-05-14 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   |   |   |
| 2026-05-15 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   |   |   |
| 2026-05-18 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   | Weekly: TH-01 on TP-01, EC-01, WB-01, WB-02, OV-01, CR-01. Clean and oil MT-01, MT-02; ST-01 wash stations; TP-01 wipe-down and warm-water flush; EC-01 trays. |   |
| 2026-05-19 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   | Last TP-01 run before service must end by 07:30 tomorrow. |   |
| 2026-05-20 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) | L. BOWMAN: TP-01 annual service, 08:30 to 13:30. TP-01 out of use. | Rotate reagents. TP-01 control run, Program A, about 17:00. | Control tissue only. |
| 2026-05-21 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) | TP-01 out of use until cleared | Control H&amp;E read by noon (EQ-004, 8.3). | TP-01 back in use if accepted. |
| 2026-05-22 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   |   | Last day for DCP-2604 second set (14 days). MT window closes (done 16 April). |
| 2026-05-25 | Memorial Day. Assumed closed; confirm against the posted holidays. |   |   |   |
| 2026-05-26 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   | Weekly: TH-01 on TP-01, EC-01, WB-01, WB-02, OV-01, CR-01. Clean and oil MT-01, MT-02; ST-01 wash stations; TP-01 wipe-down and warm-water flush; EC-01 trays. First working day of the week. |   |
| 2026-05-27 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   |   |   |
| 2026-05-28 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   |   |   |
| 2026-05-29 | DCP-2606: sectioning, H&amp;E and IHC (MT-01, MT-02, ST-01) |   | DL-01 May download and review. May highest fill time. |   |
| Every day | Displays of FZ-01, RF-01 and CR-01 (opening reading, even if it is wrong); TP-01 reagent levels, run count and station 3 fill time; ST-01 H&amp;E control slide. A count of 8 runs means change the reagents that day. |   |   |   |

**Sheet: Logger event data**

| DL-01 readings, 14 February 18:00 to 17 February 12:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Copied unchanged from the export, with local time added. Shaded: outside the EQ-004 limit for that unit. |   |   |   |   |   |   |
| UTC time as exported | Local time | Ch 1, FZ-01 | Ch 2, RF-01 | Ch 3, CR-01 | Ch 4, OV-01 | Export line |
| 2026-02-15T02:00:00Z | 2026-02-14 18:00 | -78.6 | 4.5 | -20.1 | 60.3 | 4301 |
| 2026-02-15T02:15:00Z | 2026-02-14 18:15 | -80 | 4.9 | -20.4 | 60.2 | 4302 |
| 2026-02-15T02:30:00Z | 2026-02-14 18:30 | -80.9 | 4.5 | -20.6 | 59.9 | 4303 |
| 2026-02-15T02:45:00Z | 2026-02-14 18:45 | -79.5 | 3.7 | -20.4 | 59.9 | 4304 |
| 2026-02-15T03:00:00Z | 2026-02-14 19:00 | -79.1 | 3.9 | -20 | 60 | 4305 |
| 2026-02-15T03:15:00Z | 2026-02-14 19:15 | -78.7 | 4.7 | -19.6 | 60.2 | 4306 |
| 2026-02-15T03:30:00Z | 2026-02-14 19:30 | -79.5 | 5 | -19.7 | 60.3 | 4307 |
| 2026-02-15T03:45:00Z | 2026-02-14 19:45 | -80.8 | 4.1 | -19.9 | 60.3 | 4308 |
| 2026-02-15T04:00:00Z | 2026-02-14 20:00 | -80 | 3.7 | -20.3 | 60 | 4309 |
| 2026-02-15T04:15:00Z | 2026-02-14 20:15 | -78.6 | 4.3 | -20.7 | 59.9 | 4310 |
| 2026-02-15T04:30:00Z | 2026-02-14 20:30 | -78.7 | 4.9 | -20.6 | 59.9 | 4311 |
| 2026-02-15T04:45:00Z | 2026-02-14 20:45 | -79.7 | 4.7 | -20.3 | 60.1 | 4312 |
| 2026-02-15T05:00:00Z | 2026-02-14 21:00 | -80.8 | 4.1 | -20 | 60.4 | 4313 |
| 2026-02-15T05:15:00Z | 2026-02-14 21:15 | -80.7 | 3.6 | -19.9 | 60.3 | 4314 |
| 2026-02-15T05:30:00Z | 2026-02-14 21:30 | -78.9 | 4.3 | -20 | 60 | 4315 |
| 2026-02-15T05:45:00Z | 2026-02-14 21:45 | -79.4 | 4.4 | -19.6 | 58.9 | 4316 |
| 2026-02-15T06:00:00Z | 2026-02-14 22:00 | -78.2 | 4.6 | -18.7 | 55.4 | 4317 |
| 2026-02-15T06:15:00Z | 2026-02-14 22:15 | -77.2 | 5.1 | -17.6 | 52.4 | 4318 |
| 2026-02-15T06:30:00Z | 2026-02-14 22:30 | -76.1 | 5.5 | -16.7 | 49.4 | 4319 |
| 2026-02-15T06:45:00Z | 2026-02-14 22:45 | -74.9 | 5.7 | -15.6 | 47 | 4320 |
| 2026-02-15T07:00:00Z | 2026-02-14 23:00 | -73.8 | 6.2 | -14.9 | 44.7 | 4321 |
| 2026-02-15T07:15:00Z | 2026-02-14 23:15 | -72.9 | 6.5 | -13.6 | 42.6 | 4322 |
| 2026-02-15T07:30:00Z | 2026-02-14 23:30 | -71.6 | 6.7 | -12.7 | 40.8 | 4323 |

… (the rest is in the original file)

## Memo\_Dr\_Coleman\_2026-04-15.docx

[Open the file](output/Memo_Dr_Coleman_2026-04-15.docx) · Word document, 42 KB

Dry Creek Preclinical Histology, LLC

**MEMORANDUM**

**To:** Dr. Marilyn Coleman, Laboratory Director

**From:** Senior Histotechnologist

**Copy:** Victoria Rogers, Quality Assurance

**Date:** April 15, 2026

**Subject:** Equipment condition after the first quarter, and decisions needed

Twelve of the sixteen items are fit for normal use. The processor (TP-01), the fume hood (FH-01) and the balance (BL-01) need action first. The standby thermometer (TH-02) is fit for cold readings only. **134 immunohistochemistry (IHC) slides in DCP-2601 and DCP-2602 were stained with reagents that had been frozen, and their scores should not be used.** The drying oven is sound; please do not buy the thermostat. Mr. Bowman needs our answer **by noon today**.

#### 1. Decisions for you

|                | **Recommendation**                                                                                                                                                                                                                                                                                | **Needed by**                        |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| **Release**    | OV-01 to use. H&E from all runs except 26-029 and 26-030, with the wax deviation stated. The 344 IHC slides in batches 01 to 04 and 08 to 10.                                                                                                                                                     | Today                                |
| **Hold**       | TP-01 from study tissue until station 3 is cleared. BL-01 from study weighing. FH-01, except under the limit in section 4. The 134 IHC scores, and the DCP-2601 blocks needed to repeat them. H&E from 26-029 (74 cassettes) and 26-030 (70). Five reagent lots in RF-01.                         | Today                                |
| **Buy**        | Fluorescent secondary for DCP-2604; CD68 for DCP-2606; more Ki-67, CD3 and polymer if stock will not cover 134 repeats. FH-01 repair and resurvey. BL-01 calibration. Up to 2 hours of Mr. Bowman's time on TP-01 line 3 (about \$330 at his February rate). Other prices are still to be quoted. | Today                                |
| **Do not buy** | OV-01 thermostat, \$1,850, not returnable.                                                                                                                                                                                                                                                        | **Noon today**                       |
| **Sign**       | Two service deviations (EQ-004, 3.4): CR-01 on May 5, 2 days past its window; TP-01 on May 20, 12 days past. The windows close May 3 and May 8.                                                                                                                                                   | Today; no later than May 1 and May 8 |

**Answer to Mr. Bowman.** April 16: MT-01, MT-02, ST-01 (5.0 h), then TP-01 line 3 (up to 2.0 h). May 5: CR-01 (3.5 h). May 20: TP-01 (5.0 h). No thermostat. With the study dates already booked, TP-01 fits only on May 20 and CR-01 only on May 5. On April 16 the cryostat is cutting DCP-2604, whose 14-day limit ends April 17, and the TP-01 seal kit does not arrive until April 29. On May 5 TP-01 must take the DCP-2606 tissue: after a service, the control run could not be read before noon on May 6, and the 48-hour fixation limit falls at 11:00. The two cannot share May 20, because together they need 8.5 hours and he has 7.

#### 2. Condition of each item

| **Item**            | **Condition**  | **Why**                                                                                                                                                                                                                                                                                            |
|---------------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TP-01 processor     | **Restrict**   | Station 3 fill time rose from 57 to 101 s in the quarter; the controller aborts at 120 s. The trend reaches 120 s about May 2. The weekly warm-water flush was last recorded January 9; the form in use since January 12 has no line for it. The February 26 repair fixed the pump, not this line. |
| FH-01 hood          | **Restrict**   | Average 88 fpm, lowest point 66, down 15% in a year. The certificate passes it on a company standard. California requires an average of 100 and no point below 70 (Title 8, section 5154.1).                                                                                                       |
| BL-01 balance       | **Tag out**    | Calibration was due March 3 and the visit was cancelled. The window closed April 2 with no deviation. Check weights passed in all three months.                                                                                                                                                    |
| OV-01 oven          | **Release**    | Held 59.7 to 60.5 °C all quarter, apart from the February power loss. It was tagged out on false readings from TH-01.                                                                                                                                                                              |
| TH-01 reference     | Fit            | Read 2.6 °C low at 60 °C when calibrated March 23. Adjusted; in use again since March 30.                                                                                                                                                                                                          |
| TH-02 standby       | Fit, cold only | Certified from -30 to 25 °C only.                                                                                                                                                                                                                                                                  |
| CR-01 cryostat      | Fit            | In limits. Service was due April 3; window to May 3. No February defrost is recorded, and the logger shows no warm-up on the two that are (January 29, March 26).                                                                                                                                  |
| RF-01 refrigerator  | Fit            | In limits since February 17. Five lots inside were frozen (section 3).                                                                                                                                                                                                                             |
| FZ-01 freezer       | Fit            | In limits since February 15.                                                                                                                                                                                                                                                                       |
| WB-02 bath          | Fit            | In limits at dial 5 since March 16. Ran at about 47.8 °C (limit 47.0) from February 9.                                                                                                                                                                                                             |
| MT-01, MT-02, ST-01 | Fit            | Service April 16, inside the window for all three.                                                                                                                                                                                                                                                 |
| EC-01, WB-01, DL-01 | Fit            | In limits; DL-01 in calibration to August 12. Its monthly review was never recorded.                                                                                                                                                                                                               |

#### 3. Study material affected

**Frozen reagents.** The logger shows a power loss of about 6 hours on the night of February 14. RF-01 rose to 11.1 °C, then stayed below 0 °C for 50 hours, until February 17. The next three IHC batches (05, 06, 07) lost about one third of their signal: the tonsil control fell from about 251 to 168 for Ki-67 and from 260 to 181 for CD3. New lots restored it. All three batches passed because the rule asks only for 150 or more.

| **Study (director)**        | **Affected**                                                                                                                                  | **Recommendation**                                                                                               |
|-----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| DCP-2601 (Berry)            | 96 IHC slides from runs 26-008, 010, 013, 022. Ships April 24.                                                                                | Hold and repeat with new lots by April 22. If late, ship the H&E and send the scores and these blocks afterward. |
| DCP-2602 (Graham)           | 38 IHC slides from runs 26-018 and 019.                                                                                                       | Hold and repeat May 7.                                                                                           |
| DCP-2602 (Graham)           | 28 frozen synovium blocks, above -60 °C for 3 hours on February 15 (warmest -54.4 °C). Shipped to the sponsor March 11; no notice is on file. | Tell Mr. Graham in writing. He decides on use.                                                                   |
| DCP-2601 (Berry)            | 36 frozen liver blocks, same event.                                                                                                           | Retain. Tell Dr. Berry in writing.                                                                               |
| DCP-2511, 2601, 2602, 2603  | H&E from 22 runs (1,480 cassettes), February 2 to March 16. Wax at about 61.5 °C, limit 60.5, after the set point was raised to suit TH-01.   | Release with the deviation stated, except 26-029 and 26-030. All were graded 3 or 4.                             |
| DCP-2511, DCP-2602 (Graham) | Runs 26-029 and 26-030. Reagents on their 12th and 13th runs (maximum 10). Some blocks soft in the center.                                    | Hold until the soft blocks are checked, April 22.                                                                |
| DCP-2604, DCP-2606 (Berry)  | Unused secondary FS-3071 and CD68 CE-6610 were in RF-01.                                                                                      | Do not use. Replace before April 20 and May 14.                                                                  |

Run 26-028 (DCP-2602, 88 cassettes) was loaded the evening of the pump repair, without the control run EQ-004 requires, and was also the 11th on its reagents. Its H&E was graded 4 and its Ki-67 was normal, so I recommend release with both deviations stated. Slides floated on WB-02 from February 9 to March 16 cannot be traced, because the bench is not recorded; no H&E comment mentions over-stretching, so I recommend no hold. The DCP-2512, DCP-2603 and DCP-2604 frozen blocks were not in FZ-01 during the excursion.

#### 4. Actions

| **By**   | **Action**                                                                                                                                                                                          | **Who**                                         |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| April 15 | Confirm the three dates to Mr. Bowman and decline the thermostat. Order secondary and CD68. Take the five lots out of RF-01. Tag BL-01; untag OV-01 after one TH-01 check.                          | Senior Histotechnologist; H. Sanchez; M. Pruitt |
| April 16 | Written notice to Dr. Berry and Mr. Graham; their agreement to the repeats. Repeats to pass only if the tonsil control is within 15% of its earlier average (Ki-67 at least 213, CD3 at least 221). | Senior Histotechnologist; V. Rogers             |
| April 17 | TP-01: flushed, line 3 checked, control run read by noon. Study tissue returns only if station 3 fills in 80 s or less. If not, the DCP-2605 runs of April 20 to 23 move.                           | H. Sanchez; L. Bowman                           |
| April 17 | Form EQ-F-11: restore the flush; add the logger review and a monthly 60 °C check of TH-01, which the ice point cannot replace. Write up the excursions (EQ-F-15) and past deviations.               | Senior Histotechnologist; V. Rogers to review   |
| April 22 | DCP-2601 repeats scored (52 slides April 17, 44 slides April 20).                                                                                                                                   | H. Sanchez; Dr. Berry                           |
| April 24 | BL-01 calibrated, or a firm date in hand for the auditor. List any study weighing since April 2.                                                                                                    | J. Nichols; M. Pruitt                           |
| April 30 | FH-01: belt and roof termination inspected, hood resurveyed to 100/70, before the May 4 necropsy. Until then, sash at 15 in or lower, once a reading at that height meets 100/70.                   | Dr. Coleman to approve; J. Nichols to book      |
| May 1    | Quotation for a call-out alarm on FZ-01 and RF-01. Both excursions ran through a closed weekend unseen.                                                                                             | Senior Histotechnologist                        |
| May 1    | Written fallback for DCP-2606 if TP-01 is not fit on May 5. It is our only processor.                                                                                                               | Dr. Berry; Senior Histotechnologist             |

#### 5. Where I have relied on judgment

- **TH-01 failed on about January 29.** It was dropped that day. It matched the logger in OV-01 to within 0.3 °C before, and read 2.4 to 2.7 °C low on every check after. The calibration laboratory found no damage, so the drop is the likely cause, not a proven one.

- **Freezing caused the IHC loss.** One set of blocks (26-008) scored 240 before and 162 after. Blocks processed in the same warm wax scored normally with new lots. I advise repeating, not correcting, the scores, because weak and strong tissue may not lose signal equally.

- **The frozen blocks are probably sound.** They stayed more than 50 °C below freezing. The study directors must make that decision.

- **Servicing TP-01 late is the lesser risk.** Taking it out on May 5 would endanger tissue that cannot be replaced. The flush, the line 3 check and a fill time read after every run cover the 12 days.

- **The wax deviation is acceptable.** It was 1 °C, and grade 3 was no more common during it (4 of 22 runs) than outside it (4 of 22).

- **TH-02 readings of March 16 and 23 can stand.** They were taken above its certified range, but they agree with the logger at 60 °C to within 0.1 °C and with TH-01 after its adjustment.

- **The limits of 80 seconds for station 3 and 15% for the tonsil control are mine.** No healthy station exceeded 79 s. The May 2 forecast assumes the first-quarter pace of work.

- **The California hood figures are from my own knowledge.** Please have them confirmed. At 15 in of sash, the surveyed flow calculates to about 106 fpm; only a reading will prove it.

**Limits.** I had no processor, logger or check records after March 31, and no EQ-F-14 or EQ-F-15 forms. Of 484 scheduled tasks, 34 have no record; I have left them blank. Every entry and its source is in the workbook, Equipment_Record_2026-Q1.xlsx.
