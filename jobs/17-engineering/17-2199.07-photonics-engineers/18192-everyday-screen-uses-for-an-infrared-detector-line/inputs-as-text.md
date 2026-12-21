# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AG-097\_KS\_guide\_revB.docx

[Open the file](inputs/AG-097_KS_guide_revB.docx) · Word document, 39 KB

KS detectors are silicon photodiodes for 200 to 1,050 nm. They come in three sizes, with a UV version of the middle one. This guide shows what they are good at, which part to start with and how to run it. Full data is in DS-KS.

#### Uses at a glance

| **Use**                     | **Light**          | **Part** | **Run it at**       | **Surroundings** | **Smallest signal**     |
|-----------------------------|--------------------|----------|---------------------|------------------|-------------------------|
| Turbidity in drinking water | 860 nm, scattered  | KS-36    | 0 V, transimpedance | 0 to 50 °C       | 0.20 nW (10 Hz, 500:1)  |
| Fluorescence readers        | 520 nm             | KS-100   | 0 V, transimpedance | 15 to 35 °C      | 69 pW (1 Hz, 300:1)     |
| Dust and smoke in ducts     | 880 nm, pulsed LED | KS-36    | 0 V, transimpedance | −10 to 60 °C     | 0.42 nW (100 Hz, 200:1) |
| UV lamp dose                | 254 nm             | KS-36U   | 0 V, transimpedance | 5 to 45 °C       | 0.49 nW (10 Hz, 200:1)  |
| Laser power meters          | 405 to 980 nm      | KS-100   | 0 V, transimpedance | 10 to 40 °C      | 1.5 nW (10 Hz, 1,000:1) |
| Barcode and line scanners   | 650 nm             | KS-08    | 10 V into 50 Ω      | 0 to 50 °C       | 13 µW (20 MHz, 30:1)    |

#### Water and air

**Turbidity in drinking water.** Particles in the water scatter light from an infrared LED, and the detector sits at 90 degrees to the beam. The KS-36 is big enough to collect a useful cone of light without a lens. Keep the LED on a modulated drive so that daylight in the sample well drops out.

**Dust and smoke in ducts.** The KS-36 looks across the duct at scattered light. Its shunt resistance stays high enough at 60 °C to see thin smoke. A silicone-free gasket keeps the window clean. Conditional: in a fire alarm or any other life-safety job, talk to us before you design it in.

#### Laboratory

**Fluorescence readers.** Choose the KS-100 when the sample glows in all directions and the optics cannot bring the light to a small spot. Below about 70 pW a photomultiplier is the better choice.

**Laser power meters.** One KS-100 covers the common diode lasers from 405 to 980 nm. Response changes about threefold over that range, so store a correction for each wavelength. Put a neutral filter in front above 5 mW.

**UV lamp dose.** The KS-36U has a quartz window and a shallow junction, and it holds its response under germicidal lamps. Fit a 254 nm filter, because the part also sees visible light.

#### Scanning

**Barcode and line scanners.** The KS-08 is small enough to follow a fast-moving spot. Reverse bias cuts its capacitance, and 50 Ω is an easy match to cable. If the scanner can live with 1 MHz, a transimpedance amplifier will see far weaker light.

#### Look elsewhere

- Telecom wavelengths, 1,260 nm and up. Silicon is blind there. Use InGaAs.

- Counting single photons. Use a photomultiplier or a silicon single-photon avalanche diode.

- Body heat and room-temperature objects. They glow at around 10 µm. Use a thermopile or pyroelectric detector.

#### Getting started

Evaluation boards with a KS-36 and a switchable transimpedance amplifier are available from OEM Components: oem@kingsessing-inst.com.

## CN-12\_screening\_note\_revD.docx

[Open the file](inputs/CN-12_screening_note_revD.docx) · Word document, 39 KB

CN-12 rev D. This is a paper screen. It tells us which uses we stand behind in print and which part we name. It does not replace a design review once a customer buys.

#### Numbers to use

- Use the limit values in the datasheet, never the typical ones. Responsivity comes from the minimum-response file.

- Check uncooled parts at both ends of the customer's temperature range, with the chip at the temperature of its surroundings, and keep the worse answer. Cooled parts sit at their set temperature.

