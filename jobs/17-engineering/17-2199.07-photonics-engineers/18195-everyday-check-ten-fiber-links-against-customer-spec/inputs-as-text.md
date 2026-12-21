# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ENG-014\_Link\_Analysis\_Ground\_Rules\_RevC.docx

[Open the file](inputs/ENG-014_Link_Analysis_Ground_Rules_RevC.docx) · Word document, 38 KB

#### ENG-014 Link analysis ground rules

Jones Falls Lightwave, LLC. Rev C, March 9, 2026. Owner: S. Shaw  
Use for every JFL-1210 link analysis that goes to a customer, so that our numbers mean the same thing from job to job.

##### 1. Optical loss

- Use the customer's 1310 nm loss, averaged over the two directions.

- Add 0.5 dB for our two equipment jumpers. This goes in every case.

- Add 1.0 dB for ageing and repairs where more loss is the bad direction (noise case, minimum received power, gain headroom). Leave it out where less loss is the bad direction (intermod case, maximum received power) and when working out settings.

- If a pad is fitted, its loss counts in every case.

##### 2. Which unit data goes in which case

Use the ATP data from the most recent production lot. Stack the worst values in the lot, whichever serials they come from, and then apply the qual temperature changes for the customer's hub temperature range.

[TABLE]

- RF gain change with temperature is treated as a change in η_TX (20 log). The receiver sits indoors and moves about 0.1 dB, so its temperature change only goes into the gain stability line.

- Noise and intermod are worked at 1550 MHz efficiency with the worst-in-band RIN, NF, noise current and IP3. Band slope is reported on its own line, so don't count it twice.

- Flatness is the worst TX/RX pairing in the lot, from the sweeps.

##### 3. Noise and intermod

- Noise is referred to the transmitter RF input with a 290 K source. Count the preamp, laser RIN, shot noise and receiver noise current. The TX attenuator adds its setting to the noise figure dB for dB. The RX attenuator comes after all the gain and can be ignored for noise and IP3.

- Transmitter and receiver third-order products are assumed to add in phase (voltage addition).

- SFDR is quoted in 1 Hz from the noise case NF and the intermod case IIP3.

##### 4. Choosing settings

1.  TX attenuator: the lowest whole-dB setting that gives the customer's C/IM3 with at least 1 dB in hand in the intermod case.

2.  Optical pad: none unless needed. Fit one if maximum received power is over the receiver's rating, or if the receiver is setting the intermod and a pad lets the path meet both noise and intermod. Use the smallest stock pad (3 or 5 dB) that does it, and rework the TX attenuator with the pad in.

3.  RX attenuator: the whole-dB setting that brings the settings case gain closest to the customer's target.

4.  Gain headroom: with RX ATT at 0, low-end gain (lot min η_TX at hot, lot min η_RX, ageing loss in) must still reach the customer's target.

##### 5. Reporting

Keep inputs on their own sheet and drive everything from them, so one loss or level can be changed without touching the calculations. Quote worst-case values to customers. If measured ORL on a path is below the data sheet figure, our RIN number does not hold on that path, and the customer has to be told.

| Rev | Date       | Change                                      |
|-----|------------|---------------------------------------------|
| A   | 06/14/2023 | First issue                                 |
| B   | 02/20/2025 | Ageing allowance was 0.5 dB, now 1.0 dB     |
| C   | 03/09/2026 | 5 dB pad added to stock, pad rule rewritten |

## JFL-1210\_Data\_Sheet\_RevE.pdf

[Open the file](inputs/JFL-1210_Data_Sheet_RevE.pdf) · PDF, 90 KB

