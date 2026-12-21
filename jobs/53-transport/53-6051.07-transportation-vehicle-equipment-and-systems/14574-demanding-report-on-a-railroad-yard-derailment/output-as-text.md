# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR26-07\_Calculations.xlsx

[Open the file](output/DR26-07_Calculations.xlsx) · Excel workbook, 157 KB

**Sheet: Index**

| DR26-07 calculation workbook |   |   |
|---|---|---|
| North Lead derailment, Train Y-207, 2 September 2026. Goes with the DR26-07 investigation report (SP-14 section 3). |   |   |
| Reading it | Blue figures are typed from a source. Black figures are formulas. Yellow cells feed the report. Start at Figures: it lists every calculated figure in the report with a link to the cell it comes from. Stations are in feet, shown as 11+24.0. Gage is in inches, shown as fractions. |   |
| Sheet | What it does | Source |
| Figures | Every calculated figure in the report, live, with its cell |   |
| Limits | Every federal or company limit used, with citation | 01; 49 CFR |
| Speed | Clock, wheel correction, first wheel off, emergency, stop, brake test | 04, 06, 07 |
| Recorder | Full recorder download with time, speed and position worked out each second | 04 |
| Train | Train list, positions, tonnage, hazardous material and placards | 05 |
| Wheels | Position of each axle and the gage each wheelset needs to fall in | 05, 06 |
| Gage | 2 September gage with movement added, crosslevel | 02 |
| Ties | 36 ties tested, good ties per 39 ft | 02 |
| Inspections | June to August readings | 08 |
| Rest | Final rest and marks | 02, 03 |
| Equipment | Wheels, side bearings, springs and placards against limits | 05, 06 |
| Release | 5 September gage check with movement added | 10 |
| Damage | Ledger sorted for the FRA form | 11 |
| FRA | Entries for FRA F 6180.54 | All |
| Checks | Totals and closures |   |
| Source no. | File |   |
| 01 | 01\_TT9\_North\_Lead\_extract.pdf |   |
| 02 | 02\_DR26-07\_track\_notes.xlsx |   |
| 03 | 03\_field\_sketch\_090226.png |   |
| 04 | 04\_BBGT2031\_recorder\_090226.csv |   |
| 05 | 05\_Y207\_train\_list\_090226.csv |   |
| 06 | 06\_Mechanical\_DR26-07.pdf |   |
| 07 | 07\_Statements\_and\_trainmaster\_log.pdf |   |
| 08 | 08\_Track\_inspections\_Jun-Aug\_2026.pdf |   |
| 09 | 09\_Pena\_memo\_090826.docx |   |
| 10 | 10\_N\_Lead\_release\_090526.xlsx |   |
| 11 | 11\_DR26-07\_cost\_ledger.xlsx |   |
| 12 | 12\_SP-14\_accident\_reports.docx |   |
| Assumption | What was assumed | Effect |
| Start | The lead coupler was at 2+15, the departure board, when the train started (SI-5 and the engineer). | The corrected distance then lands within 1 ft of the taped stop, which supports it. |
| Movement | Plate slide (2 Sep) and dial movement (5 Sep) at each rail are outward and are added in full to gage. | Plate slide is the widest movement the tie records. It includes the derailment train. |
| Wheel sides | L and R are as seen from the B end facing the A end. | Fits the marks: the L wheels of SHPX 464902 are scored and ran inside the west rail. |
| No slack | Cars 1 to 14 ran at list length behind the lead coupler. | Taped positions at rest agree to 0.1 ft. |

**Sheet: Figures**

| Figures in the report, and where each comes from |   |   |   |   |   |
|---|---|---|---|---|---|
| Each value is live. Follow the cell in column D to its working, then to the blue source data. |   |   |   |   |   |
| No. | Figure | Value | From | In the report | Rounding or note |
| 1 | Recorder clock slow by | 01:02 | Speed!C7 | 2.5 |   |
| 2 | Wheel size factor | 0.9219 | Speed!C11 | 2.5 |   |
| 3 | Calculated stop less taped stop (ft) | -0.15 | Speed!C20 | 2.5 | Report says within 1 ft |
| 4 | Same without the correction (ft) | 183.6 | Speed!C21 | 2.5 |   |
| 5 | First movement | 03:15 | Speed!C53 | 2.4 |   |
| 6 | Lead coupler at first wheel off | 2076.32 | Speed!C26 | 2.5 |   |
| 7 | Axle 2 behind lead coupler (ft) | 952.325 | Speed!C25 | 2.5 |   |
| 8 | First wheel off, time | 03:18 | Speed!C29 | Page 1, 2.4, 2.5, FRA page | 03:18:02 |
| 9 | Recorded speed at that moment | 10.5 | Speed!C30 | 2.5 |   |
| 10 | Corrected speed at that moment | 9.6797 | Speed!C31 | Page 1, 2.5, FRA page | 9.7 |
| 11 | Highest speed recorded | 10.6 | Speed!C40 | 3.3 |   |
| 12 | Highest speed corrected | 9.7719 | Speed!C41 | Page 1, 3.3, 4.3 | 9.8 |
| 13 | Tractive effort before (klbf) | 20.42 | Speed!C36 | 2.5 |   |
| 14 | Tractive effort, highest before emergency (klbf) | 38.5 | Speed!C38 | 2.5 |   |
| 15 | Axle 2 at switch points, time | 03:18 | Speed!C48 | 2.4, 2.5 |   |
| 16 | Emergency, time | 03:18 | Speed!C50 | 2.4 |   |
| 17 | First wheel off to emergency (s) | 7.5957 | Speed!C52 | 2.5 | About 8 |
| 18 | Stop, time | 03:18 | Speed!C55 | 2.4 |   |
| 19 | Emergency to stop (s) | 30 | Speed!C56 | 2.4 |   |
| 20 | CRGX 18517 axle 3 at first mark (sta) | 940.8 | Speed!C59 | 4.3 |   |
| 21 | Short of the first mark (ft) | 183.2 | Speed!C60 | Page 1, 4.3 |   |
| 22 | CRGX 18517 leading coupler at emergency, at most | 1095.82 | Speed!C61 | 4.3 |   |
| 23 | Short of the first mark at emergency, at least (ft) | 28.1806 | Speed!C62 | 4.3 |   |
| 24 | CRGX 18517 axle 3 position at rest | 1198.64 | Rest!C20 | 4.3 |   |
| 25 | Short of M6 by (ft) | 23.36 | Rest!C21 | 4.3 |   |
| 26 | M6 north of first mark (ft) | 98 | Rest!C33 | 4.3 |   |
| 27 | SHPX 464902 axle 2 at rest | 1431.12 | Rest!C19 | 2.5 |   |
| 28 | Widest gage south of and at 11+24, empty | 57.875 | Gage!C28 | 3.1, 4.3 |   |
| 29 | Gage at 11+24 under load | 59.875 | Gage!H19 | Page 1, 3.1, 4.1 |   |
| 30 | Over the limit by | 1.625 | Gage!C30 | Page 1, 3.1 |   |
| 31 | First station over the limit | 1077.5 | Gage!C31 | 3.1 |   |
| 32 | Length over the limit (ft) | 46.5 | Gage!C32 | 3.1 |   |
| 33 | Gage needed, SHPX 464902 axle 2 | 59.7812 | Wheels!P11 | 2.5, 4.1 |   |
| 34 | Gage needed, CRGX 18517 axle 3 | 59.6562 | Wheels!P23 | 4.3 |   |
| 35 | Gage needed, SHPX 464902 axle 1 | 59.9688 | Wheels!P12 | 2.5 |   |
| 36 | Margin for axle 2 at the legal limit | 1.5312 | Wheels!J39 | 4.1 | About 1-1/2 in |
| 37 | Gage under load, 12 August | 58.5 | Inspections!F7 | Page 1, 3.1 |   |
| 38 | Over the limit by, 12 August | 0.25 | Inspections!H7 | 3.1 |   |
| 39 | Bad ties of 36 | 25 | Ties!C43 | 3.1, 4.1 |   |
| 40 | Good ties in the 39 ft to 11+24 | 4 | Ties!C44 | 3.1 |   |
| 41 | Bad ties in a row to 11+24 | 20 | Ties!C48 | 3.1, 4.1 |   |
| 42 | First tie in that run | 1093.1 | Ties!C49 | 3.1 |   |
| 43 | Largest crosslevel, empty | 1.625 | Gage!C34 | 3.1 |   |
| 44 | Largest crosslevel under load | 1.875 | Gage!C35 | 3.1 |   |
| 45 | Largest crosslevel difference within 62 ft | 1 | Gage!C36 | 3.1 |   |
| 46 | 5 Sep: widest gage under load | 58.375 | Release!C38 | Page 1, 6.2 |   |
| 47 | 5 Sep: where | 1356.5 | Release!C39 | Page 1, 6.2 |   |
| 48 | 5 Sep: stations over the limit | 3 | Release!C40 | Page 1, 6.2 |   |
| 49 | 5 Sep: first station over | 1341 | Release!C41 | Page 1, 6.2 |   |
| 50 | 5 Sep: last station over | 1372 | Release!C42 | Page 1, 6.2 |   |
| 51 | 5 Sep: widest under load in the work limits | 57.125 | Release!C44 | 6.2 |   |
| 52 | Brake test reduction (psi) | 21 | Speed!C66 | 3.3 |   |
| 53 | Hours on duty | 7.8007 | Speed!C71 | 3.4 |   |
| 54 | Balance speed (mph) | 13.3631 | Speed!C76 | 3.3 |   |
| 55 | Cars required to be placarded | 7 | Train!C49 | 3.3, 5 |   |
| 56 | Trailing tons | 2928 | Train!C44 | 2.1, FRA page |   |
| 57 | Equipment damage | 44960 | Damage!I31 | FRA page |   |

… (3 more rows in the original file)

**Sheet: Limits**

