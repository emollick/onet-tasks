# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FRM-042\_rev3\_Qualification\_Report\_Template.docx

[Open the file](inputs/FRM-042_rev3_Qualification_Report_Template.docx) · Word document, 39 KB

**Qualification Report**

*\[Delete all bracketed guidance before issue.\]*

| **Field**                    | **Entry** |
|------------------------------|-----------|
| Equipment / system           |           |
| Equipment ID                 |           |
| Location                     |           |
| Protocol number and revision |           |
| Test dates                   |           |
| Overall result               |           |

| **Role**         | **Name and title** | **Signature** | **Date** |
|------------------|--------------------|---------------|----------|
| Prepared by      |                    |               |          |
| Reviewed by      |                    |               |          |
| Approved by      |                    |               |          |
| Approved by (QA) |                    |               |          |

| **Rev.** | **Date** | **Change** |
|----------|----------|------------|
|          |          |            |

#### 1 Summary

*\[What was tested, the outcome and any condition on use. Half a page at most.\]*

#### 2 System description

*\[Brief. Refer to the protocol for detail.\]*

#### 3 Test equipment and calibration

*\[Loggers, reference standard, check results before and after use.\]*

#### 4 Results against acceptance criteria

*\[One row per criterion in the protocol.\]*

| **Test** | **Acceptance criterion** | **Result** | **Pass / Fail** |
|----------|--------------------------|------------|-----------------|
|          |                          |            |                 |
|          |                          |            |                 |

#### 5 Detailed results

*\[Statistics, plots and observations for each test.\]*

##### 5.1 Installation qualification

##### 5.2 Operational qualification

##### 5.3 Performance qualification

#### 6 Deviations

*\[Number, description, effect on the qualification, repeat test needed or not.\]*

| **Number** | **Description** | **Effect on qualification** | **Repeat test?** |
|------------|-----------------|-----------------------------|------------------|
|            |                 |                             |                  |

#### 7 Operating conditions

*\[Settings and limits for routine use, with the data that support them.\]*

#### 8 Actions before release

| **Action** | **Owner** | **Due** | **Evidence** |
|------------|-----------|---------|--------------|
|            |           |         |              |

#### 9 Conclusion

*\[State whether the equipment is qualified, for what use, and on what conditions.\]*

#### 10 Attachments

*\[List the raw data and records by file name or record number.\]*

## VP-26-014\_rev1\_WF-03\_Qualification\_Protocol.docx

[Open the file](inputs/VP-26-014_rev1_WF-03_Qualification_Protocol.docx) · Word document, 42 KB

**Installation, Operational and Performance Qualification Protocol**

Walk-in Freezer WF-03, Finished Plasma Storage

| **Role**    | **Name**                                           | **Signature**         | **Date**    |
|-------------|----------------------------------------------------|-----------------------|-------------|
| Prepared by | Selam Henderson, Biomedical Engineer               | Signed electronically | 01 Jun 2026 |
| Reviewed by | Lawrence Dubois, Plasma Operations Manager         | Signed electronically | 02 Jun 2026 |
| Approved by | Christine Hunter, Director of Technical Operations | Signed electronically | 02 Jun 2026 |
| Approved by | Judy Boudreaux, Quality Assurance Manager          | Signed electronically | 03 Jun 2026 |

| **Rev.** | **Effective** | **Change**                                                                   |
|----------|---------------|------------------------------------------------------------------------------|
| 0        | 18 May 2026   | First issue                                                                  |
| 1        | 03 Jun 2026   | Power-loss test added (7.5). Product simulators increased from two to three. |

#### 1 Purpose

To show that walk-in freezer WF-03 is installed as specified, operates as intended, and holds finished frozen equine plasma within its storage range throughout the usable space, when loaded and in normal use. WF-03 may hold released product only after the qualification report (VR-26-014) is approved.

#### 2 Scope

WF-03, its refrigeration system, controller and monitoring-system connection, in Room 112 at 2240 Innovation Court, Lexington. The building monitoring software (PlantWatch) was validated under VR-24-031 and is out of scope except for the WF-03 channel and its alarms.

#### 3 Product and storage requirement

WF-03 will hold finished hyperimmune equine plasma in 950 mL PVC bags, boxed 12 to a crate. The filed Outline of Production requires storage at or below −18 °C. PVC film becomes brittle at very low temperature, and SPEC-117 sets a lower handling limit of −35 °C. The storage range for this qualification is therefore −35.0 °C to −18.0 °C.

#### 4 System description

| **Item**      | **Specification**                                                                                                                                                    |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Enclosure     | Tri-Summit TS-0810-LT panel box, 4 in. foamed panels; internal 2.44 m wide x 3.05 m deep x 2.44 m high (18.2 m³)                                                     |
| Door          | 0.86 m x 1.98 m, hinged on the left, in the front wall toward the right side; heated frame; strip curtain                                                            |
| Refrigeration | Arcadia ACU-300-LT condensing unit (R-448A), one ceiling evaporator at the rear wall with two fans blowing toward the door                                           |
| Controller    | Fenwick TC-200, setpoint −25.0 °C. Electric defrost at 06:00, 14:00 and 22:00, 20 minutes maximum                                                                    |
| Monitoring    | PlantWatch channel 23, probe TE-WF03, mounted on the rear wall at 1.5 m under the evaporator return. High alarm −18.0 °C with 15 min delay. Door-ajar alarm at 5 min |
| Capacity      | 60 crates (720 bags) on four wire shelving bays and one floor pallet                                                                                                 |

#### 5 Responsibilities

- Biomedical Engineering: protocol, data analysis, qualification report.

- Validation Technician (T. Bergstrom): test execution, run log, raw data export.

- QC Laboratory (W. Nakamura): logger checks before and after use.

- Facilities (A. Black): refrigeration, electrical work, power-loss test.

- Plasma Operations (L. Dubois): loading and normal traffic during mapping.

- Quality Assurance (J. Boudreaux): deviation classification, approval of protocol and report.

#### 6 Measurement

##### 6.1 Loggers

Meridian TL-20 loggers, range −40 to +50 °C, resolution 0.1 °C, stated accuracy ±0.3 °C. Fifteen loggers (L01 to L15) map the storage space at five plan positions and three heights: low 0.3 m, mid 1.2 m, high 2.1 m. L16 sits beside the monitoring probe TE-WF03. L17 records the room outside. Positions are on drawing WF03-LAY-02.

| **Plan position**           | **Low 0.3 m** | **Mid 1.2 m** | **High 2.1 m** |
|-----------------------------|---------------|---------------|----------------|
| Front left (FL)             | L01           | L02           | L03            |
| Front right, door side (FR) | L04           | L05           | L06            |
| Centre (C)                  | L07           | L08           | L09            |
| Rear left (RL)              | L10           | L11           | L12            |
| Rear right (RR)             | L13           | L14           | L15            |

Acceptance applies to L01 to L15. L16 and L17 are reported but carry no temperature limit.

##### 6.2 Product simulators

P1, P2 and P3 are probes sealed in the centre of 950 mL bags of rejected plasma (lot R-2209, tagged NOT FOR USE). P1 goes at the warmest location found in the empty mapping, P2 at the centre of the room at mid height (beside L08) and P3 at the coldest location found in the empty mapping.

##### 6.3 Logger checks

Each logger is compared with reference thermometer TS-004 at −30 °C and −18 °C before and after use. Error is logger reading minus reference. The limit is ±0.5 °C at each point. No correction is applied to a logger inside the limit. If a logger is outside the limit after use, open a deviation, report its data as recorded, then repeat the acceptance evaluation for that logger with its largest post-use error applied to every reading as a correction. Both results go in the report.

#### 7 Tests and acceptance criteria

##### 7.1 Installation qualification (IQ)

Complete checklist FRM-038 Part A. All items must conform. An item corrected during IQ and rechecked is acceptable if the correction is recorded.

##### 7.2 Operational qualification, functions (OQ-1)

Complete checklist FRM-038 Part B. Each item must meet the limit printed on the form.

##### 7.3 Operational qualification, empty mapping (OQ-2)

Freezer empty, door closed, at least 24 h stabilised at setpoint. Record at 5 min intervals for 24 h, including three defrosts.

- OQ-2a: every reading at L01 to L15 is from −35.0 to −18.0 °C.

- OQ-2b: the difference between the warmest and coldest location means is not more than 6.0 °C.

##### 7.4 Performance qualification, loaded mapping and door opening (PQ-1, PQ-2)

Load 48 crates (80 % of capacity) of rejected plasma and stabilise for at least 72 h. Record at 5 min intervals for 72 h on three working days with normal traffic. A single door opening should not exceed 3 min. Record each opening in the run log.

- PQ-1a: every reading at L01 to L15 is from −35.0 to −18.0 °C, except that a location may be warmer than −18.0 °C for not more than 30 min at a time when the cause is a recorded door opening or defrost.

- PQ-1b: the difference between the warmest and coldest location means is not more than 6.0 °C.

- PQ-1c: P1, P2 and P3 are at or below −18.0 °C throughout.

Then hold the door fully open for 10 min, strip curtain in place, and record at 1 min intervals until the freezer has recovered.

- PQ-2a: L01 to L15 are all at or below −18.0 °C within 30 min of the door closing.

- PQ-2b: P1, P2 and P3 are at or below −18.0 °C throughout.

##### 7.5 Performance qualification, power loss (PQ-3)

With the same load and the door closed, isolate the refrigeration supply. Record at 5 min intervals until the first product simulator is warmer than −18.0 °C or 10 h have passed, then restore power and record the recovery for at least 2 h.

- PQ-3a: P1, P2 and P3 stay at or below −18.0 °C for at least 4 h from loss of power.

- PQ-3b: L01 to L15 are all at or below −18.0 °C within 2 h of power being restored.

- Report, without a limit: the time from loss of power at which each of L01 to L16 and P1 to P3 is first warmer than −18.0 °C.

#### 8 Data handling

- Use all readings in the test window, including the first and last. Do not remove data because of a door opening, defrost or deviation. A second set of statistics without an event may be shown if labelled.

- The length of an excursion runs from the first reading warmer than −18.0 °C to the next reading at or below −18.0 °C.

- Report minimum, maximum, mean and standard deviation for every channel. Means to 0.1 °C; compare spread with its limit after rounding to 0.1 °C.

#### 9 Deviations

Record any departure from this protocol on FRM-021. QA assigns the number and class. The report describes each deviation, assesses its effect on the qualification and states whether a test must be repeated. QA closes the deviation when it approves the report.

#### 10 Qualification report

Issue VR-26-014 on form FRM-042. The report gives a result against each criterion in section 7, plots of both mappings and both PQ challenge tests, and the assessment of deviations. From the data it also sets the operating conditions for WF-03:

- the warmest and coldest locations, empty and loaded;

- where the permanent monitoring probe should be, and the high-alarm setting and delay. The alarm must sound no later than 30 min after the warmest location first passes −18.0 °C, and must not sound in routine defrosts or normal traffic;

- the longest door opening allowed in routine use;

- how long Operations has to act after a power loss;

- loading limits and the requalification interval and triggers (SOP-052: every 36 months, or after a change to refrigeration, controls, shelving or setpoint).

Any action needed before release of the freezer is listed with an owner.

#### 11 References

- SOP-052 Qualification of Controlled Temperature Storage

- SOP-019 Deviations and Corrective Action

- SPEC-117 950 mL Plasma Bag, PVC

- Outline of Production, Equine Plasma, section on storage

- USP \<1079.4\> Temperature Mapping for the Qualification of Storage Areas

- VR-24-031 PlantWatch Monitoring System Validation

## WF-03\_IQ\_OQ\_checklist\_FRM-038.pdf

