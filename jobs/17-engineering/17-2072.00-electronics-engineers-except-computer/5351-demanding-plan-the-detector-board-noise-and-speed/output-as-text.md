# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DB-4417\_calculations\_Series8.xlsx

[Open the file](output/DB-4417_calculations_Series8.xlsx) · Excel workbook, 1.3 MB

**Sheet: Summary**

| DB-4417 modification for the Series 8 line rate: calculation workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Supports the modification plan. Live: change an input on Inputs or a part in the green columns of Model and this page moves. |   |   |   |   |   |   |
| Limit (DSR-0812 Rev B) | Unit | Limit | Present (Rev D at Series 8 rate, hot) | Modified, hot | Margin | Met? |
| Channel 1 |   |   |   |   |   |   |
| Bandwidth, −3 dB | MHz | 2 | 1.3708 | 2.2748 | 0.2748 | yes |
| Step overshoot, at most | % | 8 | 11.9228 | 3.227 | 4.773 | yes |
| Attenuation at 8 MHz | dB | 24 | 59.3939 | 29.7147 | 5.7147 | yes |
| SNR, K class (needs 1 dB over) | dB | 50 | 41.8584 | 51.4926 | 1.4926 | yes |
| SNR, N class (needs 1 dB over) | dB | 64 | 59.943 | 67.0232 | 3.0232 | yes |
| SNR, W class (needs 1 dB over) | dB | 72 | 69.6103 | 70.5921 | -1.4079 | NO |
| Smallest step resolved, K class, at most | % | 1.6 | 4.0369 | 1.3315 | 0.2685 | yes |
| Smallest step resolved, N class, at most | % | 0.35 | 0.5033 | 0.2227 | 0.1273 | yes |
| Smallest step resolved, W class, at most | % | 0.4 | 0.1654 | 0.1477 | 0.2523 | yes |
| Peak at op amp output, at most | V | 3.3 | 4.3502 | 2.9665 | 0.3335 | yes |
| Dark offset into the clamp, at most | V | 0.6 | 0.0006 | 0.5454 | 0.0546 | yes |
| Channel 2 |   |   |   |   |   |   |
| Bandwidth, −3 dB | MHz | 1.4 | 1.3515 | 1.4926 | 0.0926 | yes |
| Step overshoot, at most | % | 8 | 16.1409 | 4.7072 | 3.2928 | yes |
| Attenuation at 8 MHz | dB | 24 | 62.4638 | 43.2088 | 19.2088 | yes |
| SNR, K class (needs 1 dB over) | dB | 44.5 | 41.706 | 46.1722 | 1.6722 | yes |
| SNR, N class (needs 1 dB over) | dB | 57 | 55.6937 | 59.8713 | 2.8713 | yes |
| SNR, W class (needs 1 dB over) | dB | 66 | 66.3959 | 69.1875 | 3.1875 | yes |
| Smallest step resolved, K class, at most | % | 3 | 4.1084 | 2.4567 | 0.5433 | yes |
| Smallest step resolved, N class, at most | % | 0.75 | 0.8209 | 0.5075 | 0.2425 | yes |
| Smallest step resolved, W class, at most | % | 0.35 | 0.2394 | 0.1736 | 0.1764 | yes |
| Peak at op amp output, at most | V | 3.3 | 5.7339 | 2.9382 | 0.3618 | yes |
| Dark offset into the clamp, at most | V | 0.6 | 2.0979 | 0.2112 | 0.3888 | yes |
| Board |   |   |   |   |   |   |
| +5VA current, at most | mA | 100 | 79 | 85.5981 | 14.4019 | yes |
| −5VA current, at most | mA | 100 | 74 | 80.1 | 19.9 | yes |
| Model check |   |   |   |   |   |   |
| Largest model error, bandwidth |   |   |   | 0.0083 |   |   |
| Largest model error, dark noise |   |   |   | 0.0009 |   |   |
| Trial A (independent): model − measured SNR, dB |   |   |   | 0.0934 |   |   |
| Sheets |   |   |   |   |   |   |
| Inputs | Constants, limits, signal levels, op amp library, bias networks |   |   |   |   |   |
| Model | Every case in one column. Green columns are the modified design |   |   |   |   |   |
| Validation | Model against the October and November 2025 bench data |   |   |   |   |   |
| DC | Peak signal, dark clamp, supply current, op amp stability |   |   |   |   |   |
| Proposals | Each suggestion run through the same model |   |   |   |   |   |
| TP\_readings | Expected readings and pass limits for the bench |   |   |   |   |   |
| RIN / Diodes / Fleet | Laser noise fit, photodiode data and fits, design temperature and clamp faults |   |   |   |   |   |
| Response / Step / FleetLog | Working sheets |   |   |   |   |   |
| Assumptions |   |   |   |   |   |   |
| Op amps are single-pole with typical values, as DSR-0812 asks. Corner cases are in Model columns 1F, 1G, 2F, 2G. |   |   |   |   |   |   |
| Photodiode capacitance is the 25 °C value at every temperature. Dark current above 45 °C is extrapolated. The fleet log supports this to 54 °C. |   |   |   |   |   |   |
| The board is taken at the same temperature as the head, because it moves beside it. |   |   |   |   |   |   |
| The cable is treated as a lumped capacitance. |   |   |   |   |   |   |
| APL-02 gives no tolerance for GBW or en. The −25% and +10% in the corner cases are judgement. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue on yellow = change it. Everything else in the workbook follows. The design itself (parts fitted) is set on sheet Model, in the two green columns. |   |   |   |   |   |   |   |   |   |   |   |
| Constant | Unit | Value |   |   |   |   |   |   |   |   |   |
| Boltzmann constant | J/K | 0 |   |   |   |   |   |   |   |   |   |
| Electron charge | C | 0 |   |   |   |   |   |   |   |   |   |
| Design temperature, detectors and board (sheet Fleet) | °C | 58.1 |   |   |   |   |   |   |   |   |   |
| Bench temperature | °C | 25 |   |   |   |   |   |   |   |   |   |
| Cable capacitance, RG-178/U (W3-2206 note 1) | pF/m | 96 |   |   |   |   |   |   |   |   |   |
| Stray, pin 2 to ground, J1 open (EL-57 p.42) | pF | 14 |   |   |   |   |   |   |   |   |   |
| Stray, pin 2 to pin 6 (EL-57 p.42) | pF | 0.15 |   |   |   |   |   |   |   |   |   |
| ADC + filter noise, ch 1 as fitted (EL-57 p.41) | µV rms | 110 |   |   |   |   |   |   |   |   |   |
| ADC + filter noise, ch 2 as fitted (EL-57 p.41) | µV rms | 109 |   |   |   |   |   |   |   |   |   |
| ADC + filter noise, changed filter (EL-57 p.41) | µV rms | 111 |   |   |   |   |   |   |   |   |   |
| Filter resistors RN1, RN2 | Ω | 1000 |   |   |   |   |   |   |   |   |   |
| Filter op amp U3, U4 gain-bandwidth | MHz | 230 |   |   |   |   |   |   |   |   |   |
| Dark clamp limit (DSR-0812 s.5) | V | 0.6 |   |   |   |   |   |   |   |   |   |
| ADC span | V | 4.096 |   |   |   |   |   |   |   |   |   |
| Glint peak, multiple of W average (DSR-0812 s.2) | × | 1.5 |   |   |   |   |   |   |   |   |   |
| Required SNR margin (DSR-0812 s.3) | dB | 1 |   |   |   |   |   |   |   |   |   |
| Resistor tolerance | fraction | 0.01 |   |   |   |   |   |   |   |   |   |
| Attenuation check frequency | MHz | 8 |   |   |   |   |   |   |   |   |   |
| Signal currents (DSR-0812 s.2) |   |   |   |   |   |   |   |   |   |   |   |
|   | Ref laser, mW | K, µA | N, µA | W, µA | Present laser, mW | New laser, mW |   |   |   |   |   |
| Channel 1 | 30 | 2.6 | 21.5 | 87 | 30 | 45 |   |   |   |   |   |
| Channel 2 | 12 | 0.96 | 4.9 | 19.2 | 12 | 15 |   |   |   |   |   |
| Limits (DSR-0812 s.3) |   |   |   |   |   |   |   |   |   |   |   |
|   | Bandwidth, MHz ≥ | Overshoot, % ≤ | Attenuation, dB ≥ | SNR K, dB ≥ | SNR N, dB ≥ | SNR W, dB ≥ | Smallest step K, % | Smallest step N, % | Smallest step W, % |   |   |
| Channel 1 | 2 | 8 | 24 | 50 | 64 | 72 | 1.6 | 0.35 | 0.4 |   |   |
| Channel 2 | 1.4 | 8 | 24 | 44.5 | 57 | 66 | 3 | 0.75 | 0.35 |   |   |
| Modified bias networks |   |   |   |   |   |   |   |   |   |   |   |
| +5VA | V | 5 |   |   |   |   |   |   |   |   |   |
| R10 (unchanged) | Ω | 3010 |   |   |   |   |   |   |   |   |   |
| R11 (new) | Ω | 332 |   |   |   |   |   |   |   |   |   |
| R15 (newly fitted, +5VA to J1-6) | Ω | 1000 |   |   |   |   |   |   |   |   |   |
| R12 (new) | Ω | 10 |   |   |   |   |   |   |   |   |   |
| D2 bias = divider, at TP5 (to J1-5) | V | 0.4967 |   |   |   |   |   |   |   |   |   |
| D1 bias = +5VA through R15, dark (to J1-6) | V | 5 |   |   |   |   |   |   |   |   |   |
| TP5 if LK1 is left in by mistake (D2 limit is 2.5 V) | V | 1.5254 |   |   |   |   |   |   |   |   |   |
| Rev D VB, measured at TP5 (EL-57 p.41) | V | 1.996 |   |   |   |   |   |   |   |   |   |
| Op amp library (APL-02 extract, 2026-01-12). Ib is the current INTO the input pin. Only SOIC-8, active, ±5 V parts can be fitted. |   |   |   |   |   |   |   |   |   |   |   |
| RBS P/N | GBW, MHz | en, nV/√Hz | in, pA/√Hz | Cin, pF | Min stable noise gain | Ib typ, µA | Ib max, µA | Swing min, V | Iq typ, mA | Fits the board? | If not, why |
| U-1104 | 230 | 7 | 0.0015 | 3.5 | 1 | 0 | 0.0009 | 3.3 | 13 | yes | Fitted now |
| U-1187 | 1600 | 4.8 | 0.0015 | 5.2 | 7 | 0 | 0.0009 | 3.3 | 14 | yes |   |
| U-1192 | 3900 | 0.85 | 2.5 | 3.7 | 12 | 19 | 36 | 3.3 | 18.1 | yes |   |
| U-1098 | 65 | 9.5 | 0.0006 | 6.5 | 1 | 0 | 0.0006 | 3.7 | 6.4 | yes | Noisier and slower than U-1104 |
| U-1133 | 22 | 3.2 | 0.0008 | 14 | 1 | 0 | 0.0005 | 3.6 | 7 | yes | Too slow |
| U-1150 | 20 | 0.9 | 1.4 | 18 | 1 | 0.09 | 0.25 | 3.4 | 7.6 | yes | Too slow |
| U-1121 | 1750 | 1.1 | 2.8 | 3.9 | 10 | 15 | 32 | 3.3 | 16 | no | Obsolete, no stock |
| U-1201 | 4000 | 4 | 0.005 | 0.6 | 10 | 0 | 0 | 0 | 16.5 | no | 5.25 V supply maximum |
| U-1205 | 4000 | 1 | 2.7 | 2 | 10 | 12 | 25 | 0 | 19 | no | DFN-8, 5.25 V supply maximum |
| U-1210 | 2700 | 2.2 | 0.003 | 2.4 | 7 | 0 | 0.0003 | 3.6 | 27.7 | no | DFN-8, would need an adapter |
| U-1166 | CFA |   |   |   |   |   |   |   |   | no | Current feedback, 18 pA/√Hz at the inverting pin |

**Sheet: Model**

