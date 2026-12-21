# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KR2\_RevC\_rework\_calcs.xlsx

[Open the file](output/KR2_RevC_rework_calcs.xlsx) · Excel workbook, 915 KB

**Sheet: Summary**

| KR-2 Rev C front end: rework calculations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change the yellow cells on Inputs and watch this page. Goes with the report of 12 June 2026. |   |   |   |   |   |   |
| Now set: R3 / R5 / R31 / SYNC | 10.0M / 1.50k / 59.0k / 500.000 kHz |   |   |   |   |   |
| Spec line | Limit | As built | Rework, expected | Rework, worst | Rework meets? | Note |
| 4.1 Self-noise at 20 Hz (dB re 1 uPa2/Hz) | 47 | 50.8971 | 45.2503 | 45.7104 | OK | With PT-38; worst = worst element in our lot, 28 C, 1 % parts |
| 4.1 Self-noise at 100 Hz (dB re 1 uPa2/Hz) | 32 | 38.3314 | 35.2031 | 35.6185 | NO | Best the pads can do at 100 Hz is on the Noise sheet. Needs a deviation. |
| 4.1 Self-noise at 1 kHz (dB re 1 uPa2/Hz) | 31 | 29.7657 | 29.9594 | 30.2269 | OK | With PT-38; worst = worst element in our lot, 28 C, 1 % parts |
| 4.1 Self-noise at 10 kHz (dB re 1 uPa2/Hz) | 30 | 28.8653 | 29.2873 | 29.5166 | OK | With PT-38; worst = worst element in our lot, 28 C, 1 % parts |
| 4.2 Lines, 20 Hz to 40 kHz (dB re 1 uPa rms) | 45 | 55.9401 | none | none | OK | Tests that no SYNC harmonic to the 60th lands in band, that R31 sets the free-run 10 % below SYNC, and that a +8 % unit still locks |
| 4.3 Overload: margin at U1 with 12 kPa wave (dB) | 0 | 7.1344 | 1.9008 | 1.365 | OK | 170 dB peak on top of the worst wave in section 3 |
| 4.3 Overload: margin at the ADC (dB) | 0 | 6.6148 | 7.6883 | 7.1206 | OK |   |
| 4.4 Response at 20 Hz re 1 kHz (dB) | +0.5 / -1.0 | -0.5723 | -0.0646 | -0.0646 | OK | Electronics only |
| 4.4 Response at 40 kHz re 1 kHz (dB) | +0.5 / -1.0 | -0.13 | -0.13 | -0.13 | OK | Electronics only; element curve to come from Pali |
| 4.5 Endurance (days) | 120 | 130.663 | 126.157 | 125.779 | OK | Worst column is the 512 kHz measurement on SN09 |
| 4.6 Header error at 1 kHz, shop default (dB) | +/- 1 | -0.0431 | -0.0278 | 0.6547 | OK | Worst = shop default on the worst element, all tolerances against us. If -174.0 is left in, the error is on the Calibration sheet |
| Sheets |   |   |   |   |   |   |
| Inputs | Part values, clock setting, data sheet and spec figures |   |   |   |   |   |
| Noise | Budget source by source |   |   |   |   |   |
| Curves | Noise against frequency, with chart |   |   |   |   |   |
| Model vs bench | The noise model against runs R01 to R04 and R07 |   |   |   |   |   |
| Overload | Waves plus 170 dB |   |   |   |   |   |
| R3-R5 choice | Every R3 and R5 in the drawer |   |   |   |   |   |
| Response | 4.4 |   |   |   |   |   |
| Whistle by board | Harmonic sum for all twelve boards |   |   |   |   |   |
| Line level | Level of the whistle from the PSDs |   |   |   |   |   |
| Buck clock | SYNC frequency and R31 |   |   |   |   |   |
| Endurance | 4.5 |   |   |   |   |   |
| Calibration | 4.6 and the header value for each element |   |   |   |   |   |
| Sea noise margin | Recorder noise against the May trial |   |   |   |   |   |
| May waves | Trial wave records through each R3 |   |   |   |   |   |
| Bench checks | Expected readings for the rework sheet |   |   |   |   |   |
| PSD data | Malia's export, unchanged |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow cells are the ones to play with. Blue figures are typed in from the source named; everything else in the workbook is calculated. |   |   |   |   |   |
| Part on the board | As built | SN07 trial | Rework | Unit | Where from / what it does |
| R3 input bias resistor | 2200000 | 100000000 | 10000000 | ohm | Schematic sheet 1; bench log R07; drawer |
| R4 gain leg | 221 | 221 | 221 | ohm | Schematic sheet 1. Not changed |
| R5 feedback | 2000 | 2000 | 1500 | ohm | Schematic sheet 1; drawer. U1 gain = 1 + R5/R4 |
| R31 buck RT | 49.9 | 49.9 | 59 | kohm | Schematic sheet 2; drawer. Free-running kHz = 25450 / R31 |
| SYS\_SENS\_DB in firmware | -174 | -174 | -176.2 | dBFS re 1 uPa | Zachary 2 June. Rework column is the shop default; use the per-element figure on the Calibration sheet |
| Buck clock after rework |   |   |   |   |   |
| Setting | Value |   |   | Unit | Where from / what it does |
| Timer source (1 = core clock from Y1, 2 = MCLK on PA12 from Y2) | 1 |   |   |   | Zachary 2 June. Source 2 is about half a day of firmware |
| Timer divider (whole number) | 128 |   |   |   | 64 MHz / 128 = 500.000 kHz. Zachary has 125 running now; MCLK/24 = 512 kHz with source 2 |
| Constants and data |   |   |   |   |   |
| Item | Value |   |   | Unit | Source |
| Boltzmann constant | 0 |   |   | J/K | CODATA |
| Temperature, nominal | 25 |   |   | C | Bench log, all noise runs |
| Temperature, warm end in the water | 28 |   |   | C | Spec section 3 |
| PT-38 sensitivity, nominal | -194 |   |   | dB re 1 V/uPa | PT-38 sheet |
| PT-38 sensitivity, highest in our lot | -193.8 |   |   | dB re 1 V/uPa | Lot calibration, s/n 1150 |
| PT-38 sensitivity, lowest in our lot | -194.2 |   |   | dB re 1 V/uPa | Lot calibration, s/n 1144 |
| PT-38 capacitance, nominal | 10.2 |   |   | nF | PT-38 sheet |
| PT-38 capacitance, highest in our lot | 10.4 |   |   | nF | Lot calibration, s/n 1150 |
| PT-38 capacitance, lowest in our lot | 10 |   |   | nF | Lot calibration, s/n 1144, 1148 |
| PT-38 tan delta, nominal | 0.018 |   |   |   | PT-38 sheet; little changed 10 Hz to 10 kHz |
| PT-38 tan delta, highest in our lot | 0.019 |   |   |   | Lot calibration, s/n 1142, 1152 |
| Dummy hydrophone capacitance | 10 |   |   | nF | Bench log. C0G, so no loss to speak of |
| R1 series resistor | 100 |   |   | ohm | Schematic sheet 1 |
| R12 bias after C12 | 100000 |   |   | ohm | Schematic sheet 1 |
| C12 coupling capacitor | 1 |   |   | uF | Schematic sheet 1 |
| Resistor tolerance | 0.01 |   |   |   | Schematic note 1 |
| U1 voltage noise, white part | 4.5 |   |   | nV/rtHz | CA8610 sheet. en = 4.5 x sqrt(1 + 60/f) gives 9.0, 5.7, 4.6, 4.5 at 20, 100, 1k, 10k, as tabled |
| U1 voltage noise, 1/f corner of en squared | 60 |   |   | Hz | Fitted to the same table; checks against run R01 |
| U1 current noise | 3 |   |   | fA/rtHz | CA8610 sheet |
| U1 bias current plus D1 leakage | 30 |   |   | pA | CA8610 max 25 pA at 25 C + D1 5 pA |
| U1 offset voltage, max | 0.8 |   |   | mV | CA8610 sheet |
| U1 output headroom, max | 0.2 |   |   | V from rail | CA8610 sheet, with 2 kohm load to mid-supply |
| Supply AVDD | 5 |   |   | V | Schematic |
| U2 gain | 2 |   |   | V/V | CA4940 sheet |
| U2 output noise | 26 |   |   | nV/rtHz | CA4940 sheet |
| U3 noise, inputs at VCM | 36 |   |   | nV/rtHz | TA5388 sheet; checks against run R05 |
| U3 full scale | 2 |   |   | Vrms diff | TA5388 sheet |
| U3 digital high-pass corner | 1 |   |   | Hz | TA5388 sheet |
| ADC modulator sampling rate | 6144 |   |   | kHz | TA5388 sheet: 64 x 96 kHz, and 128 x 48 kHz, the same for both |
| Wave pressure, peak | 12 |   |   | kPa | Spec section 3 |
| Shortest wave period | 9 |   |   | s | Spec section 3 (9 to 18 s; 9 s is the worst) |
| Acoustic overload level | 170 |   |   | dB re 1 uPa peak | Spec 4.3 |
| Y1 tolerance | 30 |   |   | ppm | Schematic sheet 2 |
| Y2 tolerance | 25 |   |   | ppm | Schematic sheet 2 |
| Core clock | 64000 |   |   | kHz | Schematic sheet 2 note 2 |
| MCLK | 12288 |   |   | kHz | Schematic sheet 2 |
| RT constant | 25450 |   |   | kHz x kohm | RP4012 sheet |
| Buck oscillator accuracy, +/- | 0.08 |   |   |   | RP4012 sheet, all units |

