# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ECR\_MCB-4410\_RevB\_to\_RevC\_probe\_inputs.docx

[Open the file](output/ECR_MCB-4410_RevB_to_RevC_probe_inputs.docx) · Word document, 543 KB

**KESSLER-ROWE FOODSERVICE EQUIPMENT**

**Engineering Change Request**

Form F-ENG-118 Rev 7. Submit to Change Control (Judith King). One ECR per assembly; list as many change items as needed. Enlarge any box.

| **ECR no.**                      | (Change Control)                                                            | **Date submitted**             | 2026-03-18      |
|----------------------------------|-----------------------------------------------------------------------------|--------------------------------|-----------------|
| **Originator**                   | Lars Gutierrez                                                              | **Department**                 | Engineering Lab |
| **Assembly / description**       | 4410-100, MCB-4410 main control board (KR-780)                              | **Current rev → proposed rev** | Rev B → Rev C   |
| **Source (ticket, test report)** | ELR-26-0412. DVT tests 4.2 and 4.3, 9 to 13 March 2026, plan DVP-4410 Rev 2 | **Change board date**          | 2026-03-19      |

##### 1. Problem

[TABLE]

##### 2. Root cause and evidence

[TABLE]

##### 3. Proposed changes

*One line per change. Be specific enough for drafting and layout to work from.*

[TABLE]

(picture)

**Figure 2.** Rev C copper and channel circuit. Based on 4410-PCB Detail C, not to scale. Signal traces are not shown.

##### 4. Alternatives considered

[TABLE]

##### 5. Expected result

*Requirement by requirement.*

| **Requirement**                              | **Limit**    | **Measured, current rev**                                  | **Predicted, proposed rev**                               |
|----------------------------------------------|--------------|------------------------------------------------------------|-----------------------------------------------------------|
| 6.3.2 at -20 to +10 °C, box 60 °C, loads off | ±0.5 °C      | Up to +2.26 °C at -20 °C. **Fails**                        | ±0.44 °C worst case. Meets                                |
| 6.3.2 above +10 to +70 °C, all loads on      | ±0.8 °C      | To -1.44 °C at 66 °C, box 25 °C. **Fails**                 | ±0.53 °C worst case. Meets                                |
| 6.3.3 box 5 to 60 °C with any loads          | As 6.3.2     | Not tested at 60 °C with loads on. Calculated to fail      | Same worst case as the two rows above, which include both |
| 6.3.5a stand-off voltage                     | ≥ 3.6 V      | 5 V (data sheet)                                           | 5 V (data sheet). Meets                                   |
| 6.3.5b clamping at 1 A, 8/20 µs              | ≤ 12 V       | 8.1 V (data sheet)                                         | 9.8 V (data sheet). Meets                                 |
| 6.3.5c IEC 61000-4-2 contact rating          | ≥ ±8 kV      | ±30 kV (data sheet)                                        | ±30 kV (data sheet). Meets                                |
| 6.3.6 probe self-heating                     | ≤ 0.1 °C     | 0.09 °C (calculated)                                       | 0.09 °C, no change. Meets                                 |
| 6.3.8 worst-case sum at -20 °C / +70 °C      | 0.5 / 0.8 °C | 2.7 / 2.7 °C using the highest measured leakage. **Fails** | 0.44 / 0.53 °C. Meets. Terms are below                    |

**Worst case at -20 °C / +70 °C, box 60 °C:** pull-up tolerance 0.17 / 0.29, pull-up drift 0.06 / 0.10, ADC ±2 LSB 0.10 / 0.11, clamp leakage (0.2 µA, the 85 °C maximum) 0.11 / 0.02, ground offset below 0.001. Margin is tightest at -20 °C, 0.06 °C. The other set points are in the workbook.

##### 6. Impact

| **Area**                  | **Affected? (Y/N)** | **Details**                                                                                                                                                                   |
|---------------------------|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Schematic                 | Y                   | Sheet 4: D11, D21, D31, D41 part number. J6-2 and J6-4 to AGND. Note 3.                                                                                                       |
| PCB layout                | Y                   | SOD-323 land pattern for four clamps. New AGND run from J6, PGND stub removed. Board size and layers do not change.                                                           |
| Bill of material          | Y                   | Line 15 quantity 6 to 2. New line for 410-20771, quantity 4. Line 40 to Rev C.                                                                                                |
| Unit material cost (± \$) | Y                   | **-\$0.256 per board** (four parts at \$0.048 in place of \$0.112). PCB price assumed the same.                                                                               |
| Firmware                  | N                   | Firmware 2.3 stays as it is. The 10 000 Ω pull-up constant still applies.                                                                                                     |
| Harness / connectors      | N                   | J5, J6 and J8 parts, pinouts and harnesses do not change.                                                                                                                     |
| Existing boards           | Y                   | Six Rev B boards exist, DVT-B-0101 to -0106, all in the lab. Keep them for engineering use only. Two get the cut and jumper. 0104 gets a new R21. None to be used as product. |

##### 7. Verification

*Tests to be run before or after release, with pass limits.*

[TABLE]

**Release condition:** the board meets before the chamber is free on 23 March. Layout can start on approval. Hold the Rev C board order until tests 1 to 3 and 5 pass.

(picture)

**Figure 3.** Cut and jumper for DVT-B-0103 and -0105. Not to scale. Also replace D11, D21, D31 and D41 with 410-20771, cathode to signal. SOD-323 is smaller than the Rev B pads, so bridge one end with a short wire if it does not reach.

##### 8. Attachments

[TABLE]

##### 9. Approval (change board only)

| **Role**              | **Name** | **Decision** | **Date** |
|-----------------------|----------|--------------|----------|
| Controls Engineering  |          |              |          |
| PCB Layout            |          |              |          |
| Component Engineering |          |              |          |
| Change Control        |          |              |          |

## MCB-4410\_RevC\_probe\_input\_analysis.xlsx

[Open the file](output/MCB-4410_RevC_probe_input_analysis.xlsx) · Excel workbook, 157 KB

**Sheet: Summary**