| Channel model: one column per case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inputs on yellow. GREEN columns are the modified design. Change a part there and the bench, corner, DC, TP and Summary results follow. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   | 1A | 1B | 1C | 1D | 1E | 1F | 1G | 1H | 1I | 1J | 1K | 1L | 1M | 2A |
| Description |   | Rev D, 25 °C, 30 mW. Checked against EL-57 | Trial A: Rev D with U-1187 in U1, 25 °C, 30 mW | PRESENT at the Series 8 condition: Rev D, hot, 45 mW | MODIFIED, design temperature, 45 mW | Modified, bench 25 °C | Modified, slow corner (C1 +4%, filter C +5%, GBW −25%) | Modified, noisy corner (C1 −4%, filter C −5%, en +10%) | Modified, but U-1187 in U1 | Modified, but D1 bias 10 V | Modified, but old 1.40 m harness | Rev D with R1 = 47 kΩ, hot, 45 mW | Rev D with detectors cooled to −10 °C, hot board, 45 mW | Rev D with U-1187 and 10 V bias, hot, 45 mW | Rev D, 25 °C, 12 mW. Checked against EL-57 |
| Channel |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 |
| TIA op amp |   | U-1104 | U-1187 | U-1104 | U-1192 | U-1192 | U-1192 | U-1192 | U-1187 | U-1192 | U-1192 | U-1104 | U-1104 | U-1187 | U-1104 |
| Feedback resistor | Ω | 22000 | 22000 | 22000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 15000 | 47000 | 22000 | 22000 | 100000 |
| Feedback capacitor | pF | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 4.7 | 1 |
| Filter C to ground (C3 / C5) | pF | 270 | 270 | 270 | 150 | 150 | 150 | 150 | 150 | 150 | 150 | 270 | 270 | 270 | 270 |
| Filter feedback C (C4 / C6) | pF | 56 | 56 | 56 | 22 | 22 | 22 | 22 | 22 | 22 | 22 | 56 | 56 | 56 | 56 |
| Diode bias | V | 1.996 | 1.996 | 1.996 | 5 | 5 | 5 | 5 | 5 | 10 | 5 | 1.996 | 1.996 | 10 | 1.996 |
| Harness length | m | 1.4 | 1.4 | 1.4 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 0.45 | 1.4 | 1.4 | 1.4 | 1.4 | 1.4 |
| Board temperature | °C | 25 | 25 | 58.1 | 58.1 | 25 | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 | 25 |
| Detector temperature | °C | 25 | 25 | 58.1 | 58.1 | 25 | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 | -10 | 58.1 | 25 |
| Laser power | mW | 30 | 30 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 45 | 12 |
| ADC + filter noise | µV rms | 110 | 110 | 110 | 111 | 111 | 111 | 111 | 111 | 111 | 111 | 110 | 110 | 110 | 109 |
| Tolerance factor: feedback C | × | 1 | 1 | 1 | 1 | 1 | 1.04 | 0.96 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tolerance factor: filter C | × | 1 | 1 | 1 | 1 | 1 | 1.05 | 0.95 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tolerance factor: GBW | × | 1 | 1 | 1 | 1 | 1 | 0.75 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tolerance factor: en | × | 1 | 1 | 1 | 1 | 1 | 1 | 1.1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Looked up or derived |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| GBW | MHz | 230 | 1600 | 230 | 3900 | 3900 | 2925 | 3900 | 1600 | 3900 | 3900 | 230 | 230 | 1600 | 230 |
| en | nV/√Hz | 7 | 4.8 | 7 | 0.85 | 0.85 | 0.85 | 0.935 | 4.8 | 0.85 | 0.85 | 7 | 7 | 4.8 | 7 |
| in | pA/√Hz | 0.0015 | 0.0015 | 0.0015 | 2.5 | 2.5 | 2.5 | 2.5 | 0.0015 | 2.5 | 2.5 | 0.0015 | 0.0015 | 0.0015 | 0.0015 |
| Op amp input C | pF | 3.5 | 5.2 | 3.5 | 3.7 | 3.7 | 3.7 | 3.7 | 5.2 | 3.7 | 3.7 | 3.5 | 3.5 | 5.2 | 3.5 |
| Photodiode C at bias, lot average | pF | 480.804 | 480.804 | 480.804 | 322 | 322 | 322 | 322 | 322 | 252.625 | 322 | 480.804 | 480.804 | 252.625 | 46.3946 |
| Dark current, lot average | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total C at pin 2 to ground | pF | 632.704 | 634.404 | 632.704 | 382.9 | 382.9 | 382.9 | 382.9 | 384.4 | 313.525 | 474.1 | 632.704 | 632.704 | 406.225 | 198.295 |
| Total feedback C | pF | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 | 5.038 | 4.662 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 | 4.85 | 1.15 |
| Laser intensity noise (sheet RIN) | 1/Hz | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Signal K | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Signal N | A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Signal W | A | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0 |
| Response (sheets Response and Step) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bandwidth, −3 dB | MHz | 1.3708 | 1.0909 | 1.3708 | 2.2748 | 2.2748 | 2.1903 | 2.3846 | 2.3526 | 2.2654 | 2.2872 | 0.8789 | 1.3708 | 1.0726 | 1.3515 |
| Step overshoot | % | 11.9228 | 3.3132 | 11.9228 | 3.227 | 3.227 | 3.4825 | 3.1848 | 4.0763 | 3.1326 | 3.3528 | 3.9168 | 11.9228 | 3.0775 | 16.1409 |
| Attenuation at 8 MHz | dB | 59.3939 | 47.212 | 59.3939 | 29.7147 | 29.7147 | 30.865 | 28.4727 | 29.7402 | 29.7458 | 29.6848 | 66.1707 | 59.3939 | 46.5756 | 62.4638 |
| Noise bandwidth of the signal path | Hz | 1,480,231.83 | 1,156,609.26 | 1,480,231.83 | 2,340,965.02 | 2,340,965.02 | 2,255,493.58 | 2,453,087.50 | 2,423,764.13 | 2,330,677.05 | 2,354,532.95 | 913844 | 1,480,231.83 | 1,137,649.64 | 1,527,662.57 |
| ∫\|noise gain × filter\|² df | Hz | 9,508,827,498.88 | 7,246,786,388.14 | 9,508,827,498.88 | 9,812,938,536.01 | 9,812,938,536.01 | 8,685,787,092.26 | 11,311,352,548.57 | 10,482,317,346.81 | 6,562,765,414.99 | 15,127,512,446.01 | 14,499,762,373.97 | 9,508,827,498.88 | 2,899,496,379.27 | 17,890,145,824.74 |
| Noise gain at high frequency |   | 131.454 | 131.805 | 131.454 | 79.9485 | 79.9485 | 77.0024 | 83.1321 | 80.2577 | 65.6443 | 98.7526 | 131.454 | 131.454 | 84.7577 | 173.43 |
| Minimum noise gain the op amp needs |   | 1 | 7 | 1 | 12 | 12 | 12 | 12 | 7 | 12 | 12 | 1 | 1 | 7 | 1 |
| Noise at the ADC input, µV rms |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Feedback resistor thermal | µV | 23.1561 | 20.4689 | 24.4076 | 25.345 | 24.0454 | 24.878 | 25.9449 | 25.7893 | 25.2893 | 25.4184 | 28.0307 | 24.4076 | 21.3976 | 50.1537 |
| Dark current shot | µV | 0.7101 | 0.6277 | 2.2364 | 2.78 | 0.8783 | 2.7288 | 2.8458 | 2.8287 | 6.359 | 2.788 | 3.754 | 0.2111 | 6.516 | 86.8698 |
| Op amp current noise | µV | 0.0401 | 0.0355 | 0.0401 | 57.3758 | 57.3758 | 56.3186 | 58.7338 | 0.035 | 57.2496 | 57.5418 | 0.0674 | 0.0401 | 0.0352 | 0.1854 |
| Op amp voltage noise × noise gain | µV | 682.592 | 408.615 | 682.592 | 84.2012 | 84.2012 | 79.2179 | 99.4418 | 491.439 | 68.8593 | 104.545 | 842.905 | 682.592 | 258.466 | 936.278 |
| ADC + filter | µV | 110 | 110 | 110 | 111 | 111 | 111 | 111 | 111 | 111 | 111 | 110 | 110 | 110 | 109 |
| Total, dark | µV | 691.787 | 423.657 | 691.833 | 152.817 | 152.584 | 149.648 | 162.298 | 504.487 | 144.983 | 164.971 | 850.522 | 691.83 | 281.788 | 947.924 |
| Signal shot noise, K | µV | 24.4312 | 21.596 | 29.922 | 25.6561 | 25.6561 | 25.1834 | 26.2634 | 26.1059 | 25.5997 | 25.7304 | 50.2269 | 29.922 | 26.2319 | 68.5519 |
| Signal shot noise, N | µV | 70.255 | 62.102 | 86.0444 | 73.7775 | 73.7775 | 72.4181 | 75.5236 | 75.0709 | 73.6152 | 73.991 | 144.434 | 86.0444 | 75.4331 | 154.875 |
| Signal shot noise, W | µV | 141.325 | 124.924 | 173.086 | 148.41 | 148.41 | 145.676 | 151.923 | 151.012 | 148.084 | 148.84 | 290.542 | 173.086 | 151.741 | 306.574 |
| Laser intensity noise, K | µV | 12.4906 | 11.0411 | 18.7359 | 16.0648 | 16.0648 | 15.7688 | 16.4451 | 16.3465 | 16.0295 | 16.1113 | 31.4501 | 18.7359 | 16.4254 | 19.4958 |
| Laser intensity noise, N | µV | 103.288 | 91.3015 | 154.932 | 132.844 | 132.844 | 130.396 | 135.988 | 135.173 | 132.552 | 133.228 | 260.068 | 154.932 | 135.825 | 99.5099 |
| Laser intensity noise, W | µV | 417.955 | 369.452 | 626.933 | 537.554 | 537.554 | 527.65 | 550.277 | 546.979 | 536.372 | 539.11 | 1052.37 | 626.933 | 549.618 | 389.916 |
| Total, on K | µV | 692.331 | 424.351 | 692.734 | 155.786 | 155.557 | 152.57 | 165.229 | 505.426 | 148.096 | 167.741 | 852.584 | 692.73 | 283.483 | 950.6 |
| Total, on N | µV | 702.975 | 437.81 | 714.171 | 215.508 | 215.343 | 211.287 | 224.805 | 527.649 | 209.784 | 224.589 | 901.046 | 714.168 | 321.781 | 965.634 |
| Total, on W | µV | 820.505 | 575.835 | 949.546 | 578.224 | 578.163 | 567.477 | 593.486 | 759.274 | 575.016 | 583.102 | 1383.94 | 949.543 | 636.011 | 1069.85 |
| Signal to noise |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SNR, K class | dB | 38.3416 | 42.5934 | 41.8584 | 51.4926 | 51.5053 | 51.6738 | 50.9814 | 41.27 | 51.9323 | 50.8503 | 46.6485 | 41.8585 | 49.6192 | 40.0855 |
| SNR, N class | dB | 56.5584 | 60.6715 | 59.943 | 67.0232 | 67.0298 | 67.195 | 66.6563 | 59.2455 | 67.257 | 66.6647 | 64.5176 | 59.943 | 66.8678 | 54.1077 |

… (8 more rows and more columns in the original file)

**Sheet: Validation**

| Does the model match what was measured? (before predicting anything) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Quantity | Source | Unit | Measured | Model | Model − measured | Model ÷ measured | Comment |   |   |   |   |   |
| Ch 1 bandwidth | EL-57 p.41 | MHz | 1.38 | 1.3708 | -0.0092 | 0.9933 |   |   |   |   |   |   |
| Ch 1 overshoot | EL-57 p.41 | % | 12 | 11.9228 | -0.0772 | 0.9936 |   |   |   |   |   |   |
| Ch 2 bandwidth | EL-57 p.41 | MHz | 1.36 | 1.3515 | -0.0085 | 0.9937 |   |   |   |   |   |   |
| Ch 2 overshoot | EL-57 p.41 | % | 16 | 16.1409 | 0.1409 | 1.0088 |   |   |   |   |   |   |
| Ch 1 noise, shutter closed | noise\_vs\_signal | µV rms | 692.27 | 691.787 | -0.483 | 0.9993 |   |   |   |   |   |   |
| Ch 2 noise, shutter closed | noise\_vs\_signal | µV rms | 947.067 | 947.924 | 0.8566 | 1.0009 |   |   |   |   |   |   |
| Ch 1 K-ref SNR | noise\_vs\_signal | dB | 38.3027 | 38.3416 | 0.039 | 1.001 |   |   |   |   |   |   |
| Ch 1 N-ref SNR | noise\_vs\_signal | dB | 56.556 | 56.5584 | 0.0025 | 1 |   |   |   |   |   |   |
| Ch 1 W-ref SNR | noise\_vs\_signal | dB | 67.3252 | 67.3572 | 0.032 | 1.0005 | Laser noise was fitted to this data set, so W is a consistency check, not a test |   |   |   |   |   |
| Ch 2 K-ref SNR | noise\_vs\_signal | dB | 40.0854 | 40.0855 | 0.0001 | 1 |   |   |   |   |   |   |
| Ch 2 N-ref SNR | noise\_vs\_signal | dB | 54.092 | 54.1077 | 0.0157 | 1.0003 |   |   |   |   |   |   |
| Ch 2 W-ref SNR | noise\_vs\_signal | dB | 65.099 | 65.0796 | -0.0194 | 0.9997 | As ch 1 |   |   |   |   |   |
| Trial A: K-ref SNR, U-1187 in U1 | EL-57 p.44 | dB | 42.5 | 42.5934 | 0.0934 | 1.0022 | Independent test: nothing was fitted to it |   |   |   |   |   |
| Trial A: bandwidth | EL-57 p.44 | MHz | 1.1 | 1.0909 | -0.0091 | 0.9917 | Independent test |   |   |   |   |   |
| Ch 2 dark level at TP2 | EL-57 p.41 | V | -0.153 | -0.1542 | -0.0012 | 1.0076 | Lot average diode |   |   |   |   |   |
| Trial B: TP2 dark, U-1192 in U2 | EL-57 p.45 | V | 1.75 | 1.7458 | -0.0042 | 0.9976 | Ib flows into the pin, so it drives TP2 positive |   |   |   |   |   |
| Harness length check: what the Rev D model gives with the two lengths on file |   |   |   |   |   |   |   |   |   |   |   |   |
| The schematic prints 0.60 m. Drawing W3-2206 Rev C is 1.40 m since ECN 23-118. The noise data only fits 1.40 m. The slope of the harness trace gives total capacitance: |   |   |   |   |   |   |   |   |   |   |   |   |
| Ch 1 capacitance at pin 2 implied by the 200–600 kHz spectrum, pF |   |   |   | 639.522 | approximate: op amp noise treated as growing with f and C only |   |   |   |   |   |   |   |
| Model with 1.40 m, pF |   |   |   | 632.704 |   |   |   |   |   |   |   |   |
| Model with 0.60 m, pF |   |   |   | 555.904 |   |   |   |   |   |   |   |   |
| R12 check: the drawings put R12 (1.00 kΩ) between C10 and the diode cathodes with no capacitor at the head |   |   |   |   |   |   |   |   |   |   |   |   |
| Bandwidth ch 1 would have if R12 really sat in series with D1, MHz (1 / 2π·R12·Cd) |   |   |   | 0.331 |   |   |   |   |   |   |   |   |
| Measured: 1.38 MHz. So the cathodes are bypassed by something that is on neither drawing. The modified board no longer depends on it: see the modification plan, section 1. |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | Average ratio | 0.9973 | 1.0007 | 1 | 0.9994 |
| Noise density at TP1 and TP2, nV/√Hz. Analyzer noise of 2.5 nV/√Hz is added to the model. |   |   |   |   |   |   |   |   |   |   |   |   |
| Frequency, Hz | TP1 harness, measured | TP1 harness, model | TP1 open, measured | TP1 open, model | TP2 harness, measured | TP2 harness, model | TP2 open, measured | TP2 open, model | TP1 h ratio | TP1 o ratio | TP2 h ratio | TP2 o ratio |
| 10000 | 20.9 | 21.352 | 19.4 | 20.4334 | 81.2 | 81.9693 | 40.1 | 41.2606 | 0.9788 | 0.9494 | 0.9906 | 0.9719 |
| 10353 | 20.5 | 21.4159 | 20.4 | 20.4335 | 81.1 | 82.0032 | 40.4 | 41.2611 | 0.9572 | 0.9984 | 0.989 | 0.9791 |
| 10719 | 22.2 | 21.4844 | 21.2 | 20.4335 | 78.2 | 82.0395 | 42.8 | 41.2617 | 1.0333 | 1.0375 | 0.9532 | 1.0373 |
| 11097 | 21.9 | 21.5573 | 20.3 | 20.4336 | 84.6 | 82.0784 | 42.6 | 41.2623 | 1.0159 | 0.9935 | 1.0307 | 1.0324 |
| 11489 | 20.5 | 21.6354 | 20.4 | 20.4336 | 81.1 | 82.1201 | 39.8 | 41.2629 | 0.9475 | 0.9984 | 0.9876 | 0.9645 |
| 11895 | 21.2 | 21.7187 | 20 | 20.4337 | 82.3 | 82.1648 | 41.2 | 41.2636 | 0.9761 | 0.9788 | 1.0016 | 0.9985 |
| 12315 | 22.6 | 21.8077 | 20.9 | 20.4338 | 77.2 | 82.2126 | 40 | 41.2643 | 1.0363 | 1.0228 | 0.939 | 0.9694 |
| 12750 | 21.3 | 21.9026 | 19.9 | 20.4338 | 82.7 | 82.2639 | 40.8 | 41.2651 | 0.9725 | 0.9739 | 1.0053 | 0.9887 |
| 13200 | 22.5 | 22.0039 | 20.9 | 20.4339 | 80.8 | 82.3188 | 42.9 | 41.266 | 1.0225 | 1.0228 | 0.9816 | 1.0396 |
| 13667 | 22.6 | 22.1122 | 20.7 | 20.434 | 79.9 | 82.3777 | 40.3 | 41.2669 | 1.0221 | 1.013 | 0.9699 | 0.9766 |
| 14149 | 22.4 | 22.2273 | 20.1 | 20.4341 | 83.3 | 82.4406 | 41.2 | 41.2679 | 1.0078 | 0.9836 | 1.0104 | 0.9984 |
| 14649 | 22.4 | 22.3503 | 20.9 | 20.4342 | 85.8 | 82.5081 | 42 | 41.2689 | 1.0022 | 1.0228 | 1.0399 | 1.0177 |
| 15166 | 23.3 | 22.4812 | 21.2 | 20.4343 | 82.6 | 82.5803 | 40.7 | 41.27 | 1.0364 | 1.0375 | 1.0002 | 0.9862 |
| 15702 | 22.6 | 22.6209 | 20.4 | 20.4344 | 83.4 | 82.6577 | 41.3 | 41.2712 | 0.9991 | 0.9983 | 1.009 | 1.0007 |
| 16256 | 22.1 | 22.7694 | 20.8 | 20.4346 | 81.1 | 82.7405 | 41.3 | 41.2725 | 0.9706 | 1.0179 | 0.9802 | 1.0007 |
| 16831 | 24.2 | 22.9279 | 20.7 | 20.4347 | 81.3 | 82.8294 | 42.7 | 41.2739 | 1.0555 | 1.013 | 0.9815 | 1.0346 |
| 17425 | 23.1 | 23.0963 | 20.5 | 20.4349 | 85.9 | 82.9244 | 41.9 | 41.2754 | 1.0002 | 1.0032 | 1.0359 | 1.0151 |
| 18040 | 22.5 | 23.2754 | 20.8 | 20.435 | 84 | 83.026 | 41.1 | 41.277 | 0.9667 | 1.0179 | 1.0117 | 0.9957 |
| 18677 | 23 | 23.4659 | 19.6 | 20.4352 | 81.9 | 83.1349 | 40.9 | 41.2787 | 0.9801 | 0.9591 | 0.9851 | 0.9908 |
| 19337 | 23.1 | 23.6686 | 21 | 20.4354 | 81.5 | 83.2515 | 41.5 | 41.2805 | 0.976 | 1.0276 | 0.979 | 1.0053 |
| 20020 | 23.4 | 23.8839 | 19.7 | 20.4355 | 82.7 | 83.3763 | 42.6 | 41.2825 | 0.9797 | 0.964 | 0.9919 | 1.0319 |
| 20727 | 24.2 | 24.1124 | 20.3 | 20.4358 | 84.5 | 83.5099 | 42 | 41.2845 | 1.0036 | 0.9934 | 1.0119 | 1.0173 |
| 21459 | 23.1 | 24.355 | 21.8 | 20.436 | 82 | 83.6528 | 41.4 | 41.2868 | 0.9485 | 1.0667 | 0.9802 | 1.0027 |
| 22217 | 23.8 | 24.6125 | 19.8 | 20.4362 | 81.4 | 83.8057 | 40.6 | 41.2892 | 0.967 | 0.9689 | 0.9713 | 0.9833 |
| 23002 | 24.5 | 24.8856 | 21.3 | 20.4365 | 82.1 | 83.9694 | 41.8 | 41.2918 | 0.9845 | 1.0423 | 0.9777 | 1.0123 |
| 23814 | 25.3 | 25.1748 | 19.7 | 20.4367 | 81.3 | 84.1443 | 42.6 | 41.2945 | 1.005 | 0.964 | 0.9662 | 1.0316 |
| 24655 | 25.4 | 25.4813 | 20.6 | 20.437 | 81.4 | 84.3315 | 39.7 | 41.2975 | 0.9968 | 1.008 | 0.9652 | 0.9613 |
| 25526 | 26 | 25.8058 | 20.6 | 20.4373 | 87 | 84.5318 | 41.8 | 41.3007 | 1.0075 | 1.008 | 1.0292 | 1.0121 |
| 26427 | 25.7 | 26.149 | 19.6 | 20.4377 | 83.5 | 84.7458 | 42.8 | 41.3041 | 0.9828 | 0.959 | 0.9853 | 1.0362 |
| 27360 | 26.6 | 26.5119 | 20.6 | 20.438 | 85.3 | 84.9746 | 41.7 | 41.3077 | 1.0033 | 1.0079 | 1.0038 | 1.0095 |
| 28327 | 27.8 | 26.8959 | 21 | 20.4384 | 88.2 | 85.2195 | 41.4 | 41.3116 | 1.0336 | 1.0275 | 1.035 | 1.0021 |

