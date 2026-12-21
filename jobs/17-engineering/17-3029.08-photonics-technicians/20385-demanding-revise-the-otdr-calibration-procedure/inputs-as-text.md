# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-06-25\_Duncan\_OTDR\_requirements.eml

[Open the file](inputs/2026-06-25_Duncan_OTDR_requirements.eml) · email, 2 KB

```
From: Stephen Duncan <stephen.duncan@trinityblackland.com>
To: Vincent Phillips <vincent.phillips@trinityblackland.com>
Cc: Kathleen Howell <kathleen.howell@trinityblackland.com>, Folake Padilla <folake.padilla@trinityblackland.com>
Date: Thu, 25 Jun 2026 16:22:10 -0500
Subject: OTDR calibration, requirements from Telecommunications Field Operations

Vincent,

Further to our meeting on Tuesday, these are the points Field Operations asks the laboratory to take into account in the revised OTDR procedure.

1. All OTDRs on the register are to be covered, every port. We would prefer not to send units away. The multimode ports on the FT-80Q units are used on relay and SCADA jumpers, and the 1650 nm port on the NX-565 units is used on working circuits.

2. Each unit is to come back with the user's settings as they were, including IOR for each wavelength. Stored traces are evidence for open outage reports and must not be deleted.

3. Please specify in the procedure the IOR value to be set in each unit so that 1310 nm and 1550 nm give the same distance. On the Forney to Terrell OPGW last month, TE-4412 placed the same splice at 31,412 m at 1310 nm and 31,425 m at 1550 nm, with the IOR at 1.46770 for both. The crew opened the wrong splice enclosure. Folake Padilla has asked whether the unit is faulty. She would like an answer she can give to the line crews.

4. Units will be released to you by service center from Monday, 17 August. Hurricane season staffing means we can spare no more than six at one time.

Director Howell has asked that the out-of-service period for each unit be no more than three working days, excluding repairs.

Regards,

Stephen Duncan
Supervisor, Telecommunications Field Operations
Trinity Blackland Electric Delivery Company
```

## Haldane\_FT-80\_Data\_Sheet.pdf

[Open the file](inputs/Haldane_FT-80_Data_Sheet.pdf) · PDF, 41 KB

```
Haldane Test Equipment   DS-FT80-E   Issue 7
Page 1
Haldane FT-80 Series Fiber Tester
Data sheet and operating notes DS-FT80-E
Optical ports
Item
FT-80
FT-80Q
Single-mode port
1310 / 1550 nm, 9/125 µm, FC/UPC
1310 / 1550 nm, 9/125 µm, FC/UPC
Multimode port
Not fitted
850 / 1300 nm, 50/125 and 62.5/125 µm, FC/PC
Center wavelength tolerance
± 20 nm
± 20 nm; 850 ± 10 nm; 1300 ± 20 nm
Dynamic range, SNR = 1
37 / 35 dB at 20 µs
37 / 35 dB at 20 µs; 24 / 26 dB at 200 ns / 1 µs
Peak pulse power, maximum
+23 dBm
+23 dBm; multimode +20 dBm
Laser class
1M
1M; multimode 1
Accuracy
Item
Specification (18 °C to 28 °C, after 20 minutes)
Distance
± (1 m + 0.005 % × distance + sample spacing), not including index error
Loss linearity
± 0.04 dB/dB
Sample spacing
0.32 m to 20 km; 0.64 m to 40 km; 1.28 m to 80 km; 2.56 m to 160 km
Operating notes
1. Distance on the screen is computed from the two-way travel time, the velocity of light in vacuum (299 792 458 m/s)
and the group index entered. Distance zero is at the front panel connector. The index is set to five decimals for each
wavelength. Cursor resolution is 0.01 m.
2. Pulse width may be set to 10, 30, 100, 300 ns, 1, 3, 10 or 20 µs. Averaging is 15 s to 600 s.
3. LSA and two-point loss are available between cursors. Keep cursors at least two pulse lengths beyond a connector.
4. Use the single-mode port only with single-mode fiber and the multimode port only with multimode fiber. Do not
connect the ports to a live fiber. Maximum input at either port is −20 dBm in operation; the receiver can be damaged
above +10 dBm.
5. Settings may be stored in any of eight memories (SETUP, STORE) and recalled.
6. The instrument contains no field-adjustable parts affecting accuracy. Return to Haldane Test Equipment,
Harrisburg, Pennsylvania, for adjustment. Support for the FT-80 ends 31 December 2028.
```

## MCL-CP-231\_RevB\_OTDR\_Calibration.docx

[Open the file](inputs/MCL-CP-231_RevB_OTDR_Calibration.docx) · Word document, 39 KB

#### 1 Purpose

To check the distance and loss accuracy of portable OTDRs used by Telecommunications on OPGW and underground fiber.

#### 2 Scope

All OTDRs belonging to Telecommunications Field Operations. At the time of writing these are Norvane NX-500 series and Haldane FT-80 series units.

#### 3 References

Manufacturers' user guides. Certificate for fiber standard set TFS-4. MCL-QP-014 Rev 2.

#### 4 Equipment

| **Item**                                                                 | **Asset** |
|--------------------------------------------------------------------------|-----------|
| Fiber standard set, spools A, B and C in cabinet                         | TFS-4     |
| Launch lead to suit the OTDR port                                        | LJ series |
| Variable optical attenuator                                              | VOA-2     |
| Optical spectrum analyzer (optional, only if a laser fault is suspected) | OSA-1     |
| Lint-free wipes, isopropyl alcohol, click cleaner                        | Stock     |

#### 5 Safety

OTDR output is invisible. Do not look into a connector or fiber end with the laser on. Switch the laser off before opening any connection.

#### 6 Preparation

6.1 Record asset number, serial number, model and laboratory temperature.

6.2 Switch on the OTDR and let it warm up for 20 minutes.

6.3 Clean and inspect all connectors.

6.4 Connect OTDR – launch lead – spool A – spool B – spool C, IN end of each spool toward the OTDR. Spools are labelled with their lengths: A 2,101 m, B 10,302 m, C 25,204 m (total 37,607 m).

#### 7 Distance check

7.1 Set range 80 km, pulse width 100 ns, averaging 60 s.

7.2 Select 1310 nm. Take a trace.

7.3 Place the marker at the start of the reflection at the end of spool C.

7.4 Adjust the IOR setting until the marker reads the total label length, 37,607 m. Record the IOR.

7.5 Take five traces. Record the marker distance at the end of spool A, spool B and spool C each time.

7.6 Repeat 7.5 at the other wavelengths fitted.

7.7 The unit passes if every average is within 6 m of the label length (2,101 m, 12,403 m, 37,607 m).

#### 8 Loss check

8.1 Insert VOA-2 between the launch lead and spool A. Set range 80 km, pulse width 1 µs, averaging 180 s.

8.2 Place marker 1 at 13,425 m and marker 2 at 36,912 m. This is the certified section of spool C.

8.3 Select least-squares (LSA) loss between markers.

8.4 With VOA-2 at 0 dB, 5 dB and 10 dB take three traces each. Record the LSA loss.

8.5 Average all nine readings. The unit passes if the average is within 0.05 dB/dB of the certificate loss for the nominal wavelength.

8.6 Repeat at the other wavelengths fitted.

#### 9 Completion

Put the OTDR back to the user's settings. Apply calibration label MCL-F-020, due in 12 months. File the data sheet.

#### 10 Revision history

| **Rev** | **Date**        | **By**     | **Change**                                                                                          |
|---------|-----------------|------------|-----------------------------------------------------------------------------------------------------|
| –       | 2 June 2014     | S. Hoffman | First issue.                                                                                        |
| A       | 20 October 2016 | S. Hoffman | FT-80 series added. 1625 nm added.                                                                  |
| B       | 11 March 2019   | S. Hoffman | New fiber standard set TFS-4. Step 7.4 reworded after readings at 1310 nm did not match new labels. |

| **Prepared**          | **Approved**           | **Document Control**   |
|-----------------------|------------------------|------------------------|
| S. Hoffman 6 Mar 2019 | V. Phillips 8 Mar 2019 | B. Gilbert 11 Mar 2019 |

## MCL-QP-014\_Rev5\_Preparation\_of\_Calibration\_Procedures.docx

[Open the file](inputs/MCL-QP-014_Rev5_Preparation_of_Calibration_Procedures.docx) · Word document, 41 KB

#### 1 Purpose

This procedure sets out how calibration procedures (MCL-CP series) are written, what they must contain and how they are validated before issue. It supports clauses 7.2, 7.6, 7.8 and 7.10 of ISO/IEC 17025:2017.