| MCB-4410 Rev B probe inputs: analysis behind the Rev C ECR |   |   |   |   |
|---|---|---|---|---|
| Request ELR-26-0412. Data: DVT 4.2 and 4.3, 9 to 13 March 2026. All results below are live formulas. |   |   |   |   |
| Finding | Result | Limit | Status | What it means / where |
| Rev B, cause 1: clamp leakage (design) |   |   |   |   |
| Highest error at -20 °C, box 60 °C, loads off, °C | 2.26 | ±0.5 | FAILS | 23 good channels. Sheet 4.2 errors |
| Lowest error at the same point, °C | 1.67 | ±0.5 | FAILS | Even the best channel is out |
| 0103 CH3 with D31 lifted, same point, °C | -0.049 | ±0.5 | Meets | Clamp is the cause. Sheet Clamp leakage |
| Mean leakage at 60 °C, µA | 3.7198 |   |   | 410-20518 allows 400 µA at 5.0 V, 25 °C |
| Rev B, cause 2: barrel probe return on PGND (design) |   |   |   |   |
| Worst barrel error at 66 °C, all loads on, °C | -1.44 | ±0.8 | FAILS | All 6 barrel channels tested fail in this state. Sheet 4.3 ground offset |
| Shared return resistance, measured, mΩ | 13.5937 |   |   | Agrees with the copper calculation in the next line |
| Shared return resistance, calculated at 25 °C, mΩ | 13.6612 |   |   | 68.0 x 2.5 mm, 35 µm copper |
| One board only: 0104 CH2 |   |   |   |   |
| Pull-up implied by the data, Ω | 10329.2 | 9,900 to 10,100 | FAILS | R21, hand-replaced on 18 February. Not a design fault |
| Rev C as proposed, ERS 6.3.8 worst case |   |   |   |   |
| Largest sum, -20 to +10 °C | 0.4444 | ±0.5 | Meets | Sheet Worst case 6.3.8 |
| Largest sum, above +10 to +70 °C | 0.5311 | ±0.8 | Meets | Pull-ups stay 10.0 kΩ, 1% |
| Self-heating, °C | 0.0907 | 0.1 | Meets | ERS 6.3.6, unchanged from Rev B |
| Unit material cost change, \$ | -0.256 |   |   | Sheet BOM and cost |
| 4.99 kΩ pull-ups instead |   |   |   |   |
| Leakage error at -20 °C, 10.0k then 4.99k, °C | 2.0 → 1.9 | ±0.5 | FAILS | Barely changes. Mean leakage at 60 °C |
| Error at -20 °C with firmware 2.3, °C | -11.5209 | ±0.5 | FAILS | Firmware assumes 10 000 Ω |
| Self-heating, °C | 0.1819 | 0.1 | FAILS | ERS 6.3.6 |
| Assumptions and limits |   |   |   |   |
| 1. Test 4.3 was run at 25 °C only. Rev B at 60 °C with loads on has not been measured. The 60 °C offset here is calculated from copper resistance. |   |   |   |   |
| 2. The 32 unsoaked 0101 rows (10 March, chamber 47 to 51 °C) are kept in the data sheet and excluded from every result. |   |   |   |   |
| 3. Copper resistivity and temperature coefficient are standard values. The new AGND run length is assumed at 80 mm. It adds about 0.01 mV, so the exact length does not matter. |   |   |   |   |
| 4. ADC pin leakage is taken as included in the ±2 LSB total unadjusted error. ERS 6.3.8 does not list it as a separate term. |   |   |   |   |
| 5. Clamp leakage for 410-20771 is the data-sheet maximum at 85 °C and 5.0 V. The inputs see no more than 60 °C box air and 3.3 V. |   |   |   |   |
| 6. D51 and D52 (door switches, sheet 5) use the same clamp as Rev B D11-D41. Sheet 5 was not in the package, so they are not analyzed here. |   |   |   |   |

**Sheet: Plots**

- Plots
- Excel charts, drawn from the analysis sheets.

(6 charts on this sheet)

**Sheet: 4.2 errors**

| Test 4.2: reported error by board, channel and chamber temperature (°C), loads off |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Red = outside ERS 6.3.2. Unsoaked 0101 rows excluded. Columns are simulated probe temperature. |   |   |   |   |   |   |   |   |   |   |
| Chamber 60 °C | 60 |   |   |   |   |   |   |   |   |   |
| Board | Channel | -20 | -10 | -7 | 0 | 4 | 25 | 50 | 66 |   |
| DVT-B-0101 | CH1 | 1.98 | 0.96 | 0.74 | 0.4 | 0.24 | -0.1 | -0.17 | -0.14 |   |
| DVT-B-0101 | CH2 | 2.06 | 1.07 | 0.89 | 0.54 | 0.4 | 0.1 | 0.08 | 0.1 |   |
| DVT-B-0101 | CH3 | 1.9 | 1.01 | 0.85 | 0.53 | 0.4 | 0.13 | 0.11 | 0.13 |   |
| DVT-B-0101 | CH4 | 1.98 | 1.02 | 0.85 | 0.5 | 0.38 | 0.09 | 0.06 | 0.09 |   |
| DVT-B-0102 | CH1 | 1.96 | 1.01 | 0.8 | 0.47 | 0.35 | 0.04 | -0.03 | -0.03 |   |
| DVT-B-0102 | CH2 | 2.2 | 1.23 | 1.03 | 0.64 | 0.51 | 0.2 | 0.19 | 0.18 |   |
| DVT-B-0102 | CH3 | 1.99 | 1.02 | 0.79 | 0.43 | 0.29 | -0.03 | -0.08 | -0.12 |   |
| DVT-B-0102 | CH4 | 2.02 | 1.05 | 0.86 | 0.52 | 0.39 | 0.08 | 0.05 | 0.05 |   |
| DVT-B-0103 | CH1 | 2.26 | 1.2 | 1 | 0.58 | 0.45 | 0.12 | 0.06 | 0.04 |   |
| DVT-B-0103 | CH2 | 1.97 | 1 | 0.82 | 0.5 | 0.37 | 0.06 | 0.03 | 0.02 |   |
| DVT-B-0103 | CH3 | 1.74 | 0.91 | 0.73 | 0.44 | 0.31 | 0.04 | -0.02 | -0.02 |   |
| DVT-B-0103 | CH4 | 1.67 | 0.81 | 0.64 | 0.34 | 0.21 | -0.07 | -0.13 | -0.14 |   |
| DVT-B-0104 | CH1 | 1.84 | 0.93 | 0.72 | 0.41 | 0.28 | -0.02 | -0.05 | -0.05 |   |
| DVT-B-0104 | CH2 | 2.5 | 1.57 | 1.41 | 1.08 | 0.96 | 0.74 | 0.8 | 0.88 | Bad part, R21. See sheet R21 on 0104 |
| DVT-B-0104 | CH3 | 2.09 | 1.02 | 0.82 | 0.44 | 0.31 | -0.04 | -0.09 | -0.12 |   |
| DVT-B-0104 | CH4 | 2.03 | 1.05 | 0.86 | 0.51 | 0.36 | 0.07 | 0.02 | 0 |   |
| DVT-B-0105 | CH1 | 1.95 | 0.98 | 0.81 | 0.45 | 0.32 | 0 | -0.07 | -0.08 |   |
| DVT-B-0105 | CH2 | 1.99 | 1.01 | 0.83 | 0.51 | 0.39 | 0.1 | 0.05 | 0.05 |   |
| DVT-B-0105 | CH3 | 2.09 | 1.03 | 0.84 | 0.49 | 0.33 | 0.02 | -0.04 | -0.05 |   |
| DVT-B-0105 | CH4 | 2.02 | 1.07 | 0.87 | 0.56 | 0.44 | 0.15 | 0.13 | 0.13 |   |
| DVT-B-0106 | CH1 | 1.97 | 1.01 | 0.83 | 0.48 | 0.35 | 0.07 | 0.03 | 0.05 |   |
| DVT-B-0106 | CH2 | 1.89 | 0.93 | 0.73 | 0.38 | 0.25 | -0.06 | -0.14 | -0.14 |   |
| DVT-B-0106 | CH3 | 2.14 | 1.12 | 0.92 | 0.57 | 0.4 | 0.08 | 0.05 | 0.05 |   |
| DVT-B-0106 | CH4 | 2.25 | 1.15 | 0.93 | 0.54 | 0.4 | 0.04 | -0.02 | 0.02 |   |
| Max, 23 good |   | 2.26 | 1.23 | 1.03 | 0.64 | 0.51 | 0.2 | 0.19 | 0.18 |   |
| Min, 23 good |   | 1.67 | 0.81 | 0.64 | 0.34 | 0.21 | -0.1 | -0.17 | -0.14 |   |
| Mean, 23 good |   | 1.9996 | 1.0257 | 0.833 | 0.4883 | 0.3535 | 0.0465 | 0.0009 | 0.0009 |   |
| Fails, of 23 |   | 23 | 23 | 23 | 10 | 1 | 0 | 0 | 0 |   |
| Chamber 25 °C | 25 |   |   |   |   |   |   |   |   |   |
| Board | Channel | -20 | -10 | -7 | 0 | 4 | 25 | 50 | 66 |   |
| DVT-B-0101 | CH1 | 0.2 | 0.07 | 0.03 | -0.02 | -0.05 | -0.1 | -0.09 | -0.12 |   |
| DVT-B-0101 | CH2 | 0.3 | 0.15 | 0.11 | 0.08 | 0.06 | 0.02 | 0.04 | 0.04 |   |
| DVT-B-0101 | CH3 | 0.34 | 0.2 | 0.16 | 0.12 | 0.1 | 0.08 | 0.09 | 0.09 |   |
| DVT-B-0101 | CH4 | 0.27 | 0.16 | 0.15 | 0.09 | 0.08 | 0.04 | 0.06 | 0.06 |   |
| DVT-B-0102 | CH1 | 0.19 | 0.1 | 0.08 | 0.04 | 0.02 | -0.01 | -0.01 | -0.03 |   |
| DVT-B-0102 | CH2 | 0.33 | 0.22 | 0.2 | 0.16 | 0.15 | 0.12 | 0.15 | 0.15 |   |
| DVT-B-0102 | CH3 | 0.21 | 0.07 | 0.06 | 0 | 0 | -0.04 | -0.05 | -0.08 |   |
| DVT-B-0102 | CH4 | 0.25 | 0.16 | 0.15 | 0.09 | 0.08 | 0.06 | 0.06 | 0.06 |   |
| DVT-B-0103 | CH1 | 0.31 | 0.17 | 0.15 | 0.11 | 0.11 | 0.07 | 0.07 | 0.07 |   |
| DVT-B-0103 | CH2 | 0.2 | 0.09 | 0.08 | 0.03 | 0.04 | 0 | -0.01 | 0 |   |
| DVT-B-0103 | CH3 | 0.21 | 0.09 | 0.1 | 0.06 | 0.05 | 0.03 | 0.02 | 0.01 |   |
| DVT-B-0103 | CH4 | 0.13 | 0.03 | 0 | -0.03 | -0.04 | -0.08 | -0.12 | -0.14 |   |
| DVT-B-0104 | CH1 | 0.19 | 0.09 | 0.05 | 0.03 | 0 | -0.03 | -0.03 | -0.05 |   |
| DVT-B-0104 | CH2 | 0.79 | 0.7 | 0.71 | 0.69 | 0.7 | 0.75 | 0.86 | 0.93 | Bad part, R21. See sheet R21 on 0104 |
| DVT-B-0104 | CH3 | 0.16 | 0.02 | 0 | -0.03 | -0.06 | -0.11 | -0.14 | -0.17 |   |
| DVT-B-0104 | CH4 | 0.26 | 0.17 | 0.13 | 0.08 | 0.07 | 0.05 | 0.04 | 0.02 |   |
| DVT-B-0105 | CH1 | 0.21 | 0.09 | 0.05 | 0.04 | 0.02 | -0.02 | -0.03 | -0.03 |   |
| DVT-B-0105 | CH2 | 0.26 | 0.14 | 0.1 | 0.08 | 0.07 | 0.05 | 0.05 | 0.04 |   |
| DVT-B-0105 | CH3 | 0.19 | 0.08 | 0.06 | 0.02 | -0.01 | -0.04 | -0.07 | -0.06 |   |
| DVT-B-0105 | CH4 | 0.31 | 0.18 | 0.15 | 0.12 | 0.11 | 0.07 | 0.08 | 0.08 |   |
| DVT-B-0106 | CH1 | 0.27 | 0.14 | 0.12 | 0.08 | 0.06 | 0.02 | 0.03 | 0.04 |   |
| DVT-B-0106 | CH2 | 0.2 | 0.06 | 0.04 | -0.02 | -0.03 | -0.08 | -0.1 | -0.08 |   |
| DVT-B-0106 | CH3 | 0.31 | 0.19 | 0.14 | 0.1 | 0.09 | 0.05 | 0.06 | 0.06 |   |
| DVT-B-0106 | CH4 | 0.28 | 0.1 | 0.08 | 0.02 | 0.01 | -0.04 | -0.04 | -0.06 |   |
| Max, 23 good |   | 0.34 | 0.22 | 0.2 | 0.16 | 0.15 | 0.12 | 0.15 | 0.15 |   |
| Min, 23 good |   | 0.13 | 0.02 | 0 | -0.03 | -0.06 | -0.11 | -0.14 | -0.17 |   |