… (189 more rows in the original file)

(2 charts on this sheet)

**Sheet: DC**

| DC limits at the design temperature: highest bias current, highest dark current unit, resistors at +1% |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Light and dark current drive TP1 / TP2 negative. Bias current into the pin drives them positive. |   |   |   |   |   |   |   |
| Check | Unit | Ch 1 present laser, Rev D | Ch 1 new laser, Rev D | Ch 1 MODIFIED | Ch 2 present laser, Rev D | Ch 2 new laser, Rev D | Ch 2 MODIFIED |
| Laser power | mW | 30 | 45 | 45 | 12 | 15 | 15 |
| Detector temperature | °C | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 | 58.1 |
| Diode bias | V | 1.996 | 1.996 | 5 | 1.996 | 1.996 | 0.4967 |
| Feedback resistor, nominal | Ω | 22000 | 22000 | 15000 | 100000 | 100000 | 75000 |
| Feedback resistor at +1% | Ω | 22220 | 22220 | 15150 | 101000 | 101000 | 75750 |
| Peak signal current (glint, 1.5 × W) | µA | 130.5 | 195.75 | 195.75 | 28.8 | 36 | 36 |
| Dark current, highest unit | µA | 0.0292 | 0.0292 | 0.0603 | 20.7715 | 20.7715 | 2.7877 |
| Op amp bias current, maximum | µA | 0.0009 | 0.0009 | 36 | 0.0009 | 0.0009 | 0.0009 |
| Most negative at TP1 / TP2 (peak light + dark, no bias current) | V | -2.9004 | -4.3502 | -2.9665 | -5.0067 | -5.7339 | -2.9382 |
| Op amp output swing, minimum | V | 3.3 | 3.3 | 3.3 | 3.3 | 3.3 | 3.3 |
| Peak at TP1 / TP2 within swing? |   | yes | NO | yes | NO | NO | yes |
| Peak at TP3 / TP4 after the clamp | V | 2.8997 | 4.3496 | 2.9656 | 2.9088 | 3.636 | 2.727 |
| Within U3 / U4 swing and ADC span? |   | yes | NO | yes | yes | NO | yes |
| Headroom at the tighter of the two | V | 0.3996 | -1.0502 | 0.3335 | -1.7067 | -2.4339 | 0.3618 |
| Dark offset, most positive (bias current only) | V | 0 | 0 | 0.5454 | 0.0001 | 0.0001 | 0.0001 |
| Dark offset, most negative (dark current only) | V | -0.0006 | -0.0006 | -0.0009 | -2.0979 | -2.0979 | -0.2112 |
| Clamp limit | V | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 | 0.6 |
| Clamp used, worst case | % | 0.0011 | 0.0011 | 0.909 | 3.4965 | 3.4965 | 0.3519 |
| Within the clamp? |   | yes | yes | yes | NO | NO | yes |
| Head temperature at which the worst unit reaches the clamp | °C | n/a | n/a | n/a | 40.0407 | 40.0407 | 73.1659 |
| Supply current |   |   |   |   |   |   |   |
|   | Unit | +5VA | −5VA |   |   |   |   |
| Measured on S7-0214 (EL-57 p.46) | mA | 79 | 74 |   |   |   |   |
| U1 change | mA | 5.1 | 5.1 |   |   |   |   |
| U2 change | mA | 1 | 1 |   |   |   |   |
| Bias divider change | mA | 0.4981 | 0 |   |   |   |   |
| Modified total | mA | 85.5981 | 80.1 |   |   |   |   |
| Limit, U7 / U8 (DSR-0812 s.5) | mA | 100 | 100 |   |   |   |   |
| Op amp stability (noise gain at high frequency must stay above the op amp minimum) |   |   |   |   |   |   |   |
|   | Unit | U1, harness on | U1, J1 open | U2, harness on | U2, J1 open |   |   |
| Noise gain |   | 79.9485 | 4.6495 | 81.6081 | 12.6364 |   |   |
| Minimum for the op amp |   | 12 | 12 | 7 | 7 |   |   |
| Stable? |   | yes | NO – will oscillate | yes | yes |   |   |
| Never power the modified board with J1 unplugged. With the harness off, U1 drops below its minimum noise gain. |   |   |   |   |   |   |   |

**Sheet: Proposals**

| Every proposal run through the same model, design temperature, Series 8 laser power |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case | Description | Channel | Bandwidth, MHz | Overshoot, % | SNR K, dB | SNR N, dB | SNR W, dB | Meets bandwidth? | Meets K + 1 dB? | Peak at TP1/TP2 at +1%, V (swing 3.3) | Worst dark offset at +1%, V (clamp 0.60) | Peak and clamp OK? |
| 1C | PRESENT at the Series 8 condition: Rev D, hot, 45 mW | 1 | 1.3708 | 11.9228 | 41.8584 | 59.943 | 69.6103 | NO | NO | 4.3502 | 0.0006 | NO |
| 1D | MODIFIED, design temperature, 45 mW | 1 | 2.2748 | 3.227 | 51.4926 | 67.0232 | 70.5921 | yes | yes | 2.9665 | 0.5454 | yes |
| 1F | Modified, slow corner (C1 +4%, filter C +5%, GBW −25%) | 1 | 2.1903 | 3.4825 | 51.6738 | 67.195 | 70.7551 | yes | yes | 2.9665 | 0.5454 | yes |
| 1G | Modified, noisy corner (C1 −4%, filter C −5%, en +10%) | 1 | 2.3846 | 3.1848 | 50.9814 | 66.6563 | 70.3658 | yes | NO | 2.9665 | 0.5454 | yes |
| 1H | Modified, but U-1187 in U1 | 1 | 2.3526 | 4.0763 | 41.27 | 59.2455 | 68.2261 | yes | NO | 2.9665 | 0.0009 | yes |
| 1I | Modified, but D1 bias 10 V | 1 | 2.2654 | 3.1326 | 51.9323 | 67.257 | 70.6404 | yes | yes | 2.9704 | 0.5454 | yes |
| 1J | Modified, but old 1.40 m harness | 1 | 2.2872 | 3.3528 | 50.8503 | 66.6647 | 70.5191 | yes | NO | 2.9665 | 0.5454 | yes |
| 1K | Rev D with R1 = 47 kΩ, hot, 45 mW | 1 | 0.8789 | 3.9168 | 46.6485 | 64.5176 | 72.9318 | NO | NO | 9.2936 | 0.0014 | NO |
| 1L | Rev D with detectors cooled to −10 °C, hot board, 45 mW | 1 | 1.3708 | 11.9228 | 41.8585 | 59.943 | 69.6104 | NO | NO | 4.3496 | 0 | NO |
| 1M | Rev D with U-1187 and 10 V bias, hot, 45 mW | 1 | 1.0726 | 3.0775 | 49.6192 | 66.8678 | 73.0914 | NO | NO | 4.3566 | 0.0071 | NO |
| 2C | PRESENT at the Series 8 condition: Rev D, hot, 15 mW | 2 | 1.3515 | 16.1409 | 41.706 | 55.6937 | 66.3959 | NO | NO | 5.7339 | 2.0979 | NO |
| 2D | MODIFIED, design temperature, 15 mW | 2 | 1.4926 | 4.7072 | 46.1722 | 59.8713 | 69.1875 | yes | yes | 2.9382 | 0.2112 | yes |
| 2F | Modified, slow corner (C2 +7%, filter C +5%, GBW −25%) | 2 | 1.4209 | 4.6967 | 46.7454 | 60.407 | 69.5777 | yes | yes | 2.9382 | 0.2112 | yes |
| 2G | Modified, noisy corner (C2 −7%, filter C −5%, en +10%) | 2 | 1.5876 | 5.0263 | 44.7299 | 58.5325 | 68.2866 | yes | NO | 2.9382 | 0.2112 | yes |
| 2H | Modified, but U-1104 kept in U2 | 2 | 1.6841 | 12.9267 | 42.4655 | 56.3814 | 66.6858 | yes | NO | 2.9382 | 0.2112 | yes |
| 2J | Modified, but old 1.40 m harness | 2 | 1.5234 | 5.4475 | 41.8639 | 55.8418 | 66.4869 | yes | NO | 2.9382 | 0.2112 | yes |
| 2K | Best found with U-1187 at 1.40 m (D2 at 2 V, clamp ignored) | 2 | 1.4745 | 7.3195 | 43.1444 | 57.069 | 67.4197 | yes | NO | 4.7378 | 1.7381 | NO |
| 2L | Rev D with detectors cooled to −10 °C, hot board, 15 mW | 2 | 1.3515 | 16.1409 | 42.0488 | 56.0228 | 66.6456 | NO | NO | 3.6544 | 0.0184 | NO |
| 2M | U-1187, retuned, cooled to −10 °C, 1.40 m harness | 2 | 1.5311 | 7.8519 | 42.7026 | 56.6333 | 67.0165 | yes | NO | 3.0149 | 0.0152 | yes |
| 2R | Modified, plus cooled to −10 °C with D2 at 2 V | 2 | 1.4845 | 4.5193 | 47.8595 | 61.3606 | 69.9685 | yes | yes | 2.7409 | 0.0139 | yes |
| 2P | U-1192 in U2 with R2 cut to 16.2 kΩ, 0.45 m | 2 | 1.4524 | 6.2478 | 43.7433 | 57.6326 | 67.8 | yes | NO | 0.635 | 0.589 | yes |
| 2Q | Rev D with U-1187 only, hot, 15 mW | 2 | 1.0766 | 3.1935 | 45.5574 | 59.4113 | 69.4044 | NO | yes | 5.7339 | 2.0979 | NO |
| What the last two changes did to channel 2 black (25 °C, 12 mW, K class) |   |   |   |   |   |   |   |   |   |   |   |   |
|   | R2 82.5 kΩ, harness 0.60 m (to June 2021) |   |   |   | 43.346 |   |   |   |   |   |   |   |
|   | R2 100 kΩ, harness 0.60 m (ECN 21-076) |   |   |   | 44.3127 |   |   |   |   |   |   |   |
|   | R2 100 kΩ, harness 1.40 m (ECN 23-118, today) |   |   |   | 40.0855 |   |   |   |   |   |   |   |
| Laser noise ch 1 would need for W to clear 72 + 1 dB on the modified board |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Allowed RIN, dBc/Hz |   |   |   | -137.865 |   |   |   |   |   |   |   |
|   | Measured RIN, dBc/Hz |   |   |   | -134.919 |   |   |   |   |   |   |   |
|   | Ceiling with a noiseless board and an ideal filter that stops dead at 2.0 MHz, dB |   |   |   | 71.9092 |   |   |   |   |   |   |   |

**Sheet: TP\_readings**

| What a good modified board reads: dark, 25 °C, harness and head connected, head covered, lasers off |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Point | Reading | Unit | Expected | Pass, low | Pass, high | Rev D for comparison | How the limits were set |
| TP1 | DC level | V | 0.2849 | 0.1425 | 0.54 | 0 | High: U-1192 maximum bias current. Low: half of typical (judgement) |
| TP2 | DC level | mV | -15.5951 | -35 | -5 | -153 | Lot spread −13 to −21 mV, plus room for op amp offset (not in APL-02). Far more negative: D2 is on the 5 V wire, power off |
| TP3 | DC level, clamp on | mV | 0 | -20 | 20 | 0 | Clamp nulls the offset. ±20 mV is a judgement |
| TP4 | DC level, clamp on | mV | 0 | -20 | 20 | 0 | As TP3 |
| TP1 | Noise density at 100 kHz | nV/√Hz | 40.8292 | 32.6634 | 48.995 | 65.0895 | ±20% of model. Analyzer 2.5 nV/√Hz included |
| TP1 | Noise density at 1 MHz | nV/√Hz | 46.9711 | 37.5769 | 56.3653 | 675.162 | As above |
| TP2 | Noise density at 100 kHz | nV/√Hz | 50.5301 | 40.4241 | 60.6362 | 120.071 | As above |
| TP2 | Noise density at 1 MHz | nV/√Hz | 248.586 | 198.869 | 298.303 | 1027.2 | As above |
| TP3 | Noise in the ADC record, ch 1 | µV rms | 152.584 | 128.383 | 171.202 | 691.787 | High: +1 dB, which still clears the K limit when hot. Low: −1.5 dB, bandwidth lost |
| TP4 | Noise in the ADC record, ch 2 | µV rms | 432.023 | 363.502 | 484.738 | 947.924 | As above |
| TP5 | D2 bias, harness on | V | 0.4967 | 0.4818 | 0.5116 | 1.996 | Above 0.6 V: LK1 is still fitted. Power off |
| J1-6 | D1 bias, harness on | V | 5 | 4.85 | 5.1 | 0 | Low: R15 or C15 fault. A K1/K2 swap does NOT show here, so check the harness for continuity before power |
| Expected SNR on the reference targets, 25 °C, lasers at 45 and 15 mW |   |   |   |   |   |   |   |
| Target | Ch 1, dB | Ch 2, dB | Ch 1 mean at ADC, V | Ch 2 mean at ADC, V |   |   |   |
| K | 51.5053 | 46.2913 | 0.0585 | 0.09 |   |   |   |
| N | 67.0298 | 59.9782 | 0.4838 | 0.4594 |   |   |   |
| W | 70.593 | 69.2467 | 1.9575 | 1.8 |   |   |   |
| K-class SNR left when hot if the noise reads exactly at the upper limit (K limits: see Inputs) |   |   |   |   |   |   |   |
| Ch 1, ch 2, dB | 50.5291 | 45.2131 |   |   |   |   |   |

