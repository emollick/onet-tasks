# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MT-26-041\_Compliance\_Form.xlsx

[Open the file](output/MT-26-041_Compliance_Form.xlsx) · Excel workbook, 10 KB

**Sheet: Compliance**

| MONOCACY TELEPORT LLC |   |   |   |   |
|---|---|---|---|---|
| RFQ MT-26-041   L-Band Fiber Interfacility Link   -   Technical Compliance Form |   |   |   |   |
| Offeror: | Jones Falls Lightwave, LLC |   |   |   |
| Product offered: | JFL-1210 L-band RF-over-fiber link, ten pairs (JFL-1210T transmitter, JFL-1210R receiver), with 3 dB SC/APC optical pads on A1-P, A2-P and A5-P |   |   |   |
| Prepared by / date: |   |   |   |   |
| C = comply, E = exception. Give predicted worst-case values, not typical. Every E needs a remark saying what is offered instead. |   |   |   |   |
| Clause | Requirement | C / E | Offered or predicted value | Remarks |
| 3.1 | Frequency range 950 to 2150 MHz | C | 950 to 2150 MHz |   |
| 3.2 | End-to-end gain settable to 0 dB ± 1.0 dB at 1550 MHz on every path | C | Within ±0.5 dB of 0 dB on every path | Set with the 1 dB step attenuators in the transmitter and receiver. Settings by path are in Table B. |
| 3.3 | Gain flatness: ≤ 3.0 dB p-p over 950 to 2150 MHz and ≤ 0.5 dB p-p in any 40 MHz | C | 2.07 dB p-p full band<br>0.33 dB p-p worst 40 MHz | Measured at +25 °C, worst transmitter and receiver pairing. |
| 3.4 | Gain stability ± 1.5 dB over operating temperature, relative to +25 °C | C | +0.9 / -1.1 dB | Transmitter over -20 to +50 °C plus receiver over +15 to +30 °C. From qualification test data. |
| 3.5 | G/T degradation due to IFL ≤ 0.05 dB on every path | E | A2-D: 0.057 dB<br>A3-D: 0.061 dB as found, 0.048 dB after the repair in 3.15<br>Other eight paths: 0.047 dB or less | A2-D: we offer 0.06 dB maximum in place of 0.05 dB. The path has 7.18 dB of fiber loss and cannot meet 3.5 and 3.6 together. We have held 3.6. The figure includes 1 dB for fiber ageing and repair.<br>If 0.06 dB is not acceptable, either of these brings A2-D to 0.05 dB or less:<br>(a) Monocacy has … |
| 3.6 | Two-carrier C/IM3 ≥ 60 dBc on every path at Table A-1 maximum composite | C | 61.6 dBc (A1-D, lowest path) | All ten paths, A3-D included, before and after repair. |
| 3.7 | SFDR ≥ 100 dB·Hz^2/3 on every path | C | 103.3 dB·Hz^2/3 (A3-P, lowest path) | The A3-D figure assumes rated laser noise, which needs the ORL repair in 3.15. |
| 3.8 | Received optical power inside rated window, ≥ 3 dB above lower limit | C | +4.7 dBm maximum (A3-P)<br>-3.1 dBm minimum (A2-D) | Rated window is -7 to +5 dBm. We supply a 3 dB pad at the receiver on A1-P, A2-P and A5-P. |
| 3.9 | RF ports 50 Ω, return loss ≥ 14 dB | C | 15 dB or better, SMA | Worst measured 16.2 dB (transmitter input) and 16.4 dB (receiver output). |
| 3.10 | LNB supply +18 VDC, 350 mA on transmitter RF input | C | +18 VDC, 400 mA | Supply is selectable +13 / +18 V and short-circuit protected. Select +18 V for this site. |
| 3.11 | Operating temperature: hub -20 to +50 °C, ER +15 to +30 °C | C | Transmitter -20 to +55 °C<br>Receiver 0 to +50 °C |   |
| 3.12 | Optical connectors SC/APC | C | SC/APC | Do not mate SC/UPC connectors to this equipment. |
| 3.13 | Laser Class 1 | C | Class 1 | IEC 60825-1 and 21 CFR 1040.10. |
| 3.14 | Monitoring and alarms by SNMPv3 | E | SNMP v1 / v2c only. Form C alarm relay on every module | The JFL-1210 does not support SNMPv3. We offer the Form C summary alarm relay on each of the 20 modules instead. Monocacy would wire the relays to contact inputs on its NMS: transmitters at each hub, receivers in the ER.<br>The relay gives one summary alarm per module, not separate laser bias, … |
| 3.15 | Plant conditions or remedial work required, by path | C | A3-D: repair needed before delivery<br>Other nine paths: none needed for the performance offered | A3-D (cable C-109, fiber 9): ORL is 35.8 dB and our transmitter needs 45 dB. The HE-4 panel, row C, is SC/UPC on an SC/APC route and loses 1.93 dB.<br>Work: change HE-4 row C to SC/APC, including any UPC connectors mated there, clean, and retest loss both ways and ORL at 1310 nm.<br>Accept at: ORL … |

**Sheet: Path table**

| Table B - Predicted performance by path (clauses 3.2, 3.5 to 3.8) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Path | TX attenuator setting (dB) | RX attenuator setting (dB) | Optical pad fitted (dB) | Gain at 1550 MHz as set (dB) | G/T degradation, worst case (dB) | C/IM3, worst case (dBc) | SFDR, worst case (dB·Hz^2/3) | Rx optical power, max (dBm) | Rx optical power, min (dBm) | C / E |
| A1-P | 0 | 17 | 3 | 0.4 | 0.02 | 64.4 | 104.5 | 2.4 | 0.6 | C |
| A1-D | 0 | 20 | 0 | -0.2 | 0.017 | 61.6 | 104 | 3.6 | 1.8 | C |
| A2-P | 4 | 13 | 3 | -0.3 | 0.047 | 62.1 | 104.6 | 2 | 0.2 | C |
| A2-D | 2 | 8 | 0 | 0.2 | 0.057 | 61.9 | 104 | -1.3 | -3.1 | E |
| A3-P | 0 | 22 | 0 | 0.1 | 0.038 | 62.5 | 103.3 | 4.7 | 2.9 | C |
| A3-D | 0 | 14 | 0 | 0.4 | 0.061 | 70.9 | 104.7 | 0.8 | -1 | E |
| A4-P | 0 | 22 | 0 | -0.3 | 0.018 | 68.1 | 103.4 | 4.5 | 2.7 | C |
| A4-D | 0 | 17 | 0 | 0.2 | 0.023 | 73.6 | 104.6 | 2.2 | 0.4 | C |
| A5-P | 0 | 16 | 3 | 0 | 0.04 | 62.7 | 104.7 | 1.6 | -0.2 | C |
| A5-D | 0 | 16 | 0 | -0.3 | 0.041 | 62.9 | 104.7 | 1.5 | -0.3 | C |
| A3-D after the HE-4 row C repair described in clause 3.15 (forecast, to be confirmed by retest) |   |   |   |   |   |   |   |   |   |   |
| A3-D | 0 | 18 | 0 | -0.5 | 0.048 | 68.3 | 104.5 | 2.4 | 0.6 | C |
| Notes |   |   |   |   |   |   |   |   |   |   |
| 1. Worst-case figures combine the poorest readings in production lot 2607, -20 to +50 °C hub temperature, two-way average 1310 nm loss from TFS-2291, 0.5 dB for two equipment jumpers, and 1 dB for fiber ageing and repair where more loss is worse. |   |   |   |   |   |   |   |   |   |   |
| 2. A2-D is an exception to 3.5 only: 0.057 dB against 0.050 dB. It meets every other limit in this table. We offer 0.06 dB maximum on this path. See clause 3.5 for two ways to bring it to 0.05 dB. |   |   |   |   |   |   |   |   |   |   |
| 3. A3-D is shown with the fiber as found. It is an exception to 3.5: 0.061 dB against 0.050 dB. ORL is 35.8 dB against the 45 dB our transmitter needs, so its G/T and SFDR figures are not assured until HE-4 is repaired. |   |   |   |   |   |   |   |   |   |   |
| 4. The 3 dB pads are fixed SC/APC attenuators fitted at the receiver. They are included in all figures for A1-P, A2-P and A5-P. |   |   |   |   |   |   |   |   |   |   |

## MT-26-041\_JFL-1210\_Link\_Analysis.xlsx

[Open the file](output/MT-26-041_JFL-1210_Link_Analysis.xlsx) · Excel workbook, 146 KB

**Sheet: Summary**