… (32 more rows in the original file)

**Sheet: Clamp leakage**

| Cause 1: clamp leakage |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Leakage flows from the probe node to AGND in parallel with the probe, so the probe looks lower in resistance (warmer). |   |   |   |   |   |   |   |   |
| A. Board 0103 CH3 at 60 °C, loads off: D31 fitted (10 March) and D31 lifted (13 March) |   |   |   |   |   |   |   |   |
| Simulated °C | R set, Ω | Count, D31 fitted | Count, D31 lifted | Error fitted, °C | Error lifted, °C | Pull-up from lifted data, Ω | Node voltage, V | D31 leakage, µA |
| -20 | 97005 | 3676.9 | 3714.2 | 1.7406 | -0.049 | 9971.6 | 2.9623 | 3.3235 |
| -10 | 55303 | 3442 | 3469 | 0.9135 | -0.008 | 9995.67 | 2.7731 | 2.5696 |
| -7 | 47050 | 3354.7 | 3378.3 | 0.7309 | -0.0085 | 9995.5 | 2.7028 | 2.3063 |
| 0 | 32650 | 3118.9 | 3136.4 | 0.4438 | -0.0204 | 9989.46 | 2.5128 | 1.8432 |
| 4 | 26687 | 2966.8 | 2979.9 | 0.314 | -0.0092 | 9995.42 | 2.3902 | 1.4514 |
| 25 | 10000 | 2046.3 | 2048 | 0.0375 | -0.0003 | 10000 | 1.6486 | 0.2739 |
| 66 | 2011 | 686.2 | 686.1 | -0.0239 | -0.0188 | 9994.62 | 0.5528 | -0.0481 |
| Removing D31 alone takes the -20 °C error from about +1.7 to -0.05 °C. The board is inside the limit at every set point without the clamp. |   |   |   |   |   |   |   |   |
| B. Leakage back-calculated for every channel at -20 °C (node near 3.0 V) |   |   |   |   |   |   |   |   |
| Board | Channel | Pull-up at 5 °C, Ω | Pull-up at 25 °C, Ω | Pull-up at 60 °C, Ω | Leakage at 5 °C, µA | Leakage at 25 °C, µA | Leakage at 60 °C, µA | Error at -20 °C, box 60 °C |
| DVT-B-0101 | CH1 | 9963.21 | 9959.73 | 9951.03 | 0.2043 | 0.4917 | 3.8487 | 1.98 |
| DVT-B-0101 | CH2 | 10013.9 | 10015.7 | 10035 | 0.1093 | 0.4855 | 3.7208 | 2.06 |
| DVT-B-0101 | CH3 | 10033.2 | 10033.2 | 10047.3 | 0.1826 | 0.5016 | 3.3779 | 1.9 |
| DVT-B-0101 | CH4 | 10022.7 | 10022.7 | 10033.2 | 0.1354 | 0.4193 | 3.5762 | 1.98 |
| DVT-B-0102 | CH1 | 9987.62 | 9991.12 | 9989.37 | 0.084 | 0.3755 | 3.6902 | 1.96 |
| DVT-B-0102 | CH2 | 10040.3 | 10052.6 | 10065 | 0.09 | 0.4324 | 3.9015 | 2.2 |
| DVT-B-0102 | CH3 | 9975.4 | 9973.66 | 9959.73 | 0.1397 | 0.4569 | 3.8544 | 1.99 |
| DVT-B-0102 | CH4 | 10031.5 | 10022.7 | 10019.2 | 0.0463 | 0.3749 | 3.7039 | 2.02 |
| DVT-B-0103 | CH1 | 10019.2 | 10024.4 | 10013.9 | 0.1108 | 0.4847 | 4.1834 | 2.26 |
| DVT-B-0103 | CH2 | 9992.87 | 9999.87 | 10008.6 | 0.0677 | 0.366 | 3.6333 | 1.97 |
| DVT-B-0103 | CH3 | 10010.4 | 10003.4 | 9992.87 | 0.0758 | 0.3729 | 3.2514 | 1.74 |
| DVT-B-0103 | CH4 | 9952.77 | 9951.03 | 9951.03 | 0.0851 | 0.3851 | 3.2506 | 1.67 |
| DVT-B-0104 | CH1 | 9985.88 | 9984.13 | 9982.38 | 0.1072 | 0.3885 | 3.4738 | 1.84 |
| DVT-B-0104 | CH2 | 10334.7 | 10329.2 | 10312.5 | 0.1411 | 0.4166 | 3.6474 | 2.5 |
| DVT-B-0104 | CH3 | 9945.82 | 9942.35 | 9959.73 | 0.1246 | 0.4749 | 4.0328 | 2.09 |
| DVT-B-0104 | CH4 | 10026.2 | 10008.6 | 9999.87 | 0.1069 | 0.4453 | 3.7876 | 2.03 |
| DVT-B-0105 | CH1 | 9999.87 | 9989.37 | 9973.66 | 0.1261 | 0.4077 | 3.7263 | 1.95 |
| DVT-B-0105 | CH2 | 10005.1 | 10013.9 | 10019.2 | 0.1631 | 0.42 | 3.6418 | 1.99 |
| DVT-B-0105 | CH3 | 9971.92 | 9978.89 | 9982.38 | 0.1416 | 0.4138 | 3.9545 | 2.09 |
| DVT-B-0105 | CH4 | 10022.7 | 10029.7 | 10045.6 | 0.0645 | 0.4683 | 3.6051 | 2.02 |
| DVT-B-0106 | CH1 | 10010.4 | 10015.7 | 10019.2 | 0.1468 | 0.4323 | 3.5974 | 1.97 |
| DVT-B-0106 | CH2 | 9968.43 | 9971.92 | 9951.03 | 0.1435 | 0.4445 | 3.688 | 1.89 |
| DVT-B-0106 | CH3 | 10028 | 10022.7 | 10019.2 | 0.128 | 0.4902 | 3.9345 | 2.14 |
| DVT-B-0106 | CH4 | 9971.92 | 9980.64 | 10008.6 | 0.1772 | 0.5596 | 4.1928 | 2.25 |
| Mean |   | 10013.1 | 10013.2 | 10014.2 | 0.1209 | 0.4378 | 3.7198 | 2.0204 |
| Min |   | 9945.82 | 9942.35 | 9951.03 | 0.0463 | 0.366 | 3.2506 | 1.67 |
| Max |   | 10334.7 | 10329.2 | 10312.5 | 0.2043 | 0.5596 | 4.1928 | 2.5 |
| Method: at 66 °C the node is near 0.55 V and leakage is negligible, so that reading gives the pull-up. The extra current needed to explain the -20 °C reading is the leakage. At 5 °C the result is close to the resolution of the method. |   |   |   |   |   |   |   |   |
| C. Data-sheet view |   |   |   |   |   |   |   |   |
| 410-20518 maximum leakage at 5.0 V, 25 °C, µA |   |   |   | 400 |   |   |   |   |
| Most current a 10.0 kΩ pull-up can supply, µA |   |   |   | 330 |   |   |   |   |
| A clamp at its allowed leakage could take all of the pull-up current. Sorting parts by lot would not help, because ERS 6.3.8 uses the data-sheet maximum. |   |   |   |   |   |   |   |   |