**Sheet: RIN**

| Laser intensity noise, taken from the target data of 21 Oct 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| noise² on target − noise² on shutter − shot noise = RIN × noise bandwidth × V². Slope through the origin, all targets. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Fit, V²/V² (RIN × bandwidth) | RIN, 1/Hz | RIN, dBc/Hz |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 0 | 0 | -134.919 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 0 | 0 | -135.687 |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel | Laser mW | Target | Run | Mean, V | Noise, µV rms | Samples | Channel | Target | Mean, V | Noise, µV rms | Shot, µV | Excess, µV | Fit, µV | Model total, µV | Measured ÷ model |
| 1 | 30 | shutter | 1 | -0 | 689.9 | 65536 | 1 | shutter | -0 | 692.27 | 0 | 0 | 0.0029 | 691.787 | 1.0007 |
| 1 | 30 | shutter | 2 | -0 | 691.8 | 65536 | 1 | K-ref | 0.0571 | 694.836 | 24.4205 | 54.4334 | 12.4797 | 692.33 | 1.0036 |
| 1 | 30 | shutter | 3 | -0 | 695.1 | 65536 | 1 | grey08 | 0.1592 | 695.085 | 40.7585 | 47.3715 | 34.7641 | 693.858 | 1.0018 |
| 1 | 30 | K-ref | 1 | 0.0572 | 692.2 | 65536 | 1 | grey15 | 0.2909 | 695.437 | 55.0974 | 36.8722 | 63.5268 | 696.879 | 0.9979 |
| 1 | 30 | K-ref | 2 | 0.0572 | 696.8 | 65536 | 1 | N-ref | 0.473 | 703.104 | 70.2515 | 100.909 | 103.278 | 702.973 | 1.0002 |
| 1 | 30 | K-ref | 3 | 0.0571 | 695.5 | 65536 | 1 | grey35 | 0.689 | 716.971 | 84.792 | 166.19 | 150.454 | 713.019 | 1.0055 |
| 1 | 30 | grey08 | 1 | 0.1598 | 699.4 | 65536 | 1 | grey50 | 0.975 | 728.807 | 100.866 | 204.323 | 212.905 | 730.802 | 0.9973 |
| 1 | 30 | grey08 | 2 | 0.1587 | 697.8 | 65536 | 1 | grey75 | 1.454 | 768.013 | 123.178 | 308.922 | 317.514 | 771.075 | 0.996 |
| 1 | 30 | grey08 | 3 | 0.1591 | 688 | 65536 | 1 | W-ref | 1.9124 | 822.837 | 141.264 | 421.743 | 417.6 | 820.314 | 1.0031 |
| 1 | 30 | grey15 | 1 | 0.2907 | 696.4 | 65536 | 2 | shutter | -0 | 947.067 | 0 | 0 | 0.002 | 947.924 | 0.9991 |
| 1 | 30 | grey15 | 2 | 0.2912 | 697.7 | 65536 | 2 | K-ref | 0.0961 | 951.268 | 68.5757 | 57.1915 | 19.5094 | 950.601 | 1.0007 |
| 1 | 30 | grey15 | 3 | 0.2909 | 692.2 | 65536 | 2 | grey08 | 0.1594 | 957.45 | 88.3322 | 109.413 | 32.3698 | 952.581 | 1.0051 |
| 1 | 30 | N-ref | 1 | 0.4725 | 702.7 | 65536 | 2 | grey15 | 0.2919 | 958.502 | 119.541 | 86.5973 | 59.2835 | 957.269 | 1.0013 |
| 1 | 30 | N-ref | 2 | 0.4733 | 700.3 | 65536 | 2 | N-ref | 0.49 | 967.472 | 154.883 | 122.792 | 99.5194 | 965.636 | 1.0019 |
| 1 | 30 | N-ref | 3 | 0.473 | 706.3 | 65536 | 2 | grey35 | 0.6908 | 981.48 | 183.896 | 180.412 | 140.297 | 975.736 | 1.0059 |
| 1 | 30 | grey35 | 1 | 0.6898 | 720.2 | 65536 | 2 | grey50 | 0.9783 | 995.005 | 218.842 | 212.62 | 198.684 | 992.939 | 1.0021 |
| 1 | 30 | grey35 | 2 | 0.6888 | 716 | 65536 | 2 | grey75 | 1.4589 | 1028.5 | 267.241 | 299.107 | 296.285 | 1028.48 | 1 |
| 1 | 30 | grey35 | 3 | 0.6884 | 714.7 | 65536 | 2 | W-ref | 1.9188 | 1066.8 | 306.479 | 383.674 | 389.676 | 1069.74 | 0.9973 |
| 1 | 30 | grey50 | 1 | 0.9758 | 733.3 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | grey50 | 2 | 0.9746 | 727.1 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | grey50 | 3 | 0.9746 | 726 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | grey75 | 1 | 1.4526 | 762.4 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | grey75 | 2 | 1.4557 | 773.1 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | grey75 | 3 | 1.4538 | 768.5 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | W-ref | 1 | 1.9124 | 831.2 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | W-ref | 2 | 1.9124 | 824.8 | 65536 |   |   |   |   |   |   |   |   |   |
| 1 | 30 | W-ref | 3 | 1.9123 | 812.4 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | shutter | 1 | -0 | 948.7 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | shutter | 2 | -0 | 946.1 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | shutter | 3 | 0 | 946.4 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | K-ref | 1 | 0.0959 | 949.5 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | K-ref | 2 | 0.096 | 952.8 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | K-ref | 3 | 0.0963 | 951.5 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey08 | 1 | 0.1596 | 964.2 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey08 | 2 | 0.1592 | 950.4 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey08 | 3 | 0.1594 | 957.7 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey15 | 1 | 0.2922 | 959.5 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey15 | 2 | 0.2919 | 960.1 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey15 | 3 | 0.2917 | 955.9 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | N-ref | 1 | 0.4895 | 967.8 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | N-ref | 2 | 0.4899 | 971.4 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | N-ref | 3 | 0.4907 | 963.2 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey35 | 1 | 0.6907 | 977.8 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey35 | 2 | 0.6902 | 988.7 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey35 | 3 | 0.6916 | 977.9 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey50 | 1 | 0.9782 | 997.9 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey50 | 2 | 0.9796 | 990.4 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey50 | 3 | 0.9772 | 996.7 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey75 | 1 | 1.4614 | 1032.2 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey75 | 2 | 1.4569 | 1025.7 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | grey75 | 3 | 1.4585 | 1027.6 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | W-ref | 1 | 1.9202 | 1063.6 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | W-ref | 2 | 1.9194 | 1065.8 | 65536 |   |   |   |   |   |   |   |   |   |
| 2 | 12 | W-ref | 3 | 1.9169 | 1071 | 65536 |   |   |   |   |   |   |   |   |   |

**Sheet: Diodes**

| Photodiode data, September 2025 lot (8 of each), with averages and temperature fits |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dark current fit: ln(I) against °C through 25, 35 and 45 °C, carried on to the design temperature. The fleet log confirms the same slope up to 54 °C. |   |   |   |   |   |   |   |   |   |   |   |
| Channel 1: CV\_PD-3070, capacitance, pF, 25 °C |   |   |   |   |   |   |   |   |   |   |   |
| Bias, V | 3070-2508-011 | 3070-2508-012 | 3070-2508-014 | 3070-2508-015 | 3070-2508-017 | 3070-2508-018 | 3070-2508-021 | 3070-2508-022 | Average | ln(average) |   |
| 0 | 968 | 1036 | 1009 | 991 | 1029 | 1025 | 997 | 1019 | 1009.25 | 6.917 |   |
| 0.5 | 729 | 782 | 759 | 747 | 776 | 770 | 753 | 762 | 759.75 | 6.633 |   |
| 1 | 613 | 661 | 641 | 627 | 656 | 649 | 633 | 646 | 640.75 | 6.4626 |   |
| 2 | 462 | 495 | 481 | 471 | 490 | 484 | 474 | 485 | 480.25 | 6.1743 |   |
| 3 | 390 | 415 | 407 | 400 | 414 | 408 | 400 | 406 | 405 | 6.0039 |   |
| 5 | 311 | 330 | 322 | 315 | 328 | 326 | 319 | 325 | 322 | 5.7746 |   |
| 7 | 263 | 285 | 274 | 270 | 280 | 278 | 274 | 279 | 275.375 | 5.6181 |   |
| 8 | 251 | 271 | 262 | 256 | 267 | 265 | 259 | 267 | 262.25 | 5.5693 |   |
| 9 | 244 | 262 | 255 | 250 | 261 | 257 | 252 | 256 | 254.625 | 5.5398 |   |
| 10 | 242 | 261 | 252 | 247 | 258 | 256 | 250 | 255 | 252.625 | 5.5319 |   |
| Channel 2: CV\_PD-2110, capacitance, pF, 25 °C |   |   |   |   |   |   |   |   |   |   |   |
| Bias, V | 2110-2511-003 | 2110-2511-004 | 2110-2511-005 | 2110-2511-007 | 2110-2511-009 | 2110-2511-010 | 2110-2511-012 | 2110-2511-013 | Average | ln(average) |   |
| 0 | 105.3 | 101.7 | 106.6 | 104 | 100.6 | 106.8 | 103.3 | 104.7 | 104.125 | 4.6456 |   |
| 0.25 | 83.5 | 81.2 | 85.1 | 83.1 | 80.5 | 85.8 | 82.4 | 83.2 | 83.1 | 4.42 |   |
| 0.5 | 71.1 | 69.1 | 72.3 | 70.6 | 67.9 | 72.5 | 69.9 | 70.2 | 70.45 | 4.2549 |   |
| 0.75 | 62.8 | 61.2 | 63.5 | 62.6 | 60.3 | 64.7 | 62.2 | 62.8 | 62.5125 | 4.1354 |   |
| 1 | 57.9 | 56 | 57.9 | 56.8 | 55.4 | 59.2 | 56.4 | 57.1 | 57.0875 | 4.0446 |   |
| 1.5 | 51.1 | 49.5 | 51.7 | 50.2 | 49 | 52.2 | 50.1 | 50.6 | 50.55 | 3.923 |   |
| 2 | 46.8 | 45.4 | 47.4 | 46.2 | 45 | 48 | 45.9 | 46.2 | 46.3625 | 3.8365 |   |
| Channel 1: IV\_PD-3070, dark current, nA |   |   |   |   |   |   |   |   |   |   |   |
| Oven °C | Bias, V | 3070-2508-011 | 3070-2508-012 | 3070-2508-014 | 3070-2508-015 | 3070-2508-017 | 3070-2508-018 | 3070-2508-021 | 3070-2508-022 | Average | Highest |
| 25 | 0.5 | 0.9 | 1.2 | 1.1 | 1.4 | 1 | 1.2 | 1.3 | 0.8 | 1.1125 | 1.4 |
| 25 | 1 | 1.2 | 1.7 | 1.4 | 2 | 1.3 | 1.6 | 1.8 | 1 | 1.5 | 2 |
| 25 | 2 | 1.8 | 2.5 | 2.1 | 2.8 | 2 | 2.2 | 2.6 | 1.6 | 2.2 | 2.8 |
| 25 | 3 | 2.4 | 3.3 | 2.9 | 4 | 2.7 | 3.1 | 3.7 | 2.1 | 3.025 | 4 |
| 25 | 5 | 3.7 | 5 | 4.4 | 5.9 | 4 | 4.8 | 5.5 | 3.2 | 4.5625 | 5.9 |
| 25 | 7 | 5.6 | 7.8 | 6.7 | 9.2 | 6.2 | 7.2 | 8.4 | 4.9 | 7 | 9.2 |
| 25 | 8 | 7.5 | 10.3 | 9.1 | 12.5 | 8.6 | 10 | 11.4 | 6.7 | 9.5125 | 12.5 |
| 25 | 9 | 11.1 | 15.2 | 13.4 | 18.5 | 12.5 | 14.7 | 16.9 | 9.9 | 14.025 | 18.5 |
| 25 | 10 | 19.1 | 26.2 | 22.7 | 31 | 21.5 | 25 | 29.6 | 16.6 | 23.9625 | 31 |
| 35 | 0.5 | 1.8 | 2.4 | 2.1 | 2.9 | 2 | 2.3 | 2.6 | 1.5 | 2.2 | 2.9 |
| 35 | 1 | 2.4 | 3.3 | 2.9 | 3.8 | 2.6 | 3.2 | 3.6 | 2.1 | 2.9875 | 3.8 |
| 35 | 2 | 3.6 | 4.7 | 4.2 | 5.8 | 4 | 4.6 | 5.2 | 3.1 | 4.4 | 5.8 |
| 35 | 3 | 4.8 | 6.6 | 5.7 | 7.8 | 5.4 | 6.3 | 7.2 | 4.2 | 6 | 7.8 |
| 35 | 5 | 7.4 | 10.1 | 8.9 | 12 | 8.2 | 9.6 | 11 | 6.4 | 9.2 | 12 |
| 35 | 7 | 11.4 | 15.5 | 13.3 | 18.4 | 12.7 | 14.5 | 16.6 | 9.7 | 14.0125 | 18.4 |
| 35 | 8 | 15.4 | 20.8 | 18.2 | 25.1 | 17 | 19.8 | 23.4 | 13.5 | 19.15 | 25.1 |
| 35 | 9 | 22.2 | 30.9 | 27.2 | 36.2 | 25.1 | 29.8 | 33.3 | 19.9 | 28.075 | 36.2 |
| 35 | 10 | 39 | 53.7 | 45.8 | 63.1 | 43.4 | 50.6 | 58.1 | 33.2 | 48.3625 | 63.1 |
| 45 | 0.5 | 3.4 | 4.8 | 4.1 | 5.9 | 3.9 | 4.6 | 5.4 | 3.1 | 4.4 | 5.9 |
| 45 | 1 | 4.9 | 6.6 | 5.7 | 7.9 | 5.4 | 6.3 | 7.1 | 4.2 | 6.0125 | 7.9 |
| 45 | 2 | 7.1 | 9.7 | 8.3 | 11.5 | 7.9 | 9.1 | 10.6 | 6.2 | 8.8 | 11.5 |
| 45 | 3 | 9.6 | 13.4 | 11.3 | 15.7 | 10.8 | 12.4 | 14.4 | 8.3 | 11.9875 | 15.7 |
| 45 | 5 | 14.5 | 20 | 17.7 | 24 | 16.5 | 19 | 22.2 | 13 | 18.3625 | 24 |
| 45 | 7 | 22.5 | 30.4 | 27.1 | 36.2 | 25.3 | 29.4 | 33.5 | 19.4 | 27.975 | 36.2 |
| 45 | 8 | 30.1 | 41.9 | 36.2 | 49.8 | 33.7 | 39.7 | 44.8 | 26.6 | 37.85 | 49.8 |
| 45 | 9 | 44.7 | 61.9 | 52.2 | 73.2 | 49.1 | 59.8 | 68.1 | 39.4 | 56.05 | 73.2 |
| 45 | 10 | 75.4 | 104.5 | 91.3 | 126.3 | 88.1 | 100.6 | 117.6 | 67.9 | 96.4625 | 126.3 |
| Bias, V | Slope avg, 1/°C | ln I at 0 °C, avg | Slope highest | ln I at 0 °C, highest | Doubling, °C |   |   |   |   |   |   |
| 0.5 | 0.0687 | -1.614 | 0.0719 | -1.4586 | 10.0822 |   |   |   |   |   |   |
| 1 | 0.0694 | -1.3317 | 0.0687 | -1.039 | 9.985 |   |   |   |   |   |   |
| 2 | 0.0693 | -0.9444 | 0.0706 | -0.729 | 10 |   |   |   |   |   |   |
| 3 | 0.0688 | -0.6155 | 0.0684 | -0.3282 | 10.0678 |   |   |   |   |   |   |
| 5 | 0.0696 | -0.221 | 0.0702 | 0.0239 | 9.9559 |   |   |   |   |   |   |
| 7 | 0.0693 | 0.2146 | 0.0685 | 0.5096 | 10.0064 |   |   |   |   |   |   |
| 8 | 0.0691 | 0.5294 | 0.0691 | 0.7999 | 10.0382 |   |   |   |   |   |   |