| Limits used, with citations |   |   |   |   |   |
|---|---|---|---|---|---|
| Every limit the report tests against. Other sheets point here. 49 CFR text is not in the DR26-07 folder; citations are from working knowledge of the rule and should be checked against the current eCFR. |   |   |   |   |   |
| Ref | Limit | Value | Unit | Citation | How it is used |
| L1 | Gage, excepted track, maximum | 58.25 | in | 49 CFR 213.4(e)(4) | North Lead 4+00 to 12+00 (timetable Table 11-A, EXC). The first mark, 11+24, is in this segment. |
| L2 | Gage, Class 1, maximum | 58 | in | 49 CFR 213.53(b) | North Lead 0+00 to 4+00 and 12+00 to 28+00. |
| L3 | Rail movement under load is added to gage taken with the track empty | added |   | 49 CFR 213.13 | Subpart A, so it applies to excepted track as well as Class 1. |
| L4 | North Lead, station where EXC ends and Class 1 starts going north | 1200 | sta | Timetable 9, Table 11-A | Picks which gage limit applies. |
| L5 | Speed, North Lead, maximum | 10 | mph | 49 CFR 213.4(e)(1) (EXC); 213.9(a) (Class 1); timetable Table 11-A and SI-6 | Applies over the whole lead. |
| L6 | Cars required to be placarded, one freight train on excepted track, maximum | 5 | cars | 49 CFR 213.4(e)(3) | SI-4 makes a North Lead transfer a train. |
| L7 | Tie plate cut, share of tie thickness, beyond which a tie does not count | 0.4 |   | 49 CFR 213.109(c)(4) | Class 1 to 5 tie rule. Does not bind excepted track; used as a yardstick. |
| L8 | Tie thickness (7 x 9 ties) | 7 | in | Track notes, Tie count sheet, line 2 | Gives a plate cut limit of 2.8 in. |
| L9 | Lateral movement of plate on tie at which a tie does not count | 0.5 | in | 49 CFR 213.109(c)(3) | As above. |
| L10 | Good ties in any 39 ft, Class 1, curve over 2 degrees, minimum | 6 | ties | 49 CFR 213.109(b)(4) | As above. The curve is 8 degrees. |
| L11 | Crosslevel deviation, and difference within 62 ft, Class 1 | 3 | in | 49 CFR 213.63 | Does not bind excepted track (Subpart C); used as a yardstick. |
| L12 | Alinement, 62 ft cord mid-ordinate deviation, curve, Class 1 | 5 | in | 49 CFR 213.55 | As above. |
| L13 | Guard check gage, Class 1, minimum | 54.125 | in | 49 CFR 213.143 | Track 7 switch, 12+18, is in Class 1 track. |
| L14 | Inspection, track other than main and sidings: each month, days apart at least | 20 | days | 49 CFR 213.233(c); switches 213.235 | 213.4(c) applies the Class 1 frequency to excepted track. |
| L15 | Flange thickness, defective at or below | 0.875 | in | 49 CFR 215.103(a) | Measured 3/8 in above the tread. |
| L16 | Flange height, defective at or above | 1.5 | in | 49 CFR 215.103(b) |   |
| L17 | Rim thickness, defective at or below | 0.6875 | in | 49 CFR 215.103(c) |   |
| L18 | Side bearing clearance, total one end or diagonally, defective above | 0.75 | in | 49 CFR 215.119(c)(3), (4) |   |
| L19 | Outer springs broken or missing in one cluster, defective above | 1 | springs | 49 CFR 215.119(d)(3) |   |
| L20 | Brake pipe reduction, transfer train test, minimum | 15 | psi | 49 CFR 232.215(a); timetable SI-4 |   |
| L21 | Train crew time on duty, maximum | 12 | hours | 49 U.S.C. 21103 |   |

**Sheet: Speed**

| Clock, wheel size, distance and speed |   |   |   |   |
|---|---|---|---|---|
| Blue is source data, black is calculated, yellow goes to the report. Recorder values are raw until a line says corrected. |   |   |   |   |
|   | A. Clock |   |   |   |
| 5 | Recorder clock at download | 04:09 |   | 04, header |
| 6 | GPS clock at the same moment | 05:11 | CDT | 04, header. GPS is the standard clock (SI-1) |
| 7 | Recorder is slow by | 01:02 | h:m:s | Added to every recorder time |
|   | B. Wheel size |   |   |   |
| 9 | Wheel diameter set in the recorder | 40 | in | 04, header |
| 10 | Wheel diameter measured, 2031 axle 3 (the axle with the speed pickup) | 36.875 | in | 06, section 5; pickup axle from 04, header |
| 11 | Correction factor, measured / set | 0.9219 |   | Recorder counts turns. A smaller wheel covers less ground per turn, so recorded speed and distance are both high. |
|   | C. Check of the factor against the tape |   |   |   |
| 13 | Lead coupler at start | 215 | sta | SI-5; engineer statement, source 07 |
| 14 | Recorder distance at start | 418227 | ft | 04 |
| 15 | Recorder distance at stop | 420579 | ft | 04 |
| 16 | Recorder travel, uncorrected | 2352 | ft |   |
| 17 | Recorder travel, corrected | 2168.25 | ft |   |
| 18 | Calculated stop of lead coupler | 2383.25 | sta |   |
| 19 | Taped stop of lead coupler | 2383.4 | sta | 02, Final rest |
| 20 | Difference, calculated less taped | -0.15 | ft | Recorder distance is whole feet, so anything within about 1 ft is agreement |
| 21 | Same difference if the factor is not applied | 183.6 | ft | Uncorrected distance overruns the taped stop by this much |
| 22 | Factor implied by the tape alone (no wheel measurement) | 0.9219 |   | Second, independent route to the factor |
|   | D. First wheel off |   |   |   |
| 24 | First mark | 1124 | sta | 02, Marks, M1 |
| 25 | SHPX 464902 axle 2, distance behind lead coupler | 952.325 | ft | Wheels sheet |
| 26 | Lead coupler when axle 2 was at the first mark | 2076.32 | sta |   |
| 27 | Recorder distance at that point | 420246 | ft |   |
| 28 | First wheel off: row in the Recorder block | 856 |   | Last sample before that point |
| 29 | First wheel off: standard time | 03:18 | CDT | Straight line between 1-second samples |
| 30 | Speed as recorded at that moment | 10.5 | mph | 04 |
| 31 | Speed corrected | 9.6797 | mph |   |
| 32 | Speed using the factor from the tape alone | 9.6804 | mph | Cross-check |
| 33 | Uncertainty, speed | 0.0789 | +/- mph | Half the 0.1 mph recorder step, plus 1/8 in on wheel diameter. Report says +/- 0.1 |
| 34 | Lowest and highest recorded speed within 5 s either side: lowest | 10.2 | mph | A position error of tens of feet would not change the answer |
| 35 | Highest | 10.5 | mph |   |
| 36 | Tractive effort, average of the 10 s before | 20.42 | klbf | 04 |
| 37 | Tractive effort, first sample after | 22.9 | klbf | Rise begins within 1 s of the calculated moment |
| 38 | Tractive effort, highest before the emergency | 38.5 | klbf |   |
|   | E. Speed against the limit |   |   |   |
| 40 | Highest speed recorded | 10.6 | mph | 04 |
| 41 | Highest speed corrected | 9.7719 | mph |   |
| 42 | Limit | 10 | mph | Limits |
| 43 | Over the limit? | No |   |   |
|   | F. Parting and stop |   |   |   |
| 45 | Track 7 switch points | 1218 | sta | 02, Marks, M5, south end |
| 46 | Lead coupler when axle 2 was at the points | 2170.32 | sta |   |
| 47 | Axle 2 at the switch points: row in the Recorder block | 863 |   | Last sample before that point |
| 48 | Axle 2 at the switch points: standard time | 03:18 | CDT | Straight line between 1-second samples |
| 49 | Emergency: first row with EMERG = 1 | 864 |   | 04 |
| 50 | Emergency: standard time | 03:18 | CDT |   |
| 51 | Brake pipe at that sample | 49 | psi | 90 psi one second earlier |
| 52 | From first wheel off to emergency | 7.5957 | s | Engineer said six or eight seconds |
| 53 | First movement: standard time | 03:15 | CDT |   |
| 54 | Stop: first row at 0.0 mph after the emergency | 894 |   |   |
| 55 | Stop: standard time | 03:18 | CDT |   |
| 56 | From emergency to stop | 30 | s | Conductor said ten or fifteen seconds |
| 57 | Head end travel after first wheel off | 307.075 | ft |   |
|   | G. Where the barite car was |   |   |   |
| 59 | CRGX 18517 axle 3 when the first mark was made | 940.8 | sta | Worn flange axle |
| 60 | That is, short of the first mark by | 183.2 | ft |   |
| 61 | CRGX 18517 leading coupler when the emergency was recorded, at most | 1095.82 | sta | At most: the cars behind the break could not gain on the head end |

… (15 more rows in the original file)

**Sheet: Recorder**

| Recorder, BBGT 2031: full download with calculated columns |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to K are the download as exported (source 04, all rows, recorder clock, uncorrected). Columns L to P are calculated from the Speed and Train sheets. L is standard (GPS) time. Columns O and P hold only while those cars were coupled to the head end; the train parted behind car 14 at about … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| REC\_TIME | SPEED\_MPH | DIST\_FT | THR | TE\_KLBF | BP\_PSI | BC\_PSI | DYN | EMERG | HORN | BELL | Standard time (CDT) | Corrected speed (mph) | Lead coupler (sta) | SHPX 464902 axle 2 (sta) | CRGX 18517 axle 3 (sta) |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:03 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:01 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |
| 02:02 | 0 | 418227 | 0 | 0 | 88 | 45 | 0 | 0 | 0 | 0 | 03:04 | 0 | 215 | -737.325 | -920.525 |

… (955 more rows in the original file)

**Sheet: Train**

