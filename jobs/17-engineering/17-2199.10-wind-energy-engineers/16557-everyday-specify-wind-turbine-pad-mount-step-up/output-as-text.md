# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26118-E-CAL-0014\_RA.xlsx

[Open the file](output/26118-E-CAL-0014_RA.xlsx) · Excel workbook, 24 KB

**Sheet: Summary**

| GSU rating, impedance and loss evaluation factors |   |   |   |   |
|---|---|---|---|---|
| Company | Talbot Hammond Constructors, Inc. |   |   |   |
| Project | 26118, Landsman Flats Wind, Kit Carson County, Colorado |   |   |   |
| Document | 26118-E-CAL-0014 |   |   |   |
| Revision | A, draft for internal check |   |   |   |
| Date | December 11, 2026 |   |   |   |
| Prepared | Grace Moore |   |   |   |
| Checked |   |   |   |   |
| Approved |   |   |   |   |
| Purpose |   |   |   |   |
| Sets the values that Engineering works out for specification 26118-E-SPC-0007: nameplate kVA, nominal impedance, loss evaluation factors A and B, and a few secondary values. Internal only. This file holds confidential Owner data and is not sent to bidders. |   |   |   |   |
| Method |   |   |   |   |
| Rating: highest turbine apparent power, corrected for altitude and ambient by the Owner rule, rounded up to 50 kVA. Impedance: lower bound from the 50 kA limit of the turbine breaker with -7.5% tolerance, upper bound from the collector study. Factors: present worth of energy losses over the … |   |   |   |   |
| Results |   |   |   |   |
| Value | Result | Unit | SPC-0007 clause | Basis |
| Nameplate rating | 3300 | kVA | 4.1.1 | 3,111 kVA at 1,482 m and 32 °C average ambient |
| Nominal impedance, ±7.5% | 0.0625 | - | 4.4.1 | Allowed range 5.97% to 6.50% nominal. Study model used 6.0%. |
| Loss factor A | 3070 | \$/kW | Attachment C, C2 | No-load loss, 20 °C |
| Loss factor B | 890 | \$/kW | Attachment C, C2 | Load loss at nameplate kVA, 85 °C |
| Impedance in tolerance, lowest | 0.0578 | - | 4.4.1 |   |
| Impedance in tolerance, highest | 0.0672 | - | 4.4.1 |   |
| LV fault current, highest | 47.762 | kA | 4.4.2 | Limit 50 kA |
| GSU quantity | 47 | - | 1.1.2 | 45 installed, 2 spares |
| Rated LV current | 2761.24 | A | 5.10.1 |   |
| Rated HV current | 55.2248 | A | 4.10.1 |   |
| HV current on lowest tap | 58.1314 | A | 4.9.5 | Specified as 58 A |
| Inrush point, 0.1 s | 662.698 | A | 4.10.1 |   |
| Inrush point, 0.01 s | 1380.62 | A | 4.10.1 |   |
| Highest V/Hz in service | 1.0948 | pu | 4.3.1 | Specified as 1.10 pu |
| Peak fault current, HV | 36.2334 | kA | 4.9.2 | Specified as 40 kA |
| Harmonic loss factor | 1.3101 | - | 3.3.2 |   |
| All checks in this file | OK |   |   |   |
| Points for the checker |   |   |   |   |
| B depends on the nameplate kVA. If the rating changes, B changes with it, in proportion to 1 / kVA². The impedance lower bound also moves with the rating. Both update from the Inputs sheet. The nominal impedance is the one value chosen by judgment. |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = entered value. All other sheets calculate from this sheet. |   |   |   |
| Input | Value | Unit | Source |
| Turbine and LV side |   |   |   |
| Rated active power | 2800 | kW | NWS-0417-US Rev 05, section 2 |
| Power factor at rated power, lowest | 0.9 | - | NWS-0417-US Rev 05, section 2 |
| Reactive power limit | 1356 | kvar | NWS-0417-US Rev 05, section 2 |
| Rated LV voltage | 690 | V | NWS-0417-US Rev 05, section 2 |
| Maximum continuous LV current | 2603 | A | NWS-0417-US Rev 05, section 2 |
| LV fault limit (main breaker Q1) | 50 | kA | NWS-0417-US Rev 05, 5.3: rated LV voltage, infinite HV bus, lowest impedance in tolerance |
| Highest nominal impedance, turbine supplier | 0.07 | - | NWS-0417-US Rev 05, 5.4 |
| Continuous LV voltage, highest | 1.1 | pu | NWS-0417-US Rev 05, section 3 |
| Lowest continuous frequency | 59 | Hz | NWS-0417-US Rev 05, section 3 |
| Site |   |   |   |
| Highest GSU pad in the build (T-41) | 4862 | ft | 26118-E-CAL-0011 Rev 1, WTG\_Schedule, BUILD rows only; agrees with 26118-G-DBM-0001 Rev 2, section 2 |
| Maximum 24-hour average ambient | 32 | °C | 26118-G-DBM-0001 Rev 2, section 2 |
| Turbines in the build | 45 | - | 26118-G-DBM-0001 Rev 2, section 1; BUILD count in 26118-E-CAL-0011 Rev 1 |
| Owner rating rules |   |   |   |
| Altitude correction above 1,000 m | 0.004 | per 100 m | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.2.2 |
| Altitude base | 1000 | m | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.2.2 |
| Ambient correction above 30 °C average | 0.015 | per °C | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.2.2 |
| Ambient base | 30 | °C | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.2.2 |
| Rounding step, upward | 50 | kVA | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.2.2 |
| Installed GSUs per spare | 25 | - | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.1.1 |
| Collector system |   |   |   |
| Nominal HV voltage | 34.5 | kV | 26118-G-DBM-0001 Rev 2, section 3 |
| Highest HV voltage at a GSU | 1.043 | pu | 26118-E-CAL-0011 Rev 1, Summary item 4 |
| Nominal impedance range covered by the study, low | 0.0575 | - | 26118-E-CAL-0011 Rev 1, Summary item 7 |
| Nominal impedance range covered by the study, high | 0.065 | - | 26118-E-CAL-0011 Rev 1, Summary item 7 |
| GSU X/R in the study | 9 | - | 26118-E-CAL-0011 Rev 1, Summary item 7 |
| Highest fault current at a GSU (line to ground, T-18) | 15 | kA | 26118-E-CAL-0011 Rev 1, Summary item 6 |
| X/R at T-18 | 9.1 | - | 26118-E-CAL-0011 Rev 1, Summary item 6 |
| Inrush multiple at 0.1 s | 12 | x FLA | 26118-E-CAL-0011 Rev 1, Summary item 11 |
| Inrush multiple at 0.01 s | 25 | x FLA | 26118-E-CAL-0011 Rev 1, Summary item 11 |
| Impedance tolerance, two-winding, above 2.5% | 0.075 | ± | IEEE C57.12.00, tolerance on impedance |
| Loss evaluation (confidential, not for bidders) |   |   |   |
| Energy value, flat | 31.4 | \$/MWh | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.3.2 |
| Evaluation period | 25 | years | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.3.2; end-of-year payments, no escalation |
| Discount rate | 0.075 | per year | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.3.2 |
| Energized hours | 8760 | h/year | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.3.3 |
| Power factor for factor B | 0.98 | - | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.3.3 |
| Rounding of A and B | 10 | \$/kW | EPC Exhibit B-4 Section 7, Sept 30, 2026, 7.3.1 |