… (29 more rows in the original file)

**Sheet: Fleet**

| Design temperature and the Channel 2 clamp faults |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Highest head temperature, Q3 2025, °C |   |   | 54.1 | Three power-up rows read exactly 85.0 °C with 0.00 V on both channels. That is the sensor default, not a temperature. Left out. |   |   |   |   |   |   |   |   |   |   |
| Allowance for the added laser power, °C (DSR-0812 s.4) |   |   | 4 |   |   |   |   |   |   |   |   |   |   |   |
| Design temperature, °C |   |   | 58.1 |   |   |   |   |   |   |   |   |   |   |   |
| Clamp limit at TP2, V (DSR-0812 s.5) |   |   | 0.6 |   |   |   |   |   |   |   |   |   |   |   |
| R2 before ECN 21-076, Ω |   |   | 82500 |   |   |   |   |   |   |   |   |   |   |   |
| R2 on Rev D, Ω |   |   | 100000 |   |   |   |   |   |   |   |   |   |   |   |
| Machine | Site | Readings used | Highest head °C | Dark level doubles every, °C | Head °C where TP2 reaches −0.60 V | Same, had R2 stayed 82.5 kΩ | Coolest reading with a fault, °C | Hottest reading with no fault, °C | Fault hours logged | 06:00 readings with fault | 14:00 readings with fault | 22:00 readings with fault | TP2 at design temperature, Rev D, V | TP2 at design temperature, MODIFIED, V |
| S7-0214 | Hazleton PA | 231 | 50.5 | 9.9797 | 45.2546 | 48.0243 | 45.2 | 45 | 106.7 | 0 | 41 | 2 | -1.4643 | -0.1488 |
| S7-0219 | Hazleton PA | 229 | 53.3 | 9.9895 | 43.6787 | 46.4511 | 43.6 | 43.8 | 274.2 | 0 | 62 | 14 | -1.632 | -0.1659 |
| S7-0188 | Modesto CA | 231 | 53.6 | 10.0064 | 44.828 | 47.6052 | 44.8 | 44.8 | 310.517 | 2 | 56 | 23 | -1.5046 | -0.1529 |
| S7-0190 | Modesto CA | 230 | 54.1 | 10.0008 | 43.1471 | 45.9226 | 43.1 | 43.2 | 522.75 | 8 | 66 | 40 | -1.6914 | -0.1719 |
| S7-0231 | Reading PA | 231 | 52.3 | 9.9938 | 47.0392 | 49.8129 | 47.1 | 46.9 | 72.2833 | 0 | 29 | 1 | -1.2922 | -0.1313 |
| S7-0240 | Toledo OH | 231 | 51.7 | 9.9756 | 46.0523 | 48.8209 | 46 | 46 | 83.3667 | 0 | 30 | 3 | -1.3858 | -0.1409 |
| All |   | 1383 | 54.1 |   |   |   |   |   | 1369.82 | 10 | 284 | 83 |   |   |
| Reading: the fault begins at the temperature where dark current × R2 passes 0.60 V. Nothing else in the log moves with it. Each 10 °C doubles the dark current, the same as the oven data in sheet Diodes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Response**

| Frequency response of every case, 240 log-spaced points. H = 1/(D1·D2): D1 is the transimpedance stage with a single-pole op amp, D2 the multiple-feedback filter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Row 4 holds time constants: 2πR·Cf, 2πR·Cin, 1/GBW, 2πR·C3, 2πR·C4, 1/GBW of the filter op amp. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Case 1A: Rev D, 25 °C, 30 mW. Checked against EL-57 |   |   |   |   |   |   |   | Case 1B: Trial A: Rev D with U-1187 in U1, 25 °C, 30 mW |   |   |   |   |   |
|   |   | 0 | 0.0001 | 0 | 0 | 0 | 0 |   |   | 0 | 0.0001 | 0 | 0 | 0 | 0 |
| f, Hz | df weight | Re D1 | Im D1 | Re D2 | Im D2 | \|H\|² | \|noise gain·F\|² | Re H | (a+b) | Re D1 | Im D1 | Re D2 | Im D2 | \|H\|² | \|noise gain·F\|² |
| 1000 | 26.199 | 1 | 0.0007 | 1 | 0.0011 | 1 | 1.0078 | 1 | 0.0881 | 1 | 0.0007 | 1 | 0.0011 | 1 | 1.0078 |
| 1052.4 | 53.7708 | 1 | 0.0007 | 1 | 0.0011 | 1 | 1.0086 | 1 | 0.0927 | 1 | 0.0007 | 1 | 0.0011 | 1 | 1.0086 |
| 1107.54 | 56.5883 | 1 | 0.0007 | 1 | 0.0012 | 1 | 1.0095 | 1 | 0.0976 | 1 | 0.0007 | 1 | 0.0012 | 1 | 1.0096 |
| 1165.57 | 59.5535 | 1 | 0.0008 | 1 | 0.0012 | 1 | 1.0106 | 1 | 0.1027 | 1 | 0.0008 | 1 | 0.0012 | 1 | 1.0106 |
| 1226.65 | 62.6739 | 1 | 0.0008 | 1 | 0.0013 | 1 | 1.0117 | 1 | 0.1081 | 1 | 0.0008 | 1 | 0.0013 | 1 | 1.0117 |
| 1290.92 | 65.9579 | 1 | 0.0009 | 1 | 0.0014 | 1 | 1.0129 | 1 | 0.1138 | 1 | 0.0009 | 1 | 0.0014 | 1 | 1.013 |
| 1358.56 | 69.414 | 1 | 0.0009 | 1 | 0.0014 | 1 | 1.0143 | 1 | 0.1197 | 1 | 0.0009 | 1 | 0.0014 | 1 | 1.0144 |
| 1429.75 | 73.0512 | 1 | 0.001 | 1 | 0.0015 | 1 | 1.0159 | 1 | 0.126 | 1 | 0.001 | 1 | 0.0015 | 1 | 1.016 |
| 1504.67 | 76.8789 | 1 | 0.001 | 1 | 0.0016 | 1 | 1.0176 | 1 | 0.1326 | 1 | 0.001 | 1 | 0.0016 | 1 | 1.0177 |
| 1583.51 | 80.9072 | 1 | 0.0011 | 1 | 0.0017 | 1 | 1.0195 | 1 | 0.1396 | 1 | 0.0011 | 1 | 0.0017 | 1 | 1.0196 |
| 1666.48 | 85.1466 | 1 | 0.0011 | 1 | 0.0018 | 1 | 1.0216 | 1 | 0.1469 | 1 | 0.0011 | 1 | 0.0018 | 1 | 1.0217 |
| 1753.8 | 89.6081 | 1 | 0.0012 | 1 | 0.0019 | 1 | 1.0239 | 1 | 0.1546 | 1 | 0.0012 | 1 | 0.0019 | 1 | 1.024 |
| 1845.7 | 94.3034 | 1 | 0.0012 | 1 | 0.002 | 1 | 1.0265 | 1 | 0.1627 | 1 | 0.0012 | 1 | 0.002 | 1 | 1.0266 |
| 1942.41 | 99.2447 | 1 | 0.0013 | 1 | 0.0021 | 1 | 1.0293 | 1 | 0.1712 | 1 | 0.0013 | 1 | 0.0021 | 1 | 1.0295 |
| 2044.19 | 104.445 | 1 | 0.0014 | 1 | 0.0022 | 1 | 1.0325 | 1 | 0.1802 | 1 | 0.0014 | 1 | 0.0022 | 1 | 1.0326 |
| 2151.3 | 109.918 | 1 | 0.0015 | 1 | 0.0023 | 1 | 1.0359 | 1 | 0.1896 | 1 | 0.0014 | 1 | 0.0023 | 1 | 1.0361 |
| 2264.02 | 115.677 | 1 | 0.0015 | 1 | 0.0024 | 1 | 1.0398 | 1 | 0.1995 | 1 | 0.0015 | 1 | 0.0024 | 1 | 1.04 |
| 2382.65 | 121.738 | 1 | 0.0016 | 1 | 0.0025 | 1 | 1.0441 | 1 | 0.21 | 1 | 0.0016 | 1 | 0.0025 | 1 | 1.0443 |
| 2507.5 | 128.117 | 1 | 0.0017 | 1 | 0.0027 | 1 | 1.0488 | 1 | 0.221 | 1 | 0.0017 | 1 | 0.0027 | 1 | 1.0491 |
| 2638.89 | 134.83 | 1 | 0.0018 | 1 | 0.0028 | 1 | 1.0541 | 1 | 0.2326 | 1 | 0.0018 | 1 | 0.0028 | 1 | 1.0544 |
| 2777.16 | 141.895 | 1 | 0.0019 | 1 | 0.003 | 1 | 1.0599 | 1 | 0.2447 | 1 | 0.0019 | 1 | 0.003 | 1 | 1.0602 |
| 2922.68 | 149.33 | 1 | 0.002 | 1 | 0.0031 | 1 | 1.0663 | 1 | 0.2576 | 1 | 0.002 | 1 | 0.0031 | 1 | 1.0667 |
| 3075.82 | 157.155 | 1 | 0.0021 | 1 | 0.0033 | 1 | 1.0735 | 1 | 0.2711 | 1 | 0.0021 | 1 | 0.0033 | 1 | 1.0739 |
| 3236.99 | 165.389 | 1 | 0.0022 | 1 | 0.0034 | 1 | 1.0814 | 1 | 0.2853 | 1 | 0.0022 | 1 | 0.0034 | 1 | 1.0818 |
| 3406.6 | 174.055 | 1 | 0.0023 | 1 | 0.0036 | 1 | 1.0901 | 1 | 0.3002 | 1 | 0.0023 | 1 | 0.0036 | 1 | 1.0906 |
| 3585.1 | 183.176 | 1 | 0.0024 | 1 | 0.0038 | 1 | 1.0998 | 1 | 0.316 | 1 | 0.0024 | 1 | 0.0038 | 1 | 1.1004 |
| 3772.95 | 192.774 | 1 | 0.0025 | 1 | 0.004 | 1 | 1.1106 | 1 | 0.3325 | 1 | 0.0025 | 1 | 0.004 | 1 | 1.1111 |
| 3970.65 | 202.875 | 1 | 0.0027 | 1 | 0.0042 | 1 | 1.1225 | 1 | 0.3499 | 1 | 0.0027 | 1 | 0.0042 | 1 | 1.1231 |
| 4178.7 | 213.505 | 1 | 0.0028 | 1 | 0.0044 | 1 | 1.1356 | 1 | 0.3683 | 1 | 0.0028 | 1 | 0.0044 | 1 | 1.1363 |
| 4397.66 | 224.692 | 1 | 0.003 | 1 | 0.0047 | 1 | 1.1502 | 1 | 0.3876 | 1 | 0.003 | 1 | 0.0047 | 1 | 1.151 |
| 4628.08 | 236.466 | 1 | 0.0031 | 1 | 0.0049 | 1 | 1.1664 | 1 | 0.4079 | 1 | 0.0031 | 1 | 0.0049 | 1 | 1.1672 |
| 4870.59 | 248.856 | 1 | 0.0033 | 1 | 0.0052 | 1 | 1.1843 | 1 | 0.4292 | 1 | 0.0033 | 1 | 0.0052 | 1 | 1.1852 |
| 5125.8 | 261.896 | 1 | 0.0035 | 1 | 0.0055 | 1 | 1.2041 | 1 | 0.4517 | 1 | 0.0034 | 1 | 0.0055 | 1 | 1.2051 |
| 5394.38 | 275.618 | 1 | 0.0036 | 1 | 0.0057 | 1 | 1.226 | 1 | 0.4754 | 1 | 0.0036 | 1 | 0.0057 | 1 | 1.2272 |
| 5677.03 | 290.06 | 1 | 0.0038 | 1 | 0.006 | 1 | 1.2503 | 1 | 0.5003 | 1 | 0.0038 | 1 | 0.006 | 1 | 1.2516 |
| 5974.5 | 305.259 | 1 | 0.004 | 1 | 0.0064 | 1 | 1.2772 | 1 | 0.5265 | 1 | 0.004 | 1 | 0.0064 | 1 | 1.2787 |
| 6287.55 | 321.254 | 1 | 0.0042 | 1 | 0.0067 | 1 | 1.3071 | 0.9999 | 0.5541 | 1 | 0.0042 | 1 | 0.0067 | 1 | 1.3087 |
| 6617.01 | 338.087 | 1 | 0.0045 | 1 | 0.007 | 1 | 1.3401 | 0.9999 | 0.5832 | 1 | 0.0044 | 1 | 0.007 | 1 | 1.3419 |
| 6963.72 | 355.802 | 1 | 0.0047 | 1 | 0.0074 | 1 | 1.3767 | 0.9999 | 0.6137 | 1 | 0.0047 | 1 | 0.0074 | 1 | 1.3786 |
| 7328.61 | 374.445 | 1 | 0.0049 | 1 | 0.0078 | 1 | 1.4172 | 0.9999 | 0.6459 | 1 | 0.0049 | 1 | 0.0078 | 1 | 1.4193 |
| 7712.62 | 394.066 | 1 | 0.0052 | 1 | 0.0082 | 1 | 1.462 | 0.9999 | 0.6797 | 1 | 0.0052 | 1 | 0.0082 | 1 | 1.4644 |
| 8116.74 | 414.714 | 1 | 0.0055 | 1 | 0.0086 | 1 | 1.5117 | 0.9999 | 0.7153 | 1 | 0.0054 | 1 | 0.0086 | 1 | 1.5144 |
| 8542.04 | 436.444 | 1 | 0.0058 | 1 | 0.0091 | 1 | 1.5668 | 0.9999 | 0.7528 | 1 | 0.0057 | 1 | 0.0091 | 1 | 1.5697 |
| 8989.63 | 459.313 | 1 | 0.0061 | 1 | 0.0096 | 1 | 1.6277 | 0.9999 | 0.7922 | 1 | 0.006 | 1 | 0.0096 | 1 | 1.631 |
| 9460.67 | 483.38 | 1 | 0.0064 | 0.9999 | 0.0101 | 1 | 1.6952 | 0.9999 | 0.8338 | 1 | 0.0063 | 0.9999 | 0.0101 | 1 | 1.6988 |
| 9956.39 | 508.708 | 1 | 0.0067 | 0.9999 | 0.0106 | 1 | 1.77 | 0.9999 | 0.8774 | 1 | 0.0067 | 0.9999 | 0.0106 | 1 | 1.774 |
| 10478.1 | 535.364 | 1 | 0.0071 | 0.9999 | 0.0112 | 1 | 1.8528 | 0.9999 | 0.9234 | 1 | 0.007 | 0.9999 | 0.0112 | 1 | 1.8572 |
| 11027.1 | 563.415 | 1 | 0.0074 | 0.9999 | 0.0117 | 1 | 1.9445 | 0.9998 | 0.9718 | 1 | 0.0074 | 0.9999 | 0.0117 | 1 | 1.9494 |
| 11604.9 | 592.937 | 0.9999 | 0.0078 | 0.9999 | 0.0124 | 1.0001 | 2.0461 | 0.9998 | 1.0227 | 1 | 0.0078 | 0.9999 | 0.0124 | 1 | 2.0515 |
| 12213 | 624.006 | 0.9999 | 0.0082 | 0.9999 | 0.013 | 1.0001 | 2.1586 | 0.9998 | 1.0763 | 1 | 0.0082 | 0.9999 | 0.013 | 1 | 2.1646 |
| 12852.9 | 656.703 | 0.9999 | 0.0087 | 0.9999 | 0.0137 | 1.0001 | 2.2832 | 0.9998 | 1.1327 | 1 | 0.0086 | 0.9999 | 0.0137 | 1 | 2.2898 |
| 13526.4 | 691.113 | 0.9999 | 0.0091 | 0.9999 | 0.0144 | 1.0001 | 2.4212 | 0.9998 | 1.1921 | 1 | 0.0091 | 0.9999 | 0.0144 | 1 | 2.4285 |
| 14235.2 | 727.326 | 0.9999 | 0.0096 | 0.9999 | 0.0152 | 1.0001 | 2.5741 | 0.9997 | 1.2545 | 1 | 0.0096 | 0.9999 | 0.0152 | 0.9999 | 2.5821 |
| 14981 | 765.436 | 0.9999 | 0.0101 | 0.9999 | 0.0159 | 1.0001 | 2.7433 | 0.9997 | 1.3203 | 1 | 0.0101 | 0.9999 | 0.0159 | 0.9999 | 2.7523 |
| 15766 | 805.544 | 0.9999 | 0.0106 | 0.9998 | 0.0168 | 1.0001 | 2.9309 | 0.9997 | 1.3894 | 1 | 0.0106 | 0.9998 | 0.0168 | 0.9999 | 2.9407 |