| Monocacy Teleport RFQ MT-26-041: JFL-1210 link analysis |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Standard JFL-1210 pairs, lot 2607 ATP data, worst case per ENG-014 Rev C. Columns are in the order of Table B on the compliance form. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paths that meet every path limit with the fiber as found: 8 of 10.   Exceptions: A2-D  A3-D |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Path | TX ATT (dB) | RX ATT (dB) | Optical pad (dB) | Gain at 1550 MHz as set (dB) | G/T degradation (dB) | C/IM3 (dBc) | SFDR (dB·Hz^2/3) | Rx power, max (dBm) | Rx power, min (dBm) | C / E | G/T over limit (dB) | C/IM3 over limit (dB) | ORL (dB) | Why it is an E |
| Limit |   |   |   | ±1.0 | ≤ 0.050 | ≥ 60 | ≥ 100 | ≤ 5.0 | ≥ -4.0 |   | ≤ 0 | ≥ 0 | ≥ 45 |   |
| A1-P | 0 | 17 | 3 | 0.4428 | 0.0201 | 64.3697 | 104.532 | 2.35 | 0.55 | C | -0.0299 | 4.3697 | 58 |   |
| A1-D | 0 | 20 | 0 | -0.1572 | 0.0175 | 61.6342 | 104.021 | 3.55 | 1.75 | C | -0.0325 | 1.6342 | 54 |   |
| A2-P | 4 | 13 | 3 | -0.3372 | 0.047 | 62.1175 | 104.625 | 1.96 | 0.16 | C | -0.003 | 2.1175 | 57 |   |
| A2-D | 2 | 8 | 0 | 0.1828 | 0.0571 | 61.9152 | 103.993 | -1.28 | -3.08 | E | 0.0071 | 1.9152 | 51 | G/T over by 0.007 dB. |
| A3-P | 0 | 22 | 0 | 0.1228 | 0.0379 | 62.4708 | 103.252 | 4.69 | 2.89 | C | -0.0121 | 2.4708 | 56 |   |
| A3-D | 0 | 14 | 0 | 0.3628 | 0.061 | 70.925 | 104.682 | 0.81 | -0.99 | E | 0.011 | 10.925 | 35.8 | G/T over by 0.011 dB. ORL below 45 dB, rated RIN does not hold, so G/T and SFDR are not assured. |
| A4-P | 0 | 22 | 0 | -0.2972 | 0.0182 | 68.0907 | 103.412 | 4.48 | 2.68 | C | -0.0318 | 8.0907 | 57 |   |
| A4-D | 0 | 17 | 0 | 0.2028 | 0.0231 | 73.6073 | 104.565 | 2.23 | 0.43 | C | -0.0269 | 13.6073 | 53 |   |
| A5-P | 0 | 16 | 3 | 0.0228 | 0.04 | 62.6791 | 104.674 | 1.64 | -0.16 | C | -0.01 | 2.6791 | 56 |   |
| A5-D | 0 | 16 | 0 | -0.2972 | 0.0411 | 62.9426 | 104.688 | 1.48 | -0.32 | C | -0.0089 | 2.9426 | 52 |   |
| Forecast for A3-D once HE-4 row C is SC/APC (settings change with the lower loss): |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A3-D repaired | 0 | 18 | 0 | -0.4972 | 0.0478 | 68.3093 | 104.524 | 2.38 | 0.58 | C | -0.0022 | 8.3093 | 45 |   |
| Lines that do not depend on the path |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   |   | Predicted worst case |   | Limit |   | C / E |   |   |   |   |   |
| 3.3 Flatness, 950 to 2150 MHz, dB p-p (+25 °C sweeps) |   |   |   |   | 2.07 |   | ≤ 3.0 |   | C |   |   |   |   |   |
| 3.3 Flatness, worst 40 MHz, dB p-p (+25 °C sweeps) |   |   |   |   | 0.33 |   | ≤ 0.5 |   | C |   |   |   |   |   |
| 3.4 Gain stability over temperature, dB |   |   |   |   | +0.9 / -1.1 |   | ±1.5 |   | C |   |   |   |   |   |
| 3.9 Return loss, worst of S11 and S22 in the lot, dB |   |   |   |   | 16.2 |   | ≥ 14.0 |   | C |   |   |   |   |   |
| 3.14 SNMPv3 monitoring |   |   |   |   | v1 / v2c only |   | v3 |   | E |   |   |   |   |   |
| If Jack retests a fiber: type the new 1310 nm losses (and ORL) into Inputs C6:E15. Pad, attenuators and results follow. The compliance form holds typed values, so copy any change across. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| With the TFS-2291 losses, A1-P, A2-P and A5-P carry a 3 dB pad. A1-P needs it for received power, A2-P and A5-P to meet noise and intermod together (see Pad choice). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: TX ATT trade**

| TX attenuator trade: noise against intermod on one path |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Pick the path in B4. Pad as chosen on Link calc. |   |   |   |   |   |   |   |
| Path | A2-D |   |   |   |   |   |   |
| Setting chosen | 2 |   |   |   |   |   |   |
| TX ATT (dB) | C/IM3 (dBc) | C/IM3 over limit (dB) | G/T degradation (dB) | G/T over limit (dB) | Meets intermod | Meets noise | Both |
| 0 | 57.9152 | -2.0848 | 0.0361 | -0.0139 | no | yes | no |
| 1 | 59.9152 | -0.0848 | 0.0454 | -0.0046 | no | yes | no |
| 2 | 61.9152 | 1.9152 | 0.0571 | 0.0071 | yes | no | no |
| 3 | 63.9152 | 3.9152 | 0.0718 | 0.0218 | yes | no | no |
| 4 | 65.9152 | 5.9152 | 0.0902 | 0.0402 | yes | no | no |
| 5 | 67.9152 | 7.9152 | 0.1132 | 0.0632 | yes | no | no |
| 6 | 69.9152 | 9.9152 | 0.142 | 0.092 | yes | no | no |
| Highlighted row is the ENG-014 setting (lowest step with 1 dB of C/IM3 in hand). |   |   |   |   |   |   |   |
| How far over on G/T, and what would close it |   |   |   |   |   |   |   |
| G/T degradation at the chosen setting |   |   |   |   | 0.0571 | dB |   |
| Limit |   |   |   |   | 0.05 | dB |   |
| Over the limit |   |   |   |   | 0.0071 | dB |   |
| Noise the link adds, at the LNB input |   |   |   |   | 1.085 | K |   |
| Noise the limit allows |   |   |   |   | 0.9495 | K |   |
| NF too high by |   |   |   |   | 0.5793 | dB, approx |   |
| Fiber loss today, two-way average |   |   |   |   | 7.18 | dB |   |
| Fiber loss that would meet G/T with the same settings |   |   |   |   | 6.653 | dB |   |
| Max composite today |   |   |   |   | -13 | dBm |   |
| Max composite that lets TX ATT drop 1 dB, with 1 dB of C/IM3 in hand |   |   |   |   | -13.5424 | dBm |   |
| G/T degradation at that setting |   |   |   |   | 0.0454 | dB |   |
| The composite has to come down by carrying less traffic. Padding the hub does not help: it costs as much noise as it gains in intermod. |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Change the blue cells only. Everything else in the workbook recalculates. New fiber losses go in C6:D15, ORL in E6:E15. |   |   |   |   |   |   |   |   |
| Fiber paths (TFS-2291, assigned IFL fibers, 1310 nm OLTS) and optional setting overrides |   |   |   |   |   |   |   |   |
| Path | Antenna | Loss H&gt;E (dB) | Loss E&gt;H (dB) | ORL (dB) | Override TX ATT (dB) | Override pad (dB) | Override RX ATT (dB) | Source / remark |
| A1-P | A1 | 0.52 | 0.58 | 58 |   |   |   | C-101 fiber 3, 0.48 km. |
| A1-D | A1 | 2.31 | 2.39 | 54 |   |   |   | C-104 fiber 15, 4.18 km. |
| A2-P | A2 | 0.96 | 0.92 | 57 |   |   |   | C-101 fiber 7, 0.94 km. |
| A2-D | A2 | 7.14 | 7.22 | 51 |   |   |   | C-118 fiber 1, 14.83 km. Leased county fiber. |
| A3-P | A3 | 1.18 | 1.24 | 56 |   |   |   | C-102 fiber 1, 1.37 km. |
| A3-D | A3 | 5.02 | 5.16 | 35.8 |   |   |   | C-109 fiber 9, 5.83 km. HE-4 row C is SC/UPC, 1.93 dB, reflectance -34 dB. |
| A4-P | A4 | 1.44 | 1.4 | 57 |   |   |   | C-102 fiber 5, 2.05 km. |
| A4-D | A4 | 3.63 | 3.71 | 53 |   |   |   | C-109 fiber 13, 7.26 km. |
| A5-P | A5 | 1.22 | 1.3 | 56 |   |   |   | C-103 fiber 3, 1.71 km. |
| A5-D | A5 | 4.46 | 4.38 | 52 |   |   |   | C-112 fiber 5, 9.12 km. |
| A3-D repaired | A3 | 3.45 | 3.59 | 45 |   |   |   | Forecast, not a test result. Ignore once the A3-D retest is typed into row 11. |
| Leave the overrides blank to use the ENG-014 section 4 rules. |   |   |   |   |   |   |   |   |
| Antennas (MT-26-041 Table A-1) |   |   |   |   |   |   |   |   |
| Antenna | Tsys at LNB input (K) | LNB gain (dB) | Loss LNB to TX input (dB) | Max composite at TX input (dBm) |   |   |   |   |
| A1 | 98 | 61.2 | 5.3 | -18.5 |   |   |   |   |
| A2 | 82 | 63 | 5.8 | -13 |   |   |   |   |
| A3 | 110 | 58.2 | 6.6 | -20.5 |   |   |   |   |
| A4 | 165 | 58.2 | 5.1 | -23 |   |   |   |   |
| A5 | 88 | 61.2 | 7.4 | -17 |   |   |   |   |
| Customer limits (MT-26-041) |   |   |   |   |   |   |   |   |
| Gain target at 1550 MHz |   |   |   | 0 | dB | 3.2 |   |   |
| Gain tolerance |   |   |   | 1 | ± dB | 3.2 |   |   |
| Flatness, 950 to 2150 MHz |   |   |   | 3 | dB p-p | 3.3 |   |   |
| Flatness, any 40 MHz |   |   |   | 0.5 | dB p-p | 3.3 |   |   |
| Gain stability over temperature |   |   |   | 1.5 | ± dB | 3.4 |   |   |
| G/T degradation, maximum |   |   |   | 0.05 | dB | 3.5 |   |   |
| C/IM3, minimum |   |   |   | 60 | dBc | 3.6 |   |   |
| SFDR, minimum |   |   |   | 100 | dB·Hz^2/3 | 3.7 |   |   |
| Received power margin above lower limit |   |   |   | 3 | dB | 3.8 |   |   |
| Hub temperature, low |   |   |   | -20 | °C | 3.11. Must be a row in the qual temperature table |   |   |
| Hub temperature, high |   |   |   | 50 | °C | 3.11. Must be a row in the qual temperature table |   |   |
| ENG-014 Rev C allowances |   |   |   |   |   |   |   |   |
| Equipment jumpers, every case |   |   |   | 0.5 | dB optical | Section 1 |   |   |
| Ageing and repairs, noise / min power / headroom only |   |   |   | 1 | dB optical | Section 1 |   |   |
| C/IM3 margin in hand when choosing TX ATT |   |   |   | 1 | dB | Section 4.1 |   |   |
| JFL-1210 ratings (DS-1210 Rev E) |   |   |   |   |   |   |   |   |
| Receiver optical input, maximum |   |   |   | 5 | dBm |   |   |   |
| Receiver optical input, minimum |   |   |   | -7 | dBm |   |   |   |
| TX step attenuator range |   |   |   | 15 | dB | 1 dB steps |   |   |
| RX step attenuator range |   |   |   | 31 | dB | 1 dB steps |   |   |
| Smaller stock pad |   |   |   | 3 | dB optical | Fits at the receiver |   |   |
| Larger stock pad |   |   |   | 5 | dB optical | Fits at the receiver |   |   |
| ORL needed for rated RIN |   |   |   | 45 | dB | Below this the RIN number does not hold |   |   |
| A3-D repair forecast |   |   |   |   |   |   |   |   |
| HE-4 row C panel loss as found |   |   |   | 1.93 | dB | TFS-2291 OTDR event 3 |   |   |
| HE-4 row C panel loss after change to SC/APC |   |   |   | 0.36 | dB | Assumed. Highest SC/APC panel loss in TFS-2291 (county hut B) |   |   |
| Constants |   |   |   |   |   |   |   |   |
| Boltzmann constant |   |   |   | 0 | J/K |   |   |   |
| Electron charge |   |   |   | 0 | C |   |   |   |
| Source temperature |   |   |   | 290 | K | ENG-014 section 3 |   |   |
| Port impedance |   |   |   | 50 | ohm |   |   |   |