**Sheet: Rating\_Impedance**

| kVA rating and impedance |   |   |   |
|---|---|---|---|
| 1. kVA rating |   |   |   |
| Step | Value | Unit | Method or note |
| Maximum apparent power, from P and power factor | 3111.11 | kVA | P / pf |
| Maximum apparent power, from P and Q | 3111.07 | kVA | Check on the line above |
| Maximum apparent power, from LV current | 3110.88 | kVA | Check on the line above |
| Maximum apparent power used | 3111.11 | kVA | Highest of the three |
| Highest pad elevation | 1481.94 | m |   |
| Altitude correction | 0.0193 | - | 0.4% per 100 m above 1,000 m |
| Ambient correction | 0.03 | - | 1.5% per °C above 30 °C |
| Capability factor at site | 0.9513 | - | Site capability per nameplate kVA |
| Nameplate kVA needed | 3270.38 | kVA |   |
| Nameplate kVA needed, corrections added | 3264.42 | kVA | Other reading of the Owner rule. Same rounded result. |
| Selected nameplate rating | 3300 | kVA | Rounded up to the next 50 kVA |
| Capability at site | 3139.29 | kVA | Covers NWS-0417-US 5.1 (rating under site conditions) |
| Check: capability at site covers the turbine | OK |   |   |
| 2. Impedance |   |   |   |
| Step | Value | Unit | Method or note |
| Rated LV current | 2761.24 | A |   |
| Lowest actual impedance for the LV fault limit | 0.0552 | - | Infinite HV bus, rated voltage |
| Lowest nominal impedance | 0.0597 | - | Allows for -7.5% tolerance |
| Lower bound of nominal impedance | 0.0597 | - | LV fault limit governs over the study |
| Upper bound of nominal impedance | 0.065 | - | The study governs over the turbine supplier |
| Selected nominal impedance | 0.0625 | - | Design choice: middle of the allowed range, rounded to 0.25%. Leaves margin on both sides. The common 5.75% fails the LV fault limit. |
| Lowest impedance in tolerance | 0.0578 | - |   |
| Highest impedance in tolerance | 0.0672 | - |   |
| LV fault current at lowest impedance | 47.762 | kA | Infinite HV bus, rated voltage |
| Margin to the breaker rating | 0.0448 | - |   |
| Check: nominal within bounds and fault current within limit | OK |   |   |
| Sensitivity to nominal impedance |   |   |   |
| Nominal impedance | LV fault, kA | Meets 50 kA | Within study range 5.75% to 6.50% |
| 0.0575 | 51.9152 | No | Yes |
| 0.06 | 49.7521 | Yes | Yes |
| 0.0625 | 47.762 | Yes | Yes |
| 0.065 | 45.925 | Yes | Yes |
| 0.07 | 42.6446 | Yes | No |

**Sheet: Loss\_Factors**

| Loss evaluation factors A and B |   |   |   |   |
|---|---|---|---|---|
| Confidential inputs. Only the rounded A and B go to bidders. |   |   |   |   |
| Step | Value | Unit | Method or note |   |
| Present worth factor | 11.1469 | years | Uniform series, end-of-year payments |   |
| Value of 1 kW for 1 hour per year, whole period | 0.35 | \$/(kWh/yr) | Energy value x present worth factor |   |
| Factor A, exact | 3066.12 | \$/kW | 8,760 h/year |   |
| Factor A | 3070 | \$/kW | Nearest \$10/kW |   |
| Equivalent full-load hours | 2531.9 | h/year | Sum of hours x (load in pu of nameplate)², table below |   |
| Loss factor | 0.289 | - |   |   |
| Factor B, exact | 886.2 | \$/kW |   |   |
| Factor B | 890 | \$/kW | Nearest \$10/kW |   |
| Check: hours in table | OK |   | Table hours add up to 8,760 |   |
| Mean net power | 1377.2 | kW | For information |   |
| Owner power duration table: LFW\_WTG\_Power\_Duration\_P50.csv, energy assessment rev 3, 2026-08-21 |   |   |   |   |
| Average turbine, net power at LV terminals, P50. No bin average above rated power. Load loss at nameplate kVA, rated voltage, pf 0.98. |   |   |   |   |
| Bin, kW | Mean power, kW | Hours per year | Load, pu of nameplate | Equivalent hours |
| 0 | 0 | 1037.6 | 0 | 0 |
| 0-100 | 69 | 279.1 | 0.0213 | 0.1271 |
| 100-200 | 147 | 446.5 | 0.0455 | 0.9225 |
| 200-300 | 251 | 336.5 | 0.0776 | 2.027 |
| 300-400 | 349 | 352.6 | 0.1079 | 4.1063 |
| 400-500 | 450 | 260 | 0.1391 | 5.0341 |
| 500-600 | 550 | 276.3 | 0.1701 | 7.9915 |
| 600-700 | 650 | 273.6 | 0.201 | 11.0526 |
| 700-800 | 748 | 214.6 | 0.2313 | 11.4803 |
| 800-900 | 850 | 216.3 | 0.2628 | 14.9422 |
| 900-1000 | 949 | 208 | 0.2934 | 17.9108 |
| 1000-1100 | 1049 | 217.1 | 0.3244 | 22.8418 |
| 1100-1200 | 1147 | 180.4 | 0.3547 | 22.6926 |
| 1200-1300 | 1249 | 170.5 | 0.3862 | 25.4313 |
| 1300-1400 | 1350 | 169.3 | 0.4174 | 29.5015 |
| 1400-1500 | 1451 | 167.7 | 0.4487 | 33.7589 |
| 1500-1600 | 1551 | 165.8 | 0.4796 | 38.1354 |
| 1600-1700 | 1649 | 155 | 0.5099 | 40.2989 |
| 1700-1800 | 1750 | 161.2 | 0.5411 | 47.2021 |
| 1800-1900 | 1851 | 150.2 | 0.5724 | 49.2043 |
| 1900-2000 | 1949 | 147.5 | 0.6027 | 53.5717 |
| 2000-2100 | 2049 | 152.5 | 0.6336 | 61.2172 |
| 2100-2200 | 2150 | 141.3 | 0.6648 | 62.451 |
| 2200-2300 | 2250 | 190.8 | 0.6957 | 92.3556 |
| 2300-2400 | 2349 | 184.1 | 0.7263 | 97.127 |
| 2400-2500 | 2450 | 183.9 | 0.7576 | 105.544 |
| 2500-2600 | 2550 | 169.4 | 0.7885 | 105.321 |
| 2600-2700 | 2649 | 387.1 | 0.8191 | 259.721 |
| 2700-2800 | 2764 | 689.8 | 0.8547 | 503.871 |
| 2800 | 2800 | 1075.3 | 0.8658 | 806.057 |
| Total |   | 8760 |   | 2531.9 |