… (185 more rows and more columns in the original file)

**Sheet: Step**

| Unit step response at the ADC input, from the real part of H (inverse cosine transform) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t, µs | 1A | 1B | 1C | 1D | 1E | 1F | 1G | 1H | 1I | 1J | 1K | 1L | 1M | 2A | 2C |
| 0.08 | 0.0077 | 0.0243 | 0.0077 | 0.1562 | 0.1562 | 0.1381 | 0.1735 | 0.1417 | 0.158 | 0.1539 | 0.0036 | 0.0077 | 0.0273 | 0.0056 | 0.0056 |
| 0.1 | 0.0171 | 0.0469 | 0.0171 | 0.2598 | 0.2598 | 0.2334 | 0.2859 | 0.244 | 0.2617 | 0.2573 | 0.0081 | 0.0171 | 0.0513 | 0.0127 | 0.0127 |
| 0.12 | 0.0322 | 0.0779 | 0.0322 | 0.3769 | 0.3769 | 0.3434 | 0.4107 | 0.3624 | 0.3786 | 0.3747 | 0.0154 | 0.0322 | 0.0834 | 0.0243 | 0.0243 |
| 0.14 | 0.0539 | 0.1168 | 0.0539 | 0.498 | 0.498 | 0.4595 | 0.5371 | 0.4865 | 0.4993 | 0.4963 | 0.0261 | 0.0539 | 0.123 | 0.0412 | 0.0412 |
| 0.16 | 0.0829 | 0.1624 | 0.0829 | 0.6147 | 0.6147 | 0.5739 | 0.656 | 0.6073 | 0.6154 | 0.6136 | 0.0406 | 0.0829 | 0.1691 | 0.0642 | 0.0642 |
| 0.18 | 0.1195 | 0.2138 | 0.1195 | 0.7204 | 0.7204 | 0.6803 | 0.7609 | 0.7175 | 0.7207 | 0.7201 | 0.0592 | 0.1195 | 0.2205 | 0.0938 | 0.0938 |
| 0.2 | 0.1634 | 0.2694 | 0.1634 | 0.8113 | 0.8113 | 0.7742 | 0.8482 | 0.8125 | 0.811 | 0.8116 | 0.082 | 0.1634 | 0.2758 | 0.1301 | 0.1301 |
| 0.22 | 0.2142 | 0.328 | 0.2142 | 0.8851 | 0.8851 | 0.8531 | 0.9166 | 0.8899 | 0.8845 | 0.886 | 0.109 | 0.2142 | 0.3339 | 0.1729 | 0.1729 |
| 0.24 | 0.2711 | 0.3881 | 0.2711 | 0.9419 | 0.9419 | 0.916 | 0.9666 | 0.9492 | 0.941 | 0.9431 | 0.1401 | 0.2711 | 0.3933 | 0.2218 | 0.2218 |
| 0.26 | 0.3329 | 0.4486 | 0.3329 | 0.9826 | 0.9826 | 0.9636 | 1.0002 | 0.9916 | 0.9815 | 0.9841 | 0.1749 | 0.3329 | 0.4529 | 0.2763 | 0.2763 |
| 0.28 | 0.3986 | 0.5084 | 0.3986 | 1.0095 | 1.0095 | 0.9971 | 1.0203 | 1.0192 | 1.0083 | 1.0111 | 0.2131 | 0.3986 | 0.5117 | 0.3354 | 0.3354 |
| 0.3 | 0.4666 | 0.5666 | 0.4666 | 1.025 | 1.025 | 1.0186 | 1.0298 | 1.0347 | 1.0238 | 1.0265 | 0.2542 | 0.4666 | 0.5689 | 0.3983 | 0.3983 |
| 0.32 | 0.5358 | 0.6223 | 0.5358 | 1.0317 | 1.0317 | 1.0304 | 1.0318 | 1.0408 | 1.0307 | 1.0332 | 0.2977 | 0.5358 | 0.6236 | 0.4639 | 0.4639 |
| 0.34 | 0.6048 | 0.675 | 0.6048 | 1.0323 | 1.0323 | 1.0348 | 1.029 | 1.0403 | 1.0313 | 1.0335 | 0.343 | 0.6048 | 0.6754 | 0.531 | 0.531 |
| 0.36 | 0.6722 | 0.7242 | 0.6722 | 1.0288 | 1.0288 | 1.034 | 1.0234 | 1.0356 | 1.028 | 1.0299 | 0.3896 | 0.6722 | 0.7237 | 0.5985 | 0.5985 |
| 0.38 | 0.737 | 0.7696 | 0.737 | 1.0232 | 1.0232 | 1.0299 | 1.0168 | 1.0286 | 1.0225 | 1.024 | 0.4369 | 0.737 | 0.7683 | 0.6653 | 0.6653 |
| 0.4 | 0.7981 | 0.811 | 0.7981 | 1.0168 | 1.0168 | 1.024 | 1.0103 | 1.0209 | 1.0163 | 1.0174 | 0.4844 | 0.7981 | 0.809 | 0.7303 | 0.7303 |
| 0.42 | 0.8548 | 0.8482 | 0.8548 | 1.0105 | 1.0105 | 1.0176 | 1.0047 | 1.0135 | 1.0102 | 1.011 | 0.5314 | 0.8548 | 0.8457 | 0.7927 | 0.7927 |
| 0.44 | 0.9064 | 0.8814 | 0.9064 | 1.0051 | 1.0051 | 1.0113 | 1.0004 | 1.0071 | 1.0049 | 1.0054 | 0.5777 | 0.9064 | 0.8783 | 0.8515 | 0.8515 |
| 0.46 | 0.9524 | 0.9105 | 0.9524 | 1.0008 | 1.0008 | 1.0059 | 0.9973 | 1.002 | 1.0006 | 1.001 | 0.6227 | 0.9524 | 0.9071 | 0.9061 | 0.9061 |
| 0.48 | 0.9926 | 0.9358 | 0.9926 | 0.9977 | 0.9977 | 1.0015 | 0.9955 | 0.9983 | 0.9976 | 0.9978 | 0.666 | 0.9926 | 0.9322 | 0.9559 | 0.9559 |
| 0.5 | 1.0269 | 0.9575 | 1.0269 | 0.9958 | 0.9958 | 0.9983 | 0.9948 | 0.996 | 0.9958 | 0.9958 | 0.7073 | 1.0269 | 0.9537 | 1.0005 | 1.0005 |
| 0.52 | 1.0553 | 0.9758 | 1.0553 | 0.9949 | 0.9949 | 0.9962 | 0.9948 | 0.9948 | 0.9949 | 0.9949 | 0.7464 | 1.0553 | 0.9719 | 1.0395 | 1.0395 |
| 0.54 | 1.078 | 0.9909 | 1.078 | 0.9948 | 0.9948 | 0.9951 | 0.9954 | 0.9945 | 0.9948 | 0.9947 | 0.7831 | 1.078 | 0.987 | 1.0729 | 1.0729 |
| 0.56 | 1.0952 | 1.0032 | 1.0952 | 0.9951 | 0.9951 | 0.9947 | 0.9963 | 0.9948 | 0.9952 | 0.9951 | 0.8172 | 1.0952 | 0.9994 | 1.1006 | 1.1006 |
| 0.58 | 1.1075 | 1.0129 | 1.1075 | 0.9959 | 0.9959 | 0.9949 | 0.9973 | 0.9956 | 0.9959 | 0.9958 | 0.8487 | 1.1075 | 1.0092 | 1.1228 | 1.1228 |
| 0.6 | 1.1153 | 1.0204 | 1.1153 | 0.9969 | 0.9969 | 0.9956 | 0.9983 | 0.9966 | 0.9969 | 0.9968 | 0.8774 | 1.1153 | 1.0168 | 1.1397 | 1.1397 |
| 0.62 | 1.119 | 1.0258 | 1.119 | 0.9977 | 0.9977 | 0.9963 | 0.9991 | 0.9976 | 0.9978 | 0.9977 | 0.9033 | 1.119 | 1.0225 | 1.1514 | 1.1514 |
| 0.64 | 1.1192 | 1.0296 | 1.1192 | 0.9987 | 0.9987 | 0.9973 | 0.9998 | 0.9985 | 0.9987 | 0.9986 | 0.9266 | 1.1192 | 1.0265 | 1.1585 | 1.1585 |
| 0.66 | 1.1165 | 1.0319 | 1.1165 | 0.9994 | 0.9994 | 0.9982 | 1.0003 | 0.9994 | 0.9994 | 0.9994 | 0.9472 | 1.1165 | 1.0291 | 1.1614 | 1.1614 |
| 0.68 | 1.1114 | 1.033 | 1.1114 | 1 | 1 | 0.999 | 1.0006 | 1 | 1 | 1 | 0.9653 | 1.1114 | 1.0304 | 1.1605 | 1.1605 |
| 0.7 | 1.1044 | 1.0331 | 1.1044 | 1.0005 | 1.0005 | 0.9997 | 1.0009 | 1.0005 | 1.0005 | 1.0005 | 0.9809 | 1.1044 | 1.0308 | 1.1563 | 1.1563 |
| 0.72 | 1.0959 | 1.0324 | 1.0959 | 1.0007 | 1.0007 | 1.0002 | 1.0009 | 1.0008 | 1.0007 | 1.0007 | 0.9943 | 1.0959 | 1.0303 | 1.1494 | 1.1494 |
| 0.74 | 1.0866 | 1.0311 | 1.0866 | 1.001 | 1.001 | 1.0006 | 1.001 | 1.001 | 1.001 | 1.001 | 1.0056 | 1.0866 | 1.0293 | 1.1402 | 1.1402 |
| 0.76 | 1.0766 | 1.0293 | 1.0766 | 1.0009 | 1.0009 | 1.0008 | 1.0009 | 1.001 | 1.0009 | 1.0009 | 1.0149 | 1.0766 | 1.0277 | 1.1293 | 1.1293 |
| 0.78 | 1.0665 | 1.0272 | 1.0665 | 1.001 | 1.001 | 1.001 | 1.0009 | 1.0011 | 1.001 | 1.001 | 1.0224 | 1.0665 | 1.0258 | 1.1171 | 1.1171 |
| 0.8 | 1.0565 | 1.0249 | 1.0565 | 1.0009 | 1.0009 | 1.001 | 1.0007 | 1.0009 | 1.0009 | 1.0009 | 1.0283 | 1.0565 | 1.0237 | 1.104 | 1.104 |
| 0.82 | 1.0468 | 1.0224 | 1.0468 | 1.0009 | 1.0009 | 1.001 | 1.0007 | 1.0009 | 1.0009 | 1.0009 | 1.0327 | 1.0468 | 1.0215 | 1.0905 | 1.0905 |
| 0.84 | 1.0376 | 1.0199 | 1.0376 | 1.0007 | 1.0007 | 1.0009 | 1.0005 | 1.0007 | 1.0007 | 1.0007 | 1.0359 | 1.0376 | 1.0191 | 1.0769 | 1.0769 |
| 0.86 | 1.0291 | 1.0175 | 1.0291 | 1.0007 | 1.0007 | 1.0009 | 1.0005 | 1.0008 | 1.0007 | 1.0007 | 1.0379 | 1.0291 | 1.0169 | 1.0636 | 1.0636 |
| 0.88 | 1.0215 | 1.0151 | 1.0215 | 1.0005 | 1.0005 | 1.0007 | 1.0004 | 1.0005 | 1.0005 | 1.0005 | 1.0389 | 1.0215 | 1.0146 | 1.0507 | 1.0507 |
| 0.9 | 1.0146 | 1.0129 | 1.0146 | 1.0005 | 1.0005 | 1.0007 | 1.0004 | 1.0006 | 1.0005 | 1.0005 | 1.0392 | 1.0146 | 1.0125 | 1.0386 | 1.0386 |
| 0.92 | 1.0087 | 1.0108 | 1.0087 | 1.0004 | 1.0004 | 1.0005 | 1.0003 | 1.0004 | 1.0004 | 1.0004 | 1.0387 | 1.0087 | 1.0105 | 1.0273 | 1.0273 |
| 0.94 | 1.0036 | 1.0089 | 1.0036 | 1.0004 | 1.0004 | 1.0005 | 1.0004 | 1.0004 | 1.0004 | 1.0004 | 1.0377 | 1.0036 | 1.0087 | 1.0171 | 1.0171 |
| 0.96 | 0.9994 | 1.0072 | 0.9994 | 1.0004 | 1.0004 | 1.0005 | 1.0004 | 1.0004 | 1.0004 | 1.0004 | 1.0362 | 0.9994 | 1.007 | 1.008 | 1.008 |
| 0.98 | 0.996 | 1.0056 | 0.996 | 1.0003 | 1.0003 | 1.0003 | 1.0003 | 1.0002 | 1.0003 | 1.0003 | 1.0344 | 0.996 | 1.0055 | 1.0001 | 1.0001 |
| 1 | 0.9934 | 1.0042 | 0.9934 | 1.0004 | 1.0004 | 1.0005 | 1.0005 | 1.0005 | 1.0004 | 1.0005 | 1.0323 | 0.9934 | 1.0042 | 0.9933 | 0.9933 |
| 1.02 | 0.9915 | 1.003 | 0.9915 | 1.0003 | 1.0003 | 1.0003 | 1.0004 | 1.0003 | 1.0004 | 1.0003 | 1.03 | 0.9915 | 1.0031 | 0.9877 | 0.9877 |
| 1.04 | 0.9902 | 1.002 | 0.9902 | 1.0004 | 1.0004 | 1.0003 | 1.0004 | 1.0004 | 1.0004 | 1.0004 | 1.0276 | 0.9902 | 1.0021 | 0.9833 | 0.9833 |
| 1.06 | 0.9894 | 1.0012 | 0.9894 | 1.0005 | 1.0005 | 1.0005 | 1.0005 | 1.0005 | 1.0004 | 1.0005 | 1.0252 | 0.9894 | 1.0013 | 0.9799 | 0.9799 |
| 1.08 | 0.9891 | 1.0004 | 0.9891 | 1.0004 | 1.0004 | 1.0003 | 1.0004 | 1.0003 | 1.0004 | 1.0003 | 1.0228 | 0.9891 | 1.0006 | 0.9775 | 0.9775 |
| 1.1 | 0.9891 | 0.9999 | 0.9891 | 1.0004 | 1.0004 | 1.0004 | 1.0004 | 1.0005 | 1.0004 | 1.0004 | 1.0204 | 0.9891 | 1 | 0.976 | 0.976 |
| 1.12 | 0.9895 | 0.9995 | 0.9895 | 1.0004 | 1.0004 | 1.0004 | 1.0005 | 1.0005 | 1.0004 | 1.0005 | 1.0181 | 0.9895 | 0.9996 | 0.9753 | 0.9753 |
| 1.14 | 0.9901 | 0.9991 | 0.9901 | 1.0004 | 1.0004 | 1.0003 | 1.0004 | 1.0003 | 1.0004 | 1.0004 | 1.0159 | 0.9901 | 0.9992 | 0.9753 | 0.9753 |
| 1.16 | 0.9909 | 0.9989 | 0.9909 | 1.0005 | 1.0005 | 1.0005 | 1.0005 | 1.0006 | 1.0004 | 1.0005 | 1.0138 | 0.9909 | 0.9991 | 0.976 | 0.976 |
| 1.18 | 0.9917 | 0.9988 | 0.9917 | 1.0004 | 1.0004 | 1.0004 | 1.0004 | 1.0005 | 1.0004 | 1.0005 | 1.0119 | 0.9917 | 0.9989 | 0.9771 | 0.9771 |
| 1.2 | 0.9927 | 0.9986 | 0.9927 | 1.0004 | 1.0004 | 1.0004 | 1.0004 | 1.0003 | 1.0005 | 1.0004 | 1.0101 | 0.9927 | 0.9988 | 0.9786 | 0.9786 |
| 1.22 | 0.9937 | 0.9987 | 0.9937 | 1.0004 | 1.0004 | 1.0005 | 1.0004 | 1.0006 | 1.0004 | 1.0005 | 1.0085 | 0.9937 | 0.9988 | 0.9804 | 0.9804 |