**Sheet: 4.3 ground offset**

| Cause 2: 24 V return current in the barrel probe return |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Test 4.3, chamber 25 °C. Red = outside ERS 6.3.2. |   |   |   |   |   |   |   |   |   |
| A. Reported error, °C |   |   |   |   |   |   |   |   |   |
| Board | Channel | Simulated °C | L0 | L1 | L2 | L3 | L4 | L4 shift, counts | L4 offset, mV |
| DVT-B-0101 | CH1 | -7 | 0.02 | 0.02 | 0.02 | 0.03 | 0.02 | 0 | 0 |
| DVT-B-0101 | CH1 | 4 | -0.04 | -0.05 | -0.04 | -0.05 | -0.04 | -0.1 | -0.2956 |
| DVT-B-0101 | CH1 | 66 | -0.11 | -0.11 | -0.11 | -0.12 | -0.09 | -0.4 | -0.3871 |
| DVT-B-0101 | CH2 | -7 | 0.14 | 0.12 | 0.13 | 0.14 | 0.13 | 0.3 | 1.3789 |
| DVT-B-0101 | CH2 | 4 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.3 | 0.8867 |
| DVT-B-0101 | CH2 | 66 | 0.04 | 0.02 | 0.07 | 0.02 | 0.06 | -0.5 | -0.4838 |
| DVT-B-0101 | CH3 | -7 | 0.16 | 0.13 | 0.07 | 0.06 | -0.03 | 5.8 | 26.6586 |
| DVT-B-0101 | CH3 | 4 | 0.09 | 0.05 | 0.02 | -0.01 | -0.12 | 8.5 | 25.1238 |
| DVT-B-0101 | CH3 | 66 | 0.11 | -0.18 | -0.48 | -0.62 | -1.24 | 27.3 | 26.4177 |
| DVT-B-0101 | CH4 | -7 | 0.14 | 0.1 | 0.05 | 0.03 | -0.04 | 5.7 | 26.199 |
| DVT-B-0101 | CH4 | 4 | 0.09 | 0.03 | -0.02 | -0.04 | -0.14 | 9.1 | 26.8972 |
| DVT-B-0101 | CH4 | 66 | 0.07 | -0.22 | -0.52 | -0.67 | -1.31 | 27.9 | 26.9984 |
| DVT-B-0103 | CH1 | -7 | 0.17 | 0.16 | 0.15 | 0.14 | 0.15 | 0.4 | 1.8385 |
| DVT-B-0103 | CH1 | 4 | 0.1 | 0.09 | 0.1 | 0.1 | 0.09 | 0.4 | 1.1823 |
| DVT-B-0103 | CH1 | 66 | 0.05 | 0.07 | 0.04 | 0.06 | 0.04 | 0.2 | 0.1935 |
| DVT-B-0103 | CH2 | -7 | 0.08 | 0.08 | 0.09 | 0.07 | 0.07 | 0.4 | 1.8385 |
| DVT-B-0103 | CH2 | 4 | 0.03 | 0.04 | 0.03 | 0.04 | 0.04 | -0.5 | -1.4779 |
| DVT-B-0103 | CH2 | 66 | -0.02 | -0.01 | -0.05 | -0.04 | -0.03 | 0.2 | 0.1935 |
| DVT-B-0103 | CH3 | -7 | 0.09 | 0.05 | 0.01 | -0.01 | -0.1 | 5.8 | 26.6586 |
| DVT-B-0103 | CH3 | 4 | 0.05 | 0 | -0.05 | -0.07 | -0.18 | 9 | 26.6017 |
| DVT-B-0103 | CH3 | 66 | -0.02 | -0.27 | -0.57 | -0.7 | -1.36 | 27.1 | 26.2242 |
| DVT-B-0103 | CH4 | -7 | -0.01 | -0.03 | -0.09 | -0.09 | -0.2 | 5.9 | 27.1182 |
| DVT-B-0103 | CH4 | 4 | -0.05 | -0.09 | -0.14 | -0.17 | -0.26 | 8.8 | 26.0105 |
| DVT-B-0103 | CH4 | 66 | -0.13 | -0.42 | -0.71 | -0.85 | -1.44 | 26.6 | 25.7404 |
| DVT-B-0105 | CH1 | -7 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.1 | 0.4596 |
| DVT-B-0105 | CH1 | 4 | 0.02 | 0.02 | 0.01 | 0.02 | 0.03 | -0.3 | -0.8867 |
| DVT-B-0105 | CH1 | 66 | -0.05 | -0.02 | -0.04 | -0.04 | -0.03 | -0.3 | -0.2903 |
| DVT-B-0105 | CH2 | -7 | 0.12 | 0.12 | 0.13 | 0.11 | 0.13 | -0.3 | -1.3789 |
| DVT-B-0105 | CH2 | 4 | 0.06 | 0.07 | 0.06 | 0.06 | 0.07 | -0.5 | -1.4779 |
| DVT-B-0105 | CH2 | 66 | 0.02 | 0.03 | 0.05 | 0.03 | 0.02 | 0.1 | 0.0968 |
| DVT-B-0105 | CH3 | -7 | 0.05 | 0.02 | -0.02 | -0.03 | -0.12 | 5.6 | 25.7394 |
| DVT-B-0105 | CH3 | 4 | 0 | -0.05 | -0.09 | -0.12 | -0.22 | 8.7 | 25.7149 |
| DVT-B-0105 | CH3 | 66 | -0.1 | -0.37 | -0.65 | -0.78 | -1.41 | 26.7 | 25.8371 |
| DVT-B-0105 | CH4 | -7 | 0.17 | 0.11 | 0.07 | 0.05 | -0.03 | 6.3 | 28.9568 |
| DVT-B-0105 | CH4 | 4 | 0.11 | 0.06 | 0.01 | -0.01 | -0.12 | 9.2 | 27.1928 |
| DVT-B-0105 | CH4 | 66 | 0.09 | -0.2 | -0.5 | -0.63 | -1.28 | 27.7 | 26.8048 |
| B. Shared return resistance: calculated from the copper and measured from the data |   |   |   |   |   |   |   |   |   |
| PGND resistance, J6 tie to ST1, at 20 °C |   |   |   | 13.3979 | mΩ |   |   |   |   |
| Same, at 25 °C |   |   |   | 13.6612 | mΩ |   |   |   |   |
| Same, at 60 °C |   |   |   | 15.5041 | mΩ |   |   |   |   |
| Measured: slope of offset against current, CH3 and CH4 at 66 °C |   |   |   | 13.5937 | mΩ |   |   |   |   |
| Offset at 1.93 A, 25 °C, calculated |   |   |   | 26.3661 | mV |   |   |   |   |
| Offset at 1.93 A, 60 °C, calculated |   |   |   | 29.9229 | mV |   |   |   |   |
| Hopper channels: largest shift in any load state |   |   |   | 0.7 | counts |   |   |   |   |
| Failing readings in test 4.3 |   |   |   | 7 | of 180 |   |   |   |   |
| An offset at the probe return raises the ADC voltage by offset x pull-up / (pull-up + probe). It is therefore largest for a hot (low resistance) probe and makes the probe read cold. Hopper returns go to AGND and do not move. The effect stayed with J6 when the test plugs were swapped. |   |   |   |   |   |   |   |   |   |

