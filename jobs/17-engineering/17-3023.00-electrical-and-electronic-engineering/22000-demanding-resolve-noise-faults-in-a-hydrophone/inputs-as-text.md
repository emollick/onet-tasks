# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 529\_malia\_bench\_summary.eml

[Open the file](inputs/529_malia_bench_summary.eml) · email, 2 KB

```
From: Malia Okafor <malia@kaiwi-acoustics.com>
To: Teresa Sorensen <teresa@kaiwi-acoustics.com>
Date: Fri, 29 May 2026 16:41:00 -1000
Subject: KR-2 Rev C noise: where I got to

Hi Teresa,

Bench log and the PSD export are on the share. Short version before I'm off to Hilo for the weekend.

Low end. As built, all twelve boards are over the mask at 20 and 100 Hz with the 10 nF dummy on. I wondered about 1/f noise in U1, but I tried the 100M you had in the odds box for R3 on SN07 and it's a different animal. Dummy on, converted to pressure with -194.0 and the measured gain:

            mask    SN04 (2.2M)   SN07 (100M)
  20 Hz      47        49.7          36.3
  100 Hz     32        37.7          30.7
  1 kHz      31        29.2          29.0
  10 kHz     30        28.8          28.8

So SN07 passes all four points and it's flat right down to 5 Hz as a bonus. I've ordered enough 100M to do the rest, they're here already.

The whistle. Eight of the twelve have a line somewhere between 2 and 37 kHz. SN02, 05, 11 and 12 don't. It isn't coming in through the hydrophone side (R05). It goes away when I feed 5 V from the linear supply, so it's the buck, but I can't see how 510 kHz gets to 16 kHz. Taking multiples of 96 off it doesn't land on the right number. SN11 is so clean that I think it's assembly. I'd like to reflow the U4 corner on the bad ones and compare them with SN11 under the microscope. For what it's worth the peak on SN04 reads 41 on the pressure plot and the spec says 45, so we may be inside 4.2 already, it just sounds awful on headphones.

I also tried putting Zachary's 512 kHz on the SYNC pad from the function generator. SN09 cleaned up beautifully. SN07 took no notice at all, so I think that R33 pad needs looking at.

If you're happy I'll put 100M on the other eleven and start reflowing.

Malia
```

## 602\_zachary\_sync\_clock.eml

[Open the file](inputs/602_zachary_sync_clock.eml) · email, 1 KB

```
From: Zachary Munoz <zachary@kaiwi-acoustics.com>
To: Teresa Sorensen <teresa@kaiwi-acoustics.com>
Cc: Malia Okafor <malia@kaiwi-acoustics.com>
Date: Tue, 02 Jun 2026 10:18:00 -1000
Subject: Re: KR-2 Rev C noise: where I got to

Hi Teresa,

On the buck clock. PA8 already goes to the R33 pad, so once the 0 ohm is on I can drive SYNC from firmware. I've got 512.000 kHz running on my bench board now: the core clock is 64 MHz off Y1 and the timer divides it by 125. I picked 512 because MCLK over 24 is also 512, so the buck and the ADC line up and there's nothing left to beat.

The timer will divide the core clock by any whole number, so if you want something else just tell me. It can also count whatever is on PA12 instead of the core clock. MCLK comes in there today for the frame counter. Sharing the pin between the two is about half a day's work, not a big deal, I just haven't needed to.

The timer runs the whole time we're recording. 3.3 V square wave, 50% duty.

Other thing while I think of it: SYS_SENS_DB in the config is -174.0 (dBFS re 1 uPa) for every unit and goes straight into the WAV header. Nobody has touched it since Rev B.

Zachary
```

## KR2\_AFE\_RevC\_bench\_log.xlsx

[Open the file](inputs/KR2_AFE_RevC_bench_log.xlsx) · Excel workbook, 12 KB

**Sheet: Noise runs**

| KR-2 AFE Rev C - noise runs (PSDs in noise\_psd\_2026-05-28.csv) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Run | Date | Board | At J1 | Board changes from as-built | 5 V source | SYNC pad R33 | Remarks |
| R01 | 2026-05-26 | SN04 | Shorting plug | none | on-board buck | open | Under the mask at all four points |
| R02 | 2026-05-26 | SN04 | 10.0 nF C0G in shield can | none | on-board buck | open | 20 Hz and 100 Hz over. Line at 16.6 kHz |
| R03 | 2026-05-26 | SN04 | 4.7 nF C0G in shield can | none | on-board buck | open | Low end worse again with the smaller cap |
| R04 | 2026-05-27 | SN04 | PT-38 element s/n 1147 | none | on-board buck | open | Element hung on rubber bands in the bell jar, pumped down, 02:10. Reads 0.5 to 1 dB above R02 from 100 Hz to 1 kHz. Put it down to the jar and the building |
| R05 | 2026-05-27 | SN04 | 10.0 nF C0G | ADC input pins tied together and to VCM across C21 | on-board buck | open | Line still there, same height |
| R06 | 2026-05-27 | SN04 | 10.0 nF C0G | J3 link out | bench linear 5.00 V into J3 pin 2 | open | Line gone. Low end unchanged |
| R07 | 2026-05-28 | SN07 | 10.0 nF C0G | R3 = 100M | on-board buck | open | Low end way down. Line at 13.8 kHz. Hydrophone run on this board not done yet, bell jar out on loan |
| R08 | 2026-05-28 | SN09 | 10.0 nF C0G | none | on-board buck | 512.000 kHz from bench function generator (free-run 508.90) | 37 kHz line gone. Clean above 1 kHz. Small line left near 130 Hz, down with the hum |
| R09 | 2026-05-28 | SN11 | 10.0 nF C0G | none | on-board buck | open | Good board. No line anywhere |
| Room 25 C for all runs. 60 Hz and multiples are bench pickup; they are lower with the lid on and absent on battery in the tank. fs = 96 kHz throughout. |   |   |   |   |   |   |   |