… (9 more rows and more columns in the original file)

(1 chart on this sheet)

… (1 more sheets in the original file: FleetLog)

## DB-4417\_markup\_Series8.pdf

[Open the file](output/DB-4417_markup_Series8.pdf) · PDF, 179 KB

```
1
1
2
2
3
3
4
4
5
5
6
6
7
7
8
8
A
A
B
B
C
C
D
D
E
E
F
F
ROARING BROOK SORTING SYSTEMS, INC.
Scranton, Pennsylvania
DETECTOR BOARD, 2-CHANNEL NIR
SCHEMATIC – ANALOG FRONT END AND ADC
DWG NO.
DB-4417
REV
D
SIZE A3
SHEET 1 OF 1
DRAWN / CHECKED
A. Peterson / M. Gutierrez
REV
ECN
DATE
DESCRIPTION
B
19-044
2019-03-11
ADC changed to 16-bit, 10 MS/s
C
20-131
2020-10-02
R15, C15 pads added (bias 2 provision), not fitted
D
21-076
2021-06-18
R2 was 82.5k. TP5, TP6 added
DETECTOR HEAD DH-3 (REF)
D1
PD-3070  InGaAs 3 mm
D2
PD-2110  ext. InGaAs 1 mm
VB
HARNESS W3
RG-178/U  0.60 m  (REF)
J1
1
2
3
4
5
6
n/c
R12
1.00k
C10
10 µF
TP5
R10
3.01k  1%
+5VA
R11
2.00k 1%
VB2
C15
DNP
R15 DNP
+5VA
A1  (D1 ANODE)
–
+
U1
U-1104
2
3
6
+5VA
–5VA
R1
22.0k  1%
C1
4.7 pF
TP1
RN1A
1.00k
C3
270 pF
RN1C
1.00k
RN1B
1.00k
C4
56 pF
–
+
U3
U-1104
2
3
6
+5VA
–5VA
VCL1  (dark clamp, U6)
TP3
AIN1
A2  (D2 ANODE)
–
+
U2
U-1104
2
3
6
+5VA
–5VA
R2
100k  1%
C2
1.0 pF
TP2
RN2A
1.00k
C5
270 pF
RN2C
1.00k
RN2B
1.00k
C6
56 pF
–
+
U4
U-1104
2
3
6
+5VA
–5VA
VCL2  (dark clamp, U6)
TP4
AIN2
U5
U-2060  ADC
16 bit  10 MS/s  2 ch
span 4.096 V
J3
to scan
FPGA
SUPPLIES
J2-1  +12V
C30
22 µF
U7  +5 V LDO
U-3105
C31
10 µF
+5VA
TP6
J2-3  –12V
C32
22 µF
U8  –5 V LDO
U-3106
C33
10 µF
–5VA
U6
U-2210  clamp DAC, dual
±0.60 V referred to TP1 / TP2
VCL1
VCL2
SPI
NOTES
1. Resistors 0603 thin film, capacitors 0603 C0G unless noted.
2. U1–U4: SOIC-8, standard single op amp pinout. Pin 3 of U1, U2
    ties to the ground plane at the pad.
3. Each op amp decoupled 100 nF + 10 nF per rail (C20–C29, C40–C45),
    not shown.
4. RN1, RN2: matched 3 x 1.00k network, 0.1%, soldered. Filter gain –1.
5. J2-2 is ground. DNP = pads present, part not fitted.
U-1192
1
15.0k
2
150 pF
3
22 pF
4
U-1187
5
75.0k
6
1.5 pF 7
33 pF
8
332 Ω
9
10.0 Ω
10
1.00k 11
10 µF
12
D2 BIAS +0.50 V
D1 BIAS +5.0 V
14
TB1 in the head cover:
Remove link LK1 (K1 to K2). D1 and D2
must not share a bias: D2 is rated 2.5 V.
K1 (D1 cathode)  ←  P1-6, red W3-3
K2 (D2 cathode)  ←  P1-5, white W3-4
K1 to K2 must read OPEN, and K2 to P1-5
must read closed, before J1 is mated.
14
RG-178/U  0.45 m
W3-2206 Rev D (new)
13
(Rev C is 1.40 m, not 0.60 m)
MARK-UP FOR THE SERIES 8 LINE RATE
Red = change to DB-4417 Rev D, harness W3-2206 Rev C and head DH-3. Numbers refer to the change list at right.
Same build on every machine. No track cuts. No wire links. All parts on existing pads.
Board moves from the cabinet to the head bracket K-3391 (item 15). Harness shortens to 0.45 m.
DO NOT POWER THE MODIFIED BOARD WITH J1 OPEN. U1 oscillates without the head and harness.
C1 (4.7 pF), C5 (270 pF), R10, C10, RN1, RN2, U3, U4 and U6 are not changed.
HARNESS W3-2206 Rev D AND TB1, AS MODIFIED
13 14
TB1
P1
A1
1
SH1
2
A2
3
SH2
4
K1
5
K2
6
D1 anode
D2 anode
D1 cathode
D2 cathode
W3-1 RG-178/U centre
W3-1 screen
W3-2 RG-178/U centre
W3-2 screen
W3-3 red, +5.0 V for D1
W3-4 white, +0.50 V for D2
LK1 out
Length 0.45 m +0.02 / −0 (was 1.40 m). Red and white cross over at P1.
Mark the new harness “0.45 m, Rev D”. Scrap or tag the 1.40 m harness.
–
to be assigned
Series 8 mark-up, change list below. Not released.
CHANGE LIST
Ref
Was
Now
RBS P/N
1
U1
U-1104
U-1192
U-1192
2
R1
22.0 kΩ
15.0 kΩ 1%
RS-1502*
3
C3
270 pF
150 pF 2%
CP-2151*
4
C4
56 pF
22 pF 2%
CP-2220*
5
U2
U-1104
U-1187
U-1187
6
R2
100 kΩ
75.0 kΩ 1%
RS-7502*
7
C2
1.0 pF
1.5 pF ±0.1
CP-1015*
8
C6
56 pF
33 pF 2%
CP-2330*
9
R11
2.00 kΩ
332 Ω 1%
RS-3320*
10 R12
1.00 kΩ
10.0 Ω 1%
RS-10R0*
11 R15
not fitted
1.00 kΩ 1%
RS-1001
12 C15
not fitted
10 µF 25 V
CP-5106
13 W3
1.40 m Rev C
0.45 m Rev D
W3-2206 D
14 TB1
LK1 fitted
LK1 removed
–
15 Mount in cabinet
beside head
K-3391
C: ceramic C0G 0603. C15: X7R 1206.
R: thin film 0603. U: SOIC-8.
* Number follows the BOM pattern. It is not
  printed in the BOM or the APL-02 extract.
  Documentation to confirm before picking.
CHECK AT FIRST POWER
Dark, 25 °C, J1 mated, lasers off
TP5      +0.497 V  (0.482 to 0.512)
J1-6     +5.0 V     (4.85 to 5.10)
TP1      +0.28 V    (+0.14 to +0.54)
TP2      −16 mV     (−35 to −5)
TP3, TP4   0 V ±20 mV, clamp on
TP5 near 1.5 V means LK1 is still in.
TP2 far below −35 mV: suspect D2 on
the +5 V wire. Power off at once.
PREDICTED, 58.1 °C, 45 / 15 mW
Ch 1
Ch 2
Bandwidth
2.27 MHz
1.49 MHz
Overshoot
3%
5%
SNR K
51.5 dB
46.2 dB
SNR N
67.0 dB
59.9 dB
SNR W
70.6 dB †
69.2 dB
† Limit is 72 dB. Not met: laser noise sets it.
```

## DB-4417\_modification\_plan\_Series8.docx

[Open the file](output/DB-4417_modification_plan_Series8.docx) · Word document, 223 KB

**DB-4417 modification plan for the Series 8 line rate**

**To:** Brenda Chavez, Caleb Andrews **From:** Samantha Patterson, Detection Electronics **Date:** February 13, 2026

**With this plan:** calculation workbook, DB-4417_calculations_Series8.xlsx. Marked-up schematic, DB-4417_markup_Series8.pdf.

**One kit does the job for 23 of the 24 limits I checked. The exception is white flake on channel 1. We get 70.6 dB and DSR-0812 asks for 72 dB plus 1 dB of margin. The noise there comes from the 1,550 nm laser, so no change to the board can fix it.** The classifier needs about 62 dB for white. I recommend changing that limit to 69 dB and going ahead.

##### What we change

- **Board:** 10 parts swapped and 2 added on empty pads. Each channel gets its own op amp. No track cuts, no wire links, no select-on-test.

- **Harness and bracket:** the board moves back beside the head on bracket K-3391, with a new 0.45 m harness in place of the 1.40 m one.

- **Head:** one link comes out, so each photodiode gets its own bias voltage. It is the same build on all 64 field machines and on new Series 8 heads.

##### What we get, at 58.1 °C and the new laser power

|                         | **Ch 1 today** | **Ch 1 modified** | **Ch 1 limit** | **Ch 2 today** | **Ch 2 modified** | **Ch 2 limit** |
|-------------------------|----------------|-------------------|----------------|----------------|-------------------|----------------|
| Bandwidth, MHz          | 1.37           | **2.27**          | 2.0            | 1.35           | **1.49**          | 1.4            |
| Black (K) SNR, dB       | 41.9           | **51.5**          | 50 + 1         | 41.7           | **46.2**          | 44.5 + 1       |
| Natural (N) SNR, dB     | 59.9           | **67.0**          | 64 + 1         | 55.7           | **59.9**          | 57 + 1         |
| White (W) SNR, dB       | 69.6           | **70.6 not met**  | 72 + 1         | 66.4           | **69.2**          | 66 + 1         |
| Glint peak at op amp, V | 4.35 (clips)   | **2.97**          | 3.3            | 5.73 (clips)   | **2.94**          | 3.3            |
| Worst dark offset, V    | 0.00           | **0.55**          | 0.60           | 2.10 (faults)  | **0.21**          | 0.60           |

##### What we do not get

- **Channel 1 white at 72 dB.** Even a noiseless board with a perfect 2.0 MHz filter would stop at 71.9 dB. White still improves on the 67.3 dB Minh measured on Series 7.

- **A kit without the bracket.** With the present harness, channel 2 black reaches 43.1 dB at best, against a limit of 44.5 dB.

- **Much spare margin on channel 2 black.** It clears by 1.7 dB with typical parts. If tolerances and op amp noise all go the wrong way it falls to 44.7 dB, which meets the limit but not the 1 dB on top.

##### What I need decided

| **Decision**                                                                       | **Who** | **My recommendation**                                                                                                                                                     |
|------------------------------------------------------------------------------------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Channel 1 white limit.** Change 72 dB to 69 dB in DSR-0812, with Joshua Cole. | Caleb   | **Yes.** The smallest white step the classifier must see is 0.40%. We resolve 0.15%. Tell Toledo now. The alternative is a laser 3 dB quieter, which is outside this kit. |
| **2. Bracket K-3391 on every machine,** about 40 min each, 43 hours for 64.        | Brenda  | **Yes.** Channel 2 cannot pass without it. 80 are in stock, so 16 are left for Series 8 heads.                                                                            |
| **3. Release in two steps.** One board first, then the kits.                       | Brenda  | **Yes.** Build SN 1182 and head SN 0907 to this plan and test them to section 8. Release the other kits when it passes. All modified figures here are predictions.        |

#### 1. The model, checked against Minh’s bench

I fitted nothing but the laser noise. Everything else comes from the data sheets, the photodiode lot and Minh’s stray readings. The trial A row is a real test, because that data was not used to build the model.

|                                        | **Ch 1 measured** | **Ch 1 model**   | **Ch 2 measured** | **Ch 2 model**   |
|----------------------------------------|-------------------|------------------|-------------------|------------------|
| Bandwidth, MHz / overshoot, %          | 1.38 / 12         | 1.37 / 12        | 1.36 / 16         | 1.35 / 16        |
| Noise, shutter closed, µV rms          | 692               | 692              | 947               | 948              |
| SNR on K, N, W targets, dB             | 38.3, 56.6, 67.3  | 38.3, 56.6, 67.4 | 40.1, 54.1, 65.1  | 40.1, 54.1, 65.1 |
| Trial A, U-1187 in U1: K SNR, dB / MHz | 42.5 / 1.10       | 42.6 / 1.09      |                   |                  |
| Trial B, U-1192 in U2: TP2 dark, V     |                   |                  | +1.75             | +1.75            |

(picture)

Three things I found in the files while doing this:

- **The schematic is out of date on the harness.** It prints 0.60 m. The harness has been 1.40 m since ECN 23-118, and the noise only fits 1.40 m. That change cost channel 2 black 4.2 dB.

- **The drawings miss a capacitor somewhere.** As drawn, R12 (1.00 kΩ) sits between C10 and the diode cathodes and would hold channel 1 to 0.33 MHz. Minh measured 1.38 MHz, so something at the head must bypass it. The modified board does not rely on it: C15 and a 10 Ω R12 do that work.

- **Design temperature is 58.1 °C.** The hottest true reading was 54.1 °C (S7-0190, July 19), plus 4 °C. The three 85.0 °C readings are the sensor’s power-up value, so I left them out.

#### 2. Change list

| **No.** | **Ref** | **Was**       | **Now**           | **RBS P/N** | **Why**                                                       |
|---------|---------|---------------|-------------------|-------------|---------------------------------------------------------------|
| 1       | U1      | U-1104        | **U-1192**        | U-1192      | 0.85 nV/√Hz in place of 7. Channel 1 is limited by this noise |
| 2       | R1      | 22.0 kΩ       | **15.0 kΩ**       | RS-1502\*   | Keeps the glint peak and the U-1192 bias current in range     |
| 3       | C3      | 270 pF        | **150 pF**, 2%    | CP-2151\*   | Filter corner up for 2.0 MHz                                  |
| 4       | C4      | 56 pF         | **22 pF**, 2%     | CP-2220\*   | As C3                                                         |
| 5       | U2      | U-1104        | **U-1187**        | U-1187      | 4.8 nV/√Hz, and almost no bias current                        |
| 6       | R2      | 100 kΩ        | **75.0 kΩ**       | RS-7502\*   | Keeps glint peak plus dark current in range                   |
| 7       | C2      | 1.0 pF        | **1.5 pF**        | CP-1015\*   | Less overshoot, sets bandwidth with R2                        |
| 8       | C6      | 56 pF         | **33 pF**, 2%     | CP-2330\*   | Filter corner up for 1.4 MHz                                  |
| 9       | R11     | 2.00 kΩ       | **332 Ω**         | RS-3320\*   | D2 bias 2.0 V → 0.50 V. Dark current falls to about 1/7       |
| 10      | R12     | 1.00 kΩ       | **10.0 Ω**        | RS-10R0\*   | Ties the D2 cathode to C10                                    |
| 11      | R15     | not fitted    | **1.00 kΩ**       | RS-1001     | Feeds D1 from +5VA through J1-6                               |
| 12      | C15     | not fitted    | **10 µF**, 25 V   | CP-5106     | Bypasses the D1 bias at J1-6                                  |
| 13      | W3      | 1.40 m, Rev C | **0.45 m, Rev D** | W3-2206     | 91 pF less on each input. P1-6 → K1, P1-5 → K2                |
| 14      | TB1     | LK1 fitted    | **LK1 removed**   | –           | D1 at +5.0 V, D2 at +0.50 V                                   |
| 15      | Mount   | cabinet       | **beside head**   | K-3391      | Allows the 0.45 m harness                                     |

