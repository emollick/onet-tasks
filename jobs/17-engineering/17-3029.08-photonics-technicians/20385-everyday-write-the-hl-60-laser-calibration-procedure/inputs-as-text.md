# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CF-014-1\_RevD\_data\_sheet.xlsx

[Open the file](inputs/CF-014-1_RevD_data_sheet.xlsx) · Excel workbook, 8 KB

**Sheet: CF-014-1**

| Wolf River Mobile Surgical, Inc.<br>Memphis, TN |   |   | SC-40 CO2 LASER OUTPUT CALIBRATION DATA SHEET |   |   |   | CF-014-1 |
|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   | Rev D |
| Unit SN |   |   |   | Date |   |   |   |
| Software ver. |   |   |   | Technician |   |   |   |
| Hour meter |   |   |   | Room temp (C) |   |   |   |
| Offset found (W) |   |   |   | Room RH (%) |   |   |   |
| Console / due |   |   |   | Sensor / due |   |   |   |
| Sensor correction factor at 10.6 um (from certificate) |   |   |   |   |   |   |   |
| AS-FOUND (before any cleaning or adjustment) |   |   |   |   |   |   |   |
| Set (W) | Reading 1 (W) | Reading 2 (W) | Reading 3 (W) | Mean (W) | Corrected (W) | Error (%) | Result |
| 5 |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |
| Lens cleaned / replaced? |   |   |   |   |   |   |   |
| AFTER LENS CLEANING |   |   |   |   |   |   |   |
| Set (W) | Reading 1 (W) | Reading 2 (W) | Reading 3 (W) | Mean (W) | Corrected (W) | Error (%) | Result |
| 20 |   |   |   |   |   |   |   |
| New offset (W) = offset found + (20.00 - corrected), if error above exceeds 5% |   |   |   |   |   |   |   |
| AS-LEFT |   |   |   |   |   |   |   |
| Set (W) | Reading 1 (W) | Reading 2 (W) | Reading 3 (W) | Mean (W) | Corrected (W) | Error (%) | Result |
| 5 |   |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |   |
| 20 |   |   |   |   |   |   |   |
| 30 |   |   |   |   |   |   |   |
| 40 |   |   |   |   |   |   |   |
| Remarks |   |   |   |   |   |   |   |
| Next due |   |   |   | Tech initials / date |   |   |   |
| Quality review |   |   |   | Date |   |   |   |

## CP-014\_RevD\_SC-40\_CO2\_output\_cal.docx

[Open the file](inputs/CP-014_RevD_SC-40_CO2_output_cal.docx) · Word document, 42 KB

|                     | **Name / Title**                 | **Signature** | **Date**   |
|---------------------|----------------------------------|---------------|------------|
| Prepared by         | N. Park, Senior Laser Technician | on file       | 2025-09-22 |
| Laser safety review | S. Reyes, Laser Safety Officer   | on file       | 2025-09-29 |
| Approved by         | B. Little, Quality Manager       | on file       | 2025-10-01 |

#### 1 Purpose

To verify, and where needed adjust, the delivered output power of the Brightwell SC-40 carbon dioxide surgical laser so that the power at the handpiece agrees with the power shown on the control panel.

#### 2 Scope

All SC-40 units in the rental fleet. Performed every 6 months, after replacement of the laser tube, RF supply or any articulated-arm mirror, and whenever a user reports low or uneven output. Covers average power in continuous mode only. Arm alignment is covered by CP-015.

#### 3 References

- Brightwell SC-40 Service Manual, rev. 7, Section 5

- QP-004 Preparation and Control of Calibration Procedures

- QP-009 Laser Safety Program

- QF-021 Nonconformance Report

- CF-014-1 SC-40 Output Calibration Data Sheet

- 21 CFR 1040.10 and 1040.11, Performance standards for laser products

- ANSI Z136.1 and Z136.3, safe use of lasers; use of lasers in health care

#### 4 Definitions

| **Term**               | **Meaning**                                                                                                            |
|------------------------|------------------------------------------------------------------------------------------------------------------------|
| As-found               | Readings taken before any cleaning, adjustment or repair.                                                              |
| As-left                | Readings taken after all work is finished, in the condition the unit is released.                                      |
| Correction factor (CF) | Multiplier from the sensor's calibration certificate at the laser wavelength. Corrected power = meter indication x CF. |
| Error                  | (Corrected power - set power) / set power, in percent. Positive means the laser delivers more than it says.            |

#### 5 Equipment and Materials

| **Item**                                                     | **Asset**      | **Minimum capability if substituted**                                            |
|--------------------------------------------------------------|----------------|----------------------------------------------------------------------------------|
| Thermal power sensor, Lumetric LT-300-CO2                    | PM-104         | 10.6 um calibrated, 1 to 100 W, aperture 45 mm or larger, U (k=2) 3.0% or better |
| Power meter console, Lumetric LM-2                           | PM-103         | Compatible with sensor; 10 s averaging; 0.01 W resolution                        |
| Sensor stand with 150 mm standoff rod                        | FX-03          | Holds handpiece square to sensor at 150 mm                                       |
| Beam block, firebrick                                        | BB-01          | Rated for 40 W CW at 10.6 um                                                     |
| Eyewear, clear polycarbonate CO2                             | EW-11 to EW-14 | OD 5+ at 10,600 nm                                                               |
| Thermometer / hygrometer                                     | TH-09          | 1 C, 5% RH                                                                       |
| Lens tissue; anhydrous isopropyl alcohol; powder-free gloves | \-             | \-                                                                               |