**Sheet: Unit survey**

| All twelve boards, 10.0 nF C0G at J1, 25 C, buck free-running, 28 May 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Board | Buck frequency at TP7 (kHz) | Line in record, 20 Hz to 48 kHz (kHz) | Line peak on PSD (dBFS/Hz) | Noise at 100 Hz (dB re 1 uPa2/Hz) | U4 from | Remarks |
| SN01 | 509.86 | 25.68 | -133.1 | 37.7 | reel A |   |
| SN02 | 505.92 | none seen | - | 37.5 | reel A | clean |
| SN03 | 511.37 | 7.52 | -132.4 | 37.5 | reel A |   |
| SN04 | 510.62 | 16.51 | -132.8 | 37.6 | reel A |   |
| SN05 | 507.21 | none seen | - | 37.9 | reel A | clean |
| SN06 | 514.48 | 29.74 | -133.3 | 37.5 | reel A |   |
| SN07 | 513.15 | 13.82 | -131.7 | 30.7 | reel A | R3 changed to 100M on 28 May, others as built |
| SN08 | 510.03 | 23.66 | -132.6 | 37.6 | reel A |   |
| SN09 | 508.9 | 37.15 | -133 | 37.6 | reel B |   |
| SN10 | 512.21 | 2.55 | -132.2 | 37.3 | reel B | line very low, audible on headphones |
| SN11 | 504.32 | none seen | - | 37.5 | reel B | clean, best of the lot |
| SN12 | 506.77 | none seen | - | 37.2 | reel B | clean |
| Counter gate 1 s. Line frequency read off the PSD at the nearest bins. |   |   |   |   |   |   |

**Sheet: Temp and rate**

| Line position against temperature and sample rate, 10.0 nF at J1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Board | Sample rate (kHz) | Chamber (C) | Buck frequency at TP7 (kHz) | Line in record (kHz) | Remarks |
| SN04 | 96 | 15 | 511.13 | 10.39 |   |
| SN04 | 96 | 20 | 510.88 | 13.37 |   |
| SN04 | 96 | 25 | 510.62 | 16.55 |   |
| SN04 | 96 | 30 | 510.36 | 19.63 |   |
| SN04 | 96 | 35 | 510.11 | 22.69 |   |
| SN04 | 48 | 25 | 510.62 | 16.57 | Same line at the same place at half the sample rate |
| SN11 | 96 | 15 | 504.57 | none seen |   |
| SN11 | 96 | 35 | 504.07 | none seen |   |
| MCLK stays at 12.288 MHz for both sample rates. |   |   |   |   |   |

**Sheet: Response**

| Level in record, 10.0 mV rms sine fed through 10.0 nF C0G into J1 |   |   |
|---|---|---|
| Frequency (Hz) | SN04 as built (dBFS) | SN07 R3 = 100M (dBFS) |
| 5 | -25.28 | -20.43 |
| 10 | -21.9 | -20.07 |
| 20 | -20.52 | -20.02 |
| 50 | -20.06 | -19.98 |
| 100 | -20 | -19.94 |
| 1000 | -19.97 | -19.96 |
| 10000 | -19.95 | -19.98 |
| 20000 | -20 | -19.99 |
| 40000 | -20.1 | -20.13 |
| Source 50 ohm. Full scale = 2.00 Vrms differential at the ADC. |   |   |

**Sheet: Clip levels**

| Where each stage clips, 1 kHz sine into J1 through 10.0 nF, SN04, AVDD 5.00 V, VMID 2.50 V |   |   |
|---|---|---|
| Point | Clips at (about VMID) | Remarks |
| TP3, output of U1 | +2.36 V / -2.34 V | Read with ADC clipping ignored |
| ADC full scale | 2.83 V peak differential | Reached with 1.41 V peak at TP3 |
| TP5, after C12 | follows TP3 |   |
| 1 kHz only. No low-frequency overload run has been done on any board. |   |   |

**Sheet: Battery current**

| Average current from a 14.4 V bench supply, recording continuously at 96 kHz, card writes included, 1 h averages |   |   |   |   |   |
|---|---|---|---|---|---|
| Board | Setup | R31 | Buck frequency (kHz) | Current at 14.4 V (mA) | Line in record |
| SN04 | as built, free-running | 49.9k | 510.62 | 20.6 | 16.6 kHz |
| SN09 | as built, free-running | 49.9k | 508.9 | 20.6 | 37.2 kHz |
| SN09 | 512.000 kHz from generator on R33 pad | 49.9k | 512 | 21.4 | see R08 |
| SN07 | 512.000 kHz from generator on R33 pad | 49.9k | 513.15 | 20.6 | 13.8 kHz. Took no notice of the generator. Check the R33 joint |
| SN05 | RT changed | 23.2k | 1090.6 | 23.7 | none seen. R31 put back to 49.9k after |
| SN05 | linear regulator board in place of buck | - | - | 54.8 | none seen |
| Pack: 16 x D lithium thionyl chloride, 4S4P, 14.4 V nominal, 19.0 Ah per cell. House derating 0.85 on capacity for temperature, rate and self-discharge. |   |   |   |   |   |

