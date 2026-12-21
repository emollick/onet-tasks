# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AFE-4\_and\_panel\_interface.pdf

[Open the file](inputs/AFE-4_and_panel_interface.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
AFE-4 front-end board, connector J1
Causeway Vibration Services, CVM-3
S. Rahman   6 May 2026   Rev 2
Sheet 1 of 2
J1, 2 x 8 header, 2.54 mm, male on AFE-4
Pin
Name
Direction
What it is
1
L+
from AFE
Longitudinal, differential with pin 2
2
L-
from AFE
3
T+
from AFE
Transverse, differential with pin 4
4
T-
from AFE
5
V+
from AFE
Vertical, differential with pin 6
6
V-
from AFE
7
M+
from AFE
Microphone, differential with pin 8
8
M-
from AFE
9
AGND
Analog ground, joined to GND on AFE-4 only
10
AGND
Same
11
+3V3A
to AFE
3.3 V, 5 %, below 2 mV rms ripple
12
+3V3A
to AFE
Same
13
GND
14
SHDN
to AFE
High = front end off. Pulled low on AFE-4
15
CAL
to AFE
3.3 V logic. High drives the geophone coils, low lets them ring
16
PRES
from AFE
Tied to GND on AFE-4. Pull up on the computer board
Signal levels
Item
Value
Full scale L, T, V
+/-1.000 V = +/-10.24 in/s
Full scale M
+/-1.000 V = +/-500 Pa
Centered on
0 V, each leg +/-0.5 V
Source resistance
100 ohm each leg
Anti-alias filter
2-pole, 900 Hz, on AFE-4
Band
2 to 250 Hz, flat in 1 %
Supply current
8.5 mA from +3V3A
Warm-up
1.5 s after SHDN goes low
Self-test
CAL high for 250 ms, then low.
Geophones ring down at about 4.5 Hz, done in 1 s.
Expect 0.15 to 0.35 V peak on L, T and V.
Microphone channel does not respond to CAL.
L, T, V positive = motion toward the arrow on the geophone case, down for V. The report software already allows for that, so store V as it comes.

--- page 2 of 2 ---
Computer board outline and panel connections
Causeway Vibration Services, CVM-3
S. Rahman   6 May 2026   Rev 2
Sheet 2 of 2
J1
AFE-4
Display window
32 x 32 mm
(over the board)
USB-C
Keys
Beacon
Battery
Card
(reach from
lid side)
Antenna
leads
120 mm
90 mm
112 mm hole to hole
Seen from the lid side. Holes 3.2 mm, 4 mm in from each edge.
Tallest part 14 mm lid side, 4 mm on the back.
Positions are where the panel wiring reaches. A few mm either way is fine.
Panel connections
Item
Wires
Notes
Battery
2, 18 AWG
VH 2 way plug, pin 1 is +
Beacon
2, 24 AWG
XH 2 way plug. Dry contact, either polarity
Beacon box has its own battery: 12 V, 0.2 A
Keys
5, 26 AWG
XH 5 way plug. 4 keys to a common
USB-C
on board
Device only. Panel cutout over the connector
LTE antenna
SMA
Pigtail to U.FL, 100 mm
GNSS antenna
SMA
Pigtail to U.FL. Active, 3.3 V, about 8 dB
current included in the receiver figure
Display
FPC 10 way
Memory LCD, folds under the window
Battery lead
1.2 m with clips. Crews swap it live.
Expect bounce for up to half a second at connection.
Charger is never on while the unit is connected.
```

## CVM-2\_event\_log\_2025.csv

[Open the file](inputs/CVM-2_event_log_2025.csv) · CSV table, 2.2 MB

| unit | job\_no | site | date | start\_local | trig\_ch | span\_s | ppv\_L\_ips | ppv\_T\_ips | ppv\_V\_ips | freq\_at\_peak\_hz | pvs\_ips | air\_dBL | batt\_V | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 06:21:11 | ALL | 0.5 | 0.5 | 0.5 | 0.5 | 10.0 | 0.87 |   | 12.76 | CAL shaker check |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 06:44:41 | ALL | 0.5 | 0.5 | 0.5 | 0.5 | 10.0 | 0.87 |   | 12.81 | CAL shaker check |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 07:35:26 | L | 19.6 | 0.054 | 0.051 | 0.035 | 28.1 | 0.077 | 116.0 | 12.8 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 08:20:49 | T | 4.9 | 0.053 | 0.11 | 0.101 | 25.4 | 0.128 | 113.8 | 12.8 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 10:53:37 | T | 7.9 | 0.063 | 0.079 | 0.073 | 25.1 | 0.111 | 112.3 | 12.79 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 11:18:39 | V | 9.0 | 0.016 | 0.014 | 0.051 | 19.9 | 0.052 | 113.7 | 12.8 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 12:29:32 | L | 3.4 | 0.051 | 0.03 | 0.017 | 26.6 | 0.057 | 116.4 | 12.81 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 13:06:07 | V | 3.7 | 0.038 | 0.055 | 0.08 | 30.8 | 0.092 | 113.4 | 12.8 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 13:14:56 | V | 12.2 | 0.063 | 0.061 | 0.081 | 23.3 | 0.107 | 102.6 | 12.79 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 13:46:27 | V | 9.0 | 0.035 | 0.074 | 0.076 | 27.8 | 0.103 | 105.9 | 12.81 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 14:22:25 | L | 1.5 | 0.088 | 0.088 | 0.062 | 27.8 | 0.126 | 113.4 | 12.75 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 15:31:54 | V | 9.6 | 0.032 | 0.031 | 0.051 | 23.5 | 0.059 | 103.4 | 12.8 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 16:10:26 | L | 3.3 | 0.056 | 0.055 | 0.037 | 19.7 | 0.083 | 116.6 | 12.8 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-13 | 16:23:47 | V | 14.2 | 0.018 | 0.017 | 0.051 | 22.7 | 0.052 | 108.2 | 12.79 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 07:42:13 | L | 3.9 | 0.081 | 0.048 | 0.073 | 27.3 | 0.112 | 108.5 | 12.72 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 08:56:12 | V | 7.2 | 0.09 | 0.072 | 0.107 | 30.5 | 0.132 | 107.9 | 12.73 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 09:33:29 | T | 23.5 | 0.125 | 0.151 | 0.139 | 18.0 | 0.225 | 118.2 | 12.72 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 09:46:22 | L | 4.7 | 0.051 | 0.023 | 0.013 | 23.5 | 0.054 | 114.7 | 12.73 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 09:54:55 | L | 7.6 | 0.08 | 0.049 | 0.055 | 14.6 | 0.099 | 105.0 | 12.7 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 11:07:41 | V | 13.8 | 0.11 | 0.121 | 0.13 | 21.8 | 0.188 | 113.1 | 12.69 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 11:15:52 | V | 2.9 | 0.069 | 0.078 | 0.083 | 20.5 | 0.119 | 119.7 | 12.7 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 11:40:22 | L | 6.5 | 0.056 | 0.038 | 0.052 | 19.0 | 0.078 | 114.1 | 12.7 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 12:12:28 | V | 17.1 | 0.074 | 0.044 | 0.076 | 30.0 | 0.106 | 110.8 | 12.69 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 12:27:19 | V | 36.6 | 0.031 | 0.041 | 0.051 | 29.9 | 0.069 | 113.4 | 12.68 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 12:51:17 | V | 7.9 | 0.034 | 0.034 | 0.056 | 32.9 | 0.06 | 111.0 | 12.7 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 13:03:51 | L | 5.7 | 0.067 | 0.032 | 0.034 | 24.6 | 0.068 | 107.1 | 12.73 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 13:15:00 | T | 10.4 | 0.081 | 0.085 | 0.039 | 22.2 | 0.104 | 109.5 | 12.69 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 13:19:40 | L | 4.0 | 0.106 | 0.082 | 0.086 | 20.1 | 0.146 | 107.2 | 12.72 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 13:22:45 | T | 3.5 | 0.11 | 0.125 | 0.088 | 24.4 | 0.172 | 112.8 | 12.72 | geophone re-spiked |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 13:25:38 | T | 11.4 | 0.025 | 0.051 | 0.028 | 22.0 | 0.054 | 104.8 | 12.7 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 13:56:31 | V | 21.1 | 0.136 | 0.119 | 0.156 | 28.9 | 0.222 | 111.2 | 12.7 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 14:00:35 | V | 6.5 | 0.123 | 0.072 | 0.133 | 33.3 | 0.187 | 107.8 | 12.69 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 14:37:44 | T | 12.7 | 0.026 | 0.051 | 0.044 | 33.8 | 0.064 | 115.7 | 12.69 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 14:49:32 | L | 16.3 | 0.051 | 0.022 | 0.03 | 14.5 | 0.055 | 114.9 | 12.71 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 15:08:58 | L | 15.0 | 0.077 | 0.042 | 0.053 | 17.3 | 0.088 | 106.7 | 12.69 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 15:19:40 | V | 3.0 | 0.021 | 0.019 | 0.051 | 24.6 | 0.052 | 104.8 | 12.68 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 15:39:54 | V | 10.3 | 0.035 | 0.044 | 0.051 | 18.9 | 0.062 | 108.2 | 12.73 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-14 | 15:55:18 | T | 4.8 | 0.047 | 0.103 | 0.067 | 20.0 | 0.123 | 111.4 | 12.69 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 07:31:55 | L | 5.0 | 0.07 | 0.07 | 0.032 | 26.6 | 0.084 | 109.0 | 12.63 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 08:20:34 | L | 2.9 | 0.051 | 0.037 | 0.037 | 17.8 | 0.063 | 116.9 | 12.6 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 10:41:54 | V | 4.1 | 0.034 | 0.07 | 0.07 | 24.2 | 0.1 | 110.9 | 12.62 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 11:18:55 | L | 7.1 | 0.074 | 0.044 | 0.059 | 23.0 | 0.087 | 117.1 | 12.64 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 12:47:58 | T | 4.8 | 0.05 | 0.058 | 0.045 | 26.9 | 0.084 | 116.5 | 12.65 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 13:02:21 | V | 4.1 | 0.059 | 0.082 | 0.117 | 28.2 | 0.14 | 122.7 | 12.64 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 13:40:03 | T | 11.5 | 0.159 | 0.176 | 0.147 | 28.6 | 0.235 | 116.3 | 12.66 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 14:16:04 | L | 2.7 | 0.106 | 0.076 | 0.082 | 19.9 | 0.129 | 118.3 | 12.62 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 14:54:01 | T | 2.0 | 0.144 | 0.185 | 0.182 | 19.6 | 0.245 | 104.5 | 12.62 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 15:34:24 | T | 3.3 | 0.057 | 0.068 | 0.059 | 19.6 | 0.089 | 118.2 | 12.62 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 16:11:37 | T | 1.8 | 0.166 | 0.305 | 0.203 | 16.0 | 0.359 | 105.0 | 12.66 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-15 | 16:20:27 | V | 4.3 | 0.137 | 0.126 | 0.144 | 29.1 | 0.198 | 99.5 | 12.63 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 07:22:58 | L | 8.4 | 0.16 | 0.133 | 0.142 | 20.5 | 0.211 | 114.7 | 12.53 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 08:21:05 | V | 7.9 | 0.08 | 0.123 | 0.16 | 29.1 | 0.198 | 111.8 | 12.53 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 08:30:32 | T | 13.3 | 0.061 | 0.084 | 0.045 | 30.6 | 0.108 | 109.2 | 12.55 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 08:42:40 | V | 6.0 | 0.042 | 0.028 | 0.051 | 21.8 | 0.059 | 113.5 | 12.54 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 09:53:03 | L | 3.5 | 0.099 | 0.078 | 0.074 | 17.7 | 0.117 | 118.4 | 12.53 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 09:56:48 | V | 2.7 | 0.039 | 0.031 | 0.051 | 21.7 | 0.057 | 105.3 | 12.57 |   |
| 2-01 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 10:11:13 | V | 6.9 | 0.071 | 0.078 | 0.09 | 22.0 | 0.122 | 105.9 | 12.54 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 10:13:55 | V | 12.2 | 0.067 | 0.095 | 0.115 | 28.0 | 0.131 | 114.2 | 12.53 |   |
| 2-02 | 25-003 | Water St hotel - sheet pile | 2025-01-16 | 10:30:45 | V | 6.2 | 0.043 | 0.038 | 0.053 | 31.2 | 0.067 | 114.1 | 12.55 |   |

… (21,081 more rows in the original file)

## CVM-3\_bench\_notes.xlsx

[Open the file](inputs/CVM-3_bench_notes.xlsx) · Excel workbook, 11 KB

**Sheet: Cycles**

| CVM-3 bench notes: worst-case cycles per call |   |   |   |   |   |
|---|---|---|---|---|---|
| L. Mejia, 14-22 April 2026. Vendor eval boards, compiler at -O2, caches on. Worst of 10,000 calls. The same count held within 3 % at every clock we tried. |   |   |   |   |   |
| Routine | Per call | Cortex-M4F (L476, L4R5, F407) | Cortex-M33 (U575) | Cortex-M7 (H743) | Remark |
| ADC frame unpack, 24-bit to int32 and float | 64 samples x 4 ch | 6100 | 5600 | 3900 |   |
| High-pass filter, 2 biquads, float | 64 samples x 1 ch | 1950 | 1720 | 900 |   |
| Sinc droop correction, 15-tap FIR | 64 samples x 1 ch | 2700 | 2350 | 1150 | flat within 1 % to 250 Hz after this |
| Running peak + zero-crossing frequency | 64 samples x 1 ch | 1480 | 1390 | 810 |   |
| Peak vector sum | 64 samples x 3 ch | 3350 | 3100 | 1500 |   |
| Trigger + alarm compare | 64 samples x 4 ch | 920 | 870 | 520 |   |
| Spectrum: window, 2048-pt real FFT, magnitude, peak pick | 1 ch | 168000 | 151000 | 74000 | in place, 8 KB work + 8 KB window table |
| Waveform packing (first difference + Rice, lossless) | 64 samples x 4 ch | 9400 | 8600 | 4700 | ran on 310 real CVM-2 waveforms, output 0.55 of 24-bit size on average, worst file 0.68 |
| CRC-32, software | per KB | 5200 | 5100 | 3100 | hardware CRC is there on all of these, not tried |
| Card file write, CPU part only | per KB | 3900 | 3600 | 2400 | DMA does the move |
| Interval record build + write | 1 record | 21000 | 19500 | 11000 |   |
| Display redraw, full | 1 frame | 182000 | 171000 | 96000 | memory LCD 128 x 128, at most 2 per second |
| TLS session open (P-256, no accelerator) | 1 session | 21500000 | 18200000 | 9800000 | one solid lump of CPU, does not yield on its own |
| TLS encrypt + modem driver | per KB sent | 71000 | 63000 | 33000 |   |

**Sheet: Processor current**

| Processor current at 3.3 V, 25 C |   |   |   |   |
|---|---|---|---|---|
| Run = executing from flash. Sleep = core stopped, clocks on, SPI + DMA still collecting from the ADC. Both measured with the peripherals we need switched on. |   |   |   |   |
| Processor | Clock | Run, mA | Sleep, mA | Remark |
| STM32L476 | 80 MHz | 10.1 | 3.2 |   |
| STM32L476 | 48 MHz | 6.2 | 2.1 |   |
| STM32L4R5 | 120 MHz | 15.2 | 5.1 |   |
| STM32L4R5 | 80 MHz | 9.6 | 3.4 |   |
| STM32L4R5 | 48 MHz | 5.9 | 2.2 |   |
| STM32U575 (SMPS on) | 160 MHz | 5.6 | 2.3 |   |
| STM32U575 (SMPS on) | 80 MHz | 3 | 1.4 |   |
| STM32U575 (SMPS on) | 48 MHz | 2 | 1 |   |
| STM32F407 | 168 MHz | 47 | 29 |   |
| STM32F407 | 84 MHz | 24 | 15 |   |
| STM32H743 | 480 MHz | 151 | 64 |   |
| STM32H743 | 200 MHz | 57 | 27 | lowest clock I got the card interface stable at |

**Sheet: Other current**

| Everything else, current at 3.3 V |   |   |   |
|---|---|---|---|
| mA unless the row says efficiency. Modem figures are averages over the state, not peaks. |   |   |   |
| Part | State | mA | Where it came from |
| ADS131M04 | All 4 channels converting, high-resolution mode | 4.6 | measured |
| AD7768-4 | 4 channels, low power mode | 24 | data sheet |
| ADS1256 | Converting | 7.6 | data sheet |
| TCXO, any of the HCMOS ones on the TEA list | Running | 1.6 | measured |
| MAX-M10S | Searching or tracking | 25 | measured |
| MAX-M10S | Off, backup pin held up | 0.03 | measured. Keeps the last position so the next fix is quick |
| NEO-M8T | Tracking | 32 | data sheet |
| BG95-M1 | Wake and register, average over 8 s | 95 | measured at the shop on Dauphin St |
| BG95-M1 | Sending, average | 210 | measured, 30 KB/s good payload. Peaks to 0.5 A |
| BG95-M1 | Release tail, 5 s after the last byte | 60 | measured |
| BG95-M1 | Registered and idle, reachable | 17 | measured |
| BG95-M1 | Power saving mode (PSM) | 0.005 | measured. Keeps its registration, wakes on the PWRKEY line |
| EG91-NAX (Cat 1) | Registered and idle / sending | 22 / 480 | data sheet |
| microSD, industrial 8 GB | Writing, 2 MB/s sustained | 55 | measured |
| microSD, industrial 8 GB | Idle, clock stopped | 0.2 | measured. Longest busy after a write was 230 ms, vendor says 250 ms |
| MTFC4GACAJCN eMMC | Writing / sleep | 70 / 0.12 | data sheet |
| W25N01GV | Programming / standby | 25 / 0.01 | data sheet |
| MB85RS2MTA | Writing / standby | 2.3 / 0.02 | data sheet |
| LS013B7DH03 | Image on, refreshed twice a second | 0.02 | measured |
| SSD1306 OLED 0.96 in | Text on | 12 | measured |
| TMP1075 | One reading a minute | 0.004 | data sheet |
| TLP172AM | LED on (contact closed) | 5 | only while the beacon is called for |
| TPS62933 | Efficiency, 12 V in, 3.3 V out | 0.86 | measured, 10 to 60 mA load. 0.90 above 100 mA |
| TPS62177 | Efficiency, 12 V in, 3.3 V out | 0.88 | measured, same range |
| LM2596S-3.3 | Efficiency, 12 V in, 3.3 V out | 0.6 | measured, same range. This is what is in the CVM-2 |

**Sheet: Code size**

| Code size, linked test builds |   |   |
|---|---|---|
| From the map files of the pieces built so far plus the CVM-2 code that carries over. RAM is stacks + static data. It does not include the sample, spectrum or card buffers. |   |   |
| Piece | Flash, KB | RAM, KB |
| RTOS, startup, HAL | 38 | 14 |
| Signal code and filter tables | 62 | 16 |
| FAT file system + card driver | 28 | 10 |
| TLS + HTTPS client, root certificates | 138 | 46 |
| Modem driver | 34 | 12 |
| GNSS + clock discipline | 14 | 3 |
| USB device, mass storage | 22 | 8 |
| Display, keys, fonts | 46 | 12 |
| Settings, self-test, health log | 21 | 6 |
| C library bits | 18 | 2 |
| Application total | 421 | 129 |
| Boot loader (separate, runs before the application) | 48 | 8 |

## CVM-3\_requirements\_rev\_B.docx

[Open the file](inputs/CVM-3_requirements_rev_B.docx) · Word document, 39 KB

Causeway Vibration Services, Mobile, Alabama  
Revision B, 11 May 2026. Aaron Turner, with Liam Mejia and Wei Ellis

#### 1. The instrument

The CVM-3 sits in a locked box beside a building while someone drives piles, demolishes or blasts nearby. It records ground motion on three axes and air pressure from a microphone, works out the peaks and frequencies, closes a contact to a warning beacon when a limit is passed, and sends the records to our server. It replaces the CVM-2, of which we own twelve. We plan to build 60 in the first run and about 100 a year after that.

The front-end board (AFE-4), the case, the battery and the server are settled. This document covers the computer board and its software.

#### 2. Measuring

| **No.** | **Requirement**                                                                                                                                                                               |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| M1      | Four channels, longitudinal (L), transverse (T), vertical (V) and microphone (M), sampled at the same instant, 2,048 samples per second each, exactly. Our report software assumes that rate. |
| M2      | Response within 5 % from 4 to 125 Hz and within 3 dB from 2 to 250 Hz.                                                                                                                        |
| M3      | Full scale 10.24 in/s on L, T and V. Smallest reported step 0.001 in/s.                                                                                                                       |
| M4      | Every sample can be placed within 5 ms of UTC in normal running. If the unit has lost the sky for longer than it can hold that, the record says so.                                           |
| M5      | No gaps. Sampling never stops for a file write, an upload, a key press or the next record.                                                                                                    |

#### 3. Working out

| **No.** | **Requirement**                                                                                                                                                                                             |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P1      | Continuously, for each channel: peak and zero-crossing frequency at the peak. For L, T and V together: peak vector sum, taken sample by sample.                                                             |
| P2      | A spectrum of each channel from 2,048 points, refreshed every half second, giving the strongest frequency and its amplitude.                                                                                |
| P3      | Trigger: an event starts when L, T or V passes the trigger level. The level is a setting, 0.02 to 10 in/s, normally 0.05.                                                                                   |
| P4      | Beacon: the contact closes within 100 ms of the ground passing the alarm level, and stays closed for a set time (1 to 60 s). The alarm level is a separate setting, normally 0.50 in/s.                     |
| P5      | A self-test every morning at 05:30 local and on demand: pulse the geophones through the front-end board, capture the ring-down, and compare natural frequency and damping with limits held in the settings. |

#### 4. Keeping

| **No.** | **Requirement**                                                                                                                                                                                                      |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| K1      | Event record: all four channels, full rate, 24 bit, nothing thrown away. It starts 1.0 s before the first crossing and ends 3.0 s after the last one. At 60 s a record closes and the next carries on without a gap. |
| K2      | Interval record, once a minute, day and night: peak and frequency on each channel, peak vector sum, strongest spectrum line on each channel, battery voltage, box temperature, status.                               |
| K3      | Keeps 90 days of both on board, at the rate of the busiest 90 days in our 2025 log. After that the oldest go first.                                                                                                  |
| K4      | The battery can be pulled at any moment. What is already stored stays readable. At most the last 60 seconds is lost.                                                                                                 |
| K5      | The memory comes out of a dead unit and reads in an ordinary laptop. On a live unit the same files come out over USB without opening the box.                                                                        |

#### 5. Sending

| **No.** | **Requirement**                                                                                                                                                                                                                                 |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| S1      | LTE-M. Each event leaves within 10 minutes of its end when there is signal. When there is none it waits its turn and nothing is skipped.                                                                                                        |
| S2      | The unit checks in at least every 4 hours with its interval records and health, and picks up new settings or a software update.                                                                                                                 |
| S3      | HTTPS to our server, with the server certificate checked.                                                                                                                                                                                       |
| S4      | The SIM plan is 400 MB a month for each unit. Plan on the busiest 30 days in the log.                                                                                                                                                           |
| S5      | Software updates over the air and over USB. A bad update must fall back to the version that worked, with nobody driving out. We want two full copies of the application in the processor's own flash, plus the boot loader. Updates are signed. |

#### 6. Living in a box

| **No.** | **Requirement**                                                                                                                                         |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| E1      | Battery: 12 V 12 Ah sealed lead-acid. Count on 75 % of it, for age and cold. Input 10.5 to 15 V, and people do put the clips on backwards.              |
| E2      | Six weeks (42 days) on one battery during the busiest 30-day stretch in the log. We want the calculation to show 20 % more than that, so about 50 days. |
| E3      | -10 to +65 C inside the box.                                                                                                                            |
| E4      | Display: readable in sun and always on. Level now, last event, battery, signal, clock state. At least 128 x 64. Four keys.                              |
| E5      | It starts by itself when the battery goes on and is measuring within 20 s. If the software hangs it restarts itself and goes on measuring.              |

#### 7. Room to grow, and cost

| **No.** | **Requirement**                                                                                                                                                               |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| G1      | At first release at least 30 % of the flash and 30 % of the RAM in the processor is still free, with both copies of the application counted.                                  |
| G2      | The processor is busy no more than half of any one second, including during an event while a connection is being opened or used.                                              |
| G3      | Parts from the Theodore Electronic Assembly stock list of 4 May, with nothing that takes us past the first build date waiting on delivery.                                    |
| G4      | No more than \$125 a board in parts at 100 boards, bare board and small parts allowance included. Antennas, case, battery, AFE-4 and placement labor are outside that figure. |

#### 8. Definitions for the event log

The log CVM-2_event_log_2025.csv is the whole fleet for the year. Each row is one event. The column span_s is the time from the first crossing to the last. It does not include the lead-in or the tail, so a CVM-3 record of the same event would be 1.0 + span_s + 3.0 seconds long. Rows with trigger channel ALL are our monthly shaker checks. They are recorded in the same way but there are only a few. Unit 2-10 was in for repair all year.

#### 9. Dates

| **Date**        | **What**                                                                                      |
|-----------------|-----------------------------------------------------------------------------------------------|
| Fri 29 May 2026 | Design specification and workbook to Causeway                                                 |
| Mon 8 June      | Steven Rahman starts the schematic and board. Wei Ellis starts the software on the eval board |
| Fri 17 July     | Board file to Theodore Electronic Assembly                                                    |
| Mon 10 August   | First build, 60 boards                                                                        |

## TEA\_stocked\_parts\_2026-05-04.xlsx

[Open the file](inputs/TEA_stocked_parts_2026-05-04.xlsx) · Excel workbook, 11 KB

**Sheet: Stocked parts**

| Theodore Electronic Assembly: stocked parts for customer designs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| List date 4 May 2026. Prices are each, at 100 boards. Prepared by M. Lawrence for Causeway Vibration Services, job CVM-3. |   |   |   |   |   |   |   |   |
| Lead is weeks beyond what is on the shelf. Placement labor is quoted separately once there is a board file. |   |   |   |   |   |   |   |   |
| TEA no. | Mfr part no. | Description | Package | Temp, C | Price, \$ | On shelf | Lead, wk | Remark |
| 10 Processors |   |   |   |   |   |   |   |   |
| 10-0412 | STM32L476VGT6 | MCU Cortex-M4F 80 MHz, 1 MB flash, 128 KB RAM, USB, SDMMC x1, SPI x3, USART/UART x6 | LQFP-100 | -40/85 | 7.85 | 1240 | 0 |   |
| 10-0455 | STM32L4R5ZIT6 | MCU Cortex-M4F 120 MHz, 2 MB flash, 640 KB RAM, USB, SDMMC x1, SPI x3, USART/UART x6 | LQFP-144 | -40/85 | 13.4 | 96 | 14 |   |
| 10-0518 | STM32U575VIT6Q | MCU Cortex-M33 160 MHz, 2 MB flash (2 x 1 MB banks), 786 KB RAM, USB, SDMMC x2, SPI x3, USART/UART x6, int. SMPS | LQFP-100 | -40/85 | 9.95 | 610 | 0 |   |
| 10-0309 | STM32F407VGT6 | MCU Cortex-M4F 168 MHz, 1 MB flash, 192 KB RAM, USB, SDIO x1, SPI x3, USART/UART x6 | LQFP-100 | -40/85 | 9.2 | 880 | 0 | in CVM-2 |
| 10-0501 | STM32H743VIT6 | MCU Cortex-M7 480 MHz, 2 MB flash, 1 MB RAM, USB, SDMMC x2, SPI x6, USART/UART x8 | LQFP-100 | -40/85 | 14.75 | 205 | 0 |   |
| 12 Converters |   |   |   |   |   |   |   |   |
| 12-0107 | ADS131M04IPWR | ADC 24-bit, 4 ch simultaneous, SPI, +/-1.2 V diff at gain 1. Rate = CLKIN / (2 x OSR), OSR 128 to 8192 in powers of 2, CLKIN to 8.4 MHz. Sinc3 filter, int. reference | TSSOP-20 | -40/125 | 5.6 | 730 | 0 |   |
| 12-0121 | AD7768-4BSTZ | ADC 24-bit, 4 ch simultaneous, 256 kS/s | LQFP-64 | -40/105 | 27.9 | 32 | 10 |   |
| 12-0066 | ADS1256IDBR | ADC 24-bit, 8 ch multiplexed, 30 kS/s, SPI | SSOP-28 | -40/85 | 9.75 | 118 | 0 | in CVM-2 |
| 12-0084 | MCP3564-E/ST | ADC 24-bit, 8 ch multiplexed, SPI | TSSOP-20 | -40/125 | 3.6 | 410 | 0 |   |
| 14 Memory |   |   |   |   |   |   |   |   |
| 14-0033 | W25Q128JVSIQ | NOR flash 16 MB, SPI. Sector erase to 400 ms | SOIC-8 | -40/85 | 1.85 | 3900 | 0 |   |
| 14-0058 | W25N01GVZEIG | NAND flash 128 MB, SPI, ECC on chip | WSON-8 | -40/85 | 3.1 | 860 | 0 |   |
| 14-0072 | MB85RS2MTAPNF | FRAM 256 KB, SPI, no write delay | SOIC-8 | -40/85 | 5.75 | 340 | 0 |   |
| 14-0041 | MB85RS64VPNF | FRAM 8 KB, SPI, no write delay | SOIC-8 | -40/85 | 1.65 | 720 | 0 |   |
| 14-0090 | MTFC4GACAJCN | eMMC 4 GB | BGA-153 | -40/85 | 8.9 | 150 | 8 |   |
| 14-0211 | 8GB-IND-SLC | microSD card 8 GB, industrial, pSLC, FAT32 | card | -40/85 | 16.8 | 400 | 0 | busy to 250 ms |
| 14-0212 | 32GB-COM-TLC | microSD card 32 GB, consumer | card | 0/70 | 6.4 | 1500 | 0 |   |
| 14-0220 | DM3AT-SF-PEJM5 | microSD socket, push-push, card detect | SMT | -40/85 | 1.95 | 1100 | 0 |   |
| 16 Radio and GNSS |   |   |   |   |   |   |   |   |
| 16-0031 | BG95-M1 | LTE-M module, supply 2.6-4.8 V, UART at 1.8 V, PTCRB + carrier approved | LGA-102 | -40/85 | 17.2 | 260 | 0 |   |
| 16-0027 | EG91NAXGA-128 | LTE Cat 1 module, supply 3.3-4.3 V, UART at 1.8 V | LGA-106 | -40/85 | 27.5 | 90 | 6 |   |
| 16-0044 | MAX-M10S-00B | GNSS receiver, UART + PPS, backup pin, 3.3 V I/O | LCC-18 | -40/85 | 10.6 | 480 | 0 |   |
| 16-0019 | NEO-M8T-0 | GNSS timing receiver, UART + PPS | LCC-24 | -40/85 | 48 | 25 | 12 |   |
| 16-0052 | U.FL-R-SMT-1(10) | U.FL coax socket | SMT | -40/85 | 0.62 | 2400 | 0 |   |
| 16-0053 | SF72S006VBAR2500 | Nano SIM socket, hinged | SMT | -40/85 | 0.88 | 950 | 0 |   |
| 16-0060 | SMA-UFL-100 | Pigtail, panel SMA to U.FL, 100 mm | cable | -40/85 | 2.35 | 600 | 0 |   |
| 16-0071 | ANT-LTEM-WHIP | LTE antenna, SMA, outdoor whip |   | -40/85 | 7.8 | 140 | 0 | not on board |
| 18 Clocks |   |   |   |   |   |   |   |   |
| 18-0015 | TX-8M192-1P0 | TCXO 8.192 MHz, +/-1.0 ppm over temp, HCMOS | 3225 | -40/85 | 3.3 | 500 | 0 |   |
| 18-0016 | TX-8M388-1P0 | TCXO 8.388608 MHz, +/-1.0 ppm over temp, HCMOS | 3225 | -40/85 | 3.45 | 320 | 0 |   |
| 18-0017 | TX-8M388-2P5 | TCXO 8.388608 MHz, +/-2.5 ppm over temp, HCMOS | 3225 | -40/85 | 1.75 | 700 | 0 |   |
| 18-0022 | TX-26M-0P5 | TCXO 26 MHz, +/-0.5 ppm over temp, clipped sine | 2520 | -40/85 | 2.9 | 410 | 0 |   |
| 18-0004 | ABS07-32.768KHZ-T | Crystal 32.768 kHz, +/-20 ppm | 3215 | -40/85 | 0.46 | 8200 | 0 |   |
| 18-0006 | DS3231SN# | RTC with TCXO, +/-3.5 ppm over temp, I2C | SO-16 | -40/85 | 8.95 | 160 | 0 |   |
| 18-0001 | ABLS-8.000MHZ | Crystal 8.000 MHz, +/-30 ppm | HC-49 | -40/85 | 0.31 | 5100 | 0 |   |
| 20 Power |   |   |   |   |   |   |   |   |
| 20-0105 | TPS62933DRLR | Buck, 3.8-30 V in, 3 A, 12 uA quiescent, adj. | SOT-583 | -40/125 | 1.15 | 1900 | 0 |   |
| 20-0098 | TPS62177DQCR | Buck, 4.75-28 V in, 0.5 A, 5 uA quiescent, 3.3 V | WSON-10 | -40/85 | 1.95 | 640 | 0 |   |
| 20-0012 | LM2596S-3.3 | Buck, to 40 V in, 3 A, 3.3 V, 150 kHz | TO-263 | -40/125 | 1.6 | 700 | 0 | in CVM-2 |
| 20-0040 | AMS1117-3.3 | LDO 3.3 V, 1 A, 15 V max | SOT-223 | -40/125 | 0.18 | 9000 | 0 |   |
| 20-0119 | XFL4020-472MEC | Inductor 4.7 uH, shielded | 4020 | -40/125 | 1.05 | 1300 | 0 |   |
| 20-0131 | DMP4015SK3Q | P-FET 40 V, for reverse battery | TO-252 | -55/150 | 0.58 | 2100 | 0 |   |
| 20-0140 | SMBJ18A | TVS 18 V, 600 W | SMB | -55/150 | 0.24 | 6000 | 0 |   |
| 20-0144 | 0154001.DR | Fuse 1 A in holder, SMT | SMT | -55/125 | 1.1 | 900 | 0 |   |
| 20-0150 | EEE-FK1E222 | Capacitor 2200 uF 25 V, low ESR | SMT can | -55/105 | 1.28 | 480 | 0 |   |
| 20-0151 | T495D107 | Capacitor 100 uF 10 V tantalum | 7343 | -55/125 | 0.74 | 2600 | 0 |   |
| 20-0160 | TPS3839G33 | Reset supervisor 3.08 V, 150 nA | SOT-23 | -40/85 | 0.42 | 1500 | 0 |   |
| 20-0165 | TPS3710DSER | Voltage detector, adj., 18 V input, open drain | WSON-6 | -40/125 | 1.05 | 520 | 0 |   |
| 20-0171 | TPS22918DBVR | Load switch 5.5 V, 2 A | SOT-23-6 | -40/105 | 0.48 | 2300 | 0 |   |
| 20-0172 | CR2032-HLD | Coin cell CR2032 and holder | THT | -30/60 | 0.95 | 1000 | 0 |   |
| 22 Logic and interface |   |   |   |   |   |   |   |   |
| 22-0030 | TXU0204PWR | Level translator, 4 bit, 2 out + 2 in, 1.1-5.5 V | TSSOP-14 | -40/125 | 0.69 | 1700 | 0 |   |
| 22-0044 | TLP172AM | Photorelay 60 V 0.5 A, normally open, 5 ms max turn-on | SO-6 | -40/110 | 1.45 | 830 | 0 |   |
| 22-0045 | G5V-1-DC5 | Relay, 5 V coil, SPDT 0.5 A | THT | -40/70 | 1.3 | 400 | 0 | in CVM-2 |

… (19 more rows in the original file)