**Sheet: Unit data**

| Unit data: lot 2607 ATP, qual temperature data, and the values used in each case |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ATP figures at +25 °C case. Tested K. Larson 08/26 to 09/01/2026. Temperature data from QTR-1210-02 (one TX and one RX from lot 2511). |   |   |   |   |   |   |
| Transmitters |   |   |   |   |   |   |
| Serial | Launch power (dBm) | η\_TX (W/A) | RIN (dB/Hz) | Preamp NF (dB) | IIP3 (dBm) | S11 worst (dB) |
| T2607-031 | 6.1 | 0.762 | -153.1 | 3.4 | 14.6 | -16.8 |
| T2607-032 | 5.8 | 0.731 | -152.6 | 3.6 | 14.1 | -17.4 |
| T2607-033 | 6.3 | 0.785 | -153.4 | 3.3 | 14.3 | -16.2 |
| T2607-034 | 6 | 0.748 | -152.2 | 3.5 | 14.8 | -17.9 |
| T2607-035 | 5.9 | 0.719 | -152.8 | 3.8 | 14.9 | -16.5 |
| T2607-036 | 6.2 | 0.771 | -152.9 | 3.4 | 14.4 | -17.1 |
| Receivers |   |   |   |   |   |   |
| Serial | PD responsivity (A/W) | η\_RX (A/W) | Noise current (pA/√Hz) | OIP3 (dBm) | S22 worst (dB) |   |
| R2607-041 | 0.87 | 25.4 | 14.2 | 33.1 | -17.2 |   |
| R2607-042 | 0.85 | 24.6 | 14.8 | 32.6 | -16.4 |   |
| R2607-043 | 0.88 | 26.1 | 13.9 | 32.9 | -18 |   |
| R2607-044 | 0.86 | 25 | 14.5 | 33.4 | -16.9 |   |
| R2607-045 | 0.84 | 24.1 | 15.1 | 32.8 | -17.5 |   |
| R2607-046 | 0.87 | 25.7 | 14 | 33 | -16.7 |   |
| Change from +25 °C, transmitter |   |   |   |   |   |   |
| Case temp (°C) | RF gain (dB) | Launch power (dB) | RIN (dB) | IIP3 (dB) |   |   |
| -20 | 0.8 | 0.1 | -0.4 | 0.1 |   |   |
| 0 | 0.4 | 0.1 | -0.2 | 0.1 |   |   |
| 25 | 0 | 0 | 0 | 0 |   |   |
| 40 | -0.6 | -0.1 | 0.4 | -0.2 |   |   |
| 50 | -1 | -0.2 | 0.8 | -0.4 |   |   |
| Change from +25 °C, receiver |   |   |   |   |   |   |
| Case temp (°C) | RF gain (dB) |   |   |   |   |   |
| 15 | 0.1 |   |   |   |   |   |
| 25 | 0 |   |   |   |   |   |
| 30 | -0.1 |   |   |   |   |   |
| Values used in each case (ENG-014 section 2) |   |   |   |   |   |   |
| Value |   |   | Lot 2607 | Data sheet limit | Unit | Rule |
| Launch power, noise case |   |   | 6.05 | 6.05 | dBm | Lot mean. Lot mean also used in the data sheet column |
| Launch power, maximum |   |   | 6.4 | 6.6 | dBm | Lot max plus largest temperature rise |
| Launch power, minimum |   |   | 5.6 | 5.5 | dBm | Lot min plus largest temperature drop |
| η\_TX, settings |   |   | 0.7527 | n/a | W/A | Lot mean, +25 °C |
| η\_TX, noise case and headroom |   |   | 0.6408 | 0.62 | W/A | Lot min, at hot (20 log) |
| η\_TX, intermod case |   |   | 0.8607 | 0.88 | W/A | Lot max, at cold (20 log) |
| η\_RX, settings |   |   | 25.15 | n/a | A/W | Lot mean |
| η\_RX, intermod case |   |   | 26.1 | 27.5 | A/W | Lot max |
| η\_RX, gain headroom |   |   | 24.1 | 23 | A/W | Lot min (section 4.4) |
| PD responsivity |   |   | 0.84 | 0.82 | A/W | Lot min |
| RIN |   |   | -151.4 | -151 | dB/Hz | Lot max, at hot |
| Preamp NF |   |   | 3.8 | 4 | dB | Lot max |
| Receiver noise current |   |   | 15.1 | 16 | pA/√Hz | Lot max |
| TX IIP3 |   |   | 13.7 | 13.5 | dBm | Lot min less the largest temperature drop |
| RX OIP3 |   |   | 32.6 | 32 | dBm | Lot min |
| Gain stability, whole link, any frequency |   |   |   |   |   |   |
| Largest rise (TX + RX) |   |   | 0.9 |   | dB |   |
| Largest drop (TX + RX) |   |   | -1.1 |   | dB |   |

**Sheet: Link calc**