**Sheet: Other\_Values**

| Other calculated values used in the specification |   |   |   |
|---|---|---|---|
| 1. Quantity and currents |   |   |   |
| Step | Value | Unit | Method or note |
| Spare GSUs | 2 | - | One for each 25 installed or part of 25 |
| Total GSUs | 47 | - |   |
| Rated HV current, center tap | 55.2248 | A |   |
| HV current at rated kVA, lowest tap (-5%) | 58.1314 | A | Continuous duty of the fuses |
| Inrush point at 0.1 s | 662.698 | A |   |
| Inrush point at 0.01 s | 1380.62 | A |   |
| Direct current in LV phase | 13.015 | A | 0.5% (NWS-0417-US section 2) on maximum current |
| 2. HV short-circuit design level |   |   |   |
| Step | Value | Unit | Method or note |
| First-cycle peak factor at T-18 | 2.4156 | - | X/R 9.1 |
| First-cycle peak at the highest fault current | 36.2334 | kA | Specified: 16 kA rms, 40 kA peak, 0.5 s (backup clearing). Rounded up from 15.0 kA. |
| 3. LV voltage against the 1.10 pu requirement |   |   |   |
| Step | Value | Unit | Method or note |
| Load in pu of nameplate | 0.9428 | pu | 3,111 kVA, 0.90 overexcited |
| Reactance at highest impedance in tolerance | 0.0668 | pu | X/R 9 |
| Resistance at highest impedance in tolerance | 0.0074 | pu |   |
| Highest LV voltage in service | 1.0766 | pu | HV at 1.043 pu, highest impedance |
| Volts per hertz at lowest continuous frequency | 1.0948 | pu | 59.0 Hz |
| Check: 1.10 pu V/Hz covers service | OK |   |   |
| 4. Harmonic loss factor (IEEE C57.110, winding eddy loss) |   |   |   |
| Harmonic order h | Current, % | (I\_h)² h² | Source: NWS-0417-US Rev 05, Table 4, percent of 2,343 A |
| 1 | 100 | 1 |   |
| 5 | 2.1 | 0.011 |   |
| 7 | 1.6 | 0.0125 |   |
| 11 | 1 | 0.0121 |   |
| 13 | 0.9 | 0.0137 |   |
| 17 | 0.6 | 0.0104 |   |
| 19 | 0.5 | 0.009 |   |
| 23 | 0.5 | 0.0132 |   |
| 25 | 0.4 | 0.01 |   |
| 29 | 0.3 | 0.0076 |   |
| 31 | 0.3 | 0.0086 |   |
| 35 | 0.2 | 0.0049 |   |
| 37 | 0.2 | 0.0055 |   |
| 39 | 0.1 | 0.0015 |   |
| 41 | 0.7 | 0.0824 |   |
| 43 | 0.7 | 0.0906 |   |
| 47 | 0.2 | 0.0088 |   |
| 49 | 0.2 | 0.0096 |   |
| Total harmonic distortion | 0.0334 | - | Agrees with 3.3% in the source |
| Harmonic loss factor | 1.3101 | - | No correction for skin effect |

## 26118-E-SPC-0007\_RA.docx

[Open the file](output/26118-E-SPC-0007_RA.docx) · Word document, 375 KB

**Talbot Hammond Constructors, Inc.**

Power & Renewables Group

Purchase Specification

Generator Step-Up Transformers, Pad-Mounted

3,300 kVA, 34.5 kV delta to 690Y/398 V, natural ester filled

| Project         | Landsman Flats Wind, Kit Carson County, Colorado |
|-----------------|--------------------------------------------------|
| Project number  | 26118                                            |
| Owner           | Landsman Flats Wind, LLC                         |
| Document number | 26118-E-SPC-0007                                 |
| Revision        | A                                                |
| Date            | December 11, 2026                                |

**Signatures**

|          | Name        | Signature | Date |
|----------|-------------|-----------|------|
| Prepared | Grace Moore |           |      |
| Checked  |             |           |      |
| Approved |             |           |      |

**Revisions**

| Rev | Date              | Description                                        | Prepared | Checked | Approved |
|-----|-------------------|----------------------------------------------------|----------|---------|----------|
| A   | December 11, 2026 | Draft for internal check. Not released to bidders. | G. Moore |         |          |

Contents