| Train Y-207: list, position, tonnage, hazardous material |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Train list, source 05, in order from the head end. Placards: class 9 needs none in domestic service (49 CFR 172.504(f)(9)); a residue tank stays placarded until cleaned and purged (172.514(b)). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pos | Initial | Number | Kind | L/E | Gross tons | Length (ft) | Leading end | N coupler behind lead coupler (ft) | S coupler behind lead coupler (ft) | Contents | Hazard description | Haz class | Haz car (1) | Placard required (1) | Derailed (1) |
| lead | BBGT | 2031 | LOCO |   | 125 | 59.17 |   | 0 | 59.17 |   |   |   |   |   |   |
| 2nd | BBGT | 2018 | LOCO |   | 125 | 59.17 |   | 59.17 | 118.34 |   |   |   |   |   |   |
| 1 | GATX | 284316 | COV HOPPER | L | 131 | 65.1 | A | 118.34 | 183.44 | PLASTIC PELLETS |   |   | 0 | 0 | 0 |
| 2 | BBGT | 51044 | BOXCAR | E | 38 | 58.4 | B | 183.44 | 241.84 | EMPTY |   |   | 0 | 0 | 0 |
| 3 | NDYX | 836120 | COV HOPPER | L | 130 | 65.1 | A | 241.84 | 306.94 | PLASTIC PELLETS |   |   | 0 | 0 | 0 |
| 4 | ETTX | 702288 | GONDOLA | L | 128 | 57.2 | A | 306.94 | 364.14 | STEEL COIL, COVERED |   |   | 0 | 0 | 0 |
| 5 | UTLX | 661907 | TANK | E | 36 | 54.6 | B | 364.14 | 418.74 | RESIDUE LAST CONTAINED | RES UN1075 LIQUEFIED PETROLEUM GAS 2.1 | 2.1 | 1 | 1 | 0 |
| 6 | CRGX | 18452 | COV HOPPER | L | 129 | 59.8 | A | 418.74 | 478.54 | BARITE |   |   | 0 | 0 | 0 |
| 7 | PROX | 44071 | TANK | L | 131 | 59.9 | A | 478.54 | 538.44 | LIQUEFIED PETROLEUM GAS | UN1075 LIQUEFIED PETROLEUM GAS 2.1 | 2.1 | 1 | 1 | 0 |
| 8 | TILX | 290517 | TANK | L | 130 | 54.3 | A | 538.44 | 592.74 | CAUSTIC SODA SOLUTION | UN1824 SODIUM HYDROXIDE SOLUTION 8 PG II | 8 | 1 | 1 | 0 |
| 9 | SHPX | 437725 | COV HOPPER | E | 33 | 65.1 | B | 592.74 | 657.84 | EMPTY |   |   | 0 | 0 | 0 |
| 10 | UTLX | 208863 | TANK | L | 129 | 55.7 | A | 657.84 | 713.54 | ASPHALT, HOT | UN3257 ELEVATED TEMPERATURE LIQUID, N.O.S. 9 PG III | 9 | 1 | 0 | 0 |
| 11 | BBGT | 51071 | BOXCAR | L | 104 | 58.4 | A | 713.54 | 771.94 | WOOD PULP |   |   | 0 | 0 | 0 |
| 12 | GATX | 055218 | TANK | E | 35 | 59.9 | A | 771.94 | 831.84 | RESIDUE LAST CONTAINED | RES UN1010 BUTADIENES, STABILIZED 2.1 | 2.1 | 1 | 1 | 0 |
| 13 | NDYX | 836441 | COV HOPPER | L | 131 | 65.1 | A | 831.84 | 896.94 | PLASTIC PELLETS |   |   | 0 | 0 | 0 |
| 14 | SHPX | 464902 | COV HOPPER | L | 131 | 65.1 | A | 896.94 | 962.04 | PLASTIC PELLETS |   |   | 0 | 0 | 1 |
| 15 | GATX | 284977 | COV HOPPER | L | 130 | 65.1 | A | 962.04 | 1027.14 | PLASTIC PELLETS |   |   | 0 | 0 | 1 |
| 16 | BBGT | 51038 | BOXCAR | E | 38 | 58.4 | A | 1027.14 | 1085.54 | EMPTY |   |   | 0 | 0 | 1 |
| 17 | CRGX | 18517 | COV HOPPER | L | 129 | 59.8 | B | 1085.54 | 1145.34 | BARITE |   |   | 0 | 0 | 1 |
| 18 | ETTX | 702319 | GONDOLA | L | 127 | 57.2 | A | 1145.34 | 1202.54 | SCRAP, BELOW SIDES |   |   | 0 | 0 | 1 |
| 19 | TILX | 291166 | TANK | E | 35 | 54.3 | B | 1202.54 | 1256.84 | RESIDUE LAST CONTAINED | RES UN1789 HYDROCHLORIC ACID 8 PG II | 8 | 1 | 1 | 1 |
| 20 | SHPX | 465110 | COV HOPPER | L | 130 | 65.1 | A | 1256.84 | 1321.94 | PLASTIC PELLETS |   |   | 0 | 0 | 0 |
| 21 | UTLX | 661938 | TANK | E | 34 | 54.6 | A | 1321.94 | 1376.54 | CLEANED AND PURGED |   |   | 0 | 0 | 0 |
| 22 | NDYX | 836290 | COV HOPPER | E | 33 | 65.1 | B | 1376.54 | 1441.64 | EMPTY |   |   | 0 | 0 | 0 |
| 23 | PROX | 44118 | TANK | L | 128 | 59.9 | A | 1441.64 | 1501.54 | METHANOL | UN1230 METHANOL 3 PG II | 3 | 1 | 1 | 0 |
| 24 | BBGT | 51090 | BOXCAR | L | 98 | 58.4 | A | 1501.54 | 1559.94 | WOOD PULP |   |   | 0 | 0 | 0 |
| 25 | GATX | 055341 | TANK | E | 35 | 59.9 | A | 1559.94 | 1619.84 | RESIDUE LAST CONTAINED | RES UN2055 STYRENE MONOMER, STABILIZED 3 PG III | 3 | 1 | 1 | 0 |
| 26 | CRGX | 18460 | COV HOPPER | L | 130 | 59.8 | B | 1619.84 | 1679.64 | BARITE |   |   | 0 | 0 | 0 |
| 27 | UTLX | 208915 | TANK | L | 128 | 55.7 | A | 1679.64 | 1735.34 | SURFACTANT BLEND | UN3082 ENVIRONMENTALLY HAZARDOUS SUBSTANCE, LIQUID, N.O.S. 9 PG III | 9 | 1 | 0 | 0 |
| 28 | ETTX | 702304 | GONDOLA | E | 37 | 57.2 | A | 1735.34 | 1792.54 | EMPTY |   |   | 0 | 0 | 0 |
| 29 | SHPX | 464871 | COV HOPPER | L | 131 | 65.1 | A | 1792.54 | 1857.64 | PLASTIC PELLETS |   |   | 0 | 0 | 0 |
| 30 | NDYX | 836377 | COV HOPPER | L | 131 | 65.1 | B | 1857.64 | 1922.74 | PLASTIC PELLETS |   |   | 0 | 0 | 0 |
| 31 | BBGT | 51012 | BOXCAR | E | 38 | 58.4 | A | 1922.74 | 1981.14 | EMPTY |   |   | 0 | 0 | 0 |
|   |   | 31 | Cars |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 20 | Loaded cars |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 11 | Empty cars |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2928 | Trailing tons |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 6 | Cars derailed |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 4 | Loaded derailed |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2 | Empty derailed |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 9 | Cars with hazardous material |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 7 | Cars required to be placarded |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1 | Hazardous cars derailed |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2 | Placarded cars over the limit of 5 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Wheels**

| Wheelsets of cars 13 to 19: where each was, and the gage each needs to fall in |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mechanical report, source 06, sections 2 and 3, in the order the axles reached the first mark. L and R are as seen from the B end facing the A end, so L is the west wheel when A leads and the east wheel when B leads. A west wheel falls inside the west rail when gage exceeds: east flange thickness + … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pos | Car | Leading end | Axle no. | Order in car | Length (ft) | Truck centers (ft) | Axle spacing (ft) | Axle behind N coupler (ft) | Axle behind lead coupler (ft) | Flange L (in) | Flange R (in) | Back to back (in) | Rim width (in) | East flange (in) | Gage to fall in (in) |
| 13 | NDYX 836441 | A | 4 | 1 | 65.1 | 51.5 | 5.83 | 3.885 | 835.725 | 1.3125 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 13 | NDYX 836441 | A | 3 | 2 | 65.1 | 51.5 | 5.83 | 9.715 | 841.555 | 1.25 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 13 | NDYX 836441 | A | 2 | 3 | 65.1 | 51.5 | 5.83 | 55.385 | 887.225 | 1.25 | 1.3125 | 53.25 | 5.7188 | 1.3125 | 60.2812 |
| 13 | NDYX 836441 | A | 1 | 4 | 65.1 | 51.5 | 5.83 | 61.215 | 893.055 | 1.3125 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 14 | SHPX 464902 | A | 4 | 1 | 65.1 | 51.5 | 5.83 | 3.885 | 900.825 | 1.1875 | 1.1875 | 53.1875 | 5.7188 | 1.1875 | 60.0938 |
| 14 | SHPX 464902 | A | 3 | 2 | 65.1 | 51.5 | 5.83 | 9.715 | 906.655 | 1.1875 | 1.125 | 53.1875 | 5.7188 | 1.125 | 60.0312 |
| 14 | SHPX 464902 | A | 2 | 3 | 65.1 | 51.5 | 5.83 | 55.385 | 952.325 | 1.0625 | 0.9375 | 53.125 | 5.7188 | 0.9375 | 59.7812 |
| 14 | SHPX 464902 | A | 1 | 4 | 65.1 | 51.5 | 5.83 | 61.215 | 958.155 | 1.125 | 1.0625 | 53.1875 | 5.7188 | 1.0625 | 59.9688 |
| 15 | GATX 284977 | A | 4 | 1 | 65.1 | 51.5 | 5.83 | 3.885 | 965.925 | 1.25 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 15 | GATX 284977 | A | 3 | 2 | 65.1 | 51.5 | 5.83 | 9.715 | 971.755 | 1.25 | 1.1875 | 53.25 | 5.7188 | 1.1875 | 60.1562 |
| 15 | GATX 284977 | A | 2 | 3 | 65.1 | 51.5 | 5.83 | 55.385 | 1017.42 | 1.1875 | 1.25 | 53.1875 | 5.7188 | 1.25 | 60.1562 |
| 15 | GATX 284977 | A | 1 | 4 | 65.1 | 51.5 | 5.83 | 61.215 | 1023.25 | 1.25 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 16 | BBGT 51038 | A | 4 | 1 | 58.4 | 46.25 | 5.83 | 3.16 | 1030.3 | 1.3125 | 1.3125 | 53.25 | 5.7188 | 1.3125 | 60.2812 |
| 16 | BBGT 51038 | A | 3 | 2 | 58.4 | 46.25 | 5.83 | 8.99 | 1036.13 | 1.3125 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 16 | BBGT 51038 | A | 2 | 3 | 58.4 | 46.25 | 5.83 | 49.41 | 1076.55 | 1.25 | 1.3125 | 53.25 | 5.7188 | 1.3125 | 60.2812 |
| 16 | BBGT 51038 | A | 1 | 4 | 58.4 | 46.25 | 5.83 | 55.24 | 1082.38 | 1.3125 | 1.3125 | 53.25 | 5.7188 | 1.3125 | 60.2812 |
| 17 | CRGX 18517 | B | 1 | 1 | 59.8 | 46 | 5.83 | 3.985 | 1089.53 | 1.125 | 1.0625 | 53.1875 | 5.7188 | 1.125 | 60.0312 |
| 17 | CRGX 18517 | B | 2 | 2 | 59.8 | 46 | 5.83 | 9.815 | 1095.36 | 1.0625 | 1.125 | 53.1875 | 5.7188 | 1.0625 | 59.9688 |
| 17 | CRGX 18517 | B | 3 | 3 | 59.8 | 46 | 5.83 | 49.985 | 1135.53 | 0.8125 | 1 | 53.125 | 5.7188 | 0.8125 | 59.6562 |
| 17 | CRGX 18517 | B | 4 | 4 | 59.8 | 46 | 5.83 | 55.815 | 1141.36 | 1.125 | 1.0625 | 53.1875 | 5.7188 | 1.125 | 60.0312 |
| 18 | ETTX 702319 | A | 4 | 1 | 57.2 | 43.5 | 5.83 | 3.935 | 1149.28 | 1.1875 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 18 | ETTX 702319 | A | 3 | 2 | 57.2 | 43.5 | 5.83 | 9.765 | 1155.11 | 1.25 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 18 | ETTX 702319 | A | 2 | 3 | 57.2 | 43.5 | 5.83 | 47.435 | 1192.78 | 1.25 | 1.1875 | 53.25 | 5.7188 | 1.1875 | 60.1562 |
| 18 | ETTX 702319 | A | 1 | 4 | 57.2 | 43.5 | 5.83 | 53.265 | 1198.61 | 1.1875 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 19 | TILX 291166 | B | 1 | 1 | 54.3 | 40.5 | 5.83 | 3.985 | 1206.53 | 1.3125 | 1.25 | 53.25 | 5.7188 | 1.3125 | 60.2812 |
| 19 | TILX 291166 | B | 2 | 2 | 54.3 | 40.5 | 5.83 | 9.815 | 1212.36 | 1.25 | 1.3125 | 53.25 | 5.7188 | 1.25 | 60.2188 |
| 19 | TILX 291166 | B | 3 | 3 | 54.3 | 40.5 | 5.83 | 44.485 | 1247.03 | 1.3125 | 1.3125 | 53.25 | 5.7188 | 1.3125 | 60.2812 |
| 19 | TILX 291166 | B | 4 | 4 | 54.3 | 40.5 | 5.83 | 50.315 | 1252.86 | 1.25 | 1.25 | 53.25 | 5.7188 | 1.25 | 60.2188 |
|   | Other checks |   |   |   |   |   |   |   | Value |   |   |   |   |   |   |
|   | Locomotives: flange, thinnest (06, section 5) |   |   |   |   |   |   |   | 1.25 |   |   |   |   |   |   |
|   | Locomotives: back to back, smallest |   |   |   |   |   |   |   | 53.25 |   |   |   |   |   |   |
|   | Locomotives: rim width |   |   |   |   |   |   |   | 5.5 |   |   |   |   |   |   |
|   | Locomotives: least gage to fall in (more than the 59-7/8 found, so they would pass) |   |   |   |   |   |   |   | 60 |   |   |   |   |   |   |
|   | SHPX 464902 axle 2: gage needed less the 58-1/4 limit (margin had the track been at the limit) |   |   |   |   |   |   |   | 1.5312 |   |   |   |   |   |   |
|   | CRGX 18517 axle 3: gage needed less the 58-1/4 limit |   |   |   |   |   |   |   | 1.4062 |   |   |   |   |   |   |
|   | SHPX 464902 axle 2: gage at 11+24 under load less gage needed |   |   |   |   |   |   |   | 0.0938 |   |   |   |   |   |   |
|   | Thinnest flange, cars 13 to 19 except CRGX 18517 L3 |   |   |   |   |   |   |   | 0.9375 |   |   |   |   |   |   |
|   | Second-axle mark: distance between axles 2 and 1 of the rear truck (marks go from one line to two at 11+30) |   |   |   |   |   |   |   | 5.83 |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Gage**