```
--- page 1 of 2 ---
DS-1210 Rev E
Page 1
Jones Falls Lightwave, LLC
JFL-1210 L-Band RF-over-Fiber Link
JFL-1210T transmitter and JFL-1210R receiver. Data sheet DS-1210 Rev E, May 2026
The JFL-1210 pair carries 950 to 2150 MHz over one single-mode fiber at 1310 nm. The transmitter directly
modulates an isolated DFB laser held at constant launch power. Step attenuators at the transmitter input and
the receiver output set drive level and gain.
Transmitter JFL-1210T (over operating temperature, TX ATT = 0 dB)
Parameter
Min
Max
Units / notes
Frequency range
950
2150
MHz
Wavelength
1290
1330
nm
Launch power
5.5
6.6
dBm
Modulation efficiency η_TX at 1550 MHz
0.62
0.88
W/A, 50 Ω, preamp included
RIN, 950 to 2150 MHz
-151
dB/Hz, at rated ORL
Preamp noise figure
4.0
dB
Input IP3
13.5
dBm
TX step attenuator
0
15
dB, 1 dB steps
Input return loss
15
dB, 50 Ω SMA
LNB supply on RF input
+13 / +18 VDC,
400 mA
selectable, short-circuit
protected
ORL presented to transmitter
45
dB, needed for rated RIN
Operating temperature
-20
+55
°C

--- page 2 of 2 ---
DS-1210 Rev E
Page 2
Receiver JFL-1210R (RX ATT = 0 dB)
Parameter
Min
Max
Units / notes
Optical input, operating
-7
+5
dBm. Damage level +9 dBm
Photodiode responsivity, 1310 nm
0.82
A/W
Receiver efficiency η_RX at 1550 MHz
23.0
27.5
A/W, 50 Ω, RF amplifiers included
Input noise current
16
pA/√Hz, referred to photodiode
Output IP3
32
dBm, at final amplifier output
RX step attenuator
0
31
dB, 1 dB steps, after final
amplifier
Output return loss
15
dB, 50 Ω SMA
Operating temperature
0
+50
°C
Link gain
With matched 50 Ω ports, link RF gain at 1550 MHz is
G (dB) = 20 log10(η_TX · η_RX) − 2 Lopt − ATTTX − ATTRX
where Lopt is the total optical loss in dB, connectors and any optical pad included. η_TX is optical power
modulation per ampere of RF current into the 50 Ω input. η_RX is RF output current per watt of optical
modulation.
General
Item
Description
Optical connectors
SC/APC. UPC connectors must not be mated to this equipment.
Laser safety
Class 1, IEC 60825-1 and 21 CFR 1040.10
Monitoring
Laser bias, launch power and received optical power. Ethernet, SNMP v1/v2c. Form C relay for
summary alarm on each module.
Power
+12 VDC, 6 W transmitter (LNB load not included), 4 W receiver
Optical pads
Fixed SC/APC attenuators, 1310 nm, 3 dB and 5 dB, fit at the receiver
Housing
Weatherproof hub module (T), 1U chassis for 12 plug-in receivers (R)
Jones Falls Lightwave, LLC, Baltimore, MD. sales@jonesfallslightwave.com. Specifications may change
without notice.
```

## JFL-1210\_Lot2607\_ATP\_Data.xlsx

[Open the file](inputs/JFL-1210_Lot2607_ATP_Data.xlsx) · Excel workbook, 16 KB

**Sheet: TX ATP**

| JFL-1210T transmitter - production ATP summary, lot 2607 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ATP-1210 Rev D   \|   Bench 2   \|   Case temp +25 °C   \|   TX ATT = 0 dB   \|   Tested K. Larson 08/26/2026 - 08/28/2026 |   |   |   |   |   |   |   |   |   |
| Serial | Launch power (dBm) | I bias (mA) | η\_TX at 1550 MHz (W/A, 50 Ω) | RIN, worst in band (dB/Hz) | Preamp NF, worst in band (dB) | IIP3, worst in band (dBm) | S11 worst (dB) | Bias-tee 18 V / 400 mA | Result |
| T2607-031 | 6.1 | 41.2 | 0.762 | -153.1 | 3.4 | 14.6 | -16.8 | OK | PASS |
| T2607-032 | 5.8 | 43 | 0.731 | -152.6 | 3.6 | 14.1 | -17.4 | OK | PASS |
| T2607-033 | 6.3 | 39.8 | 0.785 | -153.4 | 3.3 | 14.3 | -16.2 | OK | PASS |
| T2607-034 | 6 | 42.1 | 0.748 | -152.2 | 3.5 | 14.8 | -17.9 | OK | PASS |
| T2607-035 | 5.9 | 44.6 | 0.719 | -152.8 | 3.8 | 14.9 | -16.5 | OK | PASS |
| T2607-036 | 6.2 | 40.5 | 0.771 | -152.9 | 3.4 | 14.4 | -17.1 | OK | PASS |
| -035 reworked 08/27 (input SMA replaced), retested same day, values above are the retest. |   |   |   |   |   |   |   |   |   |
| RIN measured at the working bias with the calibrated optical head, system noise and shot noise removed. Preamp NF is the RF amplifier only, laser not included. |   |   |   |   |   |   |   |   |   |