[1 Scope [4](#scope)](#scope)

[1.1 Equipment [4](#equipment)](#equipment)

[1.2 Division of supply [4](#division-of-supply)](#division-of-supply)

[2 Codes and standards [5](#codes-and-standards)](#codes-and-standards)

[2.1 Applicable standards [5](#applicable-standards)](#applicable-standards)

[2.2 Order of precedence [5](#order-of-precedence)](#order-of-precedence)

[3 Service conditions [6](#service-conditions)](#service-conditions)

[3.1 Site environment [6](#site-environment)](#site-environment)

[3.2 34.5 kV collector system [6](#kv-collector-system)](#kv-collector-system)

[3.3 Turbine side and loading [7](#turbine-side-and-loading)](#turbine-side-and-loading)

[3.4 Time before energization [7](#time-before-energization)](#time-before-energization)

[4 Rating and performance [8](#rating-and-performance)](#rating-and-performance)

[4.1 kVA rating and temperature rise [8](#kva-rating-and-temperature-rise)](#kva-rating-and-temperature-rise)

[4.2 Voltages, taps and connection [8](#voltages-taps-and-connection)](#voltages-taps-and-connection)

[4.3 Operation above rated voltage and as a step-up transformer [8](#operation-above-rated-voltage-and-as-a-step-up-transformer)](#operation-above-rated-voltage-and-as-a-step-up-transformer)

[4.4 Impedance [8](#impedance)](#impedance)

[4.5 Insulation levels [9](#insulation-levels)](#insulation-levels)

[4.6 Losses [9](#losses)](#losses)

[4.7 Short-circuit strength [9](#short-circuit-strength)](#short-circuit-strength)

[4.8 Sound level [9](#sound-level)](#sound-level)

[4.9 HV loop, switch and fuse ratings [9](#hv-loop-switch-and-fuse-ratings)](#hv-loop-switch-and-fuse-ratings)

[4.10 Inrush [10](#inrush)](#inrush)

[4.11 Cold start [10](#cold-start)](#cold-start)

[5 Design and construction [10](#design-and-construction)](#design-and-construction)

[5.1 Core and windings [10](#core-and-windings)](#core-and-windings)

[5.2 Insulating liquid [10](#insulating-liquid)](#insulating-liquid)

[5.3 Tank and radiators [10](#tank-and-radiators)](#tank-and-radiators)

[5.4 Cabinet [11](#cabinet)](#cabinet)

[5.5 Dimensions, base and weight [11](#dimensions-base-and-weight)](#dimensions-base-and-weight)

[5.6 HV terminals [12](#hv-terminals)](#hv-terminals)

[5.7 Load-break switch [12](#load-break-switch)](#load-break-switch)

[5.8 Tap changer [12](#tap-changer)](#tap-changer)

[5.9 Fuses [12](#fuses)](#fuses)

[5.10 LV terminals [13](#lv-terminals)](#lv-terminals)

[5.11 Grounding [13](#grounding)](#grounding)

[5.12 Lifting, jacking and anchoring [13](#lifting-jacking-and-anchoring)](#lifting-jacking-and-anchoring)

[5.13 Finish [13](#finish)](#finish)

[5.14 Nameplate and labels [14](#nameplate-and-labels)](#nameplate-and-labels)

[6 Accessories and controls [14](#accessories-and-controls)](#accessories-and-controls)

[6.1 Gauges and fittings [14](#gauges-and-fittings)](#gauges-and-fittings)

[6.2 Signals to the turbine controller [14](#signals-to-the-turbine-controller)](#signals-to-the-turbine-controller)

[6.3 Terminal box and wiring [15](#terminal-box-and-wiring)](#terminal-box-and-wiring)

[7 Tests and inspection [15](#tests-and-inspection)](#tests-and-inspection)

[7.1 Factory tests [15](#factory-tests)](#factory-tests)

[7.2 Witnessing [16](#witnessing)](#witnessing)

[7.3 Failure and non-conformance [17](#failure-and-non-conformance)](#failure-and-non-conformance)

[7.4 Field tests by the Buyer [17](#field-tests-by-the-buyer)](#field-tests-by-the-buyer)

[8 Submittals [17](#submittals)](#submittals)

[8.1 General [17](#general)](#general)

[8.2 Documents with the bid [17](#documents-with-the-bid)](#documents-with-the-bid)

[8.3 Documents after order [17](#documents-after-order)](#documents-after-order)

[9 Packing, delivery and storage [18](#packing-delivery-and-storage)](#packing-delivery-and-storage)

[9.1 Lots and dates [18](#lots-and-dates)](#lots-and-dates)

[9.2 Shipping condition [19](#shipping-condition)](#shipping-condition)

[9.3 Unloading [19](#unloading)](#unloading)

[9.4 Storage without power [19](#storage-without-power)](#storage-without-power)

[10 Quality, spare parts and warranty [19](#quality-spare-parts-and-warranty)](#quality-spare-parts-and-warranty)

[10.1 Quality [19](#quality)](#quality)

[10.2 Spare parts [20](#spare-parts)](#spare-parts)

[10.3 Warranty [20](#warranty)](#warranty)

[Attachment A: Data sheet [21](#_Toc26118061)](#_Toc26118061)

[Attachment B: Bidder’s data and guarantees [26](#_Toc26118062)](#_Toc26118062)

[Guaranteed values [26](#_Toc26118063)](#_Toc26118063)

[Design data [27](#_Toc26118064)](#_Toc26118064)

[HV switch, fuses and terminals [28](#_Toc26118065)](#_Toc26118065)

[Accessory set points [28](#_Toc26118066)](#_Toc26118066)

[Dimensions, weights and shipping [28](#_Toc26118067)](#_Toc26118067)

[Materials and sub-suppliers [29](#_Toc26118068)](#_Toc26118068)

[Delivery and experience [29](#_Toc26118069)](#_Toc26118069)

[Attachment C: Evaluation and exceptions [30](#_Toc26118070)](#_Toc26118070)

[C1. Technical compliance [30](#_Toc26118071)](#_Toc26118071)

[C2. Loss evaluation [30](#_Toc26118072)](#_Toc26118072)

[C3. Exception form [31](#_Toc26118073)](#_Toc26118073)

#### Scope

##### Equipment

1.  This specification covers three-phase, pad-mounted, compartmental generator step-up transformers (GSUs) for a wind farm of 45 turbines. One GSU stands on a precast box pad beside each turbine tower. It raises the turbine output from 690 V to the 34.5 kV underground collector system. The collector cables loop through the GSUs.

2.  The quantity is 47 GSUs: 45 installed and 2 spares.

3.  All 47 GSUs shall be of one design, with identical fuses, terminals, settings and outline, so that any GSU can be set at any turbine position without change.

4.  “Buyer” is Talbot Hammond Constructors, Inc. “Owner” is Landsman Flats Wind, LLC. “Seller” is the supplier holding the purchase order for the GSUs. A “business day” is Monday to Friday, less U.S. federal holidays.

##### Division of supply

5.  Supply and installation are divided as follows. The Seller shall supply every item marked “Seller”.

| Item                                                                                     | Supplied by | Installed by                |
|------------------------------------------------------------------------------------------|-------------|-----------------------------|
| GSU, complete, liquid-filled, with internal switch and fuses                             | Seller      | Buyer                       |
| HV bushings, parking stands, bushing protective caps                                     | Seller      | Seller                      |
| LV spade terminals and their supports                                                    | Seller      | Seller                      |
| Gauges, contacts, temperature sensor, contact terminal box and all wiring inside the GSU | Seller      | Seller                      |
| Compartment bottom closure and base gasket                                               | Seller      | Seller, fitted for shipment |
| Hold-down clips or cleats                                                                | Seller      | Buyer                       |
| Spare parts per 10.2                                                                     | Seller      | \-                          |
| Freight to site                                                                          | Seller      | \-                          |
| Unloading, setting, field tests after setting                                            | \-          | Buyer                       |
| Elbow connectors, dead-end plugs, elbow surge arresters, HV cable                        | Buyer       | Buyer                       |
| LV cable, LV lugs and the bolting hardware for the lugs                                  | Buyer       | Buyer                       |
| Control cable from the GSU to the tower                                                  | Buyer       | Buyer                       |
| Box pad, conduit, anchor bolts, ground ring and tails, liquid containment                | Buyer       | Buyer                       |
| Padlocks                                                                                 | Owner       | Owner                       |

6.  The GSU has no LV breaker or LV switch. The turbine main breaker in the tower protects the LV cables.

7.  No auxiliary power is available at the GSU. Every accessory shall work without an external supply, apart from the wetting voltage in 6.2.2.

#### Codes and standards

##### Applicable standards

8.  The GSUs shall comply with the standards in this table, in the editions in force on the date of the purchase order.

| Standard                | Subject                                                                      |
|-------------------------|------------------------------------------------------------------------------|
| IEEE C57.12.00          | General requirements, liquid-immersed transformers                           |
| IEEE C57.12.28          | Pad-mounted equipment, enclosure integrity                                   |
| IEEE C57.12.34          | Pad-mounted, compartmental, self-cooled three-phase transformers             |
| IEEE C57.12.70          | Terminal markings and connections                                            |
| IEEE C57.12.80          | Terminology                                                                  |
| IEEE C57.12.90          | Test code, liquid-immersed transformers                                      |
| IEEE C57.91             | Loading guide, mineral-oil-immersed transformers and step-voltage regulators |
| IEEE C57.109            | Through-fault current duration                                               |
| IEEE C57.110            | Transformer capability with nonsinusoidal load current                       |
| IEEE C57.147            | Acceptance and maintenance of natural ester liquid                           |
| IEEE C57.155            | Interpretation of gases in natural and synthetic ester-immersed transformers |
| IEEE 386                | Separable insulated connectors above 600 V                                   |
| IEEE C37.41 and C37.47  | High-voltage fuses: design tests; current-limiting fuse specifications       |
| IEC 60751               | Platinum resistance thermometers                                             |
| ASTM D6871, D923, D4059 | Natural ester liquid; sampling; PCB analysis                                 |
| NEMA CC 1               | Electric power connectors, terminal hole pattern                             |
| NEMA 250 and NEMA 260   | Enclosure types; safety labels for pad-mounted equipment                     |
| ASCE 7-16               | Wind, snow, ice and seismic loads                                            |
| AWS D1.1                | Structural welding, steel                                                    |
| ISO 9001                | Quality management systems                                                   |

9.  Losses, ratings, reference temperatures and tolerances shall be on the IEEE C57.12 basis. Values stated on an IEC basis are not accepted.

10. The federal efficiency rule for distribution transformers (10 CFR 431, Subpart K) does not apply, because the LV output is above 600 V. Losses are governed by 4.6 and Attachment C.

##### Order of precedence

11. If requirements conflict, the more stringent governs. If it is not clear which is more stringent, the order is: (1) sections 1 to 10 of this specification; (2) Attachment A; (3) IEEE C57.12.34; (4) IEEE C57.12.00; (5) the other standards in 2.1.1; (6) Seller’s documents. The Seller shall report a conflict to the Buyer in writing before acting on it.

#### Service conditions

##### Site environment

12. The GSUs shall operate outdoors, continuously, under the conditions in this table. Items marked \* are outside the usual service conditions of IEEE C57.12.00 or call for a design measure stated in this specification.

| Condition                                   | Design value                                                             |
|---------------------------------------------|--------------------------------------------------------------------------|
| Pad elevation                               | 4,520 to 4,862 ft (1,378 to 1,482 m) above sea level \*                  |
| Maximum ambient temperature                 | 43 °C (109 °F) \*                                                        |
| Maximum 24-hour average ambient temperature | 32 °C (90 °F) \*                                                         |
| Minimum ambient temperature                 | -34 °C (-29 °F) \*                                                       |
| Annual average temperature                  | 10 °C (50 °F)                                                            |
| Relative humidity                           | 5% to 100%, condensing                                                   |
| Solar radiation                             | 1,100 W/m² maximum                                                       |
| Basic wind speed                            | 110 mph, 3-second gust, Risk Category II, Exposure C                     |
| Ground snow load                            | 30 psf                                                                   |
| Ice                                         | 0.5 in radial with 40 mph concurrent wind                                |
| Hail                                        | Up to 2 in diameter, several events per year \*                          |
| Seismic                                     | SDS 0.11 g, SD1 0.06 g, Site Class D, Seismic Design Category B          |
| Atmosphere                                  | Rural, non-corrosive, frequent blowing dust, no salt \*                  |
| Lightning                                   | Ground flash density 4 flashes/km²/year                                  |
| Wildlife                                    | Rodents and snakes enter open cabinets. Cattle graze around the GSUs. \* |

##### 34.5 kV collector system

13. The system at the GSU HV terminals is as follows.

| Parameter                                     | Value                                                                                                                                                     |
|-----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Nominal voltage, frequency                    | 34.5 kV, three-phase, 60 Hz                                                                                                                               |
| Maximum system voltage                        | 36.2 kV                                                                                                                                                   |
| Grounding                                     | Solidly grounded at the substation transformer; one zigzag grounding transformer on each circuit                                                          |
| Continuous voltage at GSU HV terminals        | 0.976 to 1.043 pu of 34.5 kV, all cases on the center tap                                                                                                 |
| Temporary overvoltage, line to ground         | 1.28 pu for up to 0.50 s                                                                                                                                  |
| Maximum current through a GSU loop bus        | 427 A continuous                                                                                                                                          |
| Maximum three-phase fault current at a GSU    | 14.7 kA rms symmetrical, X/R 9.1                                                                                                                          |
| Maximum line-to-ground fault current at a GSU | 15.0 kA rms symmetrical                                                                                                                                   |
| Fault clearing time                           | 0.15 s primary, 0.50 s backup                                                                                                                             |
| Collector cable at GSU                        | Single-core aluminum, 35 kV, 100% insulation level, concentric neutral, 4/0 AWG to 1,000 kcmil                                                            |
| Surge arresters (by Buyer)                    | Dead-front elbow type, 30 kV duty cycle, 24.4 kV MCOV, on the open bushings of the last GSU of each run and in junction boxes. No arrester at other GSUs. |
| Energization                                  | From the 34.5 kV side, LV breaker open, up to 8 GSUs at once, no controlled switching                                                                     |

##### Turbine side and loading

14. The turbine has a full-scale converter. Power flows from the LV winding to the HV winding. Values at the GSU LV terminals are as follows.

| Parameter                                             | Value                                                                                                                  |
|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| Rated voltage, frequency                              | 690 V, three-phase, 60 Hz                                                                                              |
| Rated active power                                    | 2,800 kW                                                                                                               |
| Power factor at rated active power                    | Any value from 0.90 overexcited to 0.90 underexcited, continuous                                                       |
| Reactive power at any active power from 0 to 2,800 kW | Up to ±1,356 kvar, continuous, including at zero wind                                                                  |
| Maximum continuous apparent power                     | 3,111 kVA                                                                                                              |
| Maximum continuous current                            | 2,603 A. The converter holds this limit when the voltage is below 1.00 pu.                                             |
| Voltage                                               | 0.90 to 1.10 pu continuous; 1.10 to 1.15 pu for 3 s; 1.15 to 1.20 pu for 0.5 s; 0 to 0.90 pu during fault ride-through |
| Frequency                                             | 59.0 to 60.6 Hz continuous; 57.0 to 61.8 Hz for 180 s                                                                  |
| Direct current in LV phase current                    | Up to 0.5% of rated current (13 A on 2,603 A)                                                                          |
| Turbine contribution to a 34.5 kV fault               | 1.1 pu of rated current for 150 ms                                                                                     |
| Converter voltage stress on the LV winding            | Repetitive, dv/dt 500 V/µs, 1.6 kV peak line to ground                                                                 |
| Load cycles                                           | No load to full load in less than 10 minutes; 3,000 to 5,000 cycles per year                                           |

15. Harmonic currents, as maximum values over the full power range, in percent of 2,343 A, are as follows. Total harmonic current distortion is 3.3%. Even and triplen orders are each below 0.1%. Orders 41 and 43 come from the converter switching frequency of 2.5 kHz. The resulting harmonic loss factor for winding eddy losses, by IEEE C57.110 without correction for skin effect, is 1.31.

| Order     | 5      | 7      | 11     | 13     | 17     | 19     | 23     | 25     | 29  |
|-----------|--------|--------|--------|--------|--------|--------|--------|--------|-----|
| %         | 2.1    | 1.6    | 1.0    | 0.9    | 0.6    | 0.5    | 0.5    | 0.4    | 0.3 |
| **Order** | **31** | **35** | **37** | **39** | **41** | **43** | **47** | **49** |     |
| %         | 0.3    | 0.2    | 0.2    | 0.1    | 0.7    | 0.7    | 0.2    | 0.2    |     |

##### Time before energization

16. Each installed GSU will stand on its pad without power from delivery until energization. Backfeed is scheduled for August 1, 2028. Some GSUs will stand without power until the end of October 2028. The spare GSUs will stand outdoors without power for up to 5 years.

#### Rating and performance

##### kVA rating and temperature rise

17. The rating shall be 3,300 kVA, three-phase, 60 Hz, continuous, as a single self-cooled rating, cooling class KNAN, at 65 °C average winding rise and the usual service conditions of IEEE C57.12.00. Forced cooling is not permitted.

18. The Buyer has already corrected the rating in 4.1.1 for the site altitude and ambient temperature. The Seller shall not correct it again and shall not offer another kVA rating.

19. At rated kVA the temperature rise shall not exceed 65 °C for the average of any winding, 65 °C for the top liquid and 80 °C for the hottest spot of any winding. The hottest-spot rise shall include the stray and eddy losses from the harmonic currents in 3.3.2, calculated by IEEE C57.110.

20. The GSU shall carry the maximum continuous apparent power and current in 3.3.1, with the harmonic currents in 3.3.2, continuously under the conditions in 3.1.1.

##### Voltages, taps and connection

21. Rated voltage shall be 34,500 V delta on the HV winding and 690Y/398 V on the LV winding, at no load on the center tap.

22. The HV winding shall have a de-energized tap changer with two 2.5% taps above and two 2.5% taps below rated voltage: 36,225, 35,363, 34,500, 33,638 and 32,775 V. All taps shall be full-capacity taps. The GSUs shall be shipped on the center tap.

23. The vector group shall be Dyn1: HV delta, LV wye, with HV leading LV by 30°. The LV neutral X0 shall be brought out on its own bushing and shall carry the same continuous current as a phase terminal.

##### Operation above rated voltage and as a step-up transformer

24. The GSU shall operate continuously with the LV terminals at 1.10 pu of 690 V at 60 Hz while carrying 2,603 A at any power factor in 3.3.1, and at any other point in the continuous voltage and frequency ranges where the LV volts per hertz do not exceed 1.10 pu. No temperature limit in 4.1.3 shall be exceeded because of core heating in this condition. This duty exceeds the loaded overvoltage limit of IEEE C57.12.00.

25. The GSU shall withstand the short-time voltages and frequencies in 3.3.1 and the temporary overvoltage in 3.2.1, starting from full load.

##### Impedance

26. The nominal impedance voltage shall be 6.25% on 3,300 kVA at 85 °C on the center tap. The tested value of each GSU shall be within ±7.5% of nominal: 5.78% to 6.72%.

27. With rated voltage, an infinite 34.5 kV bus and the lowest impedance within tolerance, the symmetrical three-phase fault current from the GSU at its LV terminals shall not exceed 50 kA rms. This is the rating of the turbine main breaker. A GSU that tests below the lower limit in 4.4.1 will be rejected.

##### Insulation levels

28. Insulation levels shall be:

| Part                                                       | Insulation class | BIL, full wave |
|------------------------------------------------------------|------------------|----------------|
| HV winding, HV bushings, loop bus, switch and fuse holders | 34.5 kV          | 150 kV         |
| LV winding, LV phase bushings and neutral bushing          | 1.2 kV           | 30 kV minimum  |

29. The LV winding and its leads shall withstand the converter voltage stress in 3.3.1 continuously.

30. External clearances in air at the LV terminals shall be corrected for an altitude of 1,482 m by IEEE C57.12.00.

##### Losses

31. The Seller shall guarantee no-load loss in kW at rated voltage and frequency, corrected to 20 °C, and load loss in kW at 3,300 kVA on the center tap, corrected to 85 °C. Both are per GSU, with sinusoidal current and no harmonic allowance, and are entered in Attachment B.

32. The average tested no-load loss and the average tested load loss of all 47 GSUs shall not exceed the guaranteed values.

33. A GSU may be rejected if its tested no-load loss exceeds the guaranteed no-load loss by more than 10%, or its tested total loss exceeds the guaranteed total loss by more than 6%.

##### Short-circuit strength

34. The GSU shall withstand, without damage, the thermal and mechanical effects of 50 kA rms symmetrical at the LV terminals for 2 s, with the first-cycle peak that IEEE C57.12.00 gives for the X/R ratio of the GSU. The LV bushings, spade terminals and terminal supports shall be designed for the same duty.

##### Sound level

35. The average sound level shall not exceed 63 dB(A), measured at rated voltage and no load by IEEE C57.12.90.

##### HV loop, switch and fuse ratings

36. The HV loop bus, its leads and the HV bushings shall carry 600 A continuously. This is the IEEE 386 class above the loop current in 3.2.1.

37. The loop bus, HV bushings and the HV ground path shall withstand 16 kA rms symmetrical for 0.5 s, with a 40 kA first-cycle peak.

38. The load-break switch shall be rated 38 kV maximum, 60 Hz, 200 A continuous and load-break, or more. It shall close onto and carry a fault of 16 kA rms symmetrical. If the Seller’s switch has a lower fault-closing rating, the Seller shall show from fuse let-through data that the peak current and I²t on closing onto a bolted fault on the load side of the fuses stay within the tested rating of the switch, and shall state this in Attachment C.

39. Each fuse and fuse holder shall be rated for three-phase use on a delta winding at 36.2 kV line to line. The current-limiting fuse shall have an interrupting rating of at least 16 kA rms symmetrical.

40. Each fuse shall carry 58 A (rated kVA on the lowest tap) continuously at the liquid temperature reached at 43 °C ambient, without damage or change in its melting curve.

##### Inrush

41. The inrush current from the HV side, with the LV open and the worst switching angle and residual flux, shall not exceed 12 times rated HV current (663 A) at 0.1 s or 25 times rated HV current (1,381 A) at 0.01 s. Rated HV current is 55.2 A.

##### Cold start

42. The GSU shall be energized from the HV side without damage after standing without power long enough for the liquid and all parts to reach -34 °C, when the natural ester is solid or near solid. The Seller shall supply a cold-start procedure. The Seller shall state in Attachment B the lowest liquid temperature at which the switch, tap changer and bayonet fuses can be operated. The limit shall also be on the label in 5.14.2.

#### Design and construction

##### Core and windings

43. The core shall be a three-phase core designed for the duty in 4.3.1 with the direct current in 3.3.1. The direct current shall not saturate the core or raise the sound level above 4.8.1.

44. Windings may be copper or aluminum. The Seller shall state the material of each winding in Attachment B.

45. A grounded metallic electrostatic shield shall be placed between the HV and LV windings of each phase. The shield lead shall be brought out of the tank as stated in 5.11.3.

46. Cellulose insulation shall be thermally upgraded.

47. Windings, leads, joints, clamping and tank welds shall be designed for the load cycles in 3.3.1. Current-carrying joints inside the tank shall be welded, brazed or crimped, or bolted with a locking device.

##### Insulating liquid

48. The liquid shall be new natural ester of the less-flammable type, meeting ASTM D6871 and IEEE C57.147. Mineral oil and synthetic ester are not accepted. The liquid shall not be mixed with another liquid, and factory equipment shall be flushed of mineral oil before filling.

49. PCB content shall be non-detectable by ASTM D4059 and shall be stated as such on the nameplate.

50. The liquid shall not be exposed to air in manufacture, shipment or service, other than during sampling and work under dry nitrogen or vacuum.

##### Tank and radiators

51. The tank shall be sealed, with a welded cover or a bolted and gasketed cover. It shall be designed for the full liquid temperature range at site, from -34 °C without power to full load at 43 °C ambient. The gas space shall be dry nitrogen. Over this range the pressure relief device and the pressure and level contacts shall not operate.

52. Radiators shall be welded to the tank. Bolted radiators are not permitted. Radiator panels shall be steel at least 0.047 in (1.2 mm) thick, to resist the hail in 3.1.1.

53. The cover and cabinet roof shall shed water. Lifting eyes, gaskets and bolts shall not hold standing water.

54. No valve, pipe, conduit, gauge, glass or plastic part shall be exposed on the outside of the GSU. Outside edges and corners that cattle can reach shall be rounded or folded.

##### Cabinet

55. The cabinet shall have an HV compartment on the left and an LV compartment on the right, as seen facing the front, with a full-height rigid barrier between them. The conduits are cast in the pad in this arrangement.

56. The enclosure shall meet IEEE C57.12.28, including the tamper-resistance tests.

57. The HV door shall open only after the LV door is open and a captive fastener in the HV door is released. The cabinet shall have a multi-point latch, a pentahead bolt and a provision for one padlock with a 3/8 in (10 mm) shackle. Each door shall have a stay that holds it open in a 40 mph wind.

58. With doors closed and the bottom closure fitted, the cabinet shall have no opening larger than 1/4 in (6 mm). There shall be no louvers. Door joints shall be gasketed or shall overlap so that rain and blowing dust do not enter.

59. The Seller shall fit a removable metal bottom closure in each compartment. It shall keep out rodents, snakes, dust and ground moisture during the period in 3.4.1. It shall be removable from the front, in sections, by one person, with the GSU on its pad. The Buyer will seal the conduits after pulling cable.

60. A closed-cell gasket shall be fixed to the underside of the base around its full perimeter. It shall seal against a pad that is level within 1/4 in (6 mm) over its length.

61. A clear insulating barrier shall cover the live LV terminals. It shall be removable with hand tools and shall leave the gauges, terminal box and liquid sampler accessible with the barrier in place.

##### Dimensions, base and weight

62. The GSU shall fit within these limits. The precast pad mold is made and the limits are fixed. Attachment A shows them in Figure A-2.

| Item                                                        | Limit                                                                  |
|-------------------------------------------------------------|------------------------------------------------------------------------|
| Overall envelope, with radiators, hoods and all projections | 104 in wide x 108 in deep x 92 in high, maximum                        |
| Base (the part that bears on the pad), width                | 88 in minimum, 92 in maximum                                           |
| Base, depth                                                 | 30 in minimum, 60 in maximum                                           |
| Opening in the pad                                          | 80 in wide x 22 in deep, under the cabinet, centered on the base width |
| Front edge of the opening                                   | 4 in behind the front face of the base                                 |
| Bearing of the base on concrete                             | 4 in minimum on all four sides of the opening                          |
| Total weight, liquid-filled                                 | 27,000 lb (12,247 kg) maximum                                          |

63. No part of the tank, base or cabinet floor shall lie over the pad opening, other than the barrier between compartments and the removable bottom closure.

64. All cables enter from below through conduits in the pad opening. The HV conduits are six 5 in, one for each phase in and out, on the left. The LV conduits are eight 6 in for power and one 2 in for control, on the right. The compartment barrier shall stand between the two groups. The Buyer will mark the conduit positions on document S1 of 8.3.1 in its review.

65. There will be 10 ft of clear space in front of the GSU and 5 ft behind it. Operation, sampling, gauge reading and fuse change shall be possible from the front.

##### HV terminals

66. Every GSU shall have six dead-front HV bushings arranged for loop feed: H1A, H2A, H3A and H1B, H2B, H3B. GSUs at the end of a run and spares are included.

67. Each bushing shall be a one-piece 600 A deadbreak apparatus bushing with the IEEE 386 35 kV class (21.1/36.6 kV) interface. The 200 A interfaces and bushing wells are not accepted.

68. Bushings shall be clamped from outside the tank and replaceable from the HV compartment without removing the tank cover.

69. Bushing spacing, height and compartment depth shall be at least those of IEEE C57.12.34 for this voltage and interface. The doors shall close with a 600 A elbow for 1,000 kcmil cable on every bushing and an elbow arrester or dead-end plug on the back of each elbow.

70. The Seller shall supply six parking stands, one beside each bushing, each sized for a 600 A standoff bushing, and six moisture-tight protective caps, one fitted to each bushing. If a cap is not rated for energized use it shall be marked so.

##### Load-break switch

71. Each GSU shall have one internal, gang-operated, two-position load-break switch between the loop bus and the fuses. In the open position it shall disconnect the transformer winding on all three phases and leave the loop bus energized.

72. The switch shall be operated by hot stick from the HV compartment. The operating speed shall not depend on the operator. The OPEN and CLOSED positions shall be marked and readable from 10 ft. The handle shall be lockable in each position with a 3/8 in (10 mm) shackle padlock.

##### Tap changer

73. The tap changer shall be operated from the HV compartment, without opening the tank. It shall have a position indicator and a padlock provision. A label shall state that it is operated only with the GSU de-energized.

##### Fuses

74. Each phase shall have an expulsion fuse in series with a partial-range current-limiting fuse. The expulsion fuse shall be of the bayonet type, removable by hot stick from the HV compartment, with a drip guard. The current-limiting fuse shall be under liquid in the tank.

75. The Seller shall select the fuses so that:

    1.  the minimum-melt curve of the pair is above both inrush points in 4.10.1;

    2.  the total-clearing curve is below the feeder relay curve at every current from 560 A up to the maximum fault current in 3.2.1. The relay curve is U.S. very inverse (U3), time dial 2.0, pickup 560 A primary: t = 2.0 x \[0.0963 + 3.88 / (M² - 1)\] seconds, where M is the current divided by 560 A;

    3.  a bolted fault at the LV terminals is cleared by the expulsion fuse alone, inside the through-fault duration curve of IEEE C57.109;

    4.  the current-limiting fuse clears every fault inside the tank that is above the interrupting rating of the expulsion fuse.

76. A label beside the bayonet fuses shall state that the switch is to be open before a fuse is pulled. This prevents load-breaking by the fuse and single-phase energization from the cable.

##### LV terminals

77. X1, X2, X3 and X0 shall be brought out on bushings with tin-plated spade terminals. The continuous rating of each terminal shall be at least the LV current at rated kVA, 2,761 A, at 43 °C ambient.

78. Each phase terminal shall accept eight cables, single-core 750 kcmil aluminum, 1 kV. Each shall accept eight two-hole long-barrel compression lugs with no more than two lugs, back to back, at one hole position. At least four two-hole positions are therefore needed on each phase. The X0 terminal shall accept four 500 kcmil aluminum cables on the same terms, with at least two positions.

79. Holes shall be to NEMA CC 1: for 1/2 in bolts, at 1-3/4 in centers. Each position shall accept a lug tongue 2 in (51 mm) wide on both faces, with room for a torque wrench.

80. A support fixed to the tank shall carry the weight of the cables and the fault forces in 4.7.1. The bushings shall carry no cable weight. The support shall be insulated for the LV level in 4.5.1.

##### Grounding

81. The tank shall have at least two ground pads, one in each compartment, for the two 4/0 AWG bare copper tails of the pad ground ring. Each pad shall be stainless steel or copper-faced steel, with two 1/2-13 UNC tapped holes at 1-3/4 in centers.

82. X0 shall be solidly grounded to the ground pad in the LV compartment by a removable strap. The strap shall be visible with the LV door open.

83. The electrostatic shield shall be brought out on its own insulated bushing, at 1.2 kV class or higher, in the LV compartment. It shall be connected to the ground pad by a separate removable strap that is visible with the LV door open.

84. The HV compartment shall have a copper ground bar with at least 12 holes for 1/2 in bolts, for six cable concentric neutrals and six elbow drain leads. The bar shall be bonded to the tank and rated as stated in 4.9.2.

##### Lifting, jacking and anchoring

85. The GSU shall have four lifting lugs. They shall carry the filled weight with a safety factor of 5 on ultimate strength, using a four-leg sling with legs at 60° or more from horizontal. The sling shall clear the cabinet and radiators. The lifted GSU shall hang within 3° of level.

86. The GSU shall have four jacking pads, each rated for half the filled weight, reachable with the GSU on its pad.

87. The base shall allow skidding or rolling in both directions.


… (the rest is in the original file)