| Link calculation, one column per path (ENG-014 sections 1 to 4) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Optical dB count twice in RF dB. Noise and IP3 are referred to the transmitter RF input. Green rows go to the Summary. |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Unit | A1-P | A1-D | A2-P | A2-D | A3-P | A3-D | A4-P | A4-D | A5-P | A5-D | A3-D repaired |
| Path and antenna |   |   |   |   |   |   |   |   |   |   |   |   |
| Fiber loss, 1310 nm, two-way average | dB | 0.55 | 2.35 | 0.94 | 7.18 | 1.21 | 5.09 | 1.42 | 3.67 | 1.26 | 4.42 | 3.52 |
| ORL measured | dB | 58 | 54 | 57 | 51 | 56 | 35.8 | 57 | 53 | 56 | 52 | 45 |
| Tsys at LNB input | K | 98 | 98 | 82 | 82 | 110 | 110 | 165 | 165 | 88 | 88 | 110 |
| LNB gain less hub loss | dB | 55.9 | 55.9 | 57.2 | 57.2 | 51.6 | 51.6 | 53.1 | 53.1 | 53.8 | 53.8 | 51.6 |
| Max composite at TX input | dBm | -18.5 | -18.5 | -13 | -13 | -20.5 | -20.5 | -23 | -23 | -17 | -17 | -20.5 |
| Each of two equal carriers | dBm | -21.5103 | -21.5103 | -16.0103 | -16.0103 | -23.5103 | -23.5103 | -26.0103 | -26.0103 | -20.0103 | -20.0103 | -23.5103 |
| Settings |   |   |   |   |   |   |   |   |   |   |   |   |
| Optical pad fitted | dB | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| Optical loss, settings and intermod | dB | 4.05 | 2.85 | 4.44 | 7.68 | 1.71 | 5.59 | 1.92 | 4.17 | 4.76 | 4.92 | 4.02 |
| Optical loss, with ageing | dB | 5.05 | 3.85 | 5.44 | 8.68 | 2.71 | 6.59 | 2.92 | 5.17 | 5.76 | 5.92 | 5.02 |
| TX ATT | dB | 0 | 0 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gain before RX ATT, lot mean units | dB | 17.4428 | 19.8428 | 12.6628 | 8.1828 | 22.1228 | 14.3628 | 21.7028 | 17.2028 | 16.0228 | 15.7028 | 17.5028 |
| RX ATT | dB | 17 | 20 | 13 | 8 | 22 | 14 | 22 | 17 | 16 | 16 | 18 |
| Gain at 1550 MHz as set | dB | 0.4428 | -0.1572 | -0.3372 | 0.1828 | 0.1228 | 0.3628 | -0.2972 | 0.2028 | 0.0228 | -0.2972 | -0.4972 |
| Intermod case (high gain, no ageing) |   |   |   |   |   |   |   |   |   |   |   |   |
| Link gain, TX ATT and RX ATT at 0 | dB | 18.9302 | 21.3302 | 18.1502 | 11.6702 | 23.6102 | 15.8502 | 23.1902 | 18.6902 | 17.5102 | 17.1902 | 18.9902 |
| RX OIP3 referred to preamp input | dBm | 13.6698 | 11.2698 | 14.4498 | 20.9298 | 8.9898 | 16.7498 | 9.4098 | 13.9098 | 15.0898 | 15.4098 | 13.6098 |
| TX and RX combined IIP3, voltage addition | dBm | 10.6746 | 9.3068 | 11.0484 | 12.9473 | 7.7251 | 11.9522 | 8.0351 | 10.7933 | 11.3292 | 11.461 | 10.6444 |
| C/IM3 with TX ATT at 0 | dBc | 64.3697 | 61.6342 | 54.1175 | 57.9152 | 62.4708 | 70.925 | 68.0907 | 73.6073 | 62.6791 | 62.9426 | 68.3093 |
| C/IM3, worst case | dBc | 64.3697 | 61.6342 | 62.1175 | 61.9152 | 62.4708 | 70.925 | 68.0907 | 73.6073 | 62.6791 | 62.9426 | 68.3093 |
| IIP3 at TX connector | dBm | 10.6746 | 9.3068 | 15.0484 | 14.9473 | 7.7251 | 11.9522 | 8.0351 | 10.7933 | 11.3292 | 11.461 | 10.6444 |
| Noise case (low gain, hot, ageing in) |   |   |   |   |   |   |   |   |   |   |   |   |
| Noise factor: preamp | ratio | 2.3988 | 2.3988 | 2.3988 | 2.3988 | 2.3988 | 2.3988 | 2.3988 | 2.3988 | 2.3988 | 2.3988 | 2.3988 |
| Noise factor: laser RIN | ratio | 357.298 | 357.298 | 357.298 | 357.298 | 357.298 | 357.298 | 357.298 | 357.298 | 357.298 | 357.298 | 357.298 |
| Shot noise coefficient, per unit of optical loss | ratio | 46.7188 | 46.7188 | 46.7188 | 46.7188 | 46.7188 | 46.7188 | 46.7188 | 46.7188 | 46.7188 | 46.7188 | 46.7188 |
| Receiver noise coefficient, per unit of loss squared | ratio | 9.8271 | 9.8271 | 9.8271 | 9.8271 | 9.8271 | 9.8271 | 9.8271 | 9.8271 | 9.8271 | 9.8271 | 9.8271 |
| Noise factor: shot noise | ratio | 149.449 | 113.368 | 163.49 | 344.74 | 87.1951 | 213.055 | 91.5149 | 153.636 | 175.992 | 182.596 | 148.42 |
| Noise factor: receiver noise current | ratio | 100.56 | 57.8664 | 120.344 | 535.089 | 34.2315 | 204.374 | 37.7074 | 106.274 | 139.452 | 150.116 | 99.1805 |
| Link NF, TX ATT at 0 | dB | 27.8512 | 27.2504 | 28.0857 | 30.9326 | 26.8226 | 28.9049 | 26.8924 | 27.9212 | 28.2939 | 28.4036 | 27.834 |
| Link NF with TX ATT | dB | 27.8512 | 27.2504 | 32.0857 | 32.9326 | 26.8226 | 28.9049 | 26.8924 | 27.9212 | 28.2939 | 28.4036 | 27.834 |
| IFL noise temperature at TX input | K | 176525 | 153680 | 468489 | 569420 | 139236 | 225077 | 141497 | 179396 | 195501 | 200509 | 175826 |
| Added noise referred to LNB input | K | 0.4537 | 0.395 | 0.8927 | 1.085 | 0.9633 | 1.5572 | 0.693 | 0.8786 | 0.815 | 0.8359 | 1.2164 |
| G/T degradation, worst case | dB | 0.0201 | 0.0175 | 0.047 | 0.0571 | 0.0379 | 0.061 | 0.0182 | 0.0231 | 0.04 | 0.0411 | 0.0478 |
| Dynamic range and received power |   |   |   |   |   |   |   |   |   |   |   |   |
| SFDR, worst case, 1 Hz | dB·Hz^2/3 | 104.532 | 104.021 | 104.625 | 103.993 | 103.252 | 104.682 | 103.412 | 104.565 | 104.674 | 104.688 | 104.524 |
| Received power, maximum | dBm | 2.35 | 3.55 | 1.96 | -1.28 | 4.69 | 0.81 | 4.48 | 2.23 | 1.64 | 1.48 | 2.38 |
| Received power, minimum | dBm | 0.55 | 1.75 | 0.16 | -3.08 | 2.89 | -0.99 | 2.68 | 0.43 | -0.16 | -0.32 | 0.58 |
| Gain headroom: low-end gain with RX ATT at 0, over target | dB | 13.6749 | 16.0749 | 8.8949 | 4.4149 | 18.3549 | 10.5949 | 17.9349 | 13.4349 | 12.2549 | 11.9349 | 13.7349 |
| Checks against limits (1 = meets) |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.2 Gain, and headroom |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3.5 G/T |   | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 3.6 C/IM3 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3.7 SFDR |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3.8 Received power |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| ORL good enough for rated RIN |   | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| C / E |   | C | C | C | E | C | E | C | C | C | C | C |
| How much room the fiber has, at these settings |   |   |   |   |   |   |   |   |   |   |   |   |
| Noise factor allowed by the G/T limit, TX ATT at 0 | ratio | 1523.36 | 1523.36 | 684.473 | 1084.82 | 635.867 | 635.867 | 1346.16 | 1346.16 | 843.894 | 843.894 | 635.867 |
| Highest average fiber loss that meets G/T | dB | 4.9257 | 7.9257 | 1.3477 | 6.653 | 3.8564 | 3.8564 | 7.4873 | 7.4873 | 2.519 | 5.519 | 3.8564 |
| Room left (negative = loss to be removed) | dB | 4.3757 | 5.5757 | 0.4077 | -0.527 | 2.6464 | -1.2336 | 6.0673 | 3.8173 | 1.259 | 1.099 | 0.3364 |
| The room figure holds the pad and TX ATT fixed. A retest that moves either setting will show on the Summary. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pad choice**