Check that every item with an asset number is inside its calibration due date before starting.

#### 6 Safety

6.1 The SC-40 is a Class 4 laser. Work only in laser room L-1 with the door interlock on, the warning sign lit and no more than two people inside.

6.2 Everyone in the room wears CO2 eyewear whenever the key switch is on. Eyewear for other wavelengths does not protect at 10.6 um.

6.3 The beam is invisible. Trust the beam block and the sensor position, not the aiming beam.

6.4 Panels stay on. This procedure needs no access to the RF supply. If a panel must come off, stop and follow the lockout steps in QP-009.

#### 7 Preparation

7.1 Enter the unit serial number, software version, hour meter and current power table offset on CF-014-1.

7.2 Record room temperature and humidity. Continue only between 18 and 26 C and below 70% RH.

7.3 Turn on console PM-103 with sensor PM-104 connected. Allow 30 minutes.

7.4 Clamp the handpiece on FX-03 with the 150 mm rod touching the sensor housing. Remove the rod.

7.5 Turn the laser on and leave it in STANDBY for 15 minutes.

7.6 On the console set wavelength to 10.6 um, range to AUTO and averaging to 10 s.

7.7 With the laser in STANDBY, press ZERO. Confirm the console reads within 0.05 W of zero.

#### 8 Procedure

##### 8.1 As-found readings

| **WARNING** Class 4 invisible beam. Eyewear on, beam path clear and sensor in place before READY is pressed. |
|--------------------------------------------------------------------------------------------------------------|

8.1.1 Set the panel to CONTINUOUS, 5 W.

8.1.2 Press READY. Confirm the aiming beam is centered on the sensor within 3 mm.

8.1.3 Fire for 40 s. At 30 s start the console 10 s average.

8.1.4 Record the meter indication on CF-014-1 exactly as shown. Do not apply the CF by hand; the sheet does it.

8.1.5 Repeat until three readings are recorded at this setting.

8.1.6 Repeat steps 8.1.1 to 8.1.5 at 10, 20, 30 and 40 W. Let the sensor fall below 0.10 W between readings.

8.1.7 Compare each error with the as-found limits in Table 1 and follow Table 2.

##### 8.2 Cleaning and adjustment

8.2.1 Press STANDBY. Turn the key off and remove it.

8.2.2 Remove the handpiece and inspect the focusing lens. Clean with one wipe of lens tissue and isopropyl alcohol. Replace if pitted or if the coating has lifted.

8.2.3 Refit the handpiece, repeat step 7.4 and take three readings at 20 W.

8.2.4 If the error at 20 W is now within 5.0%, go to 8.3.

8.2.5 Otherwise open SERVICE \> POWER TABLE and enter: new offset = present offset + (20.00 W - corrected power).

8.2.6 Press STORE. The new offset is active at once.

##### 8.3 As-left readings

8.3.1 Repeat 8.1.1 to 8.1.6 and record the results in the as-left section.

8.3.2 If any point is outside the as-left limits, repeat 8.2.5 to 8.3.1 once. If it is still outside, go to Table 2, last row.

##### 8.4 Close out

8.4.1 Press STANDBY, turn the key off and remove it. Fit the handpiece cap.

8.4.2 Fit a calibration label with the date, due date, technician initials and CP-014.

8.4.3 Return the key to the key cabinet and sign the laser room log.

#### 9 Acceptance Limits and Disposition

**Table 1. Limits, corrected power in watts**

| **Set power** | **As-found, no adjustment (10%)** | **As-left (5%)** | **Report to Quality if outside (20%)** |
|---------------|-----------------------------------|------------------|----------------------------------------|
| 5 W           | 4.50 to 5.50                      | 4.75 to 5.25     | 4.00 to 6.00                           |
| 10 W          | 9.00 to 11.00                     | 9.50 to 10.50    | 8.00 to 12.00                          |
| 20 W          | 18.00 to 22.00                    | 19.00 to 21.00   | 16.00 to 24.00                         |
| 30 W          | 27.00 to 33.00                    | 28.50 to 31.50   | 24.00 to 36.00                         |
| 40 W          | 36.00 to 44.00                    | 38.00 to 42.00   | 32.00 to 48.00                         |

**Table 2. What to do with the result**

| **Result**                                 | **Action**                                                                                                          |
|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| All as-found errors within 10%             | No adjustment. As-found readings stand as as-left. Go to 8.4.                                                       |
| Any as-found error over 10%, none over 20% | Clean and adjust (8.2), then as-left readings (8.3).                                                                |
| Any as-found error over 20%                | Find the cause before adjusting. Open a QF-021 the same day so Quality can review cases since the last calibration. |
| As-left cannot be met after two passes     | Red HOLD tag. Open a QF-021. Unit goes to tube or arm service; do not release.                                      |

#### 10 Measurement Uncertainty

Evaluated at 20 W by the method in QP-004 Appendix B.

| **Source**                              | **Value**  | **Divisor** | **Standard uncertainty** |
|-----------------------------------------|------------|-------------|--------------------------|
| Sensor calibration certificate, 10.6 um | 3.0% (k=2) | 2           | 1.50%                    |
| Sensor drift between calibrations       | 1.0%       | 1.732       | 0.58%                    |
| Repeatability, mean of 3 (s = 0.90%)    | 0.90%      | 1.732       | 0.52%                    |
| Position on sensor, within 3 mm         | 0.4%       | 1.732       | 0.23%                    |
| Combined                                |            |             | 1.71%                    |
| Expanded, k=2                           |            |             | 3.4%                     |