#### 2 Scope

Applies to every in-house calibration procedure used by the Metrology & Calibration Laboratory (MCL), Dallas, on company-owned electrical, pressure, dimensional and optical test equipment. It does not apply to calibrations placed with outside laboratories, which are handled under MCL-QP-009.

#### 3 Responsibilities

| **Role**           | **Responsibility**                                                                                                  |
|--------------------|---------------------------------------------------------------------------------------------------------------------|
| Author             | Prepares the procedure, the calibration record and the validation memorandum. Does not approve his or her own work. |
| Quality Manager    | Reviews for conformity to this document; decides action on previously issued results.                               |
| Laboratory Manager | Approves technical content; agrees any release of a Conditional item.                                               |
| Document Control   | Assigns the effective date, publishes the approved revision and withdraws the old one.                              |
| Equipment owner    | Agrees limitations, states which functions and ranges are used in service.                                          |

#### 4 Format

4.1 Numbering. A revised procedure keeps its number and takes the next revision letter. Effective date reads "Pending" until Document Control sets it. The number, revision and page number appear on every page.

4.2 Section order: 1 Purpose; 2 Scope and limitations; 3 References; 4 Definitions; 5 Equipment and standards; 6 Safety and handling; 7 Environmental conditions and preparation; 8 Calibration procedure; 9 Calculations; 10 Measurement uncertainty; 11 Acceptance limits; 12 Reporting and labelling; 13 Records; 14 Revision history. Appendices as needed.

4.3 Steps are numbered, in the order they are performed, one action to a step, and written for a technician who has the general training for the discipline but has not performed this calibration before. Settings are given as values. "As required", "appropriate" and similar words are not used for settings.

4.4 Each step that produces a reading names the field of the calibration record where the reading is entered.

4.5 Acceptance limits are stated in the unit the technician reads or the record calculates, for each model and test point. A formula alone is not sufficient.

4.6 The revision history summarises what changed and why, in enough detail that a technician trained on the earlier revision knows what to do differently.

#### 5 Technical content

##### 5.1 Reference values and traceability

Reference values are traceable to the SI through a current certificate or report from an accredited laboratory. A reference value is used under the conditions for which it was certified or is corrected to the conditions of use, and the correction and its uncertainty are documented.

##### 5.2 Environment

Laboratory ambient is 23 °C ± 2 °C and 20 % to 70 % RH during calibration. Standards and items are at thermal equilibrium before readings are taken. Conditions are recorded with the results.

##### 5.3 Measurement uncertainty

a\) The procedure contains an uncertainty budget for each measured quantity, with each contribution, its source, distribution, divisor, sensitivity coefficient and standard uncertainty.

b\) Expanded uncertainty U is stated at k = 2 (approximately 95 %).

c\) U is that of the whole measurement as performed. It includes the reference standard, corrections, environment, the repeatability of the item and the resolution of the item at the settings used. For items that sample, the sampling interval is treated as the resolution (full width, rectangular).

d\) Budgets are worked at enough points to cover the range of the procedure, including the lowest and the highest.

##### 5.4 Test uncertainty ratio and acceptance limits

TUR = T / U, where ± T is the tolerance (the published specification of the item unless the owner has agreed another) and ± U is the expanded uncertainty of 5.3.

| **TUR**              | **Acceptance limit A** | **Action**                                                  |
|----------------------|------------------------|-------------------------------------------------------------|
| 4.0 or more          | A = T                  | Simple acceptance                                           |
| 1.5 to less than 4.0 | A = T − U              | Guard-banded acceptance. State T, U and A in the procedure. |
| Less than 1.5        | None                   | The point is not calibrated. See 5.6.                       |

##### 5.5 Decisions

a\) Each test point is judged on its own. Readings repeated at one test point are averaged; readings at different test points are not.

b\) Results are: PASS (error within A); CONDITIONAL (error outside A but within T); FAIL (error outside T); or NOT EVALUATED (no valid result, with the reason).

c\) An item takes the least favourable result of its test points. A CONDITIONAL item is released only with the written agreement of the Laboratory Manager and the owner, who are told the value and the point concerned.

d\) As-found data are always kept. If the item is adjusted, as-left data are taken at every test point.

##### 5.6 Limited calibration

Functions, ports or ranges that the laboratory cannot calibrate with the standards it holds are named in Scope and limitations and on the certificate, and the item carries a LIMITED CALIBRATION label (MCL-F-022) naming them. A procedure does not state or imply coverage the laboratory cannot support. Units needing the excluded function are sent out under MCL-QP-009.

##### 5.7 Validation

a\) Before issue the procedure is exercised with real readings on at least two items, at least one of each manufacturer covered, and the calculations of the calibration record are verified with those readings.

b\) The author reports validation in a memorandum to the Quality Manager of no more than two pages: results for each item, changes to the method and the reason for each, limitations, and matters needing a decision.

c\) Where a revision changes the method in a way that could change a result, the memorandum states whether results issued under earlier revisions could have been wrong, which items are concerned and what the author recommends (ISO/IEC 17025:2017, 7.10).

#### 6 Calibration record

6.1 The calibration record is an Excel workbook. Raw readings are entered as read from the instrument. Corrections, errors, uncertainties and decisions are calculated in the workbook by formula, so that a reviewer can follow any result back to the readings and to the certificate values.

6.2 Input cells are distinguished from calculated cells. Certificate values are held in one place and are not typed into formulas.

6.3 Intermediate results are not rounded. Reported errors and uncertainties are rounded to the same decimal place, U to two significant figures.

#### 7 Approval and records

The author leaves the approval block blank. Signed originals, the calibration record and the validation memorandum are kept by Document Control for the life of the procedure plus seven years.

#### Appendix A Worked example of an uncertainty budget

Digital pressure gauge, 0 to 300 psi, at 150 psi. T = ± 0.75 psi.

| **Contribution**  | **Source**               | **Value** | **Distribution** | **Divisor** | **Sens.** | **u (psi)** |
|-------------------|--------------------------|-----------|------------------|-------------|-----------|-------------|
| Deadweight tester | Certificate, k = 2       | 0.045 psi | Normal           | 2           | 1         | 0.0225      |
| Head correction   | ± 0.5 in water           | 0.018 psi | Rectangular      | √3          | 1         | 0.0104      |
| Gauge resolution  | 0.1 psi full width       | 0.1 psi   | Rectangular      | √12         | 1         | 0.0289      |
| Repeatability     | Std. dev. of mean, n = 5 | 0.021 psi | Normal           | 1           | 1         | 0.0210      |
| Combined          |                          |           |                  |             |           | 0.0435      |
| Expanded, k = 2   |                          |           |                  |             |           | 0.087       |

TUR = 0.75 / 0.087 = 8.6. Acceptance limit A = T = 0.75 psi.

#### Appendix B Associated forms

| **Form**  | **Title**                                            |
|-----------|------------------------------------------------------|
| MCL-F-020 | Calibration label                                    |
| MCL-F-022 | Limited calibration label                            |
| MCL-F-024 | Do not use / out of tolerance tag                    |
| MCL-F-031 | Notice of out-of-tolerance result to equipment owner |

#### Revision history

| **Rev** | **Date**         | **Change**                                                          |
|---------|------------------|---------------------------------------------------------------------|
| 3       | 14 May 2021      | General update to ISO/IEC 17025:2017.                               |
| 4       | 9 September 2023 | TUR rule added in place of 10:1 accuracy ratio.                     |
| 5       | 2 February 2026  | Guard banding, limited calibration and validation memorandum added. |

## Norvane\_NX-500\_Technical\_Reference\_extract.pdf