**Sheet: Noise**

| Self-noise budget with the PT-38 fitted (spec 4.1) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each source as a voltage squared at the open-circuit hydrophone, nV2/Hz. Referred to pressure through the element sensitivity. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Freq (Hz) | R3 (ohm) | R4 (ohm) | R5 (ohm) | Source C (nF) | tan delta | Temp (C) | Sens. (dB re 1 V/uPa) | U1 gain | Input corner (Hz) | \|H\|2 at U1 input | R3 noise | Element loss noise | U1 voltage noise | U1 current noise |
| As built, PT-38 | 20 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 0.8883 | 4555.49 | 231.228 | 91.1864 | 5.478 |
| As built, PT-38 | 100 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 0.995 | 182.22 | 46.2456 | 32.563 | 0.2191 |
| As built, PT-38 | 1000 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 0.9999 | 1.8222 | 4.6246 | 21.4661 | 0.0022 |
| As built, PT-38 | 10000 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 1 | 0.0182 | 0.4625 | 20.3715 | 0 |
| SN07 trial (100M), PT-38 | 20 | 100000000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 0.156 | 0.9999 | 100.221 | 231.228 | 81.0049 | 5.478 |
| SN07 trial (100M), PT-38 | 100 | 100000000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 0.156 | 1 | 4.0088 | 46.2456 | 32.4001 | 0.2191 |
| SN07 trial (100M), PT-38 | 1000 | 100000000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 0.156 | 1 | 0.0401 | 4.6246 | 21.465 | 0.0022 |
| SN07 trial (100M), PT-38 | 10000 | 100000000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 0.156 | 1 | 0.0004 | 0.4625 | 20.3715 | 0 |
| REWORK, PT-38, expected | 20 | 10000000 | 221 | 1500 | 10.2 | 0.018 | 25 | -194 | 7.7873 | 1.5603 | 0.994 | 1002.21 | 231.228 | 81.493 | 5.478 |
| REWORK, PT-38, expected | 100 | 10000000 | 221 | 1500 | 10.2 | 0.018 | 25 | -194 | 7.7873 | 1.5603 | 0.9998 | 40.0883 | 46.2456 | 32.4079 | 0.2191 |
| REWORK, PT-38, expected | 1000 | 10000000 | 221 | 1500 | 10.2 | 0.018 | 25 | -194 | 7.7873 | 1.5603 | 1 | 0.4009 | 4.6246 | 21.4651 | 0.0022 |
| REWORK, PT-38, expected | 10000 | 10000000 | 221 | 1500 | 10.2 | 0.018 | 25 | -194 | 7.7873 | 1.5603 | 1 | 0.004 | 0.4625 | 20.3715 | 0 |
| REWORK, worst element in lot, 28 C, 1 % parts | 20 | 9900000 | 221 | 1485 | 10 | 0.019 | 28 | -194.2 | 7.7195 | 1.6076 | 0.9936 | 1063.83 | 251.461 | 81.5234 | 5.6993 |
| REWORK, worst element in lot, 28 C, 1 % parts | 100 | 9900000 | 221 | 1485 | 10 | 0.019 | 28 | -194.2 | 7.7195 | 1.6076 | 0.9997 | 42.5531 | 50.2921 | 32.4084 | 0.228 |
| REWORK, worst element in lot, 28 C, 1 % parts | 1000 | 9900000 | 221 | 1485 | 10 | 0.019 | 28 | -194.2 | 7.7195 | 1.6076 | 1 | 0.4255 | 5.0292 | 21.4651 | 0.0023 |
| REWORK, worst element in lot, 28 C, 1 % parts | 10000 | 9900000 | 221 | 1485 | 10 | 0.019 | 28 | -194.2 | 7.7195 | 1.6076 | 1 | 0.0043 | 0.5029 | 20.3715 | 0 |
| Can any part on the board get 100 Hz under 32 dB? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Freq (Hz) | R3 (ohm) | R4 (ohm) | R5 (ohm) | Source C (nF) | tan delta | Temp (C) | Sens. (dB re 1 V/uPa) | U1 gain | Input corner (Hz) | \|H\|2 at U1 input | R3 noise | Element loss noise | U1 voltage noise | U1 current noise |
| R3 infinite, gain as built: best the pads can do | 100 | 1000000000000000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 0 | 1 | 0 | 46.2456 | 32.4 | 0.2191 |
| Element loss + U1 voltage noise alone |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Curves**

| Curves for the charts |   |   |   |   |
|---|---|---|---|---|
| Same equations as the Noise sheet, at more frequencies. Pressure units, PT-38 fitted. |   |   |   |   |
| Freq (Hz) | As built | SN07 trial (100M) | Rework | Spec limit |
| 10 | 56.7726 | 44.1589 | 50.6767 |   |
| 12.5 | 54.8688 | 42.8541 | 48.8891 |   |
| 16 | 52.7752 | 41.4846 | 46.9534 |   |
| 20 | 50.8971 | 40.3128 | 45.2503 | 47 |
| 25 | 49.0366 | 39.2029 | 43.6006 |   |
| 31.5 | 47.1336 | 38.1177 | 41.9591 |   |
| 40 | 45.1999 | 37.0641 | 40.3473 |   |
| 50 | 43.4335 | 36.1425 | 38.9318 |   |
| 63 | 41.657 | 35.2519 | 37.5697 |   |
| 80 | 39.8936 | 34.4006 | 36.2841 |   |
| 100 | 38.3314 | 33.67 | 35.2031 | 32 |
| 125 | 36.8705 | 33.0026 | 34.2417 |   |
| 160 | 35.3954 | 32.3382 | 33.317 |   |
| 200 | 34.2081 | 31.8039 | 32.602 |   |
| 250 | 33.1715 | 31.3312 | 31.9939 |   |
| 315 | 32.2605 | 30.9037 | 31.4663 |   |
| 400 | 31.487 | 30.5242 | 31.0171 |   |
| 500 | 30.9053 | 30.2225 | 30.6736 |   |
| 630 | 30.4271 | 29.9583 | 30.3832 |   |
| 800 | 30.043 | 29.7311 | 30.1413 |   |
| 1000 | 29.7657 | 29.5554 | 29.9594 | 31 |
| 1250 | 29.5503 | 29.41 | 29.8124 |   |
| 1600 | 29.3678 | 29.279 | 29.6826 |   |
| 2000 | 29.2415 | 29.1832 | 29.5893 |   |
| 2500 | 29.1432 | 29.1051 | 29.5143 |   |
| 3150 | 29.064 | 29.0396 | 29.4521 |   |
| 4000 | 29.0008 | 28.9855 | 29.4012 |   |
| 5000 | 28.9548 | 28.9449 | 29.3633 |   |
| 6300 | 28.9175 | 28.9112 | 29.332 |   |
| 8000 | 28.8874 | 28.8834 | 29.3064 |   |
| 10000 | 28.8653 | 28.8628 | 29.2873 | 30 |
| 12500 | 28.8478 | 28.8461 | 29.2721 |   |
| 16000 | 28.8326 | 28.8316 | 29.2588 |   |
| 20000 | 28.8218 | 28.8211 | 29.2493 |   |
| 25000 | 28.8132 | 28.8128 | 29.2416 |   |
| 31500 | 28.8061 | 28.8058 | 29.2353 |   |
| 40000 | 28.8003 | 28.8002 | 29.2302 |   |

(1 chart on this sheet)

**Sheet: Model vs bench**