## KR2\_AFE\_RevC\_schematic.pdf

[Open the file](inputs/KR2_AFE_RevC_schematic.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
Kaiwi Acoustics LLC, Honolulu
KR-2 analogue front end: signal path
KR2-AFE-SCH   Rev C   12 Mar 2026
Sheet 1 of 2
T. Sorensen
J1
PT-38
shield
R1  100
R3
2.20M
VMID
0603
D1
clamp, <5 pA
+
–
U1
CA8610
AVDD 5.0 V
R5  2.00k
R4
221
VMID
TP3
C12  1.0 µF film
R12
100k
VMID
TP5
U2  CA4940
differential driver, gain 2.00
AVDD 5.0 V
R18  47.0
R19  47.0
C21
2.2 nF
U3  TA5388
24-bit delta-sigma ADC
AIN+
AIN–
AVDD 5.0 V (also sets VREF)
I2S
MCLK
sheet 2
U7  CA2025
2.50 V buffered reference
VMID
C30
10 µF
AVDD
Notes
1. Resistors 1 %, 0402 unless marked. Capacitors C0G or film in the signal path.
2. U3 full scale 2.00 Vrms differential (2.83 V peak).
3. Guard ring round R1, R3, D1 and U1 pin 3 is driven from U1 pin 4.
4. Board is conformal coated after test. Clean under R3 before coating.
5. R4 and R5 return to buffered VMID. U1 gain is 1 + R5/R4 down to DC.
ANALOGUE SIGNAL PATH

--- page 2 of 2 ---
Kaiwi Acoustics LLC, Honolulu
KR-2 analogue front end: power and clocks
KR2-AFE-SCH   Rev C   12 Mar 2026
Sheet 2 of 2
T. Sorensen
POWER AND CLOCKS
J2
pack 14.4 V
C40
10 µF 35 V
U4  RP4012
buck regulator
VIN
SW
SYNC
FB
RT
TP7
L3  47 µH
C43
22 µF
feedback divider inside U4, 5.00 V part
J3
link 1-2
+5V
FB1  600 Ω @ 100 MHz
C44
10 µF
C45
100 nF
AVDD 5.0 V
U5  3.3 V LDO
DVDD 3.3 V (U6, Y2, card)
R31
49.9k
R33  0 Ω  NOT FITTED
R32
100k
U6
microcontroller
PA8  timer out
OSC_IN
I2S
PA12  count in
Y1
8.000 MHz crystal
±30 ppm
Y2
12.288 MHz oscillator
±25 ppm
U3  TA5388
ADC, sheet 1
MCLK
I2S
MCLK
Notes
1. U4 runs at the RT frequency when SYNC is low. R32 holds SYNC low with R33 open.
2. U6 core clock is 64.000 MHz, by PLL from Y1.
3. U6 PA12 takes MCLK for the frame counter.
4. R31, R32, R33 are 0402.
```

## KR2\_datasheet\_extracts.pdf

[Open the file](inputs/KR2_datasheet_extracts.pdf) · PDF, 89 KB

```
--- page 1 of 4 ---
Kaiwi Acoustics LLC - data sheet extracts for KR-2 AFE Rev C
1 of 4
PALI TRANSDUCER PT-38 spherical hydrophone element
Data sheet PT-38-04, with lot calibration for Kaiwi Acoustics order KA-2231
A 38 mm air-backed sphere of lead zirconate titanate with a 0.3 m moulded pigtail. Figures are at the pigtail connector.
Parameter
Min
Typ
Max
Unit
Conditions
Open-circuit receiving sensitivity
-195.0
-194.0
-193.0
dB re 1
V/µPa
quasi-static to 40 kHz
Capacitance
9.2
10.2
11.2
nF
1 kHz, 0.1 V, 22 C
Dissipation factor, tan δ
0.018
0.022
1 kHz, 0.1 V, 22 C
Insulation resistance
20
GΩ
50 V, dry
Resonance
62
kHz
in water
Operating depth
900
m
Sensitivity change with temperature
-0.02
dB/C
0 to 35 C
Lot calibration, 19 January 2026
Serial
Sensitivity, 1 kHz (dB
re 1 V/µPa)
Capacitance
(nF)
tan δ
Serial
Sensitivity, 1 kHz (dB
re 1 V/µPa)
Capacitance
(nF)
tan δ
1141
-194.1
10.1
0.018
1147
-194.0
10.2
0.018
1142
-193.9
10.3
0.019
1148
-194.1
10.0
0.018
1143
-194.0
10.2
0.018
1149
-194.0
10.3
0.017
1144
-194.2
10.0
0.018
1150
-193.8
10.4
0.018
1145
-193.9
10.2
0.017
1151
-194.0
10.2
0.018
1146
-194.0
10.3
0.018
1152
-194.1
10.1
0.019
The element is a capacitor to the circuit. Keep the amplifier close to it. Do not exceed 40 V at the terminals.
Capacitance and dissipation factor are little changed from 10 Hz to 10 kHz.

--- page 2 of 4 ---
Kaiwi Acoustics LLC - data sheet extracts for KR-2 AFE Rev C
2 of 4
CASCADE ANALOG CA8610 JFET-input operational amplifier
Extract, data sheet CA8610 rev F, pages 3 and 7
Parameter
Min
Typ
Max
Unit
Conditions
Input voltage noise density
9.0
nV/√Hz
f = 20 Hz
5.7
nV/√Hz
f = 100 Hz
4.6
5.5
nV/√Hz
f = 1 kHz
4.5
nV/√Hz
f = 10 kHz
Input current noise density
3
fA/√Hz
f = 100 Hz
Input bias current
3
25
pA
25 C
120
pA
45 C
Input offset voltage
0.2
0.8
mV
25 C
Output swing from either rail
0.14
0.20
V
2 kΩ to mid-supply, 5 V
supply
Gain bandwidth
18
MHz
gain of 10
Supply voltage
4.5
16
V
single supply
Supply current
3.1
3.8
mA
Figure 7. Input voltage noise density

--- page 3 of 4 ---
Kaiwi Acoustics LLC - data sheet extracts for KR-2 AFE Rev C
3 of 4
CASCADE ANALOG CA4940 fully differential driver
Extract, data sheet CA4940 rev B, page 4. Gain set by internal 1 kΩ network
Parameter
Min
Typ
Max
Unit
Conditions
Differential gain, single-ended input
1.99
2.00
2.01
V/V
Output noise density, differential
26
nV/√Hz
gain of 2, 20 Hz to 100
kHz, network included
Output swing, differential
8.4
V pk-pk
5 V supply
TESSERA TA5388 24-bit delta-sigma ADC
Extract, data sheet TA5388 rev D, pages 5, 6 and 11. VREF derived from AVDD
Parameter
Min
Typ
Max
Unit
Conditions
Full-scale input, differential
1.96
2.00
2.04
Vrms
AVDD = 5.00 V
Noise density, inputs at VCM
36
nV/√Hz
differential, either speed
mode
Dynamic range, A-weighted
110
113
dB
20 Hz to 20 kHz
MCLK frequency
12.288
MHz
Digital high-pass, -3 dB
1.0
Hz
always on
Clocking
Speed mode
Output sample rate fs
MCLK/fs
Modulator sampling rate
Single
48 kHz
256
128 fs
Double
96 kHz
128
64 fs
Digital decimation filter
Item
Double speed, fs = 96 kHz
Passband, ±0.01 dB
0 to 0.454 fs
Stopband edge
0.546 fs
Stopband attenuation
97 dB minimum
Group delay
20/fs

--- page 4 of 4 ---
Kaiwi Acoustics LLC - data sheet extracts for KR-2 AFE Rev C
4 of 4
ROCKFALL POWER RP4012-5.0 step-down regulator
Extract, data sheet RP4012 rev 3, pages 4, 9 and 10
Parameter
Min
Typ
Max
Unit
Conditions
Input voltage
5.5
36
V
Output current
0.5
A
Switching frequency range
0.2
2.2
MHz
set by RT
Switching frequency accuracy
-8
+8
%
RT 1 %, all units, -40 to
85 C
Frequency drift
-100
ppm/C
25 C reference
SYNC frequency range
0.25
2.4
MHz
SYNC input high / low
1.5
0.4
V
high minimum / low
maximum
SYNC duty cycle
20
80
%
Setting the switching frequency
fSW (kHz) = 25 450 / RT (kΩ). The oscillator runs at constant frequency with load current above 15 mA and skips
pulses below that when SYNC is held low.
Synchronising
The RP4012 locks its turn-on edge to the rising edge at SYNC. Choose RT so that the programmed free-running
frequency is at least 10 % below the SYNC frequency. If the clock at SYNC is slower than the free-running oscillator
the part ignores it and free-runs. Pulse skipping and discontinuous operation are disabled while a valid clock is
present. SYNC may be up to twice the free-running frequency.
Choosing the inductor
For 5 V output use 22 to 100 µH from 400 kHz to 1 MHz.
Figure 12. Efficiency against frequency, 14 V in, 5 V at 50 mA, free-running
```

## LMSC-PS-014\_rev2\_recorder\_spec.docx

[Open the file](inputs/LMSC-PS-014_rev2_recorder_spec.docx) · Word document, 38 KB

#### Seabed Acoustic Recorder: Performance Specification

Leeward Marine Soundscape Cooperative, Waianae, Hawaii  
Prepared by Grace Grant, program manager. Supplier: Kaiwi Acoustics LLC, Honolulu. Quantity: 12.

##### 1 Purpose

Twelve recorders will sit on the seabed along the leeward coast of Oahu for one winter. The records support three studies: humpback song and chorus level (about 80 Hz to 4 kHz), fish chorus at night (100 to 800 Hz), and the time that small-vessel noise stays above the background at each site. Statistics are taken on the 5th, 50th and 95th percentile levels in third-octave bands.

##### 2 Scope of supply

Each recorder comprises a housing, a Pali Transducer PT-38 hydrophone element on the end cap, the KR-2 electronics, a battery pack and a bottom frame. The hydrophone, housing and pack were accepted at the December 2025 review and are not open to change under this order.

##### 3 Conditions of use

| Item                          | Value                                                                                       |
|-------------------------------|---------------------------------------------------------------------------------------------|
| Deployment                    | 1 November 2026 to 28 February 2027, no service visit                                       |
| Depth                         | 22 to 35 m, bottom mounted                                                                  |
| Water temperature             | 22 to 28 C                                                                                  |
| Deck and transit temperature  | 10 to 45 C, recorder off                                                                    |
| Near-bottom current           | up to 0.6 m/s; element is behind a flow shield                                              |
| Wave pressure at the recorder | up to 12 kPa peak about the mean, at any period from 9 to 18 s (winter hindcast, all sites) |
| Biofouling                    | light; antifouling tape on the end cap                                                      |

##### 4 Performance

The following apply with the PT-38 fitted, under all conditions in Section 3. Pressures are in water, re 1 µPa.

[TABLE]

##### 5 Records

Files are 24-bit WAV at 96 kHz, 10 minutes each, with serial number, start time (UTC), depth, temperature and system sensitivity in the header.

##### 6 Acceptance

The program manager will visit the supplier’s shop to see results for all twelve recorders against each line of Section 4. Results may be by test, or by analysis backed by test where a line cannot be measured in the shop.

##### 7 Deviations

A request to deviate from a line in Section 4 is to be in writing before acceptance, stating the value that will be met, the reason, and the effect on the studies in Section 1. The program manager may grant it for the order.

## field\_trial\_ambient\_percentiles.csv

[Open the file](inputs/field_trial_ambient_percentiles.csv) · CSV table, 1 KB

| # KR-2 SN04 (Rev C as built) seabed trial | Maili | 27.5 m | 9-15 May 2026. 148 h | 1-s averages |
|---|---|---|---|---|
| # third-octave band spectrum levels | dB re 1 uPa^2/Hz | converted with SYS\_SENS\_DB -174.0. Own vessel and diver noise cut (first 2 h | last 1 h) |   |
| band\_centre\_hz | P01 | P05 | P50 | P95 |
| 20 | 67.9 | 70.8 | 77.9 | 88.8 |
| 25 | 65.8 | 68.6 | 76.0 | 87.6 |
| 31.5 | 63.6 | 66.4 | 74.2 | 83.4 |
| 40 | 62.0 | 65.2 | 72.7 | 81.8 |
| 50 | 60.8 | 63.9 | 70.2 | 81.0 |
| 63 | 58.9 | 62.1 | 68.5 | 78.4 |
| 80 | 58.6 | 61.6 | 69.0 | 80.6 |
| 100 | 56.7 | 59.4 | 66.2 | 78.0 |
| 125 | 55.0 | 57.9 | 65.2 | 75.4 |
| 160 | 55.0 | 58.6 | 65.4 | 75.8 |
| 200 | 54.3 | 57.7 | 64.5 | 74.4 |
| 250 | 53.6 | 56.6 | 64.3 | 73.8 |
| 315 | 52.7 | 56.0 | 63.6 | 73.0 |
| 400 | 52.3 | 55.7 | 62.1 | 71.9 |
| 500 | 51.7 | 54.8 | 61.5 | 72.2 |
| 630 | 53.1 | 56.1 | 63.0 | 73.7 |
| 800 | 53.2 | 56.3 | 62.5 | 72.0 |
| 1000 | 52.8 | 56.0 | 62.5 | 71.0 |
| 1250 | 54.6 | 58.2 | 65.8 | 73.4 |
| 1600 | 56.2 | 59.5 | 66.8 | 73.5 |
| 2000 | 56.8 | 59.9 | 66.3 | 76.2 |
| 2500 | 57.6 | 60.9 | 67.6 | 76.0 |
| 3150 | 58.6 | 61.6 | 68.6 | 75.5 |
| 4000 | 59.5 | 63.3 | 70.3 | 77.5 |
| 5000 | 59.6 | 62.5 | 69.9 | 77.0 |
| 6300 | 58.9 | 61.8 | 68.9 | 75.9 |
| 8000 | 58.0 | 61.1 | 67.8 | 77.0 |
| 10000 | 57.1 | 60.2 | 67.5 | 74.5 |
| 12500 | 55.6 | 58.5 | 65.9 | 72.5 |
| 16000 | 53.0 | 55.9 | 63.6 | 71.1 |
| 20000 | 52.2 | 55.0 | 62.8 | 70.1 |
| 25000 | 49.9 | 52.9 | 60.2 | 67.6 |
| 31500 | 47.9 | 50.7 | 58.2 | 65.9 |
| 40000 | 44.9 | 47.7 | 55.1 | 61.0 |

## field\_trial\_pressure\_bursts.csv

[Open the file](inputs/field_trial_pressure_bursts.csv) · CSV table, 855 KB

| # KR-2 SN04 onboard depth sensor | 1 Hz | 1024-s burst every 6 h | HST. pressure\_dbar is gauge (surface=0). 1 dbar = 10 kPa |
|---|---|---|---|
| burst | time\_hst | pressure\_dbar | water\_temp\_c |
| 1 | 2026-05-09 12:00:00 | 27.958 | 25.58 |
| 1 | 2026-05-09 12:00:01 | 28.065 | 25.56 |
| 1 | 2026-05-09 12:00:02 | 28.140 | 25.57 |
| 1 | 2026-05-09 12:00:03 | 28.184 | 25.57 |
| 1 | 2026-05-09 12:00:04 | 28.170 | 25.56 |
| 1 | 2026-05-09 12:00:05 | 28.083 | 25.54 |
| 1 | 2026-05-09 12:00:06 | 27.983 | 25.59 |
| 1 | 2026-05-09 12:00:07 | 27.906 | 25.56 |
| 1 | 2026-05-09 12:00:08 | 27.858 | 25.57 |
| 1 | 2026-05-09 12:00:09 | 27.800 | 25.56 |
| 1 | 2026-05-09 12:00:10 | 27.722 | 25.57 |
| 1 | 2026-05-09 12:00:11 | 27.716 | 25.56 |
| 1 | 2026-05-09 12:00:12 | 27.773 | 25.56 |
| 1 | 2026-05-09 12:00:13 | 27.883 | 25.58 |
| 1 | 2026-05-09 12:00:14 | 27.985 | 25.57 |
| 1 | 2026-05-09 12:00:15 | 28.010 | 25.58 |
| 1 | 2026-05-09 12:00:16 | 28.032 | 25.55 |
| 1 | 2026-05-09 12:00:17 | 28.085 | 25.54 |
| 1 | 2026-05-09 12:00:18 | 28.143 | 25.57 |
| 1 | 2026-05-09 12:00:19 | 28.119 | 25.56 |
| 1 | 2026-05-09 12:00:20 | 28.041 | 25.56 |
| 1 | 2026-05-09 12:00:21 | 27.985 | 25.57 |
| 1 | 2026-05-09 12:00:22 | 27.948 | 25.55 |
| 1 | 2026-05-09 12:00:23 | 27.890 | 25.57 |
| 1 | 2026-05-09 12:00:24 | 27.807 | 25.57 |
| 1 | 2026-05-09 12:00:25 | 27.778 | 25.56 |
| 1 | 2026-05-09 12:00:26 | 27.788 | 25.57 |
| 1 | 2026-05-09 12:00:27 | 27.788 | 25.57 |
| 1 | 2026-05-09 12:00:28 | 27.790 | 25.56 |
| 1 | 2026-05-09 12:00:29 | 27.810 | 25.57 |
| 1 | 2026-05-09 12:00:30 | 27.892 | 25.56 |
| 1 | 2026-05-09 12:00:31 | 28.020 | 25.56 |
| 1 | 2026-05-09 12:00:32 | 28.119 | 25.55 |
| 1 | 2026-05-09 12:00:33 | 28.173 | 25.57 |
| 1 | 2026-05-09 12:00:34 | 28.155 | 25.57 |
| 1 | 2026-05-09 12:00:35 | 28.101 | 25.57 |
| 1 | 2026-05-09 12:00:36 | 28.069 | 25.58 |
| 1 | 2026-05-09 12:00:37 | 28.010 | 25.58 |
| 1 | 2026-05-09 12:00:38 | 27.936 | 25.57 |
| 1 | 2026-05-09 12:00:39 | 27.868 | 25.55 |
| 1 | 2026-05-09 12:00:40 | 27.793 | 25.55 |
| 1 | 2026-05-09 12:00:41 | 27.738 | 25.58 |
| 1 | 2026-05-09 12:00:42 | 27.720 | 25.56 |
| 1 | 2026-05-09 12:00:43 | 27.766 | 25.58 |
| 1 | 2026-05-09 12:00:44 | 27.845 | 25.58 |
| 1 | 2026-05-09 12:00:45 | 27.920 | 25.54 |
| 1 | 2026-05-09 12:00:46 | 27.978 | 25.57 |
| 1 | 2026-05-09 12:00:47 | 28.001 | 25.56 |
| 1 | 2026-05-09 12:00:48 | 28.027 | 25.56 |
| 1 | 2026-05-09 12:00:49 | 28.082 | 25.56 |
| 1 | 2026-05-09 12:00:50 | 28.105 | 25.58 |
| 1 | 2026-05-09 12:00:51 | 28.099 | 25.56 |
| 1 | 2026-05-09 12:00:52 | 28.051 | 25.57 |
| 1 | 2026-05-09 12:00:53 | 27.957 | 25.57 |
| 1 | 2026-05-09 12:00:54 | 27.906 | 25.57 |
| 1 | 2026-05-09 12:00:55 | 27.877 | 25.58 |
| 1 | 2026-05-09 12:00:56 | 27.858 | 25.56 |
| 1 | 2026-05-09 12:00:57 | 27.863 | 25.57 |

… (24,518 more rows in the original file)

## noise\_psd\_2026-05-28.csv

[Open the file](inputs/noise_psd_2026-05-28.csv) · CSV table, 1.3 MB

| # KR-2 AFE Rev C noise runs - exported from bench capture script psd\_export v1.7 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # captures 2026-05-26 to 2026-05-28 | operator M. Okafor. Run conditions: see bench log workbook | tab Noise runs |   |   |   |   |   |   |   |
| # fs=96000 Hz  NFFT=32768  window=Hann  overlap=50%  averages=380  one-sided PSD |   |   |   |   |   |   |   |   |   |
| # units: dBFS/Hz | where 0 dBFS = rms of a full-scale sine at the ADC input (2.00 Vrms differential) |   |   |   |   |   |   |   |   |
| freq\_hz | R01 | R02 | R03 | R04 | R05 | R06 | R07 | R08 | R09 |
| 2.93 | -135.10 | -116.58 | -116.07 | -116.46 | -155.38 | -116.64 | -124.50 | -116.58 | -116.50 |
| 5.86 | -136.98 | -116.54 | -115.23 | -117.02 | -154.90 | -116.35 | -128.87 | -117.21 | -117.02 |
| 8.79 | -137.76 | -118.76 | -115.78 | -118.38 | -155.08 | -118.60 | -131.69 | -118.46 | -118.29 |
| 11.72 | -138.98 | -120.00 | -116.50 | -120.23 | -154.79 | -120.25 | -133.57 | -120.00 | -119.83 |
| 14.65 | -139.11 | -121.90 | -117.39 | -121.32 | -154.85 | -121.52 | -134.83 | -121.29 | -121.97 |
| 17.58 | -139.98 | -122.47 | -118.07 | -122.94 | -155.28 | -123.17 | -136.29 | -122.84 | -122.61 |
| 20.51 | -140.42 | -123.61 | -119.04 | -123.63 | -155.14 | -123.88 | -137.24 | -123.57 | -123.58 |
| 23.44 | -140.60 | -125.08 | -119.62 | -124.85 | -154.80 | -125.19 | -138.09 | -124.62 | -124.84 |
| 26.37 | -140.90 | -125.30 | -120.44 | -125.68 | -154.95 | -125.54 | -139.07 | -125.42 | -125.81 |
| 29.30 | -141.43 | -126.67 | -121.28 | -126.74 | -155.10 | -126.78 | -139.22 | -126.23 | -126.57 |
| 32.23 | -141.50 | -127.62 | -121.33 | -127.12 | -155.14 | -127.37 | -139.77 | -126.92 | -127.61 |
| 35.16 | -142.34 | -128.19 | -121.99 | -127.81 | -154.91 | -128.06 | -140.14 | -128.13 | -128.03 |
| 38.09 | -141.85 | -129.15 | -123.50 | -128.75 | -154.96 | -129.03 | -140.71 | -128.80 | -128.59 |
| 41.02 | -142.46 | -129.45 | -123.13 | -129.17 | -155.08 | -128.93 | -140.31 | -129.44 | -129.53 |
| 43.95 | -142.24 | -129.71 | -123.63 | -129.48 | -154.79 | -129.80 | -140.82 | -129.88 | -129.87 |
| 46.88 | -142.24 | -130.20 | -124.39 | -129.94 | -155.24 | -130.22 | -141.20 | -129.98 | -130.17 |
| 49.80 | -142.57 | -130.98 | -125.17 | -130.76 | -155.08 | -131.13 | -141.22 | -131.10 | -131.16 |
| 52.73 | -142.76 | -131.48 | -125.32 | -130.90 | -155.06 | -131.18 | -141.33 | -131.39 | -131.54 |
| 55.66 | -141.86 | -131.13 | -125.59 | -131.80 | -154.15 | -131.29 | -132.55 | -131.71 | -131.67 |
| 58.59 | -137.09 | -127.06 | -121.66 | -128.58 | -147.80 | -126.92 | -120.41 | -126.96 | -127.62 |
| 61.52 | -137.65 | -127.53 | -122.21 | -129.05 | -148.11 | -126.64 | -120.38 | -127.49 | -127.85 |
| 64.45 | -142.16 | -132.85 | -126.55 | -132.14 | -154.32 | -132.28 | -133.58 | -132.41 | -132.91 |
| 67.38 | -142.86 | -133.15 | -127.22 | -132.64 | -155.03 | -133.27 | -142.04 | -133.27 | -133.52 |
| 70.31 | -142.91 | -133.46 | -127.88 | -133.08 | -154.94 | -133.86 | -142.46 | -133.74 | -133.29 |
| 73.24 | -143.00 | -133.98 | -128.00 | -132.98 | -154.94 | -134.01 | -142.54 | -133.77 | -134.26 |
| 76.17 | -143.02 | -134.11 | -128.11 | -133.68 | -154.83 | -134.64 | -142.60 | -134.26 | -134.23 |
| 79.10 | -143.45 | -134.22 | -128.27 | -133.57 | -154.73 | -134.46 | -142.58 | -134.80 | -134.67 |
| 82.03 | -143.59 | -134.55 | -128.95 | -134.32 | -155.39 | -134.72 | -142.69 | -134.92 | -135.07 |
| 84.96 | -143.94 | -135.27 | -129.54 | -134.46 | -154.48 | -134.98 | -143.07 | -135.17 | -134.94 |
| 87.89 | -143.42 | -135.30 | -129.29 | -134.67 | -155.02 | -135.56 | -143.13 | -135.18 | -134.91 |
| 90.82 | -143.50 | -135.69 | -129.69 | -135.11 | -154.89 | -135.94 | -143.07 | -135.63 | -135.54 |
| 93.75 | -143.74 | -136.04 | -129.63 | -135.22 | -154.85 | -135.72 | -142.67 | -135.66 | -136.17 |
| 96.68 | -143.79 | -136.03 | -130.20 | -135.19 | -154.89 | -136.13 | -143.41 | -136.01 | -136.06 |
| 99.61 | -143.95 | -136.25 | -130.30 | -135.63 | -154.95 | -136.09 | -143.38 | -136.54 | -136.39 |
| 102.54 | -143.56 | -136.61 | -130.81 | -136.00 | -154.86 | -136.55 | -143.13 | -136.51 | -136.76 |
| 105.47 | -143.43 | -136.23 | -130.88 | -136.20 | -155.34 | -136.62 | -143.39 | -136.72 | -137.08 |
| 108.40 | -144.00 | -136.71 | -131.01 | -135.85 | -154.89 | -136.68 | -143.70 | -136.74 | -137.08 |
| 111.33 | -143.88 | -137.24 | -131.35 | -136.79 | -155.06 | -137.24 | -143.66 | -137.20 | -137.60 |
| 114.26 | -143.97 | -137.11 | -131.40 | -136.33 | -155.04 | -137.42 | -143.61 | -137.06 | -136.94 |
| 117.19 | -142.14 | -136.39 | -130.97 | -135.99 | -153.35 | -135.88 | -135.46 | -136.51 | -136.29 |
| 120.12 | -140.11 | -134.25 | -129.65 | -135.07 | -150.33 | -132.78 | -130.48 | -134.52 | -133.97 |
| 123.05 | -142.96 | -136.59 | -131.94 | -136.18 | -153.51 | -135.61 | -136.24 | -136.93 | -136.25 |
| 125.98 | -144.00 | -138.05 | -132.16 | -137.29 | -154.63 | -138.07 | -143.27 | -136.28 | -137.96 |
| 128.91 | -143.97 | -138.38 | -132.51 | -137.23 | -155.27 | -138.20 | -143.82 | -126.34 | -138.15 |
| 131.84 | -143.66 | -138.18 | -132.77 | -137.60 | -154.77 | -138.12 | -143.88 | -126.51 | -138.03 |
| 134.77 | -144.03 | -138.52 | -132.71 | -137.51 | -155.23 | -138.17 | -143.73 | -136.03 | -138.63 |
| 137.70 | -143.93 | -138.16 | -133.03 | -137.91 | -154.85 | -138.34 | -143.61 | -138.24 | -138.78 |
| 140.62 | -143.86 | -138.50 | -133.07 | -137.49 | -154.75 | -138.20 | -143.26 | -138.57 | -138.97 |
| 143.55 | -144.32 | -138.37 | -133.42 | -137.66 | -154.65 | -139.25 | -143.80 | -138.41 | -138.92 |
| 146.48 | -144.11 | -138.96 | -133.29 | -138.39 | -154.78 | -139.00 | -143.52 | -138.85 | -139.59 |
| 149.41 | -144.21 | -138.66 | -133.93 | -137.93 | -154.63 | -138.99 | -143.65 | -139.11 | -139.54 |
| 152.34 | -143.97 | -139.29 | -134.06 | -138.37 | -155.28 | -139.21 | -143.88 | -138.76 | -139.09 |
| 155.27 | -144.07 | -139.69 | -134.04 | -138.70 | -155.38 | -139.44 | -144.22 | -139.23 | -139.43 |
| 158.20 | -144.33 | -139.45 | -134.21 | -138.54 | -154.91 | -139.06 | -143.92 | -139.78 | -139.44 |
| 161.13 | -144.40 | -139.14 | -134.52 | -138.55 | -154.23 | -139.25 | -143.92 | -139.45 | -139.31 |

… (16,328 more rows in the original file)

## parts\_on\_hand\_2026-06-05.xlsx

[Open the file](inputs/parts_on_hand_2026-06-05.xlsx) · Excel workbook, 6 KB

**Sheet: Drawer**

| Parts on hand for KR-2 rework, counted 5 June 2026 |   |   |   |
|---|---|---|---|
| Item | Size | Count | Remarks |
| Resistor 0 ohm jumper | 0402 | 180 |   |
| Resistor 47.0 1% | 0402 | 95 |   |
| Resistor 100 1% | 0402 | 140 |   |
| Resistor 221 1% | 0402 | 88 |   |
| Resistor 1.00k 1% | 0402 | 160 |   |
| Resistor 1.21k 1% | 0402 | 64 |   |
| Resistor 1.50k 1% | 0402 | 73 |   |
| Resistor 1.74k 1% | 0402 | 41 |   |
| Resistor 2.00k 1% | 0402 | 66 | used for R5 |
| Resistor 10.0k 1% | 0402 | 210 |   |
| Resistor 23.2k 1% | 0402 | 19 | bought for buck trial |
| Resistor 49.9k 1% | 0402 | 52 | used for R31 |
| Resistor 52.3k 1% | 0402 | 38 |   |
| Resistor 56.2k 1% | 0402 | 45 |   |
| Resistor 59.0k 1% | 0402 | 47 |   |
| Resistor 64.9k 1% | 0402 | 30 |   |
| Resistor 100k 1% | 0402 | 190 |   |
| Resistor 1.00M 1% | 0603 | 60 |   |
| Resistor 2.20M 1% | 0603 | 71 | used for R3 |
| Resistor 4.70M 1% | 0603 | 35 |   |
| Resistor 10.0M 1% | 0603 | 44 |   |
| Resistor 22.0M 1% | 0603 | 28 |   |
| Resistor 47.0M 1% | 0603 | 25 |   |
| Resistor 100M 1% | 0603 | 22 | bought for SN07 trial |
| Capacitor 1.0 nF C0G 50 V | 0402 | 120 |   |
| Capacitor 2.2 nF C0G 50 V | 0402 | 85 | used for C21 |
| Capacitor 4.7 nF C0G 50 V | 0603 | 60 |   |
| Capacitor 10.0 nF C0G 50 V | 0603 | 58 | dummy hydrophones |
| Capacitor 100 nF X7R 25 V | 0402 | 400 |   |
| Capacitor 1.0 uF film 50 V | 1812 | 31 | used for C12 |
| Capacitor 10 uF X7R 25 V | 0805 | 90 |   |
| Ferrite bead 600 ohm at 100 MHz | 0603 | 75 | used for FB1 |
| CA8610 op amp | SOT-23-5 | 6 | spares for U1 |
| Conformal coating, acrylic, aerosol | can | 3 |   |
| No-clean flux remover | can | 2 |   |