| Pad choice: every path worked with no pad, 3 dB and 5 dB (ENG-014 section 4.2) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A pad is fitted only if maximum received power is over the rating, or if the receiver is setting the intermod and a pad lets the path meet both noise and intermod. Smallest pad that works. |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Unit | A1-P | A1-D | A2-P | A2-D | A3-P | A3-D | A4-P | A4-D | A5-P | A5-D | A3-D repaired |
| No pad |   |   |   |   |   |   |   |   |   |   |   |   |
| Optical loss, intermod | dB | 1.05 | 2.85 | 1.44 | 7.68 | 1.71 | 5.59 | 1.92 | 4.17 | 1.76 | 4.92 | 4.02 |
| RX OIP3 referred to preamp input | dBm | 7.6698 | 11.2698 | 8.4498 | 20.9298 | 8.9898 | 16.7498 | 9.4098 | 13.9098 | 9.0898 | 15.4098 | 13.6098 |
| TX ATT this pad would need | dB | 3 | 0 | 8 | 2 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| C/IM3 | dBc | 62.4258 | 61.6342 | 62.6512 | 61.9152 | 62.4708 | 70.925 | 68.0907 | 73.6073 | 61.6198 | 62.9426 | 68.3093 |
| NF | dB | 29.6262 | 27.2504 | 34.7382 | 32.9326 | 26.8226 | 28.9049 | 26.8924 | 27.9212 | 29.8388 | 28.4036 | 27.834 |
| G/T degradation | dB | 0.0302 | 0.0175 | 0.0862 | 0.0571 | 0.0379 | 0.061 | 0.0182 | 0.0231 | 0.0571 | 0.0411 | 0.0478 |
| Received power, maximum | dBm | 5.35 | 3.55 | 4.96 | -1.28 | 4.69 | 0.81 | 4.48 | 2.23 | 4.64 | 1.48 | 2.38 |
| Received power, minimum | dBm | 3.55 | 1.75 | 3.16 | -3.08 | 2.89 | -0.99 | 2.68 | 0.43 | 2.84 | -0.32 | 0.58 |
| Meets noise, intermod and power (1 = yes) |   | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| Smaller pad |   |   |   |   |   |   |   |   |   |   |   |   |
| Optical loss, intermod | dB | 4.05 | 5.85 | 4.44 | 10.68 | 4.71 | 8.59 | 4.92 | 7.17 | 4.76 | 7.92 | 7.02 |
| RX OIP3 referred to preamp input | dBm | 13.6698 | 17.2698 | 14.4498 | 26.9298 | 14.9898 | 22.7498 | 15.4098 | 19.9098 | 15.0898 | 21.4098 | 19.6098 |
| TX ATT this pad would need | dB | 0 | 0 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C/IM3 | dBc | 64.3697 | 67.256 | 62.1175 | 61.0172 | 69.5944 | 73.4017 | 74.9426 | 77.5568 | 62.6791 | 66.061 | 72.4376 |
| NF | dB | 27.8512 | 29.1183 | 32.0857 | 36.0212 | 28.2604 | 32.0369 | 28.4036 | 30.3716 | 28.2939 | 31.2112 | 30.2147 |
| G/T degradation | dB | 0.0201 | 0.0268 | 0.047 | 0.1155 | 0.0527 | 0.1247 | 0.0258 | 0.0405 | 0.04 | 0.0781 | 0.0824 |
| Received power, maximum | dBm | 2.35 | 0.55 | 1.96 | -4.28 | 1.69 | -2.19 | 1.48 | -0.77 | 1.64 | -1.52 | -0.62 |
| Received power, minimum | dBm | 0.55 | -1.25 | 0.16 | -6.08 | -0.11 | -3.99 | -0.32 | -2.57 | -0.16 | -3.32 | -2.42 |
| Meets noise, intermod and power (1 = yes) |   | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| Larger pad |   |   |   |   |   |   |   |   |   |   |   |   |
| Optical loss, intermod | dB | 6.05 | 7.85 | 6.44 | 12.68 | 6.71 | 10.59 | 6.92 | 9.17 | 6.76 | 9.92 | 9.02 |
| RX OIP3 referred to preamp input | dBm | 17.6698 | 21.2698 | 18.4498 | 30.9298 | 18.9898 | 26.7498 | 19.4098 | 23.9098 | 19.0898 | 25.4098 | 23.6098 |
| TX ATT this pad would need | dB | 0 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C/IM3 | dBc | 67.4925 | 69.0199 | 62.9111 | 61.2578 | 72.1697 | 74.0006 | 77.3545 | 78.6301 | 65.215 | 66.8536 | 73.5762 |
| NF | dB | 29.2899 | 31.1289 | 32.6431 | 39.3256 | 29.9023 | 34.8815 | 30.1122 | 32.8064 | 29.9516 | 33.8708 | 32.6027 |
| G/T degradation | dB | 0.0279 | 0.0426 | 0.0534 | 0.2436 | 0.0767 | 0.2371 | 0.0382 | 0.0707 | 0.0585 | 0.143 | 0.1418 |
| Received power, maximum | dBm | 0.35 | -1.45 | -0.04 | -6.28 | -0.31 | -4.19 | -0.52 | -2.77 | -0.36 | -3.52 | -2.62 |
| Received power, minimum | dBm | -1.45 | -3.25 | -1.84 | -8.08 | -2.11 | -5.99 | -2.32 | -4.57 | -2.16 | -5.32 | -4.42 |
| Meets noise, intermod and power (1 = yes) |   | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Decision |   |   |   |   |   |   |   |   |   |   |   |   |
| Received power over rating without a pad |   | yes | no | no | no | no | no | no | no | no | no | no |
| Receiver is setting the intermod, and no-pad case misses a limit |   | no | no | yes | no | no | no | no | no | yes | no | no |
| Pad by rule | dB | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |

**Sheet: Data sheet check**

| Data sheet check: same settings, but with units only as good as DS-1210 Rev E guarantees |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lot 2607 is six pairs and the job needs ten. This shows which paths still meet spec with a pair from any other lot that just passes the data sheet. Internal use. |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity | Unit | A1-P | A1-D | A2-P | A2-D | A3-P | A3-D | A4-P | A4-D | A5-P | A5-D | A3-D repaired |
| Optical pad, as chosen for lot 2607 | dB | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 |
| TX ATT, as chosen for lot 2607 | dB | 0 | 0 | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| RX OIP3 referred to preamp input | dBm | 12.4237 | 10.0237 | 13.2037 | 19.6837 | 7.7437 | 15.5037 | 8.1637 | 12.6637 | 13.8437 | 14.1637 | 12.3637 |
| C/IM3 | dBc | 62.8572 | 59.8459 | 60.6986 | 61.1467 | 60.4615 | 69.7746 | 66.1183 | 72.1235 | 61.3369 | 61.6384 | 66.7896 |
| NF | dB | 28.5195 | 27.9093 | 32.7587 | 33.6783 | 27.4782 | 29.5971 | 27.5483 | 28.5908 | 28.9715 | 29.0836 | 28.502 |
| G/T degradation | dB | 0.0234 | 0.0203 | 0.0549 | 0.0677 | 0.044 | 0.0715 | 0.0212 | 0.0269 | 0.0468 | 0.048 | 0.0557 |
| SFDR | dB·Hz^2/3 | 103.583 | 102.986 | 103.704 | 103.24 | 102.145 | 103.837 | 102.317 | 103.624 | 103.775 | 103.8 | 103.572 |
| Received power, maximum | dBm | 2.55 | 3.75 | 2.16 | -1.08 | 4.89 | 1.01 | 4.68 | 2.43 | 1.84 | 1.68 | 2.58 |
| Received power, minimum | dBm | 0.45 | 1.65 | 0.06 | -3.18 | 2.79 | -1.09 | 2.58 | 0.33 | -0.26 | -0.42 | 0.48 |
| Gain headroom over target | dB | 12.9824 | 15.3824 | 8.2024 | 3.7224 | 17.6624 | 9.9024 | 17.2424 | 12.7424 | 11.5624 | 11.2424 | 13.0424 |
| Any data sheet pair will do? |   | yes | no | no | no | yes | no | yes | yes | yes | yes | no |
| Paths marked "yes" can take a pair from another lot with no change to pad or TX ATT. Paths marked "no" need a lot 2607 pair. |   |   |   |   |   |   |   |   |   |   |   |   |
| RX ATT is set for each pair at commissioning, so it is not checked here beyond headroom. |   |   |   |   |   |   |   |   |   |   |   |   |
| With the TFS-2291 losses: A1-D misses here only because its TX ATT is at 0. With TX ATT at 1 dB it would also take a data sheet pair (C/IM3 rises 2 dB, G/T goes to 0.026 dB). |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Flatness**