| Does the noise model agree with the bench? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Modelled noise as it appears in the record, against the PSD averaged over a third-octave. Same conversion (element sensitivity and flat 1 kHz gain) on both. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Freq (Hz) | R3 (ohm) | R4 (ohm) | R5 (ohm) | Source C (nF) | tan delta | Temp (C) | Sens. (dB re 1 V/uPa) | U1 gain | Input corner (Hz) | \|H\|2 at U1 input | R3 noise | Element loss noise | U1 voltage noise | U1 current noise |
| R01 shorting plug | 20 |   | 221 | 2000 |   | 0 | 25 | -194 | 10.0498 | 0 | 1 | 0 | 0 | 81 | 0 |
| R01 shorting plug | 100 |   | 221 | 2000 |   | 0 | 25 | -194 | 10.0498 | 0 | 1 | 0 | 0 | 32.4 | 0 |
| R01 shorting plug | 1000 |   | 221 | 2000 |   | 0 | 25 | -194 | 10.0498 | 0 | 1 | 0 | 0 | 21.465 | 0 |
| R01 shorting plug | 10000 |   | 221 | 2000 |   | 0 | 25 | -194 | 10.0498 | 0 | 1 | 0 | 0 | 20.3715 | 0 |
| R02 10.0 nF dummy | 20 | 2200000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 7.2343 | 0.8843 | 4739.53 | 0 | 91.5979 | 5.6993 |
| R02 10.0 nF dummy | 100 | 2200000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 7.2343 | 0.9948 | 189.581 | 0 | 32.5696 | 0.228 |
| R02 10.0 nF dummy | 1000 | 2200000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 7.2343 | 0.9999 | 1.8958 | 0 | 21.4661 | 0.0023 |
| R02 10.0 nF dummy | 10000 | 2200000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 7.2343 | 1 | 0.019 | 0 | 20.3715 | 0 |
| R03 4.7 nF dummy | 20 | 2200000 | 221 | 2000 | 4.7 | 0 | 25 | -194 | 10.0498 | 15.3922 | 0.628 | 21455.6 | 0 | 128.976 | 25.8004 |
| R03 4.7 nF dummy | 100 | 2200000 | 221 | 2000 | 4.7 | 0 | 25 | -194 | 10.0498 | 15.3922 | 0.9769 | 858.223 | 0 | 33.1676 | 1.032 |
| R03 4.7 nF dummy | 1000 | 2200000 | 221 | 2000 | 4.7 | 0 | 25 | -194 | 10.0498 | 15.3922 | 0.9998 | 8.5822 | 0 | 21.4701 | 0.0103 |
| R03 4.7 nF dummy | 10000 | 2200000 | 221 | 2000 | 4.7 | 0 | 25 | -194 | 10.0498 | 15.3922 | 1 | 0.0858 | 0 | 20.3715 | 0.0001 |
| R04 PT-38 s/n 1147 | 20 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 0.8883 | 4555.49 | 231.228 | 91.1864 | 5.478 |
| R04 PT-38 s/n 1147 | 100 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 0.995 | 182.22 | 46.2456 | 32.563 | 0.2191 |
| R04 PT-38 s/n 1147 | 300 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 0.9994 | 20.2466 | 15.4152 | 24.3136 | 0.0243 |
| R04 PT-38 s/n 1147 | 1000 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 0.9999 | 1.8222 | 4.6246 | 21.4661 | 0.0022 |
| R04 PT-38 s/n 1147 | 10000 | 2200000 | 221 | 2000 | 10.2 | 0.018 | 25 | -194 | 10.0498 | 7.0925 | 1 | 0.0182 | 0.4625 | 20.3715 | 0 |
| R07 10.0 nF, R3 = 100M | 20 | 100000000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 0.1592 | 0.9999 | 104.27 | 0 | 81.0051 | 5.6993 |
| R07 10.0 nF, R3 = 100M | 100 | 100000000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 0.1592 | 1 | 4.1708 | 0 | 32.4001 | 0.228 |
| R07 10.0 nF, R3 = 100M | 1000 | 100000000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 0.1592 | 1 | 0.0417 | 0 | 21.465 | 0.0023 |
| R07 10.0 nF, R3 = 100M | 10000 | 100000000 | 221 | 2000 | 10 | 0 | 25 | -194 | 10.0498 | 0.1592 | 1 | 0.0004 | 0 | 20.3715 | 0 |
| Largest difference (dB) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R01: no source, so no R3 or element terms. 100 Hz stays clear of 60 and 120 Hz; the bins round 300 Hz pickup are left out. Third-octave averages at 20 Hz are only two bins wide, so allow a few tenths. Malia's summary has 49.7 and 36.3 at 20 Hz where I read 50.3 and 36.7; nothing turns on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Overload**

| Wave pressure plus a 170 dB signal (spec 4.3 under section 3) |   |   |   |   |   |
|---|---|---|---|---|---|
| Wave and acoustic peaks are added, because they will coincide sooner or later in 120 days. |   |   |   |   |   |
| Quantity | As built | SN07 trial | Rework | Rework, worst | How |
| Element sensitivity (dB re 1 V/uPa) | -194 | -194 | -194 | -193.8 | Worst = most sensitive in the lot |
| Element capacitance (nF) | 10.2 | 10.2 | 10.2 | 10.4 | Worst = largest in the lot (lower corner) |
| R3 (ohm) | 2200000 | 100000000 | 10000000 | 10100000 |   |
| U1 gain | 10.0498 | 10.0498 | 7.7873 | 7.9244 | 1 + R5/R4, down to DC (schematic note 5) |
| Wave voltage, element open-circuit (V peak) | 2.3943 | 2.3943 | 2.3943 | 2.4501 | 12 kPa = 12E9 uPa |
| Input corner (Hz) | 7.0925 | 0.156 | 1.5603 | 1.5152 | R3 with the element capacitance |
| Wave passed at shortest period | 0.0157 | 0.5801 | 0.071 | 0.0731 | First-order high-pass at 1/9 Hz |
| Wave at U1 output TP3 (V peak) | 0.3769 | 13.9575 | 1.3244 | 1.42 |   |
| 170 dB signal at TP3 (V peak) | 0.6341 | 0.6341 | 0.4913 | 0.5116 |   |
| DC offset at TP3 (V) | 0.0087 | 0.0382 | 0.0086 | 0.0087 | Offset and bias current through R3 |
| Total asked of U1 at TP3 (V peak) | 1.0197 | 14.6298 | 1.8243 | 1.9404 |   |
| U1 can swing (V peak about VMID) | 2.3185 | 2.3185 | 2.2706 | 2.2706 | Data sheet limit is for a 2 kohm load. U1 drives R4 + R5, so the limit is scaled for the lighter or heavier load. Measured as built: 2.34 V |
| Margin at U1 (dB) | 7.1344 | -16.0008 | 1.9008 | 1.365 |   |
| Wave left after C12/R12 at TP5 (V peak) | 0.0262 | 0.9721 | 0.0922 | 0.0989 | C12 and R12 help the ADC, not U1 |
| ADC full scale referred to TP3 (V peak) | 1.4142 | 1.4142 | 1.4142 | 1.3859 | Measured 1.41 V. Worst column uses the 1.96 Vrms minimum |
| Margin at the ADC (dB) | 6.6148 | -1.1054 | 7.6883 | 7.1206 |   |
| Verdict | OK | NO: clips | OK | OK |   |
| Wave that alone takes U1 to its limit (kPa peak) | 73.5364 | 1.9605 | 20.4957 | 19.1144 | The May trial saw peaks of 2.1 to 3.3 kPa |
| TP3 total against wave period (12 kPa peak plus 170 dB signal), V peak |   |   |   |   |   |
| Period (s) | As built | SN07 trial | Rework | Rework, worst | U1 limit, rework |
| 9 | 1.0197 | 14.6298 | 1.8243 | 1.9404 | 2.2706 |
| 10 | 0.982 | 13.6559 | 1.6924 | 1.799 | 2.2706 |
| 11 | 0.9512 | 12.7856 | 1.5844 | 1.6832 | 2.2706 |
| 12 | 0.9255 | 12.0079 | 1.4943 | 1.5866 | 2.2706 |
| 13 | 0.9038 | 11.3121 | 1.418 | 1.5048 | 2.2706 |
| 14 | 0.8851 | 10.6879 | 1.3526 | 1.4347 | 2.2706 |
| 15 | 0.869 | 10.1263 | 1.2958 | 1.3738 | 2.2706 |
| 16 | 0.8548 | 9.6195 | 1.2462 | 1.3206 | 2.2706 |
| 17 | 0.8424 | 9.1604 | 1.2023 | 1.2736 | 2.2706 |
| 18 | 0.8313 | 8.7433 | 1.1634 | 1.2318 | 2.2706 |