[Open the file](inputs/WF-03_IQ_OQ_checklist_FRM-038.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
Paris Pike Biologics, Inc.   Lexington, Kentucky
FRM-038 Rev. 2   Record EQ-WF03-Q1
Page 1
Equipment Qualification Checklist, Part A: Installation (IQ)
Equipment
Walk-in freezer WF-03
Protocol
VP-26-014 Rev. 1
Serial no., box / condensing
unit
TS-26-0388 / ACU3-71940
Performed by
T. Bergstrom, 8–9 Jun 2026
Location
Room 112
Checked by
A. Black, 9 Jun 2026
No.
Check
Requirement
Found
Result
Initials /
date
A1
Box model and
internal size
TS-0810-LT; 2.44 x 3.05 x 2.44
m, ±20 mm
TS-0810-LT; 2.44 x 3.05 x 2.43 m
Conforms
TB 8 Jun
A2
Panels, floor and joints
Undamaged, joints sealed
No damage. Sealant complete
Conforms
TB 8 Jun
A3
Door gasket and frame
heater
Gasket seals all round (paper
test); heater warm
Gap at lower latch corner, about
60 mm long. A. Black adjusted
hinge 9 Jun. Rechecked, paper held
all round. Heater warm
Conforms
after
correction
TB 9 Jun
A4
Condensing unit
ACU-300-LT, R-448A, charge
label fitted
As specified. 5.9 kg charge on label
Conforms
TB 8 Jun
A5
Evaporator and fans
Rear wall, two fans blowing to
door
As specified, both fans run
Conforms
TB 8 Jun
A6
Condensate drain
Trap fitted, heat trace on, falls
to floor drain
As specified
Conforms
TB 8 Jun
A7
Electrical supply
208 V 3-phase, 30 A dedicated
breaker, labelled
Panel LP-2, breaker 14, 209 V.
Label missing, fitted 9 Jun
Conforms
after
correction
TB 9 Jun
A8
Controller
TC-200, firmware 3.1 or later,
setpoint −25.0 °C
TC-200, firmware 3.2, setpoint
−25.0 °C
Conforms
TB 8 Jun
A9
Monitoring probe
TE-WF03
Calibrated, in date, on
PlantWatch channel 23
Cert. KM-26-0412, due 20 Apr
2027. Channel 23 live
Conforms
TB 8 Jun
A10
Shelving
Four wire bays, 100 mm clear
of walls
105 to 120 mm clear
Conforms
TB 8 Jun
A11
Safety
Inside door release and light
work
Both work
Conforms
TB 8 Jun
A12
Documents
Manual, wiring diagram, parts
list, pressure test record on
file
Filed in EQ-WF03
Conforms
TB 9 Jun

--- page 2 of 2 ---
Paris Pike Biologics, Inc.   Lexington, Kentucky
FRM-038 Rev. 2   Record EQ-WF03-Q1
Page 2
Equipment Qualification Checklist, Part B: Functions (OQ-1)
Equipment
Walk-in freezer WF-03
Protocol
VP-26-014 Rev. 1
Performed by
T. Bergstrom, 10–12 Jun 2026
Checked by
A. Black, 12 Jun 2026
No.
Test
Limit
Found
Result
Initials /
date
B1
Pull-down, empty, from
room temperature to −25
°C
Within 24 h
28.5 °C at 07:40, −25.0 °C at 17:20.
9 h 40 min
Pass
TB 10 Jun
B2
Controller display against
reference at setpoint
Within ±1.0 °C
Display −25.1 °C, TS-004 −24.7 °C.
Difference −0.4 °C
Pass
TB 11 Jun
B3
PlantWatch channel 23
against reference at the
probe
Within ±1.0 °C
Channel −25.4 °C, TS-004 −25.1 °C.
Difference −0.3 °C
Pass
TB 11 Jun
B4
Defrost starts on schedule
and ends
Starts within 2 min of
06:00, 14:00, 22:00; ends in
20 min or less
14:00 start, 19 min; 22:00 start, 20
min; 06:01 start, 19 min
Pass
TB 12 Jun
B5
High-temperature alarm
(probe warmed by hand)
Sounds 15 to 17 min after
channel passes −18.0 °C;
phone call received
Sounded at 15 min 20 s. Call
received by L. Dubois at 16 min
Pass
TB 11 Jun
B6
Door-ajar alarm
Sounds at 5 min ±30 s
5 min 4 s. Local sounder only
Pass
TB 11 Jun
B7
Restart after power
interruption
Restarts unaided, setpoint
and defrost times kept
Supply off 10 min. Restarted,
settings kept
Pass
TB 12 Jun
B8
Probe-failure alarm (probe
unplugged)
Alarm within 5 min
2 min 10 s
Pass
TB 12 Jun
Remarks: B5 was tested with probe TE-WF03 in its installed position on the rear wall. TB 12 Jun 2026
```

## WF-03\_deviations\_DEV-26-031\_033.pdf

[Open the file](inputs/WF-03_deviations_DEV-26-031_033.pdf) · PDF, 36 KB

```
--- page 1 of 2 ---
Paris Pike Biologics, Inc.   Lexington, Kentucky
FRM-021 Rev. 5
Page 1
Deviation Report DEV-26-031
Protocol / test
VP-26-014, PQ-1
Date of event
23 Jun 2026
Reported by
T. Bergstrom
Class (QA)
Minor, J. Boudreaux, 24 Jun 2026
1 Description
VP-26-014 section 7.4 says a single door opening should not exceed 3 min during loaded mapping. On 23 Jun the WF-03 door was
held open from 10:12 to 10:34, 22 min, by a pallet jack left in the doorway during a saline delivery. The strip curtain was in place.
2 Immediate action
Door closed at 10:34. Mapping continued without interruption. No released product was in the freezer.
3 Cause
The pallet jack was parked in the door swing by receiving staff who did not know a test was running. The door-ajar sounder worked
but cannot be heard from the loading dock. A. Cox has briefed receiving staff, and a floor marking now keeps the door swing clear
(completed 25 Jun).
4 Effect on the qualification
To be assessed in VR-26-014 (VP-26-014 section 9).
5 QA closure
Open. Closes with approval of VR-26-014.

--- page 2 of 2 ---
Paris Pike Biologics, Inc.   Lexington, Kentucky
FRM-021 Rev. 5
Page 2
Deviation Report DEV-26-033
Protocol / test
VP-26-014, section 6.3
Date of event
30 Jun 2026
Reported by
W. Nakamura
Class (QA)
Minor, J. Boudreaux, 1 Jul 2026
1 Description
Logger L11 (TL20-40134, rear left, mid height) was outside the ±0.5 °C limit on the after-use check. Error was −0.6 °C at −30 °C and
−0.7 °C at −18 °C, so it was reading colder than true. It passed before use on 11 Jun. All other channels passed.
2 Immediate action
Check repeated twice in a fresh bath with the same result. Logger removed from service.
3 Cause
Battery at 2.7 V, below the 3.0 V replace level. The date the error began cannot be established, so L11 data from OQ-2, PQ-1, PQ-2
and PQ-3 are all affected.
4 Effect on the qualification
To be assessed in VR-26-014 (VP-26-014 section 9).
5 QA closure
Open. Closes with approval of VR-26-014.
```

## WF-03\_logger\_checks\_QCW-041.xlsx

[Open the file](inputs/WF-03_logger_checks_QCW-041.xlsx) · Excel workbook, 8 KB

**Sheet: Before use**

| Logger check, before use: WF-03 qualification (VP-26-014) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| QC Laboratory worksheet QCW-041. Performed by W. Nakamura, 11 Jun 2026. Reference thermometer TS-004, certificate KM-25-1187, due 14 Feb 2027. Stirred ethanol bath. |   |   |   |   |   |   |   |   |
| Error = logger reading minus reference. Limit ±0.5 °C at each point. |   |   |   |   |   |   |   |   |
| Channel | Serial no. | Reference (°C) | Reading (°C) | Error (°C) | Reference (°C) | Reading (°C) | Error (°C) | Result |
| L01 | TL20-40117 | -30 | -29.9 | 0.1 | -18 | -17.9 | 0.1 | Pass |
| L02 | TL20-40118 | -30 | -30.2 | -0.2 | -18 | -17.9 | 0.1 | Pass |
| L03 | TL20-40121 | -30 | -30 | 0 | -18 | -18 | 0 | Pass |
| L04 | TL20-40122 | -30 | -29.9 | 0.1 | -18 | -18.1 | -0.1 | Pass |
| L05 | TL20-40125 | -30 | -29.8 | 0.2 | -18 | -18.2 | -0.2 | Pass |
| L06 | TL20-40126 | -30 | -30 | 0 | -18 | -18.1 | -0.1 | Pass |
| L07 | TL20-40127 | -30 | -30 | 0 | -18 | -18 | 0 | Pass |
| L08 | TL20-40130 | -30 | -30.1 | -0.1 | -18 | -18.2 | -0.2 | Pass |
| L09 | TL20-40131 | -30 | -30.2 | -0.2 | -18 | -18.2 | -0.2 | Pass |
| L10 | TL20-40133 | -30 | -30.1 | -0.1 | -18 | -17.8 | 0.2 | Pass |
| L11 | TL20-40134 | -30 | -30.1 | -0.1 | -18 | -18.2 | -0.2 | Pass |
| L12 | TL20-40138 | -30 | -29.9 | 0.1 | -18 | -18.1 | -0.1 | Pass |
| L13 | TL20-40139 | -30 | -30.1 | -0.1 | -18 | -18 | 0 | Pass |
| L14 | TL20-40140 | -30 | -30.1 | -0.1 | -18 | -17.8 | 0.2 | Pass |
| L15 | TL20-40142 | -30 | -30.1 | -0.1 | -18 | -17.8 | 0.2 | Pass |
| L16 | TL20-40145 | -30 | -29.9 | 0.1 | -18 | -17.9 | 0.1 | Pass |
| L17 | TL20-40146 | -30 | -30.2 | -0.2 | -18 | -18 | 0 | Pass |
| P1 | TL20P-2207 | -30 | -29.9 | 0.1 | -18 | -18 | 0 | Pass |
| P2 | TL20P-2208 | -30 | -29.9 | 0.1 | -18 | -17.9 | 0.1 | Pass |
| P3 | TL20P-2211 | -30 | -29.9 | 0.1 | -18 | -18.2 | -0.2 | Pass |

**Sheet: After use**

| Logger check, after use: WF-03 qualification (VP-26-014) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| QC Laboratory worksheet QCW-041. Performed by W. Nakamura, 29–30 Jun 2026. Reference thermometer TS-004, certificate KM-25-1187, due 14 Feb 2027. Stirred ethanol bath. |   |   |   |   |   |   |   |   |
| Error = logger reading minus reference. Limit ±0.5 °C at each point. |   |   |   |   |   |   |   |   |
| Channel | Serial no. | Reference (°C) | Reading (°C) | Error (°C) | Reference (°C) | Reading (°C) | Error (°C) | Result |
| L01 | TL20-40117 | -30 | -29.8 | 0.2 | -18 | -18 | 0 | Pass |
| L02 | TL20-40118 | -30 | -29.8 | 0.2 | -18 | -18.1 | -0.1 | Pass |
| L03 | TL20-40121 | -30 | -30.1 | -0.1 | -18 | -17.8 | 0.2 | Pass |
| L04 | TL20-40122 | -30 | -30.1 | -0.1 | -18 | -18.2 | -0.2 | Pass |
| L05 | TL20-40125 | -30 | -30.1 | -0.1 | -18 | -17.9 | 0.1 | Pass |
| L06 | TL20-40126 | -30 | -30.1 | -0.1 | -18 | -18.1 | -0.1 | Pass |
| L07 | TL20-40127 | -30 | -30.1 | -0.1 | -18 | -18.1 | -0.1 | Pass |
| L08 | TL20-40130 | -30 | -30 | 0 | -18 | -17.8 | 0.2 | Pass |
| L09 | TL20-40131 | -30 | -29.8 | 0.2 | -18 | -17.9 | 0.1 | Pass |
| L10 | TL20-40133 | -30 | -30.1 | -0.1 | -18 | -18.2 | -0.2 | Pass |
| L11 | TL20-40134 | -30 | -30.6 | -0.6 | -18 | -18.7 | -0.7 | OUT OF LIMIT |
| L12 | TL20-40138 | -30 | -29.9 | 0.1 | -18 | -18.2 | -0.2 | Pass |
| L13 | TL20-40139 | -30 | -30.2 | -0.2 | -18 | -18 | 0 | Pass |
| L14 | TL20-40140 | -30 | -30.1 | -0.1 | -18 | -18 | 0 | Pass |
| L15 | TL20-40142 | -30 | -29.8 | 0.2 | -18 | -18.1 | -0.1 | Pass |
| L16 | TL20-40145 | -30 | -30 | 0 | -18 | -18.1 | -0.1 | Pass |
| L17 | TL20-40146 | -30 | -30.1 | -0.1 | -18 | -17.9 | 0.1 | Pass |
| P1 | TL20P-2207 | -30 | -30.1 | -0.1 | -18 | -18.1 | -0.1 | Pass |
| P2 | TL20P-2208 | -30 | -30.2 | -0.2 | -18 | -18.1 | -0.1 | Pass |
| P3 | TL20P-2211 | -30 | -30.1 | -0.1 | -18 | -17.9 | 0.1 | Pass |
| L11 repeated twice in a fresh bath, same result. Battery 2.7 V, below the 3.0 V replace level. Logger removed from service. See DEV-26-033. WN 30 Jun 2026 |   |   |   |   |   |   |   |   |

## WF-03\_logger\_data.xlsx

[Open the file](inputs/WF-03_logger_data.xlsx) · Excel workbook, 125 KB

**Sheet: Channels**

| WF-03 qualification, protocol VP-26-014: logger data export |   |   |   |   |   |
|---|---|---|---|---|---|
| Exported from Meridian LoggerLink 5.2 by T. Bergstrom, 30 Jun 2026. Times are local (EDT). Temperatures in °C as recorded, no corrections applied. |   |   |   |   |   |
| Channel | Serial no. | Position | Level | Height (m) |   |
| L01 | TL20-40117 | Front left | low | 0.3 |   |
| L02 | TL20-40118 | Front left | mid | 1.2 |   |
| L03 | TL20-40121 | Front left | high | 2.1 |   |
| L04 | TL20-40122 | Front right, door side | low | 0.3 |   |
| L05 | TL20-40125 | Front right, door side | mid | 1.2 |   |
| L06 | TL20-40126 | Front right, door side | high | 2.1 |   |
| L07 | TL20-40127 | Centre | low | 0.3 |   |
| L08 | TL20-40130 | Centre | mid | 1.2 |   |
| L09 | TL20-40131 | Centre | high | 2.1 |   |
| L10 | TL20-40133 | Rear left | low | 0.3 |   |
| L11 | TL20-40134 | Rear left | mid | 1.2 |   |
| L12 | TL20-40138 | Rear left | high | 2.1 |   |
| L13 | TL20-40139 | Rear right | low | 0.3 |   |
| L14 | TL20-40140 | Rear right | mid | 1.2 |   |
| L15 | TL20-40142 | Rear right | high | 2.1 |   |
| L16 | TL20-40145 | Beside monitoring probe TE-WF03, rear wall |   | 1.5 |   |
| L17 | TL20-40146 | Room 112, outside, 1 m from door |   | 1.5 |   |
| P1 | TL20P-2207 | In 950 mL bag beside L06 | high | 2.1 |   |
| P2 | TL20P-2208 | In 950 mL bag beside L08 | mid | 1.2 |   |
| P3 | TL20P-2211 | In 950 mL bag beside L09 | high | 2.1 |   |
| Sheet | Test | First reading | Last reading | Interval | Readings |
| OQ-2 Empty | OQ-2 empty mapping | 2026-06-15 08:00 | 2026-06-16 08:00 | 5 min | 289 |
| PQ-1 Loaded | PQ-1 loaded mapping, 48 crates | 2026-06-22 08:00 | 2026-06-25 08:00 | 5 min | 865 |
| PQ-2 Door | PQ-2 door open 10 min | 2026-06-25 09:30 | 2026-06-25 11:30 | 1 min | 121 |
| PQ-3 Power loss | PQ-3 power loss and recovery | 2026-06-26 07:30 | 2026-06-26 17:05 | 5 min | 116 |

**Sheet: OQ-2 Empty**

| Date/time | L01 | L02 | L03 | L04 | L05 | L06 | L07 | L08 | L09 | L10 | L11 | L12 | L13 | L14 | L15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-15 08:00 | -24.8 | -24.2 | -23.1 | -24.1 | -23.2 | -22 | -25.5 | -25.7 | -26.7 | -25.6 | -25.2 | -25 | -25.8 | -25.5 | -25.1 |
| 2026-06-15 08:05 | -24.6 | -23.9 | -22.8 | -23.9 | -22.9 | -21.7 | -25.3 | -25.3 | -26.5 | -25.3 | -25.2 | -24.5 | -25.6 | -25.2 | -24.7 |
| 2026-06-15 08:10 | -25 | -24.4 | -23.2 | -24.1 | -23.3 | -22.1 | -25.7 | -25.8 | -27.1 | -25.8 | -25.5 | -25.2 | -26 | -25.7 | -25.4 |
| 2026-06-15 08:15 | -25.5 | -24.7 | -23.7 | -24.5 | -23.9 | -22.5 | -26 | -26.3 | -27.6 | -26.3 | -25.7 | -25.9 | -26.2 | -26 | -26 |
| 2026-06-15 08:20 | -25 | -24.2 | -23.2 | -24.1 | -23.2 | -22 | -25.5 | -25.9 | -26.7 | -25.9 | -25.1 | -25.2 | -25.8 | -25.5 | -25.4 |
| 2026-06-15 08:25 | -24.6 | -23.9 | -22.8 | -23.8 | -22.7 | -21.6 | -25.2 | -25.1 | -26.2 | -25.4 | -24.9 | -24.7 | -25.5 | -25.2 | -24.8 |
| 2026-06-15 08:30 | -25 | -24.3 | -23.2 | -24.3 | -23.2 | -22.2 | -25.6 | -25.7 | -26.9 | -25.8 | -25.2 | -25.3 | -25.8 | -25.7 | -25.4 |
| 2026-06-15 08:35 | -25.3 | -24.7 | -23.8 | -24.7 | -23.8 | -22.7 | -25.9 | -26.2 | -27.5 | -26.2 | -25.6 | -25.9 | -26.2 | -26 | -25.8 |
| 2026-06-15 08:40 | -24.8 | -24.5 | -23.5 | -24.4 | -23.5 | -22.5 | -25.6 | -26 | -27 | -25.9 | -25.3 | -25.3 | -25.9 | -25.8 | -25.4 |
| 2026-06-15 08:45 | -24.2 | -23.6 | -22.6 | -23.8 | -22.9 | -21.6 | -25 | -25.2 | -25.9 | -25 | -24.8 | -24.5 | -25.3 | -25.1 | -24.5 |
| 2026-06-15 08:50 | -24.9 | -24.1 | -23.1 | -24.1 | -23.2 | -22 | -25.4 | -25.6 | -26.8 | -25.3 | -25.2 | -25 | -25.7 | -25.5 | -25.1 |
| 2026-06-15 08:55 | -25.1 | -24.4 | -23.4 | -24.5 | -23.8 | -22.4 | -25.9 | -26 | -27.6 | -25.9 | -25.5 | -25.6 | -26 | -25.6 | -25.7 |
| 2026-06-15 09:00 | -25.1 | -24.3 | -23.5 | -24.3 | -23.6 | -22.2 | -26 | -25.9 | -27.3 | -25.8 | -25.4 | -25.6 | -26.1 | -25.7 | -25.7 |
| 2026-06-15 09:05 | -24.6 | -23.9 | -22.6 | -23.6 | -23 | -21.6 | -25.2 | -25.1 | -26.3 | -25.6 | -25.1 | -24.8 | -25.6 | -25.1 | -24.6 |
| 2026-06-15 09:10 | -24.8 | -24.2 | -22.9 | -23.8 | -23.1 | -21.8 | -25.4 | -25.5 | -26.7 | -25.7 | -25.1 | -25 | -25.8 | -25.5 | -25 |
| 2026-06-15 09:15 | -25.3 | -24.5 | -23.4 | -24.2 | -23.4 | -22.3 | -25.8 | -26 | -27.5 | -25.9 | -25.5 | -25.6 | -26.1 | -26 | -25.5 |
| 2026-06-15 09:20 | -25.2 | -24.6 | -23.6 | -24.3 | -23.7 | -22.4 | -26 | -26.1 | -27.6 | -26 | -25.6 | -25.7 | -26.4 | -26 | -25.8 |
| 2026-06-15 09:25 | -24.7 | -24 | -22.8 | -23.7 | -23.2 | -21.8 | -25.3 | -25.3 | -26.4 | -25.5 | -25 | -24.9 | -25.6 | -25.5 | -25 |
| 2026-06-15 09:30 | -24.7 | -23.9 | -22.8 | -24.1 | -23.1 | -21.7 | -25.3 | -25.5 | -26.4 | -25.5 | -25 | -24.9 | -25.5 | -25.3 | -25 |
| 2026-06-15 09:35 | -24.9 | -24.4 | -23.3 | -24.5 | -23.4 | -22.2 | -25.8 | -26 | -27 | -26 | -25.6 | -25.6 | -25.8 | -25.7 | -25.5 |
| 2026-06-15 09:40 | -25.3 | -24.7 | -23.8 | -24.7 | -23.9 | -22.6 | -26 | -26.4 | -27.7 | -26.4 | -25.9 | -25.8 | -26.4 | -26.1 | -25.9 |
| 2026-06-15 09:45 | -24.7 | -24.2 | -23 | -24.2 | -23.2 | -22.1 | -25.4 | -25.6 | -26.6 | -25.7 | -25.4 | -25.1 | -25.8 | -25.6 | -25.3 |
| 2026-06-15 09:50 | -24.5 | -24 | -22.6 | -24.1 | -22.8 | -21.6 | -25.1 | -25.5 | -26.2 | -25.4 | -25.1 | -24.8 | -25.6 | -25.4 | -24.8 |
| 2026-06-15 09:55 | -24.9 | -24.4 | -23.2 | -24.4 | -23.3 | -22.1 | -25.6 | -25.8 | -26.9 | -25.7 | -25.5 | -25.4 | -26 | -25.6 | -25.2 |
| 2026-06-15 10:00 | -25.1 | -24.9 | -23.7 | -24.8 | -23.9 | -22.7 | -26.1 | -26.3 | -27.6 | -26.1 | -26 | -26 | -26.4 | -26.1 | -25.8 |
| 2026-06-15 10:05 | -24.9 | -24.4 | -23.1 | -24.1 | -23.3 | -21.9 | -25.7 | -25.8 | -27 | -25.6 | -25.5 | -25.2 | -26 | -25.4 | -25.3 |
| 2026-06-15 10:10 | -24.6 | -23.9 | -22.6 | -23.7 | -23 | -21.5 | -25.2 | -25.4 | -26.2 | -25.2 | -25 | -24.5 | -25.5 | -25.1 | -24.7 |
| 2026-06-15 10:15 | -24.9 | -24.4 | -23.1 | -24.2 | -23.3 | -22.1 | -25.5 | -25.9 | -26.7 | -25.4 | -25.4 | -24.8 | -25.9 | -25.5 | -25.2 |
| 2026-06-15 10:20 | -25.1 | -24.8 | -23.6 | -24.5 | -23.8 | -22.7 | -25.9 | -26.3 | -27.5 | -25.9 | -25.6 | -25.5 | -26.4 | -25.8 | -25.8 |
| 2026-06-15 10:25 | -24.8 | -24.5 | -23 | -24.2 | -23.4 | -22.4 | -25.7 | -25.8 | -27.1 | -25.9 | -25.2 | -25.1 | -26.2 | -25.6 | -25.3 |
| 2026-06-15 10:30 | -24.3 | -23.9 | -22.3 | -23.7 | -22.7 | -21.3 | -25 | -25.1 | -25.9 | -25.2 | -24.9 | -24.5 | -25.4 | -25 | -24.5 |
| 2026-06-15 10:35 | -24.8 | -24.1 | -23 | -24.1 | -23.1 | -22 | -25.5 | -25.4 | -26.6 | -25.6 | -25.4 | -25 | -25.6 | -25.2 | -24.9 |
| 2026-06-15 10:40 | -25.1 | -24.6 | -23.6 | -24.4 | -23.5 | -22.5 | -25.9 | -26.2 | -27.4 | -26 | -25.6 | -25.5 | -26.1 | -25.7 | -25.6 |
| 2026-06-15 10:45 | -25.1 | -24.5 | -23.7 | -24.3 | -23.5 | -22.3 | -25.9 | -25.9 | -27.2 | -25.9 | -25.6 | -25.4 | -26 | -25.5 | -25.5 |
| 2026-06-15 10:50 | -24.5 | -23.8 | -22.7 | -23.8 | -23 | -21.5 | -25.3 | -25.4 | -26.2 | -25.3 | -24.9 | -24.6 | -25.4 | -25.1 | -24.8 |
| 2026-06-15 10:55 | -24.6 | -23.9 | -23 | -24 | -23.1 | -21.9 | -25.4 | -25.5 | -26.6 | -25.5 | -25.2 | -24.9 | -25.6 | -25.2 | -25.1 |
| 2026-06-15 11:00 | -24.9 | -24.4 | -23.5 | -24.4 | -23.5 | -22.4 | -25.8 | -26.1 | -27.4 | -25.8 | -25.5 | -25.5 | -26 | -25.6 | -25.6 |
| 2026-06-15 11:05 | -25 | -24.6 | -23.7 | -24.5 | -23.7 | -22.5 | -25.9 | -26.2 | -27.6 | -26 | -25.5 | -25.5 | -26.1 | -25.8 | -25.7 |
| 2026-06-15 11:10 | -24.5 | -24 | -23.1 | -23.9 | -22.8 | -21.7 | -25.2 | -25.5 | -26.4 | -25.4 | -25 | -24.7 | -25.7 | -25.4 | -24.8 |
| 2026-06-15 11:15 | -24.5 | -24 | -22.9 | -23.9 | -22.8 | -21.7 | -25.4 | -25.4 | -26.4 | -25.4 | -25 | -24.6 | -25.5 | -25.4 | -24.8 |
| 2026-06-15 11:20 | -24.8 | -24.3 | -23.5 | -24.5 | -23.5 | -22.2 | -25.8 | -25.9 | -27.3 | -25.7 | -25.4 | -25.4 | -26 | -25.7 | -25.2 |
| 2026-06-15 11:25 | -25.2 | -24.6 | -23.9 | -24.6 | -23.9 | -22.4 | -26.1 | -26.4 | -27.6 | -26 | -25.8 | -25.8 | -26.3 | -26.1 | -25.9 |
| 2026-06-15 11:30 | -24.7 | -24 | -23.1 | -24.1 | -23.2 | -21.9 | -25.5 | -25.6 | -26.8 | -25.8 | -25.2 | -24.8 | -25.7 | -25.6 | -25.2 |
| 2026-06-15 11:35 | -24.5 | -23.9 | -22.8 | -23.9 | -22.8 | -21.6 | -25.2 | -25.4 | -26.3 | -25.4 | -25.1 | -24.4 | -25.4 | -25.3 | -24.8 |
| 2026-06-15 11:40 | -25 | -24.3 | -23.2 | -24.4 | -23.3 | -22.1 | -25.8 | -25.7 | -26.9 | -25.9 | -25.4 | -25 | -25.8 | -25.7 | -25.3 |
| 2026-06-15 11:45 | -25.4 | -24.7 | -23.5 | -24.8 | -23.9 | -22.7 | -26 | -26.1 | -27.5 | -26.2 | -25.6 | -25.6 | -26.2 | -25.9 | -25.8 |
| 2026-06-15 11:50 | -24.8 | -24.2 | -23.1 | -24.1 | -23.2 | -22.2 | -25.7 | -25.5 | -26.7 | -25.6 | -25.2 | -25 | -25.8 | -25.5 | -25.2 |
| 2026-06-15 11:55 | -24.4 | -23.7 | -22.8 | -23.9 | -22.6 | -21.8 | -25.1 | -25.2 | -26 | -25.3 | -24.9 | -24.5 | -25.5 | -25.1 | -24.6 |
| 2026-06-15 12:00 | -24.7 | -24.2 | -23 | -24.1 | -23.2 | -22 | -25.5 | -25.7 | -26.8 | -25.7 | -25.2 | -25.1 | -25.9 | -25.6 | -25.2 |
| 2026-06-15 12:05 | -25.2 | -24.4 | -23.3 | -24.6 | -23.7 | -22.3 | -26 | -26.1 | -27.5 | -26.1 | -25.8 | -25.6 | -26.2 | -26 | -25.7 |
| 2026-06-15 12:10 | -24.8 | -24.3 | -23.3 | -24.4 | -23.4 | -22.1 | -25.6 | -25.9 | -26.8 | -25.8 | -25.4 | -25.3 | -25.8 | -25.6 | -25.5 |
| 2026-06-15 12:15 | -24.4 | -23.8 | -22.6 | -23.7 | -22.7 | -21.2 | -25 | -25.2 | -25.7 | -25.4 | -24.7 | -24.5 | -25.4 | -25.1 | -24.8 |
| 2026-06-15 12:20 | -24.8 | -24.2 | -23 | -24.3 | -23.2 | -21.8 | -25.4 | -25.7 | -26.4 | -25.8 | -25.1 | -25.2 | -25.8 | -25.3 | -25.2 |
| 2026-06-15 12:25 | -25.2 | -24.5 | -23.5 | -24.4 | -23.6 | -22.3 | -25.8 | -26.4 | -27.3 | -26.1 | -25.5 | -25.7 | -26 | -25.8 | -25.8 |
| 2026-06-15 12:30 | -25.1 | -24.5 | -23.6 | -24.4 | -23.7 | -22.3 | -25.8 | -26.1 | -27.4 | -26.1 | -25.4 | -25.5 | -26 | -25.7 | -25.6 |
| 2026-06-15 12:35 | -24.3 | -24 | -22.7 | -23.8 | -22.9 | -21.6 | -25.3 | -25.3 | -26.3 | -25.4 | -24.9 | -24.6 | -25.4 | -25.2 | -24.5 |
| 2026-06-15 12:40 | -24.5 | -24.1 | -22.9 | -24 | -23 | -21.7 | -25.6 | -25.5 | -26.7 | -25.7 | -25 | -25 | -25.6 | -25.3 | -25 |
| 2026-06-15 12:45 | -25.1 | -24.6 | -23.3 | -24.4 | -23.5 | -22.2 | -26 | -25.9 | -27.2 | -25.9 | -25.4 | -25.6 | -26.1 | -25.8 | -25.5 |
| 2026-06-15 12:50 | -25.2 | -24.5 | -23.4 | -24.5 | -23.6 | -22.4 | -26.1 | -26.1 | -27.5 | -26 | -25.6 | -25.6 | -26.1 | -25.9 | -25.5 |

… (230 more rows and more columns in the original file)

**Sheet: PQ-1 Loaded**

| Date/time | L01 | L02 | L03 | L04 | L05 | L06 | L07 | L08 | L09 | L10 | L11 | L12 | L13 | L14 | L15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-22 08:00 | -25 | -24.5 | -23.8 | -24.4 | -23.9 | -23 | -25.6 | -26 | -27.3 | -25.8 | -25.5 | -25.6 | -26 | -25.7 | -25.8 |
| 2026-06-22 08:05 | -24.8 | -24.3 | -23.5 | -24.2 | -23.6 | -22.8 | -25.3 | -25.7 | -26.9 | -25.7 | -25.2 | -25.4 | -25.9 | -25.5 | -25.5 |
| 2026-06-22 08:10 | -24.4 | -23.8 | -22.9 | -23.7 | -23 | -22 | -24.7 | -25.2 | -26 | -25.4 | -24.9 | -24.5 | -25.5 | -25.1 | -24.8 |
| 2026-06-22 08:15 | -24.4 | -23.8 | -23.1 | -23.7 | -22.9 | -21.9 | -24.9 | -25.3 | -25.8 | -25.3 | -24.7 | -24.3 | -25.3 | -25.1 | -24.7 |
| 2026-06-22 08:20 | -24.9 | -24.3 | -23.3 | -23.8 | -23.4 | -22.3 | -25.3 | -25.6 | -26.5 | -25.6 | -25 | -24.9 | -25.5 | -25.4 | -25.2 |
| 2026-06-22 08:25 | -25.1 | -24.5 | -23.5 | -24.3 | -23.8 | -22.8 | -25.4 | -26 | -27 | -25.7 | -25.4 | -25.5 | -26 | -25.5 | -25.5 |
| 2026-06-22 08:30 | -24.8 | -24.3 | -23.5 | -24.2 | -23.8 | -22.8 | -25.2 | -25.8 | -26.9 | -25.5 | -25.3 | -25.3 | -25.8 | -25.6 | -25.5 |
| 2026-06-22 08:35 | -24.3 | -23.8 | -22.9 | -23.7 | -23.1 | -22.1 | -24.9 | -25.3 | -25.9 | -25.1 | -24.9 | -24.5 | -25.3 | -25 | -24.8 |
| 2026-06-22 08:40 | -23.7 | -22.9 | -21.8 | -23 | -21.8 | -20.5 | -24.2 | -24.5 | -25 | -24.9 | -24.3 | -24 | -24.9 | -24.6 | -24.1 |
| 2026-06-22 08:45 | -24.3 | -23.5 | -22.7 | -23.5 | -22.7 | -21.6 | -24.8 | -25.4 | -26 | -25.3 | -25 | -24.6 | -25.4 | -25 | -24.9 |
| 2026-06-22 08:50 | -24.7 | -24 | -23.4 | -23.9 | -23.4 | -22.3 | -25.4 | -25.7 | -26.7 | -25.6 | -25.3 | -25.1 | -25.8 | -25.4 | -25.6 |
| 2026-06-22 08:55 | -24.9 | -24.4 | -23.6 | -24.2 | -23.7 | -22.7 | -25.4 | -25.8 | -27.1 | -25.6 | -25.4 | -25.5 | -25.9 | -25.4 | -25.8 |
| 2026-06-22 09:00 | -24.6 | -24.1 | -22.9 | -23.9 | -23.3 | -22.2 | -25 | -25.2 | -26.3 | -25.2 | -25.1 | -25 | -25.4 | -25 | -25.1 |
| 2026-06-22 09:05 | -24.1 | -23.7 | -22.6 | -23.5 | -22.9 | -21.8 | -24.6 | -24.9 | -25.6 | -25 | -24.6 | -24.3 | -24.7 | -24.9 | -24.5 |
| 2026-06-22 09:10 | -24.3 | -23.9 | -22.9 | -23.8 | -23.1 | -22.2 | -25 | -25.2 | -26.1 | -25.3 | -25 | -24.7 | -25.4 | -25.1 | -25.1 |
| 2026-06-22 09:15 | -24.7 | -24.3 | -23.3 | -24.3 | -23.6 | -22.5 | -25.5 | -25.7 | -26.7 | -25.5 | -25.3 | -25.3 | -25.7 | -25.4 | -25.7 |
| 2026-06-22 09:20 | -24.9 | -24.5 | -23.6 | -24.6 | -23.9 | -22.9 | -25.8 | -26.1 | -27.1 | -25.6 | -25.6 | -25.6 | -26 | -25.6 | -25.8 |
| 2026-06-22 09:25 | -24.4 | -24.1 | -23.1 | -24.1 | -23.4 | -22.5 | -25.1 | -25.5 | -26.5 | -25.5 | -25.2 | -25 | -25.6 | -25.1 | -25.3 |
| 2026-06-22 09:30 | -24.1 | -23.6 | -22.5 | -23.4 | -22.8 | -22 | -25 | -24.8 | -25.6 | -24.9 | -24.6 | -24.4 | -25.2 | -24.7 | -24.4 |
| 2026-06-22 09:35 | -24.4 | -23.9 | -23.1 | -23.7 | -23.2 | -22.5 | -25.3 | -25.3 | -26.2 | -25.3 | -24.9 | -24.6 | -25.5 | -25.2 | -24.9 |
| 2026-06-22 09:40 | -24.8 | -24.2 | -23.6 | -24.1 | -23.5 | -22.6 | -25.4 | -25.7 | -26.7 | -25.6 | -25.3 | -25.2 | -25.8 | -25.5 | -25.5 |
| 2026-06-22 09:45 | -25 | -24.5 | -23.9 | -24.4 | -23.9 | -23.1 | -25.8 | -26.1 | -27.4 | -26 | -25.5 | -25.6 | -26.1 | -25.8 | -25.9 |
| 2026-06-22 09:50 | -24.6 | -24.2 | -23.5 | -24 | -23.6 | -22.6 | -25.2 | -25.6 | -26.7 | -25.6 | -25.3 | -25 | -25.8 | -25.3 | -25.4 |
| 2026-06-22 09:55 | -23.3 | -22.6 | -21.3 | -22.4 | -21.3 | -19.6 | -24.3 | -24.3 | -24.7 | -24.6 | -24.4 | -23.8 | -24.7 | -24.1 | -24 |
| 2026-06-22 10:00 | -23.7 | -23.2 | -22.3 | -23.1 | -22.3 | -21.1 | -24.5 | -24.9 | -25.5 | -25 | -24.6 | -24.3 | -25.2 | -24.8 | -24.4 |
| 2026-06-22 10:05 | -24.2 | -23.9 | -23.1 | -23.8 | -23.1 | -21.9 | -25.2 | -25.5 | -26.3 | -25.3 | -25 | -25.1 | -25.6 | -25.3 | -25 |
| 2026-06-22 10:10 | -24.9 | -24.4 | -23.7 | -24.2 | -23.7 | -22.5 | -25.6 | -25.9 | -27.3 | -25.7 | -25.5 | -25.5 | -25.9 | -25.8 | -25.6 |
| 2026-06-22 10:15 | -24.9 | -24.3 | -23.5 | -24.1 | -23.6 | -22.4 | -25.3 | -25.8 | -26.8 | -25.6 | -25.2 | -25.3 | -25.7 | -25.4 | -25.4 |
| 2026-06-22 10:20 | -24.4 | -23.6 | -22.8 | -23.8 | -23 | -22 | -24.8 | -25.2 | -26.1 | -25.2 | -24.6 | -24.4 | -25.3 | -25 | -24.9 |
| 2026-06-22 10:25 | -24.3 | -23.8 | -22.8 | -23.7 | -23.3 | -22 | -24.8 | -25.3 | -26 | -25.1 | -24.7 | -24.4 | -25.3 | -25.1 | -24.8 |
| 2026-06-22 10:30 | -24.6 | -24 | -23.3 | -24 | -23.5 | -22.3 | -25.3 | -25.7 | -26.6 | -25.3 | -25 | -25.2 | -25.5 | -25.4 | -25 |
| 2026-06-22 10:35 | -25 | -24.6 | -23.6 | -24.3 | -23.8 | -23 | -25.6 | -26 | -27.2 | -25.7 | -25.1 | -25.5 | -26.1 | -25.9 | -25.4 |
| 2026-06-22 10:40 | -24.8 | -24.4 | -23.6 | -24.3 | -23.5 | -22.8 | -25.4 | -25.8 | -27 | -25.6 | -25.3 | -25.5 | -26 | -25.9 | -25.4 |
| 2026-06-22 10:45 | -24.3 | -24 | -23 | -23.7 | -22.8 | -22.1 | -24.9 | -25.4 | -26.1 | -25.1 | -25 | -24.8 | -25.5 | -25.1 | -24.8 |
| 2026-06-22 10:50 | -24.2 | -23.7 | -22.8 | -23.4 | -22.9 | -22 | -24.8 | -25.1 | -25.8 | -25.1 | -24.8 | -24.6 | -25.3 | -24.9 | -24.8 |
| 2026-06-22 10:55 | -24.4 | -24 | -23.3 | -23.7 | -23.3 | -22.3 | -25.2 | -25.4 | -26.5 | -25.4 | -25.1 | -25 | -25.6 | -25.1 | -25.3 |
| 2026-06-22 11:00 | -24.7 | -24.4 | -23.6 | -24 | -23.8 | -22.8 | -25.4 | -25.7 | -27.1 | -25.7 | -25.2 | -25.4 | -26 | -25.5 | -25.5 |
| 2026-06-22 11:05 | -25 | -24.6 | -23.8 | -24.2 | -23.8 | -22.9 | -25.4 | -25.8 | -27.1 | -25.6 | -25.4 | -25.5 | -25.9 | -25.6 | -25.6 |
| 2026-06-22 11:10 | -24.6 | -23.8 | -23.2 | -23.8 | -23.1 | -22.4 | -24.9 | -25.3 | -26.4 | -25.2 | -24.9 | -24.8 | -25.5 | -25.2 | -25.2 |
| 2026-06-22 11:15 | -24.1 | -23.6 | -22.7 | -23.6 | -23 | -21.9 | -24.8 | -24.8 | -25.9 | -24.9 | -24.5 | -24.4 | -25.2 | -24.9 | -24.5 |
| 2026-06-22 11:20 | -24.5 | -23.9 | -23.2 | -23.9 | -23.3 | -22.3 | -25 | -25.1 | -26.5 | -25.2 | -24.7 | -24.8 | -25.4 | -25.2 | -25 |
| 2026-06-22 11:25 | -24.1 | -23.7 | -22.6 | -23.4 | -22.6 | -21.3 | -25 | -25.2 | -26.5 | -25.4 | -24.9 | -24.9 | -25.6 | -25.2 | -24.9 |
| 2026-06-22 11:30 | -24.8 | -24.2 | -23.4 | -23.9 | -23.5 | -22.3 | -25.4 | -25.8 | -27.2 | -25.9 | -25.3 | -25.5 | -25.9 | -25.6 | -25.4 |
| 2026-06-22 11:35 | -24.5 | -24.1 | -23 | -23.6 | -23.2 | -22.1 | -25.1 | -25.3 | -26.5 | -25.3 | -24.9 | -24.9 | -25.4 | -25 | -25 |
| 2026-06-22 11:40 | -24 | -23.6 | -22.5 | -23.3 | -22.7 | -21.7 | -24.7 | -24.8 | -25.8 | -24.7 | -24.6 | -24.2 | -24.9 | -24.8 | -24.3 |
| 2026-06-22 11:45 | -24.4 | -23.8 | -22.9 | -23.9 | -23.1 | -22.4 | -25 | -25.2 | -26.4 | -25.1 | -24.8 | -24.7 | -25.2 | -25.2 | -24.9 |
| 2026-06-22 11:50 | -24.6 | -24.2 | -23.2 | -24.3 | -23.6 | -22.7 | -25.4 | -25.5 | -26.8 | -25.5 | -25.2 | -25 | -25.7 | -25.5 | -25.2 |
| 2026-06-22 11:55 | -24.8 | -24.6 | -23.6 | -24.5 | -23.9 | -23.1 | -25.7 | -26 | -27.5 | -25.7 | -25.6 | -25.6 | -26 | -25.7 | -25.5 |
| 2026-06-22 12:00 | -24.5 | -24.2 | -23.3 | -24.1 | -23.5 | -22.5 | -25.4 | -25.5 | -26.8 | -25.3 | -25.1 | -25 | -25.8 | -25.3 | -25.1 |
| 2026-06-22 12:05 | -24.1 | -23.6 | -22.7 | -23.4 | -23.1 | -21.9 | -25 | -25 | -26.1 | -24.8 | -24.6 | -24.3 | -25.1 | -24.9 | -24.7 |
| 2026-06-22 12:10 | -24.3 | -23.9 | -22.9 | -23.7 | -23.2 | -22.3 | -25 | -25.2 | -26.3 | -25.1 | -24.7 | -24.5 | -25.2 | -25.1 | -25 |
| 2026-06-22 12:15 | -24.7 | -24.1 | -23.3 | -24.1 | -23.6 | -22.8 | -25.2 | -25.6 | -26.8 | -25.5 | -25.1 | -25 | -25.7 | -25.2 | -25.3 |
| 2026-06-22 12:20 | -25 | -24.4 | -23.8 | -24.3 | -23.9 | -23 | -25.6 | -26.1 | -27.3 | -25.7 | -25.5 | -25.4 | -26 | -25.7 | -25.5 |
| 2026-06-22 12:25 | -24.6 | -24.2 | -23.6 | -24 | -23.5 | -22.7 | -25.3 | -25.8 | -26.9 | -25.5 | -25.2 | -25.2 | -25.7 | -25.5 | -25.3 |
| 2026-06-22 12:30 | -24.2 | -23.8 | -22.8 | -23.6 | -23 | -22.3 | -24.8 | -25.2 | -26.1 | -25.2 | -24.8 | -24.4 | -25.2 | -25 | -24.9 |
| 2026-06-22 12:35 | -24.1 | -23.7 | -22.8 | -23.6 | -23 | -22.1 | -24.8 | -25.2 | -26 | -25.2 | -24.7 | -24.4 | -25.3 | -25 | -24.9 |
| 2026-06-22 12:40 | -24.4 | -23.9 | -23.1 | -23.9 | -23.3 | -22.2 | -25.3 | -25.6 | -26.7 | -25.4 | -25 | -24.7 | -25.5 | -25.5 | -25.3 |
| 2026-06-22 12:45 | -24.6 | -24.2 | -23.4 | -24.2 | -24 | -22.5 | -25.5 | -26 | -27.4 | -25.8 | -25.3 | -25.3 | -25.9 | -25.7 | -25.5 |
| 2026-06-22 12:50 | -24.7 | -24.2 | -23.3 | -24.2 | -23.7 | -22.6 | -25.3 | -25.6 | -27.2 | -25.9 | -25.2 | -25.3 | -25.7 | -25.6 | -25.5 |

… (806 more rows and more columns in the original file)

**Sheet: PQ-2 Door**

| Date/time | L01 | L02 | L03 | L04 | L05 | L06 | L07 | L08 | L09 | L10 | L11 | L12 | L13 | L14 | L15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-25 09:30 | -24.4 | -23.9 | -23 | -23.8 | -23.1 | -22.2 | -25 | -25.2 | -26.2 | -25.2 | -24.9 | -24.7 | -25.4 | -25.1 | -24.9 |
| 2026-06-25 09:31 | -24.6 | -23.9 | -23.1 | -23.7 | -23.3 | -22.5 | -25 | -25.3 | -26.4 | -25.2 | -24.8 | -25 | -25.5 | -25.2 | -25 |
| 2026-06-25 09:32 | -24.6 | -24 | -23.3 | -24 | -23.3 | -22.4 | -25.3 | -25.4 | -26.4 | -25.3 | -25 | -25 | -25.7 | -25.4 | -24.9 |
| 2026-06-25 09:33 | -24.5 | -24.2 | -23.4 | -24 | -23.4 | -22.5 | -25.2 | -25.4 | -26.5 | -25.3 | -25 | -25.1 | -25.5 | -25.3 | -25.2 |
| 2026-06-25 09:34 | -24.7 | -24.3 | -23.3 | -23.8 | -23.5 | -22.5 | -25.2 | -25.5 | -26.4 | -25.3 | -25.2 | -25.2 | -25.7 | -25.5 | -25.3 |
| 2026-06-25 09:35 | -24.7 | -24.2 | -23.4 | -23.9 | -23.6 | -22.6 | -25.3 | -25.4 | -26.8 | -25.3 | -25.2 | -25.2 | -25.7 | -25.5 | -25.3 |
| 2026-06-25 09:36 | -24.9 | -24.2 | -23.4 | -24 | -23.6 | -22.7 | -25.3 | -25.7 | -27 | -25.4 | -25.1 | -25.3 | -25.7 | -25.5 | -25.3 |
| 2026-06-25 09:37 | -24.7 | -24.2 | -23.5 | -24 | -23.7 | -22.7 | -25.3 | -25.9 | -27.1 | -25.4 | -25 | -25.5 | -25.8 | -25.6 | -25.4 |
| 2026-06-25 09:38 | -24.8 | -24.4 | -23.6 | -24.1 | -23.7 | -22.9 | -25.5 | -25.9 | -27.2 | -25.4 | -25.2 | -25.4 | -25.9 | -25.5 | -25.4 |
| 2026-06-25 09:39 | -25 | -24.5 | -23.7 | -24.1 | -23.9 | -23 | -25.4 | -25.9 | -27.4 | -25.4 | -25.1 | -25.6 | -26 | -25.6 | -25.5 |
| 2026-06-25 09:40 | -25 | -24.5 | -23.8 | -24.2 | -24.1 | -22.9 | -25.5 | -26 | -27.3 | -25.5 | -25.5 | -25.7 | -26.3 | -25.7 | -25.8 |
| 2026-06-25 09:41 | -24.9 | -24.6 | -24 | -24.3 | -24.2 | -23 | -25.5 | -26 | -27.4 | -25.8 | -25.5 | -25.7 | -26 | -25.8 | -25.8 |
| 2026-06-25 09:42 | -25 | -24.5 | -24.1 | -24.4 | -23.9 | -23 | -25.7 | -26.1 | -27.6 | -25.9 | -25.6 | -25.7 | -25.9 | -25.7 | -25.7 |
| 2026-06-25 09:43 | -25.1 | -24.4 | -23.7 | -24.1 | -23.9 | -22.9 | -25.8 | -25.8 | -27.4 | -25.9 | -25.4 | -25.6 | -25.8 | -25.6 | -25.6 |
| 2026-06-25 09:44 | -25 | -24.2 | -23.6 | -24.1 | -23.9 | -22.8 | -25.6 | -25.6 | -27.1 | -25.7 | -25.4 | -25.4 | -25.8 | -25.5 | -25.5 |
| 2026-06-25 09:45 | -24.9 | -24.1 | -23.6 | -23.9 | -23.8 | -22.6 | -25.2 | -25.5 | -26.7 | -25.6 | -25.3 | -25.1 | -25.9 | -25.2 | -25.5 |
| 2026-06-25 09:46 | -24.8 | -24.2 | -23.4 | -23.9 | -23.6 | -22.6 | -25.3 | -25.5 | -26.7 | -25.5 | -25.1 | -25 | -25.8 | -25.1 | -25.1 |
| 2026-06-25 09:47 | -24.6 | -24.1 | -23.2 | -23.8 | -23.6 | -22.7 | -25.2 | -25.2 | -26.5 | -25.5 | -25.2 | -24.8 | -25.7 | -25 | -25 |
| 2026-06-25 09:48 | -24.5 | -24 | -23.1 | -23.8 | -23.5 | -22.6 | -25.1 | -25.2 | -26.2 | -25.5 | -24.9 | -24.8 | -25.7 | -25.1 | -25 |
| 2026-06-25 09:49 | -24.4 | -23.9 | -23.2 | -23.9 | -23.1 | -22.2 | -25 | -25 | -26.3 | -25.1 | -24.7 | -24.5 | -25.4 | -25.1 | -24.9 |
| 2026-06-25 09:50 | -24.4 | -23.9 | -23.1 | -23.7 | -23.1 | -22 | -24.8 | -24.9 | -26.1 | -25 | -24.7 | -24.5 | -25.4 | -24.9 | -24.7 |
| 2026-06-25 09:51 | -24.3 | -23.6 | -22.8 | -23.6 | -22.9 | -21.7 | -24.8 | -25 | -26 | -25 | -24.6 | -24.3 | -25.3 | -24.8 | -24.6 |
| 2026-06-25 09:52 | -24.2 | -23.5 | -22.6 | -23.5 | -22.8 | -21.7 | -24.7 | -24.9 | -25.9 | -25.1 | -24.6 | -24.3 | -25.4 | -25 | -24.4 |
| 2026-06-25 09:53 | -24.2 | -23.6 | -22.8 | -23.4 | -22.8 | -22 | -24.9 | -25 | -26 | -25.1 | -24.7 | -24.4 | -25.2 | -24.8 | -24.5 |
| 2026-06-25 09:54 | -24.1 | -23.6 | -22.8 | -23.6 | -23.1 | -21.9 | -24.8 | -25.1 | -26.1 | -25.2 | -24.7 | -24.5 | -25.1 | -24.9 | -24.7 |
| 2026-06-25 09:55 | -24.2 | -23.6 | -22.9 | -23.7 | -23 | -22.1 | -24.9 | -25 | -26.3 | -25.4 | -24.9 | -24.6 | -25.3 | -24.9 | -24.8 |
| 2026-06-25 09:56 | -24.2 | -23.7 | -23 | -23.7 | -23 | -22.3 | -25.1 | -25.3 | -26.3 | -25.2 | -24.8 | -24.7 | -25.3 | -25 | -24.7 |
| 2026-06-25 09:57 | -24.4 | -23.7 | -23.1 | -23.9 | -22.9 | -22.4 | -25.1 | -25 | -26.3 | -25.2 | -24.9 | -24.9 | -25.4 | -25.2 | -25 |
| 2026-06-25 09:58 | -24.5 | -23.8 | -23.4 | -24 | -23.2 | -22.4 | -25.2 | -25.3 | -26.5 | -25.2 | -24.9 | -25 | -25.4 | -25.5 | -24.9 |
| 2026-06-25 09:59 | -24.5 | -24.1 | -23.4 | -24.1 | -23.1 | -22.5 | -25.4 | -25.3 | -26.5 | -25.2 | -25 | -25 | -25.3 | -25.4 | -25.2 |
| 2026-06-25 10:00 | -24.6 | -24.3 | -23.5 | -24.1 | -23.3 | -22.5 | -25.3 | -25.5 | -26.5 | -25.4 | -25.1 | -25.2 | -25.4 | -25.4 | -25.2 |
| 2026-06-25 10:01 | -24.4 | -23.4 | -22.9 | -23.6 | -22.6 | -21.3 | -24.9 | -25.1 | -26.3 | -25.2 | -24.7 | -25 | -25.4 | -25.1 | -25 |
| 2026-06-25 10:02 | -24 | -23.2 | -22.2 | -23.3 | -22 | -20.3 | -24.8 | -24.8 | -25.9 | -25 | -24.4 | -24.8 | -25.3 | -24.9 | -24.7 |
| 2026-06-25 10:03 | -23.7 | -22.8 | -21.5 | -22.9 | -21.3 | -19.7 | -24.7 | -24.8 | -25.8 | -25.1 | -24.4 | -24.6 | -25.3 | -24.9 | -24.7 |
| 2026-06-25 10:04 | -23.5 | -22.6 | -21 | -22.7 | -20.8 | -19 | -24.5 | -24.5 | -25.5 | -25 | -24.5 | -24.4 | -25.1 | -24.7 | -24.5 |
| 2026-06-25 10:05 | -23.2 | -22.3 | -20.6 | -22.3 | -20.4 | -18.4 | -24.3 | -24.2 | -25.3 | -24.9 | -24.2 | -24.3 | -25 | -24.6 | -24.5 |
| 2026-06-25 10:06 | -23.1 | -22.2 | -20.4 | -22.1 | -20 | -17.6 | -24.1 | -24.1 | -25.1 | -24.7 | -24.3 | -24.1 | -25.1 | -24.6 | -24.4 |
| 2026-06-25 10:07 | -23.1 | -22 | -20.1 | -21.6 | -19.6 | -17 | -24 | -24 | -25.1 | -24.7 | -24.2 | -23.9 | -25.1 | -24.7 | -24.3 |
| 2026-06-25 10:08 | -22.9 | -21.7 | -19.7 | -21.3 | -19.4 | -16.6 | -23.9 | -23.8 | -24.7 | -24.7 | -24 | -23.9 | -24.9 | -24.6 | -24.2 |
| 2026-06-25 10:09 | -22.6 | -21.3 | -19.4 | -21.1 | -18.7 | -16.1 | -23.6 | -23.6 | -24.3 | -24.6 | -23.7 | -23.6 | -24.8 | -24.2 | -23.6 |
| 2026-06-25 10:10 | -22.3 | -21.2 | -19 | -20.6 | -18.3 | -15.5 | -23.5 | -23.3 | -23.9 | -24.2 | -23.7 | -23.4 | -24.4 | -24.1 | -23.4 |
| 2026-06-25 10:11 | -22.5 | -21.4 | -19.4 | -21 | -18.8 | -16.3 | -23.7 | -23.5 | -24 | -24.3 | -23.7 | -23.3 | -24.6 | -24.1 | -23.5 |
| 2026-06-25 10:12 | -22.6 | -21.7 | -19.7 | -21.4 | -19.3 | -16.8 | -23.6 | -23.7 | -24.2 | -24.3 | -23.8 | -23.4 | -24.6 | -24 | -23.7 |
| 2026-06-25 10:13 | -22.8 | -21.8 | -19.9 | -21.7 | -19.7 | -17.3 | -23.6 | -23.9 | -24.5 | -24.3 | -23.8 | -23.6 | -24.5 | -24 | -23.6 |
| 2026-06-25 10:14 | -22.9 | -21.9 | -20 | -22 | -19.9 | -17.7 | -23.7 | -24 | -24.6 | -24.4 | -23.7 | -23.6 | -24.6 | -24.1 | -23.4 |
| 2026-06-25 10:15 | -22.9 | -21.9 | -20.3 | -22.2 | -20.4 | -18.4 | -23.9 | -23.9 | -24.6 | -24.5 | -23.9 | -23.6 | -24.6 | -24.2 | -23.7 |
| 2026-06-25 10:16 | -23.1 | -22 | -20.5 | -22.4 | -20.7 | -18.8 | -24 | -24 | -24.7 | -24.4 | -24 | -23.6 | -24.6 | -24.1 | -23.8 |
| 2026-06-25 10:17 | -23.1 | -22.1 | -20.7 | -22.4 | -21 | -18.9 | -24 | -23.8 | -24.6 | -24.3 | -23.8 | -23.6 | -24.7 | -24.2 | -23.8 |
| 2026-06-25 10:18 | -23 | -22.5 | -20.9 | -22.3 | -21 | -19.1 | -23.9 | -23.8 | -24.7 | -24.6 | -24 | -23.6 | -24.7 | -24.3 | -23.7 |
| 2026-06-25 10:19 | -23.3 | -22.5 | -21.2 | -22.6 | -21.2 | -19.8 | -23.9 | -24 | -24.8 | -24.6 | -23.9 | -23.8 | -24.7 | -24.3 | -23.9 |
| 2026-06-25 10:20 | -23.3 | -22.8 | -21.6 | -22.5 | -21.4 | -19.9 | -24.1 | -24.2 | -25.1 | -25.1 | -24.2 | -23.9 | -24.7 | -24.4 | -24.1 |
| 2026-06-25 10:21 | -23.6 | -23 | -21.5 | -22.9 | -21.5 | -20.1 | -24.1 | -24.4 | -25.5 | -24.9 | -24.2 | -24.1 | -24.9 | -24.5 | -24.3 |
| 2026-06-25 10:22 | -23.8 | -23 | -21.9 | -22.9 | -21.9 | -20.4 | -24.3 | -24.5 | -25.7 | -24.7 | -24.4 | -24.3 | -25 | -24.8 | -24.2 |
| 2026-06-25 10:23 | -23.9 | -23.1 | -22.2 | -22.9 | -22.1 | -20.7 | -24.6 | -24.7 | -25.7 | -24.9 | -24.6 | -24.4 | -25 | -24.9 | -24.4 |
| 2026-06-25 10:24 | -23.9 | -23.2 | -22.5 | -23.1 | -22.4 | -21 | -24.7 | -24.8 | -25.9 | -25.1 | -24.8 | -24.4 | -25.2 | -25 | -24.7 |
| 2026-06-25 10:25 | -24.3 | -23.4 | -22.5 | -23.2 | -22.5 | -21.3 | -24.9 | -25.1 | -25.9 | -25.2 | -24.9 | -24.6 | -25.3 | -25.1 | -24.8 |
| 2026-06-25 10:26 | -24.5 | -23.7 | -22.7 | -23.4 | -22.8 | -21.5 | -24.9 | -25.3 | -26.1 | -25.3 | -25 | -24.6 | -25.4 | -25.2 | -24.8 |
| 2026-06-25 10:27 | -24.6 | -23.9 | -22.8 | -23.6 | -22.8 | -21.7 | -25 | -25.4 | -26.3 | -25.3 | -25.1 | -24.9 | -25.5 | -25.2 | -25.1 |
| 2026-06-25 10:28 | -24.7 | -23.9 | -22.8 | -23.8 | -22.9 | -22 | -25 | -25.5 | -26.5 | -25.4 | -25.1 | -25 | -25.5 | -25.1 | -25.3 |

… (62 more rows and more columns in the original file)

**Sheet: PQ-3 Power loss**

| Date/time | L01 | L02 | L03 | L04 | L05 | L06 | L07 | L08 | L09 | L10 | L11 | L12 | L13 | L14 | L15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-26 07:30 | -24.3 | -23.8 | -23 | -23.7 | -23.1 | -22.2 | -24.9 | -25.2 | -26.1 | -25.1 | -24.8 | -24.6 | -25.3 | -25 | -24.8 |
| 2026-06-26 07:35 | -24.3 | -23.8 | -22.9 | -23.6 | -23 | -22.3 | -24.8 | -25.2 | -25.9 | -25.2 | -24.8 | -24.6 | -25.3 | -25 | -24.7 |
| 2026-06-26 07:40 | -24.7 | -24.2 | -23.3 | -23.9 | -23.4 | -22.8 | -25.1 | -25.6 | -26.4 | -25.7 | -25.1 | -25 | -25.7 | -25.4 | -25.2 |
| 2026-06-26 07:45 | -24.7 | -24.4 | -23.7 | -24.3 | -23.8 | -23.1 | -25.4 | -25.8 | -27.2 | -25.9 | -25.4 | -25.3 | -25.9 | -25.6 | -25.7 |
| 2026-06-26 07:50 | -24.9 | -24.3 | -23.6 | -24.3 | -24 | -23 | -25.3 | -25.8 | -27 | -26 | -25.3 | -25.3 | -25.8 | -25.4 | -25.5 |
| 2026-06-26 07:55 | -24.4 | -23.9 | -23 | -23.9 | -23.4 | -22.3 | -25 | -25.2 | -26.4 | -25.4 | -24.9 | -24.8 | -25.4 | -25 | -25 |
| 2026-06-26 08:00 | -24.2 | -23.8 | -22.9 | -23.5 | -23.3 | -22 | -24.9 | -25.1 | -26 | -25 | -24.8 | -24.6 | -25.4 | -24.8 | -24.6 |
| 2026-06-26 08:05 | -23.9 | -23.3 | -22.3 | -23.1 | -22.4 | -21.7 | -24.5 | -24.4 | -25.4 | -24.6 | -24.4 | -24 | -24.9 | -24.4 | -24.2 |
| 2026-06-26 08:10 | -23.5 | -22.8 | -21.9 | -22.8 | -22 | -21 | -24.1 | -24.3 | -25 | -24.3 | -24.1 | -23.6 | -24.5 | -24 | -23.8 |
| 2026-06-26 08:15 | -23.4 | -22.6 | -21.5 | -22.5 | -21.7 | -20.5 | -23.7 | -23.8 | -24.7 | -24.1 | -23.7 | -23.1 | -24.1 | -23.6 | -23.2 |
| 2026-06-26 08:20 | -23.1 | -22.2 | -21.2 | -22.2 | -21.4 | -19.9 | -23.5 | -23.5 | -24.1 | -23.7 | -23.5 | -22.7 | -23.9 | -23.4 | -22.8 |
| 2026-06-26 08:25 | -22.8 | -21.9 | -20.8 | -21.8 | -20.9 | -19.4 | -23.4 | -23.3 | -23.8 | -23.5 | -23 | -22.3 | -23.8 | -23.2 | -22.4 |
| 2026-06-26 08:30 | -22.3 | -21.8 | -20.3 | -21.4 | -20.6 | -19.3 | -23.2 | -23 | -23.4 | -23.2 | -22.8 | -21.9 | -23.5 | -23.1 | -22.2 |
| 2026-06-26 08:35 | -22.2 | -21.5 | -20 | -21.5 | -20.3 | -18.8 | -22.9 | -22.6 | -23.1 | -22.9 | -22.4 | -21.4 | -23.1 | -22.6 | -21.9 |
| 2026-06-26 08:40 | -21.9 | -21.3 | -19.8 | -21.2 | -19.9 | -18.4 | -22.8 | -22.5 | -22.8 | -22.7 | -22.2 | -21.1 | -23 | -22.3 | -21.4 |
| 2026-06-26 08:45 | -22 | -21 | -19.5 | -21 | -19.8 | -18.2 | -22.6 | -22.2 | -22.6 | -22.7 | -21.9 | -21.2 | -22.8 | -21.9 | -21.1 |
| 2026-06-26 08:50 | -21.9 | -20.7 | -19.2 | -20.8 | -19.6 | -17.8 | -22.5 | -22.1 | -22.2 | -22.6 | -22 | -20.7 | -22.6 | -21.8 | -21 |
| 2026-06-26 08:55 | -21.5 | -20.5 | -19.1 | -20.8 | -19.4 | -17.8 | -22.2 | -22.1 | -22 | -22.3 | -21.6 | -20.7 | -22.6 | -21.7 | -20.7 |
| 2026-06-26 09:00 | -21.5 | -20.3 | -18.7 | -20.6 | -19.1 | -17.5 | -22 | -21.9 | -22 | -22.3 | -21.3 | -20.3 | -22.4 | -21.6 | -20.5 |
| 2026-06-26 09:05 | -21.3 | -20.3 | -18.5 | -20.5 | -18.9 | -17.4 | -22.1 | -21.6 | -21.7 | -22 | -21 | -20.1 | -22.2 | -21.5 | -20.3 |
| 2026-06-26 09:10 | -21.1 | -20.1 | -18.4 | -20.2 | -18.8 | -17 | -22 | -21.6 | -21.6 | -22.1 | -21 | -20 | -22 | -21.3 | -20.2 |
| 2026-06-26 09:15 | -21.2 | -19.9 | -18 | -20.2 | -18.6 | -16.8 | -21.8 | -21.4 | -21.5 | -21.8 | -20.9 | -19.8 | -22 | -21.1 | -19.9 |
| 2026-06-26 09:20 | -21.1 | -19.6 | -17.8 | -20.2 | -18.6 | -16.7 | -21.7 | -21.2 | -21.2 | -21.9 | -20.6 | -19.7 | -21.9 | -20.9 | -19.8 |
| 2026-06-26 09:25 | -20.9 | -19.6 | -17.9 | -20 | -18.5 | -16.6 | -21.6 | -21.2 | -21.1 | -21.8 | -20.6 | -19.7 | -21.8 | -20.7 | -19.9 |
| 2026-06-26 09:30 | -20.9 | -19.5 | -17.9 | -19.9 | -18.3 | -16.5 | -21.5 | -21.1 | -21 | -21.5 | -20.4 | -19.6 | -21.7 | -20.7 | -19.5 |
| 2026-06-26 09:35 | -20.8 | -19.4 | -17.8 | -19.8 | -18.2 | -16.3 | -21.5 | -21 | -21 | -21.5 | -20.4 | -19.5 | -21.5 | -20.9 | -19.3 |
| 2026-06-26 09:40 | -20.7 | -19.2 | -17.6 | -19.6 | -18.4 | -16.2 | -21.3 | -20.9 | -20.7 | -21.5 | -20.4 | -19.2 | -21.3 | -20.6 | -19.3 |
| 2026-06-26 09:45 | -20.6 | -19.1 | -17.4 | -19.7 | -18.2 | -16.1 | -21.3 | -20.8 | -20.5 | -21.3 | -20.4 | -19.1 | -21.3 | -20.7 | -19.1 |
| 2026-06-26 09:50 | -20.5 | -19.2 | -17.5 | -19.7 | -18.1 | -16 | -21.4 | -20.7 | -20.5 | -21.3 | -20.2 | -18.9 | -21.5 | -20.4 | -19.1 |
| 2026-06-26 09:55 | -20.4 | -19 | -17.3 | -19.5 | -17.9 | -15.9 | -21.3 | -20.6 | -20.5 | -21.1 | -20.2 | -18.7 | -21.5 | -20.3 | -19 |
| 2026-06-26 10:00 | -20.2 | -19 | -17.4 | -19.3 | -17.8 | -15.8 | -21.1 | -20.6 | -20.2 | -21.2 | -19.9 | -18.6 | -21.4 | -20.3 | -19 |
| 2026-06-26 10:05 | -20 | -18.9 | -17.1 | -19.1 | -17.6 | -15.7 | -20.9 | -20.4 | -20.1 | -20.8 | -19.8 | -18.6 | -21.3 | -20.2 | -19 |
| 2026-06-26 10:10 | -20.1 | -18.8 | -16.9 | -19.1 | -17.5 | -15.8 | -21 | -20.5 | -19.8 | -20.9 | -19.9 | -18.6 | -21.4 | -19.8 | -18.7 |
| 2026-06-26 10:15 | -20.1 | -18.7 | -17.1 | -18.9 | -17.4 | -15.4 | -20.8 | -20.4 | -20 | -20.8 | -19.8 | -18.5 | -21.2 | -19.9 | -18.6 |
| 2026-06-26 10:20 | -19.9 | -18.6 | -16.9 | -19 | -17.4 | -15.4 | -20.8 | -20.2 | -20 | -20.7 | -19.8 | -18.3 | -20.9 | -19.7 | -18.5 |
| 2026-06-26 10:25 | -19.9 | -18.7 | -16.8 | -18.8 | -17.2 | -15.4 | -20.6 | -20.1 | -20 | -20.8 | -19.7 | -18.1 | -20.9 | -19.8 | -18.5 |
| 2026-06-26 10:30 | -19.8 | -18.5 | -16.7 | -18.6 | -17.3 | -15.3 | -20.6 | -20.1 | -19.7 | -20.6 | -19.6 | -18.1 | -20.8 | -19.7 | -18.2 |
| 2026-06-26 10:35 | -19.9 | -18.4 | -16.6 | -18.7 | -17.2 | -15.3 | -20.5 | -19.9 | -19.7 | -20.6 | -19.6 | -18.2 | -20.8 | -19.8 | -18.2 |
| 2026-06-26 10:40 | -19.7 | -18.4 | -16.5 | -18.7 | -17.2 | -15.2 | -20.3 | -19.9 | -19.7 | -20.7 | -19.5 | -18.2 | -20.7 | -19.6 | -18 |
| 2026-06-26 10:45 | -19.6 | -18.3 | -16.4 | -18.7 | -17 | -15 | -20.4 | -19.8 | -19.5 | -20.5 | -19.3 | -17.9 | -20.7 | -19.5 | -17.9 |
| 2026-06-26 10:50 | -19.8 | -18.1 | -16.4 | -18.6 | -17 | -14.8 | -20.7 | -19.9 | -19.3 | -20.6 | -19.2 | -17.9 | -20.7 | -19.4 | -17.9 |
| 2026-06-26 10:55 | -19.6 | -18 | -16.2 | -18.6 | -16.8 | -14.8 | -20.7 | -19.9 | -19.1 | -20.3 | -19.2 | -17.7 | -20.7 | -19.3 | -17.9 |
| 2026-06-26 11:00 | -19.5 | -17.9 | -16.1 | -18.5 | -17 | -14.6 | -20.7 | -19.9 | -19.1 | -20.4 | -19.1 | -17.6 | -20.8 | -19.4 | -17.8 |
| 2026-06-26 11:05 | -19.5 | -17.9 | -16.3 | -18.3 | -16.8 | -14.6 | -20.5 | -19.8 | -19 | -20.3 | -18.9 | -17.5 | -20.5 | -19.5 | -17.8 |
| 2026-06-26 11:10 | -19.6 | -18 | -16 | -18.3 | -16.9 | -14.6 | -20.5 | -19.7 | -19 | -20.5 | -18.8 | -17.4 | -20.4 | -19.3 | -17.6 |
| 2026-06-26 11:15 | -19.5 | -18 | -16 | -18.4 | -16.7 | -14.5 | -20.2 | -19.7 | -19.1 | -20.3 | -18.9 | -17.3 | -20.4 | -19.3 | -17.7 |
| 2026-06-26 11:20 | -19.4 | -17.7 | -16 | -18.5 | -16.5 | -14.4 | -20.1 | -19.6 | -19.1 | -20 | -18.8 | -17.3 | -20.4 | -19.1 | -17.5 |
| 2026-06-26 11:25 | -19.3 | -17.6 | -15.9 | -18.2 | -16.5 | -14.4 | -20 | -19.4 | -19.1 | -20.1 | -18.8 | -17.4 | -20.4 | -19.2 | -17.4 |
| 2026-06-26 11:30 | -19.4 | -17.7 | -15.8 | -18.1 | -16.5 | -14.4 | -20 | -19.5 | -18.9 | -20 | -18.8 | -17.2 | -20.4 | -19.1 | -17.2 |
| 2026-06-26 11:35 | -19.3 | -17.5 | -15.6 | -17.9 | -16.6 | -14.2 | -20.1 | -19.4 | -18.7 | -19.9 | -18.8 | -17.2 | -20.2 | -19.1 | -17.1 |
| 2026-06-26 11:40 | -19.1 | -17.6 | -15.4 | -17.7 | -16.5 | -14 | -19.7 | -19.3 | -18.8 | -19.9 | -18.6 | -17.1 | -20.2 | -19 | -17.2 |
| 2026-06-26 11:45 | -19 | -17.5 | -15.5 | -17.8 | -16.4 | -14 | -19.6 | -19.1 | -18.7 | -19.7 | -18.5 | -17.1 | -20.2 | -18.8 | -17.1 |
| 2026-06-26 11:50 | -19 | -17.4 | -15.5 | -17.8 | -16.2 | -14.1 | -19.5 | -19 | -18.5 | -19.6 | -18.4 | -17.2 | -20.2 | -18.8 | -17.1 |
| 2026-06-26 11:55 | -18.9 | -17.2 | -15.3 | -17.9 | -16.2 | -13.9 | -19.6 | -19 | -18.3 | -19.7 | -18.2 | -17 | -20 | -18.7 | -17.1 |
| 2026-06-26 12:00 | -18.8 | -17.4 | -15.3 | -17.7 | -16.1 | -13.8 | -19.7 | -19 | -18.2 | -19.7 | -18.4 | -16.8 | -20 | -18.7 | -17.1 |
| 2026-06-26 12:05 | -18.6 | -17.4 | -15.3 | -17.9 | -16.1 | -13.8 | -19.7 | -18.9 | -18.3 | -19.9 | -18.5 | -16.4 | -19.8 | -18.8 | -16.9 |
| 2026-06-26 12:10 | -18.7 | -17.5 | -15.4 | -17.8 | -16 | -13.9 | -19.5 | -19 | -18.2 | -19.6 | -18.4 | -16.7 | -19.8 | -18.6 | -17.1 |
| 2026-06-26 12:15 | -18.7 | -17.4 | -15.1 | -17.8 | -15.9 | -13.5 | -19.3 | -18.8 | -18.3 | -19.5 | -18.2 | -16.5 | -19.7 | -18.6 | -16.8 |
| 2026-06-26 12:20 | -18.7 | -17.4 | -15 | -17.8 | -15.7 | -13.4 | -19.4 | -18.7 | -17.9 | -19.5 | -18 | -16.4 | -19.7 | -18.5 | -16.7 |

… (57 more rows and more columns in the original file)

## WF-03\_validation\_run\_log.pdf

[Open the file](inputs/WF-03_validation_run_log.pdf) · PDF, 37 KB

```
--- page 1 of 2 ---
Paris Pike Biologics, Inc.   Lexington, Kentucky
Logbook VLB-12, pages 41–43
Page 1
Validation Run Log: WF-03 Qualification, VP-26-014
Kept by T. Bergstrom, Validation Technician. All dates 2026, local time.
Date
Time
Entry
12 Jun
16:30
Loggers L01–L17 placed per WF03-LAY-02. Freezer empty, setpoint −25.0 °C, door closed.
15 Jun
08:00
OQ-2 empty mapping started. Closed more than 60 h. Door tagged, no entry.
16 Jun
08:00
OQ-2 ended. Quick look in LoggerLink: warmest L06, coldest L09. P1 goes to L06, P3 to L09.
18 Jun
09:00–11:30
Loaded 48 crates, 576 bags rejected plasma (lots R-2207, R-2209, R-2214), already frozen. 12
crates per bay, floor pallet position empty. P1, P2, P3 placed. Top of load 2.05 m, 150 mm below
the evaporator fan line.
22 Jun
08:00
PQ-1 loaded mapping started. Load in place 92 h.
23 Jun
10:12–10:34
Door held open by a pallet jack while receiving moved saline cartons through Room 112. Found by
me at 10:34, door closed. Door-ajar sounder was going, not heard from the dock. Jack left there by
receiving (A. Cox). Reported to QA, DEV-26-031. Mapping left running.
25 Jun
08:00
PQ-1 ended.
25 Jun
09:30
PQ-2 recording at 1 min. Door opened fully 10:00, closed 10:10. Strip curtain in place. Recording
stopped 11:30.
26 Jun
07:30
PQ-3 recording at 5 min. Door closed and tagged.
26 Jun
08:00
A. Black opened breaker 14, panel LP-2. Fans and compressor off.
26 Jun
14:35
P1 at −17.9 °C on the 14:30 reading. Breaker closed 14:35. Unit restarted unaided.
26 Jun
17:05
Recording stopped. 06:00 defrost had run before the test. The controller skipped 14:00 (power off)
and did not run a make-up defrost before 17:05.
26 Jun
17:30
Loggers and simulators recovered. Sent to QC for after-use check.
30 Jun
11:00
Data exported. L11 out of limit on after-use check per W. Nakamura, DEV-26-033.
Door openings during PQ-1 (22–25 Jun)
Date
Opened
Open for
Reason
Mon 22 Jun
08:35
2 min
Crate check
Mon 22 Jun
09:50
3 min
Crates moved in bay 2
Mon 22 Jun
11:20
2 min
Bag count
Mon 22 Jun
13:10
3 min
Crates moved in bay 1
Mon 22 Jun
15:25
2 min
Bag count
Mon 22 Jun
16:40
1 min
Visual check
Tue 23 Jun
08:20
2 min
Crate check
Tue 23 Jun
10:12
22 min
Receiving, see DEV-26-031
Tue 23 Jun
11:35
2 min
Bag count
Tue 23 Jun
13:05
2 min
Crates moved in bay 1
Tue 23 Jun
15:30
3 min
Bag count
Tue 23 Jun
16:45
2 min
Visual check
Wed 24 Jun
08:25
2 min
Crate check

--- page 2 of 2 ---
Paris Pike Biologics, Inc.   Lexington, Kentucky
Logbook VLB-12, pages 41–43
Page 2
Date
Opened
Open for
Reason
Wed 24 Jun
09:40
2 min
Crates moved in bay 2
Wed 24 Jun
11:10
3 min
Bag count
Wed 24 Jun
13:15
1 min
Crates moved in bay 1
Wed 24 Jun
15:20
2 min
Bag count
Wed 24 Jun
16:35
2 min
Visual check
No entry between 17:00 and 08:00 on any night.
```

## WF03-LAY-02\_logger\_positions.pdf

[Open the file](inputs/WF03-LAY-02_logger_positions.pdf) · PDF, 45 KB

```
Door
0.86 m
Bay 1
Bay 2
Bay 3
Bay 4
Floor pallet
Evaporator (ceiling)
FL
L01 L02 L03
FR
L04 L05 L06
C
L07 L08 L09
RL
L10 L11 L12
RR
L13 L14 L15
TE-WF03 probe and L16
rear wall, 1.5 m
L17 (Room 112)
3.05 m inside
2.44 m inside width
Plan
Door (front wall)
Evap.
air
Low 0.3 m
Mid 1.2 m
High 2.1 m
L01 / L04
L02 / L05
L03 / L06
L07
L08
L09
L10 / L13
L11 / L14
L12 / L15
TE-WF03 / L16
Side section, front to rear
Paris Pike Biologics, Inc.
Lexington, Kentucky
Walk-in freezer WF-03
Logger positions for VP-26-014
Drawing WF03-LAY-02 Rev. A
Drawn T. Bergstrom, 28 May 2026
Dimensions in metres
Not to scale  Sheet 1 of 1
```