- Take the wavelength with the lowest responsivity among those the use needs.

#### Four checks for every part

| **Check**  | **Passes when**                                                                                                                                                                                                                       |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Wavelength | The longest wavelength is no longer than the cut-off at the coldest chip temperature.                                                                                                                                                 |
| Spot       | The spot is no wider than 80 % of the active diameter. Skip this where the light floods the chip.                                                                                                                                     |
| Speed      | Up to 100 kHz: passes, we run it at 0 V into a transimpedance amplifier. Above 100 kHz: we run it at the datasheet bias into 50 Ω, and the −3 dB frequency from the maximum capacitance at that bias must reach the bandwidth needed. |
| Signal     | Signal-to-noise at the least light, divided by what the customer wants, is the margin. It passes at 1 or more.                                                                                                                        |

The surroundings also have to be inside the datasheet operating range of the part.

#### Noise

- Signal-to-noise is signal current over rms noise current. Where a customer gives dB, it is 20 log of that ratio.

- Up to 100 kHz, noise is the Johnson noise of the shunt resistance at chip temperature plus shot noise of the signal current.

- Above 100 kHz, noise is the Johnson noise of the 50 Ω load at 25 °C plus shot noise of the dark current and the signal current.

- Take noise as flat across the bandwidth the customer gives. Amplifier noise is not added in. The factor of two below is there to cover it.

#### Verdict

| **Verdict** | **When**                                                                                                                                                                    |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fit         | Passes everything and the margin is 2 or more.                                                                                                                              |
| Conditional | Passes everything, but the margin is between 1 and 2, or the most light is above the "linear up to" figure and an attenuator will bring it down. Say what the condition is. |
| No          | Fails any check on every part.                                                                                                                                              |

Medical and life-safety uses go no higher than Conditional, whatever the margin, until Stephen Kim has signed them off. Pick the part first as if this rule did not exist.

#### Which part to name

- Name the cheapest part that is a Fit, at the list price for the yearly quantity.

- If nothing is a Fit, name the Conditional part with the most margin.

- Yearly value is quantity times that list price.

#### What goes in print

- Fit and Conditional uses go in the customer guide, with the condition spelled out. Uses we turn down are covered by a short "Look elsewhere" section that says what kind of detector does suit them.

- "Smallest signal" in a guide is the light level at which the named part has a margin of exactly 2, at the bandwidth and signal-to-noise stated beside it. Two significant figures, rounded up.

- No customer names, quantities or prices in a guide.

#### Worked example, KS-36 in a turbidity meter

660 nm, least light 2 nW, 100 Hz, 1000:1 wanted, surroundings up to 40 °C. KS-36 limits: 0.40 A/W at 660 nm, shunt resistance 200 MΩ at 25 °C, falling by a factor of 1.10 per °C.

- Shunt resistance at 40 °C: 200 MΩ / 1.10^15 = 47.9 MΩ

- Johnson noise: 19.0 fA/√Hz. Shot noise of 0.80 nA: 16.0 fA/√Hz. Together 24.9 fA/√Hz, or 0.249 pA in 100 Hz

- Signal-to-noise: 0.80 nA / 0.249 pA = 3,220. Margin 3.2, a Fit

## DS-KD\_datasheet\_revC.pdf

[Open the file](inputs/DS-KD_datasheet_revC.pdf) · PDF, 238 KB