(1 chart on this sheet)

**Sheet: R3-R5 choice**

| Every R3 and R5 in the drawer against the spec |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Noise is the worst element in the lot at 28 C; overload is the most sensitive element with 1 % parts. R4 stays at the Rework value. 100 Hz is shown apart because nothing meets it. |   |   |   |   |   |   |   |   |   |   |   |   |
| R3 (Mohm) | R5 (ohm) | U1 gain | 20 Hz (limit 47) | 1 kHz (limit 31) | 10 kHz (limit 30) | 100 Hz (limit 32) | TP3 peak (V) | U1 limit (V) | Overload margin (dB) | Noise meets 20, 1k, 10k | Overload meets | Both |
| 2.2 | 2000 | 10.0498 | 51.3566 | 30.0402 | 29.0903 | 38.7715 | 1.074 | 2.3185 | 6.6843 | NO | OK | NO |
| 2.2 | 1740 | 8.8733 | 51.358 | 30.1909 | 29.277 | 38.7921 | 0.948 | 2.2963 | 7.6847 | NO | OK | NO |
| 2.2 | 1500 | 7.7873 | 51.3597 | 30.3876 | 29.5186 | 38.8199 | 0.8317 | 2.2706 | 8.7233 | NO | OK | NO |
| 2.2 | 1210 | 6.4751 | 51.3632 | 30.7474 | 29.9542 | 38.8737 | 0.6912 | 2.2291 | 10.1705 | NO | OK | NO |
| 2.2 | 1000 | 5.5249 | 51.3674 | 31.1478 | 30.4305 | 38.9382 | 0.5895 | 2.1883 | 11.3932 | NO | OK | NO |
| 4.7 | 2000 | 10.0498 | 48.3736 | 29.922 | 29.0888 | 36.8352 | 1.5339 | 2.3185 | 3.5881 | NO | OK | NO |
| 4.7 | 1740 | 8.8733 | 48.376 | 30.0768 | 29.2756 | 36.8673 | 1.354 | 2.2963 | 4.5886 | NO | OK | NO |
| 4.7 | 1500 | 7.7873 | 48.3792 | 30.2786 | 29.5172 | 36.9104 | 1.1879 | 2.2706 | 5.6271 | NO | OK | NO |
| 4.7 | 1210 | 6.4751 | 48.3854 | 30.6472 | 29.953 | 36.9933 | 0.9872 | 2.2291 | 7.0743 | NO | OK | NO |
| 4.7 | 1000 | 5.5249 | 48.393 | 31.0565 | 30.4294 | 37.0919 | 0.8419 | 2.1883 | 8.297 | NO | OK | NO |
| 10 | 2000 | 10.0498 | 45.7003 | 29.8658 | 29.0881 | 35.5171 | 2.5055 | 2.3185 | -0.674 | OK | NO | NO |
| 10 | 1740 | 8.8733 | 45.7045 | 30.0226 | 29.275 | 35.5604 | 2.2116 | 2.2963 | 0.3265 | OK | OK | OK |
| 10 | 1500 | 7.7873 | 45.7104 | 30.2269 | 29.5166 | 35.6185 | 1.9404 | 2.2706 | 1.365 | OK | OK | OK |
| 10 | 1210 | 6.4751 | 45.7217 | 30.5997 | 29.9524 | 35.7297 | 1.6126 | 2.2291 | 2.8123 | OK | OK | OK |
| 10 | 1000 | 5.5249 | 45.7354 | 31.0132 | 30.4289 | 35.861 | 1.3752 | 2.1883 | 4.0349 | NO | OK | NO |
| 22 | 2000 | 10.0498 | 43.4006 | 29.8384 | 29.0878 | 34.7003 | 4.6687 | 2.3185 | -6.08 | OK | NO | NO |
| 22 | 1740 | 8.8733 | 43.4079 | 29.9961 | 29.2747 | 34.7524 | 4.1211 | 2.2963 | -5.0795 | OK | NO | NO |
| 22 | 1500 | 7.7873 | 43.4177 | 30.2016 | 29.5163 | 34.8223 | 3.6156 | 2.2706 | -4.041 | OK | NO | NO |
| 22 | 1210 | 6.4751 | 43.4367 | 30.5765 | 29.9522 | 34.9555 | 3.0048 | 2.2291 | -2.5937 | OK | NO | NO |
| 22 | 1000 | 5.5249 | 43.4598 | 30.9922 | 30.4287 | 35.112 | 2.5625 | 2.1883 | -1.371 | NO | NO | NO |
| 47 | 2000 | 10.0498 | 41.7935 | 29.8261 | 29.0877 | 34.2825 | 8.8527 | 2.3185 | -11.6375 | OK | NO | NO |
| 47 | 1740 | 8.8733 | 41.804 | 29.9843 | 29.2745 | 34.3399 | 7.8143 | 2.2963 | -10.6371 | OK | NO | NO |
| 47 | 1500 | 7.7873 | 41.8181 | 30.1904 | 29.5162 | 34.4167 | 6.8558 | 2.2706 | -9.5985 | OK | NO | NO |
| 47 | 1210 | 6.4751 | 41.8456 | 30.5662 | 29.952 | 34.5627 | 5.6976 | 2.2291 | -8.1513 | OK | NO | NO |
| 47 | 1000 | 5.5249 | 41.8788 | 30.9828 | 30.4286 | 34.7337 | 4.8589 | 2.1883 | -6.9286 | NO | NO | NO |
| 100 | 2000 | 10.0498 | 40.7762 | 29.8204 | 29.0876 | 34.0731 | 15.5256 | 2.3185 | -16.517 | OK | NO | NO |
| 100 | 1740 | 8.8733 | 40.7895 | 29.9788 | 29.2745 | 34.1333 | 13.7045 | 2.2963 | -15.5165 | OK | NO | NO |
| 100 | 1500 | 7.7873 | 40.8073 | 30.1852 | 29.5161 | 34.2138 | 12.0235 | 2.2706 | -14.478 | OK | NO | NO |
| 100 | 1210 | 6.4751 | 40.842 | 30.5614 | 29.952 | 34.3666 | 9.9923 | 2.2291 | -13.0307 | OK | NO | NO |
| 100 | 1000 | 5.5249 | 40.8837 | 30.9784 | 30.4285 | 34.5453 | 8.5214 | 2.1883 | -11.8081 | NO | NO | NO |

**Sheet: Response**

| Frequency response (spec 4.4: +0.5 / -1.0 dB of 1 kHz, 20 Hz to 40 kHz) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Electronics only. Above 1 kHz I use what Malia measured on SN04, since the parts that shape it are not changing. |   |   |   |   |   |   |   |   |
| Freq (Hz) | SN04 measured (dBFS) | SN07 measured (dBFS) | SN04 re 1 kHz (dB) | As built, model (dB) | SN07 re 1 kHz (dB) | SN07 trial, model (dB) | Rework with PT-38 (dB) | Meets? |
| 5 | -25.28 | -20.43 | -5.31 | -5.4939 | -0.47 | -0.5939 | -0.9931 | - |
| 10 | -21.9 | -20.07 | -1.93 | -1.9799 | -0.11 | -0.153 | -0.2563 | - |
| 20 | -20.52 | -20.02 | -0.55 | -0.5723 | -0.06 | -0.0385 | -0.0646 | OK |
| 50 | -20.06 | -19.98 | -0.09 | -0.0961 | -0.02 | -0.0062 | -0.0104 | OK |
| 100 | -20 | -19.94 | -0.03 | -0.0242 | 0.02 | -0.0015 | -0.0026 | OK |
| 1000 | -19.97 | -19.96 | 0 | -0.0002 | 0 | -0 | -0 | OK |
| 10000 | -19.95 | -19.98 | 0.02 | 0.02 | -0.02 | 0.02 | 0.02 | OK |
| 20000 | -20 | -19.99 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | OK |
| 40000 | -20.1 | -20.13 | -0.13 | -0.13 | -0.17 | -0.13 | -0.13 | OK |
| The PT-38 sheet holds sensitivity to +/-1 dB from quasi-static to 40 kHz, and the lot calibration is at 1 kHz only. So this shows 4.4 for the electronics, not for the element at the top end. |   |   |   |   |   |   |   |   |

**Sheet: Whistle by board**