| Flatness, all 36 TX/RX pairings in lot 2607 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rows 8 on: left block is TX + RX response for each pairing. Right block is the peak to peak over the 40 MHz that starts at that frequency (five sweep points). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Worst full band | 2.07 | dB p-p |   | Pairing | 035 / 043 |   |   |   |   |   |   |   |   |   |   |
| Worst 40 MHz | 0.33 | dB p-p |   | Pairing | 035 / 045 |   |   |   |   |   |   |   |   |   |   |
| Freq (MHz) | 031 / 041 | 031 / 042 | 031 / 043 | 031 / 044 | 031 / 045 | 031 / 046 | 032 / 041 | 032 / 042 | 032 / 043 | 032 / 044 | 032 / 045 | 032 / 046 | 033 / 041 | 033 / 042 | 033 / 043 |
| p-p / worst | 1.66 | 1.49 | 1.78 | 1.61 | 1.75 | 1.39 | 1.66 | 1.5 | 1.78 | 1.62 | 1.78 | 1.44 | 1.81 | 1.68 | 1.99 |
| 950 | 0.39 | 0.3 | 0.56 | 0.27 | 0.32 | 0.32 | 0.16 | 0.07 | 0.33 | 0.04 | 0.09 | 0.09 | 0.5 | 0.41 | 0.67 |
| 960 | 0.38 | 0.28 | 0.55 | 0.26 | 0.33 | 0.29 | 0.16 | 0.06 | 0.33 | 0.04 | 0.11 | 0.07 | 0.53 | 0.43 | 0.7 |
| 970 | 0.42 | 0.28 | 0.56 | 0.31 | 0.35 | 0.32 | 0.15 | 0.01 | 0.29 | 0.04 | 0.08 | 0.05 | 0.56 | 0.42 | 0.7 |
| 980 | 0.43 | 0.28 | 0.56 | 0.31 | 0.34 | 0.31 | 0.15 | 0 | 0.28 | 0.03 | 0.06 | 0.03 | 0.58 | 0.43 | 0.71 |
| 990 | 0.41 | 0.27 | 0.55 | 0.31 | 0.34 | 0.29 | 0.13 | -0.01 | 0.27 | 0.03 | 0.06 | 0.01 | 0.56 | 0.42 | 0.7 |
| 1000 | 0.38 | 0.26 | 0.53 | 0.3 | 0.34 | 0.26 | 0.11 | -0.01 | 0.26 | 0.03 | 0.07 | -0.01 | 0.53 | 0.41 | 0.68 |
| 1010 | 0.34 | 0.23 | 0.46 | 0.26 | 0.27 | 0.24 | 0.09 | -0.02 | 0.21 | 0.01 | 0.02 | -0.01 | 0.51 | 0.4 | 0.63 |
| 1020 | 0.33 | 0.23 | 0.44 | 0.26 | 0.28 | 0.22 | 0.09 | -0.01 | 0.2 | 0.02 | 0.04 | -0.02 | 0.47 | 0.37 | 0.58 |
| 1030 | 0.31 | 0.21 | 0.44 | 0.22 | 0.26 | 0.21 | 0.1 | 0 | 0.23 | 0.01 | 0.05 | 0 | 0.45 | 0.35 | 0.58 |
| 1040 | 0.28 | 0.22 | 0.43 | 0.2 | 0.24 | 0.21 | 0.08 | 0.02 | 0.23 | 0 | 0.04 | 0.01 | 0.4 | 0.34 | 0.55 |
| 1050 | 0.3 | 0.22 | 0.43 | 0.2 | 0.27 | 0.23 | 0.15 | 0.07 | 0.28 | 0.05 | 0.12 | 0.08 | 0.41 | 0.33 | 0.54 |
| 1060 | 0.3 | 0.24 | 0.45 | 0.19 | 0.27 | 0.23 | 0.18 | 0.12 | 0.33 | 0.07 | 0.15 | 0.11 | 0.41 | 0.35 | 0.56 |
| 1070 | 0.31 | 0.24 | 0.46 | 0.22 | 0.28 | 0.26 | 0.2 | 0.13 | 0.35 | 0.11 | 0.17 | 0.15 | 0.43 | 0.36 | 0.58 |
| 1080 | 0.32 | 0.22 | 0.46 | 0.24 | 0.3 | 0.26 | 0.23 | 0.13 | 0.37 | 0.15 | 0.21 | 0.17 | 0.44 | 0.34 | 0.58 |
| 1090 | 0.37 | 0.23 | 0.5 | 0.29 | 0.36 | 0.27 | 0.28 | 0.14 | 0.41 | 0.2 | 0.27 | 0.18 | 0.47 | 0.33 | 0.6 |
| 1100 | 0.37 | 0.23 | 0.52 | 0.31 | 0.39 | 0.29 | 0.27 | 0.13 | 0.42 | 0.21 | 0.29 | 0.19 | 0.47 | 0.33 | 0.62 |
| 1110 | 0.39 | 0.23 | 0.51 | 0.35 | 0.39 | 0.3 | 0.28 | 0.12 | 0.4 | 0.24 | 0.28 | 0.19 | 0.48 | 0.32 | 0.6 |
| 1120 | 0.4 | 0.21 | 0.5 | 0.35 | 0.4 | 0.27 | 0.3 | 0.11 | 0.4 | 0.25 | 0.3 | 0.17 | 0.51 | 0.32 | 0.61 |
| 1130 | 0.43 | 0.19 | 0.5 | 0.35 | 0.39 | 0.25 | 0.34 | 0.1 | 0.41 | 0.26 | 0.3 | 0.16 | 0.51 | 0.27 | 0.58 |
| 1140 | 0.38 | 0.15 | 0.43 | 0.31 | 0.35 | 0.22 | 0.35 | 0.12 | 0.4 | 0.28 | 0.32 | 0.19 | 0.47 | 0.24 | 0.52 |
| 1150 | 0.38 | 0.17 | 0.44 | 0.32 | 0.33 | 0.21 | 0.34 | 0.13 | 0.4 | 0.28 | 0.29 | 0.17 | 0.46 | 0.25 | 0.52 |
| 1160 | 0.36 | 0.14 | 0.41 | 0.3 | 0.32 | 0.21 | 0.35 | 0.13 | 0.4 | 0.29 | 0.31 | 0.2 | 0.43 | 0.21 | 0.48 |
| 1170 | 0.35 | 0.16 | 0.41 | 0.3 | 0.3 | 0.2 | 0.35 | 0.16 | 0.41 | 0.3 | 0.3 | 0.2 | 0.4 | 0.21 | 0.46 |
| 1180 | 0.33 | 0.17 | 0.4 | 0.27 | 0.29 | 0.23 | 0.35 | 0.19 | 0.42 | 0.29 | 0.31 | 0.25 | 0.37 | 0.21 | 0.44 |
| 1190 | 0.33 | 0.17 | 0.42 | 0.27 | 0.32 | 0.24 | 0.36 | 0.2 | 0.45 | 0.3 | 0.35 | 0.27 | 0.34 | 0.18 | 0.43 |
| 1200 | 0.37 | 0.22 | 0.46 | 0.31 | 0.34 | 0.29 | 0.41 | 0.26 | 0.5 | 0.35 | 0.38 | 0.33 | 0.38 | 0.23 | 0.47 |
| 1210 | 0.35 | 0.2 | 0.44 | 0.31 | 0.35 | 0.27 | 0.41 | 0.26 | 0.5 | 0.37 | 0.41 | 0.33 | 0.39 | 0.24 | 0.48 |
| 1220 | 0.42 | 0.22 | 0.49 | 0.33 | 0.39 | 0.32 | 0.44 | 0.24 | 0.51 | 0.35 | 0.41 | 0.34 | 0.43 | 0.23 | 0.5 |
| 1230 | 0.45 | 0.24 | 0.53 | 0.39 | 0.42 | 0.34 | 0.43 | 0.22 | 0.51 | 0.37 | 0.4 | 0.32 | 0.45 | 0.24 | 0.53 |
| 1240 | 0.46 | 0.23 | 0.53 | 0.39 | 0.42 | 0.34 | 0.44 | 0.21 | 0.51 | 0.37 | 0.4 | 0.32 | 0.46 | 0.23 | 0.53 |
| 1250 | 0.48 | 0.21 | 0.5 | 0.38 | 0.42 | 0.33 | 0.43 | 0.16 | 0.45 | 0.33 | 0.37 | 0.28 | 0.5 | 0.23 | 0.52 |
| 1260 | 0.49 | 0.2 | 0.52 | 0.41 | 0.43 | 0.33 | 0.4 | 0.11 | 0.43 | 0.32 | 0.34 | 0.24 | 0.5 | 0.21 | 0.53 |
| 1270 | 0.45 | 0.19 | 0.45 | 0.38 | 0.39 | 0.28 | 0.37 | 0.11 | 0.37 | 0.3 | 0.31 | 0.2 | 0.49 | 0.23 | 0.49 |
| 1280 | 0.4 | 0.19 | 0.42 | 0.34 | 0.33 | 0.25 | 0.3 | 0.09 | 0.32 | 0.24 | 0.23 | 0.15 | 0.43 | 0.22 | 0.45 |
| 1290 | 0.37 | 0.17 | 0.38 | 0.33 | 0.3 | 0.24 | 0.28 | 0.08 | 0.29 | 0.24 | 0.21 | 0.15 | 0.41 | 0.21 | 0.42 |
| 1300 | 0.35 | 0.17 | 0.35 | 0.28 | 0.26 | 0.22 | 0.24 | 0.06 | 0.24 | 0.17 | 0.15 | 0.11 | 0.38 | 0.2 | 0.38 |
| 1310 | 0.29 | 0.15 | 0.31 | 0.23 | 0.23 | 0.2 | 0.21 | 0.07 | 0.23 | 0.15 | 0.15 | 0.12 | 0.35 | 0.21 | 0.37 |
| 1320 | 0.28 | 0.19 | 0.29 | 0.21 | 0.2 | 0.21 | 0.18 | 0.09 | 0.19 | 0.11 | 0.1 | 0.11 | 0.31 | 0.22 | 0.32 |
| 1330 | 0.26 | 0.21 | 0.28 | 0.21 | 0.2 | 0.21 | 0.17 | 0.12 | 0.19 | 0.12 | 0.11 | 0.12 | 0.28 | 0.23 | 0.3 |
| 1340 | 0.26 | 0.22 | 0.3 | 0.18 | 0.21 | 0.21 | 0.17 | 0.13 | 0.21 | 0.09 | 0.12 | 0.12 | 0.3 | 0.26 | 0.34 |
| 1350 | 0.27 | 0.2 | 0.32 | 0.19 | 0.22 | 0.23 | 0.16 | 0.09 | 0.21 | 0.08 | 0.11 | 0.12 | 0.3 | 0.23 | 0.35 |
| 1360 | 0.26 | 0.18 | 0.3 | 0.17 | 0.22 | 0.21 | 0.12 | 0.04 | 0.16 | 0.03 | 0.08 | 0.07 | 0.31 | 0.23 | 0.35 |
| 1370 | 0.27 | 0.19 | 0.3 | 0.17 | 0.22 | 0.2 | 0.1 | 0.02 | 0.13 | 0 | 0.05 | 0.03 | 0.32 | 0.24 | 0.35 |
| 1380 | 0.27 | 0.18 | 0.28 | 0.19 | 0.21 | 0.2 | 0.1 | 0.01 | 0.11 | 0.02 | 0.04 | 0.03 | 0.31 | 0.22 | 0.32 |
| 1390 | 0.25 | 0.15 | 0.25 | 0.16 | 0.19 | 0.18 | 0.03 | -0.07 | 0.03 | -0.06 | -0.03 | -0.04 | 0.3 | 0.2 | 0.3 |
| 1400 | 0.19 | 0.13 | 0.19 | 0.13 | 0.13 | 0.13 | 0 | -0.06 | 0 | -0.06 | -0.06 | -0.06 | 0.27 | 0.21 | 0.27 |
| 1410 | 0.14 | 0.09 | 0.16 | 0.08 | 0.1 | 0.09 | -0.04 | -0.09 | -0.02 | -0.1 | -0.08 | -0.09 | 0.22 | 0.17 | 0.24 |
| 1420 | 0.12 | 0.08 | 0.1 | 0.05 | 0.05 | 0.07 | -0.05 | -0.09 | -0.07 | -0.12 | -0.12 | -0.1 | 0.2 | 0.16 | 0.18 |
| 1430 | 0.05 | 0.05 | 0.06 | -0.01 | 0 | 0.01 | -0.09 | -0.09 | -0.08 | -0.15 | -0.14 | -0.13 | 0.15 | 0.15 | 0.16 |
| 1440 | 0.01 | 0.05 | 0.02 | -0.04 | -0.05 | 0.01 | -0.1 | -0.06 | -0.09 | -0.15 | -0.16 | -0.1 | 0.08 | 0.12 | 0.09 |
| 1450 | -0.03 | 0.05 | 0.01 | -0.04 | -0.06 | 0.01 | -0.11 | -0.03 | -0.07 | -0.12 | -0.14 | -0.07 | 0.05 | 0.13 | 0.09 |
| 1460 | -0.04 | 0.06 | 0 | -0.07 | -0.05 | 0.01 | -0.11 | -0.01 | -0.07 | -0.14 | -0.12 | -0.06 | -0.01 | 0.09 | 0.03 |
| 1470 | -0.07 | 0.06 | -0.02 | -0.09 | -0.07 | 0.01 | -0.1 | 0.03 | -0.05 | -0.12 | -0.1 | -0.02 | -0.02 | 0.11 | 0.03 |
| 1480 | -0.05 | 0.04 | 0 | -0.1 | -0.06 | 0 | -0.06 | 0.03 | -0.01 | -0.11 | -0.07 | -0.01 | -0.01 | 0.08 | 0.04 |