| North Lead, 2 September: gage with rail movement added, crosslevel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Track notes, source 02, listed south to north. Gage under load = gage measured empty + west plate slide + east plate slide (49 CFR 213.13). Plate slide is the bright path the plate has worn on the tie. It records the widest movement there, including what this train added. Readings north of 11+24 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Note sta | Lead sta | Gage, empty (in) | W slide (in) | E slide (in) | W+E (in) | Limit (in) | Gage under load (in) | Over limit by (in) | Over limit? | State of track | Crosslevel (in) | Void W (in) | Void E (in) | Crosslevel under load (in) | Most crosslevel difference within 62 ft (in) |
| -14 | 907 | 56.875 | 0 | 0 | 0 | 58.25 | 56.875 | 0 | Within | Not disturbed | 1 | 0 | 0 | 1 | 0 |
| -13 | 922.5 | 57 | 0 | 0 | 0 | 58.25 | 57 | 0 | Within | Not disturbed | 1.125 | 0 | 0 | 1.125 | 0.125 |
| -12 | 938 | 57.125 | 0 | 0 | 0 | 58.25 | 57.125 | 0 | Within | Not disturbed | 1.25 | 0 | 0 | 1.25 | 0.25 |
| -11 | 953.5 | 57.25 | 0 | 0.125 | 0.125 | 58.25 | 57.375 | 0 | Within | Not disturbed | 1.25 | 0.125 | 0.125 | 1.25 | 0.25 |
| -10 | 969 | 57.25 | 0.125 | 0.125 | 0.25 | 58.25 | 57.5 | 0 | Within | Not disturbed | 1.375 | 0.125 | 0.125 | 1.375 | 0.375 |
| -9 | 984.5 | 57.375 | 0.125 | 0.125 | 0.25 | 58.25 | 57.625 | 0 | Within | Not disturbed | 1.375 | 0.125 | 0.25 | 1.25 | 0.25 |
| -8 | 1000 | 57.375 | 0.125 | 0.125 | 0.25 | 58.25 | 57.625 | 0 | Within | Not disturbed | 1.25 | 0.25 | 0.25 | 1.25 | 0.125 |
| -7 | 1015.5 | 57.5 | 0.125 | 0.125 | 0.25 | 58.25 | 57.75 | 0 | Within | Not disturbed | 1.125 | 0.375 | 0.25 | 1.25 | 0.125 |
| -6 | 1031 | 57.5 | 0.25 | 0.25 | 0.5 | 58.25 | 58 | 0 | Within | Not disturbed | 1.25 | 0.75 | 0.125 | 1.875 | 0.625 |
| -5 | 1046.5 | 57.625 | 0.25 | 0.25 | 0.5 | 58.25 | 58.125 | 0 | Within | Not disturbed | 1.5 | 0.5 | 0.25 | 1.75 | 0.625 |
| -4 | 1062 | 57.625 | 0.25 | 0.375 | 0.625 | 58.25 | 58.25 | 0 | At limit | Not disturbed | 1.625 | 0.25 | 0.5 | 1.375 | 0.625 |
| -3 | 1077.5 | 57.75 | 0.375 | 0.375 | 0.75 | 58.25 | 58.5 | 0.25 | Over | Not disturbed | 1.5 | 0.25 | 0.75 | 1 | 0.875 |
| -2 | 1093 | 57.75 | 0.5 | 0.625 | 1.125 | 58.25 | 58.875 | 0.625 | Over | Not disturbed | 1.375 | 0.375 | 0.75 | 1 | 0.875 |
| -1 | 1108.5 | 57.875 | 0.625 | 0.875 | 1.5 | 58.25 | 59.375 | 1.125 | Over | Not disturbed | 1.25 | 0.5 | 1 | 0.75 | 1 |
| 0 | 1124 | 57.875 | 0.75 | 1.25 | 2 | 58.25 | 59.875 | 1.625 | Over | Not disturbed | 1.125 | 0.5 | 1.25 | 0.375 | 1 |
| +1 | 1139.5 | 58.5 |   |   |   | 58.25 |   |   |   | Struck by derailed cars |   |   |   |   |   |
| +2 | 1155 | 58.75 |   |   |   | 58.25 |   |   |   | Struck by derailed cars |   |   |   |   |   |
| +3 | 1170.5 | 59.25 |   |   |   | 58.25 |   |   |   | Struck by derailed cars |   |   |   |   |   |
| +4 | 1186 | 59.25 |   |   |   | 58.25 |   |   |   | Struck by derailed cars |   |   |   |   |   |
| +5 | 1201.5 | 58.625 |   |   |   | 58 |   |   |   | Struck by derailed cars |   |   |   |   |   |
| +6 | 1217 | 58.375 |   |   |   | 58 |   |   |   | Struck by derailed cars |   |   |   |   |   |
|   |   | 57.875 | Widest gage, empty, 9+07 to 11+24 (in) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 59.875 | Widest gage under load (in) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1.625 | Over the excepted track limit by (in) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1077.5 | First station over the limit |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 46.5 | Length over the limit, measured stations, to 11+24 (ft) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 4 | Stations over the limit |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1.625 | Largest crosslevel, empty (in) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1.875 | Largest crosslevel under load (in) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1 | Largest crosslevel difference within 62 ft, under load (in) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1.25 | Alinement, worst mid-ordinate deviation, at 10+93 (in) |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Ties**