| Where the whistle comes from |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Line in record = distance from the nearest buck harmonic to the 6.144 MHz modulator rate. The 48 kHz edge of the record hides the rest. |   |   |   |   |   |   |   |   |   |   |   |
| Board | Buck at TP7 (kHz) | Nearest harmonic | Predicted line (kHz) | Line seen (kHz) | Pred. - seen (kHz) | In the record? | Peak (dBFS/Hz) | Line level, est. (dB re 1 uPa rms) | 512 kHz below or above free-run (%) | Free-run with new R31, est. (kHz) | Below the new SYNC (%) |
| SN01 | 509.86 | 12 | 25.68 | 25.68 | 0 | yes | -133.1 | 55.3827 | 0.4197 | 431.221 | 13.7559 |
| SN02 | 505.92 | 12 | 72.96 | none seen | - | no, filtered out | - | - | 1.2018 | 427.888 | 14.4223 |
| SN03 | 511.37 | 12 | 7.56 | 7.52 | 0.04 | yes | -132.4 | 56.0827 | 0.1232 | 432.498 | 13.5005 |
| SN04 | 510.62 | 12 | 16.56 | 16.51 | 0.05 | yes | -132.8 | 55.6827 | 0.2703 | 431.863 | 13.6273 |
| SN05 | 507.21 | 12 | 57.48 | none seen | - | no, filtered out | - | - | 0.9444 | 428.979 | 14.2041 |
| SN06 | 514.48 | 12 | 29.76 | 29.74 | 0.02 | yes | -133.3 | 55.1827 | -0.482 | 435.128 | 12.9744 |
| SN07 | 513.15 | 12 | 13.8 | 13.82 | -0.02 | yes | -131.7 | 56.7827 | -0.2241 | 434.003 | 13.1994 |
| SN08 | 510.03 | 12 | 23.64 | 23.66 | -0.02 | yes | -132.6 | 55.8827 | 0.3863 | 431.364 | 13.7271 |
| SN09 | 508.9 | 12 | 37.2 | 37.15 | 0.05 | yes | -133 | 55.4827 | 0.6092 | 430.409 | 13.9183 |
| SN10 | 512.21 | 12 | 2.52 | 2.55 | -0.03 | yes | -132.2 | 56.2827 | -0.041 | 433.208 | 13.3584 |
| SN11 | 504.32 | 12 | 92.16 | none seen | - | no, filtered out | - | - | 1.5228 | 426.535 | 14.693 |
| SN12 | 506.77 | 12 | 62.76 | none seen | - | no, filtered out | - | - | 1.032 | 428.607 | 14.2786 |
| Highest | 514.48 |   |   |   |   |   |   |   | -0.482 | 435.128 | 12.9744 |
| To lock, SYNC must be faster than the free-running oscillator, and the data sheet wants 10 % between them. As built, SN06, SN07 and SN10 run faster than 512 kHz, so they ignore it. The R33 pad on SN07 is not at fault. |   |   |   |   |   |   |   |   |   |   |   |
| Against temperature and sample rate |   |   |   |   |   |   |   |   |   |   |   |
| Board | Buck at TP7 (kHz) | Nearest harmonic | Predicted line (kHz) | Line seen (kHz) | Pred. - seen (kHz) | Chamber (C) | fs (kHz) |   |   |   |   |
| SN04 | 511.13 | 12 | 10.44 | 10.39 | 0.05 | 15 | 96 |   |   |   |   |
| SN04 | 510.88 | 12 | 13.44 | 13.37 | 0.07 | 20 | 96 |   |   |   |   |
| SN04 | 510.62 | 12 | 16.56 | 16.55 | 0.01 | 25 | 96 |   |   |   |   |
| SN04 | 510.36 | 12 | 19.68 | 19.63 | 0.05 | 30 | 96 |   |   |   |   |
| SN04 | 510.11 | 12 | 22.68 | 22.69 | -0.01 | 35 | 96 |   |   |   |   |
| SN04 | 510.62 | 12 | 16.56 | 16.57 | -0.01 | 25 | 48 |   |   |   |   |

(1 chart on this sheet)

**Sheet: Line level**

| How loud is the line itself? (spec 4.2: 45 dB re 1 uPa rms) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sum (PSD - floor) x bin width over the line. The PSD peak alone reads low because the line is smeared over some 60 Hz. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Line at (Hz) | Sum from (Hz) | Sum to (Hz) | Floor from (Hz) | Floor to (Hz) | Floor (dBFS/Hz) | Peak (dBFS/Hz) | Line, rms (dBFS) | Line rms minus PSD peak (dB) | Line (dB re 1 uPa rms) | Meets 45? |
| R01 | 16540 | 16440 | 16640 | 16140 | 16420 | -145.21 | -132.41 | -118.062 | 14.3482 | 55.8951 | NO |
| R02 | 16560 | 16460 | 16660 | 16160 | 16440 | -145.162 | -132.52 | -118.017 | 14.5033 | 55.9401 | NO |
| R03 | 16590 | 16490 | 16690 | 16190 | 16470 | -145.168 | -132.29 | -117.893 | 14.3974 | 56.0643 | NO |
| R04 | 16480 | 16380 | 16580 | 16080 | 16360 | -145.141 | -132.59 | -118.156 | 14.434 | 55.8009 | NO |
| R05 | 16610 | 16510 | 16710 | 16210 | 16490 | -154.864 | -132.96 | -118.139 | 14.8208 | 55.8177 | NO |
| R07 | 13800 | 13700 | 13900 | 13400 | 13680 | -145.165 | -131.64 | -116.989 | 14.6514 | 56.9683 | NO |
| R06 | 16560 | 16460 | 16660 | 16160 | 16440 | -145.178 | -144.45 | -143.481 | 0.9693 | 30.4761 | OK |
| R08 | 130 | 124 | 136 | 138 | 158 | -138.812 | -126.34 | -118.784 | 7.5557 | 55.1726 | NO |
| Average of the six runs with the whistle, for use with the survey peaks |   |   |   |   |   |   |   |   | 14.5259 |   |   |
| R06 is the linear supply: nothing there but the scatter of the floor, about 33 dB. That is as low as this PSD can prove a line absent. R08 is the 512 kHz generator: the line has moved to 130 Hz at the same height. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Buck clock**

