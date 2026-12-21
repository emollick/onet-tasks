# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DC4\_E-603\_Circuit\_Current\_Schedule.xlsx

[Open the file](output/DC4_E-603_Circuit_Current_Schedule.xlsx) · Excel workbook, 46 KB

**Sheet: Summary**

| E-603   CIRCUIT CURRENT SCHEDULE: SUMMARY |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cedar Prairie Cold Logistics, Distribution Center No. 4, 4410 Mountain Creek Pkwy, Dallas, TX 75211   \|   Permit EL-2604-11872   \|   Job 25-1187   \|   Brannock Roofing &amp; Energy   \|   Based on Rev 2, 07/08/2026 |   |   |   |   |   |   |   |   |   |   |   |   |
| RESULT |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuits scheduled |   |   | Conductors OK |   | Conductors SHORT |   | Inverter inputs checked |   | Inverter inputs over a limit |   |   |   |
| 78 |   |   | 66 |   | 12 |   | 29 |   | 0 |   |   |   |
| CONDUCTORS THAT COME UP SHORT AT THE REV 2 SIZES, AND THE SMALLEST SIZE THAT WORKS (same number of conductors in the raceway) |   |   |   |   |   |   |   |   |   |   |   |   |
| Circuits | Raceway | CCC in raceway | Rev 2 size | Maximum circuit current (A) | Minimum ampacity, 690.8(B)(1) (A) | Rev 2 size: 75 °C table (A) | Rev 2 size: ampacity as run (A) | Why it is short | CHANGE TO | New size: 75 °C table (A) | New size: ampacity as run (A) | Status on DC Circuits page now |
| S4A-1 to S4C-2 (6 strings) | C4-1 | 12 | #10 AWG | 19.875 | 24.8438 | 35 | 18.2 | As run 18.20 A is below the 19.88 A maximum current | #8 AWG | 50 | 25.025 | SHORT |
| S4D-1 to S4F-1 (5 strings) | C4-2 | 10 | #10 AWG | 19.875 | 24.8438 | 35 | 18.2 | As run 18.20 A is below the 19.88 A maximum current | #8 AWG | 50 | 25.025 | SHORT |
| PVO-5 | PVO-5 | 2 | 2/0 AWG | 159 | 198.75 | 175 | 175 | 75 °C table 175 A is below the 198.75 A minimum | 3/0 AWG | 200 | 200 | SHORT |
| ANSWERS TO PLAN REVIEW COMMENTS, CYCLE 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Answer |   |   |   |   |   |   |   |   |   | Where |   |
| E-4 | Operating current, maximum circuit current under 690.8(A) and minimum conductor ampacity under 690.8(B) are given for every PV string, combined dc circuit, inverter output circuit and ac feeder through to the connection at the main switchboard. The basis is shown beside each value. DC currents use … |   |   |   |   |   |   |   |   |   | DC Circuits, AC Circuits, Basis and Tables |   |
| E-5 | Every conductor is checked twice: before factors at the 75 °C terminals, and with ambient and raceway factors applied. At the Rev 2 sizes, the 11 strings of array 4 and circuit PVO-5 come up short. The sizes that work are in the table above. All other dc conductors and all ac conductors carry their … |   |   |   |   |   |   |   |   |   | DC Circuits, AC Circuits, table above |   |
| E-6 | Every inverter input is within its limits. Highest values: HP-100 MPPT: 30.10 A operating (limit 32), 39.75 A maximum (limit 45). HP-65S: 120.40 A operating (limit 130), 159.00 A maximum (limit 180). LX-30 string input: 16.77 A operating (limit 20), 18.00 A maximum (limit 20). |   |   |   |   |   |   |   |   |   | Inverter Inputs |   |
| NOTES FOR THE DRAWING CHANGES |   |   |   |   |   |   |   |   |   |   |   |   |
| Array 4 raceway fill | #8 is the largest conductor the HP-100 dc terminals accept (#12 to #8). Check fill before keeping the 1-1/2 in. EMT: at 40 percent fill with one #10 THWN-2 ground, C4-1 (12 conductors) takes #8 PV wire up to about 0.29 in. outside diameter and C4-2 (10 conductors) up to about 0.31 in. The cable … |   |   |   |   |   |   |   |   |   |   |   |
| Array 4, another way | #10 also works if array 4 is run in three raceways of 4, 4 and 3 strings (8, 8 and 6 conductors), the same arrangement as arrays 1 to 3. This is a raceway change, so it is the engineer's choice. To test it, retag column H on the DC Circuits page. |   |   |   |   |   |   |   |   |   |   |   |
| PVO-5 terminals | 3/0 is within the HP-65S dc terminal range (#2 AWG to 250 kcmil). The CB-5 output lug range is not in the package and needs to be confirmed for 3/0. |   |   |   |   |   |   |   |   |   |   |   |
| PVO-6 margin | 2/0 passes with 1.1 A to spare (173.91 A needed, 175 A at the 75 °C terminals). The spare position in CB-6 cannot be used later without a larger PVO-6 conductor. |   |   |   |   |   |   |   |   |   |   |   |
| SCOPE |   |   |   |   |   |   |   |   |   |   |   |   |
| Breakers, fuses and disconnects were reviewed at Rev 2 and are not rechecked here. Voltage drop and string voltage are not part of this schedule. |   |   |   |   |   |   |   |   |   |   |   |   |
| Prepared by: |   |   | Checked by: |   |   |   | Date: |   |   |   |   |   |

**Sheet: DC Circuits**

| E-603   CIRCUIT CURRENT SCHEDULE: DC CIRCUITS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cedar Prairie Cold Logistics, Distribution Center No. 4, 4410 Mountain Creek Pkwy, Dallas, TX 75211   \|   Permit EL-2604-11872   \|   Job 25-1187   \|   Brannock Roofing &amp; Energy   \|   Based on Rev 2, 07/08/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CIRCUIT AND CONDUCTOR, Rev 2 schedule |   |   |   |   |   |   |   |   |   | OPERATING CURRENT |   | MAXIMUM CIRCUIT CURRENT 690.8(A)(1) |   | MINIMUM CONDUCTOR AMPACITY<br>690.8(B)(1) |   |
| Circuit tag | Type | From | To | Modules in series | Strings in parallel | Copper PV wire size | Raceway | EMT | CCC in raceway | A | How | A | How | A | How |
| S1A-1 | PV string | Array 1 | INV-1 MPPT A | 17 | 1 | #10 AWG | C1-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1A-2 | PV string | Array 1 | INV-1 MPPT A | 17 | 1 | #10 AWG | C1-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1B-1 | PV string | Array 1 | INV-1 MPPT B | 17 | 1 | #10 AWG | C1-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1B-2 | PV string | Array 1 | INV-1 MPPT B | 17 | 1 | #10 AWG | C1-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1C-1 | PV string | Array 1 | INV-1 MPPT C | 17 | 1 | #10 AWG | C1-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1C-2 | PV string | Array 1 | INV-1 MPPT C | 17 | 1 | #10 AWG | C1-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1D-1 | PV string | Array 1 | INV-1 MPPT D | 17 | 1 | #10 AWG | C1-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1D-2 | PV string | Array 1 | INV-1 MPPT D | 17 | 1 | #10 AWG | C1-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1E-1 | PV string | Array 1 | INV-1 MPPT E | 17 | 1 | #10 AWG | C1-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1E-2 | PV string | Array 1 | INV-1 MPPT E | 17 | 1 | #10 AWG | C1-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1F-1 | PV string | Array 1 | INV-1 MPPT F | 17 | 1 | #10 AWG | C1-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S1F-2 | PV string | Array 1 | INV-1 MPPT F | 17 | 1 | #10 AWG | C1-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2A-1 | PV string | Array 2 | INV-2 MPPT A | 17 | 1 | #10 AWG | C2-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2A-2 | PV string | Array 2 | INV-2 MPPT A | 17 | 1 | #10 AWG | C2-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2B-1 | PV string | Array 2 | INV-2 MPPT B | 17 | 1 | #10 AWG | C2-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2B-2 | PV string | Array 2 | INV-2 MPPT B | 17 | 1 | #10 AWG | C2-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2C-1 | PV string | Array 2 | INV-2 MPPT C | 17 | 1 | #10 AWG | C2-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2C-2 | PV string | Array 2 | INV-2 MPPT C | 17 | 1 | #10 AWG | C2-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2D-1 | PV string | Array 2 | INV-2 MPPT D | 17 | 1 | #10 AWG | C2-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2D-2 | PV string | Array 2 | INV-2 MPPT D | 17 | 1 | #10 AWG | C2-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2E-1 | PV string | Array 2 | INV-2 MPPT E | 17 | 1 | #10 AWG | C2-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2E-2 | PV string | Array 2 | INV-2 MPPT E | 17 | 1 | #10 AWG | C2-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2F-1 | PV string | Array 2 | INV-2 MPPT F | 17 | 1 | #10 AWG | C2-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S2F-2 | PV string | Array 2 | INV-2 MPPT F | 17 | 1 | #10 AWG | C2-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3A-1 | PV string | Array 3 | INV-3 MPPT A | 17 | 1 | #10 AWG | C3-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3A-2 | PV string | Array 3 | INV-3 MPPT A | 17 | 1 | #10 AWG | C3-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3B-1 | PV string | Array 3 | INV-3 MPPT B | 17 | 1 | #10 AWG | C3-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3B-2 | PV string | Array 3 | INV-3 MPPT B | 17 | 1 | #10 AWG | C3-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3C-1 | PV string | Array 3 | INV-3 MPPT C | 17 | 1 | #10 AWG | C3-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3C-2 | PV string | Array 3 | INV-3 MPPT C | 17 | 1 | #10 AWG | C3-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3D-1 | PV string | Array 3 | INV-3 MPPT D | 17 | 1 | #10 AWG | C3-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3D-2 | PV string | Array 3 | INV-3 MPPT D | 17 | 1 | #10 AWG | C3-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3E-1 | PV string | Array 3 | INV-3 MPPT E | 17 | 1 | #10 AWG | C3-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3E-2 | PV string | Array 3 | INV-3 MPPT E | 17 | 1 | #10 AWG | C3-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3F-1 | PV string | Array 3 | INV-3 MPPT F | 16 | 1 | #10 AWG | C3-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S3F-2 | PV string | Array 3 | INV-3 MPPT F | 16 | 1 | #10 AWG | C3-3 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4A-1 | PV string | Array 4 | INV-4 MPPT A | 17 | 1 | #10 AWG | C4-1 | 1-1/2" | 12 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4A-2 | PV string | Array 4 | INV-4 MPPT A | 17 | 1 | #10 AWG | C4-1 | 1-1/2" | 12 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4B-1 | PV string | Array 4 | INV-4 MPPT B | 17 | 1 | #10 AWG | C4-1 | 1-1/2" | 12 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4B-2 | PV string | Array 4 | INV-4 MPPT B | 17 | 1 | #10 AWG | C4-1 | 1-1/2" | 12 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4C-1 | PV string | Array 4 | INV-4 MPPT C | 17 | 1 | #10 AWG | C4-1 | 1-1/2" | 12 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4C-2 | PV string | Array 4 | INV-4 MPPT C | 17 | 1 | #10 AWG | C4-1 | 1-1/2" | 12 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4D-1 | PV string | Array 4 | INV-4 MPPT D | 17 | 1 | #10 AWG | C4-2 | 1-1/2" | 10 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4D-2 | PV string | Array 4 | INV-4 MPPT D | 17 | 1 | #10 AWG | C4-2 | 1-1/2" | 10 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4E-1 | PV string | Array 4 | INV-4 MPPT E | 17 | 1 | #10 AWG | C4-2 | 1-1/2" | 10 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4E-2 | PV string | Array 4 | INV-4 MPPT E | 17 | 1 | #10 AWG | C4-2 | 1-1/2" | 10 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S4F-1 | PV string | Array 4 | INV-4 MPPT F | 17 | 1 | #10 AWG | C4-2 | 1-1/2" | 10 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-1 | PV string | Array 5 | CB-5 pos. 1 | 17 | 1 | #10 AWG | C5-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-2 | PV string | Array 5 | CB-5 pos. 2 | 17 | 1 | #10 AWG | C5-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-3 | PV string | Array 5 | CB-5 pos. 3 | 17 | 1 | #10 AWG | C5-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-4 | PV string | Array 5 | CB-5 pos. 4 | 17 | 1 | #10 AWG | C5-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-5 | PV string | Array 5 | CB-5 pos. 5 | 17 | 1 | #10 AWG | C5-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-6 | PV string | Array 5 | CB-5 pos. 6 | 17 | 1 | #10 AWG | C5-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-7 | PV string | Array 5 | CB-5 pos. 7 | 17 | 1 | #10 AWG | C5-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S5-8 | PV string | Array 5 | CB-5 pos. 8 | 17 | 1 | #10 AWG | C5-2 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |
| S6-1 | PV string | Array 6 | CB-6 pos. 1 | 17 | 1 | #10 AWG | C6-1 | 1-1/4" | 8 | 15.05 | 1 × Imp 15.05 | 19.875 | 1 × Isc 15.90 × 1.25 | 24.8438 | 19.88 × 1.25 |

… (14 more rows and more columns in the original file)

**Sheet: AC Circuits**

| E-603   CIRCUIT CURRENT SCHEDULE: AC CIRCUITS, 480Y/277 V |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cedar Prairie Cold Logistics, Distribution Center No. 4, 4410 Mountain Creek Pkwy, Dallas, TX 75211   \|   Permit EL-2604-11872   \|   Job 25-1187   \|   Brannock Roofing &amp; Energy   \|   Based on Rev 2, 07/08/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CIRCUIT AND CONDUCTOR, Rev 2 schedule |   |   |   |   |   |   |   |   |   |   | OPERATING CURRENT |   | MAXIMUM CIRCUIT CURRENT 690.8(A)(1) |   | MINIMUM CONDUCTOR AMPACITY<br>690.8(B)(1) |
| Circuit tag | Type | From | To | Inverter model or circuits carried | Parallel sets | Size | Material | Insulation | EMT, each set | CCC per raceway | A | How | A | How | A |
| IO-1 | Inverter output | INV-1 | ACC-1 | HP-100-US480 | 1 | 2/0 AWG | Cu | THWN-2 | 2" | 3 | 127 | Inverter max. continuous | 127 | Inverter max. continuous | 158.75 |
| IO-2 | Inverter output | INV-2 | ACC-1 | HP-100-US480 | 1 | 2/0 AWG | Cu | THWN-2 | 2" | 3 | 127 | Inverter max. continuous | 127 | Inverter max. continuous | 158.75 |
| IO-3 | Inverter output | INV-3 | ACC-1 | HP-100-US480 | 1 | 2/0 AWG | Cu | THWN-2 | 2" | 3 | 127 | Inverter max. continuous | 127 | Inverter max. continuous | 158.75 |
| IO-4 | Inverter output | INV-4 | ACC-1 | HP-100-US480 | 1 | 2/0 AWG | Cu | THWN-2 | 2" | 3 | 127 | Inverter max. continuous | 127 | Inverter max. continuous | 158.75 |
| IO-5 | Inverter output | INV-5 | ACC-2 | HP-65S-US480 | 1 | #2 AWG | Cu | THWN-2 | 1-1/2" | 3 | 80 | Inverter max. continuous | 80 | Inverter max. continuous | 100 |
| IO-6 | Inverter output | INV-6 | ACC-2 | HP-65S-US480 | 1 | #2 AWG | Cu | THWN-2 | 1-1/2" | 3 | 80 | Inverter max. continuous | 80 | Inverter max. continuous | 100 |
| IO-7 | Inverter output | INV-7 | ACC-2 | LX-30-US480 | 1 | #8 AWG | Cu | THWN-2 | 1" | 3 | 36.5 | Inverter max. continuous | 36.5 | Inverter max. continuous | 45.625 |
| F-1 | AC feeder | ACC-1 | SWB-PV | IO-1 to IO-4 | 2 | 400 kcmil | Cu | THWN-2 | 3" | 3 | 508 | Sum, IO-1 through IO-4 | 508 | Sum, IO-1 through IO-4 | 635 |
| F-2 | AC feeder | ACC-2 | SWB-PV | IO-5 to IO-7 | 1 | 250 kcmil | Cu | THWN-2 | 2-1/2" | 3 | 196.5 | IO-5 + IO-6 + IO-7 | 196.5 | IO-5 + IO-6 + IO-7 | 245.625 |
| F-3 | AC feeder | SWB-PV main | AC-DISC | F-1 and F-2 | 3 | 500 kcmil | Al | XHHW-2 | 3-1/2" | 3 | 704.5 | F-1 + F-2 | 704.5 | F-1 + F-2 | 880.625 |
| F-4 | AC feeder | AC-DISC | MSB, line side | F-3 | 3 | 500 kcmil | Al | XHHW-2 | 3-1/2" | 3 | 704.5 | Same as F-3 | 704.5 | Same as F-3 | 880.625 |
| Currents are for the whole circuit. Where a feeder has parallel sets, each set is in its own raceway and carries its share; the ampacity columns marked "all sets" are the sum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The neutral serves inverter voltage sensing only, carries no load current and is not counted (E-001 design basis 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HP-100: 127 A is the data sheet maximum continuous output current. The 120.3 A rated current at 480 V is not used for sizing. The same applies to the HP-65S (80 A, not 78.2 A) and LX-30 (36.5 A, not 36.1 A). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ampacity as run = 90 °C table × ambient factor × CCC factor, not more than the 75 °C table value. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breakers, fuses and disconnects were reviewed separately and are not rechecked here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Inverter Inputs**

| E-603   CIRCUIT CURRENT SCHEDULE: INVERTER DC INPUT LIMITS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cedar Prairie Cold Logistics, Distribution Center No. 4, 4410 Mountain Creek Pkwy, Dallas, TX 75211   \|   Permit EL-2604-11872   \|   Job 25-1187   \|   Brannock Roofing &amp; Energy   \|   Based on Rev 2, 07/08/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CURRENT AT EACH INVERTER INPUT |   |   |   |   |   |   |   |   |   |   |   |   | ARRAY DC POWER AT EACH INVERTER, STC |   |   |
| INPUT |   |   |   | OPERATING CURRENT |   |   |   | MAXIMUM CIRCUIT CURRENT, 690.8(A)(1) |   |   |   | RESULT | COMPARED WITH MAXIMUM RECOMMENDED DC POWER |   |   |
| Inverter input | Model | Circuits connected | Strings in parallel | All strings (A) | Limit (A) | % of limit | Check | All strings (A) | Limit (A) | % of limit | Check | Input | Inverter | Modules | Array dc (kW) |
| INV-1 MPPT A | HP-100-US480 | S1A-1, S1A-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | INV-1 | 204 | 119.34 |
| INV-1 MPPT B | HP-100-US480 | S1B-1, S1B-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | INV-2 | 204 | 119.34 |
| INV-1 MPPT C | HP-100-US480 | S1C-1, S1C-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | INV-3 | 202 | 118.17 |
| INV-1 MPPT D | HP-100-US480 | S1D-1, S1D-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | INV-4 | 187 | 109.395 |
| INV-1 MPPT E | HP-100-US480 | S1E-1, S1E-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | INV-5 | 136 | 79.56 |
| INV-1 MPPT F | HP-100-US480 | S1F-1, S1F-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | INV-6 | 119 | 69.615 |
| INV-2 MPPT A | HP-100-US480 | S2A-1, S2A-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | INV-7 | 62 | 36.27 |
| INV-2 MPPT B | HP-100-US480 | S2B-1, S2B-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK |   |   |   |
| INV-2 MPPT C | HP-100-US480 | S2C-1, S2C-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK |   |   |   |
| INV-2 MPPT D | HP-100-US480 | S2D-1, S2D-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | ARRAY 7 OPTIMIZER AND STRING LIMITS, LX-P1400 |   |   |
| INV-2 MPPT E | HP-100-US480 | S2E-1, S2E-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | Item |   | This design |
| INV-2 MPPT F | HP-100-US480 | S2F-1, S2F-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | Module Isc × 1.25 into optimizer (A) |   | 19.875 |
| INV-3 MPPT A | HP-100-US480 | S3A-1, S3A-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | Two modules at BNPI (W) |   | 1296 |
| INV-3 MPPT B | HP-100-US480 | S3B-1, S3B-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | Highest string operating current (A) |   | 16.7718 |
| INV-3 MPPT C | HP-100-US480 | S3C-1, S3C-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | Most power on a string, BNPI (W) |   | 14256 |
| INV-3 MPPT D | HP-100-US480 | S3D-1, S3D-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | Fewest optimizers in a string |   | 10 |
| INV-3 MPPT E | HP-100-US480 | S3E-1, S3E-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | Most optimizers in a string |   | 11 |
| INV-3 MPPT F | HP-100-US480 | S3F-1, S3F-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK |   |   |   |
| INV-4 MPPT A | HP-100-US480 | S4A-1, S4A-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK |   |   |   |
| INV-4 MPPT B | HP-100-US480 | S4B-1, S4B-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | NOTES |   |   |
| INV-4 MPPT C | HP-100-US480 | S4C-1, S4C-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | HP-100: the two strings on an MPPT join on its busbar, so the combined current of both is compared with the MPPT limits. |   |   |
| INV-4 MPPT D | HP-100-US480 | S4D-1, S4D-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK |   |   |   |
| INV-4 MPPT E | HP-100-US480 | S4E-1, S4E-2 | 2 | 30.1 | 32 | 0.9406 | OK | 39.75 | 45 | 0.8833 | OK | OK | HP-65S: the single MPPT takes the whole combiner output. |   |   |
| INV-4 MPPT F | HP-100-US480 | S4F-1 | 1 | 15.05 | 32 | 0.4703 | OK | 19.875 | 45 | 0.4417 | OK | OK | INV-4 MPPT F has one string. Input 2 is spare and is to be capped with the connector supplied. |   |   |
| INV-5 | HP-65S-US480 | PVO-5 (S5-1 to S5-8) | 8 | 120.4 | 130 | 0.9262 | OK | 159 | 180 | 0.8833 | OK | OK | INV-7: each string lands on its own input. The data sheet gives one limit of 20 A per string input and no separate short-circuit limit, so both columns use 20 A. |   |   |
| INV-6 | HP-65S-US480 | PVO-6 (S6-1 to S6-7) | 7 | 105.35 | 130 | 0.8104 | OK | 139.125 | 180 | 0.7729 | OK | OK |   |   |   |
| INV-7 input 1 | LX-30-US480 | S7-1 | 1 | 15.2471 | 20 | 0.7624 | OK | 18 | 20 | 0.9 | OK | OK | Optimizer strings use the optimizer maximum output of 18 A, not module Isc × 1.25. |   |   |
| INV-7 input 2 | LX-30-US480 | S7-2 | 1 | 15.2471 | 20 | 0.7624 | OK | 18 | 20 | 0.9 | OK | OK | Strings sharing an MPPT have the same number of modules (E-602). |   |   |
| INV-7 input 3 | LX-30-US480 | S7-3 | 1 | 16.7718 | 20 | 0.8386 | OK | 18 | 20 | 0.9 | OK | OK |   |   |   |

… (more columns in the original file)

**Sheet: Basis and Tables**

| E-603   CIRCUIT CURRENT SCHEDULE: BASIS AND TABLES |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cedar Prairie Cold Logistics, Distribution Center No. 4, 4410 Mountain Creek Pkwy, Dallas, TX 75211   \|   Permit EL-2604-11872   \|   Job 25-1187   \|   Brannock Roofing &amp; Energy   \|   Based on Rev 2, 07/08/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| INPUTS (blue = value taken from the drawings or a data sheet; change it and every page follows) |   |   |   |   |   | AMPACITY, NEC TABLE 310.16 (as printed on E-001) |   |   |   |   | COUNT CHECK AGAINST THE DRAWINGS |   |   |   |
| Item | Value | Unit | Source |   |   | Size | Cu 75 | Cu 90 | Al 75 | Al 90 | Item | This workbook | Drawings | Check |
| Module Isc, 585 W bin, BNPI | 15.9 | A | Module data sheet, BNPI table |   |   | #10 AWG | 35 | 40 | 0 | 0 | DC circuits | 67 | 67 | OK |
| Module Imp, 585 W bin, BNPI | 15.05 | A | Module data sheet, BNPI table |   |   | #8 AWG | 50 | 55 | 40 | 45 | AC circuits | 11 | 11 | OK |
| Module Pmax, 585 W bin, BNPI | 648 | W | Module data sheet, BNPI table |   |   | #6 AWG | 65 | 75 | 50 | 55 | Strings | 65 | 65 | OK |
| Module Pmax, 585 W bin, STC | 585 | W | Module data sheet, STC table |   |   | #4 AWG | 85 | 95 | 65 | 75 | Modules | 1114 | 1114 | OK |
| Irradiance factor on Isc | 1.25 |   | 690.8(A)(1); E-001 design basis 2 |   |   | #3 AWG | 100 | 115 | 75 | 85 | Circuits: Rev 2 conductor and raceway schedule. Strings and modules: E-602. |   |   |   |
| Continuous-load factor | 1.25 |   | 690.8(B)(1) |   |   | #2 AWG | 115 | 130 | 90 | 100 |   |   |   |   |
| LX-P1400 max. continuous output current | 18 | A | Optimizer data sheet |   |   | #1 AWG | 130 | 145 | 100 | 115 |   |   |   |   |
| LX-30 fixed dc string voltage | 850 | V | Inverter data sheet |   |   | 1/0 AWG | 150 | 170 | 120 | 135 |   |   |   |   |
| Design ambient, all raceways | 37 | °C | E-001 design basis 4 |   |   | 2/0 AWG | 175 | 195 | 135 | 150 |   |   |   |   |
| Ambient correction, 90 °C conductor | 0.91 |   | Table at right, E-001 |   |   | 3/0 AWG | 200 | 225 | 155 | 175 |   |   |   |   |
|   |   |   |   |   |   | 4/0 AWG | 230 | 260 | 180 | 205 |   |   |   |   |
| INVERTER RATINGS USED |   |   |   |   |   | 250 kcmil | 255 | 290 | 205 | 230 |   |   |   |   |
| Model | Max. cont. ac output (A) | Input: max. operating (A) | Input: max. short-ckt (A) | Max. dc, STC (kW) | Input | 300 kcmil | 285 | 320 | 230 | 260 |   |   |   |   |
| HP-100-US480 | 127 | 32 | 45 | 150 | MPPT | 350 kcmil | 310 | 350 | 250 | 280 |   |   |   |   |
| HP-65S-US480 | 80 | 130 | 180 | 97.5 | MPPT | 400 kcmil | 335 | 380 | 270 | 305 |   |   |   |   |
| LX-30-US480 | 36.5 | 20 | 20 | 45 | String | 500 kcmil | 380 | 430 | 310 | 350 |   |   |   |   |
| The LX-30 data sheet gives a single 20 A limit per string input, so both checks use it. |   |   |   |   |   | 600 kcmil | 420 | 475 | 340 | 385 |   |   |   |   |
|   |   |   |   |   |   | Amperes, 30 °C ambient, not more than three current-carrying conductors. |   |   |   |   |   |   |   |   |
| METHOD (2023 NEC) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Operating current | Strings and combined dc: strings in parallel × Imp at BNPI. Optimizer strings: connected module power at BNPI ÷ 850 V. AC: inverter maximum continuous output current, summed for feeders. (E-001 design basis 3) |   |   |   |   | AMBIENT CORRECTION, 30 °C BASE |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | From °C | To °C | 75 °C | 90 °C |   |   |   |   |   |
|   |   |   |   |   |   | 26 | 30 | 1 | 1 |   |   |   |   |   |
| Maximum circuit current, 690.8(A)(1) | Strings and combined dc: strings in parallel × Isc at BNPI × 1.25. Optimizer strings: optimizer maximum continuous output current, with no 1.25 irradiance factor because the output is limited electronically. AC: inverter maximum continuous output current, summed for feeders. The 690.8(A)(2) … |   |   |   |   | 31 | 35 | 0.94 | 0.96 |   |   |   |   |   |
|   |   |   |   |   |   | 36 | 40 | 0.88 | 0.91 |   |   |   |   |   |
|   |   |   |   |   |   | 41 | 45 | 0.82 | 0.87 |   |   |   |   |   |
|   |   |   |   |   |   | 46 | 50 | 0.75 | 0.82 |   |   |   |   |   |
| Minimum conductor ampacity, 690.8(B)(1) | Maximum circuit current × 1.25, before correction and adjustment. Checked against the 75 °C column because all terminations are rated 75 °C, 110.14(C). |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | ADJUSTMENT, CONDUCTORS IN RACEWAY |   |   |   |   |   |   |   |   |
| Ampacity as run, 690.8(B)(2) | 90 °C column × ambient correction × adjustment for current-carrying conductors in the raceway, not to exceed the 75 °C column. Must be at least the maximum circuit current. The 1.25 continuous factor is not applied a second time. |   |   |   |   | From | To | Factor |   |   |   |   |   |   |
|   |   |   |   |   |   | 1 | 3 | 1 |   |   |   |   |   |   |
|   |   |   |   |   |   | 4 | 6 | 0.8 |   |   |   |   |   |   |
| Result | OK only if both checks pass. SHORT means at least one fails. The size shown next to SHORT is the smallest in the table that passes both checks with the same raceway count. |   |   |   |   | 7 | 9 | 0.7 |   |   |   |   |   |   |
|   |   |   |   |   |   | 10 | 20 | 0.5 |   |   |   |   |   |   |
|   |   |   |   |   |   | 21 | 30 | 0.45 |   |   |   |   |   |   |
| Parallel sets | Each set is in its own raceway. Ampacity shown is per conductor × number of sets. |   |   |   |   | 31 | 40 | 0.4 |   |   |   |   |   |   |
| AC circuits | The same currents and 125 percent factor apply under 705.28 for the circuits on the output side of the inverters. |   |   |   |   |   |   |   |   |   |   |   |   |   |