| The 36 ties south of the first mark |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tie count, source 02. Excepted track has no tie minimum (49 CFR 213.5(b)); the Class 1 rule, 213.109, is used here as a yardstick only. A tie is counted bad if any one test fails: spikes lift on either rail; broken through, or split so it will not hold; plate moves 1/2 in or more; plate cut over 40 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tie | Lead sta | W slide (in) | E slide (in) | Plate cut (in) | Spikes W | Spikes E | Remarks (02) | Broken or split (1) | Spikes fail | Slide fail | Cut fail | Bad tie (1) | Good tie (1) | Good ties in the 39 ft ending here | Gage empty, from Gage sheet (in) |
| 1 | 1067.1 | 0.25 | 0.3125 | 1.5 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.6661 |
| 2 | 1068.8 | 0.3125 | 0.375 | 1.75 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.6798 |
| 3 | 1070.4 | 0.375 | 0.3125 | 2.25 | N | N | Split through at W plate | 1 | 1 | 0 | 0 | 1 | 0 | n/a | 57.6927 |
| 4 | 1072 | 0.25 | 0.375 | 1.625 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.7056 |
| 5 | 1073.6 | 0.3125 | 0.375 | 3 | Y | Y | Cut 3" at E plate | 0 | 0 | 0 | 1 | 1 | 0 | n/a | 57.7185 |
| 6 | 1075.2 | 0.3125 | 0.3125 | 2 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.7315 |
| 7 | 1076.9 | 0.375 | 0.375 | 2.5 | N | N | Hollow, punky full length | 0 | 1 | 0 | 0 | 1 | 0 | n/a | 57.7452 |
| 8 | 1078.5 | 0.3125 | 0.375 | 2.375 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.75 |
| 9 | 1080.1 | 0.25 | 0.375 | 1.875 | Y | Y | 2023 tie | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.75 |
| 10 | 1081.8 | 0.375 | 0.375 | 2.625 | N | Y | Broken through mid length | 1 | 1 | 0 | 0 | 1 | 0 | n/a | 57.75 |
| 11 | 1083.4 | 0.3125 | 0.375 | 2.125 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.75 |
| 12 | 1085 | 0.375 | 0.375 | 2.875 | Y | Y | Cut 2-7/8" both plates | 0 | 0 | 0 | 1 | 1 | 0 | n/a | 57.75 |
| 13 | 1086.6 | 0.375 | 0.375 | 2.75 | Y | Y | Cut 2-3/4" at E plate | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.75 |
| 14 | 1088.2 | 0.375 | 0.4375 | 2.5 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.75 |
| 15 | 1089.9 | 0.375 | 0.4375 | 1.875 | Y | Y | 2023 tie | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.75 |
| 16 | 1091.5 | 0.4375 | 0.4375 | 2.25 | Y | Y |   | 0 | 0 | 0 | 0 | 0 | 1 | n/a | 57.75 |
| 17 | 1093.1 | 0.5 | 0.625 | 2.625 | Y | N |   | 0 | 1 | 1 | 0 | 1 | 0 | n/a | 57.7508 |
| 18 | 1094.8 | 0.5 | 0.625 | 2.5 | N | N | Split, spikes lift by hand | 1 | 1 | 1 | 0 | 1 | 0 | n/a | 57.7645 |
| 19 | 1096.4 | 0.5 | 0.625 | 2.75 | N | N |   | 0 | 1 | 1 | 0 | 1 | 0 | n/a | 57.7774 |
| 20 | 1098 | 0.5625 | 0.6875 | 2.75 | N | N |   | 0 | 1 | 1 | 0 | 1 | 0 | n/a | 57.7903 |
| 21 | 1099.6 | 0.5 | 0.625 | 2.5 | N | N | Rotten at E plate | 0 | 1 | 1 | 0 | 1 | 0 | n/a | 57.8032 |
| 22 | 1101.2 | 0.5 | 0.625 | 3 | N | N |   | 0 | 1 | 1 | 1 | 1 | 0 | n/a | 57.8161 |
| 23 | 1102.9 | 0.5625 | 0.6875 | 2.625 | N | N | Broken through at W plate | 1 | 1 | 1 | 0 | 1 | 0 | n/a | 57.8298 |
| 24 | 1104.5 | 0.5625 | 0.6875 | 3.125 | N | N |   | 0 | 1 | 1 | 1 | 1 | 0 | n/a | 57.8427 |
| 25 | 1106.1 | 0.5625 | 0.75 | 2.5 | N | N | Hollow | 0 | 1 | 1 | 0 | 1 | 0 | 10 | 57.8556 |
| 26 | 1107.8 | 0.5625 | 0.75 | 3.25 | N | N |   | 0 | 1 | 1 | 1 | 1 | 0 | 9 | 57.8694 |
| 27 | 1109.4 | 0.625 | 0.8125 | 2.75 | N | N | Split end to end | 1 | 1 | 1 | 0 | 1 | 0 | 9 | 57.875 |
| 28 | 1111 | 0.625 | 0.875 | 3 | N | N |   | 0 | 1 | 1 | 1 | 1 | 0 | 8 | 57.875 |
| 29 | 1112.6 | 0.625 | 0.875 | 2.625 | N | N |   | 0 | 1 | 1 | 0 | 1 | 0 | 8 | 57.875 |
| 30 | 1114.2 | 0.625 | 0.9375 | 3.375 | N | N | Broken through at E plate | 1 | 1 | 1 | 1 | 1 | 0 | 7 | 57.875 |
| 31 | 1115.9 | 0.6875 | 1 | 3 | N | N |   | 0 | 1 | 1 | 1 | 1 | 0 | 7 | 57.875 |
| 32 | 1117.5 | 0.6875 | 1 | 2.75 | N | N | Punky, ballast in split | 1 | 1 | 1 | 0 | 1 | 0 | 6 | 57.875 |
| 33 | 1119.1 | 0.6875 | 1.0625 | 3.5 | N | N |   | 0 | 1 | 1 | 1 | 1 | 0 | 5 | 57.875 |
| 34 | 1120.8 | 0.75 | 1.125 | 2.875 | N | N | Rotten at both plates | 0 | 1 | 1 | 1 | 1 | 0 | 5 | 57.875 |
| 35 | 1122.4 | 0.75 | 1.1875 | 3.125 | N | N | Broken through | 1 | 1 | 1 | 1 | 1 | 0 | 4 | 57.875 |
| 36 | 1124 | 0.75 | 1.25 | 3.25 | N | N | Struck by wheel at N edge | 0 | 1 | 1 | 1 | 1 | 0 | 4 | 57.875 |
|   |   | 25 | Bad ties of 36 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 4 | Good ties in the 39 ft ending at 11+24 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 6 | Minimum, Class 1, curve over 2 degrees |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 16 | Last good tie south of the first mark (tie no.) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1091.5 | Station of last good tie |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 20 | Bad ties in a row up to 11+24 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1093.1 | First tie in that run, station |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 1122.4 | First tie where gage under load passes what axle 2 of SHPX 464902 needs (sta) |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 25 | Bad ties from 10+70 to 11+24 |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 34 | Ties from 10+70 to 11+24 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inspections**

| Summer inspections of the North Lead curve, about 11+20 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Form E-14 reports, source 08. Only the August report gives rail movement under a train in figures. |   |   |   |   |   |   |   |   |   |
| Date | Report | Gage, empty (in) | W movement (in) | E movement (in) | Gage under load (in) | Limit (in) | Over by (in) | Days since last | What the report says |
| 2026-06-10 | E14-26-061 | 57.5 | no figure | no figure | not known | 58.25 | not known |   | Ties poor 10+50 to 11+50, on Q4 tie program. Rods in place (4). Action: Watch |
| 2026-07-08 | E14-26-074 | 57.625 | no figure | no figure | not known | 58.25 | not known | 28 | Plates shiny, some movement (no figure). Rods in place (4). Ties as before. Action: Watch |
| 2026-08-12 | E14-26-088 | 57.75 | 0.375 | 0.375 | 58.5 | 58.25 | 0.25 | 35 | Track empty. Watched Y-204 go over, plates working 3/8 W and 3/8 E. 2 of 4 gage rods broken. Spikes high both rails. "Under 58". Action: Watch. Rods on order |
| Guard check, Track 7 switch, 12 Aug (in) |   | 54.25 | Meets |   |   |   |   |   | Minimum 54-1/8 in, 49 CFR 213.143 |

**Sheet: Rest**

| Final rest and marks on the track |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Source 02, Final rest and Marks sheets. Offset: E is +, W is -, from the original centerline. |   |   |   |   |   |   |   |   |
| Pos | Unit | N end (sta) | N offset (ft) | S end (sta) | S offset (ft) | Length from stations and offsets (ft) | List length (ft) | Wheels (02) |
| lead | BBGT 2031 | 2383.4 | 0 | 2324.2 | 0 | 59.2 | 59.17 | On rail |
| 2nd | BBGT 2018 | 2324.2 | 0 | 2265.1 | 0 | 59.1 | 59.17 | On rail |
| 1 | GATX 284316 | 2265.1 | 0 | 2200 | 0 | 65.1 | 65.1 | On rail |
| 13 | NDYX 836441 | 1551.6 | 0 | 1486.5 | 0 | 65.1 | 65.1 | On rail |
| 14 | SHPX 464902 | 1486.5 | 0 | 1421.4 | -1.6 | 65.1197 | 65.1 | N truck on rail. S truck down inside W rail, both axles |
| 19 | TILX 291166 | 1138 | 1.2 | 1083.7 | 0 | 54.3133 | 54.3 | N truck down between rails. S truck on rail |
| 18 | ETTX 702319 | 1191.8 | 24.5 | 1139.5 | 1.2 | 57.2554 | 57.2 | Both trucks off, upright |
| 17 | CRGX 18517 | 1229.4 | -22.7 | 1192.6 | 24.5 | 59.8505 | 59.8 | Both trucks off, S truck out from under car |
| 16 | BBGT 51038 | 1271.5 | 18.6 | 1230.2 | -22.7 | 58.407 | 58.4 | Both trucks off |
| 15 | GATX 284977 | 1335.9 | 5.1 | 1272.3 | 18.6 | 65.017 | 65.1 | Both trucks off, leaning W |
| 20 | SHPX 465110 | 1083.7 | 0 | 1018.6 | 0 | 65.1 | 65.1 | On rail |
| 31 | BBGT 51012 | 417.8 | 0 | 359.4 | 0 | 58.4 | 58.4 | On rail |
| Calculated |   |   |   |   |   |   |   |   |
| SHPX 464902 axle 2 at rest (sta) |   | 1431.12 |   |   |   |   |   | M8 wheel cuts end at 14+31, so the last cut ends under this axle |
| CRGX 18517 axle 3 position at rest, along the car body (sta) |   | 1198.64 |   |   |   |   |   | South of M6. The truck was out from under the car and its resting place was not recorded |
| South end of M6 less that position (ft) |   | 23.36 |   |   |   |   |   | Positive means the car body position for the worn wheel stopped short of the mark |
| Mark | From (sta) | To (sta) | Rail | What is there (02) |   |   |   |   |
| M1 | 1124 |   | W | Bright scrape starts on gage side of ball, about 3/8 below running surface, then down the web. Carries on north without a break. |   |   |   |   |
| M2 | 1125 | 1218 | W | Plates and ties struck, gage side of W rail. One line of marks to 11+30, two lines after that. |   |   |   |   |
| M3 | 1152 | 1190 | E | Rail laid over to field side. Gage side spikes pulled, not sheared. |   |   |   |   |
| M4 | 1158 |   | E | Wheel marks start on ties, gage side of E rail. |   |   |   |   |
| M5 | 1218 | 1224 | W | W switch point struck and broken. Front rod and No. 1 rod bent north. Fresh break, full section. |   |   |   |   |
| M6 | 1222 | 1229 | E | Flange mark across top of rail, slants gage side to field side, 7 ft long. |   |   |   |   |
| M7 | 1224 | 1332 | both | Track torn out or turned over. |   |   |   |   |
| M8 | 1332 | 1431 | W | Two lines of wheel cuts on ties, gage side of W rail, up to rear truck of SHPX 464902 as it stands. Rails upright. |   |   |   |   |
| M6 is north of the first mark by (ft) |   | 98 |   |   |   |   |   |   |

**Sheet: Equipment**