| Choice of buck clock |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Set the source and divider on Inputs. A harmonic is trouble if it lands between 20 Hz and 40 kHz once the modulator has sampled it. |   |   |   |   |   |   |   |
| SYNC frequency (kHz) | 500 |   |   |   |   |   |   |
| Clock mismatch, worst (ppm) | 55 |   |   |   |   |   |   |
| Nearest harmonic to 6.144 MHz | 12 |   |   |   |   |   |   |
| It lands at (kHz) | 144 |   |   |   |   |   |   |
| plus or minus (kHz) | 0.33 |   |   |   |   |   |   |
| Harmonics 1 to 60 landing in 20 Hz-40 kHz | 0 |   |   |   |   |   |   |
| Verdict | OK: none in band |   |   |   |   |   |   |
| Options side by side |   |   |   |   |   |   |   |
| Option | SYNC (kHz) | Nearest harmonic | Lands at (kHz) | +/- (kHz) | Clean? |   |   |
| Core / 125 (Zachary now) | 512 | 12 | 0 | 0.3379 | NO: 0 to 338 Hz |   |   |
| MCLK / 24 (PA12) | 512 | 12 | 0 | 0 | OK: at DC, always |   |   |
| Core / 128 (chosen) | 500 | 12 | 144 | 0.33 | OK |   |   |
| Core / 127 | 503.937 | 12 | 96.7559 | 0.3326 | OK |   |   |
| Core / 120 | 533.333 | 12 | 256 | 0.352 | OK |   |   |
| Core/120 is clean at the first modulator image but its 23rd harmonic lands 21 kHz from twice the modulator rate. Set divider 120 above to see it in the table below. |   |   |   |   |   |   |   |
| R31 from the drawer, against the SYNC set above |   |   |   |   |   |   |   |
| R31 (kohm) | Free-run, nominal (kHz) | +8 % unit (kHz) | -8 % unit (kHz) | Nominal below SYNC (%) | +8 % unit below SYNC (%) | Our fastest board (kHz) | Verdict |
| 49.9 | 510.02 | 550.822 | 469.218 | -2.004 | -10.1643 | 514.48 | NO: under 10 % below |
| 52.3 | 486.616 | 525.545 | 447.686 | 2.6769 | -5.109 | 490.871 | NO: under 10 % below |
| 56.2 | 452.847 | 489.075 | 416.619 | 9.4306 | 2.1851 | 456.807 | NO: under 10 % below |
| 59 | 431.356 | 465.864 | 396.848 | 13.7288 | 6.8271 | 435.128 | OK |
| 64.9 | 392.142 | 423.513 | 360.77 | 21.5716 | 15.2974 | 395.571 | OK, but free-run under 400 kHz |
| The 10 % rule in the data sheet is on the programmed (nominal) frequency. L3 is rated for 400 kHz to 1 MHz. 59.0k meets both, and even a +8 % unit still locks. 64.9k is the spare if a board free-runs above 450 kHz. |   |   |   |   |   |   |   |
| Harmonic by harmonic |   |   |   |   |   |   |   |
| Harmonic of SYNC | Frequency (kHz) | Nearest multiple of 6.144 MHz | Lands at (kHz) | In band? |   |   |   |
| 1 | 500 | 0 | 500 | OK |   |   |   |
| 2 | 1000 | 0 | 1000 | OK |   |   |   |
| 3 | 1500 | 0 | 1500 | OK |   |   |   |
| 4 | 2000 | 0 | 2000 | OK |   |   |   |
| 5 | 2500 | 0 | 2500 | OK |   |   |   |
| 6 | 3000 | 0 | 3000 | OK |   |   |   |
| 7 | 3500 | 1 | 2644 | OK |   |   |   |
| 8 | 4000 | 1 | 2144 | OK |   |   |   |
| 9 | 4500 | 1 | 1644 | OK |   |   |   |
| 10 | 5000 | 1 | 1144 | OK |   |   |   |
| 11 | 5500 | 1 | 644 | OK |   |   |   |
| 12 | 6000 | 1 | 144 | OK |   |   |   |
| 13 | 6500 | 1 | 356 | OK |   |   |   |
| 14 | 7000 | 1 | 856 | OK |   |   |   |
| 15 | 7500 | 1 | 1356 | OK |   |   |   |
| 16 | 8000 | 1 | 1856 | OK |   |   |   |
| 17 | 8500 | 1 | 2356 | OK |   |   |   |
| 18 | 9000 | 1 | 2856 | OK |   |   |   |
| 19 | 9500 | 2 | 2788 | OK |   |   |   |
| 20 | 10000 | 2 | 2288 | OK |   |   |   |
| 21 | 10500 | 2 | 1788 | OK |   |   |   |
| 22 | 11000 | 2 | 1288 | OK |   |   |   |
| 23 | 11500 | 2 | 788 | OK |   |   |   |
| 24 | 12000 | 2 | 288 | OK |   |   |   |
| 25 | 12500 | 2 | 212 | OK |   |   |   |
| 26 | 13000 | 2 | 712 | OK |   |   |   |
| 27 | 13500 | 2 | 1212 | OK |   |   |   |
| 28 | 14000 | 2 | 1712 | OK |   |   |   |
| 29 | 14500 | 2 | 2212 | OK |   |   |   |
| 30 | 15000 | 2 | 2712 | OK |   |   |   |
| 31 | 15500 | 3 | 2932 | OK |   |   |   |
| 32 | 16000 | 3 | 2432 | OK |   |   |   |
| 33 | 16500 | 3 | 1932 | OK |   |   |   |

… (27 more rows in the original file)

**Sheet: Endurance**

| Battery life at 96 kHz (spec 4.5: 120 days) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Cells in parallel | 4 | Bench log, 4S4P |   |   |   |   |
| Capacity per cell (Ah) | 19 | Bench log |   |   |   |   |
| House derating | 0.85 | Bench log |   |   |   |   |
| Days required | 120 | Spec 4.5; 1 Nov to 28 Feb is 120 days |   |   |   |   |
| Usable capacity (Ah) | 64.6 |   |   |   |   |   |
| Largest average current allowed (mA) | 22.4306 |   |   |   |   |   |
| Setup | Buck (kHz) | Current at 14.4 V (mA) | Days | Spare days | Meets? | From |
| As built, free-running, R31 49.9k | 510.62 | 20.6 | 130.663 | 10.6634 | OK | SN04 measured |
| 512 kHz on SYNC | 512 | 21.4 | 125.779 | 5.7788 | OK | SN09 measured; pulse skipping is off while a clock is present, hence +0.8 mA |
| R31 = 23.2k, free-running at 1.09 MHz | 1090.6 | 23.7 | 113.572 | -6.4276 | NO | SN05 measured |
| Linear regulator in place of the buck |   | 54.8 | 49.118 | -70.882 | NO | SN05 measured |
| REWORK, synchronised as set on Inputs | 500 | 21.3359 | 126.157 | 6.1569 | OK | 512 kHz figure moved along the measured slope of current with frequency |
| I quote the 512 kHz measurement (21.4 mA) in the report, since no board has been measured at 500 kHz yet. Bench running should be on the supply, not the pack. |   |   |   |   |   |   |

… (5 more sheets in the original file: Calibration, Sea noise margin, May waves, Bench checks, PSD data)

## KR2\_RevC\_rework\_report.docx

[Open the file](output/KR2_RevC_rework_report.docx) · Word document, 552 KB

**To:** Teresa Sorensen **From:** Jesse Evans **Date:** 12 June 2026

**Release the rework for Monday, SN04 first.** It is four parts and two firmware settings per board, all from the drawer. I expect a reworked recorder to meet every line of Section 4 except one: self-noise at 100 Hz, where I expect 35.2 dB against a limit of 32 (38.3 as built). Line 4.4 I can show for the electronics only. Nothing we can fit gets 100 Hz under 32 dB, because too much of the noise comes from the PT-38 element and U1. We need a written deviation from Grace, and I recommend asking for 36 dB at that one point.

- **The low end** is thermal noise from R3. At 2.20M it is too small for a 10 nF hydrophone.

- **The whistle** is the 12th harmonic of the buck regulator landing next to the 6.144 MHz rate at which the ADC samples. Where it falls depends only on each board’s buck frequency. It is not assembly.

- **Malia’s 100M** fixes the noise but lets the winter swell through, and U1 would be against its rails about half the time in the sea the spec describes. **Zachary’s 512 kHz** moves the whistle down to somewhere under 340 Hz, in the fish and humpback bands. Each had hold of the right part. Both need a different value.

**Table 1.** The change, every board

| **Item**    | **From**           | **To**                   | **What it does**                                                               |
|-------------|--------------------|--------------------------|--------------------------------------------------------------------------------|
| R3          | 2.20M (SN07: 100M) | **10.0M**                | Cuts the low-end noise, and still blocks most of the swell                     |
| R5          | 2.00k              | **1.50k**                | U1 gain 10.05 to 7.79, so U1 has room for what swell is left                   |
| R31         | 49.9k              | **59.0k**                | Buck free-runs near 431 kHz, slow enough to lock to SYNC                       |
| R33         | not fitted         | **0 Ω**                  | Connects PA8 to SYNC                                                           |
| PA8 timer   | core clock ÷ 125   | **core clock ÷ 128**     | 500.000 kHz. Nearest harmonic lands 144 kHz away and the ADC filter removes it |
| SYS_SENS_DB | −174.0             | **−176.2** (or per unit) | Follows the gain change. Left alone, every file would be 2.2 dB wrong          |

#### 1 The low end

Three runs on SN04 and one on SN07 settle it. With the input shorted (R01) the board is under the mask at all four points and follows U1’s data sheet curve, so U1’s 1/f noise and everything after it are not to blame. Put a capacitor on the input and the low end rises. Halve the capacitor (R03) and 100 Hz goes up 5.9 dB, which is how a noise current into a capacitance behaves. Raise R3 to 100M (R07) and it drops away. The thermal noise of R3 working into the hydrophone’s capacitance gives those readings to within 0.1 dB at 100 Hz and above, and 0.4 dB at 20 Hz.

(picture: Noise spectra with model, and stacked noise budget at 100 Hz)

**Figure 1.** Left: the noise model agrees with the bench with no adjustment. Right: the 100 Hz budget with the real element. PT-38 loss and U1 alone come to 33.0 dB, already over the limit.

**The dummy flatters us.** Malia’s run with the real element (R04) read 0.5 to 1 dB above the dummy from 100 Hz to 1 kHz, and she put it down to the jar and the building. It is the element. A PT-38 has a loss tangent of 0.018, and that loss makes noise; a C0G capacitor has almost none. I calculate 0.7 dB extra at 100 Hz and 1.0 dB at 300 Hz. The bench shows 0.6 and 1.0. The spec applies with the PT-38 fitted, so SN07’s pass at 100 Hz (30.7 dB on the dummy) would be a fail in the water, at about 33.7. With no noise from R3 at all the best we could do is 33.5.

