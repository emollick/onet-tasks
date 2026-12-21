# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BOND-AUAU-320\_revD.txt

[Open the file](inputs/BOND-AUAU-320_revD.txt) · text, 2 KB

```
SB-6 RECIPE EXPORT
Name        : BOND-AUAU-320
Revision    : D
Released    : 04/13/26  R. Delgado
Exported    : 06/09/26  07:52  C. Yang
Pairs/run   : 1 (100 mm, cap up, getter side down)

STEP  ACTION                         SETPOINT        ALARM LOW   ALARM HIGH  UNIT
 1    Load on flags, gap 150 um      -               -           -           -
 2    Pump to base                   5.0E-5          -           5.0E-5      mbar
 3    Ramp both chucks               20              15          25          C/min
 4    Soak, wafers apart             322             316         328         C
 4a   Soak time                      30.0            30.0        35.0        min
 5    Chamber before contact         -               -           1.0E-5      mbar
 6    Pull flags, contact            -               -           -           -
 7    Force ramp                     1.0             0.8         1.2         kN/s
 8    Force hold                     28.0            27.0        29.0        kN
 8a   Hold temperature               320             315         326         C
 8b   Hold time                      25              25          28          min
 9    Cool under force to            200             -           200         C
10    Vent N2 below                  80              -           80          C

ALARM ACTION: log only (operator acknowledges). Step 8 also stops the ramp.

CHANGE HISTORY
 A  11/05/25  First issue, engineering lot E02
 B  12/09/25  Soak 25 to 30 min
 C  02/09/26  Chamber limit before contact tightened to 1.0E-5
 D  04/13/26  Force 22 to 28 kN. Seal width at ring corners was marginal at 22
```

## BRH\_equipment\_and\_lot\_schedule.xlsx

[Open the file](inputs/BRH_equipment_and_lot_schedule.xlsx) · Excel workbook, 10 KB

**Sheet: Equipment**