**Sheet: RX ATP**

| JFL-1210R receiver - production ATP summary, lot 2607 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| ATP-1211 Rev C   \|   Bench 2   \|   Case temp +25 °C   \|   RX ATT = 0 dB   \|   Tested K. Larson 08/31/2026 - 09/01/2026 |   |   |   |   |   |   |   |
| Serial | PD responsivity, 1310 nm DC (A/W) | η\_RX at 1550 MHz (A/W, 50 Ω) | Input noise current, worst in band (pA/√Hz) | OIP3, worst in band (dBm) | S22 worst (dB) | Rx power monitor error (dB) | Result |
| R2607-041 | 0.87 | 25.4 | 14.2 | 33.1 | -17.2 | 0.1 | PASS |
| R2607-042 | 0.85 | 24.6 | 14.8 | 32.6 | -16.4 | -0.2 | PASS |
| R2607-043 | 0.88 | 26.1 | 13.9 | 32.9 | -18 | 0.1 | PASS |
| R2607-044 | 0.86 | 25 | 14.5 | 33.4 | -16.9 | 0 | PASS |
| R2607-045 | 0.84 | 24.1 | 15.1 | 32.8 | -17.5 | 0.2 | PASS |
| R2607-046 | 0.87 | 25.7 | 14 | 33 | -16.7 | -0.1 | PASS |
| Noise current is referred to the photodiode with the PD dark and covers the whole RF chain. OIP3 is at the final amplifier output, ahead of the RX step attenuator. |   |   |   |   |   |   |   |

**Sheet: Temp**

| Temperature data - from qual report QTR-1210-02 (TX s/n T2511-004, RX s/n R2511-009) |   |   |   |   |
|---|---|---|---|---|
| All values are changes from the +25 °C reading. RF gain is end to end through a fixed 3 dB optical loss with the other unit held at +25 °C, largest change at any frequency in band. |   |   |   |   |
| JFL-1210T case temp (°C) | RF gain change (dB) | Launch power change (dB optical) | RIN change (dB) | IIP3 change (dB) |
| -20 | 0.8 | 0.1 | -0.4 | 0.1 |
| 0 | 0.4 | 0.1 | -0.2 | 0.1 |
| 25 | 0 | 0 | 0 | 0 |
| 40 | -0.6 | -0.1 | 0.4 | -0.2 |
| 50 | -1 | -0.2 | 0.8 | -0.4 |
| JFL-1210R case temp (°C) | RF gain change (dB) |   |   |   |
| 15 | 0.1 |   |   |   |
| 25 | 0 |   |   |   |
| 30 | -0.1 |   |   |   |
| RX noise current and OIP3: no change seen between +15 and +30 °C. |   |   |   |   |

**Sheet: Sweeps**

| Gain response relative to 1550 MHz (dB RF), +25 °C, TX into reference RX / reference TX into RX, reference unit removed |   |   |   |   |   |   |   |   |   |   |   |   |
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

## MT-26-041\_Compliance\_Form.xlsx

[Open the file](inputs/MT-26-041_Compliance_Form.xlsx) · Excel workbook, 7 KB

**Sheet: Compliance**

| MONOCACY TELEPORT LLC |   |   |   |   |
|---|---|---|---|---|
| RFQ MT-26-041   L-Band Fiber Interfacility Link   -   Technical Compliance Form |   |   |   |   |
| Offeror: |   |   |   |   |
| Product offered: |   |   |   |   |
| Prepared by / date: |   |   |   |   |
| C = comply, E = exception. Give predicted worst-case values, not typical. Every E needs a remark saying what is offered instead. |   |   |   |   |
| Clause | Requirement | C / E | Offered or predicted value | Remarks |
| 3.1 | Frequency range 950 to 2150 MHz |   |   |   |
| 3.2 | End-to-end gain settable to 0 dB ± 1.0 dB at 1550 MHz on every path |   |   |   |
| 3.3 | Gain flatness: ≤ 3.0 dB p-p over 950 to 2150 MHz and ≤ 0.5 dB p-p in any 40 MHz |   |   |   |
| 3.4 | Gain stability ± 1.5 dB over operating temperature, relative to +25 °C |   |   |   |
| 3.5 | G/T degradation due to IFL ≤ 0.05 dB on every path |   |   |   |
| 3.6 | Two-carrier C/IM3 ≥ 60 dBc on every path at Table A-1 maximum composite |   |   |   |
| 3.7 | SFDR ≥ 100 dB·Hz^2/3 on every path |   |   |   |
| 3.8 | Received optical power inside rated window, ≥ 3 dB above lower limit |   |   |   |
| 3.9 | RF ports 50 Ω, return loss ≥ 14 dB |   |   |   |
| 3.10 | LNB supply +18 VDC, 350 mA on transmitter RF input |   |   |   |
| 3.11 | Operating temperature: hub -20 to +50 °C, ER +15 to +30 °C |   |   |   |
| 3.12 | Optical connectors SC/APC |   |   |   |
| 3.13 | Laser Class 1 |   |   |   |
| 3.14 | Monitoring and alarms by SNMPv3 |   |   |   |
| 3.15 | Plant conditions or remedial work required, by path |   |   |   |