#### 2 The whistle

The ADC modulator samples at 6.144 MHz, whether we record at 96 or 48 kHz. Twelve times the buck frequency falls close to that, and the difference appears in the record. For SN04, 12 × 510.62 = 6127.44 kHz, which is 16.56 kHz away; Malia saw 16.51. The same sum gives the line on all eight noisy boards to within 0.05 kHz. It follows SN04 from 15 to 35 °C, and explains why the line stayed put at half the sample rate.

(picture: Whistle frequency against buck frequency, and low frequency spectrum with 512 kHz sync)

**Figure 2.** Left: every board sits on the same line; SN02, 05, 11 and 12 have the fault too, but above 48 kHz where the record cannot show it. Right: with 512 kHz from the generator, the line is still there at 130 Hz.

- **How it gets in.** It goes when 5 V comes from the linear supply (R06), and does not change when the ADC inputs are tied together (R05). So it enters through the ADC’s supply and reference, not the amplifier.

- **How loud it is.** The 41 dB peak is a density, per hertz. Spec 4.2 is the level of the whole line. Summed across its width, SN04’s comes to 56 dB re 1 µPa rms, 11 dB over the limit. From Malia’s peaks I estimate 55 to 57 dB on all eight boards.

- **SN11 is not better built.** Its buck runs at 504.32 kHz, so its line would be at 92 kHz. There is nothing for a reflow to fix.

- **SN07’s R33 pad is fine.** The regulator ignores a SYNC clock slower than its own oscillator, and SN07 free-runs at 513.15 kHz. SN06 and SN10 would ignore 512 kHz too.

#### 3 Why these values

##### R3 and R5: noise against swell

The spec’s winter swell is up to 12 kPa at 9 to 18 s. The element turns that into 2.4 V peak, 38 times the voltage of the 170 dB signal in line 4.3. R3 is what keeps it out of U1, and U1 amplifies down to DC. C12 comes after U1, so it cannot help. U1 can swing about 2.3 V either side of VMID before it clips, and when it clips we lose everything in the record, whales included.

(picture: Amplifier output against wave period and replay of May wave record)

**Figure 3.** Left: what U1 is asked for in the worst sea. Right: waves recorded at Maili on 12 May, put through each R3. The peak there was 2.9 kPa, a quarter of the winter figure.

With 100M, U1 would be asked for 14.6 V. It would have clipped in 16 of the 24 wave bursts we recorded in May. Scale those bursts to 12 kPa and it is clipped 41 to 57 % of the time. Nobody could have seen this on the bench, because no low-frequency overload run has been done. Table 2 is every combination in the drawer.

**Table 2.** R3 and R5 from the drawer, worst element in our lot, R4 left at 221. 100 Hz is left out because nothing meets it. Workbook sheet “R3-R5 choice”

| **R3**    | **R5 2.00k (as built)** | **R5 1.74k**          | **R5 1.50k**              | **R5 1.21k**             | **R5 1.00k**        |
|-----------|-------------------------|-----------------------|---------------------------|--------------------------|---------------------|
| 2.20M     | 20 Hz fails             | 20 Hz fails           | 20 Hz fails               | 20 Hz fails              | 20 Hz, 1k, 10k fail |
| 4.70M     | 20 Hz fails             | 20 Hz fails           | 20 Hz fails               | 20 Hz fails              | 20 Hz, 1k, 10k fail |
| **10.0M** | clips by 0.7 dB         | meets, 0.3 dB to clip | **meets, 1.4 dB to clip** | meets, 0.05 dB at 10 kHz | 1k, 10 kHz fail     |
| 22.0M     | clips                   | clips                 | clips                     | clips                    | clips, 10 kHz fails |
| 47.0M     | clips                   | clips                 | clips                     | clips                    | clips, 10 kHz fails |
| 100M      | clips                   | clips                 | clips                     | clips                    | clips, 10 kHz fails |

Only 10.0M passes, and only with the gain turned down. I chose 1.50k because 1.74k leaves almost no room in U1 and 1.21k leaves none at 10 kHz. The price against 100M is 1.5 dB at 100 Hz. The May waves, scaled to 12 kPa, ask U1 for at most 1.34 V, against 1.32 V for the 9 s sine I designed to, so the design case is a fair one.

##### Buck clock and R31

512 kHz lines up with the ADC only if both come from the same crystal. The core clock comes from Y1 (±30 ppm) and the ADC from Y2 (±25 ppm), so the 12th harmonic can miss by up to 338 Hz. Malia’s generator run caught this: the “small line” near 130 Hz on SN09 is 55 dB re 1 µPa rms, as loud as the whistle it replaced. At 500 kHz the two clocks no longer need to agree. The nearest harmonic is 144 kHz off, where the ADC filter takes out at least 97 dB, and no harmonic up to the 85th lands in band.

The data sheet wants the free-running frequency at least 10 % below SYNC. R31 = 59.0k puts it at 431 kHz nominal, 14 % below, and 13 % below on our fastest board. Even a part at the +8 % limit still locks. 56.2k misses the 10 % rule. 64.9k also works but free-runs below the 400 kHz that L3 is meant for, so I keep it as the spare.

#### 4 What else was on the table

| **Option**                               | **Verdict**     | **Why**                                                                                                                                                                                           |
|------------------------------------------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R3 = 100M on all boards (Malia)          | No              | Clips in swell: 14.6 V asked of U1, 2.3 V available                                                                                                                                               |
| Reflow U4 (Malia)                        | No              | All twelve boards fit the 12th-harmonic sum. Heat for no gain                                                                                                                                     |
| 512 kHz from the core clock (Zachary)    | No              | Line at 0 to 338 Hz; three boards would not lock with 49.9k                                                                                                                                       |
| 512 kHz from MCLK through PA12 (Zachary) | **Fallback**    | Sound: one crystal, so the beat is exactly zero. But half a day’s work and the pin is shared with the frame counter. It runs on the same reworked board, so we can switch later in firmware alone |
| R31 = 52.3k, no SYNC                     | Second fallback | Our twelve boards should land clear and it saves 0.8 mA, but the part is only ±8 % and nothing holds it there                                                                                     |
| R31 = 23.2k, 1.09 MHz                    | No              | Clean, but 23.7 mA gives 113.6 days; 120 needed                                                                                                                                                   |
| Linear regulator                         | No              | Clean, but 54.8 mA gives 49 days                                                                                                                                                                  |
| Leave the whistle, 41 is under 45        | No              | 41 is the PSD peak. The line is 56 dB rms                                                                                                                                                         |

#### 5 What to expect from a reworked recorder

These are calculated from a model that matches the bench. No board has yet run with all the changes together. “Worst” takes the worst element in our lot, 1 % parts and 28 °C together.

**Table 3.** Section 4 of LMSC-PS-014, line by line

| **Line**                                                    | **Limit**            | **As built**  | **Rework**             | **Worst**                          | **Result**              |
|-------------------------------------------------------------|----------------------|---------------|------------------------|------------------------------------|-------------------------|
| 4.1 Self-noise, 20 Hz (dB re 1 µPa²/Hz)                     | 47                   | 50.9          | **45.3**               | 45.7                               | Meets                   |
| 4.1 Self-noise, 100 Hz                                      | 32                   | 38.3          | **35.2**               | 35.6                               | **Does not meet**       |
| 4.1 Self-noise, 1 kHz                                       | 31                   | 29.8          | **30.0**               | 30.2                               | Meets                   |
| 4.1 Self-noise, 10 kHz                                      | 30                   | 28.9          | **29.3**               | 29.5                               | Meets                   |
| 4.2 Lines, 20 Hz to 40 kHz (dB re 1 µPa rms)                | 45                   | 56            | **none**               | none (bench can prove to about 33) | Meets                   |
| 4.3 170 dB peak without clipping, in 12 kPa swell (V at U1) | 2.27 (as built 2.32) | 1.02          | **1.82**, 1.9 dB spare | 1.94, 1.4 dB spare                 | Meets                   |
| 4.4 Response re 1 kHz, 20 Hz / 40 kHz (dB)                  | +0.5 / −1.0          | −0.57 / −0.13 | **−0.06 / −0.13**      | same                               | Meets, electronics only |
| 4.5 Endurance at 96 kHz (days)                              | 120                  | 130.7         | **125.8** at 21.4 mA   | 120, if check 8 passes (22.4 mA)   | Meets                   |
| 4.6 Header sensitivity error, 1 kHz (dB)                    | ±1                   | under 0.1     | **under 0.1**          | 0.5 (0.7 on the −176.2 default)    | Meets                   |