```
--- page 1 of 4 ---
Kingsessing Instrument Company, OEM Components, Philadelphia, PA
DS-KD rev C, March 2026    page 1 of 4
KD series InGaAs photodiodes
Three cut-off wavelengths, 0.3 to 3 mm active diameter, uncooled and thermoelectrically cooled
The KD series is grown, processed and packaged at our Philadelphia detector fab. The same chips have run in
Kingsessing moisture gauges and stack analyzers since 2019 and are now sold as components. KD17 is
lattice-matched InGaAs with a 1.7 µm cut-off. KD22 and KD26 are extended InGaAs with cut-offs of 2.2 and 2.6 µm. All
parts are PIN photodiodes without internal gain.
Parts
Part
Cut-off at 25 °C
(µm)
Active diameter
(mm)
Cooling
Chip temperature
Package
Window
KD17-03
1.70
0.3
none
follows surroundings
TO-46
borosilicate, AR coated
KD17-10
1.70
1
none
follows surroundings
TO-46
borosilicate, AR coated
KD17-30
1.70
3
none
follows surroundings
TO-5
borosilicate, AR coated
KD22-10
2.20
1
none
follows surroundings
TO-5
sapphire
KD26-05
2.60
0.5
none
follows surroundings
TO-46
sapphire
KD26-10
2.60
1
none
follows surroundings
TO-5
sapphire
KD26-10T
2.60
1
one-stage
−10 °C
TO-37
sapphire
KD26-10T2
2.60
1
two-stage
−20 °C
TO-8
sapphire
KD26-30T2
2.60
3
two-stage
−20 °C
TO-8
sapphire
Cut-off is the long-wave point where response falls to half its peak.
Absolute maximum ratings
KD17
KD22
KD26 uncooled
KD26 cooled
Reverse bias
20 V
2 V
1 V
1 V
Light on the chip, continuous
50 mW
30 mW
30 mW
30 mW
Operating surroundings
−40 to +85 °C
−40 to +85 °C
−40 to +85 °C
−40 to +60 °C (one-stage)
−40 to +50 °C (two-stage)
Storage
−55 to +125 °C
−55 to +125 °C
−55 to +125 °C
−55 to +85 °C
Solder, 10 s
260 °C
260 °C
260 °C
230 °C
Cooled parts hold their chip temperature across the whole of the surroundings range above, given the heatsink on
page 4.

--- page 2 of 4 ---
Kingsessing Instrument Company, OEM Components, Philadelphia, PA
DS-KD rev C, March 2026    page 2 of 4
Electrical and optical characteristics
At 25 °C chip temperature for uncooled parts and at the chip temperature on page 1 for cooled parts. Values are
typical / limit. Limit is the minimum for shunt resistance and the maximum for dark current and capacitance.
Part
Shunt resistance at 0
V
typ / min
Dark current at bias
typ / max
Bias for dark
current and
biased
capacitance
Capacitance at 0
V
typ / max
Capacitance at
bias
typ / max
Linear up
to (light on
chip)
KD17-03
1 GΩ / 300 MΩ
0.05 nA / 0.3 nA
5 V
10 / 14 pF
5 / 7 pF
10 mW
KD17-10
100 MΩ / 30 MΩ
0.8 nA / 4 nA
5 V
90 / 130 pF
50 / 70 pF
10 mW
KD17-30
10 MΩ / 3 MΩ
6 nA / 30 nA
5 V
900 / 1,200 pF
480 / 640 pF
12 mW
KD22-10
100 kΩ / 40 kΩ
1.5 µA / 7 µA
1 V
480 / 650 pF
300 / 400 pF
2 mW
KD26-05
10 kΩ / 4 kΩ
6 µA / 25 µA
0.5 V
150 / 210 pF
110 / 150 pF
1.5 mW
KD26-10
3 kΩ / 1.2 kΩ
20 µA / 80 µA
0.5 V
500 / 700 pF
370 / 500 pF
1.5 mW
KD26-10T
23 kΩ / 9.2 kΩ
2.6 µA / 11 µA
0.5 V
480 / 670 pF
350 / 480 pF
1.5 mW
KD26-10T2
41 kΩ / 16 kΩ
1.5 µA / 6 µA
0.5 V
470 / 650 pF
340 / 470 pF
1.5 mW
KD26-30T2
5.5 kΩ / 2.1 kΩ
12 µA / 48 µA
0.5 V
4,200 / 5,800 pF
3,100 / 4,300 pF
1.8 mW
"Linear up to" is the light level at which response has dropped 1 % from its small-signal value, at 0 V or at the bias shown, with a load of 50 Ω
or less or a transimpedance input.
Responsivity at peak
Family
Peak wavelength (nm)
Typical (A/W)
Minimum (A/W)
KD17
1630
1.08
0.97
KD22
2080
1.25
1.13
KD26, 25 °C
2440
1.34
1.21
KD26, −10 °C
2410
1.32
1.19
KD26, −20 °C
2400
1.32
1.19
Figure 1. Minimum responsivity, window included. Tabulated every 10 nm in KD_response_min.csv.

--- page 3 of 4 ---
Kingsessing Instrument Company, OEM Components, Philadelphia, PA
DS-KD rev C, March 2026    page 3 of 4
Temperature
KD17
KD22
KD26
Shift of the long-wave edge with chip temperature
+0.8 nm/°C
+1.0 nm/°C
+1.0 nm/°C
Shunt resistance, factor lost per °C of warming
1.09
1.07
1.06
Dark current, factor gained per °C of warming
1.09
1.07
1.06
Responsivity short of the edge
under 0.1 %/°C
under 0.1 %/°C
under 0.1 %/°C
Example: a KD22-10 with a shunt resistance of 40 kΩ at 25 °C has 40 kΩ / 1.0710 = 20.3 kΩ at 35 °C. As the chip cools,
the part of the response curve beyond the peak slides to shorter wavelengths and the rest stays put. The factors hold
from −40 to +85 °C.
Figure 2. Left: minimum shunt resistance of uncooled parts against chip temperature. Right: typical capacitance against reverse bias at 25 °C.
Speed
Into 50 Ω the parts are limited by capacitance up to 1 GHz. Use the capacitance at bias to work out the −3 dB
frequency.

--- page 4 of 4 ---
Kingsessing Instrument Company, OEM Components, Philadelphia, PA
DS-KD rev C, March 2026    page 4 of 4
Cooler and thermistor, cooled parts
KD26-10T
KD26-10T2
KD26-30T2
Cooler current, maximum
1.4 A
1.0 A
1.1 A
Cooler voltage, maximum
0.9 V
1.1 V
2.0 V
Heatsink needed
9 °C/W or better
7 °C/W or better
4 °C/W or better
Thermistor at 25 °C
9 kΩ ± 5 %
9 kΩ ± 5 %
9 kΩ ± 5 %
Thermistor B constant
3,410 K
3,410 K
3,410 K
Time to reach temperature
30 s
45 s
70 s
Mechanical
Package
Header diameter
(mm)
Height to window
(mm)
Chip below window (mm)
Pins
Cathode
TO-46
5.4
2.7
1.5
3
pin 1
TO-5
9.1
4.2
2.2
3
pin 1
TO-37
14.0
9.8
2.4
6
pin 5
TO-8
15.3
10.0
2.6
6
pin 5
Handling
All parts are static sensitive, class 1A for KD17-03 and class 1B for the rest. Do not reverse the cooler supply. Clean
windows with isopropanol on a lint-free swab.
Related documents
AG-114, Where to use KD series detectors (in preparation). PL-26-KD, price list.
Datasheet changes: rev A, June 2025, first issue. Rev B, November 2025, KD17-30 moved to new header. Rev C, March
2026, KD26-30T2 added and KD26 minimum shunt resistance updated from 2025 production data.
```