Manufacturer's accuracy is 20%. Ratio 20 / 3.4 = 5.9 to 1, which meets the 4 to 1 minimum.

#### 11 Records

File the completed CF-014-1 in the equipment file for the serial number within one business day. Retain for the life of the unit plus 3 years.

#### 12 Revision History

| **Rev** | **Date**   | **Change**                                                       | **By**  |
|---------|------------|------------------------------------------------------------------|---------|
| A       | 2019-03-11 | First issue.                                                     | C. West |
| B       | 2021-06-14 | Added 30 W point. Interval 12 to 6 months for units that travel. | C. West |
| C       | 2023-11-02 | PM-104 replaces PM-087. Uncertainty table added.                 | N. Park |
| D       | 2025-10-06 | Moved to QP-004 Rev F section order. Reading time 30 s to 40 s.  | N. Park |

## Cal\_cert\_PM-118\_TLO-26-03817.pdf

[Open the file](inputs/Cal_cert_PM-118_TLO-26-03817.pdf) · PDF, 42 KB

```
Tri-Lakes Optical Metrology   Huntsville, AL   ISO/IEC 17025 accredited calibration laboratory
Certificate TLO-26-03817
Page 1
CERTIFICATE OF CALIBRATION
Certificate no. TLO-26-03817
Customer
Wolf River Mobile Surgical, Inc., Memphis, TN
Customer PO
26-0288
Instrument
Thermal power sensor, Lumetric LT-150-BB
Serial no.
0655
With console
Lumetric LM-2
Serial no.
21340
Customer asset
PM-118 (sensor), PM-117 (console)
Date received
2026-03-12
Calibrated
2026-03-19
Due, per customer
2027-03-31
Condition as
received
Good. Absorber clean, no burn marks.
Adjustment
None. As-found =
as-left.
Method
Substitution against a thermopile transfer standard (TS-07, traceable to the SI through NIST) using stable
laser sources at each wavelength, procedure TP-112 rev. 9. Beam 25 mm diameter (1/e2), centered, normal
incidence. Console averaging 10 s. Pulsed source used at 2.10 um and 2.94 um, 20 Hz.
Conditions: 22.1 C +/- 0.5 C, 41% RH.
Results: response by wavelength
Wavelength (um)
Applied power (W)
Indicated power (W)
Correction factor CF
Uncertainty of CF,
k=2
0.532
5.00
4.97
1.006
2.0%
1.064
20.00
19.82
1.009
2.0%
2.10
20.00
19.65
1.018
2.4%
2.94
10.00
9.74
1.027
3.2%
True power = indicated power x CF. The console was set to the BB (broadband) wavelength setting for
every row. Use the same setting when applying these factors.
Results: linearity at 1.064 um
Applied power (W)
Indicated power (W)
Ratio to response at 20 W
5.00
4.96
1.001
20.00
19.82
1.000
50.00
49.5
0.999
100.0
99.0
0.999
Nonlinearity from 5 to 100 W is within 0.2% and is included in the stated uncertainty.
Uncertainties are expanded with coverage factor k=2, about 95% confidence. Results apply only to the item
listed. This certificate may be copied only in full.
Calibrated by
R. Ostrander, Metrologist
2026-03-19
Reviewed by
L. Pham, Technical Manager
2026-03-20
```

## Corvane\_HL-60\_Service\_Manual\_Section6.pdf

[Open the file](inputs/Corvane_HL-60_Service_Manual_Section6.pdf) · PDF, 51 KB