| Car and wheel limits |   |   |   |   |   |
|---|---|---|---|---|---|
| Source 06. Each figure is tested against 49 CFR Part 215. Wheel figures for cars 1 to 12 do not exist: they were walked, not gaged. |   |   |   |   |   |
| Item | Found | Limit | Result | Citation | Note |
| CRGX 18517 L3 flange thickness | 0.8125 | 0.875 | Defective | 49 CFR 215.103(a) | Smooth and gray, worn in service |
| SHPX 464902 R2 flange thickness | 0.9375 | 0.875 | Meets | 49 CFR 215.103(a) | Thinnest flange on the first car off |
| Thinnest other flange, cars 13 to 19 | 0.9375 | 0.875 | Meets | 49 CFR 215.103(a) | Same wheel as the line above |
| Highest flange, cars 13 to 19 | 1.25 | 1.5 | Meets | 49 CFR 215.103(b) | 06, section 2 |
| Thinnest rim, cars 13 to 19 | 1.0625 | 0.6875 | Meets | 49 CFR 215.103(c) | 06, section 2 |
| SHPX 464902 side bearings, A end, L + R | 0.75 | 0.75 | Meets | 49 CFR 215.119(c)(3) | At the limit. The rule is more than 3/4 |
| SHPX 464902 side bearings, B end, L + R | 0.6875 | 0.75 | Meets | 49 CFR 215.119(c)(3) |   |
| SHPX 464902 side bearings, worst diagonal (A end + B end) | 0.75 | 0.75 | Meets | 49 CFR 215.119(c)(4) | A end R + B end L |
| Widest side bearing total, cars 17 to 19 | 0.625 | 0.75 | Meets | 49 CFR 215.119(c)(3) | 17: 5/8 each end. 18: 1/2 and 5/8. 19: 1/2 each end |
| BBGT 51038 outer springs broken in one cluster | 2 | 1 | Over the limit as found | 49 CFR 215.119(d)(3) | Faces bright and clean, no rust: broken in the derailment |
| Cars required to be placarded in Y-207 | 7 | 5 | Over | 49 CFR 213.4(e)(3) | Cars 5, 7, 8, 12, 19, 23 and 25 |

… (4 more sheets in the original file: Release, Damage, FRA, Checks)

## DR26-07\_Investigation\_Report.docx

[Open the file](output/DR26-07_Investigation_Report.docx) · Word document, 709 KB

Derailment of Train Y-207, North Lead, Turkey Bend Yard, Houston, Texas, September 2, 2026  
To: General Manager. From: Director of Safety & Compliance. Date: September 18, 2026

#### 1. Summary

##### What happened

At 3:18 a.m. on Wednesday, September 2, 2026, Train Y-207 was moving north on the North Lead with 2 locomotives and 31 cars. Six cars derailed, positions 14 to 19. The first was **SHPX 464902, the 14th car**, a loaded covered hopper. The west wheel on the **lead axle of its rear truck (axle 2)** dropped inside the west rail at **station 11+24**. The train was moving at **9.7 mph**; the limit is 10 mph. The site diagram is section 7.

No one was hurt, nothing was released and no one was evacuated. One derailed car held hydrochloric acid residue and did not leak. Reportable damage is \$91,895.60, which includes estimates for car repairs.

##### Cause

**Worn-out crossties in the North Lead curve let the rails spread under the train to 59-7/8 inches, against a limit of 58-1/4 inches, until a wheel dropped between them (FRA cause code T110).** Two broken gage rods in the same stretch contributed (T112). The railroad’s own August 12 reading there, with the rail movement seen under a train added, was 58-1/2 inches and already over the limit.

Three other explanations were put forward. The evidence does not support them (section 4.3).

- **Speed.** The recorder’s 10.6 mph is too high because it is set for a larger wheel than the locomotive has. The true top speed was 9.8 mph.

- **The worn wheel on the barite car, CRGX 18517.** The wheel is defective, but it was still 183 feet short of 11+24, on the rail, when the first wheel dropped.

- **The Track 7 switch.** It is 94 feet past the first mark. Wheels already on the ground broke it.

##### Where the North Lead stands

It has been open since 5:45 a.m. on September 5 at 10 mph with no restriction. **The last readings in the record, taken that morning before it opened, put three stations over the gage limit**: 13+41, 13+56.5 and 13+72, just north of the new ties. The widest is **58-3/8 inches at 13+56.5 against 58 inches** (49 CFR 213.53(b)). The release shows 57-3/4 inches because it lists gage with the track empty. The rule adds the movement under load (49 CFR 213.13).

South of the new ties, 10+62 is exactly at its limit of 58-1/4 inches. The record shows no repair, restriction or new reading at these places since September 5.

#### 2. Facts

Numbers in brackets are the sources listed after the diagram. “Measured” means tape, gage, dial or recorder. “Calculated” means worked out in the workbook that goes with this report, DR26-07_Calculations.xlsx. “Stated” means someone said it.

##### 2.1 Train

| **Train**              | Y-207, northward transfer, Turkey Bend Yard to Magnolia Interchange \[05\]                                                                                                                                                   |
|------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Locomotives**        | BBGT 2031 (lead) and BBGT 2018, four axles each                                                                                                                                                                              |
| **Cars**               | 31: 20 loaded, 11 empty. Trailing tons 2,928 \[05\], excluding locomotives                                                                                                                                                   |
| **Hazardous material** | 9 cars, residue included; 7 of them required to be placarded \[05\]                                                                                                                                                          |
| **Derailed**           | Six cars. 14 SHPX 464902 (rear truck only), 15 GATX 284977, 16 BBGT 51038, 17 CRGX 18517, 18 ETTX 702319, 19 TILX 291166 (front truck only) \[02\]. The log’s first entry says five; a later entry corrects it to six \[07\] |

##### 2.2 Track

The North Lead is yard track, 10 mph throughout. Stations run up to the north. From 4+00 to 12+00 it is **excepted track** (49 CFR 213.4), and 11+24 is in that length. From 12+00 north it is Class 1. The curve is 8 degrees to the left going north, 8+20 to 12+00, with 1 inch of elevation. The west rail is the inside, low rail. The Track 7 switch is at 12+18 \[01\]. Rail is 115 RE on cut spikes \[02\].

##### 2.3 Crew and conditions

One engineer and one conductor, on duty at 1930 on September 1. It was clear, dark and 79 F, wind southeast 6, rail dry \[07\]. Bulletin 26-118 showed no restriction on the North Lead \[01\].

##### 2.4 Sequence of events

Times are Central Daylight on the yard office GPS clock (SI-1). The recorder clock was 01:02:30 slow at download \[04\]. That has been added to every recorder time.

| **Time**     | **Event**                                                                                           | **Basis**                                         |
|--------------|-----------------------------------------------------------------------------------------------------|---------------------------------------------------|
| 0311         | Transfer train brake test complete at the departure board, 2+15                                     | Log \[07\]                                        |
| 0315         | Yardmaster releases the train                                                                       | Log \[07\]                                        |
| 03:15:30     | Train starts. Throttle reaches notch 3 at 03:15:42 and stays there                                  | Recorder \[04\]                                   |
| **03:18:02** | **First wheel off.** Axle 2 of SHPX 464902 at 11+24. Lead coupler at 20+76                          | Calculated                                        |
| 03:18:03     | Pulling effort starts to climb with the throttle unchanged                                          | Recorder \[04\]                                   |
| 03:18:09     | Axle 2 reaches the Track 7 switch points, 12+18. The train parts behind car 14 at about this moment | Calculated; new break in the B end knuckle \[06\] |
| 03:18:10     | Emergency. Brake pipe is at 90 psi one second before, 49 psi now, 0 one second later                | Recorder \[04\]                                   |
| 03:18:40     | Stopped. Lead coupler at 23+83.4                                                                    | Recorder \[04\]; taped \[02\]                     |
| 0319         | Crew radios: in emergency, cars on the ground                                                       | Log \[07\]                                        |
| 0326         | North Lead out of service, 0+00 to 28+00                                                            | Log \[07\]                                        |

##### 2.5 First wheel off: where, which and how fast

**Where: 11+24.** The first mark is a bright scrape on the gage side of the west rail head, about 3/8 inch below the running surface. It runs down the web and north without a break (M1). The track inspector went over both rails on hands and knees from 9+00 to 11+24 and found nothing on the rail tops, ties or plates \[02\].

**Which: the lead axle of the rear truck, SHPX 464902.** The car ran A end first, so its rear truck is the B truck, axle 2 leads axle 1, and the L wheels are on the west rail. The evidence agrees:

- Wheel L2 has the outer edge of its rim rolled and scored bright all round. L1 is scored. That is what happens to a west wheel that runs down the gage side of the west rail. The front truck, axles 3 and 4, has no marks \[06\].

- There is one line of marks from 11+25 to 11+30 and two lines after that (M2) \[02\]. One wheel went down first and the one behind it followed.

- Axle 2 came to rest at 14+31 (calculated). The wheel cuts inside the west rail end at 14+31 (M8) \[02\].

- Every unit ahead of car 14 stopped on the rail. Car 13 was gaged and has no wheel marks. Cars 1 to 12 were walked with no exceptions \[02, 06\].

- The wheelset fits the gap. Axle 2 falls in when gage passes 59-25/32 inches: east flange 15/16, plus back to back 53-1/8, plus rim width 5-23/32. Gage under load at 11+24 was 59-7/8. Axle 1 needs 59-31/32. The 3/32 inch margin is within measuring error, so this supports the marks and would not stand alone.

**How fast: 9.7 mph, plus or minus 0.1.**

1.  The recorder counts turns of axle 3 on BBGT 2031 and is set for a 40-inch wheel \[04\]. The wheel measures 36-7/8 inches \[06\]. Recorded speed and distance are therefore both multiplied by 36.875 / 40 = 0.9219.

2.  The tape confirms it. Corrected distance from the departure board puts the lead coupler within 1 foot of where it was taped at rest. Uncorrected, it misses by 184 feet.

3.  Axle 2 rode 952.3 feet behind the lead coupler (train list lengths and truck dimensions \[05, 06\]). With axle 2 at 11+24, the lead coupler was at 20+76.

4.  The recorder passes that point at 03:18:02. It reads 10.5 mph, which corrects to 9.7.

5.  Pulling effort on the lead unit, steady near 20.4 klbf for the 10 seconds before, begins to climb within the next second and reaches 38.5. The engineer said the train “got heavy” and the air went six or eight seconds later \[07\]. The calculated interval is about 8 seconds.

(picture: Line charts of corrected speed, tractive effort and brake pipe pressure from 03:17:40 to 03:18:50, with first wheel off, emergency and stop marked.)

Figure 1. Recorder, BBGT 2031, corrected for clock and wheel size \[04, 06\].

#### 3. Findings

##### 3.1 Track

On excepted track the only federal track geometry limit is gage, 58-1/4 inches (49 CFR 213.4(e)(4)). The Class 1 limits for crossties, crosslevel and alinement do not bind it (49 CFR 213.5(b)). They are used below only as a yardstick. Gage taken with the track empty must have the rail movement under load added (49 CFR 213.13).