\* These numbers follow the BOM numbering pattern. The files do not print them, so Documentation should confirm them before picking. All values are in APL-02. Stock: U-1192 300, U-1187 275. C1, C5, R10, C10, U3, U4 and U6 stay as they are. +5VA goes from 79 to 86 mA and −5VA from 74 to 80 mA, against 100 mA.

#### 3. Channel 1 (1,550 nm)

**What limits it today.** The op amp, not the light. U-1104’s 7 nV/√Hz works into 633 pF: photodiode 481, harness 134, the rest board and op amp. That makes 31 nA of noise against a 3.9 µA black signal, and nothing else comes close. At 45 mW a second problem appears: the glint peak would need 4.35 V from an op amp that gives 3.3 V.

**What I am changing.** U-1192 has an eighth of the voltage noise. It is bipolar, and its bias current (19 µA typical, 36 µA maximum) has to flow through R1. At 15.0 kΩ that is 0.28 V typical and 0.55 V at worst, which the dark clamp can remove. R1 had to come down for the glint peak anyway. D1 goes to +5 V, which cuts its capacitance from 481 to 322 pF and costs almost nothing in dark current.

| **Limit (DSR-0812)**           | **Required**         | **Today, hot**    | **Modified, hot**      | **Margin** | **Met?** |
|--------------------------------|----------------------|-------------------|------------------------|------------|----------|
| Bandwidth                      | ≥ 2.0 MHz            | 1.37              | **2.27**               | +0.27      | Yes      |
| Step overshoot                 | ≤ 8%                 | 11.9              | **3.2**                | 4.8        | Yes      |
| Attenuation at 8 MHz           | ≥ 24 dB              | 59.4              | **29.7**               | +5.7       | Yes      |
| SNR K                          | ≥ 50 + 1 dB          | 41.9              | **51.5**               | +1.5       | Yes      |
| SNR N                          | ≥ 64 + 1 dB          | 59.9              | **67.0**               | +3.0       | Yes      |
| SNR W                          | ≥ 72 + 1 dB          | 69.6              | **70.6**               | −1.4       | No       |
| Smallest step K / N / W        | ≤ 1.6 / 0.35 / 0.40% | 4.0 / 0.50 / 0.17 | **1.33 / 0.22 / 0.15** |            | Yes      |
| Glint peak at TP1 and TP3      | ≤ 3.3 V              | 4.35              | **2.97**               | 0.33 V     | Yes      |
| Dark offset at TP1, worst case | ≤ 0.60 V             | 0.00              | **0.55**               | 0.05 V     | Yes      |

Margin is shown against the limit itself. SNR must clear by 1 dB. With parts at their tolerance limits: 2.19 MHz on the slow side, 51.0 dB black on the noisy side.

**Why white stops at 70.6 dB.** Laser intensity noise grows with the signal, so more light does not help. From Minh’s target data it is −134.9 dBc/Hz. At this bandwidth it caps white at 71.2 dB before the board adds anything. To reach 73 dB the laser would need −137.9 dBc/Hz. Subtracting the laser monitor signal would also work, but that signal does not come to this board. Put it on the list for the 2027 design.

#### 4. Channel 2 (2,050 nm)

**What limits it today.** Two separate things. For noise, it is the op amp working into capacitance, and here the harness is the largest part: 134 of 198 pF. For the hot-afternoon faults it is D2’s dark current. That doubles every 10 °C and runs through 100 kΩ.

**What I am changing.** The 0.45 m harness takes the total down to 133 pF. U-1187 has lower noise than U-1104 and no bias current to speak of. D2 bias drops to 0.50 V. That cuts dark current to about one seventh and adds only 24 pF. R2 comes down to 75.0 kΩ so that glint plus dark current stays inside the op amp’s swing.

| **Limit (DSR-0812)**            | **Required**         | **Today, hot**    | **Modified, hot**      | **Margin** | **Met?** |
|---------------------------------|----------------------|-------------------|------------------------|------------|----------|
| Bandwidth                       | ≥ 1.4 MHz            | 1.35              | **1.49**               | +0.09      | Yes      |
| Step overshoot                  | ≤ 8%                 | 16.1              | **4.7**                | 3.3        | Yes      |
| Attenuation at 8 MHz            | ≥ 24 dB              | 62.5              | **43.2**               | +19.2      | Yes      |
| SNR K                           | ≥ 44.5 + 1 dB        | 41.7              | **46.2**               | +1.7       | Yes      |
| SNR N                           | ≥ 57 + 1 dB          | 55.7              | **59.9**               | +2.9       | Yes      |
| SNR W                           | ≥ 66 + 1 dB          | 66.4              | **69.2**               | +3.2       | Yes      |
| Smallest step K / N / W         | ≤ 3.0 / 0.75 / 0.35% | 4.1 / 0.82 / 0.24 | **2.46 / 0.51 / 0.17** |            | Yes      |
| Glint peak at TP2               | ≤ 3.3 V              | 5.73              | **2.94**               | 0.36 V     | Yes      |
| Dark offset at TP2, worst diode | ≤ 0.60 V             | 2.10              | **0.21**               | 0.39 V     | Yes      |

With parts at their tolerance limits: 1.42 MHz on the slow side, 44.7 dB black on the noisy side.

#### 5. Answers to last week’s proposals

| **Proposal**                                  | **Answer**   | **Reason**                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-----------------------------------------------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Caleb:** cool both detectors, \$410 a head  | **No**       | Channel 1 black does not move (41.9 dB), because its noise is in the op amp. Channel 2 black gains 0.3 dB. With U-1187 fitted and the filter retuned it still stops at 42.7 dB on the present harness. It would cure the hot faults, but so does the bias change. On top of this kit it would add 1.7 dB to channel 2 black, which we do not need. \$26,240 for 64 heads before drivers, not on APL-02, and DSR-0812 keeps the photodiodes as they are. |
| **Caleb:** all three classes meet DSR-0812    | **No**       | Five of the six SNR limits are met. Channel 1 white is not, for the reason in section 3.                                                                                                                                                                                                                                                                                                                                                                |
| **Piotr:** R1 from 22 kΩ to 47 kΩ             | **No**       | The noise grows with the signal. Bandwidth falls to 0.88 MHz. The glint peak would need 9.2 V from a 3.3 V output, and even average white would limit. R1 has to go down.                                                                                                                                                                                                                                                                               |
| **Katherine:** K-3391 bracket, 0.45 m harness | **Yes**      | Channel 2 cannot pass without it: 41.9 dB as designed, 43.1 dB with the best retune. It also buys channel 1 black 0.6 dB, so both of her conditions hold.                                                                                                                                                                                                                                                                                               |
| **Malia:** U-1187 in both U1 and U2           | **Part yes** | Yes in U2. No in U1: channel 1 black would be 41.3 dB on the modified board, against 50.                                                                                                                                                                                                                                                                                                                                                                |
| **Malia:** VB to 10 V from +12 V              | **No**       | D2 shares VB today and is rated 2.5 V, so 10 V would destroy it. For D1 alone, 10 V is the absolute maximum and gains only 0.4 dB over 5 V. The +12 V also carries 62 mV of 340 kHz ripple, inside our band.                                                                                                                                                                                                                                            |
| **Minh 1:** U-1187 for both channels          | **Part yes** | As for Malia. The 4 dB in trial A was real, but bandwidth fell to 1.10 MHz. At the bandwidth we need, the gain is gone.                                                                                                                                                                                                                                                                                                                                 |
| **Minh 2:** no bipolar op amps, ever          | **No**       | Right for channel 2, wrong for channel 1. The fault was 19 µA × 100 kΩ = 1.9 V. Across 15.0 kΩ the same current makes 0.28 V. On channel 2, R2 would have to drop to 16 kΩ, and ADC noise would then hold black to 43.7 dB.                                                                                                                                                                                                                             |

#### 6. Piotr: what is behind the clamp faults

It is D2’s dark current, not a failing part. The diode leaks a little with no light on it, and the leakage doubles every 10 °C. R2 turns it into an offset at TP2. The clamp can remove 0.60 V. Above that it reports a fault, and it clears when the head cools. The log shows exactly that: faults start at 43 to 47 °C head temperature, depending on the machine, and none appear below.

(picture)

- **It is all six logged machines, not two sites.** Reading and Toledo fault too. Modesto runs hottest and also faults on 63 of its 154 ten o’clock evening readings. The six machines logged 1,370 fault hours in the quarter.

- **The 2021 change made it worse.** R2 from 82.5 kΩ to 100 kΩ gained about 1 dB on black and brought the faults on 2.8 °C sooner.

- **After the kit** the worst diode in the lot reads 0.21 V at 58 °C and would not fault below about 73 °C. Until then, do not change heads or boards for this fault.

#### 7. Rework steps, in order

Steps 1 to 6 are on the bench. Steps 7 to 14 are at the machine. Numbers in brackets are change-list items.

| **Fit on the board**       | **Part**                 | **Fit on the board**       | **Part**           |
|----------------------------|--------------------------|----------------------------|--------------------|
| **U1** (pin 1 to the mark) | **U-1192**               | **U2** (pin 1 to the mark) | **U-1187**         |
| R1                         | 15.0 kΩ RS-1502\*        | R2                         | 75.0 kΩ RS-7502\*  |
| C3                         | 150 pF 2% CP-2151\*      | C2                         | 1.5 pF CP-1015\*   |
| C4                         | 22 pF 2% CP-2220\*       | C6                         | 33 pF 2% CP-2330\* |
| R15 (empty pads)           | 1.00 kΩ RS-1001          | R11                        | 332 Ω RS-3320\*    |
| C15 (empty pads)           | 10 µF 25 V, 1206 CP-5106 | R12                        | 10.0 Ω RS-10R0\*   |

Also in the kit: harness W3-2206 Rev D, 0.45 m, and bracket K-3391. \* Number to be confirmed, see section 2.

1.  **Prepare.** ESD bench. Record the board serial number. Strip the conformal coat around U1, U2, R1, R2, C2, C3, C4, C6, R10 to R12, R15 and C15.

2.  **Remove** U1, U2, R1, R2, C2, C3, C4, C6, R11 and R12. Clean the pads. Leave C1 (4.7 pF) and C5 (270 pF) in place.

3.  **Fit the ten small parts** from the table above: R1, R2, R11, R12, R15, C2, C3, C4, C6 and C15 \[2–4, 6–12\].

4.  **Fit the op amps:** U-1192 in **U1**, U-1187 in **U2** \[1, 5\]. They look the same and must not be swapped. Second person checks the marking.

5.  **Ohm out, no power:** TP1 to J1-1 15.0 kΩ. TP2 to J1-3 75.0 kΩ. TP5 to J1-5 10 Ω. TP6 to J1-6 1.00 kΩ.

6.  **Clean, inspect, coat** with CH-0031. Mask J1 to J3 and TP1 to TP6. Label the board “Series 8 mod”. Do not power it without a head connected.

7.  **At the machine:** lock out power and lasers. Remove the old board and the 1.40 m harness. Tag the harness as scrap.

8.  **Open the head cover.** Cut out and remove link LK1 between K1 and K2 \[14\].

9.  **Wire the new harness to TB1** \[13\]: A1, SH1, A2, SH2 as before, **red to K1, white to K2**. The crossover is inside P1.

10. **HOLD POINT, before P1 goes near the board.** Meter P1-6 to K1 closed, P1-5 to K2 closed, K1 to K2 open. If these are crossed, D2 gets 5 V and is damaged, and TP5 will not show it.

11. **Close the head. Fit bracket K-3391** and the board beside the head \[15\]. Dress W3 with strain relief, bend radius 12 mm or more.

12. **Mate P1 to J1, then J2 and J3. Only now apply power,** lasers off, head covered.

13. **Read TP5, J1-6, TP1 and TP2** against section 8. Power off at once if TP5 is above 0.6 V or TP2 is below −35 mV.

14. **Set the lasers** to 45 mW (1,550 nm) and 15 mW (2,050 nm). Run K, N and W targets. Record and close out.

#### 8. Malia: what a good modified board reads

Dark, 25 °C, head and harness connected, head covered, lasers off.

| **Point**    | **Reading**                    | **Expected**        | **Pass**         | **Rev D, for comparison** |
|--------------|--------------------------------|---------------------|------------------|---------------------------|
| TP5          | D2 bias                        | +0.497 V            | 0.482 to 0.512 V | 1.996 V                   |
| J1-6         | D1 bias                        | +5.0 V              | 4.85 to 5.10 V   | not connected             |
| **TP1**      | DC level                       | **+0.28 V**         | +0.14 to +0.54 V | 0.000 V                   |
| **TP2**      | DC level                       | **−16 mV**          | −35 to −5 mV     | −153 mV                   |
| **TP3, TP4** | DC level, clamp running        | **0 mV**            | −20 to +20 mV    | 0 mV                      |
| **TP1**      | Noise density, 100 kHz / 1 MHz | **41 / 47 nV/√Hz**  | 33–49 / 38–56    | 65 / 675                  |
| **TP2**      | Noise density, 100 kHz / 1 MHz | **51 / 249 nV/√Hz** | 40–61 / 199–298  | 120 / 1,027               |
| **TP3**      | Noise in the ADC record, ch 1  | **153 µV rms**      | 128 to 171       | 692                       |
| **TP4**      | Noise in the ADC record, ch 2  | **432 µV rms**      | 364 to 485       | 948                       |

At the upper noise limit a board still meets the black limits when hot (50.5 and 45.2 dB). Below the lower limit, suspect lost bandwidth. The ±20 mV, the ±20% on density and the low end of TP1 are my judgement. Please tighten them once ten boards are through.

**What to do differently:**

- **Do not pull J1 with power on, and do not run the board with J1 open.** U1 needs a noise gain of at least 12. The photodiode and harness provide it: 80 with them, 4.6 without. With J1 open channel 1 will oscillate, and the reading means nothing.

- **Take the noise floor with the harness on** and the head covered. If you need a board-only figure, power off and fit a dummy plug: 360 pF from J1-1 to J1-2 and 110 pF from J1-3 to J1-4.

- **+0.28 V at TP1 is normal.** It is U1’s bias current, and the clamp removes it. Rev D read zero there, so the change looks odd but is not a fault.

- **Then shutter, K, N, W as usual,** at 45 and 15 mW. Expect 51.5, 67.0 and 70.6 dB on channel 1, and 46.3, 60.0 and 69.2 dB on channel 2.

- **On the first board only,** also repeat the LED step (2.27 MHz and 3%, 1.49 MHz and 5%), and look inside the head for the bypass capacitor of section 1.

#### 9. What could still move these numbers

- **Channel 1 clamp margin is 9%** with the highest bias current U-1192 can have. A first board above 0.54 V at TP1 stops the release.

- **Dark current above 45 °C is extrapolated.** The fleet log follows the same line to 54.1 °C.

- **The board will run at head temperature.** The APL-02 extract gives no operating range for the op amps. Components should confirm 60 °C or better.

- **Not done yet:** ECN numbers for the board, harness and head drawing, and harness drawing W3-2206 Rev D.