**Sheet: R21 on 0104**

| Single-board fault: DVT-B-0104 CH2 |   |   |   |   |   |
|---|---|---|---|---|---|
| Pull-up resistance implied by the 66 °C set point at 25 °C chamber (leakage negligible there). |   |   |   |   |   |
| Board | Channel | Implied pull-up, Ω | Off nominal | Inside 1%? |   |
| DVT-B-0101 | CH1 | 9959.73 | -0.004 | Yes | R21 was hand-replaced on 18 February from the lab drawer. |
| DVT-B-0101 | CH2 | 10015.7 | 0.0016 | Yes | The count implies about 10.3 kΩ, outside the 1% part on the BOM. |
| DVT-B-0101 | CH3 | 10033.2 | 0.0033 | Yes | The other 23 channels use the reeled 420-10002 and are within 0.6%. |
| DVT-B-0101 | CH4 | 10022.7 | 0.0023 | Yes | CH2 is off at all three chamber temperatures, loads off. |
| DVT-B-0102 | CH1 | 9991.12 | -0.0009 | Yes | No design change follows from this. Replace R21 and retest. |
| DVT-B-0102 | CH2 | 10052.6 | 0.0053 | Yes |   |
| DVT-B-0102 | CH3 | 9973.66 | -0.0026 | Yes |   |
| DVT-B-0102 | CH4 | 10022.7 | 0.0023 | Yes |   |
| DVT-B-0103 | CH1 | 10024.4 | 0.0024 | Yes |   |
| DVT-B-0103 | CH2 | 9999.87 | -0 | Yes |   |
| DVT-B-0103 | CH3 | 10003.4 | 0.0003 | Yes |   |
| DVT-B-0103 | CH4 | 9951.03 | -0.0049 | Yes |   |
| DVT-B-0104 | CH1 | 9984.13 | -0.0016 | Yes |   |
| DVT-B-0104 | CH2 | 10329.2 | 0.0329 | NO |   |
| DVT-B-0104 | CH3 | 9942.35 | -0.0058 | Yes |   |
| DVT-B-0104 | CH4 | 10008.6 | 0.0009 | Yes |   |
| DVT-B-0105 | CH1 | 9989.37 | -0.0011 | Yes |   |
| DVT-B-0105 | CH2 | 10013.9 | 0.0014 | Yes |   |
| DVT-B-0105 | CH3 | 9978.89 | -0.0021 | Yes |   |
| DVT-B-0105 | CH4 | 10029.7 | 0.003 | Yes |   |
| DVT-B-0106 | CH1 | 10015.7 | 0.0016 | Yes |   |
| DVT-B-0106 | CH2 | 9971.92 | -0.0028 | Yes |   |
| DVT-B-0106 | CH3 | 10022.7 | 0.0023 | Yes |   |
| DVT-B-0106 | CH4 | 9980.64 | -0.0019 | Yes |   |
| Largest \|deviation\|, other 23 |   |   | 0.0058 |   |   |