```
--- page 1 of 3 ---
Corvane HL-60 Holmium Laser System   Service Manual   Section 6: Output Calibration
Corvane Medical Systems   Doc. 60-1180 rev. C   January 2026
6-1
6.1 General
This section covers verification and adjustment of delivered energy for the HL-60 holmium laser system. The
work is done from the touch screen in Service Mode. No protective cover is removed. Only the blast shield
access door is opened, and only with the system disconnected from mains power.
The HL-60 controls its output in closed loop. A beam sampler sends about 1% of each pulse to the energy
monitor. The monitor signal is multiplied by the constant MON GAIN and compared with the energy set on the
screen. The pump is then driven so that the two agree.
Ho:YAG cavity
and pump lamp
Beam sampler
about 1%
Focusing lens
Blast shield
HL-4410
Fiber port
SMA-905
Energy monitor
x MON GAIN
Pump control
The monitor looks at the beam before the lens, shield and fiber.
Loss after the sampler is not seen by the control loop.
Figure 6-1. Energy monitoring and control loop
Because the loop forces the monitored value to equal the set value, the screen normally shows the set energy
whether or not that energy is reaching the fiber tip. Delivered energy must be checked with an external power
meter. Average power and pulse energy are related by P = E x f, where f is the repetition rate.
6.2 Output specifications
Parameter
Value
Laser medium / wavelength
Ho:YAG, 2.10 um (2,100 nm), pulsed
Pulse energy
0.2 to 3.5 J
Repetition rate
5 to 50 Hz
Maximum average power
60 W
Pulse duration
SHORT 250 us, LONG 600 us nominal (calibrate in LONG)
Accuracy of delivered energy, at tip of 365 um
fiber
+/- 15% of set value, after warm-up
Aiming beam
532 nm, under 5 mW, Class 3R
Laser class
Class 4
Mains
208 to 240 V, 60 Hz, 30 A single phase
Operating environment
18 to 26 C, 20 to 70% RH, non-condensing
Recommended calibration interval
12 months, and after service to the lamp, cavity optics, shield
housing or monitor board
6.3 Laser hazard data
Condition
Value
Maximum permissible exposure, eye, 2.1 um, 10 s and longer
0.1 W/cm2
Nominal ocular hazard distance, bare 365 um fiber, 0.22 NA, 60 W
1.1 m (43 in)
Minimum eyewear optical density at 2,100 nm
4

--- page 2 of 3 ---
Corvane HL-60 Holmium Laser System   Service Manual   Section 6: Output Calibration
Corvane Medical Systems   Doc. 60-1180 rev. C   January 2026
6-2
WARNING  The 2.1 um treatment beam is invisible. Direct or scattered exposure can burn the cornea and
skin. Everyone in the controlled area must wear eyewear marked for 2,100 nm.
6.4 Entering Service Mode
1.  Turn the key switch to O. Insert the service key in the rear SERVICE port.
2.  Turn the key switch to I. Self-test takes about 3 minutes. The system stops in STANDBY.
3.  Connect the 365 um test fiber to the fiber port, finger tight. The blue ring on the screen shows that the fiber
is recognized.
4.  Press and hold the Corvane logo for 5 seconds. Enter the service PIN.
5.  Select CAL, then OUTPUT. The screen shows SET ENERGY, RATE, PULSE, MON GAIN and the pulse
counter.
6.  Select READY and press the footswitch to fire. Release the footswitch to stop. Select STANDBY when
not firing.
Allow the system to reach thermal equilibrium before judging output. Output rises as the coolant warms. The
time needed depends on room temperature and on how the system is ventilated, and should be established by the
service organization for its own site.
6.5 Adjusting MON GAIN
Use the reading at 1.0 J, 20 Hz. All loss that can be removed by cleaning or replacing parts must be removed
first (6.6). Then calculate:
New MON GAIN = present MON GAIN x (measured average power / 20.0 W)
Measured average power is the true power at the fiber tip, after any correction that applies to the power meter. A
lower MON GAIN raises the delivered energy.
1.  Select STANDBY. Touch MON GAIN and enter the new value to three decimals.
2.  Select SAVE. The screen shows SAVED, RESTART TO APPLY.
3.  Turn the key switch to O, wait 30 seconds, and turn it to I. The new value is not used until the system
restarts.
4.  After restart fire for 60 seconds at 1.0 J, 20 Hz before taking readings. If the system was off for more than
5 minutes, repeat the full warm-up.
Limit
Value
If exceeded
MON GAIN range
0.850 to 1.200
Screen shows E-30 and refuses the entry. Suspect cavity
optics, lamp or monitor board.
Change in one adjustment
0.150
Find the cause of the loss before adjusting.
6.6 Blast shield inspection and replacement
The blast shield is a coated window that protects the focusing lens from debris thrown back by a damaged fiber.
It is a consumable. Part number HL-4410.
WARNING  Turn the key switch to O, remove the key and unplug the mains cord before opening the shield
door.
1.  Disconnect the fiber and cap the connector. Open the shield door below the fiber port by its quarter-turn
latch.

--- page 3 of 3 ---
Corvane HL-60 Holmium Laser System   Service Manual   Section 6: Output Calibration
Corvane Medical Systems   Doc. 60-1180 rev. C   January 2026
6-3
2.  Wearing powder-free gloves, slide the shield cartridge straight out. Hold it by the edges against a white
background and look across the surface.
3.  Loose dust may be blown off with dry filtered air. Replace the shield if there is any brown spot, pit, crack
or coating damage. Do not wipe a spotted shield and refit it.
4.  Slide the cartridge in with the arrow pointing to the fiber port until it clicks. Close and latch the door. An
open door shows E-07.
5.  Reconnect the mains cord and fiber and restart. If the system was off for more than 5 minutes, repeat the
full warm-up.
6.7 Test fiber
Use fiber HL-F365T (365 um core, 0.22 NA, 3 m, SMA-905) reserved for testing. Inspect the tip under
magnification before use. The face must be flat, clean and free of chips. If it is damaged, strip 10 mm of jacket,
score once with a cleaver and pull straight. The aiming beam on a white card should be round with an even
edge. Do not bend the fiber to less than 60 mm radius while firing.
6.8 Leaving Service Mode
Select EXIT, then STANDBY. Turn the key switch to O, remove the service key and restart once to confirm
that the normal user screen appears with no fault code.
6.9 Codes that may appear during calibration
Code
Meaning
Action
E-07
Shield door open
Close and latch the door.
E-12
Pump energy at upper limit
Loop cannot reach set energy. Stop. Lamp or cavity service.
E-15
Coolant over 40 C
Leave in STANDBY until below 35 C. Check air filter.
E-21
Fiber not recognized
Reseat connector. Try another test fiber.
E-30
MON GAIN out of range
Do not force. See 6.5.
```

## HL60\_bench\_notes.docx

[Open the file](inputs/HL60_bench_notes.docx) · Word document, 97 KB

**HL-60 bench notes (N. Park)**

Typed up from the notebook so you can read them. Numbers are in HL60_trial_data.xlsx, one tab per day more or less.

**Mon Aug 3**

First two HL-60s in, SN 0398 and SN 0412. Six in the fleet by end of month. Software 3.2.1 on both. They land on Bench 3 in L-1 because that is the only 208 V / 30 A receptacle in the room. Read Section 6 of the manual twice. Good news, nothing needs the covers off: gain is a number on the service screen, and the blast shield has its own little door.

**Wed Aug 5, SN 0398, first try**

- Wiped the blast shield before I took a single reading. So much for knowing how it arrived. As-found comes FIRST, before you clean or touch anything.

