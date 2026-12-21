# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cal\_cert\_APM-26-04417\_LC-118.pdf

[Open the file](inputs/Cal_cert_APM-26-04417_LC-118.pdf) · PDF, 3 KB

```
Alameda Point Metrology, Inc.   |   APM-26-04417   |   May be copied only in full
Page 1
Alameda Point Metrology, Inc.
Calibration certificate APM-26-04417
Customer
Farallon Access Systems, Inc., Qualification
Laboratory
Received
18-May-2026
Item
Load cell, compression, 500 N, with indicator,
asset LC-118
Calibrated
20-May-2026
Serial
LC 7741903 / IND 22086
Previous
calibration
12-Jun-2025, APM-25-05102,
found and left in tolerance
Method
CP-114, dead weight, increasing load, 3 runs,
mean
Conditions
21.4 °C, 47 %RH
Tolerance
±1.0 % of reading, 50 N to 500 N
Uncertainty (k=2)
0.25 % of reading
As found
Applied, N
50
100
150
200
300
400
Indicated, N
48.1
96.3
144.2
192.2
288.5
384.7
Error, % of reading
-4.0
-3.9
-4.0
-4.1
-4.0
-4.0
As left, after adjustment
Applied, N
50
100
150
200
300
400
Indicated, N
50.0
100.1
150.0
200.1
300.1
400.2
Error, % of reading
0.0
0.1
0.0
0.0
0.0
0.0
Remarks
Span adjusted. Zero return within 0.1 N. No visible damage. Standards traceable to NIST. Results apply only
to the item named above at the time of calibration.
Calibrated by: D. Ferreira      Reviewed by: T. Osei      Issued: 21-May-2026
```

## ECN-0231\_close\_current\_limit.pdf

[Open the file](inputs/ECN-0231_close_current_limit.pdf) · PDF, 4 KB

```
Farallon Access Systems, Inc.   |   ECN-0231   |   Form ENG-14 Rev F
Page 1
Farallon Access Systems, Inc. | Engineering Change Notice
ECN no.
ECN-0231
Date raised
7-Apr-2026
Title
Close current limit raised, cold close time-out
(E-27)
Effective
10-Apr-2026, all test gates; all
production from S/N 26-0031
Originator
Raymond Edwards, Controls
Product
FG-1000, FG-1000-W, Rev D
Firmware
3.2.4 to 3.3.1
Class
B, firmware parameter only
1. Reason
Four E-27 close time-outs at the Livermore yard between 19-Mar and 4-Apr, gates G1, G3, G6 and G2. All in
the early morning. The leaf runs down near the end of travel and stops short of the latch. The motor is sitting at
the close current limit when it happens. Nothing found wrong with the mechanics. Grease in the gearbox
stiffens in the cold and the drive has nothing in hand.
2. Change
Parameter P-117, close current limit, changed from 2.60 A to 3.30 A. P-117 limits motor current from close
command until latch or reversal. No other parameter changed. Opening profile, reversal delay P-122 (220 ms),
sensor logic and power-loss routine are the same code as 3.2.4. No change to parts or drawings.
3. Bench work
Engineering unit EU-2, drive unit soaked overnight at each temperature with thermocouple on the gearbox
housing. Lowest P-117 at which 20 of 20 closings reached the latch, stepped by 0.02 A:
Gearbox, °C
23
10
5
2
-2
-7
Lowest P-117 for full close, A
1.96
2.30
2.50
2.64
2.86
3.12
3.30 A chosen: 3.12 A plus a little in hand. Motor continuous rating is 4.5 A, so there is no thermal concern.
4. Checks on release
3.3.1 loaded on EU-2, 9-Apr, 23 °C: 20 cycles, all closed and latched. Loaded on FG-Q1 and G1 to G6 on
10-Apr, 20 cycles each, aisle clear, all good. Closing a touch quicker.
5. Effect on other documents
Item
Affected?
Note
Drawings FG-1000 Rev D, FG-1000-W Rev D
No
Firmware only
QTP-2207
No
Continue with next test in sequence on 3.3.1
Service manual SM-FG
Yes
Parameter table, next issue
Production load file
Yes
3.3.1 from S/N 26-0031. First lot for East Shore ships
with 3.3.1
6. Approval
Role
Name
Date
Controls
R. Edwards
7-Apr-2026
Test
M. Vasquez
8-Apr-2026
Production
A. Scott
9-Apr-2026
```

## FG-1140\_Technical\_Provisions\_Section\_11.pdf