| **Item**                              | **Limit and citation**                                        | **Found**                                                      | **Result**                 |
|---------------------------------------|---------------------------------------------------------------|----------------------------------------------------------------|----------------------------|
| Gage under load, 11+24, Sept. 2       | 58-1/4 in, 49 CFR 213.4(e)(4) with 213.13                     | 57-7/8 empty + 3/4 west + 1-1/4 east = **59-7/8 in**           | **Over by 1-5/8 in**       |
| Gage under load, 10+77.5 to 11+24     | Same                                                          | Over at all four stations. 58-1/2 at 10+77.5, rising to 59-7/8 | **Over**                   |
| Gage under load, 9+07 to 10+62        | Same                                                          | At or under 58-1/4. 10+62 is exactly 58-1/4                    | Met                        |
| Gage under load, about 11+20, Aug. 12 | Same                                                          | 57-3/4 empty + 3/8 west + 3/8 east = **58-1/2 in** \[08\]      | **Over by 1/4 in**         |
| Crossties, 39 ft ending at 11+24      | Yardstick: 6 good ties, Class 1 curve, 49 CFR 213.109(b), (c) | 4 good ties                                                    | Below Class 1; not binding |
| Crosslevel                            | Yardstick: 3 in, 49 CFR 213.63                                | 1-5/8 in empty, 1-7/8 in under load; 1 in change within 62 ft  | Cleared                    |
| Alinement                             | Yardstick: 5 in on a 62 ft cord, 49 CFR 213.55                | 1-1/4 in from uniform at 10+93                                 | Cleared                    |
| Rail wear                             | None cited                                                    | East rail gage face 1/8 in or less, west none                  | Cleared                    |
| Track 7 switch, Aug. 12               | Guard check 54-1/8 in minimum, 49 CFR 213.143                 | 54-1/4 in; points fit \[08\]                                   | Cleared                    |
| Inspection frequency                  | Monthly, at least 20 days apart, 49 CFR 213.233(c), 213.235   | June 10, July 8, August 12 \[08\]                              | Met                        |

**Ties.** The track inspector tested the 36 ties up to 11+24. 25 fail at least one test in 49 CFR 213.109(c): broken or split, spikes that lift, plates that move 1/2 inch or more, or plate cut over 40 percent of the 7-inch depth (2.8 inches). The last 20 in a row, from 10+93 to 11+24, all fail. Gage under load widens through the same stretch.

**Gage rods.** There were four. The ones at 10+92 and 11+10 were broken, with rust over the breaks, so they broke before September 2. The August report already had two of the four broken \[08\]. The one at 10+58 was in place. The one at 11+36 is bent with a bright break and failed in the derailment \[02\].

**Summer inspections.** Empty gage at about 11+20 went from 57-1/2 in June to 57-5/8 in July and 57-3/4 in August. June notes poor ties from 10+50 to 11+50. August notes two of four rods broken and spikes high on both rails. The August entry reads “Under 58” and the action is “Watch. Rods on order” \[08\]. Movement was not added to the gage. July notes “some movement” without a figure, so gage under load is not known for June or July.

**Limits of the slide marks.** The bright paths record the widest the plates moved at each tie. They include this train’s own effect. The August 12 figure does not depend on them: the inspector watched the plates move under Y-204 three weeks earlier.

##### 3.2 Equipment

| **Item**                                           | **Limit and citation**                                                              | **Found \[06\]**                                                     | **Result**                                |
|----------------------------------------------------|-------------------------------------------------------------------------------------|----------------------------------------------------------------------|-------------------------------------------|
| SHPX 464902 flanges                                | Defective at 7/8 in or less, 49 CFR 215.103(a)                                      | Thinnest 15/16 in, R2                                                | Met                                       |
| SHPX 464902 side bearings                          | Defective over 3/4 in total, one end or diagonal, 49 CFR 215.119(c)(3), (4)         | A end 3/4, B end 11/16, worst diagonal 3/4                           | Met                                       |
| SHPX 464902 trucks, springs, center plates, brakes | None failed                                                                         | Swing free, springs complete, bowl wear even, brakes released        | Cleared                                   |
| CRGX 18517, wheel L3 flange                        | 7/8 in, 49 CFR 215.103(a)                                                           | **13/16 in**, smooth and gray, worn in service                       | **Defective.** Not the cause, section 4.3 |
| BBGT 51038 springs                                 | Defective with more than one outer spring broken in a cluster, 49 CFR 215.119(d)(3) | Two broken. Faces bright and clean, no rust                          | Broken in the derailment                  |
| GATX 284977 side bearing, B end                    | Missing part, 49 CFR 215.119(c)(1)                                                  | Gone, bolts sheared bright                                           | Broken in the derailment                  |
| Other gaged wheels, cars 13 to 19                  | Flange above; height under 1-1/2 in, rim over 11/16 in, 49 CFR 215.103(b), (c)      | Height to 1-1/4, rim 1-1/16 or more                                  | Met                                       |
| Locomotives                                        | None failed                                                                         | No defects; neither unit left the rail. Wheels need 60 in to fall in | Cleared                                   |

Wheels on cars 1 to 12 were not gaged before they went to the connecting carrier \[06\].

##### 3.3 Train operation

| **Item**                         | **Limit and citation**                                           | **Found**                                                                                                                                         | **Result**                         |
|----------------------------------|------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| Speed                            | 10 mph. 49 CFR 213.4(e)(1), 213.9(a); timetable Table 11-A, SI-6 | Highest 10.6 recorded = **9.8 mph** corrected                                                                                                     | Met                                |
| Brake test                       | 15 psi reduction or more, 49 CFR 232.215(a), SI-4                | 21 psi, then released \[04\]; complete at 0311 \[07\]                                                                                             | Met                                |
| Train handling                   | No limit                                                         | Throttle in notch 3, no automatic or independent brake, brake pipe 90 psi until the emergency \[04\]. Engineer felt no slack run in or out \[07\] | Cleared                            |
| Track 7 switch position          | Lined and locked for the North Lead, SI-9                        | Conductor saw it lined and locked; last known use August 31 \[07\]                                                                                | Met, as stated                     |
| Power                            | No six-axle units, SI-12                                         | Two four-axle units \[06\]                                                                                                                        | Met                                |
| Placarded cars on excepted track | 5 in a freight train, 49 CFR 213.4(e)(3)                         | **7**                                                                                                                                             | **Over.** Not the cause, section 5 |

The elevation in the curve balances about 13 mph. At 9.7 mph the train was not being thrown toward the outside rail.

##### 3.4 Human factors

The crew had been on duty 7.8 hours at the derailment, against a limit of 12 (49 U.S.C. 21103). No testing was called for; the log says damage, injury and release were below the post-accident levels \[07\]. Nothing in the record shows a crew action that caused or added to the derailment.

The engineer said the lead “rides rough in the curve” and that he had not reported it. He saw 10.5 mph on the screen. That agrees with the uncorrected recorder. The conductor judged the stop took 10 to 15 seconds; the recorder shows 30 \[04, 07\].

#### 4. Cause

##### 4.1 Primary cause: T110, wide gage due to defective or missing crossties

From 10+93 to 11+24 every tie failed. Both rails slid outward under load, 2 inches in total at 11+24, and gage reached 59-7/8 inches. Axle 2 of SHPX 464902 needs 59-25/32 to fall in. At the legal limit of 58-1/4 it would have had about 1-1/2 inches to spare, even with its 15/16-inch flange.

The other wide gage codes fit less well. Rail wear is slight, which rules out T113. The spikes are in place but lift because the wood is gone, so T111 is a result of the tie condition. Gage rods were an addition to the ties and not a replacement for them.

##### 4.2 Contributing cause: T112, broken gage rods

The rods at 10+92 and 11+10 were there to hold gage in this stretch and were already broken. From 10+58 to 11+36 only the ties were left. The record does not show how much load the rods had carried, or whether sound rods would have prevented the derailment.

##### 4.3 Other explanations

**Speed.** The Roadmaster’s memo \[09\] relies on 10.6 mph. That is the uncorrected reading. Corrected, the highest speed was 9.8 mph and the speed at the first mark was 9.7. Both are under 10.

**Worn flange on CRGX 18517.** The flange is 13/16 inch and past the limit. The evidence still rules it out as the cause:

- When the first mark was made, the worn wheel was at 9+41, 183 feet south of it (calculated). When the emergency was recorded about 8 seconds later, the car’s leading coupler was at 10+96 at most, still 28 feet short of 11+24.

- The rail tops are clean from 9+00 to 11+24 \[02\], so the car was still on the rail through that length.

- The flange mark at 12+22 (M6) is 98 feet past the first mark. No car ahead of SHPX 464902 shows any marks, so it was made by a later wheel, after wheels were already on the ground. The record does not show which one. With the car at rest, the worn wheel’s place under the car was 11+99, 23 feet short of the mark. That truck was out from under the car and where it stopped was not recorded.

- The conductor said the gray hopper was the first she **saw** go. She also said she could not tell what the cars ahead of it were doing, because the plastic hoppers block the view \[07\]. SHPX 464902 is one of those hoppers.

In fairness to this point: the worn wheelset needs only 59-21/32 inches to fall in, so gage at 11+24 was wide enough to drop it too when it arrived. That would also have been wide gage, after the train had already derailed.

**Track 7 switch.** The switch was lined and locked, fit on August 12, and broke with a fresh, full-section break and its rods bent north (M5) \[02, 07, 08\]. Wheels running inside the west rail since 11+24 struck the west point. Car 14’s axle 2 reached it one second before the emergency. It is where the train parted, and the derailment had started 94 feet earlier.

**Car rocking.** The engineer said there is “always some rocking in there” \[07\]. Crosslevel, and the side bearings and springs on SHPX 464902, are within limits, and the first mark is on the side of the rail head with nothing on top. That is a wheel dropping between the rails. A wheel rocking or climbing over leaves a mark on top.

##### 4.4 The Roadmaster’s memo, point by point