**Sheet: Clamps**

| Clamp selection against ERS 6.3.5 and 6.3.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values from the Clamp parts tab (R. Smith, 16 March 2026). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Type | Package | Stand-off, V | Max leakage 25 °C, µA | Max leakage 85 °C, µA | Clamping at 1 A, V | IEC 61000-4-2 contact | Unit cost, \$ | a) stand-off ≥ 3.6 V | b) clamping ≤ 12 V | c) rated ≥ ±8 kV | 6.3.8 at -20 °C | Result |
| 410-20518 | TVS, unidirectional, 200 W (Rev B) | SOD-123FL | 5 | 400 | not specified | 8.1 | ±30 kV | 0.112 | Yes | Yes | Yes | NO | Reject |
| 410-20533 | TVS, unidirectional, 200 W | SOD-123FL | 12 | 1 | 5 | 15.2 | ±30 kV | 0.112 | Yes | NO | Yes | NO | Reject |
| 410-20771 | ESD protection diode, unidirectional | SOD-323 | 5 | 0.05 | 0.2 | 9.8 | ±30 kV | 0.048 | Yes | Yes | Yes | Yes | USE |
| 410-20116 | Dual switching diode, clamp to rails | SOT-23 | 75 | 0.005 | 0.08 | not specified | not rated | 0.039 | Yes | NO | NO | Not run | Reject |
| 410-20116: "not specified" clamping voltage and no ESD rating are both treated as not met. Its 85 °C leakage figure is the 150 °C data-sheet limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 410-20771 is in a different package from Rev B (SOD-323, not SOD-123FL), so the land pattern changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Worst case 6.3.8**

| ERS 6.3.8 worst-case error: sum of magnitudes, control box at 60 °C, all loads on |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each term is the larger of the plus and minus effect on reported temperature, °C. Yellow cells set the case. |   |   |   |   |   |   |   |   |   |   |   |
| Rev C as proposed: 410-20771 clamps, J6 returns on AGND |   |   |   |   |   |   |   |   |   |   |   |
| Clamp leakage, µA |   |   | 0.2 |   | Return offset, mV |   | 0.006 |   | Data-sheet maximum at 85 °C. Offset = two probe currents in the new AGND run. |   |   |
| Probe °C | Probe R, Ω | x = R/(R+Rpu) | Limit | Pull-up tolerance | Pull-up drift | ADC error | Clamp leakage | Return offset | Sum | Margin | Meets? |
| -20 | 97005.2 | 0.9065 | 0.5 | 0.173 | 0.0604 | 0.0995 | 0.1115 | 0 | 0.4444 | 0.0556 | Yes |
| -10 | 55302.9 | 0.8469 | 0.5 | 0.1847 | 0.0644 | 0.0693 | 0.0727 | 0 | 0.3911 | 0.1089 | Yes |
| -7 | 47049.8 | 0.8247 | 0.5 | 0.1882 | 0.0657 | 0.0634 | 0.0647 | 0 | 0.3821 | 0.1179 | Yes |
| 0 | 32650.4 | 0.7655 | 0.5 | 0.1967 | 0.0687 | 0.0533 | 0.0506 | 0 | 0.3694 | 0.1306 | Yes |
| 4 | 26687.1 | 0.7274 | 0.5 | 0.2017 | 0.0704 | 0.0495 | 0.0446 | 0.0001 | 0.3663 | 0.1337 | Yes |
| 10 | 19902.9 | 0.6656 | 0.5 | 0.2093 | 0.073 | 0.0457 | 0.0378 | 0.0001 | 0.3659 | 0.1341 | Yes |
| 25 | 9999.85 | 0.5 | 0.8 | 0.2289 | 0.0799 | 0.0445 | 0.0276 | 0.0001 | 0.3811 | 0.4189 | Yes |
| 50 | 3601.03 | 0.2648 | 0.8 | 0.264 | 0.0922 | 0.066 | 0.0217 | 0.0002 | 0.444 | 0.356 | Yes |
| 66 | 2010.76 | 0.1674 | 0.8 | 0.288 | 0.1005 | 0.1006 | 0.0209 | 0.0003 | 0.5104 | 0.2896 | Yes |
| 70 | 1751.58 | 0.1491 | 0.8 | 0.2942 | 0.1027 | 0.113 | 0.0209 | 0.0004 | 0.5311 | 0.2689 | Yes |
| Rev B as built: highest leakage measured at 60 °C, J6 returns on PGND |   |   |   |   |   |   |   |   |   |   |   |
| Clamp leakage, µA |   |   | 4.1928 |   | Return offset, mV |   | 29.9229 |   | Measured leakage, not the data-sheet limit, so the real limit case is worse. |   |   |
| Probe °C | Probe R, Ω | x = R/(R+Rpu) | Limit | Pull-up tolerance | Pull-up drift | ADC error | Clamp leakage | Return offset | Sum | Margin | Meets? |
| -20 | 97005.2 | 0.9065 | 0.5 | 0.173 | 0.0604 | 0.0995 | 2.2388 | 0.1729 | 2.7446 | -2.2446 | NO |
| -10 | 55302.9 | 0.8469 | 0.5 | 0.1847 | 0.0644 | 0.0693 | 1.4906 | 0.1975 | 2.0065 | -1.5065 | NO |
| -7 | 47049.8 | 0.8247 | 0.5 | 0.1882 | 0.0657 | 0.0634 | 1.3334 | 0.2067 | 1.8573 | -1.3573 | NO |
| 0 | 32650.4 | 0.7655 | 0.5 | 0.1967 | 0.0687 | 0.0533 | 1.0501 | 0.2326 | 1.6014 | -1.1014 | NO |
| 4 | 26687.1 | 0.7274 | 0.5 | 0.2017 | 0.0704 | 0.0495 | 0.9291 | 0.2509 | 1.5015 | -1.0015 | NO |
| 10 | 19902.9 | 0.6656 | 0.5 | 0.2093 | 0.073 | 0.0457 | 0.7887 | 0.2843 | 1.401 | -0.901 | NO |
| 25 | 9999.85 | 0.5 | 0.8 | 0.2289 | 0.0799 | 0.0445 | 0.5803 | 0.4129 | 1.3466 | -0.5466 | NO |
| 50 | 3601.03 | 0.2648 | 0.8 | 0.264 | 0.0922 | 0.066 | 0.4568 | 0.8911 | 1.77 | -0.97 | NO |
| 66 | 2010.76 | 0.1674 | 0.8 | 0.288 | 0.1005 | 0.1006 | 0.4404 | 1.5201 | 2.4497 | -1.6497 | NO |
| 70 | 1751.58 | 0.1491 | 0.8 | 0.2942 | 0.1027 | 0.113 | 0.4402 | 1.7375 | 2.6876 | -1.8876 | NO |
| Alternative: 410-20533 clamp, J6 returns on AGND |   |   |   |   |   |   |   |   |   |   |   |
| Clamp leakage, µA |   |   | 5 |   | Return offset, mV |   | 0.006 |   | Same footprint as Rev B. |   |   |
| Probe °C | Probe R, Ω | x = R/(R+Rpu) | Limit | Pull-up tolerance | Pull-up drift | ADC error | Clamp leakage | Return offset | Sum | Margin | Meets? |
| -20 | 97005.2 | 0.9065 | 0.5 | 0.173 | 0.0604 | 0.0995 | 2.6482 | 0 | 2.9811 | -2.4811 | NO |
| -10 | 55302.9 | 0.8469 | 0.5 | 0.1847 | 0.0644 | 0.0693 | 1.7701 | 0 | 2.0885 | -1.5885 | NO |
| -7 | 47049.8 | 0.8247 | 0.5 | 0.1882 | 0.0657 | 0.0634 | 1.5846 | 0 | 1.902 | -1.402 | NO |
| 0 | 32650.4 | 0.7655 | 0.5 | 0.1967 | 0.0687 | 0.0533 | 1.2498 | 0 | 1.5685 | -1.0685 | NO |
| 4 | 26687.1 | 0.7274 | 0.5 | 0.2017 | 0.0704 | 0.0495 | 1.1064 | 0.0001 | 1.4281 | -0.9281 | NO |
| 10 | 19902.9 | 0.6656 | 0.5 | 0.2093 | 0.073 | 0.0457 | 0.9399 | 0.0001 | 1.268 | -0.768 | NO |
| 25 | 9999.85 | 0.5 | 0.8 | 0.2289 | 0.0799 | 0.0445 | 0.6922 | 0.0001 | 1.0457 | -0.2457 | NO |
| 50 | 3601.03 | 0.2648 | 0.8 | 0.264 | 0.0922 | 0.066 | 0.5453 | 0.0002 | 0.9676 | -0.1676 | NO |
| 66 | 2010.76 | 0.1674 | 0.8 | 0.288 | 0.1005 | 0.1006 | 0.5259 | 0.0003 | 1.0153 | -0.2153 | NO |
| 70 | 1751.58 | 0.1491 | 0.8 | 0.2942 | 0.1027 | 0.113 | 0.5257 | 0.0004 | 1.0359 | -0.2359 | NO |
| Leakage and ground offset push the reading in opposite directions, so the two faults partly cancel on Rev B when both are present. ERS 6.3.8 asks for the sum of magnitudes, which is what is shown. The leakage is applied at its full value at every probe temperature, although the node voltage falls … |   |   |   |   |   |   |   |   |   |   |   |
| The 10.0 kΩ 1% pull-ups do not need to change. They are the largest remaining term, and the total still meets 6.3.2. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 4.99k pull-up**