[Open the file](inputs/FG-1140_Technical_Provisions_Section_11.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
East Shore Transit District   |   Contract FG-1140   |   Section 11, Fare Gates   |   Conformed 14-Aug-2025
Page 1
EAST SHORE TRANSIT DISTRICT
Contract FG-1140, Fare Gate Renewal
Technical Provisions, Section 11: Fare Gates
Conformed copy, Addenda 1 to 3 included. 14 August 2025
11.1 General
11.1.1  This Section covers the design, qualification and supply of two-leaf swing-barrier fare gates for
paid-area entry and exit. Fare readers, network equipment and central software are in Sections 12
and 13.
11.1.2  The Contractor shall supply standard aisles and wide aisles. Wide aisles shall be usable by customers
with wheelchairs, strollers and luggage. Both types shall use the same drive unit, controller and
firmware.
11.1.3  Gates will be installed at open-air and enclosed stations. The Contractor shall allow for salt air,
wind-blown dust and daily wash-down of the floor around the cabinets.
11.1.4  Qualification will be granted to one configuration, named by drawing revision and firmware version.
Gates delivered under this Contract shall be of the qualified configuration.
11.1.5  Cabinet finish, graphics and anchor bolts are reviewed as submittals under Section 01 33 00 and are
not part of qualification.
11.2 Performance
11.2.1  Clear opening. Wide aisles shall give at least 915 mm (36 in) between leaves with the barrier open,
from the floor to 1,100 mm. Standard aisles shall give at least 560 mm (22 in).
11.2.2  Opening time. From a valid open command to 90 percent of the clear opening shall take no more than
0.60 s in at least 95 percent of openings.
11.2.3  Closing time. From close command to closed and latched shall take no more than 0.90 s in at least 95
percent of closings with the aisle clear.
11.2.4  Closing force. When a closing leaf meets a person or object, the peak force shall not exceed 300 N and
the effective force shall not exceed 150 N, at any height from 300 mm to 1,100 mm. Effective force
is the mean force from the moment the force first rises above 50 N to the moment it last falls below
50 N. This applies to every gate in revenue service.
11.2.5  Obstruction detection. With a person or object in the path of the leaves, the gate shall stop or reopen
without contact in at least 99.0 percent of cases. This shall be demonstrated at 95 percent
confidence for each of three classes: adult, child of 900 mm height, and wheeled case. Clothing and
finish shall range from light to dark.
11.2.6  Sound. The sound pressure level produced by gate operation shall not exceed 65 dBA (LAeq over ten
cycles) at 1.0 m from the cabinet on any side.
11.2.7  Temperature. Gates shall open, close and latch in service at any ambient temperature from -7 °C to
49 °C (20 °F to 120 °F). The times in 11.2.2 and 11.2.3 apply over this range.

--- page 2 of 3 ---
East Shore Transit District   |   Contract FG-1140   |   Section 11, Fare Gates   |   Conformed 14-Aug-2025
Page 2
11.2.8  Loss of power. On loss of supply or on the station emergency signal, leaves shall open fully within 2.0
s and stay open without supply, over the range in 11.2.7. This function is part of the station exit
capacity in the District fire and life safety plan.
11.2.9  Enclosure. Cabinets shall meet IP54 to IEC 60529.
11.2.10  Electrostatic discharge. Gates shall meet performance criterion B of IEC 61000-4-2 at 8 kV contact
and 15 kV air discharge.
11.2.11  Supply. Gates shall operate normally from 108 V to 132 V, 60 Hz, single phase.
11.3 Reliability and service life
11.3.1  Mean cycles between failures. The gate shall show at least 400,000 mean cycles between chargeable
failures (MCBF). Compliance shall be demonstrated at 80 percent one-sided confidence in a test of
fixed length on not fewer than six gates. The test shall total not less than 6,000,000 cycles.
11.3.2  Failure. Any event in which the gate cannot perform a passage or goes out of service and which needs
a person to restore it, whether or not a cause is later found. An event that the gate clears by itself
within 30 s is not a failure. Loss of indication that does not affect passage is not a failure.
11.3.3  Chargeable failures. All failures are chargeable except:
(a)  those caused by the test rig, the yard supply or outside interference;
(b)  those caused directly by another failure that is itself counted;
(c)  repeats of the same fault on the same gate before the first repair, which count once with the first
event;
(d)  those whose cause the Contractor has corrected on every gate under test, where the correction
has been shown effective over at least 2,000,000 further aggregate cycles.
11.3.4  Life-limited parts. The Contractor shall list parts that need replacement at fixed intervals. No such
part shall need replacement more often than once in 12 months at the busiest aisle of the first lot.
The interval offered shall be no longer than the B10 life supported by test. Failure of a life-limited
part before its published interval is chargeable.
11.3.5  Design life. Frames and cabinets shall be designed for 20 years. This is shown by calculation under
submittal 11-06.
11.4 Qualification
11.4.1  The Contractor shall qualify the gate by test to a procedure accepted by the District, and shall give the
District at least 10 days notice of each test.
11.4.2  Measured results will be judged by simple acceptance against the stated limit. Measurement
uncertainty shall be reported at 95 percent coverage and is not added to or taken from the result.
11.4.3  Submittal 11-09, Qualification Test Report, shall be prepared by the Contractor and shall let a reader
who was not at the tests see what was tested, how, with what instruments and with what result, and
whether each requirement of 11.2 and 11.3 is met. Departures from procedure, failures and changes
made during the program shall be reported.
11.4.4  The District may release gates for revenue service in stages or with conditions where the report
supports it. Any condition on 11.2.4, 11.2.5 or 11.2.8 needs the written agreement of the District

--- page 3 of 3 ---
East Shore Transit District   |   Contract FG-1140   |   Section 11, Fare Gates   |   Conformed 14-Aug-2025
Page 3
Safety Manager.
11.4.5  Test gates remain the property of the Contractor. Records shall be held for seven years.
```

## First\_lot\_aisle\_cycles\_yr1.xlsx

[Open the file](inputs/First_lot_aisle_cycles_yr1.xlsx) · Excel workbook, 7 KB

**Sheet: Aisle cycles**

| East Shore Transit District - Fare Gate Renewal, first lot. Forecast gate cycles per aisle, year 1 |   |   |   |   |   |
|---|---|---|---|---|---|
| One cycle = gate opens and closes once. From fare system counts Oct 2025 to Mar 2026, grown 4 %. Year 1 day count: 255 weekdays, 52 Saturdays, 58 Sundays and holidays |   |   |   |   |   |
| Station | Aisle | Type | Weekday | Saturday | Sunday / holiday |
| Lakemont | L01 | Wide | 1040 | 540 | 400 |
| Lakemont | L02 | Standard | 2570 | 1500 | 1130 |
| Lakemont | L03 | Standard | 1580 | 800 | 630 |
| Lakemont | L04 | Standard | 1810 | 1080 | 700 |
| Lakemont | L05 | Standard | 2500 | 1370 | 970 |
| Lakemont | L06 | Standard | 780 | 450 | 320 |
| Lakemont | L07 | Standard | 3310 | 1980 | 1540 |
| Lakemont | L08 | Standard | 900 | 520 | 350 |
| Lakemont | L09 | Standard | 1740 | 920 | 720 |
| Lakemont | L10 | Standard | 2390 | 1310 | 980 |
| Lakemont | L11 | Standard | 2830 | 1430 | 1180 |
| Lakemont | L12 | Standard | 1420 | 840 | 620 |
| Lakemont | L13 | Standard | 2740 | 1570 | 1230 |
| Lakemont | L14 | Standard | 2140 | 1210 | 900 |
| Lakemont | L15 | Standard | 1700 | 950 | 680 |
| Lakemont | L16 | Standard | 1260 | 740 | 530 |
| Lakemont | L17 | Standard | 2230 | 1260 | 1000 |
| Lakemont | L18 | Standard | 2200 | 1190 | 990 |
| Lakemont | L19 | Standard | 2840 | 1600 | 1240 |
| Lakemont | L20 | Standard | 1410 | 830 | 640 |
| Lakemont | L21 | Standard | 2050 | 1190 | 910 |
| Lakemont | L22 | Wide | 2420 | 1260 | 960 |
| Harbor Street | H01 | Wide | 1180 | 690 | 520 |
| Harbor Street | H02 | Standard | 1290 | 680 | 550 |
| Harbor Street | H03 | Standard | 2290 | 1210 | 990 |
| Harbor Street | H04 | Standard | 690 | 370 | 310 |
| Harbor Street | H05 | Standard | 2140 | 1280 | 840 |
| Harbor Street | H06 | Standard | 1360 | 750 | 600 |
| Harbor Street | H07 | Standard | 2230 | 1150 | 920 |
| Harbor Street | H08 | Standard | 1530 | 830 | 690 |
| Harbor Street | H09 | Standard | 690 | 390 | 290 |
| Harbor Street | H10 | Standard | 1350 | 680 | 600 |
| Harbor Street | H11 | Standard | 1300 | 770 | 570 |
| Harbor Street | H12 | Standard | 2890 | 1730 | 1340 |
| Harbor Street | H13 | Standard | 2080 | 1170 | 940 |
| Harbor Street | H14 | Standard | 1290 | 710 | 550 |
| Harbor Street | H15 | Standard | 1830 | 940 | 750 |
| Harbor Street | H16 | Standard | 1040 | 620 | 430 |
| Harbor Street | H17 | Standard | 2440 | 1290 | 990 |
| Harbor Street | H18 | Standard | 2380 | 1430 | 950 |
| Harbor Street | H19 | Standard | 2410 | 1440 | 1090 |
| Harbor Street | H20 | Standard | 1250 | 710 | 480 |
| Harbor Street | H21 | Standard | 1790 | 1040 | 720 |
| Harbor Street | H22 | Standard | 1440 | 750 | 630 |
| Harbor Street | H23 | Standard | 2360 | 1360 | 900 |
| Harbor Street | H24 | Standard | 2300 | 1230 | 880 |
| Harbor Street | H25 | Standard | 780 | 430 | 330 |
| Harbor Street | H26 | Wide | 1770 | 1050 | 790 |

## MS-FG\_RevB\_maintenance\_schedule.docx

[Open the file](inputs/MS-FG_RevB_maintenance_schedule.docx) · Word document, 37 KB

#### MS-FG Rev B: Preventive maintenance schedule, FG-1000 series

Prepared by Alexis Scott, Product Support. Intervals are in cycles or calendar time, whichever comes first.

##### Routine service

| **Task**                                  | **Interval**               | **Time, min** |
|-------------------------------------------|----------------------------|---------------|
| Wipe sensor windows, check leaf edges     | Monthly                    | 10            |
| Check belt tension with gauge, 38 to 44 N | 250,000 cycles or 6 months | 15            |
| Clean cabinet floor, check weep hole      | 6 months                   | 10            |
| Check anchor bolts and leaf clamp bolts   | 12 months                  | 20            |
| Test loss-of-power opening                | 3 months                   | 5             |

##### Life-limited parts

| **Part**                 | **Part no.** | **Replace at**                | **Basis**                                      |
|--------------------------|--------------|-------------------------------|------------------------------------------------|
| Drive belt, one per gate | FA-41207     | 1,500,000 cycles or 24 months | Belt maker catalogue rating at nominal tension |
| Backup capacitor module  | FA-41330     | 7 years                       | Maker life curve at 45 °C                      |
| Latch solenoid           | FA-41118     | 5,000,000 cycles              | Maker rating                                   |
| Leaf edge strip          | FA-40960     | 5 years or when damaged       | Field experience, FG-800 series                |

##### Notes

Belt replacement takes two people about 2.5 h including tension and alignment. Belts are stocked in San Francisco, lead time from maker 5 weeks.

Gearbox DU-40 is greased for life. Do not add grease.

## QTP-2207\_RevC\_qualification\_test\_procedure.docx

[Open the file](inputs/QTP-2207_RevC_qualification_test_procedure.docx) · Word document, 71 KB

#### QTP-2207 Rev C: Qualification test procedure, fare gates FG-1000 and FG-1000-W

Contract FG-1140, East Shore Transit District. Prepared by M. Vasquez, checked by E. Schultz. Accepted by the District 27-Feb-2026 (A. Gray, letter ESTD-FG-0093).

##### 1. Purpose

To show that the fare gate meets Technical Provisions Section 11, clauses 11.2 and 11.3. Results go into the Qualification Test Report, QTR-2207, submittal 11-09.

##### 2. Gates under test

| **Gate** | **S/N**            | **Drawing**     | **Use**                          |
|----------|--------------------|-----------------|----------------------------------|
| FG-Q1    | 26-0017            | FG-1000-W Rev D | T-01 to T-06, T-08               |
| FG-Q2    | 26-0018            | FG-1000-W Rev D | T-09, T-10 at outside laboratory |
| G1 to G4 | 26-0021 to 26-0024 | FG-1000 Rev D   | T-07; G1 also T-01 clear opening |
| G5, G6   | 26-0025, 26-0026   | FG-1000-W Rev D | T-07                             |

Firmware at start of program: 3.2.4. Both gate types use drive unit DU-40, controller CB-26, drive belt FA-41207 and the same firmware. Standard and wide aisles have the same leaf inertia; the wide leaf is thinner.

##### 3. Sequence

| **Test** | **Title**                                 | **Clause**      | **Planned**        |
|----------|-------------------------------------------|-----------------|--------------------|
| T-01     | Inspection, clear opening, supply voltage | 11.2.1, 11.2.11 | 2 to 3-Mar         |
| T-02     | Opening and closing time                  | 11.2.2, 11.2.3  | 5-Mar              |
| T-03     | Closing force                             | 11.2.4          | 10-Mar             |
| T-04     | Obstruction detection                     | 11.2.5          | 21 to 24-Apr       |
| T-05     | Operation at temperature                  | 11.2.7          | 14 to 15-Apr       |
| T-06     | Sound                                     | 11.2.6          | 28-Apr             |
| T-07     | Endurance                                 | 11.3.1, 11.3.4  | 16-Mar to 11-May   |
| T-08     | Loss of power                             | 11.2.8          | With T-05          |
| T-09     | Dust and water                            | 11.2.9          | Outside laboratory |
| T-10     | Electrostatic discharge                   | 11.2.10         | Outside laboratory |

##### 4. Instruments

| **Asset**   | **Instrument**                                   | **Uncertainty (k=2)** | **Last calibrated** | **Due**     |
|-------------|--------------------------------------------------|-----------------------|---------------------|-------------|
| LC-118      | Load cell 500 N with indicator, on fixture CF-03 | 1.5 % of reading      | 12-Jun-2025         | 12-Jun-2026 |
| DAQ-06      | Data recorder, 1 kHz                             | 0.1 %                 | 9-Jan-2026          | 9-Jan-2027  |
| HT-02       | High-speed timer                                 | 0.005 s               | 3-Nov-2025          | 3-Nov-2026  |
| TM-07       | Tape, class I                                    | 0.5 mm                | 18-Aug-2025         | 18-Aug-2026 |
| PS-11       | Variable AC supply with meter                    | 0.5 V                 | 2-Dec-2025          | 2-Dec-2026  |
| SLM-04      | Sound level meter, class 1                       | 1.0 dB                | 27-Oct-2025         | 27-Oct-2026 |
| EC-2        | Walk-in chamber, air probe CH1                   | 0.8 °C                | 15-Jan-2026         | 15-Jan-2027 |
| TC-31 to 33 | Thermocouples, type T, CH2 to CH4                | 0.6 °C                | 15-Jan-2026         | 15-Jan-2027 |

##### 5. Tests

##### T-01 Inspection

Measure clear opening at 300, 700 and 1,100 mm with leaves open. Read back firmware and parameters. Run 50 cycles each at 108, 120 and 132 V.

##### T-02 Opening and closing time

Room temperature. 300 cycles, aisle clear. Opening: from open command at the controller input to 90 percent of clear opening. Closing: from close command to latch switch.

##### T-03 Closing force

Hold the load cell and 10 N/mm spring rigidly in the path of the closing edge, as in Figure 1. Obstruction sensors masked so that the leaf makes contact. Command close and record force and motor current at 1 kHz for at least 0.8 s.

Three runs each at Top (1,100 mm), Mid (700 mm) and Low (300 mm). Then three runs each at Mid with P-117 set to 2.30 A and 2.00 A, for the controls group.

For each run: take the mean of the first 100 ms, before contact, as zero and subtract it. Filter force with a second-order Butterworth low-pass at 100 Hz. Read the peak, and the effective force as defined in 11.2.4. The highest single run at any height is compared with the limit.

(picture)

Figure 1. Measuring points and fixture for T-03.

##### T-04 Obstruction detection

480 valid trials for each class: adult dummy, child dummy 900 mm, wheeled case. Spread over light, mid and dark finishes, two speeds, three lateral positions, indoor light and low sun (lamp LS-2 at 12° elevation), entry and exit side.

A trial is a detection if the leaves stop or reopen without touching the object. A trial is void only if the set-up fails, so that the object was not presented as planned or the gate was not commanded. Void trials are logged and repeated.

##### T-05 Operation at temperature

Gate powered in the chamber. Conditions: 23 °C, 49 °C, -7 °C. Soak for at least 2 h after chamber air reaches the set point and until the gate has stabilized for an operating test, as defined in MIL-STD-810H. Then 100 cycles, recording times as in T-02. Log chamber air, control board, gearbox housing and frame every 2 min.

##### T-06 Sound

LAeq over ten cycles at 1.0 m from the cabinet, 1.5 m high, at four sides, three runs each. Record the background at each position with the gate powered and still.

##### T-07 Endurance

Six gates at the Livermore yard, in the open under a canopy, cycled by passenger simulators day and night until the total passes 6,000,000 cycles. Log every stop, warning and repair with the gate counter. Failures are classed to 11.3.2 and 11.3.3. Preventive maintenance as in MS-FG.

At the end, remove and inspect the drive belts.

##### T-08 Loss of power

At each T-05 condition, straight after the 100 cycles. Remove mains with leaves closed, time to fully open. Ten trials. Restore mains and let the gate close between trials. On the last trial leave mains off 10 min and confirm the leaves stay open.

##### T-09 and T-10

IP5X and IPX4 to IEC 60529, and IEC 61000-4-2 at levels in 11.2.10, at an accredited laboratory on FG-Q2.

##### 6. Records

Raw data are kept as exported. Departures from this procedure are noted in the data and reported in QTR-2207.

## QTP-2207\_lab\_data\_T01-T08.xlsx

[Open the file](inputs/QTP-2207_lab_data_T01-T08.xlsx) · Excel workbook, 80 KB

**Sheet: T-01 checks**

| T-01 Inspection and functional checks, FG-Q1 (S/N 26-0017), FG-1000-W Rev D, firmware 3.2.4, 2 to 3-Mar-2026, J. Nichols |   |   |   |
|---|---|---|---|
| Check | Required | Found | Instrument |
| Clear opening, leaves open, at 300 mm height | 915 mm min | 921 mm | TM-07 |
| Clear opening at 700 mm | 915 mm min | 920 mm | TM-07 |
| Clear opening at 1100 mm | 915 mm min | 922 mm | TM-07 |
| Standard aisle G1 (26-0021), clear opening at 300 mm, 3-Mar | 560 mm min | 566 mm | TM-07 |
| Standard aisle G1, clear opening at 700 mm | 560 mm min | 565 mm | TM-07 |
| Standard aisle G1, clear opening at 1100 mm | 560 mm min | 567 mm | TM-07 |
| 50 cycles at 108 VAC | All complete | 50 of 50 | PS-11 |
| 50 cycles at 120 VAC | All complete | 50 of 50 | PS-11 |
| 50 cycles at 132 VAC | All complete | 50 of 50 | PS-11 |
| Firmware read-back | - | 3.2.4, P-117 = 2.60 A, P-122 = 220 ms | Service tool |
| Visual, workmanship | No defects | Scratch on left shroud, touched up | - |

**Sheet: T-02 times**

| T-02 Opening and closing time, FG-Q1, firmware 3.2.4, 5-Mar-2026, room 22.6 °C. High-speed timer HT-02, ±0.005 s |   |   |
|---|---|---|
| Cycle | Opening time, s (command to 90 % clear) | Closing time, s (command to latched) |
| 1 | 0.475 | 0.797 |
| 2 | 0.512 | 0.816 |
| 3 | 0.499 | 0.78 |
| 4 | 0.52 | 0.798 |
| 5 | 0.509 | 0.789 |
| 6 | 0.44 | 0.815 |
| 7 | 0.534 | 0.772 |
| 8 | 0.501 | 0.782 |
| 9 | 0.528 | 0.797 |
| 10 | 0.44 | 0.752 |
| 11 | 0.459 | 0.769 |
| 12 | 0.532 | 0.806 |
| 13 | 0.492 | 0.746 |
| 14 | 0.488 | 0.757 |
| 15 | 0.538 | 0.765 |
| 16 | 0.565 | 0.769 |
| 17 | 0.534 | 0.791 |
| 18 | 0.511 | 0.739 |
| 19 | 0.542 | 0.758 |
| 20 | 0.498 | 0.773 |
| 21 | 0.526 | 0.762 |
| 22 | 0.459 | 0.752 |
| 23 | 0.565 | 0.759 |
| 24 | 0.454 | 0.742 |
| 25 | 0.533 | 0.757 |
| 26 | 0.514 | 0.813 |
| 27 | 0.471 | 0.751 |
| 28 | 0.44 | 0.756 |
| 29 | 0.49 | 0.763 |
| 30 | 0.532 | 0.784 |
| 31 | 0.493 | 0.792 |
| 32 | 0.462 | 0.792 |
| 33 | 0.499 | 0.74 |
| 34 | 0.494 | 0.771 |
| 35 | 0.497 | 0.774 |
| 36 | 0.486 | 0.786 |
| 37 | 0.55 | 0.786 |
| 38 | 0.44 | 0.773 |
| 39 | 0.518 | 0.759 |
| 40 | 0.528 | 0.818 |
| 41 | 0.474 | 0.781 |
| 42 | 0.525 | 0.814 |
| 43 | 0.48 | 0.75 |
| 44 | 0.492 | 0.795 |
| 45 | 0.513 | 0.785 |
| 46 | 0.51 | 0.807 |
| 47 | 0.464 | 0.766 |
| 48 | 0.479 | 0.791 |
| 49 | 0.561 | 0.786 |
| 50 | 0.615 | 0.744 |
| 51 | 0.479 | 0.772 |
| 52 | 0.5 | 0.794 |
| 53 | 0.484 | 0.784 |
| 54 | 0.541 | 0.784 |
| 55 | 0.489 | 0.767 |
| 56 | 0.453 | 0.801 |
| 57 | 0.45 | 0.839 |
| 58 | 0.534 | 0.775 |

… (242 more rows in the original file)

**Sheet: T-04 detection**

| T-04 Obstruction detection trials, FG-Q1, firmware 3.3.1, 21 to 24-Apr-2026, J. Nichols and night shift. DETECT = leaves stop or reopen without touching the object |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Trial | Date | Time | Object | Clothing / finish | Speed | Lateral position | Light | Side | Result | Note |
| 1 | 21-Apr-2026 | 07:30 | Adult dummy | Dark | 0.5 m/s | Left | Low sun | Entry | DETECT |   |
| 2 | 21-Apr-2026 | 07:31 | Adult dummy | Light | 1.2 m/s | Centre | Indoor | Exit | DETECT |   |
| 3 | 21-Apr-2026 | 07:35 | Adult dummy | Dark | 1.2 m/s | Right | Indoor | Entry | DETECT |   |
| 4 | 21-Apr-2026 | 07:37 | Adult dummy | Light | 1.2 m/s | Left | Low sun | Entry | DETECT |   |
| 5 | 21-Apr-2026 | 07:40 | Adult dummy | Mid | 0.5 m/s | Left | Indoor | Entry | DETECT |   |
| 6 | 21-Apr-2026 | 07:42 | Adult dummy | Mid | 1.2 m/s | Right | Low sun | Exit | DETECT |   |
| 7 | 21-Apr-2026 | 07:44 | Adult dummy | Dark | 0.5 m/s | Right | Low sun | Entry | DETECT |   |
| 8 | 21-Apr-2026 | 07:46 | Adult dummy | Light | 0.5 m/s | Right | Low sun | Exit | DETECT |   |
| 9 | 21-Apr-2026 | 07:49 | Adult dummy | Mid | 0.5 m/s | Right | Indoor | Entry | DETECT |   |
| 10 | 21-Apr-2026 | 07:52 | Adult dummy | Light | 0.5 m/s | Right | Indoor | Exit | DETECT |   |
| 11 | 21-Apr-2026 | 07:55 | Adult dummy | Dark | 1.2 m/s | Right | Low sun | Entry | DETECT |   |
| 12 | 21-Apr-2026 | 07:58 | Adult dummy | Dark | 1.2 m/s | Left | Indoor | Exit | DETECT |   |
| 13 | 21-Apr-2026 | 08:00 | Adult dummy | Light | 1.2 m/s | Right | Low sun | Entry | DETECT |   |
| 14 | 21-Apr-2026 | 08:03 | Adult dummy | Dark | 1.2 m/s | Right | Indoor | Entry | DETECT |   |
| 15 | 21-Apr-2026 | 08:05 | Adult dummy | Light | 1.2 m/s | Left | Low sun | Entry | DETECT |   |
| 16 | 21-Apr-2026 | 08:07 | Adult dummy | Mid | 1.2 m/s | Right | Indoor | Exit | DETECT |   |
| 17 | 21-Apr-2026 | 08:10 | Adult dummy | Light | 1.2 m/s | Right | Low sun | Exit | DETECT |   |
| 18 | 21-Apr-2026 | 08:12 | Adult dummy | Mid | 0.5 m/s | Left | Indoor | Exit | DETECT |   |
| 19 | 21-Apr-2026 | 08:15 | Adult dummy | Mid | 1.2 m/s | Centre | Low sun | Exit | DETECT |   |
| 20 | 21-Apr-2026 | 08:17 | Adult dummy | Light | 0.5 m/s | Right | Indoor | Exit | DETECT |   |
| 21 | 21-Apr-2026 | 08:19 | Adult dummy | Dark | 0.5 m/s | Left | Indoor | Exit | DETECT |   |
| 22 | 21-Apr-2026 | 08:22 | Adult dummy | Light | 1.2 m/s | Left | Indoor | Entry | DETECT |   |
| 23 | 21-Apr-2026 | 08:24 | Adult dummy | Mid | 0.5 m/s | Right | Indoor | Entry | DETECT |   |
| 24 | 21-Apr-2026 | 08:28 | Adult dummy | Light | 0.5 m/s | Right | Indoor | Exit | DETECT |   |
| 25 | 21-Apr-2026 | 08:30 | Adult dummy | Mid | 0.5 m/s | Left | Low sun | Exit | DETECT |   |
| 26 | 21-Apr-2026 | 08:32 | Adult dummy | Dark | 0.5 m/s | Centre | Indoor | Entry | DETECT |   |
| 27 | 21-Apr-2026 | 08:35 | Adult dummy | Light | 0.5 m/s | Right | Low sun | Entry | DETECT |   |
| 28 | 21-Apr-2026 | 08:36 | Adult dummy | Mid | 1.2 m/s | Centre | Low sun | Entry | DETECT |   |
| 29 | 21-Apr-2026 | 08:39 | Adult dummy | Light | 1.2 m/s | Centre | Indoor | Exit | DETECT |   |
| 30 | 21-Apr-2026 | 08:42 | Adult dummy | Mid | 1.2 m/s | Left | Low sun | Exit | DETECT |   |
| 31 | 21-Apr-2026 | 08:44 | Adult dummy | Dark | 1.2 m/s | Right | Low sun | Entry | DETECT |   |
| 32 | 21-Apr-2026 | 08:46 | Adult dummy | Dark | 1.2 m/s | Left | Low sun | Exit | DETECT |   |
| 33 | 21-Apr-2026 | 08:48 | Adult dummy | Light | 1.2 m/s | Centre | Indoor | Exit | DETECT |   |
| 34 | 21-Apr-2026 | 08:51 | Adult dummy | Mid | 1.2 m/s | Left | Low sun | Exit | DETECT |   |
| 35 | 21-Apr-2026 | 08:54 | Adult dummy | Dark | 1.2 m/s | Right | Low sun | Entry | DETECT |   |
| 36 | 21-Apr-2026 | 08:56 | Adult dummy | Light | 1.2 m/s | Left | Indoor | Entry | DETECT |   |
| 37 | 21-Apr-2026 | 08:58 | Adult dummy | Light | 1.2 m/s | Left | Low sun | Exit | DETECT |   |
| 38 | 21-Apr-2026 | 09:01 | Adult dummy | Dark | 0.5 m/s | Centre | Indoor | Exit | DETECT |   |
| 39 | 21-Apr-2026 | 09:04 | Adult dummy | Mid | 1.2 m/s | Left | Low sun | Entry | DETECT |   |
| 40 | 21-Apr-2026 | 09:06 | Adult dummy | Mid | 0.5 m/s | Right | Low sun | Exit | DETECT |   |
| 41 | 21-Apr-2026 | 09:09 | Adult dummy | Mid | 1.2 m/s | Right | Indoor | Exit | DETECT |   |
| 42 | 21-Apr-2026 | 09:11 | Adult dummy | Dark | 1.2 m/s | Left | Indoor | Exit | DETECT |   |
| 43 | 21-Apr-2026 | 09:13 | Adult dummy | Mid | 1.2 m/s | Right | Low sun | Entry | DETECT |   |
| 44 | 21-Apr-2026 | 09:15 | Adult dummy | Dark | 0.5 m/s | Right | Indoor | Exit | DETECT |   |
| 45 | 21-Apr-2026 | 09:17 | Adult dummy | Dark | 0.5 m/s | Left | Low sun | Exit | DETECT |   |
| 46 | 21-Apr-2026 | 09:18 | Adult dummy | Mid | 0.5 m/s | Right | Low sun | Exit | DETECT |   |
| 47 | 21-Apr-2026 | 09:20 | Adult dummy | Mid | 0.5 m/s | Centre | Low sun | Entry | DETECT |   |
| 48 | 21-Apr-2026 | 09:22 | Adult dummy | Mid | 0.5 m/s | Right | Indoor | Exit | DETECT |   |
| 49 | 21-Apr-2026 | 09:24 | Adult dummy | Dark | 0.5 m/s | Right | Indoor | Exit | DETECT |   |
| 50 | 21-Apr-2026 | 09:26 | Adult dummy | Light | 1.2 m/s | Centre | Low sun | Exit | DETECT |   |
| 51 | 21-Apr-2026 | 09:28 | Adult dummy | Dark | 1.2 m/s | Centre | Indoor | Exit | DETECT |   |
| 52 | 21-Apr-2026 | 09:31 | Adult dummy | Light | 1.2 m/s | Left | Indoor | Entry | DETECT |   |
| 53 | 21-Apr-2026 | 09:33 | Adult dummy | Light | 1.2 m/s | Centre | Indoor | Entry | DETECT |   |
| 54 | 21-Apr-2026 | 09:35 | Adult dummy | Mid | 0.5 m/s | Centre | Low sun | Entry | DETECT |   |
| 55 | 21-Apr-2026 | 09:37 | Adult dummy | Mid | 0.5 m/s | Centre | Low sun | Exit | DETECT |   |
| 56 | 21-Apr-2026 | 09:39 | Adult dummy | Light | 1.2 m/s | Right | Indoor | Entry | DETECT |   |
| 57 | 21-Apr-2026 | 09:43 | Adult dummy | Dark | 0.5 m/s | Centre | Indoor | Entry | DETECT |   |
| 58 | 21-Apr-2026 | 09:44 | Adult dummy | Light | 0.5 m/s | Centre | Indoor | Exit | DETECT |   |

… (1,387 more rows in the original file)

**Sheet: T-06 sound**

| T-06 Sound, FG-Q1, firmware 3.3.1, 28-Apr-2026, assembly hall (ventilation could not be shut down). Meter SLM-04 class 1, field calibration 94.0 / 94.0 dB |   |   |   |
|---|---|---|---|
| LAeq over 10 open and close cycles, meter 1.0 m from cabinet, 1.5 m high. Background: gate powered, not cycling, 60 s LAeq |   |   |   |
| Position | Run | Gate cycling, dBA | Background, dBA |
| P1 entry side | 1 | 63.4 | 58.3 |
| P1 entry side | 2 | 63.2 | 58.4 |
| P1 entry side | 3 | 63.5 | 58.3 |
| P2 motor cabinet side | 1 | 65.5 | 58.6 |
| P2 motor cabinet side | 2 | 65.6 | 58.7 |
| P2 motor cabinet side | 3 | 65.4 | 58.5 |
| P3 exit side | 1 | 63.8 | 58.4 |
| P3 exit side | 2 | 63.6 | 58.5 |
| P3 exit side | 3 | 63.7 | 58.4 |
| P4 far cabinet side | 1 | 62.5 | 58.2 |
| P4 far cabinet side | 2 | 62.7 | 58.2 |
| P4 far cabinet side | 3 | 62.6 | 58.3 |

**Sheet: T-05 temperature**

| T-05 Operation at temperature, FG-Q1, firmware 3.3.1, chamber EC-2, 14 to 15-Apr-2026. 100 cycles at each condition |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Condition | Start | Cycles | Opened, closed and latched | Opening, 95th percentile, s | Closing, 95th percentile, s | Closing, longest, s | Note |
| 23 °C | 14-Apr 10:00 | 100 | 100 | 0.543 | 0.794 | 0.821 |   |
| 49 °C | 15-Apr 07:30 | 100 | 100 | 0.545 | 0.771 | 0.803 | Soak overnight |
| -7 °C | 15-Apr 12:03 | 100 | 100 | 0.557 | 0.808 | 0.832 | Soak 2 h 03 min from chamber at -7 °C |

**Sheet: T-08 power loss**

| T-08 Opening on loss of mains, FG-Q1, firmware 3.3.1. Time from mains off to leaves fully open. 10 min hold checked on the tenth trial. Timer HT-02 |   |   |   |   |
|---|---|---|---|---|
| Condition | Time | Trial | Time to fully open, s | Stayed open |
| 23 °C | 14-Apr 10:22 | 1 | 1.25 | Yes |
| 23 °C | 14-Apr 10:24 | 2 | 1.22 | Yes |
| 23 °C | 14-Apr 10:26 | 3 | 1.21 | Yes |
| 23 °C | 14-Apr 10:28 | 4 | 1.26 | Yes |
| 23 °C | 14-Apr 10:30 | 5 | 1.18 | Yes |
| 23 °C | 14-Apr 10:32 | 6 | 1.28 | Yes |
| 23 °C | 14-Apr 10:34 | 7 | 1.26 | Yes |
| 23 °C | 14-Apr 10:36 | 8 | 1.28 | Yes |
| 23 °C | 14-Apr 10:38 | 9 | 1.28 | Yes |
| 23 °C | 14-Apr 10:40 | 10 | 1.18 | Yes (10 min) |
| 49 °C | 15-Apr 07:50 | 1 | 1.15 | Yes |
| 49 °C | 15-Apr 07:52 | 2 | 1.13 | Yes |
| 49 °C | 15-Apr 07:54 | 3 | 1.13 | Yes |
| 49 °C | 15-Apr 07:56 | 4 | 1.19 | Yes |
| 49 °C | 15-Apr 07:58 | 5 | 1.14 | Yes |
| 49 °C | 15-Apr 08:00 | 6 | 1.16 | Yes |
| 49 °C | 15-Apr 08:02 | 7 | 1.13 | Yes |
| 49 °C | 15-Apr 08:04 | 8 | 1.18 | Yes |
| 49 °C | 15-Apr 08:06 | 9 | 1.19 | Yes |
| 49 °C | 15-Apr 08:08 | 10 | 1.14 | Yes (10 min) |
| -7 °C | 15-Apr 12:26 | 1 | 1.39 | Yes |
| -7 °C | 15-Apr 12:28 | 2 | 1.38 | Yes |
| -7 °C | 15-Apr 12:30 | 3 | 1.34 | Yes |
| -7 °C | 15-Apr 12:32 | 4 | 1.35 | Yes |
| -7 °C | 15-Apr 12:34 | 5 | 1.39 | Yes |
| -7 °C | 15-Apr 12:36 | 6 | 1.42 | Yes |
| -7 °C | 15-Apr 12:38 | 7 | 1.41 | Yes |
| -7 °C | 15-Apr 12:40 | 8 | 1.41 | Yes |
| -7 °C | 15-Apr 12:42 | 9 | 1.35 | Yes |
| -7 °C | 15-Apr 12:44 | 10 | 1.42 | Yes (10 min) |

## Quick-look\_results\_2026-05-22.eml

[Open the file](inputs/Quick-look_results_2026-05-22.eml) · email, 2 KB

```
From: Mason Vasquez <mvasquez@farallon-access.com>
To: Kayla Pierce <kpierce@farallon-access.com>
Cc: Eric Schultz <eschultz@farallon-access.com>, Raymond Edwards <redwards@farallon-access.com>
Date: Fri, 22 May 2026 16:48:10 -0700
Subject: QTP-2207 quick-look results

Kayla,

Testing is finished and everything is in the folder. Quick look below, done from the
logs as they stand. It is for your report, not for sending out as is.

Test   Clause            Quick-look result                                Status
T-01   11.2.1            Clear opening 920 mm wide, 565 mm standard       PASS
T-01   11.2.11           150 of 150 cycles, 108 to 132 V                  PASS
T-02   11.2.2 / 11.2.3   95th pct inside 0.60 s and 0.90 s                PASS
T-03   11.2.4            Peak 240 N, effective 140 N (about), worst = Top PASS
T-04   11.2.5            2 misses in 1,440 valid trials, 99.86 %          PASS
T-05   11.2.7            300 of 300 cycles, all three temperatures        PASS
T-06   11.2.6            65.6 dBA at P2, limit 65                         FAIL
T-07   11.3.1            8 chargeable in 6.0 M cycles, MCBF 750,000       PASS
T-07   11.3.4            Belt interval 1.5 M cycles per MS-FG             PASS
T-08   11.2.8            1.4 s slowest                                    PASS
T-09   11.2.9            IP54, RC-26-1183                                 PASS
T-10   11.2.10           Criterion B, RC-26-1183                          PASS

So one open item, the noise at the motor side. Joseph thinks a foam liner on the
cabinet door would get us a couple of dB.

On T-07, Raymond's change went in on 10 April and we ran 3.3 million cycles after it
with no E-27 on any gate, so I took the four cold ones off the list. The 2 E-40s had no
fault found.

LC-118 went out for its yearly calibration on the 18th, certificate is in the folder.
First lot load file is 3.3.1.

I'm at the Livermore yard until the 12th taking the rig down, and reception is poor.

Mason
```

## RC-26-1183\_IP54\_and\_ESD\_report.pdf

[Open the file](inputs/RC-26-1183_IP54_and_ESD_report.pdf) · PDF, 4 KB

```
Redwood Coast Compliance Laboratories   |   RC-26-1183   |   Results apply to the sample tested
Page 1
Redwood Coast Compliance Laboratories
Test report RC-26-1183, fare gate FG-1000-W
Client
Farallon Access Systems, Inc., San Francisco
Sample
FG-Q2, S/N 26-0018, drawing FG-1000-W Rev D, firmware 3.2.4. Received 23-Mar-2026 in good
order
Tests
IEC 60529 IP5X and IPX4; IEC 61000-4-2 electrostatic discharge
Dates
25-Mar to 2-Apr-2026
Test engineer
Paul Griffin
Result
IP54: complies. ESD: criterion B met.
1. Dust, IP5X
Dust chamber DC-01, talc, category 2 enclosure (no vacuum), 8 h, gate powered and idle. Light film on the
cabinet floor at the cable entry, about 0.3 g. None on the controller, drive or sensor windows inside. Gate ran
50 cycles after the test. Meets IP5X.
2. Water, IPX4
Oscillating tube, 180° each side of vertical, 10 min, water 14 °C, flow 0.07 L/min per hole. Gate cycling. 4 mL
found in the base tray, drained by the weep hole. Nothing on live parts. Insulation resistance 500 V DC: above
200 MΩ before and after. Meets IPX4.
3. Electrostatic discharge
Ten discharges per point per polarity, at 1 s intervals. Ambient 22.1 °C, 38 %RH.
Point
Type
Level
Observation
Criterion
Cabinet lid, four corners
Contact
±2, ±4, ±8 kV
No effect
A
Leaf edge strip
Air
±2, ±4, ±8, ±15 kV
No effect
A
Pictogram window
Air
±2, ±4, ±8, ±15 kV
Display blinked at ±15 kV, came back
within 1 s
B
Sensor bar SB-1, SB-2
Air
±2, ±4, ±8, ±15 kV
No effect up to ±8 kV. At -15 kV, one E-12
warning, cleared by itself in 5 s. Leaves
went to open and back to normal
B
Horizontal and vertical
coupling planes
Contact
±2, ±4, ±8 kV
No effect
A
4. Instruments
Instrument
Asset
Calibration due
ESD simulator
ES-09
14-Nov-2026
Oscillating tube flow meter
FM-22
3-Sep-2026
Insulation tester
IR-05
22-Jan-2027
Balance, 0.01 g
BL-03
8-Aug-2026
Signed: P. Griffin, 8-Apr-2026. Checked: L. Amaro, 9-Apr-2026.
```

## T-03\_closing\_force\_traces\_2026-03-10.csv

[Open the file](inputs/T-03_closing_force_traces_2026-03-10.csv) · CSV table, 134 KB

| # Farallon Access Systems - Qualification Laboratory | DAQ export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| # Test: QTP-2207 Rev C | T-03 closing force   Date: 2026-03-10   Operator: J. Nichols |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Gate: FG-Q1 (S/N 26-0017)   Firmware: 3.2.4   Barrier leaf: left   Room: 22.8 C | 44 %RH |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Force: LC-118 on compression fixture CF-03 (10 N/mm); Current: drive monitor output | close positive |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Sample rate 1000 Hz | no filter applied on export. Force as indicated | not zeroed. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # Run | Position | P-117\_A: R01 | Top | 2.60 \| R02 | Top | 2.60 \| R03 | Top | 2.60 \| R04 | Mid | 2.60 \| R05 | Mid | 2.60 \| R06 | Mid | 2.60 \| R07 | Low |
| time\_s | R01\_F\_N | R01\_I\_A | R02\_F\_N | R02\_I\_A | R03\_F\_N | R03\_I\_A | R04\_F\_N | R04\_I\_A | R05\_F\_N | R05\_I\_A | R06\_F\_N | R06\_I\_A | R07\_F\_N | R07\_I\_A | R08\_F\_N |
| 0.0 | 3.0 | 1.181 | 4.4 | 1.145 | 7.7 | 1.178 | 4.8 | 1.168 | 3.1 | 1.146 | 4.1 | 1.144 | 5.7 | 1.172 | 6.2 |
| 0.001 | 4.6 | 1.197 | 3.5 | 1.214 | 5.0 | 1.172 | 6.6 | 1.154 | 4.2 | 1.18 | 3.0 | 1.179 | 0.7 | 1.163 | 6.3 |
| 0.002 | 5.7 | 1.18 | 2.9 | 1.19 | 4.2 | 1.208 | 5.4 | 1.179 | 5.2 | 1.168 | 7.5 | 1.161 | 2.5 | 1.213 | 5.7 |
| 0.003 | 6.1 | 1.195 | 8.4 | 1.172 | 7.1 | 1.173 | 6.8 | 1.176 | 6.4 | 1.22 | 4.6 | 1.174 | 3.4 | 1.193 | 4.1 |
| 0.004 | 4.5 | 1.177 | 4.9 | 1.226 | 3.4 | 1.165 | 3.8 | 1.213 | 6.1 | 1.159 | 4.3 | 1.185 | 4.0 | 1.179 | 6.4 |
| 0.005 | 3.0 | 1.176 | 4.4 | 1.166 | 6.9 | 1.168 | 3.8 | 1.195 | 3.8 | 1.163 | 7.2 | 1.18 | 3.8 | 1.21 | 5.6 |
| 0.006 | 6.6 | 1.161 | 5.0 | 1.181 | 4.9 | 1.209 | 5.7 | 1.163 | 4.9 | 1.15 | 8.9 | 1.176 | 3.7 | 1.155 | 4.4 |
| 0.007 | 3.3 | 1.2 | 5.2 | 1.15 | 6.9 | 1.134 | 6.6 | 1.168 | 4.8 | 1.182 | 7.7 | 1.161 | 2.4 | 1.199 | 5.0 |
| 0.008 | 6.6 | 1.203 | 6.9 | 1.147 | 3.9 | 1.172 | 7.1 | 1.16 | 6.1 | 1.195 | 4.8 | 1.164 | 3.9 | 1.184 | 4.3 |
| 0.009 | 4.9 | 1.202 | 6.7 | 1.156 | 7.8 | 1.172 | 5.9 | 1.182 | 3.3 | 1.179 | 7.4 | 1.212 | 4.0 | 1.179 | 5.7 |
| 0.01 | 3.8 | 1.182 | 7.1 | 1.203 | 5.5 | 1.142 | 6.1 | 1.184 | 5.4 | 1.204 | 6.7 | 1.188 | 4.2 | 1.137 | 2.7 |
| 0.011 | 6.0 | 1.161 | 5.9 | 1.18 | 5.7 | 1.171 | 6.0 | 1.171 | 2.6 | 1.165 | 6.4 | 1.187 | 2.6 | 1.202 | 4.5 |
| 0.012 | 3.8 | 1.172 | 4.3 | 1.195 | 6.6 | 1.202 | 2.6 | 1.199 | 3.6 | 1.18 | 6.4 | 1.187 | 4.1 | 1.206 | 4.8 |
| 0.013 | 4.9 | 1.16 | 5.9 | 1.181 | 7.6 | 1.208 | 4.3 | 1.177 | 5.1 | 1.186 | 4.9 | 1.182 | 4.2 | 1.18 | 5.2 |
| 0.014 | 6.1 | 1.201 | 7.2 | 1.171 | 5.7 | 1.218 | 7.6 | 1.186 | 5.5 | 1.173 | 7.1 | 1.179 | 3.9 | 1.16 | 6.4 |
| 0.015 | 3.7 | 1.178 | 4.1 | 1.166 | 6.6 | 1.2 | 5.0 | 1.197 | 4.8 | 1.188 | 4.3 | 1.188 | 4.4 | 1.166 | 3.5 |
| 0.016 | 5.8 | 1.198 | 3.6 | 1.15 | 6.5 | 1.172 | 6.6 | 1.186 | 5.0 | 1.195 | 5.8 | 1.209 | 4.3 | 1.175 | 2.8 |
| 0.017 | 4.9 | 1.177 | 4.5 | 1.191 | 4.9 | 1.17 | 5.9 | 1.191 | 3.4 | 1.204 | 8.4 | 1.225 | 4.9 | 1.183 | 4.7 |
| 0.018 | 5.6 | 1.21 | 6.9 | 1.184 | 7.8 | 1.175 | 6.5 | 1.213 | 5.2 | 1.159 | 7.4 | 1.201 | 3.6 | 1.106 | 3.8 |
| 0.019 | 4.5 | 1.186 | 5.5 | 1.195 | 8.3 | 1.192 | 9.1 | 1.157 | 5.0 | 1.146 | 4.7 | 1.171 | 1.9 | 1.171 | 4.9 |
| 0.02 | 4.4 | 1.188 | 3.7 | 1.203 | 7.7 | 1.17 | 6.3 | 1.175 | 1.7 | 1.214 | 5.3 | 1.172 | 2.2 | 1.198 | 5.5 |
| 0.021 | 6.3 | 1.183 | 4.4 | 1.181 | 4.0 | 1.175 | 7.6 | 1.171 | 4.8 | 1.163 | 4.1 | 1.174 | 1.8 | 1.193 | 5.0 |
| 0.022 | 3.6 | 1.178 | 3.8 | 1.181 | 5.0 | 1.17 | 4.6 | 1.167 | 5.7 | 1.138 | 4.4 | 1.208 | 3.2 | 1.12 | 3.7 |
| 0.023 | 4.7 | 1.14 | 4.5 | 1.179 | 4.5 | 1.132 | 7.4 | 1.17 | 3.6 | 1.163 | 7.3 | 1.156 | 1.9 | 1.156 | 4.2 |
| 0.024 | 4.5 | 1.184 | 8.4 | 1.196 | 6.3 | 1.166 | 6.3 | 1.21 | 2.9 | 1.228 | 6.5 | 1.162 | 4.9 | 1.213 | 4.0 |
| 0.025 | 5.9 | 1.209 | 7.1 | 1.171 | 6.0 | 1.193 | 5.3 | 1.163 | 3.2 | 1.178 | 5.6 | 1.188 | 5.1 | 1.156 | 5.2 |
| 0.026 | 3.0 | 1.152 | 5.1 | 1.174 | 7.2 | 1.151 | 7.2 | 1.186 | 2.2 | 1.162 | 4.6 | 1.19 | 4.5 | 1.18 | 6.9 |
| 0.027 | 3.9 | 1.198 | 7.0 | 1.184 | 7.6 | 1.183 | 7.8 | 1.184 | 4.3 | 1.202 | 5.9 | 1.184 | 5.3 | 1.144 | 4.3 |
| 0.028 | 5.3 | 1.173 | 6.4 | 1.146 | 6.7 | 1.176 | 7.5 | 1.169 | 2.5 | 1.18 | 6.5 | 1.166 | 4.2 | 1.176 | 4.5 |
| 0.029 | 3.5 | 1.136 | 5.5 | 1.205 | 6.6 | 1.149 | 6.3 | 1.191 | 2.7 | 1.154 | 5.1 | 1.193 | 7.0 | 1.181 | 7.0 |
| 0.03 | 4.8 | 1.195 | 4.2 | 1.153 | 5.7 | 1.157 | 8.9 | 1.178 | 3.6 | 1.155 | 6.0 | 1.188 | 4.1 | 1.212 | 5.8 |
| 0.031 | 4.5 | 1.168 | 6.6 | 1.184 | 7.6 | 1.195 | 7.1 | 1.152 | 4.3 | 1.157 | 5.3 | 1.198 | 4.0 | 1.173 | 5.2 |
| 0.032 | 4.1 | 1.144 | 7.1 | 1.188 | 7.3 | 1.16 | 5.1 | 1.162 | 5.6 | 1.195 | 6.0 | 1.188 | 4.7 | 1.131 | 7.4 |
| 0.033 | 5.5 | 1.175 | 4.5 | 1.178 | 6.1 | 1.172 | 7.6 | 1.164 | 3.1 | 1.174 | 5.2 | 1.178 | 4.0 | 1.165 | 6.3 |
| 0.034 | 3.9 | 1.175 | 6.3 | 1.172 | 7.2 | 1.171 | 8.0 | 1.159 | 3.3 | 1.191 | 7.2 | 1.193 | -0.0 | 1.169 | 5.6 |
| 0.035 | 4.8 | 1.203 | 5.0 | 1.178 | 6.9 | 1.2 | 6.3 | 1.198 | 6.9 | 1.181 | 7.6 | 1.223 | 3.1 | 1.173 | 4.9 |
| 0.036 | 3.0 | 1.192 | 6.0 | 1.181 | 7.7 | 1.178 | 7.4 | 1.207 | 1.0 | 1.151 | 5.3 | 1.172 | 1.9 | 1.183 | 6.9 |
| 0.037 | 5.4 | 1.201 | 4.9 | 1.178 | 4.2 | 1.19 | 5.9 | 1.172 | 4.5 | 1.184 | 5.6 | 1.199 | 2.4 | 1.169 | 3.7 |
| 0.038 | 5.2 | 1.167 | 5.9 | 1.168 | 7.4 | 1.172 | 6.3 | 1.2 | 5.8 | 1.173 | 7.9 | 1.155 | 4.1 | 1.165 | 6.1 |
| 0.039 | 4.2 | 1.166 | 5.7 | 1.168 | 4.7 | 1.174 | 5.9 | 1.173 | 5.1 | 1.152 | 2.7 | 1.165 | 1.9 | 1.186 | 5.4 |
| 0.04 | 3.9 | 1.147 | 6.5 | 1.201 | 4.0 | 1.145 | 5.1 | 1.164 | 2.5 | 1.188 | 8.2 | 1.172 | 4.1 | 1.159 | 4.9 |
| 0.041 | 5.0 | 1.191 | 6.0 | 1.137 | 5.2 | 1.146 | 7.2 | 1.159 | 3.8 | 1.178 | 6.0 | 1.199 | 5.7 | 1.176 | 6.0 |
| 0.042 | 4.6 | 1.164 | 3.8 | 1.209 | 2.4 | 1.2 | 8.1 | 1.168 | 4.2 | 1.194 | 8.4 | 1.183 | 3.3 | 1.173 | 5.3 |
| 0.043 | 5.1 | 1.161 | 4.5 | 1.147 | 3.3 | 1.163 | 5.2 | 1.194 | 5.1 | 1.166 | 4.5 | 1.164 | 1.9 | 1.21 | 3.8 |
| 0.044 | 5.1 | 1.207 | 4.0 | 1.138 | 6.3 | 1.195 | 6.2 | 1.18 | 4.3 | 1.196 | 6.1 | 1.163 | 3.4 | 1.198 | 5.0 |
| 0.045 | 5.8 | 1.176 | 6.4 | 1.19 | 4.6 | 1.219 | 7.3 | 1.204 | 3.6 | 1.169 | 7.8 | 1.198 | 4.0 | 1.16 | 4.0 |
| 0.046 | 5.4 | 1.181 | 6.1 | 1.173 | 6.9 | 1.15 | 5.4 | 1.188 | 6.7 | 1.201 | 5.1 | 1.185 | 4.0 | 1.198 | 5.0 |
| 0.047 | 4.8 | 1.173 | 4.9 | 1.161 | 6.3 | 1.186 | 5.0 | 1.194 | 4.5 | 1.176 | 6.4 | 1.16 | 4.9 | 1.151 | 3.2 |
| 0.048 | 4.0 | 1.212 | 7.1 | 1.155 | 7.8 | 1.195 | 7.1 | 1.201 | 4.0 | 1.184 | 6.5 | 1.186 | 3.0 | 1.211 | 5.3 |
| 0.049 | 2.7 | 1.18 | 6.6 | 1.199 | 5.6 | 1.15 | 6.8 | 1.17 | 2.1 | 1.154 | 7.4 | 1.189 | 4.2 | 1.183 | 3.4 |
| 0.05 | 3.7 | 1.203 | 4.4 | 1.179 | 6.1 | 1.169 | 4.9 | 1.164 | 5.4 | 1.193 | 5.0 | 1.208 | 2.6 | 1.186 | 6.8 |
| 0.051 | 3.0 | 1.201 | 5.4 | 1.183 | 6.2 | 1.196 | 6.3 | 1.158 | 4.3 | 1.163 | 5.0 | 1.166 | 2.5 | 1.177 | 7.8 |
| 0.052 | 2.0 | 1.21 | 3.9 | 1.169 | 7.9 | 1.194 | 8.1 | 1.176 | 2.3 | 1.186 | 7.0 | 1.196 | 4.3 | 1.192 | 5.5 |

… (747 more rows and more columns in the original file)

## T-05\_T-08\_chamber\_log\_2026-04-14.csv

[Open the file](inputs/T-05_T-08_chamber_log_2026-04-14.csv) · CSV table, 38 KB

| # Chamber EC-2 | gate FG-Q1 (S/N 26-0017) | firmware 3.3.1 | QTP-2207 Rev C T-05 and T-08 | operator J. Nichols |   |
|---|---|---|---|---|---|
| # Functional checks: 23 C from 14-Apr 10:00; 49 C from 15-Apr 07:30; -7 C from 15-Apr 12:03 |   |   |   |   |   |
| timestamp | setpoint\_C | CH1\_chamber\_air\_C | CH2\_control\_board\_C | CH3\_gearbox\_housing\_C | CH4\_frame\_C |
| 2026-04-14 08:00 | 23.0 | 22.7 | 23.2 | 22.9 | 22.9 |
| 2026-04-14 08:02 | 23.0 | 23.0 | 23.1 | 22.8 | 23.0 |
| 2026-04-14 08:04 | 23.0 | 22.8 | 23.2 | 22.9 | 22.8 |
| 2026-04-14 08:06 | 23.0 | 23.2 | 23.4 | 22.9 | 22.9 |
| 2026-04-14 08:08 | 23.0 | 23.2 | 23.4 | 22.9 | 22.8 |
| 2026-04-14 08:10 | 23.0 | 23.1 | 23.7 | 22.9 | 22.9 |
| 2026-04-14 08:12 | 23.0 | 22.8 | 23.7 | 23.0 | 22.6 |
| 2026-04-14 08:14 | 23.0 | 22.7 | 23.7 | 22.9 | 22.9 |
| 2026-04-14 08:16 | 23.0 | 22.8 | 23.5 | 23.0 | 22.9 |
| 2026-04-14 08:18 | 23.0 | 22.9 | 23.7 | 22.8 | 23.0 |
| 2026-04-14 08:20 | 23.0 | 23.0 | 23.9 | 23.0 | 23.0 |
| 2026-04-14 08:22 | 23.0 | 23.1 | 23.7 | 22.9 | 22.9 |
| 2026-04-14 08:24 | 23.0 | 22.9 | 23.9 | 22.9 | 23.0 |
| 2026-04-14 08:26 | 23.0 | 22.8 | 23.9 | 22.9 | 22.9 |
| 2026-04-14 08:28 | 23.0 | 22.9 | 23.8 | 23.0 | 23.0 |
| 2026-04-14 08:30 | 23.0 | 23.0 | 23.9 | 22.9 | 22.9 |
| 2026-04-14 08:32 | 23.0 | 22.8 | 23.9 | 23.0 | 23.0 |
| 2026-04-14 08:34 | 23.0 | 22.9 | 23.8 | 23.0 | 23.0 |
| 2026-04-14 08:36 | 23.0 | 23.1 | 23.9 | 22.9 | 23.0 |
| 2026-04-14 08:38 | 23.0 | 23.0 | 24.1 | 22.9 | 22.9 |
| 2026-04-14 08:40 | 23.0 | 23.1 | 24.0 | 22.9 | 22.8 |
| 2026-04-14 08:42 | 23.0 | 22.9 | 24.3 | 22.9 | 23.0 |
| 2026-04-14 08:44 | 23.0 | 23.0 | 24.0 | 22.9 | 23.1 |
| 2026-04-14 08:46 | 23.0 | 23.0 | 24.3 | 22.9 | 23.1 |
| 2026-04-14 08:48 | 23.0 | 22.8 | 24.0 | 23.0 | 22.9 |
| 2026-04-14 08:50 | 23.0 | 23.0 | 24.1 | 23.0 | 23.0 |
| 2026-04-14 08:52 | 23.0 | 23.2 | 24.1 | 22.9 | 23.0 |
| 2026-04-14 08:54 | 23.0 | 22.9 | 24.2 | 22.9 | 22.9 |
| 2026-04-14 08:56 | 23.0 | 23.1 | 24.1 | 22.9 | 22.8 |
| 2026-04-14 08:58 | 23.0 | 23.3 | 23.9 | 23.0 | 23.0 |
| 2026-04-14 09:00 | 23.0 | 22.8 | 23.9 | 22.9 | 23.0 |
| 2026-04-14 09:02 | 23.0 | 22.9 | 24.0 | 22.9 | 23.0 |
| 2026-04-14 09:04 | 23.0 | 23.0 | 24.1 | 22.9 | 23.1 |
| 2026-04-14 09:06 | 23.0 | 23.0 | 24.1 | 22.9 | 23.0 |
| 2026-04-14 09:08 | 23.0 | 23.0 | 24.0 | 23.1 | 23.0 |
| 2026-04-14 09:10 | 23.0 | 23.0 | 24.1 | 22.9 | 22.8 |
| 2026-04-14 09:12 | 23.0 | 23.0 | 24.2 | 23.0 | 23.1 |
| 2026-04-14 09:14 | 23.0 | 23.0 | 24.4 | 22.9 | 23.1 |
| 2026-04-14 09:16 | 23.0 | 22.9 | 23.9 | 22.9 | 22.9 |
| 2026-04-14 09:18 | 23.0 | 23.0 | 23.9 | 22.8 | 23.1 |
| 2026-04-14 09:20 | 23.0 | 23.2 | 24.1 | 23.0 | 23.0 |
| 2026-04-14 09:22 | 23.0 | 23.1 | 24.1 | 23.0 | 23.0 |
| 2026-04-14 09:24 | 23.0 | 22.9 | 24.2 | 23.0 | 23.0 |
| 2026-04-14 09:26 | 23.0 | 23.1 | 24.0 | 23.0 | 23.0 |
| 2026-04-14 09:28 | 23.0 | 23.0 | 24.1 | 23.0 | 22.8 |
| 2026-04-14 09:30 | 23.0 | 23.2 | 24.1 | 23.1 | 23.1 |
| 2026-04-14 09:32 | 23.0 | 23.0 | 24.0 | 23.0 | 23.0 |
| 2026-04-14 09:34 | 23.0 | 23.0 | 24.0 | 22.9 | 23.0 |
| 2026-04-14 09:36 | 23.0 | 23.0 | 24.3 | 23.0 | 23.0 |
| 2026-04-14 09:38 | 23.0 | 23.0 | 24.1 | 23.0 | 23.0 |
| 2026-04-14 09:40 | 23.0 | 22.9 | 24.2 | 22.9 | 23.1 |
| 2026-04-14 09:42 | 23.0 | 22.8 | 24.2 | 23.0 | 22.9 |
| 2026-04-14 09:44 | 23.0 | 23.0 | 24.2 | 23.0 | 23.0 |
| 2026-04-14 09:46 | 23.0 | 23.1 | 23.9 | 23.0 | 23.0 |
| 2026-04-14 09:48 | 23.0 | 23.2 | 24.1 | 23.0 | 23.0 |
| 2026-04-14 09:50 | 23.0 | 23.0 | 23.8 | 23.0 | 22.9 |
| 2026-04-14 09:52 | 23.0 | 22.7 | 24.3 | 23.0 | 22.7 |

… (859 more rows in the original file)

## T-07\_endurance\_log\_G1-G6.xlsx

[Open the file](inputs/T-07_endurance_log_G1-G6.xlsx) · Excel workbook, 40 KB

**Sheet: Event log**

| T-07 Endurance, Livermore test yard, gates G1 to G6. Started 16-Mar-2026 06:00, stopped 11-May-2026 18:00 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept by J. Nichols / night shift. Class column: first pass by M. Vasquez, 14-May-2026 (C = chargeable, N = not) |   |   |   |   |   |   |   |   |   |   |   |
| No. | Date | Time | Gate | Gate counter at event | Firmware | Gearbox temp °C | Code | What happened | What was done | Down, min | Class (MV) |
| 1 | 17-Mar-2026 | 10:22 | G3 | 21602 | 3.2.4 | 12.5 | - | Passenger simulator sled PS-3 left its rail and pushed against the open leaf. | Sled put back on rail, stop screw tightened. Gate not touched. | 35 | N - rig |
| 2 | 19-Mar-2026 | 05:31 | G1 | 54174 | 3.2.4 | 1.5 | E-27 | Close time-out. Leaf stopped about 40 mm short of closed and stayed there; retries x3 no change. | Would not reset until 07:40. Then closed normally. No damage found. | 129 | N - corrected by ECN-0231 |
| 3 | 20-Mar-2026 | 14:05 | G5 | 77425 | 3.2.4 | 12.3 | E-12 | Sensor plausibility warning, cleared by itself in 6 s. | None | 0 | N - self-cleared |
| 4 | 22-Mar-2026 | 11:48 | G2 | 111924 | 3.2.4 | 15.7 | - | Pictogram LED segment out, exit side. Passage and barriers normal. | Display module replaced at next stop. | 10 | N - minor |
| 5 | 24-Mar-2026 | 05:12 | G3 | 145440 | 3.2.4 | 0.9 | E-27 | Close time-out, leaf short of latch by 35 mm. | Reset by hand at 07:15 after several tries. | 123 | N - corrected by ECN-0231 |
| 6 | 25-Mar-2026 | 16:40 | G4 | 169960 | 3.2.4 | 13.6 | - | Rig PLC lost comms with simulators PS-1 to PS-6; G4 stopped with sled in aisle. | Rig PLC restarted. | 20 | N - rig |
| 7 | 27-Mar-2026 | 13:02 | All |   | 3.2.4 | 14.4 | - | Planned stop. 250k service: wipe down, sensor lenses cleaned, belt tension checked all gates. | Service per maintenance schedule. Tension 40 to 43 N. | 300 | N - planned |
| 8 | 29-Mar-2026 | 06:04 | G6 | 232902 | 3.2.4 | 2.3 | E-27 | Close time-out, leaf 25 to 30 mm short. | Cleared at 07:30. | 86 | N - corrected by ECN-0231 |
| 9 | 31-Mar-2026 | 09:17 | G1 | 270559 | 3.2.4 | 9.4 | E-12 | Sensor plausibility warning, cleared by itself in 4 s. | None | 0 | N - self-cleared |
| 10 | 01-Apr-2026 | 13:33 | G2 | 289020 | 3.2.4 | 19.4 | E-40 | Barrier stopped half open with controller not answering. No fault stored beyond watchdog code. | Technician cycled mains; gate ran. Bench check of logs: no fault found. | 24 | N - no fault found |
| 11 | 04-Apr-2026 | 05:20 | G2 | 336737 | 3.2.4 | 2.3 | E-27 | Close time-out, leaf 30 mm short, both leaves. | Cleared at 07:05 after resets. | 105 | N - corrected by ECN-0231 |
| 12 | 07-Apr-2026 | 12:26 | G6 | 401402 | 3.2.4 | 15.4 | E-31 | Latch did not release on open command. Solenoid coil open circuit. | Latch solenoid replaced. | 95 | C |
| 13 | 08-Apr-2026 | 15:09 | G3 | 423345 | 3.2.4 | 18.9 | - | Sled PS-3 wheel seized, sled parked in aisle. | Wheel replaced. | 50 | N - rig |
| 14 | 10-Apr-2026 | 08:00 | All |   | 3.2.4 | 10.8 | - | Planned stop. Firmware 3.2.4 to 3.3.1 on all six gates, ECN-0231. | Loaded, parameters read back, 20 cycles each OK. Belt tension checked at the same stop, 39 to 43 N. | 360 | N - planned |
| 15 | 16-Apr-2026 | 11:14 | G5 | 549469 | 3.3.1 | 17.5 | E-18 | Encoder signal lost while closing, leaves went to free. Manual reset. | Reset. Could not reproduce. | 15 | C |
| 16 | 17-Apr-2026 | 20:41 | G5 | 574297 | 3.3.1 | 20 | E-18 | Encoder signal lost again, same gate. | Reset by night shift. | 12 | N - repeat of no. 15 |
| 17 | 18-Apr-2026 | 10:06 | G5 | 584328 | 3.3.1 | 13.2 | E-18 | Encoder signal lost, third time. Connector J6 pin backed out. | Encoder harness replaced. | 170 | N - repeat of no. 15 |
| 18 | 20-Apr-2026 | 03:52 | G4 | 620250 | 3.3.1 | 9 | E-12 | Sensor plausibility warning, cleared by itself in 9 s. | None | 0 | N - self-cleared |
| 19 | 22-Apr-2026 | 15:18 | G2 | 662863 | 3.3.1 | 23.7 | E-12 | Exit side sensor bar dead. Gate held open, would not go back in service. | Sensor bar SB-2 replaced. | 165 | C |
| 20 | 23-Apr-2026 | 13:05 | All |   | 3.3.1 | 20.3 | - | Planned stop. Service and belt tension check. | Tension 39 to 42 N on all gates. | 45 | N - planned |
| 21 | 24-Apr-2026 | 09:40 | G1 | 700417 | 3.3.1 | 14.4 | - | Forklift caught mains lead of G1 and pulled plug. | Plug refitted, lead re-routed. | 18 | N - external |
| 22 | 27-Apr-2026 | 09:42 | G4 | 750007 | 3.3.1 | 13.1 | E-02 | Control board would not boot after watchdog reset. 24 V rail OK, processor dead. | Control board replaced (new S/N CB-26-0388). See gate notes. | 225 | C |
| 23 | 29-Apr-2026 | 02:37 | G5 | 772345 | 3.3.1 | 9.4 | E-40 | Both leaves stopped mid travel, controller not answering. | Night shift cycled mains, gate restarted. Logs show nothing. No fault found. | 31 | N - no fault found |
| 24 | 30-Apr-2026 | 04:23 | G3 | 811634 | 3.3.1 | 10.8 | E-22 | Leaf lost drive, motor turning. Drive belt teeth sheared over about 60 mm. | Belt FA-41207 replaced, tension set. | 180 | C |
| 25 | 30-Apr-2026 | 17:12 | G6 | 816525 | 3.3.1 | 24.2 | - | Rig PLC comms drop, G6 sled in aisle. | Rig PLC restarted, switch replaced. | 25 | N - rig |
| 26 | 02-May-2026 | 02:10 | All |   | 3.3.1 | 9.5 | - | Utility outage at yard, all gates went open and stayed open. Restarted on return of supply. | None needed | 240 | N - external |
| 27 | 04-May-2026 | 11:26 | G4 | 121234 | 3.3.1 | 15.8 | E-22 | Jerky closing then no drive. Belt teeth stripped at motor pulley. | Belt FA-41207 replaced. | 165 | C |
| 28 | 06-May-2026 | 12:15 | G3 | 921833 | 3.3.1 | 20.3 | E-12 | Sensor plausibility warning, cleared by itself in 5 s. | None | 0 | N - self-cleared |
| 29 | 06-May-2026 | 13:51 | G1 | 918026 | 3.3.1 | 23.7 | E-22 | Loud bang, leaf stuck open. Belt parted, loose end wound into pulley. | Belt FA-41207 replaced, pulley cleaned. | 195 | C |
| 30 | 06-May-2026 | 13:52 | G1 | 918039 | 3.3.1 | 23.7 | E-05 | Drive fuse F2 open on G1. Happened as belt jammed (event before). | Fuse replaced with belt. | 0 | N - result of belt |
| 31 | 07-May-2026 | 13:05 | All |   | 3.3.1 | 19.9 | - | Planned stop. Service and belt tension check. | Tension 39 to 43 N on all gates. | 45 | N - planned |
| 32 | 09-May-2026 | 00:54 | G6 | 963895 | 3.3.1 | 15.1 | E-22 | Leaf position wandering against encoder, then drive lost. Belt teeth worn and sheared. | Belt FA-41207 replaced, tension set. | 170 | C |
| 33 | 09-May-2026 | 10:30 | G2 | 957727 | 3.3.1 | 17.4 | - | Simulator PS-2 belt slipping, sled stalled in aisle. | Simulator belt tightened. | 40 | N - rig |

**Sheet: Daily counters**

| Gate counter (controller memory) read at 06:00 each day by the rig PLC |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Time | G1 | G2 | G3 | G4 | G5 | G6 |
| 16-Mar-2026 | 06:00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17-Mar-2026 | 06:00 | 18201 | 17998 | 18269 | 18031 | 18008 | 18175 |
| 18-Mar-2026 | 06:00 | 36351 | 35887 | 36471 | 35987 | 35791 | 36376 |
| 19-Mar-2026 | 06:00 | 54532 | 53785 | 54633 | 53980 | 53661 | 54590 |
| 20-Mar-2026 | 06:00 | 72690 | 71720 | 72893 | 72009 | 71430 | 72768 |
| 21-Mar-2026 | 06:00 | 90838 | 89690 | 91236 | 89986 | 89265 | 90979 |
| 22-Mar-2026 | 06:00 | 108988 | 107606 | 109541 | 107965 | 107157 | 109192 |
| 23-Mar-2026 | 06:00 | 127006 | 125585 | 127809 | 125942 | 125070 | 127364 |
| 24-Mar-2026 | 06:00 | 145076 | 143455 | 146054 | 144027 | 142884 | 145620 |
| 25-Mar-2026 | 06:00 | 163202 | 161400 | 164335 | 161973 | 160805 | 163864 |
| 26-Mar-2026 | 06:00 | 181363 | 179372 | 182652 | 179984 | 178686 | 182038 |
| 27-Mar-2026 | 06:00 | 199482 | 197314 | 200957 | 197966 | 196530 | 200341 |
| 28-Mar-2026 | 06:00 | 213797 | 211531 | 215391 | 212203 | 210679 | 214691 |
| 29-Mar-2026 | 06:00 | 231971 | 229451 | 233619 | 230284 | 228588 | 232852 |
| 30-Mar-2026 | 06:00 | 250018 | 247416 | 251874 | 248273 | 246384 | 251044 |
| 31-Mar-2026 | 06:00 | 268081 | 265402 | 270112 | 266233 | 264165 | 269264 |
| 01-Apr-2026 | 06:00 | 286189 | 283383 | 288443 | 284213 | 281982 | 287390 |
| 02-Apr-2026 | 06:00 | 304277 | 301285 | 306639 | 302213 | 299859 | 305611 |
| 03-Apr-2026 | 06:00 | 322422 | 319249 | 324967 | 320207 | 317723 | 323738 |
| 04-Apr-2026 | 06:00 | 340495 | 337236 | 343267 | 338159 | 335577 | 341962 |
| 05-Apr-2026 | 06:00 | 358615 | 355195 | 361552 | 356205 | 353382 | 360156 |
| 06-Apr-2026 | 06:00 | 376694 | 373202 | 379785 | 374206 | 371246 | 378343 |
| 07-Apr-2026 | 06:00 | 394895 | 391124 | 398026 | 392201 | 389091 | 396542 |
| 08-Apr-2026 | 06:00 | 412899 | 409071 | 416324 | 410259 | 407011 | 413272 |
| 09-Apr-2026 | 06:00 | 430981 | 427074 | 434608 | 428302 | 424998 | 431483 |
| 10-Apr-2026 | 06:00 | 449016 | 444959 | 452838 | 446257 | 442820 | 449685 |
| 11-Apr-2026 | 06:00 | 462631 | 458405 | 466567 | 459793 | 456210 | 463287 |
| 12-Apr-2026 | 06:00 | 480768 | 476296 | 484772 | 477827 | 474136 | 481443 |
| 13-Apr-2026 | 06:00 | 498898 | 494229 | 503081 | 495872 | 492002 | 499674 |
| 14-Apr-2026 | 06:00 | 517092 | 512244 | 521311 | 513857 | 509869 | 517798 |
| 15-Apr-2026 | 06:00 | 535196 | 530220 | 539577 | 531854 | 527719 | 535916 |
| 16-Apr-2026 | 06:00 | 553346 | 548139 | 557813 | 549799 | 545573 | 554119 |
| 17-Apr-2026 | 06:00 | 571498 | 566093 | 576107 | 567752 | 563426 | 572285 |
| 18-Apr-2026 | 06:00 | 589628 | 584066 | 594433 | 585769 | 581216 | 590433 |
| 19-Apr-2026 | 06:00 | 607746 | 602013 | 612706 | 603811 | 596935 | 608582 |
| 20-Apr-2026 | 06:00 | 625969 | 619990 | 630945 | 621841 | 614762 | 626873 |
| 21-Apr-2026 | 06:00 | 644019 | 637931 | 649231 | 639885 | 632635 | 645078 |
| 22-Apr-2026 | 06:00 | 662161 | 655926 | 667470 | 657916 | 650536 | 663289 |
| 23-Apr-2026 | 06:00 | 680270 | 671645 | 685742 | 675962 | 668426 | 681527 |
| 24-Apr-2026 | 06:00 | 697645 | 688849 | 703215 | 693156 | 685478 | 698934 |
| 25-Apr-2026 | 06:00 | 715870 | 706802 | 721487 | 711132 | 703413 | 717128 |
| 26-Apr-2026 | 06:00 | 733938 | 724783 | 739741 | 729209 | 721266 | 735279 |
| 27-Apr-2026 | 06:00 | 752039 | 742756 | 758095 | 747208 | 739079 | 753450 |
| 28-Apr-2026 | 06:00 | 770112 | 760724 | 776349 | 12233 | 757005 | 771614 |
| 29-Apr-2026 | 06:00 | 788314 | 778648 | 794604 | 30262 | 774871 | 789843 |
| 30-Apr-2026 | 06:00 | 806416 | 796542 | 812106 | 48195 | 792721 | 808027 |
| 01-May-2026 | 06:00 | 824593 | 814534 | 828832 | 66216 | 810612 | 826288 |
| 02-May-2026 | 06:00 | 840422 | 830246 | 844802 | 81927 | 826294 | 842123 |
| 03-May-2026 | 06:00 | 857785 | 847443 | 862319 | 99175 | 843414 | 859488 |
| 04-May-2026 | 06:00 | 875851 | 865321 | 880599 | 117157 | 861217 | 877720 |
| 05-May-2026 | 06:00 | 894006 | 883221 | 898854 | 132918 | 879113 | 895904 |
| 06-May-2026 | 06:00 | 912095 | 901237 | 917085 | 150947 | 896981 | 914070 |
| 07-May-2026 | 06:00 | 928036 | 919268 | 935323 | 168991 | 914837 | 932133 |
| 08-May-2026 | 06:00 | 945430 | 936438 | 952846 | 186276 | 931915 | 949535 |
| 09-May-2026 | 06:00 | 963540 | 954368 | 971077 | 204281 | 949774 | 965497 |
| 10-May-2026 | 06:00 | 981631 | 972318 | 989328 | 222226 | 967649 | 983606 |
| 11-May-2026 | 06:00 | 999714 | 990228 | 1007550 | 240249 | 985536 | 1001838 |
| 11-May-2026 | 18:00 stop | 1008779 | 999154 | 1016684 | 249279 | 994456 | 1011005 |

**Sheet: Gate notes**

| Gate | S/N | Note |
|---|---|---|
| G1 | 26-0021 | Standard aisle. Built to FG-1000 Rev D. Original belt fitted new at start. |
| G2 | 26-0022 | Standard aisle. FG-1000 Rev D. Original belt fitted new at start; ran to the end of test. No cracking seen at tear-down, tooth flanks polished. |
| G3 | 26-0023 | Standard aisle. FG-1000 Rev D. Original belt fitted new at start. |
| G4 | 26-0024 | Standard aisle. FG-1000 Rev D. Original belt fitted new at start. 27-Apr: old control board counter read 750,007 on the last rig poll before it died. New board was not preset. |
| G5 | 26-0025 | Wide aisle. FG-1000-W Rev D, same drive unit. Original belt fitted new at start; ran to the end of test. At tear-down two teeth show root cracks. |
| G6 | 26-0026 | Wide aisle. FG-1000-W Rev D, same drive unit. Original belt fitted new at start. |
| All |   | Cycle = one full open and close of both leaves with simulator passage. One drive belt per gate. |

**Sheet: Yard temperature**

| Hourly. Ambient: shaded probe by G3. Gearbox: probe on G3 gearbox housing. |   |   |
|---|---|---|
| Timestamp | Ambient °C | Gearbox °C |
| 2026-03-16 06:00 | 6.8 | 8.8 |
| 2026-03-16 07:00 | 7.4 | 8.6 |
| 2026-03-16 08:00 | 8.4 | 9.1 |
| 2026-03-16 09:00 | 9.8 | 10.1 |
| 2026-03-16 10:00 | 11.1 | 11.3 |
| 2026-03-16 11:00 | 12.4 | 12.5 |
| 2026-03-16 12:00 | 14.1 | 14 |
| 2026-03-16 13:00 | 15.6 | 15.5 |
| 2026-03-16 14:00 | 16.4 | 16.6 |
| 2026-03-16 15:00 | 17.4 | 17.6 |
| 2026-03-16 16:00 | 17.6 | 18.2 |
| 2026-03-16 17:00 | 16.6 | 18 |
| 2026-03-16 18:00 | 16.6 | 17.8 |
| 2026-03-16 19:00 | 15.6 | 17.2 |
| 2026-03-16 20:00 | 14.4 | 16.2 |
| 2026-03-16 21:00 | 12.5 | 14.8 |
| 2026-03-16 22:00 | 11 | 13.3 |
| 2026-03-16 23:00 | 9.7 | 11.9 |
| 2026-03-17 00:00 | 9.7 | 11.3 |
| 2026-03-17 01:00 | 8.6 | 10.4 |
| 2026-03-17 02:00 | 8 | 9.7 |
| 2026-03-17 03:00 | 7.6 | 9.1 |
| 2026-03-17 04:00 | 7.5 | 8.9 |
| 2026-03-17 05:00 | 7.6 | 8.8 |
| 2026-03-17 06:00 | 8 | 8.9 |
| 2026-03-17 07:00 | 8.6 | 9.3 |
| 2026-03-17 08:00 | 9.7 | 10.1 |
| 2026-03-17 09:00 | 10.8 | 11.1 |
| 2026-03-17 10:00 | 12.5 | 12.5 |
| 2026-03-17 11:00 | 13.9 | 13.8 |
| 2026-03-17 12:00 | 15.4 | 15.3 |
| 2026-03-17 13:00 | 16.8 | 16.7 |
| 2026-03-17 14:00 | 17.9 | 17.9 |
| 2026-03-17 15:00 | 18.1 | 18.6 |
| 2026-03-17 16:00 | 19 | 19.4 |
| 2026-03-17 17:00 | 18.4 | 19.4 |
| 2026-03-17 18:00 | 18 | 19.3 |
| 2026-03-17 19:00 | 16.4 | 18.3 |
| 2026-03-17 20:00 | 15.7 | 17.4 |
| 2026-03-17 21:00 | 13.7 | 16 |
| 2026-03-17 22:00 | 12.3 | 14.6 |
| 2026-03-17 23:00 | 10.8 | 13.1 |
| 2026-03-18 00:00 | 9.1 | 11.5 |
| 2026-03-18 01:00 | 8.1 | 10.3 |
| 2026-03-18 02:00 | 7.5 | 9.3 |
| 2026-03-18 03:00 | 7.2 | 8.7 |
| 2026-03-18 04:00 | 7.1 | 8.4 |
| 2026-03-18 05:00 | 7.2 | 8.3 |
| 2026-03-18 06:00 | 7.5 | 8.5 |
| 2026-03-18 07:00 | 8.2 | 8.9 |
| 2026-03-18 08:00 | 9.1 | 9.6 |
| 2026-03-18 09:00 | 10.4 | 10.7 |
| 2026-03-18 10:00 | 11.9 | 11.9 |
| 2026-03-18 11:00 | 13.4 | 13.4 |
| 2026-03-18 12:00 | 14.6 | 14.7 |
| 2026-03-18 13:00 | 16.2 | 16.1 |
| 2026-03-18 14:00 | 17.1 | 17.3 |
| 2026-03-18 15:00 | 17.5 | 18 |

… (1,299 more rows in the original file)