**Sheet: Path table**

| Table B - Predicted performance by path (clauses 3.2, 3.5 to 3.8) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Path | TX attenuator setting (dB) | RX attenuator setting (dB) | Optical pad fitted (dB) | Gain at 1550 MHz as set (dB) | G/T degradation, worst case (dB) | C/IM3, worst case (dBc) | SFDR, worst case (dB·Hz^2/3) | Rx optical power, max (dBm) | Rx optical power, min (dBm) | C / E |
| A1-P |   |   |   |   |   |   |   |   |   |   |
| A1-D |   |   |   |   |   |   |   |   |   |   |
| A2-P |   |   |   |   |   |   |   |   |   |   |
| A2-D |   |   |   |   |   |   |   |   |   |   |
| A3-P |   |   |   |   |   |   |   |   |   |   |
| A3-D |   |   |   |   |   |   |   |   |   |   |
| A4-P |   |   |   |   |   |   |   |   |   |   |
| A4-D |   |   |   |   |   |   |   |   |   |   |
| A5-P |   |   |   |   |   |   |   |   |   |   |
| A5-D |   |   |   |   |   |   |   |   |   |   |

## MT-26-041\_LBand\_IFL\_Specification.pdf

[Open the file](inputs/MT-26-041_LBand_IFL_Specification.pdf) · PDF, 47 KB