… (67 more rows and more columns in the original file)

**Sheet: Sweeps**

| Gain response relative to 1550 MHz (dB RF), +25 °C, from the lot 2607 ATP file |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Freq (MHz) | T2607-031 | T2607-032 | T2607-033 | T2607-034 | T2607-035 | T2607-036 | R2607-041 | R2607-042 | R2607-043 | R2607-044 | R2607-045 | R2607-046 |
| 950 | 0.39 | 0.16 | 0.5 | 0.07 | 0.52 | 0.39 | 0 | -0.09 | 0.17 | -0.12 | -0.07 | -0.07 |
| 960 | 0.37 | 0.15 | 0.52 | 0.06 | 0.51 | 0.4 | 0.01 | -0.09 | 0.18 | -0.11 | -0.04 | -0.08 |
| 970 | 0.37 | 0.1 | 0.51 | 0.04 | 0.5 | 0.35 | 0.05 | -0.09 | 0.19 | -0.06 | -0.02 | -0.05 |
| 980 | 0.36 | 0.08 | 0.51 | 0.01 | 0.46 | 0.32 | 0.07 | -0.08 | 0.2 | -0.05 | -0.02 | -0.05 |
| 990 | 0.34 | 0.06 | 0.49 | 0 | 0.44 | 0.28 | 0.07 | -0.07 | 0.21 | -0.03 | 0 | -0.05 |
| 1000 | 0.32 | 0.05 | 0.47 | -0.03 | 0.41 | 0.27 | 0.06 | -0.06 | 0.21 | -0.02 | 0.02 | -0.06 |
| 1010 | 0.28 | 0.03 | 0.45 | -0.05 | 0.38 | 0.24 | 0.06 | -0.05 | 0.18 | -0.02 | -0.01 | -0.04 |
| 1020 | 0.27 | 0.03 | 0.41 | -0.04 | 0.36 | 0.22 | 0.06 | -0.04 | 0.17 | -0.01 | 0.01 | -0.05 |
| 1030 | 0.24 | 0.03 | 0.38 | -0.06 | 0.34 | 0.22 | 0.07 | -0.03 | 0.2 | -0.02 | 0.02 | -0.03 |
| 1040 | 0.22 | 0.02 | 0.34 | -0.06 | 0.31 | 0.22 | 0.06 | 0 | 0.21 | -0.02 | 0.02 | -0.01 |
| 1050 | 0.21 | 0.06 | 0.32 | -0.03 | 0.31 | 0.23 | 0.09 | 0.01 | 0.22 | -0.01 | 0.06 | 0.02 |
| 1060 | 0.2 | 0.08 | 0.31 | -0.01 | 0.3 | 0.22 | 0.1 | 0.04 | 0.25 | -0.01 | 0.07 | 0.03 |
| 1070 | 0.2 | 0.09 | 0.32 | -0.01 | 0.31 | 0.24 | 0.11 | 0.04 | 0.26 | 0.02 | 0.08 | 0.06 |
| 1080 | 0.19 | 0.1 | 0.31 | 0.02 | 0.32 | 0.24 | 0.13 | 0.03 | 0.27 | 0.05 | 0.11 | 0.07 |
| 1090 | 0.21 | 0.12 | 0.31 | 0.04 | 0.33 | 0.24 | 0.16 | 0.02 | 0.29 | 0.08 | 0.15 | 0.06 |
| 1100 | 0.22 | 0.12 | 0.32 | 0.05 | 0.33 | 0.23 | 0.15 | 0.01 | 0.3 | 0.09 | 0.17 | 0.07 |
| 1110 | 0.23 | 0.12 | 0.32 | 0.06 | 0.33 | 0.23 | 0.16 | 0 | 0.28 | 0.12 | 0.16 | 0.07 |
| 1120 | 0.22 | 0.12 | 0.33 | 0.08 | 0.34 | 0.23 | 0.18 | -0.01 | 0.28 | 0.13 | 0.18 | 0.05 |
| 1130 | 0.23 | 0.14 | 0.31 | 0.09 | 0.32 | 0.23 | 0.2 | -0.04 | 0.27 | 0.12 | 0.16 | 0.02 |
| 1140 | 0.2 | 0.17 | 0.29 | 0.08 | 0.3 | 0.22 | 0.18 | -0.05 | 0.23 | 0.11 | 0.15 | 0.02 |
| 1150 | 0.21 | 0.17 | 0.29 | 0.1 | 0.32 | 0.23 | 0.17 | -0.04 | 0.23 | 0.11 | 0.12 | 0 |
| 1160 | 0.2 | 0.19 | 0.27 | 0.12 | 0.32 | 0.24 | 0.16 | -0.06 | 0.21 | 0.1 | 0.12 | 0.01 |
| 1170 | 0.21 | 0.21 | 0.26 | 0.12 | 0.33 | 0.24 | 0.14 | -0.05 | 0.2 | 0.09 | 0.09 | -0.01 |
| 1180 | 0.21 | 0.23 | 0.25 | 0.15 | 0.35 | 0.27 | 0.12 | -0.04 | 0.19 | 0.06 | 0.08 | 0.02 |
| 1190 | 0.23 | 0.26 | 0.24 | 0.17 | 0.38 | 0.29 | 0.1 | -0.06 | 0.19 | 0.04 | 0.09 | 0.01 |
| 1200 | 0.26 | 0.3 | 0.27 | 0.21 | 0.38 | 0.32 | 0.11 | -0.04 | 0.2 | 0.05 | 0.08 | 0.03 |
| 1210 | 0.25 | 0.31 | 0.29 | 0.23 | 0.42 | 0.33 | 0.1 | -0.05 | 0.19 | 0.06 | 0.1 | 0.02 |
| 1220 | 0.29 | 0.31 | 0.3 | 0.24 | 0.44 | 0.36 | 0.13 | -0.07 | 0.2 | 0.04 | 0.1 | 0.03 |
| 1230 | 0.33 | 0.31 | 0.33 | 0.25 | 0.44 | 0.38 | 0.12 | -0.09 | 0.2 | 0.06 | 0.09 | 0.01 |
| 1240 | 0.34 | 0.32 | 0.34 | 0.26 | 0.47 | 0.37 | 0.12 | -0.11 | 0.19 | 0.05 | 0.08 | 0 |
| 1250 | 0.35 | 0.3 | 0.37 | 0.26 | 0.48 | 0.35 | 0.13 | -0.14 | 0.15 | 0.03 | 0.07 | -0.02 |
| 1260 | 0.37 | 0.28 | 0.38 | 0.23 | 0.48 | 0.36 | 0.12 | -0.17 | 0.15 | 0.04 | 0.06 | -0.04 |
| 1270 | 0.35 | 0.27 | 0.39 | 0.21 | 0.45 | 0.33 | 0.1 | -0.16 | 0.1 | 0.03 | 0.04 | -0.07 |
| 1280 | 0.34 | 0.24 | 0.37 | 0.2 | 0.43 | 0.33 | 0.06 | -0.15 | 0.08 | 0 | -0.01 | -0.09 |
| 1290 | 0.33 | 0.24 | 0.37 | 0.17 | 0.41 | 0.3 | 0.04 | -0.16 | 0.05 | 0 | -0.03 | -0.09 |
| 1300 | 0.32 | 0.21 | 0.35 | 0.15 | 0.4 | 0.3 | 0.03 | -0.15 | 0.03 | -0.04 | -0.06 | -0.1 |
| 1310 | 0.29 | 0.21 | 0.35 | 0.14 | 0.39 | 0.29 | 0 | -0.14 | 0.02 | -0.06 | -0.06 | -0.09 |
| 1320 | 0.29 | 0.19 | 0.32 | 0.16 | 0.37 | 0.28 | -0.01 | -0.1 | 0 | -0.08 | -0.09 | -0.08 |
| 1330 | 0.29 | 0.2 | 0.31 | 0.14 | 0.37 | 0.29 | -0.03 | -0.08 | -0.01 | -0.08 | -0.09 | -0.08 |
| 1340 | 0.28 | 0.19 | 0.32 | 0.13 | 0.34 | 0.3 | -0.02 | -0.06 | 0.02 | -0.1 | -0.07 | -0.07 |
| 1350 | 0.29 | 0.18 | 0.32 | 0.13 | 0.35 | 0.28 | -0.02 | -0.09 | 0.03 | -0.1 | -0.07 | -0.06 |
| 1360 | 0.27 | 0.13 | 0.32 | 0.11 | 0.35 | 0.26 | -0.01 | -0.09 | 0.03 | -0.1 | -0.05 | -0.06 |
| 1370 | 0.27 | 0.1 | 0.32 | 0.11 | 0.32 | 0.24 | 0 | -0.08 | 0.03 | -0.1 | -0.05 | -0.07 |
| 1380 | 0.27 | 0.1 | 0.31 | 0.07 | 0.31 | 0.21 | 0 | -0.09 | 0.01 | -0.08 | -0.06 | -0.07 |
| 1390 | 0.25 | 0.03 | 0.3 | 0.05 | 0.26 | 0.18 | 0 | -0.1 | 0 | -0.09 | -0.06 | -0.07 |
| 1400 | 0.21 | 0.02 | 0.29 | 0.02 | 0.24 | 0.14 | -0.02 | -0.08 | -0.02 | -0.08 | -0.08 | -0.08 |
| 1410 | 0.18 | 0 | 0.26 | 0.01 | 0.19 | 0.11 | -0.04 | -0.09 | -0.02 | -0.1 | -0.08 | -0.09 |
| 1420 | 0.15 | -0.02 | 0.23 | -0.01 | 0.15 | 0.08 | -0.03 | -0.07 | -0.05 | -0.1 | -0.1 | -0.08 |
| 1430 | 0.11 | -0.03 | 0.21 | -0.03 | 0.12 | 0.08 | -0.06 | -0.06 | -0.05 | -0.12 | -0.11 | -0.1 |
| 1440 | 0.08 | -0.03 | 0.15 | -0.07 | 0.08 | 0.03 | -0.07 | -0.03 | -0.06 | -0.12 | -0.13 | -0.07 |
| 1450 | 0.06 | -0.02 | 0.14 | -0.05 | 0.08 | 0.04 | -0.09 | -0.01 | -0.05 | -0.1 | -0.12 | -0.05 |
| 1460 | 0.05 | -0.02 | 0.08 | -0.06 | 0.04 | 0.02 | -0.09 | 0.01 | -0.05 | -0.12 | -0.1 | -0.04 |
| 1470 | 0.02 | -0.01 | 0.07 | -0.06 | 0.04 | 0.04 | -0.09 | 0.04 | -0.04 | -0.11 | -0.09 | -0.01 |
| 1480 | 0.01 | 0 | 0.05 | -0.04 | 0.06 | 0.04 | -0.06 | 0.03 | -0.01 | -0.11 | -0.07 | -0.01 |
| 1490 | 0.03 | 0.01 | 0.06 | -0.01 | 0.04 | 0.03 | -0.04 | 0.03 | 0 | -0.09 | -0.04 | 0 |
| 1500 | 0.01 | 0.02 | 0.05 | 0.03 | 0.03 | 0.04 | -0.02 | 0.04 | 0.01 | -0.07 | -0.03 | 0.03 |
| 1510 | 0.03 | 0.02 | 0.06 | 0.02 | 0.04 | 0.03 | -0.01 | 0.03 | 0.02 | -0.05 | 0 | 0.02 |
| 1520 | 0.02 | 0.02 | 0.05 | 0.01 | 0.04 | 0.02 | -0.01 | 0.03 | 0.02 | -0.02 | 0.02 | 0.02 |