- Only did three settings and held the fiber with a clamp at about 45 mm. Method changed after this so do not build anything on that tab. 0398 gets a full run under the released procedure before it ships.

- LM-2 has no place to type a correction factor. It shows raw. CF from the PM-118 cert at 2.10 um has to be put in on the sheet.

**Thu Aug 6, how far back**

- 0.22 NA fiber so the beam opens up fast. Walked the tip from 40 to 120 mm off the sensor face. Flat in the middle, falls off past 90 or so where the edge of the beam starts missing the 50 mm aperture.

- Settled on 60 mm, good to +/- 5 mm. Beam is roughly 27 mm across there. Made a standoff on the printer, FX-07: V-groove for the fiber, foot that butts up to the sensor face.

- Tip square to the sensor, aiming beam centered within 3 mm.

- Sketch of what is on the bench, beam block BB-03 sits behind the sensor:

(picture)

**Mon Aug 10, warm-up and how long to fire**

- Cold start, 0412, 1.0 J x 20 Hz, reading every 2 min. I never wrote down an official warm-up time. Rule I have always used: the first time after which it stays within 1% of where it ends up (average the last five readings), rounded up to the next 5 min. Data is on the Warmup tab, please work it out and put it in. STANDBY in between, firing only for the reading.

- Fire 30 s, start the LM-2 10 s average at 20 s. See Settling tab, it is dead flat by then.

- Between readings let the sensor drop under 0.05 W. Takes about 2 min after 35 or 60 W.

**Tue Aug 11, SN 0412, the real run**

This is the order I want in the procedure:

- As-found at five settings, three readings each: 0.5 J x 10 Hz, 1.0 x 10, 1.0 x 20, 3.5 x 10, 1.2 x 50. That covers the bottom end, the biggest pulse and full power. LONG pulse mode throughout.

- Then key off, unplug, look at the blast shield. Every time, even if the numbers are fine. Any brown spot or pit, change it. 0412 had two brown spots. Fiber tip under the scope too, recleave if chipped.

- If you changed the shield or recleaved, take three more at 1.0 x 20. Fixed part of it on 0412 but not enough.

- Still more than 5% off at 1.0 x 20? New gain, from THAT reading, not the as-found. Gain was 1.084, I put in 1.007. It does nothing until you restart (key off, wait 30 s, key on). I forgot that and spent ten minutes being annoyed.

- After the restart, fire 60 s at 1.0 x 20 and then do all five again, as-left.

- If as-found was all good AND the shield and tip were left alone, as-found stands as as-left. If you touched either one, as-left gets done.

- Two goes at the gain, max. After that it is not a gain problem, red tag it.

**Wed Aug 12, loose ends for the uncertainty table**

- 0412, ten in a row at 1.0 x 20 (Repeat tab), and the three test fibers swapped at the same setting (Fibers tab). With the Distance tab and the cert that is everything QP-004 Appendix B asks for. I ran out of week before doing the math.

- Use any of TF-365-1, -2, -3. Test fibers only, never one going out to a case.

**Thu Aug 13, talked to Bernice and Sharon**

- Limits agreed: as-found 10% before we touch anything, as-left 5%, and 20% is the line where Bernice gets a QF-021 the same day. 20% is also the federal limit for the built-in measurement on a medical laser. Corvane's own spec is 15%.

- Interval 6 months like everything else that rides in a truck, even though Corvane says 12. Also after any shield housing, optics, lamp or monitor board work.

- Sharon: 2.1 um goggles are EW-21 to EW-24. The CO2 ones hang on the same rack and look alike, so make the document say it. She wants the hazard distance from the manual in there too.

- Service PIN and the service key are in Sharon's key cabinet. Say that, but do not print the PIN.

- Data sheet: same idea as CF-014-1. Kavita has to be able to type in raw watts and have it tell her pass, adjust or stop, and work out the gain for her. It also has to leave room for the reading after the shield change.

## HL60\_trial\_data.xlsx

[Open the file](inputs/HL60_trial_data.xlsx) · Excel workbook, 12 KB

**Sheet: 0412 run 11Aug**

| SN 0412 full run, Tue 11 Aug 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| N. Park. Meter PM-117, sensor PM-118, fiber TF-365-2, standoff FX-07 at 60 mm. Software 3.2.1. LONG pulse. |   |   |   |   |   |
| Room 22.4 C, 46% RH (TH-09). Pulse counter 184,206 at start. Laser on from 07:40, first reading 08:15. |   |   |   |   |   |
| ALL WATTS ARE RAW METER INDICATION. No correction factor applied. |   |   |   |   |   |
| AS-FOUND, nothing cleaned |   |   |   | Gain in laser: 1.084 |   |
| Energy (J) | Rate (Hz) | Reading 1 (W) | Reading 2 (W) | Reading 3 (W) | Note |
| 0.5 | 10 | 4.29 | 4.31 | 4.28 |   |
| 1 | 10 | 8.61 | 8.58 | 8.63 |   |
| 1 | 20 | 17.21 | 17.16 | 17.19 |   |
| 3.5 | 10 | 30.28 | 30.21 | 30.33 |   |
| 1.2 | 50 | 51.2 | 51 | 51.3 | LM-2 auto-ranges to 0.1 W here |
| AFTER NEW BLAST SHIELD (HL-4410) |   |   |   | Gain in laser: 1.084 |   |
| Energy (J) | Rate (Hz) | Reading 1 (W) | Reading 2 (W) | Reading 3 (W) | Note |
| 1 | 20 | 18.24 | 18.27 | 18.25 | Better, not enough |
| Old shield had two brown spots. Fiber tip OK under FS-03, not recleaved. |   |   |   |   |   |
| Gain changed 1.084 to 1.007 at 09:52. Restarted. 60 s at 1.0 J x 20 Hz before reading. |   |   |   |   |   |
| AS-LEFT |   |   |   | Gain in laser: 1.007 |   |
| Energy (J) | Rate (Hz) | Reading 1 (W) | Reading 2 (W) | Reading 3 (W) | Note |
| 0.5 | 10 | 4.86 | 4.88 | 4.87 |   |
| 1 | 10 | 9.79 | 9.83 | 9.82 |   |
| 1 | 20 | 19.63 | 19.68 | 19.66 |   |
| 3.5 | 10 | 34.02 | 34.11 | 34.07 |   |
| 1.2 | 50 | 58.1 | 58.3 | 58.2 |   |
| Laser back in user mode, key to cabinet 10:55. Holding for paperwork. |   |   |   |   |   |