```
--- page 1 of 2 ---
MT-26-041 Issue 1, L-Band Fiber IFL
Page 1
Monocacy Teleport LLC
L-Band Fiber Interfacility Link (IFL)
Technical Specification, RFQ MT-26-041, Issue 1, September 28, 2026
Prepared by T. Kelley, Project Engineer. Approved by P. Nakamura, Director of Engineering.
1. Scope
Monocacy Teleport is replacing the coaxial L-band receive runs from five antennas at its Frederick, MD site
with fiber. Each antenna hub will feed two fiber links, one on the primary route (P) and one on the diverse
route (D), both running all the time. Switching between P and D is done at L-band in the Equipment Room
(ER) and is not part of this purchase. The offeror supplies ten transmitters in the antenna hubs and ten
receivers in the ER.
Both transmitters at an antenna are fed from a two-way divider in the hub. Single-mode fiber (ITU-T G.652.D)
is in place and is furnished by Monocacy. Test results are in contractor report TFS-2291.
2. Definitions
IFL means everything from the RF input connector of the hub transmitter to the RF output connector of the
ER receiver, including the fiber.
Operating conditions means the temperature ranges in 3.11 together with reasonable allowance for
ageing and repair of the fiber plant. Unless a clause says otherwise, limits apply under all operating
conditions and to any unit delivered.
Maximum composite is the total carrier power at each IFL transmitter input given in Table A-1. It already
includes 2 dB for traffic growth.
3. Requirements
3.1 Frequency range. 950 to 2150 MHz.
3.2 Gain. The end-to-end gain of each path shall be settable to 0 dB ± 1.0 dB at 1550 MHz at commissioning,
at room ambient, using the equipment's own gain controls.
3.3 Flatness. Gain variation shall not exceed 3.0 dB peak to peak over 950 to 2150 MHz, nor 0.5 dB peak to
peak in any 40 MHz segment.
3.4 Gain stability. Once set, gain at any frequency shall stay within ± 1.5 dB of its +25 °C value over the
temperature ranges in 3.11.
3.5 Noise contribution. The IFL shall not degrade the G/T of any antenna system in Table A-1 by more than
0.05 dB, with the gain set per 3.2.
3.6 Intermodulation. With two equal carriers whose total power is the maximum composite for that
antenna, third-order products at the IFL output shall be at least 60 dB below either carrier, with the gain set
per 3.2.
3.7 Dynamic range. Spurious-free dynamic range (third order) shall be at least 100 dB·Hz2/3 on every path.
3.8 Optical power. Received optical power shall stay within the receiver's rated input window, and at least
3 dB above its lower limit.
3.9 RF interfaces. 50 ohm, SMA or N. Return loss 14 dB or better, 950 to 2150 MHz.
3.10 LNB supply. The transmitter shall put +18 VDC at up to 350 mA on its RF input connector. The LNBs
have internal references, so no 10 MHz is needed.
3.11 Environment. Hub equipment: -20 to +50 °C. ER equipment: +15 to +30 °C.
3.12 Optical connectors. SC/APC.

--- page 2 of 2 ---
MT-26-041 Issue 1, L-Band Fiber IFL
Page 2
3.13 Laser safety. Class 1 under IEC 60825-1 and 21 CFR 1040.10.
3.14 Monitoring. Laser bias, launch power and received power alarms shall be reported to the site NMS by
SNMPv3. SNMPv1 and v2c are blocked on the site network.
3.15 Fiber plant. The offeror shall name any path where the offered performance depends on work to the
fiber plant, and say what work. Monocacy will have its contractor do agreed work before delivery.
4. Response
Offerors shall return the Technical Compliance Form (MT-26-041_Compliance_Form.xlsx) with both sheets
filled in. Exceptions are acceptable if they are clearly stated. Responses are due by 5:00 pm on Friday,
October 16, 2026.
Appendix A. Antenna receive levels
Table A-1
Antenna
Dish
Band
Tsys at LNB
input (K)
LNB gain
(dB)
Loss, LNB output to
each IFL TX input
(dB)
Carriers
Maximum
composite at
each IFL TX input
(dBm)
A1
7.3 m
C
98
61.2
5.3
14
-18.5
A2
9.3 m
C
82
63.0
5.8
31
-13.0
A3
4.5 m
Ku
110
58.2
6.6
9
-20.5
A4
3.7 m
Ku
165
58.2
5.1
4
-23.0
A5
6.1 m
C
88
61.2
7.4
17
-17.0
Tsys is the clear-sky system noise temperature at the operating elevation, antenna and LNB included,
existing IFL not included. LNB gains were measured in July 2026. The loss column covers the hub coax and
the two-way divider. The LNB DC feed is arranged around the divider.
```

## TFS-2291\_Fiber\_Test\_Results.xlsx

[Open the file](inputs/TFS-2291_Fiber_Test_Results.xlsx) · Excel workbook, 10 KB

**Sheet: Loss summary**