| **Memo of September 8 \[09\]**                                                   | **What the record shows**                                                                                                                                                                                                                                                    |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Widest gage to the first scrape is 57-7/8 and the limit is 58.                   | 57-7/8 is the empty reading. With movement it is 59-7/8. The limit at 11+24 is 58-1/4, because the track is excepted. 49 CFR 213.13, 213.4(e)(4).                                                                                                                            |
| Crosslevel is nowhere near 3 inches.                                             | Agreed. Largest is 1-5/8 empty, 1-7/8 under load.                                                                                                                                                                                                                            |
| Inspected June, July and August, on time, gage under 58 every time.              | On time: agreed. Under 58: empty only. August 12 was 58-1/2 under load, over 58-1/4.                                                                                                                                                                                         |
| The derailment was at the Track 7 switch. The mark at 12+22 is a wheel climbing. | The mark is real but is 98 ft north of the first mark, on track already struck. Wheels were on the ground from 11+24 to the switch.                                                                                                                                          |
| Flange at 13/16 on the barite car, past condemning.                              | Agreed, 49 CFR 215.103(a). The car was 183 ft away from 11+24 when the first wheel dropped.                                                                                                                                                                                  |
| The conductor saw that car go first.                                             | She said it was the first she saw, and that she could not see the ones ahead.                                                                                                                                                                                                |
| The scrape on the west rail is dragging equipment.                               | The scrape runs on without a break, and the ties beside it are struck from 11+25. It matches the rims of L2 and L1 on SHPX 464902, scored bright, L2 all round. A dragging part would not score a turning rim all round. Cars 1 to 12 were walked with no exceptions \[06\]. |
| Speed was 10.6 in a 10 mph zone and contributed.                                 | 9.8 mph corrected. Within the limit.                                                                                                                                                                                                                                         |
| The boxcar had two broken springs in one nest.                                   | Agreed. The breaks are bright and clean, so they are new. The car was two behind the first car off.                                                                                                                                                                          |
| Side bearings on the 14 car are at 3/4.                                          | Agreed for the A end. The rule is more than 3/4, 49 CFR 215.119(c). It meets the rule.                                                                                                                                                                                       |
| Cause E64C, with overspeed contributing.                                         | Not supported, for the reasons above.                                                                                                                                                                                                                                        |
| All bad ties from 10+70 to 13+30 are out and the switch is new.                  | The release lists 28 and 96 ties and a switch renewed except the frog \[10\]. Readings there support the repair: 57-1/8 in or less under load.                                                                                                                               |
| Nothing is over 57-3/4 and the lead is closed out.                               | 57-3/4 is the empty reading. Three stations are over 58 under load. Section 6.2.                                                                                                                                                                                             |

##### 4.5 What the record does not settle

- Which wheel made the flange mark at 12+22.

- Where the rear truck of CRGX 18517 left the rail.

- How much of the plate slide was there before Y-207 arrived, and how long before August 12 the gage was over the limit.

- The wheel dimensions of cars 1 to 12.

None of these changes the first mark, the first car or the gage found.

#### 5. Exceptions that did not cause the accident

- **Worn wheel, CRGX 18517.** L3 flange 13/16 inch, defective at 7/8 or less (49 CFR 215.103(a)). It was found after the accident and the wheelset has been changed \[06\].

- **Placarded cars on excepted track.** Y-207 had 7 cars required to be placarded: 5, 7, 8, 12, 19, 23 and 25. The limit is 5 in a freight train (49 CFR 213.4(e)(3)), and SI-4 makes a transfer a train. Cars 10 and 27 are class 9 and need no placard in domestic service (49 CFR 172.504(f)(9)). Car 21 was cleaned and purged. Residue cars count until cleaned and purged (49 CFR 172.514(b)).

- **Recorder wheel setting, BBGT 2031.** Set at 40 inches against 36-7/8 measured, so it reads about 8.5 percent high. As of September 9 nothing had been changed on the unit, and it went back to work on September 4 \[06\].

- **Recorder clock, BBGT 2031.** 01:02:30 behind the standard clock at download \[04\].

#### 6. Action taken

##### 6.1 What was done

| **Date**              | **What**                                                                                                                                           | **By**                                                    | **What shows it**                                          |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|------------------------------------------------------------|
| Sept. 2, 0326         | North Lead out of service, 0+00 to 28+00. Track 7 switch tagged                                                                                    | Trainmaster                                               | Log \[07\]                                                 |
| Sept. 2               | Final positions taped 0515 to 0630. Track notes and tie count 1430 to 1800                                                                         | Track inspector, section foreman                          | Track notes, sketch \[02, 03\]                             |
| Sept. 2               | Recorder downloaded at 0511, file good                                                                                                             | Mechanical foreman                                        | Recorder header \[04\]; report \[06\]                      |
| Sept. 2 to 3          | Six cars rerailed or lifted; all in the yard by 0240 on the 3rd                                                                                    | Contractor                                                | Log \[07\]; invoice on ledger \[11\]                       |
| Sept. 2 to 4          | Cars 13 to 19 and both locomotives inspected                                                                                                       | Mechanical foreman                                        | Report of Sept. 9 \[06\]                                   |
| By Sept. 4, 2115      | 28 ties 10+70 to 11+24, 96 ties 11+24 to 13+30, two track panels, switch renewed except the frog, ballast and two tamper passes. Gage rods removed | Track gang; contractor machines for the switch and panels | Release \[10\]; log \[07\]; ledger lines 1, 4 to 14 \[11\] |
| Sept. 5, 0415 to 0530 | Gage and rail movement taken at 30 stations, 10+00 to 14+49.5                                                                                      | Track inspector                                           | Gage check sheet \[10\]                                    |
| Sept. 5, 0545         | Returned to service at timetable speed, no restrictions. First train 0610; daily from Sept. 6                                                      | Roadmaster                                                | Release \[10\]; log \[07\]                                 |
| Sept. 8               | Car 19 repaired and released                                                                                                                       | Mechanical                                                | Report \[06\]                                              |
| By Sept. 9            | CRGX 18517 wheelset 3 changed out and tagged                                                                                                       | Mechanical                                                | Report \[06\]                                              |

**Evidence kept:** ties 30, 33 and 36 at the section house; the B end truck and both its wheelsets from SHPX 464902; wheelset 3 from CRGX 18517; the recorder file \[06, 07\]. The other old ties from 10+70 to 13+30 were loaded for disposal on September 8 \[07\].

##### 6.2 Where the North Lead stands

This is as of September 18, on the record in hand. The last measurement in it is from September 5, when movement was read at the rail base as BBGT 2018 was run over each spot \[10\].

| **Station**        | **Empty + west + east \[10\]**  | **Under load** | **Limit and citation**        | **Result**         |
|--------------------|---------------------------------|----------------|-------------------------------|--------------------|
| 10+62              | 57-5/8 + 1/4 + 3/8              | 58-1/4 in      | 58-1/4 in, 49 CFR 213.4(e)(4) | At the limit       |
| 10+77.5 to 13+25.5 | Widest at 13+25.5: 57 + 0 + 1/8 | 57-1/8 in      | 58-1/4 or 58 in               | Met                |
| 13+41              | 57-3/4 + 1/8 + 1/4              | 58-1/8 in      | 58 in, 49 CFR 213.53(b)       | **Over by 1/8 in** |
| 13+56.5            | 57-3/4 + 1/4 + 3/8              | **58-3/8 in**  | Same                          | **Over by 3/8 in** |
| 13+72              | 57-5/8 + 1/4 + 1/4              | 58-1/8 in      | Same                          | **Over by 1/8 in** |
| 13+87.5            | 57-1/2 + 1/4 + 1/4              | 58 in          | Same                          | At the limit       |

(picture: Line chart of gage on September 5 by station, empty and with movement added, against the limits. Three stations, 13+41, 13+56.5 and 13+72, are over 58 inches.)

Figure 2. Gage check of September 5, with rail movement added \[10\].

The renewed length is sound by these readings. The three stations over the limit are in the old ties just north of it, which the gage sheet notes as wheel cut. The derailed truck of SHPX 464902 ran over them (M8). They are in Class 1 track, so the 58-1/4 limit for excepted track does not apply, and 58-3/8 would exceed that as well.

49 CFR 213.9(b) lets track that fails Class 1 stay in use for up to 30 days if a qualified person determines it is safe and sets any conditions. The record has no such determination. The release gives “Max gage found 57-3/4, OK” and “Restrictions: None” \[10\].

##### 6.3 What is still open

- The three stations over the gage limit, 13+41 to 13+72, and the wheel-cut ties from 13+30 to 14+31. No later reading, repair or restriction is in the record.

- 10+62, at the limit. The ties south of 10+70 were not renewed; June’s report calls them poor from 10+50 \[08\]. The memo says the rest of the curve is on the Q4 tie program \[09\]. No reading was taken between 10+62 and 10+77.5.

- Gage rods. The release says “removed” and does not say whether that includes the sound one at 10+58, which is south of the work limits.

- Cars 14, 15, 17 and 18, waiting for owner approval; car 16, under repair (September 9) \[06\].

- The recorder wheel setting on BBGT 2031.

- The FRA filing, due October 30, 2026 (49 CFR 225.11).

- The connecting carrier’s request of September 11 for a copy of this report \[07\].

#### 7. Site diagram

(picture: Site diagram to scale along the track: the whole lead, marks and cars at rest, car positions when the first mark was made, and gage by station.)

Figure 3. Drawn from taped stations \[02\], the field sketch \[03\], the timetable \[01\] and calculated positions. Panel B east rail displacement and the Track 7 line are shown for location only.

#### Sources

| \[01\] | Timetable No. 9, pages 11 and 12, and Bulletin 26-118                       |
|--------|-----------------------------------------------------------------------------|
| \[02\] | Track inspector’s track notes, tie count, marks and final rest, September 2 |
| \[03\] | Field sketch, September 2                                                   |
| \[04\] | Event recorder, BBGT 2031, September 2                                      |
| \[05\] | Train list, Y-207, printed 0214 September 2                                 |
| \[06\] | Mechanical inspection, September 9                                          |
| \[07\] | Engineer’s and conductor’s statements, and trainmaster’s log                |
| \[08\] | Track inspection reports, June 10, July 8 and August 12                     |
| \[09\] | Roadmaster’s memo, September 8                                              |
| \[10\] | Track release and gage check, September 5                                   |
| \[11\] | Cost ledger as of September 11                                              |
| \[12\] | SP-14, Rev. 6                                                               |

#### Approval

Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> Director of Safety & Compliance  
> Buffalo Bayou & Gulf Terminal Railway Company

#### Data for FRA F 6180.54

For the Reporting Officer, in the order of SP-14 section 4.

| **Entry**                                   | **Value**                                    | **Note**                                                                              |
|---------------------------------------------|----------------------------------------------|---------------------------------------------------------------------------------------|
| **Date and time**                           | September 2, 2026, 3:18 a.m. CDT             | First wheel off, 03:18:02                                                             |
| **Place and track name**                    | Turkey Bend Yard, Houston, Texas. North Lead | Station 11+24                                                                         |
| **Type of track**                           | Yard                                         | Timetable Table 11-A                                                                  |
| **FRA track class**                         | X                                            | Excepted, 4+00 to 12+00                                                               |
| **Type of accident**                        | Derailment                                   |                                                                                       |
| **Speed**                                   | 10 mph, recorded                             | 9.7 corrected for wheel size; 10.5 as recorded                                        |
| **Train number, direction**                 | Y-207, north                                 |                                                                                       |

… (the rest is in the original file)