**Sheet: Warmup 10Aug**

| Cold start warm-up, SN 0412, Mon 10 Aug 2026 |   |   |
|---|---|---|
| 1.0 J x 20 Hz, gain 1.084. Key on at 07:30 = 0 min. Raw watts. STANDBY between readings. |   |   |
| Minutes from key on | Raw (W) | Coolant (C) |
| 2 | 15.62 | 21.8 |
| 4 | 15.98 | 23.9 |
| 6 | 16.31 | 25.8 |
| 8 | 16.52 | 27.3 |
| 10 | 16.71 | 28.6 |
| 12 | 16.83 | 29.6 |
| 14 | 16.95 | 30.3 |
| 16 | 17.08 | 30.9 |
| 18 | 17.13 | 31.3 |
| 20 | 17.17 | 31.6 |
| 22 | 17.16 | 31.7 |
| 24 | 17.21 | 31.9 |
| 26 | 17.18 | 31.9 |
| 28 | 17.22 | 32 |
| 30 | 17.19 | 32 |
| 32 | 17.2 | 32.1 |
| 34 | 17.23 | 32 |
| 36 | 17.18 | 32 |
| 38 | 17.21 | 32.1 |
| 40 | 17.2 | 32 |

**Sheet: Settling 10Aug**

| Sensor settling, SN 0412, Mon 10 Aug 2026 |   |
|---|---|
| 1.0 J x 20 Hz, one continuous 40 s firing, laser warm. Raw watts, LM-2 averaging OFF, logged by eye from video. |   |
| Seconds from footswitch | Raw (W) |
| 1 | 5.9 |
| 2 | 10.2 |
| 3 | 13.1 |
| 4 | 14.8 |
| 5 | 15.8 |
| 6 | 16.4 |
| 8 | 16.9 |
| 10 | 17.1 |
| 12 | 17.2 |
| 15 | 17.2 |
| 20 | 17.2 |
| 25 | 17.2 |
| 30 | 17.2 |
| 35 | 17.2 |
| 40 | 17.2 |

**Sheet: Distance 6Aug**

| Fiber tip to sensor face, SN 0398, Thu 6 Aug 2026 |   |   |
|---|---|---|
| 1.0 J x 20 Hz, laser warm, aiming beam centered. Raw watts, each is a mean of 3. Fiber slid in the FX-07 groove for 55, 65 and 70. |   |   |
| Distance (mm) | Raw (W) | Note |
| 40 | 19.66 | clamp |
| 50 | 19.63 | clamp |
| 55 | 19.65 | FX-07 |
| 60 | 19.62 | FX-07 |
| 65 | 19.56 | FX-07 |
| 70 | 19.53 | FX-07 |
| 80 | 19.44 | clamp |
| 90 | 19.31 | clamp |
| 100 | 18.97 | clamp |
| 120 | 17.71 | spilling over edge |

**Sheet: Repeat 12Aug**

| Repeatability, SN 0412 as-left, Wed 12 Aug 2026 |   |
|---|---|
| 1.0 J x 20 Hz, gain 1.007, TF-365-2, 60 mm. Laser to STANDBY and sensor re-zeroed between each. Raw watts. |   |
| # | Raw (W) |
| 1 | 19.64 |
| 2 | 19.78 |
| 3 | 19.55 |
| 4 | 19.71 |
| 5 | 19.6 |
| 6 | 19.83 |
| 7 | 19.67 |
| 8 | 19.58 |
| 9 | 19.75 |
| 10 | 19.69 |

**Sheet: Fibers 12Aug**

| Test fiber swap, SN 0412 as-left, Wed 12 Aug 2026 |   |   |
|---|---|---|
| 1.0 J x 20 Hz, gain 1.007, 60 mm. Raw watts, each is a mean of 3. |   |   |
| Fiber | Raw (W) | Tip |
| TF-365-1 | 19.48 | cleaved 12 Aug |
| TF-365-2 | 19.67 | cleaved 3 Aug |
| TF-365-3 | 19.79 | new |

**Sheet: 0398 first try 5Aug**

| SN 0398 first try, Wed 5 Aug 2026. SUPERSEDED, method changed |   |   |
|---|---|---|
| Shield wiped before starting. Clamp at about 45 mm. One reading each. Raw watts. |   |   |
| Energy (J) | Rate (Hz) | Raw (W) |
| 1 | 10 | 9.71 |
| 1 | 20 | 19.58 |
| 1.2 | 50 | 57.6 |

## QP-004\_RevF\_Calibration\_Procedures.pdf