## KD\_price\_list\_2026.xlsx

[Open the file](inputs/KD_price_list_2026.xlsx) · Excel workbook, 6 KB

**Sheet: KD list 2026**

| Kingsessing Instrument Company - OEM Components |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| KD series InGaAs photodiodes: list price, USD each, by annual quantity |   |   |   |   |   |   |   |
| List PL-26-KD, effective April 1, 2026. Internal. Questions: Folake Fox, OEM sales |   |   |   |   |   |   |   |
| Part | Order code | 1-9 | 10-99 | 100-999 | 1,000+ | Lead time (weeks) | Notes |
| KD17-03 | 920-1703-01 | 46 | 38 | 29 | 21 | 4 |   |
| KD17-10 | 920-1710-01 | 72 | 59 | 46 | 34 | 4 |   |
| KD17-30 | 920-1730-02 | 188 | 155 | 124 | 98 | 6 | -02 replaced -01 (old header) Nov 2025 |
| KD22-10 | 920-2210-01 | 214 | 178 | 142 | 112 | 6 |   |
| KD26-05 | 920-2605-01 | 236 | 196 | 158 | 127 | 8 |   |
| KD26-10 | 920-2610-01 | 268 | 224 | 181 | 146 | 8 |   |
| KD26-10T | 920-2610-11 | 462 | 398 | 334 | 285 | 12 | Thermistor fitted. Cooler drive not included |
| KD26-10T2 | 920-2610-21 | 598 | 515 | 438 | 376 | 14 | Thermistor fitted. Cooler drive not included |
| KD26-30T2 | 920-2630-21 | 985 | 860 | 742 | 655 | 16 | Built to order. Cooler drive not included |
| Price break is set by the quantity the customer expects to take in a year. |   |   |   |   |   |   |   |