| Black River Hermetics - equipment and who runs it - rev 06/05/26 |   |   |   |   |   |
|---|---|---|---|---|---|
| Tag | What | Range and limits | Cal due | Run by | Remarks |
| SB-6 | Wafer bonder, 100 mm, one pair | 400 C, 60 kN, base 1E-6 mbar. About 1 h 50 per pair | 09/30/26 | C. Yang | Logs soak temp, force and vacuum at 1 s. CSV export |
| SAM-1 | Scanning acoustic microscope, 110 MHz | Pixel 20 um. Water coupled, so before cap saw only | 11/14/26 | S. Carter | 25 min per wafer |
| MX-2 | IR interferometer, bond line and overlay | 0.5 to 20 um | 02/12/27 | S. Carter | Monday check on step standard, see Checks. 9 sites takes 12 min |
| DS-3 | Dicing saw | Cap saw opens the probe pads and the streets down to the device wafer. Dice saw singulates | n/a | C. Yang | Cap saw 35 min per wafer |
| QP-2 | Ring-down wafer prober | Q 2,000 to 200,000. Repeatability 0.5 % (maker's sheet). Chuck 25.0 C | 10/08/26 | S. Carter, C. Yang | Writes one CSV row per die. 412 die in about 85 min |
| PV-1 | Pressure vessel, two 100 mm cassettes | 4.0 bar gauge maximum working pressure. Relief valve set 4.4 bar g. Plumbed to house N2, Ar (99.999 %, shared with sputter tool) and He cylinder. 15 C to 30 C | PRV 03/03/27 | C. Yang, S. Carter | Takes one full lot. Can be left unattended. Low-oxygen alarm in bay |
| LD-1 | Helium leak detector | Smallest readable 5E-11 atm cc/s He | 12/01/26 | S. Carter | Singulated parts only, fixture holds 20 |
| ST-1 | Shear tester | 0 to 200 N, +/-1 % | 08/21/26 | S. Carter | Destructive. About 2 min per die with failure mode photo |
| CM-1 | Capacitance manometer | 0.1 to 130 Pa | 01/19/27 | S. Carter |   |

**Sheet: Checks**

| Weekly and monthly checks |   |   |   |   |   |
|---|---|---|---|---|---|
| Date | Tag | Check | Result | By | Action |
| 2026-02-02 | MX-2 | Step standard 4.00 um | 4.02 | S. Carter |   |
| 2026-02-09 | MX-2 | Step standard 4.00 um | 4.02 | S. Carter |   |
| 2026-02-09 | QP-2 | Reference die REF-1, Q 74,800 | 74,300 | S. Carter |   |
| 2026-02-16 | MX-2 | Step standard 4.00 um | 4.02 | S. Carter |   |
| 2026-02-23 | MX-2 | Step standard 4.00 um | 4.03 | S. Carter |   |
| 2026-03-02 | MX-2 | Step standard 4.00 um | 4.02 | S. Carter |   |
| 2026-03-03 | PV-1 | Relief valve test | Lifts at 4.4 bar g | C. Yang |   |
| 2026-03-09 | MX-2 | Step standard 4.00 um | 3.99 | S. Carter |   |
| 2026-03-09 | QP-2 | Reference die REF-1, Q 74,800 | 75,600 | C. Yang |   |
| 2026-03-16 | MX-2 | Step standard 4.00 um | 4.02 | S. Carter |   |
| 2026-03-23 | MX-2 | Step standard 4.00 um | 3.97 | S. Carter |   |
| 2026-03-30 | MX-2 | Step standard 4.00 um | 3.99 | S. Carter |   |
| 2026-04-06 | MX-2 | Step standard 4.00 um | 4.01 | S. Carter |   |
| 2026-04-13 | MX-2 | Step standard 4.00 um | 3.97 | S. Carter |   |
| 2026-04-13 | QP-2 | Reference die REF-1, Q 74,800 | 74,100 | S. Carter | Tips changed |
| 2026-04-20 | MX-2 | Step standard 4.00 um | 4.03 | S. Carter |   |
| 2026-04-23 | SB-6 | Zone 2 thermocouple | Replaced 04/22, +0.4 C at 320 | C. Yang | Mid-lot, T40-P05 |
| 2026-04-27 | MX-2 | Step standard 4.00 um | 3.98 | S. Carter |   |
| 2026-05-04 | MX-2 | Step standard 4.00 um | 3.97 | S. Carter |   |
| 2026-05-11 | MX-2 | Step standard 4.00 um | 3.98 | S. Carter |   |
| 2026-05-11 | QP-2 | Reference die REF-1, Q 74,800 | 75,200 | S. Carter |   |
| 2026-05-14 | ST-1 | 50 N dead weight | 50.2 N | S. Carter |   |
| 2026-05-18 | MX-2 | Step standard 4.00 um | 3.65 | S. Carter | Reads low. Lamp at end of life. Lamp changed 05/19, step reads 4.01 after. No production measured 05/18 or 05/19 |
| 2026-05-20 | SB-6 | Door interlock switch | Intermittent | C. Yang | Switch replaced same day |
| 2026-05-26 | MX-2 | Step standard 4.00 um | 4.01 | S. Carter | Tuesday, holiday Monday |
| 2026-06-01 | MX-2 | Step standard 4.00 um | 4.00 | S. Carter |   |
| 2026-06-08 | MX-2 | Step standard 4.00 um | 4.00 | S. Carter |   |
| 2026-06-08 | QP-2 | Reference die REF-1, Q 74,800 | 74,600 | S. Carter |   |

**Sheet: Lot schedule**

| TR-40 production lot, 6 wafers - agreed with Olga 05/28/26 - ORI turn is 10 calendar days from last bond to dock |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Step | Operation | Tool | Who | Attended h per lot | Elapsed h allowed, clock hours | Remarks |
| 10 | Receive device wafers and cap wafers, identify |   | A. Bradley | 1 | 8 |   |
| 20 | Bond, 6 runs | SB-6 | C. Yang | 11 | 24 | One long day |
| 30 | Seal scan | SAM-1 | S. Carter | 2.5 | 16 | Can be done wafer by wafer as they come off SB-6 |
| 40 | Bond line and overlay | MX-2 | S. Carter | 1.5 | 16 | Can be done wafer by wafer as they come off SB-6 |
| 50 | Cap saw | DS-3 | C. Yang | 3.5 | 24 | After this the seal rings see room air on all sides |
| 60 | First probe, all die | QP-2 | S. Carter | 8.5 | 24 |   |
| 70 | Pressure hold | PV-1 | C. Yang | 1 | 84 | 84 h is all the slack there is, vessel door shut to vessel door open. Nights and weekend included |
| 80 | Second probe, all die | QP-2 | S. Carter | 8.5 | 24 |   |
| 90 | Shear sample | ST-1 | S. Carter | 2 | 20 | After second probe, sample die cut out on DS-3 |
| 100 | Lot report and release |   | R. Delgado | 2 | 20 | O. Hunt signs when R. Delgado is out |
| 110 | Pack and ship wafers on tape, with die map |   | A. Bradley | 1 | 12 |   |
|   | Total, step 30 to dock |   |   |   | 240 | 10 calendar days |

## ORI-SQR-07\_RevC\_Supplier\_Quality.pdf

[Open the file](inputs/ORI-SQR-07_RevC_Supplier_Quality.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ORI-SQR-07 Rev C   Issued 02/17/26   Onondaga Resonant Instruments, Inc., Syracuse, NY
Page 1
SUPPLIER QUALITY REQUIREMENTS
Supplier Quality Requirements: Wafer-Level Vacuum Sealing
Document
Rev
Owner
Approved
Applies to
ORI-SQR-07
C, 02/17/26
K. Patel, Supplier Quality
Y. Estrada, Purchasing
All suppliers sealing ORI
device wafers, all PO lines that
cite it
1. Scope and order of precedence
1.1 This document applies to suppliers who seal cap wafers to ORI-owned device wafers under vacuum. ORI
device wafers are consigned and cannot be replaced inside a quarter. The declared value is $4,800 each.
1.2 If documents disagree, the order is purchase order, interface control drawing (ICD), this document, supplier
documents.
2. Definitions
Lot. Up to six bonded wafer pairs built on one recipe revision with caps from one plating batch.
Prime die. A die that has passed every inspection and test up to the point of sampling and would otherwise ship.
LTPD. Lot tolerance percent defective, at 90 % confidence (beta = 0.10).
Limit part. A part that leaks at exactly the highest steady rate that still meets every pressure and getter
requirement of the ICD at end of life.
3. Quality control protocol
3.1 The supplier shall issue a quality control protocol for each ORI product before the first production lot starts. It
shall state, for each critical characteristic, what is measured, the gauge, the sample, the frequency, the limit, the
record and the reaction.
3.2 The protocol shall be usable by the people who do the work. ORI audits by watching a lot run against it.
3.3 Limits and settings shall be stated as values. The basis for each shall be given in the protocol or an appendix
so that ORI can repeat the calculation.
4. Critical characteristics
No.
Characteristic
Limit
Minimum control
CC-1
Seal integrity and cavity pressure
ICD notes 6, 7 and 8
100 % of die, see 5.3
CC-2
Bond-line thickness
3.0 to 5.0 um at every site measured
Control charts, see 5.1
CC-3
Seal continuity
ICD note 12
100 % of die by acoustic
microscopy
CC-4
Cap shear strength
ICD note 11
Lot sample, see 5.2
CC-5
Cap to device alignment
ICD note 13
Each wafer, two sites
5. Control methods
5.1 Statistical control.
5.1.1 Control limits shall be calculated from the supplier's own measurements on at least 25 wafers made on
the recipe revision in use. Specification limits shall not be used as control limits. Wafers may be left out of the
calculation only for a recorded cause, and the protocol shall list each one.
5.1.2 The chart shall suit the way the process varies. A signal on the chart shall mean something an operator
can act on.

--- page 2 of 2 ---
ORI-SQR-07 Rev C   Issued 02/17/26   Onondaga Resonant Instruments, Inc., Syracuse, NY
Page 2
SUPPLIER QUALITY REQUIREMENTS
5.1.3 The protocol shall state long-term capability, Ppk, for CC-2. The target is 1.33. Where Ppk is under 1.33,
the supplier shall say so in the protocol, measure every wafer at no fewer than nine sites, hold any wafer with a
site outside the limit, and report Ppk to ORI quarterly until the target is met.
5.1.4 Gauges for critical characteristics shall be supported by a gauge study. For dimensional characteristics,
gauge variation (6 sigma) shall be no more than 30 % of the tolerance.
5.2 Destructive sampling.
5.2.1 Cap shear shall be sampled from every lot to LTPD 5 with an acceptance number of zero.
5.2.2 Destructive sampling shall consume no more than 24 prime die per lot.
5.2.3 The protocol shall state how the sample represents the lot.
5.3 Seal integrity.
5.3.1 All die shall be screened for fine and gross leak to MIL-STD-883 Method 1014, helium tracer. Reject at a
measured rate of 5 x 10-8 atm cc/s He or higher.
5.3.2 The screen shall reject a limit part with a probability of at least 90 %. The supplier shall state the leak rate
of a limit part and show the basis.
5.3.3 The screen shall falsely reject no more than 0.5 % of good die. ORI will charge back die scrapped above
that figure.
5.3.4 If more than 3 % of the die on one wafer fail the seal screen, the wafer shall be held and ORI told within
one working day.
5.4 Process settings. Any process setting that a critical characteristic depends on shall be recorded for every run
with its limits.
6. Records and reports
6.1 Each lot ships with a lot report that contains: lot, PO and wafer identities; recipe revision; run records against
limits; results for CC-1 to CC-5 by wafer; chart status; yield by reject code; deviations in force; disposition with
name and date.
6.2 Die-level data shall be kept for seven years as CSV or workbook files. Raw readings shall be kept, not only
pass or fail.
6.3 Nonconforming wafers are held. No ORI wafer may be scrapped or reworked without written agreement from
ORI.
7. Changes and deviations
7.1 The supplier shall not change recipe, cap plating source, getter or screen method without notice of 30 days.
7.2 A supplier who proposes to depart from section 5 shall send a deviation request with the protocol. One page. It
shall give the clause, the proposed method, the technical basis with figures, the effect on the product and the lots it
covers. ORI answers within three working days.
7.3 Until a deviation is accepted, the clause as written applies and product affected by it shall not ship.
```

## QCP-022\_RevD\_RS-12\_lid\_seal.docx

[Open the file](inputs/QCP-022_RevD_RS-12_lid_seal.docx) · Word document, 40 KB

**Quality Control Protocol: RS-12 Ceramic Package Lid Seal**

| Protocol   | QCP-022                                       | Revision        | D, 10/14/24                  |
|------------|-----------------------------------------------|-----------------|------------------------------|
| Product    | RS-12 tuning fork in 5 x 7 mm ceramic carrier | Customer        | Ticonderoga Process Controls |
| Written by | R. Delgado                                    | Approved by     | O. Hunt                      |
| Supersedes | Rev C, 02/06/23                               | Work order form | F-22                         |

#### 1. Purpose and scope

This protocol sets the checks, limits, records and reactions for sealing metal lids to RS-12 ceramic carriers by AuSn solder. It covers kit receipt to release. Cavity volume is 0.042 cc. There is no getter. The customer needs the cavity below 50 Pa for a one-year service interval.

#### 2. References

Ticonderoga PO terms TPC-Q3. MIL-STD-883 Methods 1014 and 2019. BRH F-22 lot traveller. Seal recipe SEAL-SN-285.

#### 3. Who does what

| **Person**       | **Duty**                                                                 |
|------------------|--------------------------------------------------------------------------|
| Bond operator    | Runs the recipe, fills the traveller, stops on any reaction in section 8 |
| Metrology        | Leak, pressure hold, solder thickness, shear. Keeps the charts           |
| Process engineer | Dispositions holds, signs release                                        |
| President        | Signs release when the process engineer is out                           |

#### 4. Control plan

| **Step**         | **Characteristic** | **Limit**           | **Gauge**               | **Sample**                    | **Record**   | **Reaction** |
|------------------|--------------------|---------------------|-------------------------|-------------------------------|--------------|--------------|
| 20 Seal          | Peak temperature   | 285 to 295 C        | Furnace log             | Every run                     | F-22 p1      | R1           |
| 20 Seal          | Vacuum before melt | Under 5E-5 mbar     | Ion gauge               | Every run                     | F-22 p1      | R1           |
| 30 Solder        | Solder thickness   | 15 to 35 um         | Step height on cut part | 5 parts per tray              | Xbar-R chart | R2           |
| 40 Fine leak     | Helium leak rate   | Under 5E-8 atm cc/s | LD-1                    | 100 %                         | F-22 p2      | R3           |
| 50 Gross leak    | Bubbles at 125 C   | None                | Bath                    | 100 %                         | F-22 p2      | R3           |
| 60 Pressure hold | Q drop             | 10 % or less        | Bench ring-down         | 100 %                         | Q file       | R3           |
| 70 Shear         | Lid shear          | Over 60 N           | ST-1                    | 11 parts per lot, accept on 0 | F-22 p3      | R4           |

#### 5. Fine and gross leak

Load up to 60 parts in PV-1. Hold 2 h at 4 bar g helium. Move to LD-1 and read each part within 30 minutes. Reject at 5E-8 atm cc/s or higher. Then 125 C bath, 30 seconds, look for a stream of bubbles from the lid.

#### 6. Pressure hold and Q check

6.1 Read Q on every part and save the file as lot_Q1.csv.

6.2 Load the parts in PV-1. Fill with house nitrogen to 2 bar g. Hold 24 h. If PV-1 is in use, seven days on the shelf in room air is equal to this for planning.

6.3 Vent. Read Q again within 24 h and save as lot_Q2.csv.

6.4 Reject any part where Q fell by more than 10 %.

#### 7. Solder thickness chart

Measure five parts from each tray. Plot the tray average and the range. Limits are grand average +/- 0.577 x average range for the average, and 0 to 2.114 x average range for the range. Trays are soldered one at a time and each part in a tray has its own preform, so the five parts are a fair picture of what chance does to the solder.

Limits in use since 10/14/24: average 21.6 to 27.9 um, range 0 to 11.5 um.

#### 8. Reactions

| **Code** | **When**                    | **Do this**                                                                             |
|----------|-----------------------------|-----------------------------------------------------------------------------------------|
| R1       | Recipe reading out of limit | Stop. Tag the tray. Do not seal another tray until the process engineer has signed F-22 |
| R2       | Point outside a chart limit | Stop sealing. Re-measure once. If it repeats, hold all trays since the last good point  |
| R3       | Leak, bubble or Q reject    | Bin the part by code. More than 5 % of a lot, hold the lot                              |
| R4       | Any shear below limit       | Hold the lot. Photograph the joint. Process engineer decides                            |

#### 9. Lot traveller, page 1

| **Check**                                                     | **Limit**          | **Reading** | **Initials** |
|---------------------------------------------------------------|--------------------|-------------|--------------|
| Kit count and lid lot recorded                                | Match work order   |             |              |
| Furnace calibration in date                                   | Yes                |             |              |
| Recipe and revision on screen                                 | SEAL-SN-285 rev 4  |             |              |
| Vacuum before melt                                            | Under 5E-5 mbar    |             |              |
| Peak temperature                                              | 285 to 295 C       |             |              |
| First tray looked at under scope before second tray is loaded | No voids over 25 % |             |              |
| Tray count out equals tray count in                           | Yes                |             |              |

#### 10. Records

F-22, Q files and charts go in the job folder on the server under the PO number. Keep for five years.

#### 11. Revision history

| **Rev** | **Date** | **Change**                                        | **By**     |
|---------|----------|---------------------------------------------------|------------|
| A       | 03/11/21 | First issue                                       | R. Delgado |
| B       | 08/30/21 | Shear sample from 5 to 11 parts, customer request | R. Delgado |
| C       | 02/06/23 | Room-air alternative added to section 6           | R. Delgado |
| D       | 10/14/24 | Chart limits updated after 30 trays               | R. Delgado |

## QP2\_Q\_vs\_pressure\_cal.csv

[Open the file](inputs/QP2_Q_vs_pressure_cal.csv) · CSV table, 1 KB

| # Q against chamber pressure. Two TR-40 resonators with caps left off | vacuum probe chamber | 25.0 C. Capacitance manometer CM-1. 05/26/26 S. Carter |   |
|---|---|---|---|
| device | gas | pressure\_Pa | Q |
| OPEN-A | N2 | 0.2 | 88120 |
| OPEN-A | N2 | 0.5 | 83850 |
| OPEN-A | N2 | 1 | 77020 |
| OPEN-A | N2 | 2 | 66350 |
| OPEN-A | N2 | 3 | 58480 |
| OPEN-A | N2 | 5 | 46510 |
| OPEN-A | N2 | 8 | 36040 |
| OPEN-A | N2 | 12 | 27590 |
| OPEN-A | N2 | 20 | 18930 |
| OPEN-A | Ar | 0.2 | 87850 |
| OPEN-A | Ar | 0.5 | 82100 |
| OPEN-A | Ar | 1 | 74610 |
| OPEN-A | Ar | 2 | 62300 |
| OPEN-A | Ar | 3 | 54290 |
| OPEN-A | Ar | 5 | 42530 |
| OPEN-A | Ar | 8 | 32560 |
| OPEN-A | Ar | 12 | 24520 |
| OPEN-A | Ar | 20 | 16470 |
| OPEN-B | N2 | 0.2 | 79540 |
| OPEN-B | N2 | 0.5 | 75960 |
| OPEN-B | N2 | 1 | 70390 |
| OPEN-B | N2 | 2 | 61120 |
| OPEN-B | N2 | 3 | 54150 |
| OPEN-B | N2 | 5 | 44190 |
| OPEN-B | N2 | 8 | 34520 |
| OPEN-B | N2 | 12 | 26770 |
| OPEN-B | N2 | 20 | 18490 |
| OPEN-B | Ar | 0.2 | 78820 |
| OPEN-B | Ar | 0.5 | 74850 |
| OPEN-B | Ar | 1 | 67820 |
| OPEN-B | Ar | 2 | 58500 |
| OPEN-B | Ar | 3 | 50760 |
| OPEN-B | Ar | 5 | 40480 |
| OPEN-B | Ar | 8 | 30940 |
| OPEN-B | Ar | 12 | 23710 |
| OPEN-B | Ar | 20 | 16070 |

## QP2\_gauge\_study\_2026-06.csv

[Open the file](inputs/QP2_gauge_study_2026-06.csv) · CSV table, 5 KB

| # Ring-down prober QP-2 gauge study. TR-40 wafers T40-P07 W1-W3; 12 die; wafer unloaded | re-loaded and re-aligned between sessions; 3 readings per session without lifting the probes |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| date | operator | session | wafer | die | reading | chuck\_C | f0\_Hz | Q |
| 06/01/26 | S. Carter | 1 | W3 | 9 | 1 | 24.9 | 32756.7 | 76450 |
| 06/01/26 | S. Carter | 1 | W3 | 9 | 2 | 25.1 | 32756.9 | 76480 |
| 06/01/26 | S. Carter | 1 | W3 | 9 | 3 | 25.0 | 32756.7 | 76200 |
| 06/01/26 | S. Carter | 1 | W3 | 62 | 1 | 25.0 | 32778.7 | 75980 |
| 06/01/26 | S. Carter | 1 | W3 | 62 | 2 | 25.1 | 32778.3 | 76090 |
| 06/01/26 | S. Carter | 1 | W3 | 62 | 3 | 24.9 | 32778.5 | 76330 |
| 06/01/26 | S. Carter | 1 | W3 | 73 | 1 | 24.9 | 32743.6 | 77170 |
| 06/01/26 | S. Carter | 1 | W3 | 73 | 2 | 25.0 | 32743.7 | 76650 |
| 06/01/26 | S. Carter | 1 | W3 | 73 | 3 | 25.1 | 32743.7 | 76550 |
| 06/01/26 | S. Carter | 1 | W1 | 196 | 1 | 24.9 | 32759.8 | 78390 |
| 06/01/26 | S. Carter | 1 | W1 | 196 | 2 | 25.0 | 32759.7 | 77800 |
| 06/01/26 | S. Carter | 1 | W1 | 196 | 3 | 24.9 | 32759.7 | 78190 |
| 06/01/26 | S. Carter | 1 | W1 | 212 | 1 | 25.1 | 32749.9 | 75490 |
| 06/01/26 | S. Carter | 1 | W1 | 212 | 2 | 24.9 | 32749.8 | 74700 |
| 06/01/26 | S. Carter | 1 | W1 | 212 | 3 | 24.9 | 32749.7 | 74770 |
| 06/01/26 | S. Carter | 1 | W3 | 262 | 1 | 25.1 | 32771.0 | 76060 |
| 06/01/26 | S. Carter | 1 | W3 | 262 | 2 | 24.9 | 32770.8 | 76190 |
| 06/01/26 | S. Carter | 1 | W3 | 262 | 3 | 25.1 | 32771.0 | 76320 |
| 06/01/26 | S. Carter | 1 | W2 | 267 | 1 | 24.9 | 32768.2 | 75290 |
| 06/01/26 | S. Carter | 1 | W2 | 267 | 2 | 25.0 | 32768.4 | 75620 |
| 06/01/26 | S. Carter | 1 | W2 | 267 | 3 | 25.1 | 32768.6 | 75310 |
| 06/01/26 | S. Carter | 1 | W3 | 281 | 1 | 25.1 | 32752.6 | 75830 |
| 06/01/26 | S. Carter | 1 | W3 | 281 | 2 | 24.9 | 32752.7 | 74520 |
| 06/01/26 | S. Carter | 1 | W3 | 281 | 3 | 25.0 | 32752.7 | 75280 |
| 06/01/26 | S. Carter | 1 | W1 | 291 | 1 | 25.0 | 32779.7 | 66110 |
| 06/01/26 | S. Carter | 1 | W1 | 291 | 2 | 25.0 | 32780.0 | 66220 |
| 06/01/26 | S. Carter | 1 | W1 | 291 | 3 | 25.1 | 32779.8 | 66070 |
| 06/01/26 | S. Carter | 1 | W3 | 336 | 1 | 25.0 | 32776.5 | 76690 |
| 06/01/26 | S. Carter | 1 | W3 | 336 | 2 | 24.9 | 32776.5 | 77260 |
| 06/01/26 | S. Carter | 1 | W3 | 336 | 3 | 25.1 | 32776.7 | 76730 |
| 06/01/26 | S. Carter | 1 | W2 | 376 | 1 | 25.1 | 32749.6 | 78810 |
| 06/01/26 | S. Carter | 1 | W2 | 376 | 2 | 25.1 | 32749.8 | 77840 |
| 06/01/26 | S. Carter | 1 | W2 | 376 | 3 | 25.0 | 32749.9 | 79500 |
| 06/01/26 | S. Carter | 1 | W2 | 385 | 1 | 25.1 | 32753.0 | 78790 |
| 06/01/26 | S. Carter | 1 | W2 | 385 | 2 | 25.1 | 32753.2 | 79250 |
| 06/01/26 | S. Carter | 1 | W2 | 385 | 3 | 24.9 | 32753.2 | 79360 |
| 06/02/26 | C. Yang | 2 | W3 | 9 | 1 | 25.0 | 32756.7 | 77290 |
| 06/02/26 | C. Yang | 2 | W3 | 9 | 2 | 25.1 | 32756.5 | 77750 |
| 06/02/26 | C. Yang | 2 | W3 | 9 | 3 | 25.1 | 32756.8 | 77550 |
| 06/02/26 | C. Yang | 2 | W3 | 62 | 1 | 25.1 | 32778.4 | 76550 |
| 06/02/26 | C. Yang | 2 | W3 | 62 | 2 | 25.1 | 32778.5 | 76420 |
| 06/02/26 | C. Yang | 2 | W3 | 62 | 3 | 25.1 | 32778.5 | 75850 |
| 06/02/26 | C. Yang | 2 | W3 | 73 | 1 | 25.0 | 32743.5 | 79960 |
| 06/02/26 | C. Yang | 2 | W3 | 73 | 2 | 25.0 | 32743.8 | 80140 |
| 06/02/26 | C. Yang | 2 | W3 | 73 | 3 | 24.9 | 32743.8 | 80280 |
| 06/02/26 | C. Yang | 2 | W1 | 196 | 1 | 24.9 | 32759.7 | 77520 |
| 06/02/26 | C. Yang | 2 | W1 | 196 | 2 | 25.0 | 32759.9 | 78030 |
| 06/02/26 | C. Yang | 2 | W1 | 196 | 3 | 25.1 | 32759.8 | 77810 |
| 06/02/26 | C. Yang | 2 | W1 | 212 | 1 | 24.9 | 32750.0 | 76550 |
| 06/02/26 | C. Yang | 2 | W1 | 212 | 2 | 25.0 | 32749.8 | 76320 |
| 06/02/26 | C. Yang | 2 | W1 | 212 | 3 | 25.0 | 32750.0 | 76220 |
| 06/02/26 | C. Yang | 2 | W3 | 262 | 1 | 25.0 | 32771.2 | 75930 |
| 06/02/26 | C. Yang | 2 | W3 | 262 | 2 | 25.1 | 32771.3 | 77410 |
| 06/02/26 | C. Yang | 2 | W3 | 262 | 3 | 24.9 | 32771.2 | 77060 |
| 06/02/26 | C. Yang | 2 | W2 | 267 | 1 | 24.9 | 32768.5 | 76540 |
| 06/02/26 | C. Yang | 2 | W2 | 267 | 2 | 25.0 | 32768.3 | 75840 |
| 06/02/26 | C. Yang | 2 | W2 | 267 | 3 | 24.9 | 32768.6 | 75980 |
| 06/02/26 | C. Yang | 2 | W3 | 281 | 1 | 25.1 | 32752.6 | 73600 |

… (50 more rows in the original file)

## Re\_TR-40\_first\_production\_lot.eml

[Open the file](inputs/Re_TR-40_first_production_lot.eml) · email, 2 KB

```
From: Arjun Robertson <arobertson@onondagaresonant.com>
To: Rosa Delgado <rdelgado@blackriverhermetics.com>
Cc: Keisha Patel <kpatel@onondagaresonant.com>, Yolanda Estrada <yestrada@onondagaresonant.com>
Date: Mon, 08 Jun 2026 16:21:07 -0400
Subject: Re: TR-40 first production lot

Rosa,

Answers to your list.

1. First lot. Six device wafers ship from us on Friday 06/19, so you have
   them Monday 06/22. After that, one lot a week through September.

2. Turn time. 10 calendar days from last bond to your dock. Yolanda has
   customers stacked up behind this and I can't get you more.

3. Protocol. Keisha wants it, with whatever goes with it, by Tuesday 06/16.
   She answers deviations in three working days, so that is just enough.

4. Leak test. Keisha's own auditors know Method 1014 and she would sooner
   see it on the page. She is not closed to something else. She'll want
   numbers she can work through herself with a calculator, and it has to
   catch a limit part nine times out of ten.

5. Rejects. Your R1 and R2 die are our problem, not yours. They are dead
   on our side of the interface and we don't want them back. Do what you
   like with them.

6. Data. One row per die for both probes, wafer and die number first.
   Keep the raw Q. Our system reads CSV or the first sheet of a workbook.

7. Ppk. If it's short of 1.33, say so. We would rather know.

Arjun

Arjun Robertson
Device Engineering
Onondaga Resonant Instruments, Inc., Syracuse, NY

> On Fri, Jun 5, 2026, Rosa Delgado wrote:
>
> Arjun, a few things I need before I can write up the TR-40 protocol:
> when wafers land, turn time, who signs, whether the 1014 leak test is
> fixed or open, what you want done with the electrical rejects, the data
> format, and what happens if bond-line Ppk is under target.
>
> 7-day air hold on the E02 parts was clean, 12 for 12, for what it's
> worth. Selam still has them on the shelf and reads them now and then.
>
> Rosa
```

## TR40-ICD-03\_interface\_drawing.pdf

[Open the file](inputs/TR40-ICD-03_interface_drawing.pdf) · PDF, 9 KB

```
--- page 1 of 2 ---
ONONDAGA RESONANT INSTRUMENTS, INC.
Syracuse, NY      Interface control drawing, TR-40 vacuum seal
DRAWING NO.
TR40-ICD-03
REV
B   01/22/26
SHEET
1 of 2
DRAWN A. ROBERTSON
CHECKED K. PATEL
DIM. IN mm UNLESS NOTED
PLAN VIEW, ONE DIE, CAP SIDE    SCALE 36:1
3.40
4.00
1.60 cap cavity, square
0.96
1.25 getter
Au seal ring, 0.150 wide nominal
Device recess 1.40 square (hidden)
Getter film on cap floor, note 5
Probe pads, open after cap saw
A
A
SECTION A-A    NOT TO SCALE IN DEPTH
0.120
0.030
Bond line, CC-2
1.60
1.40
Getter film
Resonator, 0.006 mm3 of solid in cavity
Cap, Si
Device wafer, Si
All cavity walls are vertical (dry etched).
WAFER, 100 mm
412 die per wafer
3.40 x 4.00 pitch
4 mm edge exclusion
Two overlay targets, E and W
Wafer ID laser mark at flat

--- page 2 of 2 ---
ONONDAGA RESONANT INSTRUMENTS, INC.
Syracuse, NY      Interface control drawing, TR-40 vacuum seal
DRAWING NO.
TR40-ICD-03
REV
B   01/22/26
SHEET
2 of 2
DRAWN A. ROBERTSON
CHECKED K. PATEL
DIM. IN mm UNLESS NOTED
NOTES AND INTERFACE REQUIREMENTS
1.  Material: cap and device wafers silicon, 100 mm, 525 um before thinning. Caps thinned to 230 um by ORI's cap vendor.
2.  Seal: gold to gold thermocompression. Electroplated Au on both faces, 2.5 um each before bond. All joints metal or silicon. No glass or polymer in the seal path.
3.  Supplier may not clean the cap wafer with liquids after the getter is deposited.
4.  Device wafers are ring-down tested at ORI in a vacuum chamber before shipment. Die with known faults are not inked. Map supplied on request.
5.  Getter: Valsorb ZT-3 film, 1.25 x 0.96 on the cap cavity floor. Activated during the supplier's bond run.
6.  Cavity pressure, total, all gases, 25 C:  not above 1.2 Pa as sealed (before any supplier test).  Not above 5.0 Pa at end of life.
7.  End of life is 10 years from shipment. Leak basis is dry air at 1 atm and 25 C outside the part for the whole period. The getter shall not be exhausted before end of life.
     In-leaked gas may use no more than 70 % of the getter's rated room-temperature capacity. The other 30 % is kept for gas released inside the cavity.
8.  Q: not below 62,000 at 25.0 +/- 0.5 C at shipment. Q without gas damping varies from die to die, typically 80,000 to 95,000.
9.  External pressure on sealed parts: 6.0 bar absolute maximum, any dry non-reactive gas, up to 30 C, up to 14 days.
10. Frequency: 32,768 Hz +/- 60 Hz at 25 C.
11. Cap shear: 45 N minimum per die, parallel to the 3.40 edge. Record force and failure location for each part.
12. Seal width: 0.150 nominal. Unbroken bonded width not below 0.090 at any point of the ring.
13. Alignment, cap to device: within 5 um in X and in Y.
14. Room-temperature storage of sealed wafers: no limit. Sealed wafers may be probed any number of times.
REVISIONS
A   11/03/25   First issue for engineering lot E02
B   01/22/26   Note 8 shipment Q was 60,000. Note 9 raised from 3.0 bar. Note 11 was 40 N
```

## TR40\_bond\_run\_log\_and\_BLT.xlsx

[Open the file](inputs/TR40_bond_run_log_and_BLT.xlsx) · Excel workbook, 20 KB

**Sheet: Run log**

| TR-40 bond run log - bonder SB-6 - one pair per run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Customer: Onondaga Resonant Instruments   PO 26-0418   Au-Au thermocompression, recipe BOND-AUAU-320 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Lot | Wafer | Bond date | Start | Recipe rev | Cap plating batch | Getter pack opened | Soak temp min, C | Soak temp max, C | Soak time, min | Chamber before contact, mbar | Force actual, kN | Align X, um | Align Y, um | SAM: die with seal void |
| 1 | T40-P01 | W1 | 2026-02-10 | 07:10 | C | AP-26-04 | 2026-02-03 | 321.3 | 323.7 | 30.3 | 3.3E-6 | 22 | 1.4 | -1.9 | 0 |
| 2 | T40-P01 | W2 | 2026-02-10 | 09:00 | C | AP-26-04 | 2026-02-03 | 321.3 | 324 | 30.7 | 5.1E-6 | 22.1 | -0.2 | -0.4 | 1 |
| 3 | T40-P01 | W3 | 2026-02-10 | 10:50 | C | AP-26-04 | 2026-02-03 | 320.6 | 322.7 | 30.1 | 4.4E-6 | 21.9 | 0.2 | -0.3 | 1 |
| 4 | T40-P01 | W4 | 2026-02-10 | 12:45 | C | AP-26-04 | 2026-02-03 | 321 | 322.7 | 30.2 | 4.6E-6 | 22 | -0.4 | 0.3 | 0 |
| 5 | T40-P01 | W5 | 2026-02-10 | 14:35 | C | AP-26-04 | 2026-02-03 | 321.2 | 324.2 | 30.1 | 3.5E-6 | 22 | 0.3 | -0.6 | 0 |
| 6 | T40-P01 | W6 | 2026-02-10 | 16:25 | C | AP-26-04 | 2026-02-03 | 320.9 | 322.6 | 30.7 | 3.6E-6 | 22 | 0.2 | -1.2 | 2 |
| 7 | T40-P02 | W1 | 2026-02-24 | 07:10 | C | AP-26-05 | 2026-02-03 | 320.6 | 323.1 | 30.1 | 2.2E-6 | 22.1 | -0.1 | 0.8 | 1 |
| 8 | T40-P02 | W2 | 2026-02-24 | 09:00 | C | AP-26-05 | 2026-02-03 | 321.5 | 324.2 | 30.6 | 4.7E-6 | 22 | 1.3 | 0.9 | 3 |
| 9 | T40-P02 | W3 | 2026-02-24 | 10:50 | C | AP-26-05 | 2026-02-03 | 321.5 | 323.9 | 30.4 | 4.8E-6 | 22.1 | -0.6 | -1.1 | 2 |
| 10 | T40-P02 | W4 | 2026-02-24 | 12:45 | C | AP-26-05 | 2026-02-03 | 320.5 | 322.5 | 30.8 | 4.7E-6 | 22.1 | -0.7 | -0.5 | 0 |
| 11 | T40-P02 | W5 | 2026-02-24 | 14:35 | C | AP-26-05 | 2026-02-03 | 320.6 | 322.7 | 30.3 | 3.6E-6 | 22 | -1 | -2.7 | 2 |
| 12 | T40-P02 | W6 | 2026-02-24 | 16:25 | C | AP-26-05 | 2026-02-03 | 320.5 | 323.1 | 30 | 2.4E-6 | 22.1 | 0.7 | -0.7 | 2 |
| 13 | T40-P03 | W1 | 2026-03-17 | 07:10 | C | AP-26-06 | 2026-03-10 | 320.9 | 322.5 | 30.7 | 3.7E-6 | 22 | 0.6 | -0.1 | 5 |
| 14 | T40-P03 | W2 | 2026-03-17 | 09:00 | C | AP-26-06 | 2026-03-10 | 321.6 | 323.6 | 30.1 | 4.2E-6 | 21.8 | 0.8 | -0.3 | 3 |
| 15 | T40-P03 | W3 | 2026-03-17 | 10:50 | C | AP-26-06 | 2026-03-10 | 321.4 | 324.1 | 30.3 | 4.6E-6 | 22 | -0.9 | 0.4 | 0 |
| 16 | T40-P03 | W4 | 2026-03-17 | 12:45 | C | AP-26-06 | 2026-03-10 | 321 | 323.3 | 30.7 | 4.4E-6 | 22 | 1.4 | 0.8 | 2 |
| 17 | T40-P03 | W5 | 2026-03-17 | 14:35 | C | AP-26-06 | 2026-03-10 | 321.1 | 323.2 | 30.1 | 4.7E-6 | 21.8 | -0.9 | -2.4 | 0 |
| 18 | T40-P03 | W6 | 2026-03-17 | 16:25 | C | AP-26-06 | 2026-03-10 | 321.1 | 323.6 | 30.6 | 2.3E-6 | 21.9 | 0.8 | 0.2 | 1 |
| 19 | T40-P04 | W1 | 2026-04-14 | 07:10 | D | AP-26-07 | 2026-04-08 | 320.8 | 323.4 | 30.6 | 4.0E-6 | 28.1 | -1.1 | -1 | 1 |
| 20 | T40-P04 | W2 | 2026-04-14 | 09:00 | D | AP-26-07 | 2026-04-08 | 321.4 | 323.1 | 30.3 | 3.0E-6 | 28 | 1.6 | -0.9 | 0 |
| 21 | T40-P04 | W3 | 2026-04-14 | 10:50 | D | AP-26-07 | 2026-04-08 | 320.7 | 323.3 | 30.6 | 2.6E-6 | 27.9 | 0.1 | -2.9 | 1 |
| 22 | T40-P04 | W4 | 2026-04-14 | 12:45 | D | AP-26-07 | 2026-04-08 | 321.3 | 324.2 | 30.6 | 2.5E-6 | 28.1 | -0.8 | -0.2 | 2 |
| 23 | T40-P04 | W5 | 2026-04-14 | 14:35 | D | AP-26-07 | 2026-04-08 | 320.6 | 322.7 | 30.1 | 3.1E-6 | 28.1 | 0.4 | 0 | 2 |
| 24 | T40-P04 | W6 | 2026-04-14 | 16:25 | D | AP-26-07 | 2026-04-08 | 321 | 323.1 | 30.4 | 3.4E-6 | 27.9 | 0.5 | -1.9 | 0 |
| 25 | T40-P05 | W1 | 2026-04-22 | 07:10 | D | AP-26-08 | 2026-04-08 | 321.4 | 324.1 | 30.4 | 3.4E-6 | 28.1 | -0.3 | 1.2 | 0 |
| 26 | T40-P05 | W2 | 2026-04-22 | 09:00 | D | AP-26-08 | 2026-04-08 | 321.3 | 323.8 | 30 | 4.9E-6 | 28.1 | -0.3 | -0.3 | 2 |
| 27 | T40-P05 | W3 | 2026-04-22 | 10:50 | D | AP-26-08 | 2026-04-08 | 321.6 | 323.4 | 30.3 | 4.3E-6 | 28 | 0.6 | -0.3 | 1 |
| 28 | T40-P05 | W4 | 2026-04-22 | 12:45 | D | AP-26-08 | 2026-04-08 | 309.2 | 323.8 | 30.8 | 2.4E-6 | 28 | -0.7 | -0.7 | 0 |
| 29 | T40-P05 | W5 | 2026-04-22 | 14:35 | D | AP-26-08 | 2026-04-08 | 321.5 | 323.7 | 30 | 3.2E-6 | 28 | 0 | -2.2 | 0 |
| 30 | T40-P05 | W6 | 2026-04-22 | 16:25 | D | AP-26-08 | 2026-04-08 | 320.5 | 323.4 | 30.8 | 4.7E-6 | 28.2 | 1.4 | -1.1 | 1 |
| 31 | T40-P06 | W1 | 2026-04-29 | 07:10 | D | AP-26-09 | 2026-04-27 | 321.5 | 323.7 | 30.7 | 4.5E-6 | 27.8 | 2.5 | -1.4 | 1 |
| 32 | T40-P06 | W2 | 2026-04-29 | 09:00 | D | AP-26-09 | 2026-04-27 | 321.2 | 323.1 | 30.8 | 5.0E-6 | 27.8 | 0.1 | 0.8 | 0 |
| 33 | T40-P06 | W3 | 2026-04-29 | 10:50 | D | AP-26-09 | 2026-04-27 | 321.2 | 323.2 | 30.6 | 2.4E-6 | 28.1 | 0.3 | -0.1 | 2 |
| 34 | T40-P06 | W4 | 2026-04-29 | 12:45 | D | AP-26-09 | 2026-04-27 | 320.8 | 323.3 | 30.7 | 5.0E-6 | 27.9 | -0.2 | -1.7 | 0 |
| 35 | T40-P06 | W5 | 2026-04-29 | 14:35 | D | AP-26-09 | 2026-04-27 | 320.5 | 322.2 | 30.6 | 3.7E-6 | 28 | 0.5 | 0.8 | 2 |
| 36 | T40-P06 | W6 | 2026-04-29 | 16:25 | D | AP-26-09 | 2026-04-27 | 321.3 | 323 | 30.3 | 3.3E-6 | 28.1 | 0.7 | 1.1 | 2 |
| 37 | T40-P07 | W1 | 2026-05-05 | 07:10 | D | AP-26-10 | 2026-04-27 | 320.8 | 323.6 | 30.2 | 5.1E-6 | 27.9 | 0 | 0.2 | 0 |
| 38 | T40-P07 | W2 | 2026-05-05 | 09:00 | D | AP-26-10 | 2026-04-27 | 320.5 | 323.5 | 30.7 | 3.2E-6 | 27.8 | 0.5 | 0.1 | 1 |
| 39 | T40-P07 | W3 | 2026-05-05 | 10:50 | D | AP-26-10 | 2026-04-27 | 320.7 | 323.4 | 30.7 | 3.4E-6 | 28 | -0.3 | -0.1 | 1 |
| 40 | T40-P07 | W4 | 2026-05-05 | 12:45 | D | AP-26-10 | 2026-04-27 | 320.5 | 323.3 | 30.1 | 3.3E-6 | 28.1 | 1.7 | 1.8 | 1 |
| 41 | T40-P07 | W5 | 2026-05-05 | 14:35 | D | AP-26-10 | 2026-04-27 | 321 | 323.7 | 30.4 | 3.5E-6 | 28.1 | 1.6 | 0.7 | 3 |
| 42 | T40-P07 | W6 | 2026-05-05 | 16:25 | D | AP-26-10 | 2026-04-27 | 321.3 | 323 | 30.6 | 4.1E-6 | 28.1 | 2.1 | 0.5 | 1 |
| 43 | T40-P08 | W1 | 2026-05-12 | 07:10 | D | AP-26-11 | 2026-04-27 | 321.1 | 323.3 | 30.1 | 3.1E-6 | 28 | -0.1 | 1.2 | 2 |
| 44 | T40-P08 | W2 | 2026-05-12 | 09:00 | D | AP-26-11 | 2026-04-27 | 320.4 | 322.8 | 30.3 | 2.3E-6 | 28 | 2.6 | -0.6 | 1 |
| 45 | T40-P08 | W3 | 2026-05-12 | 10:50 | D | AP-26-11 | 2026-04-27 | 321 | 323.9 | 30.1 | 4.6E-6 | 27.8 | 0.8 | -1.1 | 0 |
| 46 | T40-P08 | W4 | 2026-05-12 | 12:45 | D | AP-26-11 | 2026-04-27 | 321.3 | 323.4 | 30 | 2.5E-6 | 28 | 1 | -0.6 | 2 |
| 47 | T40-P08 | W5 | 2026-05-12 | 14:35 | D | AP-26-11 | 2026-04-27 | 321.2 | 323.9 | 30.4 | 2.9E-6 | 27.8 | -1.5 | 2.2 | 0 |
| 48 | T40-P08 | W6 | 2026-05-12 | 16:25 | D | AP-26-11 | 2026-04-27 | 321 | 323.4 | 30.7 | 2.3E-6 | 28 | 1.6 | 0.7 | 3 |
| 49 | T40-P09 | W1 | 2026-05-20 | 07:10 | D | AP-26-12 | 2026-05-18 | 320.9 | 323.8 | 30.5 | 3.8E-6 | 27.6 | 0.3 | -1.1 | 0 |
| 50 | T40-P09 | W2 | 2026-05-20 | 09:00 | D | AP-26-12 | 2026-05-18 | 320.4 | 323.1 | 30.4 | 2.2E-6 | 28.2 | -0.2 | 0 | 0 |
| 51 | T40-P09 | W3 | 2026-05-20 | 10:50 | D | AP-26-12 | 2026-05-18 | 321.3 | 323.6 | 30.2 | 4.4E-6 | 28 | 1.1 | -0.4 | 1 |
| 52 | T40-P09 | W4 | 2026-05-20 | 12:45 | D | AP-26-12 | 2026-05-18 | 321.4 | 324.3 | 30.5 | 3.5E-6 | 27.9 | 0.6 | 0.7 | 2 |
| 53 | T40-P09 | W5 | 2026-05-20 | 14:35 | D | AP-26-12 | 2026-05-18 | 320.6 | 322.4 | 30.7 | 4.0E-6 | 27.9 | -0.8 | -0.8 | 1 |
| 54 | T40-P09 | W6 | 2026-05-20 | 16:25 | D | AP-26-12 | 2026-05-18 | 321.5 | 324.1 | 30.7 | 4.2E-6 | 28 | 0.5 | -0.2 | 1 |
| 55 | T40-P10 | W1 | 2026-06-02 | 07:10 | D | AP-26-13 | 2026-05-18 | 320.8 | 323.5 | 30.6 | 3.3E-6 | 28 | 1 | -0.8 | 0 |
| 56 | T40-P10 | W2 | 2026-06-02 | 09:00 | D | AP-26-13 | 2026-05-18 | 321.3 | 323.2 | 30.8 | 3.2E-6 | 28 | 1.1 | 0.9 | 0 |
| 57 | T40-P10 | W3 | 2026-06-02 | 10:50 | D | AP-26-13 | 2026-05-18 | 320.6 | 323.6 | 30.2 | 4.9E-6 | 27.8 | -0.7 | -0.6 | 0 |

… (3 more rows and more columns in the original file)

**Sheet: Bond line**

| Bond-line thickness, um, IR interferometer MX-2, 9 fixed sites per wafer. Spec 3.0 to 5.0 at any site (ORI-SQR-07, CC-2) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sites 1 to 5 inner (centre, then r = 18 mm N E S W). Sites 6 to 9 outer (r = 40 mm NE SE SW NW). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Wafer | Bond date | Measured | Recipe rev | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | By | Disposition |
| T40-P01 | W1 | 2026-02-10 | 2026-02-12 | C | 4.38 | 4.38 | 4.38 | 4.44 | 4.23 | 4.21 | 4.11 | 4.02 | 4.06 | S. Carter | OK |
| T40-P01 | W2 | 2026-02-10 | 2026-02-12 | C | 4.35 | 4.37 | 4.51 | 4.44 | 4.45 | 4.31 | 4.24 | 4.1 | 4.35 | S. Carter | OK |
| T40-P01 | W3 | 2026-02-10 | 2026-02-12 | C | 4.19 | 4.11 | 4.15 | 4.14 | 4.09 | 4.09 | 3.86 | 4.09 | 3.81 | S. Carter | OK |
| T40-P01 | W4 | 2026-02-10 | 2026-02-12 | C | 4.56 | 4.6 | 4.73 | 4.34 | 4.53 | 4.5 | 4.53 | 4.59 | 4.49 | S. Carter | OK |
| T40-P01 | W5 | 2026-02-10 | 2026-02-12 | C | 4.52 | 4.48 | 4.47 | 4.54 | 4.47 | 4.4 | 4.49 | 4.46 | 4.28 | S. Carter | OK |
| T40-P01 | W6 | 2026-02-10 | 2026-02-12 | C | 4.48 | 4.29 | 4.18 | 4.24 | 4.41 | 4.21 | 4.19 | 4.32 | 4.11 | S. Carter | OK |
| T40-P02 | W1 | 2026-02-24 | 2026-02-26 | C | 4.8 | 4.71 | 4.96 | 4.62 | 4.69 | 4.61 | 4.52 | 4.6 | 4.66 | S. Carter | OK |
| T40-P02 | W2 | 2026-02-24 | 2026-02-26 | C | 4.44 | 4.5 | 4.6 | 4.54 | 4.19 | 4.42 | 4.35 | 4.33 | 4.16 | S. Carter | OK |
| T40-P02 | W3 | 2026-02-24 | 2026-02-26 | C | 4.32 | 4.16 | 4.43 | 4.37 | 4.29 | 4.08 | 4.3 | 4.25 | 4.26 | S. Carter | OK |
| T40-P02 | W4 | 2026-02-24 | 2026-02-26 | C | 4.59 | 4.29 | 4.51 | 4.09 | 4.33 | 4.19 | 3.92 | 4.13 | 4.04 | S. Carter | OK |
| T40-P02 | W5 | 2026-02-24 | 2026-02-26 | C | 4.11 | 4.02 | 4.18 | 4.17 | 4.16 | 3.94 | 3.96 | 4.2 | 3.96 | S. Carter | OK |
| T40-P02 | W6 | 2026-02-24 | 2026-02-26 | C | 4.36 | 4.42 | 4.47 | 4.44 | 4.41 | 4.32 | 4.22 | 4.32 | 4.13 | S. Carter | OK |
| T40-P03 | W1 | 2026-03-17 | 2026-03-19 | C | 4.52 | 4.29 | 4.47 | 4.41 | 4.26 | 4.1 | 4.09 | 4.17 | 4.28 | S. Carter | OK |
| T40-P03 | W2 | 2026-03-17 | 2026-03-19 | C | 4.58 | 4.64 | 4.37 | 4.2 | 4.26 | 4.09 | 4.21 | 4.25 | 4.4 | S. Carter | OK |
| T40-P03 | W3 | 2026-03-17 | 2026-03-19 | C | 4.15 | 4.1 | 4.12 | 4.05 | 4.33 | 3.98 | 3.99 | 4.08 | 4 | S. Carter | OK |
| T40-P03 | W4 | 2026-03-17 | 2026-03-19 | C | 4.59 | 4.64 | 4.62 | 4.64 | 4.75 | 4.48 | 4.34 | 4.56 | 4.42 | S. Carter | OK |
| T40-P03 | W5 | 2026-03-17 | 2026-03-19 | C | 4.54 | 4.68 | 4.53 | 4.38 | 4.51 | 4.46 | 4.35 | 4.36 | 4.3 | S. Carter | OK |
| T40-P03 | W6 | 2026-03-17 | 2026-03-19 | C | 4.26 | 4.42 | 4.35 | 4.15 | 4.41 | 4.18 | 4.19 | 4.21 | 4.28 | S. Carter | OK |
| T40-P04 | W1 | 2026-04-14 | 2026-04-16 | D | 3.52 | 3.53 | 3.47 | 3.3 | 3.35 | 3.37 | 3.49 | 3.17 | 3.27 | S. Carter | OK |
| T40-P04 | W2 | 2026-04-14 | 2026-04-16 | D | 3.97 | 3.95 | 4.02 | 3.96 | 3.75 | 3.75 | 3.66 | 3.79 | 3.91 | S. Carter | OK |
| T40-P04 | W3 | 2026-04-14 | 2026-04-16 | D | 4.3 | 4.16 | 4.14 | 4.11 | 3.95 | 3.89 | 3.95 | 3.99 | 3.94 | S. Carter | OK |
| T40-P04 | W4 | 2026-04-14 | 2026-04-16 | D | 3.64 | 3.59 | 3.9 | 3.68 | 3.78 | 3.58 | 3.55 | 3.57 | 3.52 | S. Carter | OK |
| T40-P04 | W5 | 2026-04-14 | 2026-04-16 | D | 4 | 3.74 | 3.88 | 3.83 | 3.82 | 3.81 | 3.9 | 3.62 | 3.74 | S. Carter | OK |
| T40-P04 | W6 | 2026-04-14 | 2026-04-16 | D | 4.16 | 3.87 | 4.09 | 3.98 | 3.99 | 3.99 | 3.8 | 3.94 | 3.98 | S. Carter | OK |
| T40-P05 | W1 | 2026-04-22 | 2026-04-24 | D | 3.7 | 3.96 | 3.65 | 3.87 | 3.68 | 3.64 | 3.57 | 3.65 | 3.62 | S. Carter | OK |
| T40-P05 | W2 | 2026-04-22 | 2026-04-24 | D | 3.71 | 3.76 | 3.6 | 3.44 | 3.7 | 3.47 | 3.58 | 3.52 | 3.45 | S. Carter | OK |
| T40-P05 | W3 | 2026-04-22 | 2026-04-24 | D | 3.89 | 3.83 | 3.68 | 3.65 | 3.68 | 3.8 | 3.69 | 3.6 | 3.63 | S. Carter | OK |
| T40-P05 | W4 | 2026-04-22 | 2026-04-24 | D | 4.48 | 4.51 | 4.63 | 4.61 | 4.61 | 4.34 | 4.42 | 4.2 | 4.37 | S. Carter | Engineering hold (soak temp) |
| T40-P05 | W5 | 2026-04-22 | 2026-04-24 | D | 3.72 | 3.85 | 3.72 | 3.7 | 3.8 | 3.79 | 3.52 | 3.69 | 3.56 | S. Carter | OK |
| T40-P05 | W6 | 2026-04-22 | 2026-04-24 | D | 3.57 | 3.61 | 3.56 | 3.52 | 3.57 | 3.43 | 3.42 | 3.36 | 3.49 | S. Carter | OK |
| T40-P06 | W1 | 2026-04-29 | 2026-05-01 | D | 3.53 | 3.38 | 3.54 | 3.33 | 3.22 | 3.39 | 3.43 | 3.16 | 3.36 | S. Carter | OK |
| T40-P06 | W2 | 2026-04-29 | 2026-05-01 | D | 3.83 | 3.94 | 3.8 | 3.97 | 4 | 3.72 | 3.72 | 3.78 | 3.55 | S. Carter | OK |
| T40-P06 | W3 | 2026-04-29 | 2026-05-01 | D | 3.78 | 3.95 | 3.86 | 3.74 | 3.64 | 3.65 | 3.61 | 3.48 | 3.56 | S. Carter | OK |
| T40-P06 | W4 | 2026-04-29 | 2026-05-01 | D | 3.61 | 3.29 | 3.77 | 3.55 | 3.5 | 3.43 | 3.32 | 3.48 | 3.61 | S. Carter | OK |
| T40-P06 | W5 | 2026-04-29 | 2026-05-01 | D | 3.89 | 3.86 | 3.9 | 3.83 | 3.82 | 3.76 | 3.77 | 3.71 | 3.77 | S. Carter | OK |
| T40-P06 | W6 | 2026-04-29 | 2026-05-01 | D | 3.5 | 3.44 | 3.68 | 3.54 | 3.62 | 3.43 | 3.46 | 3.54 | 3.35 | S. Carter | OK |
| T40-P07 | W1 | 2026-05-05 | 2026-05-07 | D | 3.91 | 3.91 | 3.74 | 3.73 | 3.66 | 3.49 | 3.67 | 3.73 | 3.63 | S. Carter | OK |
| T40-P07 | W2 | 2026-05-05 | 2026-05-07 | D | 3.9 | 4.04 | 3.96 | 3.85 | 4.03 | 3.72 | 3.69 | 3.83 | 3.68 | S. Carter | OK |
| T40-P07 | W3 | 2026-05-05 | 2026-05-07 | D | 3.78 | 3.68 | 3.63 | 3.72 | 3.68 | 3.62 | 3.62 | 3.64 | 3.42 | S. Carter | OK |
| T40-P07 | W4 | 2026-05-05 | 2026-05-07 | D | 4.04 | 4.03 | 4 | 4.05 | 3.97 | 3.81 | 3.91 | 3.84 | 3.73 | S. Carter | OK |
| T40-P07 | W5 | 2026-05-05 | 2026-05-07 | D | 3.82 | 3.76 | 3.79 | 3.72 | 3.72 | 3.96 | 3.58 | 3.72 | 3.67 | S. Carter | OK |
| T40-P07 | W6 | 2026-05-05 | 2026-05-07 | D | 3.71 | 3.61 | 3.6 | 3.87 | 3.61 | 3.51 | 3.68 | 3.47 | 3.71 | S. Carter | OK |
| T40-P08 | W1 | 2026-05-12 | 2026-05-14 | D | 3.65 | 3.37 | 3.4 | 3.52 | 3.42 | 3.26 | 3.42 | 3.34 | 3.23 | S. Carter | OK |
| T40-P08 | W2 | 2026-05-12 | 2026-05-14 | D | 3.55 | 3.43 | 3.69 | 3.5 | 3.45 | 3.35 | 3.42 | 3.29 | 3.29 | S. Carter | OK |
| T40-P08 | W3 | 2026-05-12 | 2026-05-14 | D | 3.48 | 3.42 | 3.18 | 3.38 | 3.44 | 3.43 | 3.23 | 3.35 | 3.28 | S. Carter | OK |
| T40-P08 | W4 | 2026-05-12 | 2026-05-14 | D | 3.7 | 3.61 | 3.64 | 3.35 | 3.38 | 3.41 | 3.23 | 3.44 | 3.66 | S. Carter | OK |
| T40-P08 | W5 | 2026-05-12 | 2026-05-14 | D | 3.42 | 3.29 | 3.33 | 3.24 | 3.1 | 3.1 | 3.06 | 3.03 | 3.12 | S. Carter | OK |
| T40-P08 | W6 | 2026-05-12 | 2026-05-14 | D | 3.46 | 3.57 | 3.53 | 3.55 | 3.55 | 3.33 | 3.62 | 3.46 | 3.47 | S. Carter | OK |
| T40-P09 | W1 | 2026-05-20 | 2026-05-22 | D | 3.83 | 3.86 | 3.71 | 3.8 | 3.93 | 3.63 | 3.67 | 3.56 | 3.66 | S. Carter | OK |
| T40-P09 | W2 | 2026-05-20 | 2026-05-22 | D | 3.16 | 3.16 | 3.09 | 3.08 | 3.22 | 3.08 | 3.01 | 3.18 | 2.97 | S. Carter | Sites below 3.0. Engineering hold, not shipped |
| T40-P09 | W3 | 2026-05-20 | 2026-05-22 | D | 3.95 | 4.06 | 3.81 | 3.79 | 3.81 | 3.66 | 3.59 | 3.79 | 3.79 | S. Carter | OK |
| T40-P09 | W4 | 2026-05-20 | 2026-05-22 | D | 4.02 | 3.89 | 4.01 | 3.95 | 3.87 | 3.84 | 3.71 | 3.8 | 3.72 | S. Carter | OK |
| T40-P09 | W5 | 2026-05-20 | 2026-05-22 | D | 3.95 | 4 | 3.84 | 3.97 | 4.03 | 3.84 | 3.75 | 3.79 | 3.84 | S. Carter | OK |
| T40-P09 | W6 | 2026-05-20 | 2026-05-22 | D | 3.84 | 3.69 | 3.7 | 3.78 | 3.75 | 3.73 | 3.77 | 3.72 | 3.63 | S. Carter | OK |
| T40-P10 | W1 | 2026-06-02 | 2026-06-04 | D | 3.88 | 3.61 | 3.86 | 3.83 | 3.72 | 3.66 | 3.65 | 3.78 | 3.69 | S. Carter | OK |
| T40-P10 | W2 | 2026-06-02 | 2026-06-04 | D | 3.45 | 3.91 | 3.8 | 3.65 | 3.55 | 3.54 | 3.47 | 3.73 | 3.65 | S. Carter | OK |
| T40-P10 | W3 | 2026-06-02 | 2026-06-04 | D | 3.64 | 3.49 | 3.58 | 3.46 | 3.34 | 3.26 | 3.4 | 3.51 | 3.53 | S. Carter | OK |

… (3 more rows in the original file)

**Sheet: Rejects by lot**

| Die rejected per lot, 6 wafers x 412 die = 2472 die. Each die carries its first reject code only. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lot | Die in lot | R1 | R2 | R3 | R4 | R5 | Total |
| T40-P01 | 2472 | 14 | 11 | 9 | 4 | 8 | 46 |
| T40-P02 | 2472 | 19 | 13 | 12 | 10 | 5 | 59 |
| T40-P03 | 2472 | 12 | 9 | 7 | 11 | 11 | 50 |
| T40-P04 | 2472 | 17 | 14 | 8 | 6 | 6 | 51 |
| T40-P05 | 2472 | 15 | 12 | 16 | 4 | 7 | 54 |
| T40-P06 | 2472 | 11 | 13 | 6 | 7 | 9 | 46 |
| T40-P07 | 2472 | 20 | 15 | 9 | 7 | 4 | 55 |
| T40-P08 | 2472 | 16 | 13 | 11 | 8 | 8 | 56 |
| T40-P09 | 2472 | 12 | 10 | 13 | 5 | 6 | 46 |
| T40-P10 | 2472 | 14 | 12 | 7 | 3 | 10 | 46 |
| Code | Meaning |   |   |   |   |   |   |
| R1 | No resonance found. Broken tether or open trace on the device wafer as received from ORI |   |   |   |   |   |   |
| R2 | Resonance found but frequency outside ICD band. Device wafer trim, as received |   |   |   |   |   |   |
| R3 | Q below ICD minimum at first probe |   |   |   |   |   |   |
| R4 | Seal void or seal width under ICD minimum on SAM |   |   |   |   |   |   |
| R5 | Chipped or cracked at cap saw or handling |   |   |   |   |   |   |

**Sheet: MX-2 gauge study**

| MX-2 gauge study, bond-line thickness, um. 10 wafers at site S1, 3 people, 2 readings. 03/24/26 to 03/25/26 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Wafer | Carter 1 | Carter 2 | Yang 1 | Yang 2 | Delgado 1 | Delgado 2 |
| G01 | 3.65 | 3.65 | 3.62 | 3.63 | 3.63 | 3.6 |
| G02 | 4.14 | 4.15 | 4.13 | 4.15 | 4.11 | 4.06 |
| G03 | 4.51 | 4.44 | 4.45 | 4.44 | 4.4 | 4.4 |
| G04 | 4 | 3.98 | 3.97 | 4.01 | 3.94 | 3.94 |
| G05 | 4.72 | 4.73 | 4.69 | 4.69 | 4.71 | 4.75 |
| G06 | 3.39 | 3.34 | 3.42 | 3.39 | 3.36 | 3.3 |
| G07 | 4.32 | 4.27 | 4.22 | 4.19 | 4.28 | 4.21 |
| G08 | 3.78 | 3.77 | 3.8 | 3.84 | 3.83 | 3.82 |
| G09 | 4.57 | 4.54 | 4.58 | 4.55 | 4.59 | 4.52 |
| G10 | 4.04 | 3.97 | 4.07 | 4.04 | 4.02 | 4.03 |

## TR40\_shelf\_Q\_log.xlsx

[Open the file](inputs/TR40_shelf_Q_log.xlsx) · Excel workbook, 7 KB

**Sheet: Shelf Q**

| TR-40 engineering lot E02 - parts kept on the shelf in room air, 25 C - Q on QP-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sealed 11/10/25. He fine leak: LD-1, 2 h at 4 bar g He, read within 30 min. 7-day hold judged to QCP-022 limit (Q drop over 10 % fails). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Die | Wafer | He fine leak, atm cc/s | Gross leak | 7-day hold | Q day 0 | Q day 7 | Q day 14 | Q day 30 | Q day 60 | Q day 90 | Q day 120 | Q day 150 | Q day 180 | Q day 210 | Note |
| E02-0063 | W1 | &lt; 5E-11 | Pass | Pass | 83600 | 86100 | 85400 | 86100 | 85300 | 86500 | 83400 | 87200 | 86300 | 83700 |   |
| E02-0099 | W1 | &lt; 5E-11 | Pass | Pass | 80100 | 80500 | 80000 | 80300 | 80900 | 80900 | 78600 | 80400 | 78900 | 78900 |   |
| E02-0196 | W1 | &lt; 5E-11 | Pass | Pass | 73500 | 73400 | 73200 | 74400 | 75400 | 74200 | 75000 | 74400 | 75900 | 71400 |   |
| E02-0108 | W1 | &lt; 5E-11 | Pass | Pass | 78700 | 76600 | 76500 | 77200 | 79300 | 79100 | 77200 | 78400 | 77200 | 78100 |   |
| E02-0219 | W2 | &lt; 5E-11 | Pass | Pass | 77000 | 73500 | 70800 | 66700 | 58200 | 52300 | 31100 | 4700 | 2500 | 1700 | Day 120 and 150 re-probed with new tips, same result. Cap intact, SAM clean |
| E02-0257 | W2 | &lt; 5E-11 | Pass | Pass | 74600 | 72400 | 72000 | 73800 | 76300 | 74700 | 74900 | 73600 | 73000 | 74400 |   |
| E02-0213 | W2 | &lt; 5E-11 | Pass | Pass | 79800 | 80500 | 79100 | 80600 | 80300 | 77500 | 78300 | 78700 | 80600 | 80100 |   |
| E02-0312 | W2 | &lt; 5E-11 | Pass | Pass | 71500 | 70200 | 73000 | 71900 | 72200 | 71900 | 70800 | 70300 | 73300 | 73500 |   |
| E02-0247 | W3 | &lt; 5E-11 | Pass | Pass | 79000 | 79700 | 79000 | 78800 | 79800 | 81800 | 77000 | 80300 | 80400 | 77800 |   |
| E02-0075 | W3 | &lt; 5E-11 | Pass | Pass | 76100 | 78500 | 77700 | 73200 | 65300 | 61100 | 57000 | 52300 | 49600 | 18600 | Re-probed day 210, same |
| E02-0114 | W3 | &lt; 5E-11 | Pass | Pass | 79100 | 78300 | 78300 | 80500 | 78800 | 77700 | 78500 | 81400 | 77000 | 80900 |   |
| E02-0198 | W3 | &lt; 5E-11 | Pass | Pass | 75700 | 74700 | 77700 | 75500 | 75700 | 75300 | 74800 | 75300 | 74600 | 75700 |   |

## Valsorb\_ZT-3\_getter\_datasheet.pdf

[Open the file](inputs/Valsorb_ZT-3_getter_datasheet.pdf) · PDF, 4 KB

```
VALSORB
Thin-film getters for wafer-level packages
Valsorb Films, Inc.   DS-ZT3 Rev 6   August 2025   Values are for guidance in design. Capacity figures are minimum values.
1
ZT-3 patterned zirconium-alloy getter film
ZT-3 is a sputtered film, 1.8 um thick, for silicon or glass cap wafers. It is delivered passivated and can be handled
in room air. Heating in vacuum dissolves the surface layer and makes the film active. Activation can be part of the
bond cycle.
At a glance
Property
Value
Capacity for dry air at 25 C, fully activated
0.22 Torr cm3 per cm2 of film
Pattern tolerance
+/- 0.02 mm
Adhesion
No loose particles after 500 thermal cycles, -40 C to 125 C
Maximum process temperature
450 C, 1 h in vacuum
Shelf life in sealed pack
12 months
Use after pack opened
45 days at under 50 % RH
Activation and capacity
Capacity depends on the lowest film temperature held during activation and for how long. Figures are for gas taken
up at 25 C after activation at a pressure under 1 x 10-4 mbar.
Film temperature, not
less than
Time, not less
than
Dry air, Torr
cm3/cm2
CO, Torr cm3/cm2
H2, Torr cm3/cm2
(reversible)
300 C
30 min
0.05
0.06
0.9
320 C
30 min
0.09
0.10
1.4
350 C
30 min
0.16
0.17
2.0
400 C
30 min
0.22
0.24
2.3
400 C
60 min
0.22
0.25
2.3
Do not interpolate below 300 C. Activation is not complete and the film may take up gas from the chamber without
any gain in capacity. A second activation restores part of the speed but none of the capacity already used at room
temperature.
Using the figures
Capacity is a quantity of gas, stated as pressure times volume at 25 C. Multiply by film area, then divide by free
cavity volume to find the pressure the film can remove from that cavity over its life. At room temperature the film
takes up gas at the surface and for a short depth only, so the figures are far below those at 200 C or above.
Speed at room temperature falls as the film loads. For leaks slow enough to matter over years the speed is not a
limit. The film keeps the pressure of the gases listed at under 0.01 Pa until the rated capacity is reached. After that,
pressure follows the leak.
Handling
Open packs in a clean area. Keep opened wafers in a dry nitrogen cabinet. Do not use water, solvents or oxygen
plasma on the film. Record the date each pack is opened.
Lot traceability
Every pack label carries film lot, thickness and area fraction. The certificate gives capacity measured on a witness
coupon for CO at 25 C after 350 C, 30 min.
```