#### 6 Grace on the 24th

Tell her about 100 Hz first, and have the deviation request in her hands before she arrives. If the checks come out as I expect, I would say:

- All twelve recorders meet every line but one, with response (4.4) shown for the electronics only so far. At 100 Hz we are about 3 dB over, because of the loss in the hydrophone element that was accepted in December, and the amplifier noise on top of it.

- It does not affect her studies. In the May trial the quiet (5th percentile) level at 100 Hz was 59.4 dB, 23 dB above what we are asking for.

- We chose to hold the overload line over the last 1.5 dB at 100 Hz. A quieter input would have clipped in the winter swell.

- Her May data stand. The −174.0 in those files is right for that board, and the waves did not clip it. It did carry the whistle, at about 56 dB near 16 to 17 kHz, but the sea in that third-octave band was above 88 dB for 99 % of the trial. New files will say about −176.2, so her people should read the header, not assume the old figure.

- Show line 4.3 as analysis backed by the slow-wave bench test, and say that 4.4 for the element waits on a curve from Pali. Please do not say “meets the spec” without the 100 Hz line beside it.

(picture: Recorder self-noise compared with ambient sea noise percentiles)

**Figure 4.** Reworked recorder against the sea at Maili, 9 to 15 May. One site and one week, so treat it as a guide to the other sites.

**Draft deviation request** (Section 7). Please hold it until SN04’s results are in.

| **To Grace Grant: request to deviate from LMSC-PS-014 Rev 2, line 4.1, at 100 Hz only**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Value that will be met:** 36 dB re 1 µPa²/Hz at 100 Hz, in place of 32 dB, on all twelve recorders. The 20 Hz, 1 kHz and 10 kHz limits are unchanged. **Reason:** dielectric loss in the PT-38 element and the input noise of the amplifier together come to 33 dB at 100 Hz before anything else is counted, and the element is not open to change under this order. The resistor value that would bring the recorder closest would overload in the wave pressures of Section 3. **Effect on the studies:** in the May 2026 trial at Maili the 5th percentile level in the 100 Hz band was 59.4 dB. Recorder noise at 36 dB would raise that reading by 0.02 dB. We expect no visible effect on the humpback, fish chorus or vessel statistics. The trial covers one site and one week. |

#### 7 What is not proven yet

- **Swell.** No board has had a low-frequency overload run. Check 7 on the rework sheet is the one that proves R3 and R5.

- **The real element.** We need the bell jar back for a PT-38 run on SN04. If it is not back by the 24th, 100 Hz goes to Grace as analysis backed by R04, which Section 6 allows.

- **Response at 40 kHz.** Pali calibrated our lot at 1 kHz only, and gives ±1 dB to 40 kHz with a 62 kHz resonance. That is wider than 4.4 allows. Please ask them for a curve and for the accuracy of the lot calibration.

- **Battery.** The 21.4 mA is one board, SN09, at 512 kHz. Every board has to come in under 22.4 mA. The spare is under six days, so keep bench and deck running off the pack.

- **10 kHz noise.** We have 0.7 dB in hand with a typical U1. One at its data sheet maximum would miss by about 0.3 dB. The four boards with PSDs are all typical, but check each one. There are six spare U1s.

SN04’s results need to be in by about Wednesday the 17th. That leaves time to do the other eleven and get the letter to Grace before the 24th.

#### KR-2 Rev C rework sheet: SN01 to SN12

**SN04 first, then stop.** The other eleven wait until SN04 has passed. Not to start before Teresa has released it.

Released: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

| **Part** | **Size** | **Old**                | **New**       | **Drawer (use 12)** | **Notes**                                                                 |
|----------|----------|------------------------|---------------|---------------------|---------------------------------------------------------------------------|
| R3       | 0603     | 2.20M (**SN07: 100M**) | **10.0M 1 %** | 44                  | Clean under R3 with flux remover and dry it well: leakage here is noise   |
| R5       | 0402     | 2.00k                  | **1.50k 1 %** | 73                  |                                                                           |
| R31      | 0402     | 49.9k                  | **59.0k 1 %** | 47                  | SN05: this pad has been worked before, so look at it under the microscope |
| R33      | 0402     | not fitted             | **0 Ω**       | 180                 | SN07, SN09: take the generator lead off and clean the pad first           |

**Leave alone:** R4, R12, R32, C12, C21, U4 (no reflow). **SN04 first:** make sure the tie across C21 from run R05 is off and the J3 link is back in 1-2.

**Firmware (Zachary).** PA8 timer: **core clock ÷ 128, 500.000 kHz, 50 %**, started at boot before recording and never stopped while recording. PA12 stays on the frame counter. **SYS_SENS_DB** for each recorder = element sensitivity from the lot sheet + (check 4 reading + 40.0), to 0.1 dB. With s/n 1147 and a −22.17 reading: −194.0 + 17.83 = −176.2. With the gain as calculated that makes: s/n 1150 −176.0; 1142, 1145 −176.1; 1143, 1146, 1147, 1149, 1151 −176.2; 1141, 1148, 1152 −176.3; 1144 −176.4.

**Checks on SN04** (expected figures are live on workbook sheet “Bench checks”)

| **\#** | **Check**    | **How**                                                                                                                                                              | **Expect**                                                                           | **Stop and call Jesse if**         |
|--------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|------------------------------------|
| 1      | Look         | Microscope, all four parts                                                                                                                                           | No bridges, no flux under R3                                                         | Any doubt                          |
| 2      | Free-run     | PA8 held low, counter on TP7                                                                                                                                         | 431 kHz ± 2 %                                                                        | Above 450 kHz: fit 64.9k           |
| 3      | Lock         | PA8 running, TP7, through one full 10 min file                                                                                                                       | 500.000 kHz ± 0.02, +5V 5.0 V                                                        | Any other frequency                |
| 4      | Gain         | 10.0 mV rms through 10.0 nF into J1                                                                                                                                  | 1 kHz −22.17 ± 0.4 dBFS. Relative to that: 20 Hz −0.07, 40 kHz −0.13, each ± 0.15 dB | Outside                            |
| 5      | Noise, dummy | 10.0 nF in the can, lid on, PSD as before, average over a third-octave                                                                                               | See the noise table below                                                            | Above the limit at any of the four |
| 6      | Lines        | Same record, battery-powered to lose the 60 Hz. Look at 20 to 400 Hz as well as the top. Level = sum of (PSD − floor) × 2.93 Hz, in power, then subtract SYS_SENS_DB | No line. Under about 35 dB re 1 µPa rms                                              | Any line that is not 60 Hz pickup  |
| 7      | Swell        | Generator through 10.0 nF: 0.111 Hz at 2.39 V peak plus 1 kHz at 63 mV peak. If it cannot sum two tones, 0.111 Hz alone at 3.30 V peak. Scope on TP3, DC             | TP3 1.79 V peak about VMID, either way. 1 kHz steady at −9.2 dBFS in the record      | Flat tops, or above 1.95 V         |
| 8      | Current      | 14.4 V bench supply, recording at 96 kHz, 1 h average                                                                                                                | 21.3 to 21.4 mA                                                                      | Above 22.4 mA                      |
| 9      | Noise, PT-38 | SN04 only, s/n 1147 in the bell jar, as R04. If the jar is not back, do not hold the other eleven for this one                                                       | See the noise table below                                                            | Above the limit at any of the four |
| 10     | Header       | Read one finished WAV                                                                                                                                                | SYS_SENS_DB as entered                                                               | Still −174.0                       |

**Noise table.** The dummy has no element loss, so it has its own limits. Passing the spec figures on the dummy is not a pass.

|                                                      | **20 Hz**       | **100 Hz**      | **1 kHz**       | **10 kHz**      |
|------------------------------------------------------|-----------------|-----------------|-----------------|-----------------|
| Check 5, dummy: expect / not above (dBFS/Hz)         | −131.6 / −129.7 | −142.8 / −141.7 | −146.8 / −145.6 | −146.9 / −146.2 |
| Check 9, PT-38: expect / not above (dB re 1 µPa²/Hz) | 45.3 / 47       | 35.2 / 36       | 30.0 / 31       | 29.3 / 30       |

**Other eleven:** checks 1 to 8 and 10 on every board. SN06 has the fastest buck, so do it next. **Conformal coat** only after a board has passed, then repeat check 5 at 20 and 100 Hz. Put the 100M parts back in the drawer, marked not for KR-2.

Board: \_\_\_\_\_\_\_\_ Reworked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_