## KD\_response\_min.csv

[Open the file](inputs/KD_response_min.csv) · CSV table, 7 KB

| wavelength\_nm | KD17\_25C\_A\_per\_W | KD22\_25C\_A\_per\_W | KD26\_25C\_A\_per\_W | KD26\_minus10C\_A\_per\_W | KD26\_minus20C\_A\_per\_W |
|---|---|---|---|---|---|
| 800 | 0.001 | 0.026 | 0.036 | 0.036 | 0.036 |
| 810 | 0.001 | 0.029 | 0.039 | 0.039 | 0.039 |
| 820 | 0.002 | 0.032 | 0.043 | 0.043 | 0.043 |
| 830 | 0.003 | 0.036 | 0.046 | 0.046 | 0.046 |
| 840 | 0.006 | 0.041 | 0.050 | 0.050 | 0.050 |
| 850 | 0.009 | 0.046 | 0.054 | 0.054 | 0.054 |
| 860 | 0.015 | 0.051 | 0.059 | 0.059 | 0.059 |
| 870 | 0.025 | 0.057 | 0.063 | 0.063 | 0.063 |
| 880 | 0.040 | 0.063 | 0.068 | 0.068 | 0.068 |
| 890 | 0.063 | 0.071 | 0.074 | 0.074 | 0.074 |
| 900 | 0.098 | 0.078 | 0.080 | 0.080 | 0.080 |
| 910 | 0.146 | 0.087 | 0.086 | 0.086 | 0.086 |
| 920 | 0.207 | 0.096 | 0.092 | 0.092 | 0.092 |
| 930 | 0.278 | 0.106 | 0.099 | 0.099 | 0.099 |
| 940 | 0.349 | 0.117 | 0.106 | 0.106 | 0.106 |
| 950 | 0.415 | 0.129 | 0.114 | 0.114 | 0.114 |
| 960 | 0.468 | 0.142 | 0.122 | 0.122 | 0.122 |
| 970 | 0.510 | 0.155 | 0.130 | 0.130 | 0.130 |
| 980 | 0.541 | 0.169 | 0.139 | 0.139 | 0.139 |
| 990 | 0.563 | 0.184 | 0.149 | 0.149 | 0.149 |
| 1000 | 0.579 | 0.200 | 0.158 | 0.158 | 0.158 |
| 1010 | 0.592 | 0.216 | 0.168 | 0.168 | 0.168 |
| 1020 | 0.602 | 0.234 | 0.179 | 0.179 | 0.179 |
| 1030 | 0.611 | 0.251 | 0.190 | 0.190 | 0.190 |
| 1040 | 0.618 | 0.269 | 0.201 | 0.201 | 0.201 |
| 1050 | 0.625 | 0.288 | 0.213 | 0.213 | 0.213 |
| 1060 | 0.632 | 0.307 | 0.225 | 0.225 | 0.225 |
| 1070 | 0.638 | 0.326 | 0.237 | 0.237 | 0.237 |
| 1080 | 0.644 | 0.345 | 0.249 | 0.249 | 0.249 |
| 1090 | 0.650 | 0.364 | 0.262 | 0.262 | 0.262 |
| 1100 | 0.656 | 0.383 | 0.275 | 0.275 | 0.275 |
| 1110 | 0.662 | 0.402 | 0.288 | 0.288 | 0.288 |
| 1120 | 0.668 | 0.421 | 0.302 | 0.302 | 0.302 |
| 1130 | 0.674 | 0.439 | 0.315 | 0.315 | 0.315 |
| 1140 | 0.680 | 0.457 | 0.329 | 0.329 | 0.329 |
| 1150 | 0.686 | 0.475 | 0.342 | 0.342 | 0.342 |
| 1160 | 0.692 | 0.491 | 0.356 | 0.356 | 0.356 |
| 1170 | 0.698 | 0.508 | 0.369 | 0.369 | 0.369 |
| 1180 | 0.704 | 0.524 | 0.383 | 0.383 | 0.383 |
| 1190 | 0.710 | 0.539 | 0.397 | 0.397 | 0.397 |
| 1200 | 0.716 | 0.554 | 0.410 | 0.410 | 0.410 |
| 1210 | 0.722 | 0.568 | 0.423 | 0.423 | 0.423 |
| 1220 | 0.728 | 0.581 | 0.437 | 0.437 | 0.437 |
| 1230 | 0.734 | 0.594 | 0.450 | 0.450 | 0.450 |
| 1240 | 0.740 | 0.607 | 0.463 | 0.463 | 0.463 |
| 1250 | 0.746 | 0.619 | 0.475 | 0.475 | 0.475 |
| 1260 | 0.752 | 0.630 | 0.488 | 0.488 | 0.488 |
| 1270 | 0.758 | 0.641 | 0.500 | 0.500 | 0.500 |
| 1280 | 0.764 | 0.651 | 0.512 | 0.512 | 0.512 |
| 1290 | 0.770 | 0.662 | 0.524 | 0.524 | 0.524 |
| 1300 | 0.776 | 0.671 | 0.535 | 0.535 | 0.535 |
| 1310 | 0.782 | 0.681 | 0.546 | 0.546 | 0.546 |
| 1320 | 0.788 | 0.690 | 0.557 | 0.557 | 0.557 |
| 1330 | 0.794 | 0.698 | 0.568 | 0.568 | 0.568 |
| 1340 | 0.800 | 0.707 | 0.579 | 0.579 | 0.579 |
| 1350 | 0.806 | 0.715 | 0.589 | 0.589 | 0.589 |
| 1360 | 0.812 | 0.723 | 0.599 | 0.599 | 0.599 |
| 1370 | 0.818 | 0.731 | 0.609 | 0.609 | 0.609 |
| 1380 | 0.824 | 0.738 | 0.618 | 0.618 | 0.618 |