| TUSCARORA FIBER SERVICES - Test report TFS-2291 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Customer: Monocacy Teleport LLC, Frederick, MD   \|   Campus and diverse-route SM fiber, hub panels to Equipment Room (ER) panel   \|   Tests 09/14 - 09/18/2026   \|   Tech: J. Pena |   |   |   |   |   |   |   |   |   |   |
| OLTS, one-jumper reference, SC/APC. Loss includes the connection at both end panels. H&gt;E = source at hub, E&gt;H = source at ER. Launch conditions and reference checks logged daily, drift under 0.05 dB. |   |   |   |   |   |   |   |   |   |   |
| Path | Use | Cable | Fiber | Length (km) | 1310 nm H&gt;E (dB) | 1310 nm E&gt;H (dB) | 1550 nm H&gt;E (dB) | 1550 nm E&gt;H (dB) | ORL 1310 nm (dB) | Remarks |
| A1-P | IFL | C-101 | 3 | 0.48 | 0.52 | 0.58 | 0.43 | 0.51 | 58 |   |
| A1-P | SPARE | C-101 | 4 | 0.48 | 0.61 | 0.67 | 0.52 | 0.6 | 59 |   |
| A1-D | IFL | C-104 | 15 | 4.18 | 2.31 | 2.39 | 1.7 | 1.78 | 54 |   |
| A1-D | SPARE | C-104 | 16 | 4.18 | 2.38 | 2.46 | 1.79 | 1.83 | 55 |   |
| A2-P | IFL | C-101 | 7 | 0.94 | 0.96 | 0.92 | 0.77 | 0.81 | 57 |   |
| A2-P | SPARE | C-101 | 8 | 0.94 | 0.9 | 0.86 | 0.71 | 0.75 | 56 |   |
| A2-D | IFL | C-118 | 1 | 14.83 | 7.14 | 7.22 | 4.88 | 4.94 | 51 | Leased county fiber HE-1 to HE-6. |
| A2-D | SPARE | C-118 | 2 | 14.83 | 7.26 | 7.34 | 5.01 | 5.05 | 52 | Leased county fiber HE-1 to HE-6. |
| A3-P | IFL | C-102 | 1 | 1.37 | 1.18 | 1.24 | 0.95 | 1.03 | 56 |   |
| A3-P | SPARE | C-102 | 2 | 1.37 | 1.12 | 1.18 | 0.89 | 0.97 | 55 |   |
| A3-D | IFL | C-109 | 9 | 5.83 | 5.02 | 5.16 | 4.16 | 4.2 | 35.8 | Low ORL. HE-4 row C bulkheads are SC/UPC, rest of route is SC/APC. Tested as found. |
| A3-D | SPARE | C-109 | 10 | 5.83 | 5.07 | 5.21 | 4.2 | 4.26 | 36.4 | Low ORL. HE-4 row C bulkheads are SC/UPC, rest of route is SC/APC. Tested as found. |
| A4-P | IFL | C-102 | 5 | 2.05 | 1.44 | 1.4 | 1.08 | 1.14 | 57 |   |
| A4-P | SPARE | C-102 | 6 | 2.05 | 1.49 | 1.45 | 1.13 | 1.19 | 56 |   |
| A4-D | IFL | C-109 | 13 | 7.26 | 3.63 | 3.71 | 2.6 | 2.64 | 53 |   |
| A4-D | SPARE | C-109 | 14 | 7.26 | 3.68 | 3.76 | 2.63 | 2.71 | 55 |   |
| A5-P | IFL | C-103 | 3 | 1.71 | 1.22 | 1.3 | 0.97 | 1.03 | 56 |   |
| A5-P | SPARE | C-103 | 4 | 1.71 | 1.27 | 1.35 | 1.03 | 1.07 | 55 |   |
| A5-D | IFL | C-112 | 5 | 9.12 | 4.46 | 4.38 | 3.08 | 3.12 | 52 |   |
| A5-D | SPARE | C-112 | 6 | 9.12 | 4.51 | 4.43 | 3.13 | 3.17 | 51 |   |
| P = primary route, D = diverse route. Fibers marked IFL are the ones Monocacy has assigned to the L-band links. SPARE is the adjacent fiber in the same tray. |   |   |   |   |   |   |   |   |   |   |

**Sheet: OTDR events 1310**