| Alternative: 4.99 kΩ pull-ups (420-49901), nothing else changed |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Asked by Brandon. Answer: no. |   |   |   |   |   |   |   |
| Pull-up tried, Ω |   | 4990 |   |   |   |   |   |
| Leakage used, µA |   | 3.7198 | Mean of the 24 channels at 60 °C |   |   |   |   |
| Return offset used, mV |   | 29.9229 | 1.93 A, 60 °C copper |   |   |   |   |
| Probe °C | Probe R, Ω | Leakage error, 10.0k | Leakage error, 4.99k (if firmware matched) | Offset error, 10.0k | Offset error, 4.99k (if firmware matched) | Error with firmware 2.3 as locked, no leakage or offset | Self-heating with 4.99k, °C |
| -20 | 97005 | 1.9959 | 1.8965 | -0.1729 | -0.1648 | -11.5209 | 0.0338 |
| -10 | 55303 | 1.3258 | 1.2202 | -0.1975 | -0.1824 | -12.2775 | 0.0552 |
| -7 | 47050 | 1.1853 | 1.0778 | -0.2067 | -0.1887 | -12.5099 | 0.0631 |
| 0 | 32650 | 0.933 | 0.8208 | -0.2324 | -0.2052 | -13.0614 | 0.0837 |
| 4 | 26687 | 0.825 | 0.7101 | -0.2508 | -0.2168 | -13.3829 | 0.0965 |
| 25 | 10000 | 0.5144 | 0.3842 | -0.4132 | -0.3106 | -15.1431 | 0.1615 |
| 50 | 3601 | 0.4052 | 0.2552 | -0.8908 | -0.5666 | -17.3975 | 0.1771 |
| 66 | 2011 | 0.3871 | 0.2234 | -1.5233 | -0.9006 | -18.9352 | 0.1489 |
| Peak self-heating (probe R = pull-up), ERS limit 0.1 °C |   |   |   |   |   |   |   |
| 10.0 kΩ |   | 0.0907 | Meets |   |   |   |   |
| 4.99 kΩ |   | 0.1819 | FAILS |   |   |   |   |
| 1. Leakage error barely moves. Leakage is in parallel with the probe, so the error follows leakage x probe resistance / node voltage, not the pull-up value. |   |   |   |   |   |   |   |
| 2. Firmware 2.3 converts with the pull-up fixed at 10 000 Ω. With 4.99k fitted every reading is 11 °C or more low. |   |   |   |   |   |   |   |
| 3. Self-heating doubles and breaks ERS 6.3.6. |   |   |   |   |   |   |   |
| 4. The ground offset error drops only about 40%. At 60 °C and full load it would still use more than the whole 0.8 °C limit. |   |   |   |   |   |   |   |
| Alternative: widen the PGND run and leave J6 on it |   |   |   |   |   |   |   |
| Probe °C | Limit | Sum without offset | Room for offset | Offset error at 2.5 mm | Width needed, mm |   |   |
| -20 | 0.5 | 0.4444 | 0.0556 | 0.1729 | 7.7696 |   |   |
| -10 | 0.5 | 0.3911 | 0.1089 | 0.1975 | 4.5326 |   |   |
| -7 | 0.5 | 0.382 | 0.118 | 0.2067 | 4.3796 |   |   |
| 0 | 0.5 | 0.3693 | 0.1307 | 0.2326 | 4.45 |   |   |
| 4 | 0.5 | 0.3662 | 0.1338 | 0.2509 | 4.6875 |   |   |
| 10 | 0.5 | 0.3658 | 0.1342 | 0.2843 | 5.2957 |   |   |
| 25 | 0.8 | 0.381 | 0.419 | 0.4129 | 2.4638 |   |   |
| 50 | 0.8 | 0.4439 | 0.3561 | 0.8911 | 6.2552 |   |   |
| 66 | 0.8 | 0.51 | 0.29 | 1.5201 | 13.1062 |   |   |
| 70 | 0.8 | 0.5307 | 0.2693 | 1.7375 | 16.1317 |   |   |
| Widest |   |   |   |   | 16.1317 |   |   |
| The run would have to be about 16 mm wide over the full 68 mm, with no margin left. A separate AGND run removes the term. |   |   |   |   |   |   |   |

**Sheet: BOM and cost**

| Bill of material and unit cost change, 4410-100 Rev B to Rev C |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| P/N | Description | Ref des, Rev C | Qty Rev B | Qty Rev C | Unit cost, \$ | Rev B, \$ | Rev C, \$ | Note |
| 410-20518 | TVS, unidirectional, 5.0 V, 200 W | D51, D52 | 6 | 2 | 0.112 | 0.672 | 0.224 | BOM line 15. D11, D21, D31, D41 removed |
| 410-20771 | ESD protection diode, unidirectional, SOD-323 | D11, D21, D31, D41 | 0 | 4 | 0.048 | 0 | 0.192 | New BOM line |
| 4410-PCB | PCB, 2-layer, FR-4, 1 oz | - | 1 | 1 | 3.14 | 3.14 | 3.14 | BOM line 40, Rev C. Same price assumed: same size, layers, copper |
| Change per board, \$ |   |   |   |   |   |   | -0.256 |   |

**Sheet: Inputs**