… (142 more rows in the original file)

## KD\_use\_requests\_2026.xlsx

[Open the file](inputs/KD_use_requests_2026.xlsx) · Excel workbook, 9 KB

**Sheet: KD requests**

| OEM Components - requests for uses of KD series detectors, January to April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kept by Kyle Jenkins. Figures are what the customer gave us; light levels are after their optics. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Date in | How it came in | Company | What they want to do with it | Wavelengths | Least light on detector | Most light on detector | Bandwidth | Signal-to-noise wanted at least light | Spot on detector | Detector surroundings | Qty per year | Using today | Status | KJ notes |
| OE-26-009 | 2026-01-14 | Web form | Perkiomen Fiber Test | Handheld optical power meter for fiber crews | 1310, 1550 nm | -60 dBm | +3 dBm | 10 Hz | not given | not given | indoor | 200 | Bought-in Ge diode | Superseded | They came back with proper numbers, see 011 |
| OE-26-011 | 2026-02-03 | Phone, then web form | Perkiomen Fiber Test | Handheld optical power meter for fiber crews. Screw-on adapters, so the fiber end sits back from the detector and the light spreads | 1250 to 1650 nm | -70 dBm | +10 dBm | 10 Hz | 40:1 | 2.0 mm | 0 to 50 °C | 600 | Ge diode, drifts when warm | Live | One gain-switched preamp, they have that in hand |
| OE-26-012 | 2026-02-05 | Web form | Holmesburg Marking Systems | Watch every pulse out of a Q-switched 1064 nm marking laser through a leaky mirror and catch weak ones | 1064 nm | 0.5 mW peak | 4 mW peak | Needs to follow 2 ns edges (10-90 %) | 46 dB | 0.2 mm | 10 to 45 °C | 1500 | Silicon diode, too slow at 1064 | Live | DC coupled into a scope-type input |
| OE-26-014 | 2026-02-10 | Web form | Manayunk Bike Electronics | Rear-facing car detector | 1550 nm | ? | ? | ? | ? | ? | outdoor |   |   | Withdrawn | Went with radar |
| OE-26-015 | 2026-02-12 | Referral, gauge group | Brandywine Dryer Works | Moisture in pharma powder coming out of a fluid-bed dryer. Filter wheel with two reference bands and the water band | 1450, 1800, 1940 nm | 50 nW in the weakest band | 4 µW | 100 Hz | Noise no more than 0.1 % of the reading | 0.75 mm | 5 to 50 °C | 350 | PbS cell | Live | Close cousin of our own paper gauge |
| OE-26-016 | 2026-02-17 | Web form | Conshohocken Recovery Systems | Sort PET, PE and PP flake on a belt by the overtone bands. One detector per filter, 64 channels a machine | 1200, 1660, 1730 nm | 200 nW | 5 µW | 20 kHz | 200:1 | 0.7 mm | 5 to 45 °C | 900 | Camera, too costly per lane | Live | Same part in all channels please, they want one line item |
| OE-26-018 | 2026-02-24 | Sales visit | Dakota Line Survey | Drive-by methane leak finder. Tuned laser off the ground and back | 1653.7 nm | 90 nW | 50 µW | 10 kHz | 200:1 | 0.7 mm | -40 to +50 °C (roof box, no heater) | 400 | Nothing yet | Live |   |
| OE-26-019 | 2026-02-26 | Phone | Marcus Hook Stack Services | CO across a boiler flue with a tuned laser | 2330 nm (4292 cm-1) | 5 µW when the stack is dusty | 400 µW | 50 kHz | Noise no more than 0.05 % of the light level | 0.7 mm | -10 to +55 °C | 120 | Extractive analyzer | Live | Has 24 V and room for a cooler if needed |
| OE-26-020 | 2026-03-02 | Web form | Fishtown Wearables | Pulse oximeter clip | 660, 940 nm | 1 µW | 20 µW | 50 Hz | 500:1 | floods it | 0 to 40 °C | 10000 |   | Passed on | Silicon job. Gone to the KS team March 3 |
| OE-26-021 | 2026-03-04 | Web form | Cheltenham Air Controls | Room CO2 sensor for ventilation. Lamp, 10 cm path, filter | 4.26 µm | 2 µW | 2 µW | 10 Hz | 1000:1 | 0.8 mm | 0 to 50 °C | 20000 | Thermopile | Live | Would be our biggest order by a mile if it works |
| OE-26-022 | 2026-03-10 | E-mail | Bridesburg Strip &amp; Tube | Strip temperature in an induction preheat line | see e-mail | see e-mail | see e-mail | see e-mail | see e-mail | see e-mail | see e-mail | 80 | Contact thermocouples | Live | Jason Vargas, e-mail in folder |
| OE-26-024 | 2026-03-12 | Web form | Spruce Street Photomedicine | See the 1270 nm glow from singlet oxygen during light therapy, to meter the dose. Clinic use, on patients | 1270 nm | 0.05 pW | 5 pW | 1 Hz | 10:1 | 0.8 mm | 18 to 28 °C | 25 | Cooled photomultiplier | Live | Want to lose the photomultiplier. Medical |
| OE-26-025 | 2026-03-19 | Sales visit | Allegheny Ranging | Single-pulse range finder for survey drones, 1.5 km on dark ground | 1550 nm | 4 nW peak | 1 mW peak | 100 MHz | 8:1 | 0.2 mm | -40 to +70 °C | 3000 | Bought-in APD receiver | Live | Asked if a plain PIN would do to save money |
| OE-26-027 | 2026-03-26 | Phone | Pottstown Polymer Joining | Power monitor in a thulium laser head that welds clear plastic. Pick-off behind the turning mirror | 1940 nm | 0.2 mW | 6 mW | 20 kHz | 500:1 | 0.6 mm | 10 to 45 °C | 250 | Thermopile, too slow | Live | Pick-off ratio is fixed by the mirror |
| OE-26-028 | 2026-04-02 | Web form | Pocono Road Sensors | Pole-mounted ice, water and dry road sensor. Compares three bands off the surface | 1310, 1450, 1550 nm | 40 nW/cm² (the 1450 band on wet road) | 40 µW/cm² | 30 Hz | 450:1 | Evenly floods any size we fit | -35 to +60 °C | 1200 | Two-color unit, bought in | Live | Light is spread over the whole can, so count what lands on the chip |
| OE-26-030 | 2026-04-09 | E-mail | Lansdale Spectroscopy | Benchtop FT-NIR, second detector option | see e-mail | see e-mail | see e-mail | see e-mail | see e-mail | see e-mail | see e-mail | 150 | PbS, and bought-in cooled InGaAs | Live | Terrence Matthews, e-mail in folder |
| OE-26-031 | 2026-04-14 | Web form | Wynnefield Renal Devices | Clip-on skin hydration reading for dialysis patients | 1300, 1450 nm | 30 nW | 1 µW | 200 Hz | 3000:1 | 0.75 mm | 15 to 40 °C | 2000 | Nothing yet | Live | Medical |
| OE-26-033 | 2026-04-28 | Sales visit | Eddystone Gas Safety | Open-path HF alarm for refinery alkylation units. Trips the water curtain | 1278 nm | -43 dBm in fog | 1 mW | 10 kHz | Noise no more than 0.2 % of the light level | 0.7 mm | -25 to +55 °C | 220 | Ge diode | Live | Life safety |