[Open the file](inputs/Norvane_NX-500_Technical_Reference_extract.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Norvane Instruments   77-0510-04   © 2023
Page 1
NX-500 Series Optical Time Domain Reflectometer
Technical Reference, document 77-0510-04, extract: sections 2, 5, 6 and 9
2 Specifications
At 23 °C ± 2 °C after a 20 minute warm-up, unless stated. Specifications are warranted.
Item
NX-520
NX-540
NX-565
Wavelengths (nm)
1310 / 1550
1310 / 1550 / 1625
1310 / 1550, and 1650 on separate
live-fiber port
Laser center wavelength tolerance
± 20 nm
± 20 nm
± 20 nm; 1650 ± 5 nm
Dynamic range, 20 µs, SNR = 1 (dB)
39 / 38
39 / 38 / 37
39 / 38 / 35
Peak pulse power at port, maximum
+24 dBm
+24 dBm
+24 dBm; 1650 +18 dBm
Event dead zone, 10 ns
0.9 m
0.9 m
1.0 m
Attenuation dead zone, 10 ns
4 m
4 m
5 m
Laser class (IEC 60825-1)
1M
1M
1M
Port connector
SC/APC
SC/APC
SC/APC, both ports
Accuracy
Specification, all models
Distance
± (0.75 m + 0.005 % of distance + sampling interval). Excludes uncertainty of the group
index.
Attenuation linearity
± 0.03 dB/dB
Reflectance
± 2 dB
5 Distance measurement
The instrument measures the round-trip time t from pulse launch at the port connector to the returned signal and
displays
distance = c · t / (2 · IOR), c = 299 792 458 m/s.
IOR is the group index entered for the active wavelength, 1.30000 to 1.80000 in steps of 0.00001. Factory values are
1.46770 at 1310 nm, 1.46820 at 1550 nm and 1.46870 at 1625 nm. The last values entered are kept for each user
profile. The time base is a crystal oscillator. Zero distance is the end face of the port connector.
Event location is the start of the rising edge of a reflection, interpolated between samples. Markers and events read to
0.01 m. Samples are spaced as follows.
Distance range
Sampling interval
5 km
0.04 m
20 km
0.16 m
40 km
0.32 m
80 km
0.64 m
160 km
1.28 m
260 km
2.56 m
Select the first range longer than the fiber under test. If the fiber is more than 90 % of the range, ghosts from the far
end may appear; use the next range.

--- page 2 of 2 ---
Norvane Instruments   77-0510-04   © 2023
Page 2
6 Loss measurement
The vertical scale is one-way loss: five times the logarithm of the returned power. Linearity is the difference between
indicated and actual loss divided by actual loss, for any section of 1 dB or more, with the trace at least 6 dB above the
noise at the far marker.
LSA (least-squares) loss fits a straight line between markers A and B. Both markers must lie on uniform backscatter,
clear of the recovery that follows a reflection. Two-point loss reads the trace height at each marker.
Pulse width
Length on fiber
Dynamic range relative to 20 µs
10 ns
1 m
− 16.5 dB
100 ns
10 m
− 11.5 dB
1 µs
102 m
− 6.5 dB
10 µs
1.02 km
− 1.5 dB
20 µs
2.04 km
0 dB
9 Maintenance and service
Clean the port with a dry click-type cleaner before every connection. The port is an angled physical-contact ferrule in a
replaceable adapter. Damage to the port ferrule is not covered by warranty.
There are no user adjustments of the time base or of detector linearity. Both are set at the factory service center,
Plymouth, Minnesota. Standard service turnaround is 15 working days.
User profiles hold IOR, backscatter coefficient, event thresholds, range and pulse width. Save the active profile to
internal memory before changing settings, and reload it to return the instrument to its earlier state. Stored traces are
not affected.
```

## OTDR\_Pilot\_Run\_June\_2026.xlsx

[Open the file](inputs/OTDR_Pilot_Run_June_2026.xlsx) · Excel workbook, 14 KB

**Sheet: Summary**

| OTDR pilot run, June 2026. Data sheet to MCL-CP-231 Rev B |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Technician: N. Hicks |   |   |   |   |   |   |   |   |   |   |
| Asset | Model | Date | Distance 1310 | Distance 1550 | Distance 1625 | Loss 1310 | Loss 1550 | Loss 1625 | Result to Rev B | Notes |
| TE-4417 | NX-540 | 2026-06-09 | Pass | Fail | Fail | Pass | Pass | Pass | Fail | IOR set at 1310 nm and left there for the other wavelengths. Long at 1550 and 1625. Tagged out of tolerance, MCL-F-024. |
| TE-4431 | NX-540 | 2026-06-10 | Pass | Pass | Pass | Pass | Pass | Pass | Pass | Older Rev B data sheets show the IOR set again at each wavelength (7.4), so done that way from this unit on. Reads correctly at all three. |
| TE-4502 | NX-520 | 2026-06-11 | Pass | Pass | n/a | Pass | Pass | n/a | Pass | IOR set at each wavelength. |
| TE-4389 | FT-80 | 2026-06-15 | Pass | Pass | n/a | Pass | Pass | n/a | Pass | IOR set at each wavelength. Air conditioning was back on when I came in. Room 24.0 °C. |

**Sheet: TE-4417**

| TE-4417   NX-540   S/N N54-20871 |   |   |   |   |   |
|---|---|---|---|---|---|
| Date |   | 2026-06-09 |   |   |   |
| Start / finish |   | 09:10 / 12:25 |   |   |   |
| Room temperature at start (°C) |   | 22.9 |   |   |   |
| Launch lead |   | LJ-07 |   |   |   |
| Warm-up |   | 20 min |   |   |   |
| Distance settings |   | Range 80 km, pulse 100 ns, average 60 s |   |   |   |
| Loss settings |   | Range 80 km, pulse 1 µs, average 180 s, LSA, markers 13,425 m and 36,912 m |   |   |   |
| Connectors |   | Cleaned and inspected, all pass |   |   |   |
| Distance, marker at start of reflection (m) |   |   |   |   |   |
| Wavelength setting (nm) | IOR set | Trace | End of spool A | End of spool B | End of spool C |
| 1310 | 1.4679 | 1 | 2104.12 | 12404.1 | 37607 |
| 1310 | 1.4679 | 2 | 2104.21 | 12404.2 | 37607.2 |
| 1310 | 1.4679 | 3 | 2104.07 | 12404.3 | 37607.1 |
| 1310 | 1.4679 | 4 | 2104.14 | 12404.2 | 37607.2 |
| 1310 | 1.4679 | 5 | 2104.19 | 12404.4 | 37607.1 |
| 1550 | 1.4679 | 1 | 2105.2 | 12409.8 | 37624.1 |
| 1550 | 1.4679 | 2 | 2105.14 | 12409.8 | 37624 |
| 1550 | 1.4679 | 3 | 2105.02 | 12409.8 | 37624.2 |
| 1550 | 1.4679 | 4 | 2104.93 | 12409.9 | 37624.3 |
| 1550 | 1.4679 | 5 | 2105.15 | 12409.6 | 37624 |
| 1625 | 1.4679 | 1 | 2105.37 | 12412.6 | 37632.4 |
| 1625 | 1.4679 | 2 | 2105.51 | 12412.4 | 37632.5 |
| 1625 | 1.4679 | 3 | 2105.68 | 12412.6 | 37632.6 |
| 1625 | 1.4679 | 4 | 2105.66 | 12412.5 | 37632.6 |
| 1625 | 1.4679 | 5 | 2105.51 | 12412.5 | 37632.6 |
| Loss between markers, spool C (dB), LSA |   |   |   |   |   |
| Wavelength setting (nm) | VOA-2 setting (dB) | Trace 1 | Trace 2 | Trace 3 |   |
| 1310 | 0 | 8.087 | 8.094 | 8.103 |   |
| 1310 | 5 | 8.097 | 8.094 | 8.1 |   |
| 1310 | 10 | 8.091 | 8.084 | 8.083 |   |
| 1550 | 0 | 4.411 | 4.433 | 4.412 |   |
| 1550 | 5 | 4.429 | 4.428 | 4.426 |   |
| 1550 | 10 | 4.427 | 4.424 | 4.419 |   |
| 1625 | 0 | 4.688 | 4.663 | 4.665 |   |
| 1625 | 5 | 4.677 | 4.677 | 4.685 |   |
| 1625 | 10 | 4.666 | 4.671 | 4.661 |   |

**Sheet: TE-4431**

| TE-4431   NX-540   S/N N54-20902 |   |   |   |   |   |
|---|---|---|---|---|---|
| Date |   | 2026-06-10 |   |   |   |
| Start / finish |   | 08:45 / 12:00 |   |   |   |
| Room temperature at start (°C) |   | 22.7 |   |   |   |
| Launch lead |   | LJ-07 |   |   |   |
| Warm-up |   | 20 min |   |   |   |
| Distance settings |   | Range 80 km, pulse 100 ns, average 60 s |   |   |   |
| Loss settings |   | Range 80 km, pulse 1 µs, average 180 s, LSA, markers 13,425 m and 36,912 m |   |   |   |
| Connectors |   | Cleaned and inspected, all pass |   |   |   |
| Distance, marker at start of reflection (m) |   |   |   |   |   |
| Wavelength setting (nm) | IOR set | Trace | End of spool A | End of spool B | End of spool C |
| 1310 | 1.4681 | 1 | 2104.08 | 12404.4 | 37607.1 |
| 1310 | 1.4681 | 2 | 2104.11 | 12404.4 | 37607.3 |
| 1310 | 1.4681 | 3 | 2104.22 | 12404.4 | 37607.2 |
| 1310 | 1.4681 | 4 | 2104.06 | 12404.4 | 37607.1 |
| 1310 | 1.4681 | 5 | 2104.02 | 12404.1 | 37607.2 |
| 1550 | 1.4687 | 1 | 2104.07 | 12404 | 37607.1 |
| 1550 | 1.4687 | 2 | 2104.13 | 12403.9 | 37606.9 |
| 1550 | 1.4687 | 3 | 2104.16 | 12403.9 | 37606.7 |
| 1550 | 1.4687 | 4 | 2104.1 | 12403.9 | 37607 |
| 1550 | 1.4687 | 5 | 2103.93 | 12404.2 | 37607.1 |
| 1625 | 1.4691 | 1 | 2104.17 | 12404.1 | 37607.2 |
| 1625 | 1.4691 | 2 | 2103.91 | 12404 | 37607.1 |
| 1625 | 1.4691 | 3 | 2104.16 | 12404.1 | 37606.9 |
| 1625 | 1.4691 | 4 | 2103.97 | 12404 | 37606.8 |
| 1625 | 1.4691 | 5 | 2104.02 | 12404.1 | 37606.9 |
| Loss between markers, spool C (dB), LSA |   |   |   |   |   |
| Wavelength setting (nm) | VOA-2 setting (dB) | Trace 1 | Trace 2 | Trace 3 |   |
| 1310 | 0 | 7.694 | 7.675 | 7.678 |   |
| 1310 | 5 | 7.698 | 7.689 | 7.687 |   |
| 1310 | 10 | 7.681 | 7.679 | 7.678 |   |
| 1550 | 0 | 4.466 | 4.47 | 4.464 |   |
| 1550 | 5 | 4.457 | 4.458 | 4.466 |   |
| 1550 | 10 | 4.462 | 4.448 | 4.451 |   |
| 1625 | 0 | 4.582 | 4.591 | 4.581 |   |
| 1625 | 5 | 4.614 | 4.594 | 4.6 |   |
| 1625 | 10 | 4.588 | 4.589 | 4.591 |   |

**Sheet: TE-4502**

| TE-4502   NX-520   S/N N52-11460 |   |   |   |   |   |
|---|---|---|---|---|---|
| Date |   | 2026-06-11 |   |   |   |
| Start / finish |   | 13:05 / 15:20 |   |   |   |
| Room temperature at start (°C) |   | 23.2 |   |   |   |
| Launch lead |   | LJ-07 |   |   |   |
| Warm-up |   | 20 min |   |   |   |
| Distance settings |   | Range 80 km, pulse 100 ns, average 60 s |   |   |   |
| Loss settings |   | Range 80 km, pulse 1 µs, average 180 s, LSA, markers 13,425 m and 36,912 m |   |   |   |
| Connectors |   | Cleaned and inspected, all pass |   |   |   |
| Distance, marker at start of reflection (m) |   |   |   |   |   |
| Wavelength setting (nm) | IOR set | Trace | End of spool A | End of spool B | End of spool C |
| 1310 | 1.4679 | 1 | 2103.96 | 12404.1 | 37606.9 |
| 1310 | 1.4679 | 2 | 2103.8 | 12403.9 | 37606.8 |
| 1310 | 1.4679 | 3 | 2103.71 | 12403.9 | 37607 |
| 1310 | 1.4679 | 4 | 2104.06 | 12404 | 37606.8 |
| 1310 | 1.4679 | 5 | 2103.97 | 12403.6 | 37606.7 |
| 1550 | 1.4685 | 1 | 2103.94 | 12403.8 | 37607.1 |
| 1550 | 1.4685 | 2 | 2103.63 | 12403.6 | 37606.9 |
| 1550 | 1.4685 | 3 | 2103.7 | 12403.9 | 37607.1 |
| 1550 | 1.4685 | 4 | 2103.87 | 12404 | 37607.2 |
| 1550 | 1.4685 | 5 | 2103.65 | 12403.6 | 37607.1 |
| Loss between markers, spool C (dB), LSA |   |   |   |   |   |
| Wavelength setting (nm) | VOA-2 setting (dB) | Trace 1 | Trace 2 | Trace 3 |   |
| 1310 | 0 | 7.649 | 7.645 | 7.645 |   |
| 1310 | 5 | 7.632 | 7.63 | 7.618 |   |
| 1310 | 10 | 7.488 | 7.5 | 7.499 |   |
| 1550 | 0 | 4.504 | 4.498 | 4.496 |   |
| 1550 | 5 | 4.478 | 4.48 | 4.475 |   |
| 1550 | 10 | 4.265 | 4.264 | 4.267 |   |

**Sheet: TE-4389**

| TE-4389   FT-80   S/N 80S-0731 |   |   |   |   |   |
|---|---|---|---|---|---|
| Date |   | 2026-06-15 |   |   |   |
| Start / finish |   | 13:10 / 15:30 |   |   |   |
| Room temperature at start (°C) |   | 24 |   |   |   |
| Launch lead |   | LJ-03 |   |   |   |
| Warm-up |   | 20 min |   |   |   |
| Distance settings |   | Range 80 km, pulse 100 ns, average 60 s |   |   |   |
| Loss settings |   | Range 80 km, pulse 1 µs, average 180 s, LSA, markers 13,425 m and 36,912 m |   |   |   |
| Connectors |   | Cleaned and inspected, all pass |   |   |   |
| Distance, marker at start of reflection (m) |   |   |   |   |   |
| Wavelength setting (nm) | IOR set | Trace | End of spool A | End of spool B | End of spool C |
| 1310 | 1.4682 | 1 | 2106.07 | 12405.6 | 37607 |
| 1310 | 1.4682 | 2 | 2106.38 | 12405.6 | 37606.9 |
| 1310 | 1.4682 | 3 | 2106.3 | 12405.9 | 37606.8 |
| 1310 | 1.4682 | 4 | 2106.12 | 12405.6 | 37606.8 |
| 1310 | 1.4682 | 5 | 2106.14 | 12405.6 | 37607.2 |
| 1550 | 1.4688 | 1 | 2106.15 | 12405.5 | 37607 |
| 1550 | 1.4688 | 2 | 2106.04 | 12405.3 | 37607 |
| 1550 | 1.4688 | 3 | 2106.26 | 12405.5 | 37607 |
| 1550 | 1.4688 | 4 | 2105.96 | 12405.6 | 37607 |
| 1550 | 1.4688 | 5 | 2106.34 | 12405.5 | 37606.8 |
| Loss between markers, spool C (dB), LSA |   |   |   |   |   |
| Wavelength setting (nm) | VOA-2 setting (dB) | Trace 1 | Trace 2 | Trace 3 |   |
| 1310 | 0 | 7.928 | 7.945 | 7.931 |   |
| 1310 | 5 | 7.934 | 7.933 | 7.926 |   |
| 1310 | 10 | 7.919 | 7.914 | 7.921 |   |
| 1550 | 0 | 4.446 | 4.446 | 4.442 |   |
| 1550 | 5 | 4.442 | 4.444 | 4.44 |   |
| 1550 | 10 | 4.436 | 4.434 | 4.436 |   |

**Sheet: OSA**

| Laser spectra, OSA-1. Taken 17 and 18 June 2026 at the request of V. Phillips. Not part of Rev B. |   |   |   |   |   |
|---|---|---|---|---|---|
| Asset | Wavelength setting (nm) | Centroid, sweep 1 (nm) | Centroid, sweep 2 (nm) | Centroid, sweep 3 (nm) | RMS width (nm) |
| TE-4417 | 1310 | 1298.5 | 1298.7 | 1298.5 | 2.9 |
| TE-4417 | 1550 | 1556.9 | 1556.8 | 1556.7 | 3.6 |
| TE-4417 | 1625 | 1617.3 | 1617.4 | 1617.2 | 4.4 |
| TE-4431 | 1310 | 1313 | 1312.9 | 1312.7 | 2.7 |
| TE-4431 | 1550 | 1546.2 | 1546.4 | 1546.3 | 3.6 |
| TE-4431 | 1625 | 1621.6 | 1621.7 | 1621.5 | 3.5 |
| TE-4502 | 1310 | 1318.6 | 1318.3 | 1318.4 | 2.2 |
| TE-4502 | 1550 | 1543.1 | 1542.9 | 1542.9 | 4.4 |
| TE-4389 | 1310 | 1306.2 | 1306.2 | 1306 | 3.2 |
| TE-4389 | 1550 | 1553.7 | 1553.8 | 1553.5 | 4.4 |
| Units warmed up 20 min. Peak hold, 0.1 nm resolution. Room 22.9 to 23.2 °C both days. |   |   |   |   |   |

## OTDR\_Register\_2026-07-01.xlsx

[Open the file](inputs/OTDR_Register_2026-07-01.xlsx) · Excel workbook, 9 KB

**Sheet: OTDR register**

| OTDR register, Telecommunications Field Operations |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extract from the test equipment database, 1 July 2026. Interval 12 months. |   |   |   |   |   |   |   |   |   |   |   |   |
| Asset | Maker | Model | Serial number | Ports / wavelengths (nm) | Port connector | Service center | Last calibration | Calibrated by / method | Result | Due | Status | Remarks |
| TE-4406 | Norvane | NX-540 | N54-16150 | SM 1310/1550/1625 | SC/APC | Dallas Central | 2025-10-13 | MCL, MCL-CP-231 Rev B | Pass | 2026-10-13 | In service |   |
| TE-4412 | Norvane | NX-540 | N54-10805 | SM 1310/1550/1625 | SC/APC | Dallas Central | 2026-02-20 | Norvane service | Pass | 2027-02-20 | In service |   |
| TE-4413 | Norvane | NX-540 | N54-21231 | SM 1310/1550/1625 | SC/APC | Dallas Central | 2026-01-08 | MCL, MCL-CP-231 Rev B | Pass | 2027-01-08 | In service |   |
| TE-4415 | Norvane | NX-540 | N54-19196 | SM 1310/1550/1625 | SC/APC | Killeen | 2025-08-28 | MCL, MCL-CP-231 Rev B | Pass | 2026-08-28 | In service |   |
| TE-4417 | Norvane | NX-540 | N54-20871 | SM 1310/1550/1625 | SC/APC | Mineral Wells | 2025-07-28 | MCL, MCL-CP-231 Rev B | Pass | 2026-07-28 | In laboratory | Held for pilot run, June 2026 |
| TE-4419 | Norvane | NX-540 | N54-16985 | SM 1310/1550/1625 | SC/APC | Killeen | 2026-02-10 | MCL, MCL-CP-231 Rev B | Pass | 2027-02-10 | Retired | Display failed. Disposed March 2026 |
| TE-4420 | Norvane | NX-540 | N54-18770 | SM 1310/1550/1625 | SC/APC | Dallas Central | 2026-02-04 | Norvane service | Pass | 2027-02-04 | Out for repair | At Norvane, battery door |
| TE-4424 | Norvane | NX-540 | N54-18927 | SM 1310/1550/1625 | SC/APC | Killeen | 2025-10-02 | MCL, MCL-CP-231 Rev B | Pass | 2026-10-02 | In service | Adapter replaced Nov 2025 |
| TE-4425 | Norvane | NX-540 | N54-16716 | SM 1310/1550/1625 | SC/APC | Corsicana | 2025-10-30 | Norvane service | Pass | 2026-10-30 | In service |   |
| TE-4426 | Norvane | NX-540 | N54-18419 | SM 1310/1550/1625 | SC/APC | Odessa | 2026-02-11 | Norvane service | Pass | 2027-02-11 | In service |   |
| TE-4430 | Norvane | NX-540 | N54-15764 | SM 1310/1550/1625 | SC/APC | Killeen | 2025-09-22 | Norvane service | Pass | 2026-09-22 | In service |   |
| TE-4431 | Norvane | NX-540 | N54-20902 | SM 1310/1550/1625 | SC/APC | Waxahachie | 2025-09-30 | MCL, MCL-CP-231 Rev B | Pass | 2026-09-30 | In laboratory | Held for pilot run, June 2026 |
| TE-4433 | Norvane | NX-540 | N54-18581 | SM 1310/1550/1625 | SC/APC | Corsicana | 2025-07-21 | MCL, MCL-CP-231 Rev B | Pass | 2026-07-21 | In service |   |
| TE-4436 | Norvane | NX-540 | N54-16330 | SM 1310/1550/1625 | SC/APC | Corsicana | 2025-09-01 | Norvane service | Pass | 2026-09-01 | In service |   |
| TE-4443 | Norvane | NX-540 | N54-17207 | SM 1310/1550/1625 | SC/APC | Wichita Falls | 2025-08-20 | MCL, MCL-CP-231 Rev B | Pass | 2026-08-20 | In service | Spare |
| TE-4446 | Norvane | NX-540 | N54-11523 | SM 1310/1550/1625 | SC/APC | Killeen | 2025-11-28 | Norvane service | Pass | 2026-11-28 | In service |   |
| TE-4449 | Norvane | NX-540 | N54-17216 | SM 1310/1550/1625 | SC/APC | Odessa | 2025-09-01 | MCL, MCL-CP-231 Rev B | Pass | 2026-09-01 | In service |   |
| TE-4451 | Norvane | NX-540 | N54-19736 | SM 1310/1550/1625 | SC/APC | Sherman | 2025-08-29 | Norvane service | Pass | 2026-08-29 | In service |   |
| TE-4454 | Norvane | NX-540 | N54-20113 | SM 1310/1550/1625 | SC/APC | Odessa | 2025-10-31 | Norvane service | Pass | 2026-10-31 | In service |   |
| TE-4455 | Norvane | NX-540 | N54-15613 | SM 1310/1550/1625 | SC/APC | Dallas Central | 2025-08-25 | MCL, MCL-CP-231 Rev B | Pass | 2026-08-25 | In service |   |
| TE-4456 | Norvane | NX-540 | N54-19796 | SM 1310/1550/1625 | SC/APC | Wichita Falls | 2026-04-20 | Norvane service | Pass | 2027-04-20 | In service | Vehicle 3317 |
| TE-4459 | Norvane | NX-540 | N54-19314 | SM 1310/1550/1625 | SC/APC | Odessa | 2026-01-15 | Norvane service | Pass | 2027-01-15 | In service |   |
| TE-4493 | Norvane | NX-520 | N52-17876 | SM 1310/1550 | SC/APC | Corsicana | 2025-09-30 | MCL, MCL-CP-231 Rev B | Pass | 2026-09-30 | In service |   |
| TE-4494 | Norvane | NX-520 | N52-10974 | SM 1310/1550 | SC/APC | Waxahachie | 2025-09-15 | Norvane service | Pass | 2026-09-15 | In service |   |
| TE-4495 | Norvane | NX-520 | N52-12684 | SM 1310/1550 | SC/APC | Mineral Wells | 2026-02-13 | Norvane service | Pass | 2027-02-13 | In service |   |
| TE-4501 | Norvane | NX-520 | N52-13798 | SM 1310/1550 | SC/APC | Odessa | 2025-09-04 | MCL, MCL-CP-231 Rev B | Pass | 2026-09-04 | In service |   |
| TE-4502 | Norvane | NX-520 | N52-11460 | SM 1310/1550 | SC/APC | Terrell | 2025-07-24 | MCL, MCL-CP-231 Rev B | Pass | 2026-07-24 | In laboratory | Held for pilot run, June 2026 |
| TE-4504 | Norvane | NX-520 | N52-11964 | SM 1310/1550 | SC/APC | Killeen | 2025-08-04 | MCL, MCL-CP-231 Rev B | Pass | 2026-08-04 | Retired | Dropped from structure 88/4, February 2026 |
| TE-4506 | Norvane | NX-520 | N52-13356 | SM 1310/1550 | SC/APC | Terrell | 2026-02-24 | MCL, MCL-CP-231 Rev B | Pass | 2027-02-24 | In service |   |
| TE-4509 | Norvane | NX-520 | N52-20005 | SM 1310/1550 | SC/APC | Corsicana | 2026-03-06 | Norvane service | Pass | 2027-03-06 | In service |   |
| TE-4512 | Norvane | NX-520 | N52-17332 | SM 1310/1550 | SC/APC | Waxahachie | 2025-10-27 | Norvane service | Pass | 2026-10-27 | In service |   |
| TE-4515 | Norvane | NX-520 | N52-11574 | SM 1310/1550 | SC/APC | Terrell | 2026-01-19 | Norvane service | Pass | 2027-01-19 | In service |   |
| TE-4516 | Norvane | NX-520 | N52-14897 | SM 1310/1550 | SC/APC | Killeen | 2026-04-20 | Norvane service | Pass | 2027-04-20 | In service |   |
| TE-4521 | Norvane | NX-520 | N52-18315 | SM 1310/1550 | SC/APC | Tyler | 2025-12-03 | MCL, MCL-CP-231 Rev B | Pass | 2026-12-03 | In service |   |
| TE-4524 | Norvane | NX-520 | N52-16172 | SM 1310/1550 | SC/APC | Killeen | 2026-02-02 | MCL, MCL-CP-231 Rev B | Pass | 2027-02-02 | In service |   |
| TE-4601 | Norvane | NX-565 | N56-11985 | SM 1310/1550; SM live port 1650 | SC/APC | Odessa | 2025-09-15 | MCL, MCL-CP-231 Rev B | Pass | 2026-09-15 | In service |   |
| TE-4604 | Norvane | NX-565 | N56-15041 | SM 1310/1550; SM live port 1650 | SC/APC | Wichita Falls | 2025-10-27 | Norvane service | Pass | 2026-10-27 | In service |   |
| TE-4606 | Norvane | NX-565 | N56-20371 | SM 1310/1550; SM live port 1650 | SC/APC | Terrell | 2026-04-16 | Norvane service | Pass | 2027-04-16 | In service |   |
| TE-4609 | Norvane | NX-565 | N56-10764 | SM 1310/1550; SM live port 1650 | SC/APC | Killeen | 2026-04-06 | Norvane service | Pass | 2027-04-06 | In service |   |
| TE-4382 | Haldane | FT-80 | 80S-0479 | SM 1310/1550 | FC/UPC | Sherman | 2025-10-13 | MCL, MCL-CP-231 Rev B | Pass | 2026-10-13 | In service |   |
| TE-4383 | Haldane | FT-80 | 80S-0442 | SM 1310/1550 | FC/UPC | Terrell | 2026-03-27 | Haldane service | Pass | 2027-03-27 | In service |   |
| TE-4386 | Haldane | FT-80 | 80S-0794 | SM 1310/1550 | FC/UPC | Terrell | 2025-07-16 | MCL, MCL-CP-231 Rev B | Pass | 2026-07-16 | In service |   |
| TE-4389 | Haldane | FT-80 | 80S-0731 | SM 1310/1550 | FC/UPC | Odessa | 2025-08-15 | MCL, MCL-CP-231 Rev B | Pass | 2026-08-15 | In laboratory | Held for pilot run, June 2026 |
| TE-4395 | Haldane | FT-80 | 80S-0411 | SM 1310/1550 | FC/UPC | Odessa | 2025-09-23 | MCL, MCL-CP-231 Rev B | Pass | 2026-09-23 | In service |   |
| TE-4397 | Haldane | FT-80 | 80S-0448 | SM 1310/1550 | FC/UPC | Waxahachie | 2025-10-15 | MCL, MCL-CP-231 Rev B | Pass | 2026-10-15 | In service |   |
| TE-4398 | Haldane | FT-80 | 80S-0861 | SM 1310/1550 | FC/UPC | Waxahachie | 2025-09-01 | MCL, MCL-CP-231 Rev B | Pass | 2026-09-01 | In service |   |
| TE-4399 | Haldane | FT-80 | 80S-0425 | SM 1310/1550 | FC/UPC | Killeen | 2026-02-09 | MCL, MCL-CP-231 Rev B | Pass | 2027-02-09 | In service |   |
| TE-4361 | Haldane | FT-80Q | 80Q-0436 | SM 1310/1550; MM 850/1300 | FC/UPC; MM FC/PC | Tyler | 2026-01-22 | MCL, MCL-CP-231 Rev B | Pass | 2027-01-22 | In service | MM port used for relay and SCADA jumpers at substations |
| TE-4362 | Haldane | FT-80Q | 80Q-0568 | SM 1310/1550; MM 850/1300 | FC/UPC; MM FC/PC | Terrell | 2025-10-21 | Haldane service | Pass | 2026-10-21 | In service |   |
| TE-4365 | Haldane | FT-80Q | 80Q-0588 | SM 1310/1550; MM 850/1300 | FC/UPC; MM FC/PC | Sherman | 2026-02-12 | Haldane service | Pass | 2027-02-12 | In service | MM port used at control center |
| TE-4366 | Haldane | FT-80Q | 80Q-0481 | SM 1310/1550; MM 850/1300 | FC/UPC; MM FC/PC | Waxahachie | 2025-10-28 | MCL, MCL-CP-231 Rev B | Pass | 2026-10-28 | In service | MM port not used |
| TE-4367 | Haldane | FT-80Q | 80Q-0915 | SM 1310/1550; MM 850/1300 | FC/UPC; MM FC/PC | Waxahachie | 2026-05-04 | Haldane service | Pass | 2027-05-04 | In service |   |

## Optical\_Bench\_Equipment\_List.xlsx

[Open the file](inputs/Optical_Bench_Equipment_List.xlsx) · Excel workbook, 7 KB

**Sheet: Optical bench**

| Optical bench, equipment and standards held |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Metrology &amp; Calibration Laboratory, Room 114. As of 1 July 2026. |   |   |   |   |   |   |   |   |
| Asset | Description | Maker / model | Data | Connectors | Certificate | Calibrated | Due | Location |
| TFS-4 | Fiber standard set, spools A, B, C, single-mode G.652.D | Wrenhaven WH-28, cabinet by MCL | See certificate and reel reports. Insulated cabinet, 41 kg | FC/UPC | FRL-25-10448 | 2025-10-14 | 2027-10-31 | Bench 2 |
| OSA-1 | Optical spectrum analyzer | Kestrel Optics 7370 | 600 to 1700 nm. Wavelength uncertainty ± 0.10 nm (k = 2). Maximum safe input +10 dBm, peak or CW. Resolution 0.05 to 2 nm. Sweep modes: normal, peak hold, external trigger | FC/UPC | KO-61180 | 2026-02-19 | 2027-02-28 | Bench 1 |
| VOA-2 | Variable optical attenuator | Arbor Photonics VA-60 | 0 to 60 dB, 1260 to 1650 nm, single-mode. Insertion loss 1.4 dB at 0 dB. Setting uncertainty ± 0.10 dB (k = 2). Maximum input +27 dBm | FC/UPC | AP-22-9071 | 2025-11-06 | 2026-11-30 | Bench 2 |
| FA-10 | Fixed attenuator, 10 dB | Arbor Photonics | 10.0 dB ± 0.5 dB, single-mode, 1260 to 1650 nm. Maximum input +27 dBm | FC/UPC | Indication only |   |   | Drawer 3 |
| FA-20 | Fixed attenuator, 20 dB | Arbor Photonics | 20.0 dB ± 0.8 dB, single-mode, 1260 to 1650 nm. Maximum input +27 dBm | FC/UPC | Indication only |   |   | Drawer 3 |
| LJ-03 | Launch lead, single-mode | MCL made | 5.00 m. Group delay 24.5 ns ± 0.1 ns (k = 2) at 1310 nm | FC/UPC to FC/UPC | MCL-26-0117 | 2026-01-22 | 2028-01-31 | Drawer 2 |
| LJ-07 | Launch lead, single-mode | MCL made | 3.02 m. Group delay 14.8 ns ± 0.1 ns (k = 2) at 1310 nm | SC/APC to FC/UPC | MCL-26-0118 | 2026-01-22 | 2028-01-31 | Drawer 2 |
| LJ-09 | Launch lead, single-mode | MCL made | 3.05 m. Group delay 14.9 ns ± 0.1 ns (k = 2) at 1310 nm | SC/UPC to FC/UPC | MCL-26-0119 | 2026-01-22 | 2028-01-31 | Drawer 2 |
| PM-4 | Optical power meter | Kestrel Optics 2110 | 850, 1310, 1550, 1625 nm. −70 to +10 dBm. ± 3.5 % (k = 2) | FC, SC adapters | KO-60944 | 2025-12-03 | 2026-12-31 | Bench 1 |
| LS-2 | Laser source, stabilized | Kestrel Optics 2230 | 1310 / 1550 nm, −3 dBm CW | FC/UPC | KO-60945 | 2025-12-03 | 2026-12-31 | Bench 1 |
| FS-1 | Video fiber inspection probe, 400x | Ellery Vision FP4 | Tips: FC/UPC, SC/UPC, SC/APC, 2.5 mm bulkhead. IEC 61300-3-35 pass/fail software |   | Not required |   |   | Bench 2 |
| TH-11 | Temperature and humidity logger, two channel | Corliss 480 | Channel 1 room air, channel 2 probe in TFS-4 cabinet between spools B and C. ± 0.2 °C, ± 3 % RH (k = 2) |   | CT-118820 | 2026-03-09 | 2027-03-31 | Bench 2 |
| Stock | Click cleaners 2.5 mm, lint-free wipes, isopropyl alcohol 99 % |   |   |   | Not required |   |   | Drawer 1 |

## TFS-4\_Certificate\_FRL-25-10448.pdf

[Open the file](inputs/TFS-4_Certificate_FRL-25-10448.pdf) · PDF, 43 KB

```
--- page 1 of 2 ---
Certificate FRL-25-10448   Asset TFS-4
Page 1
Front Range Lightwave Standards, Inc.
2140 Dry Creek Parkway, Longmont, Colorado
ISO/IEC 17025 accredited calibration laboratory, accreditation CL-1187
CERTIFICATE OF CALIBRATION
Certificate number
FRL-25-10448
Customer
Trinity Blackland Electric Delivery
Company, LLC
Item
Fiber standard set, three spools in
insulated cabinet
Customer asset
TFS-4
Date received
29 September 2025
Date calibrated
9 to 13 October 2025
Date of issue
14 October 2025
Customer recall
date
31 October 2027
Purchase order
45-118203
As received
In good order. No adjustment possible.
1 Group delay
One-way group delay from the end face of the IN connector to the end face of the OUT connector of each spool.
Modulation phase-shift method, resolved at three modulation frequencies. Referenced to a GPS-disciplined rubidium
standard.
Spool
Serial number
Wavelength
(nm)
Spool temperature
(°C)
One-way group delay
(ns)
U, k = 2 (ns)
A
WH-318842-A
1310.0
23.0
10,286.9
0.10
B
WH-318857-C
1310.0
23.0
50,433.4
0.26
C
WH-319006-B
1310.0
23.0
123,402.6
0.60
2 Section loss, spool C
Loss of the section of spool C lying between one-way delays of 5.000 µs and 120.000 µs from the IN connector, light
travelling IN to OUT and OUT to IN, mean of both directions. Difference between directions did not exceed 0.008 dB.
Wavelength (nm)
Spool temperature (°C)
Section loss (dB)
U, k = 2 (dB)
1310.0
23.0
7.786
0.045
1550.0
23.0
4.418
0.045
1625.0
23.0
4.652
0.050

--- page 2 of 2 ---
Certificate FRL-25-10448   Asset TFS-4
Page 2
3 Conditions
The spools were held in the cabinet at 23.0 °C ± 0.2 °C for 72 hours before measurement. Results apply at the
wavelengths shown and with the cabinet at 23.0 °C ± 1.0 °C. Ambient humidity 38 % to 44 % RH.
Spools were measured one at a time. Launch and receive leads were removed from the results by a back-to-back
reference. Connectors are FC/UPC. End-face condition on return: pass, all six connectors.
4 Uncertainty
Reported uncertainties are expanded uncertainties at coverage factor k = 2, giving approximately 95 % coverage.
They do not include any allowance for long-term change, transport or use. Contributions to the delay uncertainty
common to the three spools are dominant.
5 Equipment used
Equipment
Asset
Due
Network analyzer, 20 GHz
FRL-0212
March 2026
Rubidium frequency standard
FRL-0107
June 2026
Tunable laser source, 1260 to 1640 nm
FRL-0330
January 2026
Multi-wavelength meter
FRL-0318
May 2026
Optical power meter, transfer standard
FRL-0285
February 2026
6 Traceability
Measurements are traceable to the SI through the National Institute of Standards and Technology. This certificate may
be reproduced only in full.
Adam Tucker
Technical Manager, Fiber Metrology
Signed electronically, 14 October 2025
```

## TFS-4\_Wrenhaven\_Reel\_Test\_Reports.pdf

[Open the file](inputs/TFS-4_Wrenhaven_Reel_Test_Reports.pdf) · PDF, 139 KB

```
--- page 1 of 3 ---
Wrenhaven Optical Fiber   WO-60922
Page 1
Wrenhaven Optical Fiber
Reel test report, spool A Serial WH-318842-A Preform lot P-7714-02
Product: WH-28 low-water-peak single-mode fiber, ITU-T G.652.D. Order WO-60922, test date 22 January 2019.
Fiber tested at Hickory, North Carolina, ISO/IEC 17025 accredited test laboratory TL-0644.
Attribute
Result
U, k = 2
Method
Length, mechanical counter
2,101 m
± 0.4 %
Rewind counter
Mode field diameter, 1310 nm
9.18 µm
0.05 µm
Far-field
Mode field diameter, 1550 nm
10.41 µm
0.07 µm
Far-field
Cladding diameter
124.9 µm
0.2 µm
Gray scale
Core-cladding offset
0.012 µm … 0.2 max
Zero-dispersion wavelength, λ0
1312.6 nm
1.0 nm
Phase shift
Zero-dispersion slope, S0
0.0872 ps/(nm²·km)
0.0010
Phase shift
Dispersion, 1550 nm
16.4 ps/(nm·km)
0.2
From fit
Dispersion, 1625 nm
20.3 ps/(nm·km)
0.3
From fit
Polarization mode dispersion, link value
0.03 ps/√km
Product
Group index, 1310 / 1550 nm
1.4677 / 1.4682
Product, typical
Dispersion fit: three-term Sellmeier, valid 1200 nm to 1625 nm. Ship tension 0.4 N. No point discontinuity above 0.02 dB at 1310 or 1550
nm.
Spectral attenuation (cut-back, dB/km). U = 0.004 dB/km, k = 2; point to point 0.0003 dB/km.
nm
1260
1270
1280
1290
1300
1310
1320
1330
1340
1350
dB/km
0.3865
0.3748
0.3638
0.3533
0.3432
0.3335
0.3242
0.3152
0.3065
0.2982
nm
1360
1370
1380
1390
1400
1410
1420
1430
1440
1450
dB/km
0.2902
0.2862
0.3019
0.2842
0.2618
0.2544
0.2480
0.2419
0.2361
0.2305
nm
1460
1470
1480
1490
1500
1510
1520
1530
1540
1550
dB/km
0.2252
0.2202
0.2154
0.2109
0.2068
0.2030
0.1995
0.1964
0.1938
0.1917
nm
1560
1570
1580
1590
1600
1610
1620
1625
1630
1640
dB/km
0.1901
0.1892
0.1890
0.1897
0.1913
0.1940
0.1980
0.2005
0.2035
0.2107

--- page 2 of 3 ---
Wrenhaven Optical Fiber   WO-60922
Page 2
Wrenhaven Optical Fiber
Reel test report, spool B Serial WH-318857-C Preform lot P-7714-11
Product: WH-28 low-water-peak single-mode fiber, ITU-T G.652.D. Order WO-60922, test date 22 January 2019.
Fiber tested at Hickory, North Carolina, ISO/IEC 17025 accredited test laboratory TL-0644.
Attribute
Result
U, k = 2
Method
Length, mechanical counter
10,302 m
± 0.4 %
Rewind counter
Mode field diameter, 1310 nm
9.22 µm
0.05 µm
Far-field
Mode field diameter, 1550 nm
10.46 µm
0.07 µm
Far-field
Cladding diameter
125.0 µm
0.2 µm
Gray scale
Core-cladding offset
0.018 µm … 0.2 max
Zero-dispersion wavelength, λ0
1314.8 nm
1.0 nm
Phase shift
Zero-dispersion slope, S0
0.0864 ps/(nm²·km)
0.0010
Phase shift
Dispersion, 1550 nm
16.1 ps/(nm·km)
0.2
From fit
Dispersion, 1625 nm
20.1 ps/(nm·km)
0.3
From fit
Polarization mode dispersion, link value
0.03 ps/√km
Product
Group index, 1310 / 1550 nm
1.4677 / 1.4682
Product, typical
Dispersion fit: three-term Sellmeier, valid 1200 nm to 1625 nm. Ship tension 0.4 N. No point discontinuity above 0.02 dB at 1310 or 1550
nm.
Spectral attenuation (cut-back, dB/km). U = 0.004 dB/km, k = 2; point to point 0.0003 dB/km.
nm
1260
1270
1280
1290
1300
1310
1320
1330
1340
1350
dB/km
0.3830
0.3713
0.3603
0.3498
0.3397
0.3300
0.3207
0.3117
0.3030
0.2947
nm
1360
1370
1380
1390
1400
1410
1420
1430
1440
1450
dB/km
0.2867
0.2827
0.2984
0.2807
0.2583
0.2509
0.2445
0.2384
0.2326
0.2270
nm
1460
1470
1480
1490
1500
1510
1520
1530
1540
1550
dB/km
0.2217
0.2167
0.2119
0.2074
0.2033
0.1995
0.1960
0.1929
0.1903
0.1882
nm
1560
1570
1580
1590
1600
1610
1620
1625
1630
1640
dB/km
0.1866
0.1857
0.1855
0.1862
0.1878
0.1905
0.1945
0.1970
0.2000
0.2072

--- page 3 of 3 ---
Wrenhaven Optical Fiber   WO-60922
Page 3
Wrenhaven Optical Fiber
Reel test report, spool C Serial WH-319006-B Preform lot P-7731-06
Product: WH-28 low-water-peak single-mode fiber, ITU-T G.652.D. Order WO-60922, test date 22 January 2019.
Fiber tested at Hickory, North Carolina, ISO/IEC 17025 accredited test laboratory TL-0644.
Attribute
Result
U, k = 2
Method
Length, mechanical counter
25,204 m
± 0.4 %
Rewind counter
Mode field diameter, 1310 nm
9.20 µm
0.05 µm
Far-field
Mode field diameter, 1550 nm
10.43 µm
0.07 µm
Far-field
Cladding diameter
124.9 µm
0.2 µm
Gray scale
Core-cladding offset
0.015 µm … 0.2 max
Zero-dispersion wavelength, λ0
1311.5 nm
1.0 nm
Phase shift
Zero-dispersion slope, S0
0.0881 ps/(nm²·km)
0.0010
Phase shift
Dispersion, 1550 nm
16.6 ps/(nm·km)
0.2
From fit
Dispersion, 1625 nm
20.6 ps/(nm·km)
0.3
From fit
Polarization mode dispersion, link value
0.03 ps/√km
Product
Group index, 1310 / 1550 nm
1.4677 / 1.4682
Product, typical
Dispersion fit: three-term Sellmeier, valid 1200 nm to 1625 nm. Ship tension 0.4 N. No point discontinuity above 0.02 dB at 1310 or 1550
nm.
Spectral attenuation (cut-back, dB/km). U = 0.004 dB/km, k = 2; point to point 0.0003 dB/km.
nm
1260
1270
1280
1290
1300
1310
1320
1330
1340
1350
dB/km
0.3841
0.3724
0.3614
0.3509
0.3408
0.3311
0.3218
0.3128
0.3041
0.2958
nm
1360
1370
1380
1390
1400
1410
1420
1430
1440
1450
dB/km
0.2878
0.2838
0.2995
0.2818
0.2594
0.2520
0.2456
0.2395
0.2337
0.2281
nm
1460
1470
1480
1490
1500
1510
1520
1530
1540
1550
dB/km
0.2228
0.2178
0.2130
0.2085
0.2044
0.2006
0.1971
0.1940
0.1914
0.1893
nm
1560
1570
1580
1590
1600
1610
1620
1625
1630
1640
dB/km
0.1877
0.1868
0.1866
0.1873
0.1889
0.1916
0.1956
0.1981
0.2011
0.2083
```

## TH-11\_Room114\_2026-06-08\_to\_06-19.csv

[Open the file](inputs/TH-11_Room114_2026-06-08_to_06-19.csv) · CSV table, 9 KB

| # Corliss 480 | TH-11 | Room 114 | Interval 60 min | Time zone CDT |   |
|---|---|---|---|---|---|
| Date | Time | Ch1 room (C) | RH (%) | Ch2 cabinet (C) | Event |
| 06/08/2026 | 00:00 | 22.9 | 47 | 23.1 |   |
| 06/08/2026 | 01:00 | 22.7 | 45 | 23.1 |   |
| 06/08/2026 | 02:00 | 22.7 | 44 | 23.1 |   |
| 06/08/2026 | 03:00 | 22.6 | 47 | 23.0 |   |
| 06/08/2026 | 04:00 | 22.7 | 44 | 23.0 |   |
| 06/08/2026 | 05:00 | 22.6 | 45 | 23.0 |   |
| 06/08/2026 | 06:00 | 22.7 | 44 | 23.0 |   |
| 06/08/2026 | 07:00 | 22.7 | 44 | 23.0 |   |
| 06/08/2026 | 08:00 | 22.8 | 45 | 23.0 |   |
| 06/08/2026 | 09:00 | 22.9 | 46 | 23.0 |   |
| 06/08/2026 | 10:00 | 23.1 | 44 | 22.9 |   |
| 06/08/2026 | 11:00 | 23.1 | 45 | 23.0 |   |
| 06/08/2026 | 12:00 | 23.1 | 46 | 23.0 |   |
| 06/08/2026 | 13:00 | 23.1 | 45 | 23.0 |   |
| 06/08/2026 | 14:00 | 23.2 | 44 | 23.0 |   |
| 06/08/2026 | 15:00 | 23.3 | 44 | 23.0 |   |
| 06/08/2026 | 16:00 | 23.3 | 45 | 23.1 |   |
| 06/08/2026 | 17:00 | 23.3 | 45 | 23.1 |   |
| 06/08/2026 | 18:00 | 23.4 | 44 | 23.1 |   |
| 06/08/2026 | 19:00 | 23.2 | 45 | 23.1 |   |
| 06/08/2026 | 20:00 | 23.1 | 45 | 23.1 |   |
| 06/08/2026 | 21:00 | 23.3 | 46 | 23.1 |   |
| 06/08/2026 | 22:00 | 23.0 | 45 | 23.1 |   |
| 06/08/2026 | 23:00 | 22.9 | 45 | 23.1 |   |
| 06/09/2026 | 00:00 | 22.8 | 45 | 23.0 |   |
| 06/09/2026 | 01:00 | 22.8 | 46 | 23.1 |   |
| 06/09/2026 | 02:00 | 22.7 | 46 | 23.0 |   |
| 06/09/2026 | 03:00 | 22.7 | 45 | 23.0 |   |
| 06/09/2026 | 04:00 | 22.7 | 46 | 23.0 |   |
| 06/09/2026 | 05:00 | 22.6 | 45 | 22.9 |   |
| 06/09/2026 | 06:00 | 22.7 | 44 | 23.0 |   |
| 06/09/2026 | 07:00 | 22.8 | 46 | 22.9 |   |
| 06/09/2026 | 08:00 | 22.8 | 46 | 22.9 |   |
| 06/09/2026 | 09:00 | 22.9 | 47 | 23.0 |   |
| 06/09/2026 | 10:00 | 23.0 | 44 | 22.9 |   |
| 06/09/2026 | 11:00 | 23.0 | 44 | 22.9 |   |
| 06/09/2026 | 12:00 | 23.0 | 46 | 22.9 |   |
| 06/09/2026 | 13:00 | 23.3 | 44 | 22.9 |   |
| 06/09/2026 | 14:00 | 23.3 | 44 | 23.0 |   |
| 06/09/2026 | 15:00 | 23.4 | 44 | 23.0 |   |
| 06/09/2026 | 16:00 | 23.3 | 46 | 23.0 |   |
| 06/09/2026 | 17:00 | 23.3 | 44 | 23.0 |   |
| 06/09/2026 | 18:00 | 23.2 | 43 | 23.0 |   |
| 06/09/2026 | 19:00 | 23.2 | 45 | 23.1 |   |
| 06/09/2026 | 20:00 | 23.2 | 45 | 23.0 |   |
| 06/09/2026 | 21:00 | 23.1 | 45 | 23.1 |   |
| 06/09/2026 | 22:00 | 23.0 | 46 | 23.1 |   |
| 06/09/2026 | 23:00 | 22.9 | 45 | 23.0 |   |
| 06/10/2026 | 00:00 | 22.8 | 45 | 23.0 |   |
| 06/10/2026 | 01:00 | 22.8 | 44 | 23.0 |   |
| 06/10/2026 | 02:00 | 22.8 | 45 | 23.0 |   |
| 06/10/2026 | 03:00 | 22.7 | 46 | 23.0 |   |
| 06/10/2026 | 04:00 | 22.8 | 44 | 23.0 |   |
| 06/10/2026 | 05:00 | 22.7 | 46 | 23.0 |   |
| 06/10/2026 | 06:00 | 22.7 | 44 | 23.0 |   |
| 06/10/2026 | 07:00 | 22.8 | 46 | 22.9 |   |
| 06/10/2026 | 08:00 | 22.7 | 43 | 22.9 |   |
| 06/10/2026 | 09:00 | 22.9 | 45 | 22.9 |   |

… (225 more rows in the original file)