| Inputs and constants |   |   |   |
|---|---|---|---|
| Yellow cells are inputs. Every other sheet reads from here. |   |   |   |
| Quantity | Value | Unit | Source |
| A (Steinhart-Hart) | 0.0011 |   | ERS 6.3.7 |
| B (Steinhart-Hart) | 0.0002 |   | ERS 6.3.7 |
| C (Steinhart-Hart) | 0 |   | ERS 6.3.7 |
| Pull-up value fixed in firmware | 10000 | Ω | ERS 6.3.7 |
| Pull-up fitted | 10000 | Ω | Schematic sht 4, R11-R41 |
| Analog rail and VREF+, +3V3A | 3.3 | V | Schematic sht 4. Measured 3.293 to 3.307 V |
| ADC full scale | 4096 | counts | 12-bit, ERS 6.3.7 |
| ADC total unadjusted error | 2 | LSB | Schematic sht 4 note, after power-up calibration |
| Pull-up tolerance | 0.01 |   | BOM line 19 |
| Pull-up temperature coefficient | 100 | ppm/°C | BOM line 19 |
| Largest control-box change from 25 °C | 35 | °C | 60 °C upper limit, ERS 6.3.3 (5 °C lower limit is only 20 °C away) |
| Limit, -20 to +10 °C | 0.5 | °C | ERS 6.3.2 |
| Limit, above +10 to +70 °C | 0.8 | °C | ERS 6.3.2 |
| PGND length, J6 return tie to ST1 | 68 | mm | PCB Detail C |
| PGND width | 2.5 | mm | PCB Detail C |
| PGND copper thickness, finished | 0.035 | mm | PCB Detail C |
| Copper resistivity at 20 °C | 0 | Ω·mm | Annealed copper, standard value |
| Copper temperature coefficient | 0.0039 | 1/°C | Standard value, reference 20 °C |
| Load current, V1 | 0.41 | A | ERS 6.3.4 |
| Load current, V2 | 0.42 | A | ERS 6.3.4 |
| Load current, K1 | 0.19 | A | ERS 6.3.4 |
| Load current, M3 | 0.91 | A | ERS 6.3.4 |
| Probe dissipation constant | 3 | mW/°C | ERS 6.3.6 |
| Self-heating limit | 0.1 | °C | ERS 6.3.6 |
| New J6 AGND run, width | 5 | mm | Proposed, matches the J5 run |
| New J6 AGND run, length | 80 | mm | Assumed, about the PGND distance plus the J6 stubs. Not critical |
| All four loads on | 1.93 | A | Heat treat, ERS 6.3.3 |

**Sheet: Plot data**

| Helper table for the plots |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Limits as drawn, and test 4.3 at 66 °C grouped by channel. |   |   |   |   |   |   |   |   |   |   |
| x, °C | +limit | -limit |   |   |   |   |   |   |   |   |
| -20 | 0.5 | -0.5 |   |   |   |   |   |   |   |   |
| 10 | 0.5 | -0.5 |   |   |   |   |   |   |   |   |
| 10 | 0.8 | -0.8 |   |   |   |   |   |   |   |   |
| 70 | 0.8 | -0.8 |   |   |   |   |   |   |   |   |
| Current, A | +limit | -limit |   |   |   |   |   |   |   |   |
| 0 | 0.8 | -0.8 |   |   |   |   |   |   |   |   |
| 2 | 0.8 | -0.8 |   |   |   |   |   |   |   |   |
| Board | State | CH1 A | CH1 err | CH2 A | CH2 err | CH3 A | CH3 err | CH4 A | CH4 err | Label |
| DVT-B-0101 | L0 | 0 | -0.11 | 0 | 0.04 | 0 | 0.11 | 0 | 0.07 | 0101 CH1 |
| DVT-B-0101 | L1 | 0.41 | -0.11 | 0.41 | 0.02 | 0.42 | -0.18 | 0.4 | -0.22 | 0101 CH2 |
| DVT-B-0101 | L2 | 0.82 | -0.11 | 0.82 | 0.07 | 0.84 | -0.48 | 0.83 | -0.52 | 0101 CH3 |
| DVT-B-0101 | L3 | 1.01 | -0.12 | 1.02 | 0.02 | 1.02 | -0.62 | 1.02 | -0.67 | 0101 CH4 |
| DVT-B-0101 | L4 | 1.93 | -0.09 | 1.93 | 0.06 | 1.92 | -1.24 | 1.94 | -1.31 | 0102 CH1 |
| DVT-B-0103 | L0 | 0 | 0.05 | 0 | -0.02 | 0 | -0.02 | 0 | -0.13 | 0102 CH2 |
| DVT-B-0103 | L1 | 0.4 | 0.07 | 0.4 | -0.01 | 0.41 | -0.27 | 0.4 | -0.42 | 0102 CH3 |
| DVT-B-0103 | L2 | 0.82 | 0.04 | 0.83 | -0.05 | 0.83 | -0.57 | 0.83 | -0.71 | 0102 CH4 |
| DVT-B-0103 | L3 | 1 | 0.06 | 1.02 | -0.04 | 1.01 | -0.7 | 1.02 | -0.85 | 0103 CH1 |
| DVT-B-0103 | L4 | 1.94 | 0.04 | 1.93 | -0.03 | 1.93 | -1.36 | 1.93 | -1.44 | 0103 CH2 |
| DVT-B-0105 | L0 | 0 | -0.05 | 0 | 0.02 | 0 | -0.1 | 0 | 0.09 | 0103 CH3 |
| DVT-B-0105 | L1 | 0.42 | -0.02 | 0.41 | 0.03 | 0.41 | -0.37 | 0.42 | -0.2 | 0103 CH4 |
| DVT-B-0105 | L2 | 0.83 | -0.04 | 0.83 | 0.05 | 0.82 | -0.65 | 0.83 | -0.5 | 0104 CH1 |
| DVT-B-0105 | L3 | 1.02 | -0.04 | 1.02 | 0.03 | 1.02 | -0.78 | 1.02 | -0.63 | 0104 CH2 |
| DVT-B-0105 | L4 | 1.92 | -0.03 | 1.93 | 0.02 | 1.93 | -1.41 | 1.93 | -1.28 | 0104 CH3 |
|   |   |   |   |   |   |   |   |   |   | 0104 CH4 |
|   |   |   |   |   |   |   |   |   |   | 0105 CH1 |
| Current, A | Copper calc, mV |   |   |   |   |   |   |   |   | 0105 CH2 |
| 0 | 0 |   |   |   |   |   |   |   |   | 0105 CH3 |
| 2 | 27.3224 |   |   |   |   |   |   |   |   | 0105 CH4 |
|   |   |   |   |   |   |   |   |   |   | 0106 CH1 |
| State | Nominal A | Mean offset CH3, CH4 at 66 °C, mV |   |   |   |   |   |   |   | 0106 CH2 |
| L0 | 0 | 0 |   |   |   |   |   |   |   | 0106 CH3 |
| L1 | 0.4103 | 5.419 |   |   |   |   |   |   |   | 0106 CH4 |
| L2 | 0.8292 | 11.1284 |   |   |   |   |   |   |   |   |
| L3 | 1.0183 | 13.8379 |   |   |   |   |   |   |   |   |
| L4 | 1.9303 | 26.3371 |   |   |   |   |   |   |   |   |

… (2 more sheets in the original file: Data\_4.2, Data\_4.3)