## OE-26-022\_Bridesburg\_strip\_temperature.eml

[Open the file](inputs/OE-26-022_Bridesburg_strip_temperature.eml) · email, 1 KB

```
From: Jason Vargas <jvargas@bridesburgstrip.com>
To: Kyle Jenkins <kjenkins@kingsessing-inst.com>
Date: Tue, 10 Mar 2026 14:22:07 -0400
Subject: RE: Detector for strip temperature, your ref OE-26-022

Kyle,

Answers to your questions, in order.

- Strip is brass, 150 to 450 C where we look at it. Emissivity 0.30 in our band, near enough constant over that range. We measured it last summer against welded thermocouples.
- Band is a 2.0 to 2.4 micron filter, treat it as flat with square edges. Filter and lens together pass 65 %.
- We look at an 8 mm dia. spot on the strip, square on, from 600 mm. The lens has a 25 mm clear aperture. All the light from that spot gets through to the detector, in a 0.7 mm dia. image.
- Loop wants 20 Hz bandwidth.
- We need to be able to see a 1 C change. In other words noise of 1 C rms or better at 150 C, which is the hard end.
- The sensor box is bolted to the line frame. 5 to 50 C in there over the year. No cooling water, but there is mains power.

A shutter drops in between coils so we can re-zero, so don't worry about slow drift.

We have 40 stations and would fit two heads on each, so 80 to start and probably the same again each year while we do the other mills.

Jason Vargas
Controls Engineer
Bridesburg Strip & Tube
```