[Open the file](inputs/QP-004_RevF_Calibration_Procedures.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Wolf River Mobile Surgical, Inc.   QP-004 Rev F
Printed copies are uncontrolled
Page 1
Document
QP-004
Revision
F
Title
Preparation and Control of Calibration Procedures
Effective
2025-09-15
Owner
B. Little, Quality Manager
Approved
C. Sanchez, Director of
Clinical Engineering
1 Purpose and scope
Sets out how calibration procedures (CP) and their data sheets (CF) are written, numbered, reviewed and
released. Applies to all equipment calibrated in house. Assume the reader is a trained biomedical or laser
technician who has never worked on the model in question.
2 Numbering and status
2.1  Procedures are numbered CP-nnn. The data sheet takes the same number: CF-nnn-1.
2.2  A new document is submitted to the Quality Manager as Rev A DRAFT. Effective date and signature
dates are left blank. Document control fills them in at release.
2.3  Every page carries the company name, document title, number, revision and page x of y.
3 Sections
Every CP uses these sections in this order: 1 Purpose, 2 Scope, 3 References, 4 Definitions, 5 Equipment
and Materials, 6 Safety, 7 Preparation, 8 Procedure, 9 Acceptance Limits and Disposition, 10 Measurement
Uncertainty, 11 Records, 12 Revision History. Sections that do not apply are kept and marked Not applicable.
4 Writing rules
4.1  Number every step. One action per step. Start with the verb.
4.2  Give every setting as a number with its unit, worded as it appears on the instrument.
4.3  Put a warning directly before the step it applies to, as well as in Section 6.
4.4  As-found readings come before any cleaning, adjustment or repair.
4.5  List test equipment by asset number and give the minimum capability so that a substitute can be
chosen. The technician checks due dates on the day.
4.6  Give acceptance limits in the unit being compared, to two decimals, as well as in percent. Say whether
they apply to raw or corrected values.
4.7  Every possible result must lead to a stated action, including when to stop.
4.8  Include a figure of the setup when distance, angle or position affects the reading.
4.9  Do not print passwords, PINs or key codes. Say who holds them.
4.10  Every reading asked for in the procedure has a place on the data sheet.
5 Data sheets
5.1  Excel, US Letter, printable on one or two pages.
5.2  Entry cells are pale yellow. Calculated cells are locked, without a password.
5.3  The technician enters raw readings. The sheet applies correction factors and shows mean, corrected
value, error to 0.1% and result.
5.4  A blank sheet shows no results and no error messages.
5.5  Each new data sheet is proved before release by entering one complete set of real readings. The filled
copy goes to the Quality Manager with the draft and serves as the calibration record for that unit if the
run was complete.

--- page 2 of 2 ---
Wolf River Mobile Surgical, Inc.   QP-004 Rev F
Printed copies are uncontrolled
Page 2
6 Intervals and due dates
6.1  Equipment that travels to customer sites: 6 months, or the manufacturer's interval if shorter.
6.2  The due date is the last day of the month in which the interval ends. Example: calibrated 2026-01-12, 6
months, due 2026-07-31.
7 Out-of-tolerance results
When an as-found result is beyond the reporting limit in the CP, the technician opens a QF-021
Nonconformance Report the same day. Quality decides whether customers must be told. Units that cannot be
brought within as-left limits get a red HOLD tag and are not released.
Appendix A Review path
Step
Who
What
1
Author
Draft CP, blank CF, filled CF
2
Laser Safety Officer (S. Reyes)
Section 6 and warnings, laser procedures only
3
Quality Manager (B. Little)
Content, limits, uncertainty, records
4
Document control (K. Rice)
Release, effective date, training list
Appendix B Uncertainty method for optical power
Evaluate at one mid-range setting. Express every term as a percent of reading. Divide each value by its
divisor to get a standard uncertainty.
Source
Value to use
Divisor
Sensor calibration
U (k=2) from the certificate at the laser wavelength
2
Sensor drift between
calibrations
House allowance, 1.0%
1.732
Repeatability
Sample standard deviation of 10 repeat readings
Square root of the number
of readings averaged in
the CP
Position
Half the spread (max minus min) over the distance or
offset range the CP allows
1.732
Delivery fiber, if one is used
Half the spread among the test fibers the CP allows
1.732
Combined standard uncertainty is the square root of the sum of the squares. Expanded uncertainty U = 2 x
combined. Report to 0.1%.
Ratio = manufacturer's accuracy specification / U. It must be at least 4 to 1. If it is not, talk to Quality before
writing limits.
```

## Test\_equipment\_list\_2026-08-10.xlsx

[Open the file](inputs/Test_equipment_list_2026-08-10.xlsx) · Excel workbook, 8 KB

**Sheet: Test Equipment**

| Wolf River Mobile Surgical, Inc.   Test Equipment and Fixture List (QF-015) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Printed from the asset register 2026-08-10, K. Rice |   |   |   |   |   |   |   |   |   |   |
| Asset | Description | Make / model | Serial | Range / rating | Location | Interval (mo) | Last cal | Cal due | Status | Remarks |
| BB-01 | Beam block, firebrick | shop made | - | 40 W CW, 10.6 um | L-1 |   |   |   | In use |   |
| BB-03 | Beam block, water-backed aluminum, black anodized | Lumetric BD-100 | 0091 | 100 W avg, 0.4 to 11 um | L-1 |   |   |   | In use |   |
| CL-02 | Fiber cleaver, pen, sapphire | Norwell FC-S | - | 200 to 600 um core | L-1 drawer 2 |   |   |   | In use |   |
| ES-01 | Electrical safety analyzer | Delmar ESA-620 | 31842 | - | Bench 1 | 12 | 2026-01-14 | 2027-01-31 | In use |   |
| ES-02 | Electrical safety analyzer | Delmar ESA-620 | 31907 | - | Field kit A | 12 | 2025-09-09 | 2026-09-30 | In use |   |
| EU-01 | Electrosurgical analyzer | Delmar QA-ES3 | 20118 | to 500 W | Bench 1 | 12 | 2025-11-18 | 2026-11-30 | In use |   |
| EW-11 to EW-14 | Laser eyewear, clear polycarbonate | Norwell CO2-C | - | OD 5+ @ 10,600 nm | L-1 rack |   |   |   | In use | Inspected 2026-07-06 |
| EW-16, EW-17 | Laser eyewear, green | Norwell YAG-G | - | OD 7+ @ 1,064 nm | L-1 rack |   |   |   | In use | Inspected 2026-07-06 |
| EW-18 to EW-20 | Laser eyewear, orange | Norwell KTP-O | - | OD 6+ @ 532 nm | L-1 rack |   |   |   | In use | Inspected 2026-07-06. EW-19 lens scratched, replaced |
| EW-21 to EW-24 | Laser eyewear, clear | Norwell HOL-C | - | OD 5+ @ 2,100 nm | L-1 rack |   |   |   | In use | New 2026-07-28, inspected on receipt |
| FS-03 | Fiber inspection scope, 200x | Norwell FV-200 | 11460 | SMA-905 and bare fiber | L-1 |   |   |   | In use |   |
| FX-03 | Sensor stand, 150 mm standoff rod | shop made | - | SC-40 handpiece | L-1 |   |   |   | In use |   |
| FX-07 | Fiber standoff, 60 mm, V-groove | shop made | - | 60 mm, checked w/ CAL-12 | L-1 |   |   |   | In use | Added 2026-08-06 |
| CAL-12 | Caliper, digital, 150 mm | Hartwell 500 | B2207711 | 0 to 150 mm | Bench 2 | 12 | 2026-02-10 | 2027-02-28 | In use |   |
| OS-02 | Oscilloscope, 100 MHz | Tandem TDO-1104 | C014882 | - | Bench 2 | 12 | 2026-04-21 | 2027-04-30 | In use |   |
| PD-01 | Photodetector, InGaAs, biased | Lumetric PD-IG | 0442 | 0.8 to 1.7 um | Bench 2 |   |   |   | In use | Pulse timing only, not for power |
| PM-087 | Thermal power sensor | Lumetric LT-100-CO2 | 0217 | 100 W, 10.6 um | Stores | 12 | 2022-10-04 | 2023-10-31 | Retired | Replaced by PM-104 |
| PM-103 | Power meter console | Lumetric LM-2 | 20588 | - | L-1 | 12 | 2026-05-12 | 2027-05-31 | In use | Paired with PM-104 |
| PM-104 | Thermal power sensor | Lumetric LT-300-CO2 | 0390 | 1 to 300 W, 10.6 um, 55 mm aperture | L-1 | 12 | 2026-05-12 | 2027-05-31 | In use | CO2 only |
| PM-117 | Power meter console | Lumetric LM-2 | 21340 | 0.01 W res. to 50 W, 0.1 W above | L-1 | 12 | 2026-03-19 | 2027-03-31 | In use | Paired with PM-118 |
| PM-118 | Thermal power sensor, broadband | Lumetric LT-150-BB | 0655 | 0.5 to 150 W, 0.5 to 3 um, 50 mm aperture | L-1 | 12 | 2026-03-19 | 2027-03-31 | In use | Cert TLO-26-03817 |
| PM-121 | Thermal power sensor, broadband | Lumetric LT-30-BB | 0712 | 0.05 to 30 W, 0.5 to 3 um, 17 mm aperture | L-1 | 12 | 2026-03-19 | 2027-03-31 | In use | Low power diode units |
| PM-124 | Photodiode power sensor | Lumetric LP-3-SI | 1180 | 5 nW to 500 mW, 0.4 to 1.1 um | Bench 2 | 12 | 2025-08-12 | 2026-08-31 | In use | Aiming beams. Due out with Aug shipment |
| SW-02 | Stopwatch | Tandem T-10 | - | 0.01 s | L-1 | 24 | 2025-06-17 | 2027-06-30 | In use |   |
| TF-365-1 | Test fiber, 365 um, SMA-905, 0.22 NA, 3 m | Corvane HL-F365T | lot 2614 | 60 W at 2.1 um | L-1 drawer 2 |   |   |   | In use | Not for clinical use |
| TF-365-2 | Test fiber, 365 um, SMA-905, 0.22 NA, 3 m | Corvane HL-F365T | lot 2614 | 60 W at 2.1 um | L-1 drawer 2 |   |   |   | In use | Not for clinical use |
| TF-365-3 | Test fiber, 365 um, SMA-905, 0.22 NA, 3 m | Corvane HL-F365T | lot 2614 | 60 W at 2.1 um | L-1 drawer 2 |   |   |   | In use | Not for clinical use |
| TH-09 | Thermometer / hygrometer | Hartwell TH-2 | 88213 | 0 to 50 C, 10 to 95% RH | L-1 | 12 | 2026-06-02 | 2027-06-30 | In use |   |
| TH-10 | Thermometer / hygrometer | Hartwell TH-2 | 88214 | 0 to 50 C, 10 to 95% RH | Stores | 12 | 2026-06-02 | 2027-06-30 | In use |   |