… (63 more rows in the original file)

**Sheet: Notes**

| Method, assumptions and limits of the data |   |
|---|---|
| Method |   |
| Rules | ENG-014 Rev C throughout. Lot worst values are stacked whichever serials they come from, then qual temperature changes for -20 to +50 °C hub are applied. |
| Noise | NF(TX input) = 10 log \[F preamp + Z0/(η\_TX² k T0) × (P² RIN + 2q P l / R + i² l² / R²)\] + TX ATT, where l is optical loss as a ratio, R is PD responsivity and P is launch power. η\_TX already includes the preamp. |
| G/T | Degradation = 10 log \[1 + Te / (G × Tsys)\], Te = 290 (F - 1), G = LNB gain less the hub loss to that TX input. |
| Intermod | 1/IIP3 = 1/IIP3(TX) + 1/(OIP3(RX)/gain) in mW, which is voltage addition. C/IM3 = 2 × (IIP3 + TX ATT - carrier level), carrier level 3.01 dB below max composite. |
| SFDR | 2/3 × (IIP3 - NF + 174 dBm/Hz) using the exact kT0 value, -173.98. |
| Sources |   |
| Fiber | TFS-2291, 1310 nm, IFL fibers only, two directions averaged. The 1550 nm columns and spare fibers are not used. OLTS results agree with the sum of the OTDR events and sections to within 0.01 dB on all ten paths. |
| Antennas | MT-26-041 Table A-1. The composite already includes 2 dB for growth, so none is added. The hub loss to each TX input already includes the divider. |
| Units | Lot 2607 ATP, six transmitters and six receivers. ATP values at +25 °C. |
| Judgment calls and assumptions |   |
| A3-D as found | Calculated with rated RIN. Measured ORL is 35.8 dB against the 45 dB our RIN rating needs, so the real figure could be worse than shown. It is an E until the panel is fixed, even if the loss alone were acceptable. |
| A3-D repaired | Assumes HE-4 row C goes from 1.93 dB to 0.36 dB, the highest SC/APC panel loss in the report, and ORL reaches at least 45 dB. To be replaced with the retest result. |
| Case temperature | Qual data is by case temperature. Hub air temperature of +50 °C is taken as +50 °C case. If the hub module runs hotter than the air, noise rises a little. The qual table stops at +50. |
| Qual sample | The temperature data comes from one transmitter and one receiver from lot 2511, not from lot 2607. |
| Flatness | Sweeps are at +25 °C only. There is no swept data over temperature. The qual report gives only the largest gain change at any frequency (1.1 dB, TX and RX together), so margin of 0.93 dB on the 3.0 dB limit is not proven at the temperature extremes. |
| Gain stability | Hub and ER temperature only. One dB of fiber ageing would lower gain 2 dB. That is recovered with the RX attenuator, and every path has at least 4 dB of headroom with the ageing loss already in. |
| Route diversity | Outside our scope, but the OTDR list puts both routes of three antennas through the same handhole: A3 at HH-08, A4 at HH-09, A5 at HH-10. |
| Rounding | Summary shows rounded values. Pass or fail is decided on the unrounded ones. |