## OE-26-030\_Lansdale\_FT-NIR.eml

[Open the file](inputs/OE-26-030_Lansdale_FT-NIR.eml) · email, 1 KB

```
From: Terrence Matthews <t.matthews@lansdalespectro.com>
To: Kyle Jenkins <kjenkins@kingsessing-inst.com>
Date: Thu, 09 Apr 2026 09:48:31 -0400
Subject: OE-26-030 numbers for the FT-NIR option

Hi Kyle

Good to talk yesterday. Here is what the second detector has to live with.

Range: 10,000 to 4,000 cm-1, all of it. Please don't send me a part that gives up at 4,300, we have one of those.

Light: after the beamsplitter and a typical sample I get 3.5 uW usable signal at the weakest end of the spectrum, call it 3.5 uW flat across the range. Open beam is about 200 uW total.

Electronics: the interferogram sits inside 5 kHz. I would like 5000:1 in that bandwidth with the 3.5 uW.

Optics: off-axis parabola puts a 0.7 mm spot on the detector. I can't go much smaller.

Surroundings: lab bench, 15 to 35 C inside the instrument. I already have a cooler driver and thermistor input on the board from the old detector.

Quantity about 150 a year.

I do have some room on the lamp if it gets close. I could get maybe 50 % more light with the bigger source, it just costs us fan noise and lamp life. And nearly all our pharma people only care about 9,000 cm-1 down, for what that's worth.

Terrence Matthews
Lansdale Spectroscopy
```