| OTDR event list, IFL fibers, 1310 nm, loss averaged both directions |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Trace from hub end with 500 m launch and receive cords. C = connector/panel, S = fusion splice. |   |   |   |   |   |   |   |
| Path | Event | Distance (km) | Type | Location | Event loss (dB) | Reflectance (dB) | Section loss to here (dB/km) |
| A1-P | 1 | 0 | C | Hub 1 panel | 0.18 | -63 | - |
| A1-P | 2 | 0.48 | C | ER panel | 0.21 | -59 | 0.333 |
| A1-D | 1 | 0 | C | Hub 1 panel | 0.23 | -62 | - |
| A1-D | 2 | 1.12 | S | HH-06 | 0.05 | - | 0.335 |
| A1-D | 3 | 2.36 | C | HE-2 panel | 0.28 | -58 | 0.335 |
| A1-D | 4 | 3.07 | S | HH-11 | 0.07 | - | 0.335 |
| A1-D | 5 | 3.71 | S | HH-13 | 0.06 | - | 0.336 |
| A1-D | 6 | 4.18 | C | ER panel | 0.26 | -61 | 0.335 |
| A2-P | 1 | 0 | C | Hub 2 panel | 0.24 | -59 | - |
| A2-P | 2 | 0.51 | S | HH-03 | 0.12 | - | 0.33 |
| A2-P | 3 | 0.94 | C | ER panel | 0.27 | -60 | 0.33 |
| A2-D | 1 | 0 | C | Hub 2 panel | 0.23 | -59 | - |
| A2-D | 2 | 0.88 | S | HH-04 | 0.06 | - | 0.342 |
| A2-D | 3 | 2.95 | C | HE-1 panel | 0.31 | -57 | 0.344 |
| A2-D | 4 | 4.41 | S | SP-21 | 0.09 | - | 0.342 |
| A2-D | 5 | 6.13 | S | SP-24 | 0.07 | - | 0.344 |
| A2-D | 6 | 7.62 | C | County hut B | 0.36 | -55 | 0.344 |
| A2-D | 7 | 9.02 | S | SP-29 | 0.11 | - | 0.344 |
| A2-D | 8 | 10.57 | S | SP-33 | 0.08 | - | 0.345 |
| A2-D | 9 | 12.04 | C | HE-6 panel | 0.33 | -56 | 0.344 |
| A2-D | 10 | 13.46 | S | HH-17 | 0.1 | - | 0.344 |
| A2-D | 11 | 14.2 | S | HH-19 | 0.07 | - | 0.345 |
| A2-D | 12 | 14.83 | C | ER panel | 0.27 | -60 | 0.345 |
| A3-P | 1 | 0 | C | Hub 3 panel | 0.24 | -63 | - |
| A3-P | 2 | 0.41 | S | HH-07 | 0.11 | - | 0.334 |
| A3-P | 3 | 0.74 | S | HH-08 | 0.14 | - | 0.336 |
| A3-P | 4 | 1.37 | C | ER panel | 0.26 | -58 | 0.337 |
| A3-D | 1 | 0 | C | Hub 3 panel | 0.24 | -59 | - |
| A3-D | 2 | 1.09 | S | HH-08 | 0.08 | - | 0.334 |
| A3-D | 3 | 2.47 | C | HE-4 panel, row C | 1.93 | -34 | 0.335 |
| A3-D | 4 | 3.66 | C | HE-5 panel | 0.31 | -57 | 0.332 |
| A3-D | 5 | 4.05 | S | HH-12 | 0.08 | - | 0.335 |
| A3-D | 6 | 4.52 | S | HH-14 | 0.12 | - | 0.332 |
| A3-D | 7 | 5.31 | S | HH-15 | 0.1 | - | 0.334 |
| A3-D | 8 | 5.83 | C | ER panel | 0.28 | -62 | 0.334 |
| A4-P | 1 | 0 | C | Hub 4 panel | 0.23 | -60 | - |
| A4-P | 2 | 0.63 | S | HH-07 | 0.09 | - | 0.338 |
| A4-P | 3 | 1.16 | S | HH-09 | 0.15 | - | 0.337 |
| A4-P | 4 | 2.05 | C | ER panel | 0.26 | -59 | 0.337 |
| A4-D | 1 | 0 | C | Hub 4 panel | 0.26 | -63 | - |
| A4-D | 2 | 1.83 | S | HH-09 | 0.07 | - | 0.336 |
| A4-D | 3 | 3.1 | C | HE-5 panel | 0.33 | -58 | 0.333 |
| A4-D | 4 | 4.98 | S | HH-14 | 0.1 | - | 0.335 |
| A4-D | 5 | 5.61 | S | HH-15 | 0.06 | - | 0.335 |
| A4-D | 6 | 6.22 | S | HH-16 | 0.12 | - | 0.333 |
| A4-D | 7 | 7.26 | C | ER panel | 0.3 | -59 | 0.336 |
| A5-P | 1 | 0 | C | Hub 5 panel | 0.23 | -64 | - |
| A5-P | 2 | 0.45 | S | HH-07 | 0.09 | - | 0.333 |
| A5-P | 3 | 0.96 | S | HH-10 | 0.11 | - | 0.333 |
| A5-P | 4 | 1.71 | C | ER panel | 0.26 | -58 | 0.333 |
| A5-D | 1 | 0 | C | Hub 5 panel | 0.23 | -61 | - |
| A5-D | 2 | 1.44 | S | HH-10 | 0.08 | - | 0.334 |
| A5-D | 3 | 3.39 | C | HE-5 panel | 0.3 | -57 | 0.336 |
| A5-D | 4 | 5.02 | S | SP-40 | 0.06 | - | 0.336 |
| A5-D | 5 | 6.87 | C | HE-6 panel | 0.34 | -56 | 0.336 |
| A5-D | 6 | 8.15 | S | HH-18 | 0.09 | - | 0.336 |
| A5-D | 7 | 9.12 | C | ER panel | 0.26 | -63 | 0.334 |
