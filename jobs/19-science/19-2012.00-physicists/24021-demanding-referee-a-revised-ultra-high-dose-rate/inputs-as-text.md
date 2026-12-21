# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JCDM-2025-0417\_R1\_data.xlsx

[Open the file](inputs/JCDM-2025-0417_R1_data.xlsx) · Excel workbook, 75 KB

**Sheet: README**

- JCDM-2025-0417.R1  Data file
- West, Dunn, Kowalski, Jensen. Exported 26 Feb 2026
- ShotLog: one row per irradiation. detector CAL = graphite calorimeter, IC = plane-parallel chamber (V = polarizing voltage).
- n\_pulses: pulses in the irradiation (10 Hz). BCT\_nC\_per\_pulse: mean transformer charge per pulse.
- dT\_mK: temperature rise of the core after drift extrapolation, whole irradiation. Q\_nC: raw electrometer charge, whole irradiation, not corrected for k\_TP.
- used: Y = in the analysis, N = not used (Supplement S4).
- Reduction: DPP = S x dT\_mK / n\_pulses, charge per pulse = Q\_nC x k\_TP x k\_pol / n\_pulses, both scaled to the mean BCT charge of the setting.
- k\_TP = (273.15 + T\_C)/295.15 x 101.325/P\_kPa
- S = 0.8059 Gy/mK, N\_Dw = 1.398 Gy/nC, k\_Q = 0.905, k\_pol = 1.002, k\_vol from Supplement table S1
- ConvBeam: irradiations R1-R6 in the conventional beam (0.3 mGy per pulse, 12000 pulses), same corrections, k\_s = 1.000.
- Profiles: film profiles at the measurement depth, normalized to the fitted maximum.
- VSweep: chamber charge per pulse corrected for k\_TP and k\_pol, scaled to the mean BCT charge.

**Sheet: ShotLog**

| shot | time | setting | series | z\_cm | width\_us | grid\_pct | detector | V | n\_pulses | BCT\_nC\_per\_pulse | dT\_mK | Q\_nC | T\_C | P\_kPa | used |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 2025-06-10 08:40:00 | A01 | A | 150 | 3.5 | 100 | CAL |   | 10 | 335.08 | 2.5039 |   | 21.88 | 101.64 | Y |
| 1002 | 2025-06-10 08:42:05 | A01 | A | 150 | 3.5 | 100 | CAL |   | 10 | 335.12 | 2.503 |   | 21.91 | 101.61 | Y |
| 1003 | 2025-06-10 08:44:02 | A01 | A | 150 | 3.5 | 100 | CAL |   | 10 | 334.43 | 2.5181 |   | 21.9 | 101.6 | Y |
| 1004 | 2025-06-10 08:46:05 | A01 | A | 150 | 3.5 | 100 | CAL |   | 10 | 331.7 | 2.4762 |   | 21.97 | 101.6 | Y |
| 1005 | 2025-06-10 08:47:32 | A01 | A | 150 | 3.5 | 100 | CAL |   | 10 | 336.12 | 2.5342 |   | 21.96 | 101.62 | Y |
| 1006 | 2025-06-10 09:02:28 | A01 | A | 150 | 3.5 | 100 | IC | 300 | 10 | 333.13 |   | 1.452 | 21.89 | 101.6 | Y |
| 1007 | 2025-06-10 09:04:26 | A01 | A | 150 | 3.5 | 100 | IC | 300 | 10 | 332.52 |   | 1.4555 | 22 | 101.62 | Y |
| 1008 | 2025-06-10 09:05:53 | A01 | A | 150 | 3.5 | 100 | IC | 300 | 10 | 333.18 |   | 1.4553 | 21.94 | 101.62 | Y |
| 1009 | 2025-06-10 09:07:45 | A01 | A | 150 | 3.5 | 100 | IC | 300 | 10 | 331.34 |   | 1.4425 | 21.96 | 101.61 | Y |
| 1010 | 2025-06-10 09:09:03 | A01 | A | 150 | 3.5 | 100 | IC | 300 | 10 | 332.3 |   | 1.4481 | 21.99 | 101.61 | Y |
| 1011 | 2025-06-10 09:19:29 | A01 | A | 150 | 3.5 | 100 | IC | 150 | 10 | 333.84 |   | 1.2241 | 21.98 | 101.61 | Y |
| 1012 | 2025-06-10 09:21:30 | A01 | A | 150 | 3.5 | 100 | IC | 150 | 10 | 333.88 |   | 1.2215 | 22.03 | 101.62 | Y |
| 1013 | 2025-06-10 09:23:16 | A01 | A | 150 | 3.5 | 100 | IC | 150 | 10 | 334.38 |   | 1.2228 | 22 | 101.6 | Y |
| 1014 | 2025-06-10 09:24:30 | A01 | A | 150 | 3.5 | 100 | IC | 150 | 10 | 334.33 |   | 1.2231 | 22.05 | 101.61 | Y |
| 1015 | 2025-06-10 09:26:34 | A01 | A | 150 | 3.5 | 100 | IC | 150 | 10 | 329.89 |   | 1.2132 | 22.01 | 101.6 | Y |
| 1016 | 2025-06-10 09:36:59 | A02 | A | 120 | 3.5 | 100 | CAL |   | 6 | 331.57 | 2.583 |   | 22.02 | 101.59 | Y |
| 1017 | 2025-06-10 09:39:02 | A02 | A | 120 | 3.5 | 100 | CAL |   | 6 | 332.6 | 2.6048 |   | 22.04 | 101.6 | Y |
| 1018 | 2025-06-10 09:40:19 | A02 | A | 120 | 3.5 | 100 | CAL |   | 6 | 334.16 | 2.6167 |   | 22.04 | 101.61 | Y |
| 1019 | 2025-06-10 09:41:42 | A02 | A | 120 | 3.5 | 100 | CAL |   | 6 | 331.01 | 2.5909 |   | 22.03 | 101.6 | Y |
| 1020 | 2025-06-10 09:43:40 | A02 | A | 120 | 3.5 | 100 | CAL |   | 6 | 329.34 | 2.5628 |   | 22.1 | 101.58 | Y |
| 1021 | 2025-06-10 09:56:16 | A02 | A | 120 | 3.5 | 100 | IC | 300 | 6 | 335.13 |   | 1.4509 | 22.06 | 101.62 | Y |
| 1022 | 2025-06-10 09:57:47 | A02 | A | 120 | 3.5 | 100 | IC | 300 | 6 | 332.55 |   | 1.4386 | 22.05 | 101.59 | Y |
| 1023 | 2025-06-10 09:59:29 | A02 | A | 120 | 3.5 | 100 | IC | 300 | 6 | 328.77 |   | 1.4258 | 22.04 | 101.59 | Y |
| 1024 | 2025-06-10 10:00:47 | A02 | A | 120 | 3.5 | 100 | IC | 300 | 6 | 334.3 |   | 1.443 | 22.11 | 101.57 | Y |
| 1025 | 2025-06-10 10:02:28 | A02 | A | 120 | 3.5 | 100 | IC | 300 | 6 | 333.17 |   | 1.4386 | 22.16 | 101.59 | Y |
| 1026 | 2025-06-10 10:19:00 | A02 | A | 120 | 3.5 | 100 | IC | 150 | 6 | 334.1 |   | 1.1318 | 22.12 | 101.59 | Y |
| 1027 | 2025-06-10 10:20:47 | A02 | A | 120 | 3.5 | 100 | IC | 150 | 6 | 327.98 |   | 1.1178 | 22.11 | 101.61 | Y |
| 1028 | 2025-06-10 10:22:31 | A02 | A | 120 | 3.5 | 100 | IC | 150 | 6 | 330.61 |   | 1.1245 | 22.14 | 101.59 | Y |
| 1029 | 2025-06-10 10:24:36 | A02 | A | 120 | 3.5 | 100 | IC | 150 | 6 | 331.29 |   | 1.126 | 22.2 | 101.6 | Y |
| 1030 | 2025-06-10 10:25:56 | A02 | A | 120 | 3.5 | 100 | IC | 150 | 6 | 330.15 |   | 1.124 | 22.15 | 101.58 | Y |
| 1031 | 2025-06-10 10:38:12 | A03 | A | 100 | 3.5 | 100 | CAL |   | 4 | 328.62 | 2.6749 |   | 22.19 | 101.56 | Y |
| 1032 | 2025-06-10 10:40:06 | A03 | A | 100 | 3.5 | 100 | CAL |   | 4 | 334.9 | 2.7061 |   | 22.11 | 101.6 | Y |
| 1033 | 2025-06-10 10:41:21 | A03 | A | 100 | 3.5 | 100 | CAL |   | 4 | 332.44 | 2.6874 |   | 22.18 | 101.59 | Y |
| 1034 | 2025-06-10 10:43:26 | A03 | A | 100 | 3.5 | 100 | CAL |   | 4 | 332.05 | 2.6854 |   | 22.13 | 101.58 | Y |
| 1035 | 2025-06-10 10:45:10 | A03 | A | 100 | 3.5 | 100 | CAL |   | 4 | 329.52 | 2.6663 |   | 22.18 | 101.57 | Y |
| 1036 | 2025-06-10 10:59:35 | A03 | A | 100 | 3.5 | 100 | IC | 300 | 4 | 333.29 |   | 1.4198 | 22.18 | 101.58 | Y |
| 1037 | 2025-06-10 11:00:48 | A03 | A | 100 | 3.5 | 100 | IC | 300 | 4 | 328.72 |   | 1.3989 | 22.22 | 101.57 | Y |
| 1038 | 2025-06-10 11:02:11 | A03 | A | 100 | 3.5 | 100 | IC | 300 | 4 | 331.85 |   | 1.4101 | 22.18 | 101.57 | Y |
| 1039 | 2025-06-10 11:04:13 | A03 | A | 100 | 3.5 | 100 | IC | 300 | 4 | 329.63 |   | 1.4024 | 22.2 | 101.57 | Y |
| 1040 | 2025-06-10 11:05:59 | A03 | A | 100 | 3.5 | 100 | IC | 300 | 4 | 335.37 |   | 1.4246 | 22.22 | 101.6 | Y |
| 1041 | 2025-06-10 11:22:56 | A03 | A | 100 | 3.5 | 100 | IC | 150 | 4 | 330.79 |   | 1.0446 | 22.22 | 101.58 | Y |
| 1042 | 2025-06-10 11:24:46 | A03 | A | 100 | 3.5 | 100 | IC | 150 | 4 | 331.56 |   | 1.044 | 22.18 | 101.56 | Y |
| 1043 | 2025-06-10 11:26:33 | A03 | A | 100 | 3.5 | 100 | IC | 150 | 4 | 331.28 |   | 1.045 | 22.21 | 101.56 | Y |
| 1044 | 2025-06-10 11:28:22 | A03 | A | 100 | 3.5 | 100 | IC | 150 | 4 | 334.27 |   | 1.0475 | 22.2 | 101.57 | Y |
| 1045 | 2025-06-10 11:29:50 | A03 | A | 100 | 3.5 | 100 | IC | 150 | 4 | 329.72 |   | 1.0388 | 22.29 | 101.58 | Y |
| 1046 | 2025-06-10 11:43:22 | A04 | A | 85 | 3.5 | 100 | CAL |   | 3 | 332.97 | 2.9741 |   | 22.26 | 101.55 | Y |
| 1047 | 2025-06-10 11:44:32 | A04 | A | 85 | 3.5 | 100 | CAL |   | 3 | 333.36 | 2.9676 |   | 22.25 | 101.58 | Y |
| 1048 | 2025-06-10 11:45:57 | A04 | A | 85 | 3.5 | 100 | CAL |   | 3 | 331.84 | 2.9568 |   | 22.26 | 101.56 | Y |
| 1049 | 2025-06-10 11:47:22 | A04 | A | 85 | 3.5 | 100 | CAL |   | 3 | 333.5 | 2.9719 |   | 22.26 | 101.57 | Y |
| 1050 | 2025-06-10 11:48:50 | A04 | A | 85 | 3.5 | 100 | CAL |   | 3 | 333.48 | 2.9747 |   | 22.24 | 101.56 | Y |
| 1051 | 2025-06-10 11:59:32 | A04 | A | 85 | 3.5 | 100 | IC | 300 | 3 | 333.37 |   | 1.4748 | 22.21 | 101.55 | Y |
| 1052 | 2025-06-10 12:01:12 | A04 | A | 85 | 3.5 | 100 | IC | 300 | 3 | 330.7 |   | 1.4715 | 22.24 | 101.57 | Y |
| 1053 | 2025-06-10 12:02:46 | A04 | A | 85 | 3.5 | 100 | IC | 300 | 3 | 335.33 |   | 1.4831 | 22.25 | 101.57 | Y |
| 1054 | 2025-06-10 12:04:00 | A04 | A | 85 | 3.5 | 100 | IC | 300 | 3 | 332.51 |   | 1.4752 | 22.27 | 101.56 | Y |
| 1055 | 2025-06-10 12:05:17 | A04 | A | 85 | 3.5 | 100 | IC | 300 | 3 | 331.53 |   | 1.4668 | 22.22 | 101.54 | Y |
| 1056 | 2025-06-10 12:19:06 | A04 | A | 85 | 3.5 | 100 | IC | 150 | 3 | 330.22 |   | 1.0336 | 22.25 | 101.54 | Y |
| 1057 | 2025-06-10 12:20:56 | A04 | A | 85 | 3.5 | 100 | IC | 150 | 3 | 332.43 |   | 1.0394 | 22.21 | 101.57 | Y |
| 1058 | 2025-06-10 12:22:38 | A04 | A | 85 | 3.5 | 100 | IC | 150 | 3 | 331.12 |   | 1.0379 | 22.22 | 101.54 | Y |
| 1059 | 2025-06-10 12:24:43 | A04 | A | 85 | 3.5 | 100 | IC | 150 | 3 | 334.63 |   | 1.0417 | 22.24 | 101.56 | Y |

… (346 more rows in the original file)

**Sheet: ConvBeam**

| irr | pulses | dT\_mK | Q\_nC | T\_C | P\_kPa |
|---|---|---|---|---|---|
| R1 | 12000 | 4.4632 | 2.8445 | 21.87 | 101.41 |
| R2 | 12000 | 4.4683 | 2.8445 | 21.78 | 101.39 |
| R3 | 12000 | 4.4715 | 2.8482 | 21.83 | 101.45 |
| R4 | 12000 | 4.4791 | 2.8476 | 21.77 | 101.41 |
| R5 | 12000 | 4.4666 | 2.8503 | 21.86 | 101.41 |
| R6 | 12000 | 4.4724 | 2.8407 | 21.85 | 101.45 |

**Sheet: Profiles**

| z\_cm | axis | pos\_mm | rel\_dose\_pct |
|---|---|---|---|
| 150 | x | -40 | 91.9 |
| 150 | x | -39 | 91.9 |
| 150 | x | -38 | 92.5 |
| 150 | x | -37 | 93.1 |
| 150 | x | -36 | 93 |
| 150 | x | -35 | 92.8 |
| 150 | x | -34 | 93.9 |
| 150 | x | -33 | 93.5 |
| 150 | x | -32 | 93.8 |
| 150 | x | -31 | 95.2 |
| 150 | x | -30 | 95.2 |
| 150 | x | -29 | 95.1 |
| 150 | x | -28 | 96.2 |
| 150 | x | -27 | 95.9 |
| 150 | x | -26 | 95.7 |
| 150 | x | -25 | 96.6 |
| 150 | x | -24 | 97.2 |
| 150 | x | -23 | 96.6 |
| 150 | x | -22 | 97.4 |
| 150 | x | -21 | 98 |
| 150 | x | -20 | 97.5 |
| 150 | x | -19 | 98.5 |
| 150 | x | -18 | 98 |
| 150 | x | -17 | 97.6 |
| 150 | x | -16 | 99 |
| 150 | x | -15 | 99.2 |
| 150 | x | -14 | 98.7 |
| 150 | x | -13 | 99.3 |
| 150 | x | -12 | 99.2 |
| 150 | x | -11 | 100 |
| 150 | x | -10 | 98.3 |
| 150 | x | -9 | 99.2 |
| 150 | x | -8 | 99.4 |
| 150 | x | -7 | 99.2 |
| 150 | x | -6 | 99.7 |
| 150 | x | -5 | 99.6 |
| 150 | x | -4 | 99.9 |
| 150 | x | -3 | 100.4 |
| 150 | x | -2 | 99.7 |
| 150 | x | -1 | 99.9 |
| 150 | x | 0 | 100.2 |
| 150 | x | 1 | 99.7 |
| 150 | x | 2 | 100.8 |
| 150 | x | 3 | 99.4 |
| 150 | x | 4 | 100.4 |
| 150 | x | 5 | 99 |
| 150 | x | 6 | 98.6 |
| 150 | x | 7 | 100 |
| 150 | x | 8 | 99.7 |
| 150 | x | 9 | 99.6 |
| 150 | x | 10 | 98.7 |
| 150 | x | 11 | 99.3 |
| 150 | x | 12 | 98.8 |
| 150 | x | 13 | 98.7 |
| 150 | x | 14 | 99.3 |
| 150 | x | 15 | 98.4 |
| 150 | x | 16 | 98.2 |
| 150 | x | 17 | 98.4 |
| 150 | x | 18 | 98.5 |

… (1,885 more rows in the original file)

**Sheet: VSweep**

| setting | V | rep | Q\_corr\_nC\_per\_pulse |
|---|---|---|---|
| C02 | 100 | 1 | 0.1217 |
| C02 | 100 | 2 | 0.1219 |
| C02 | 100 | 3 | 0.1219 |
| C02 | 125 | 1 | 0.1345 |
| C02 | 125 | 2 | 0.1347 |
| C02 | 125 | 3 | 0.1346 |
| C02 | 150 | 1 | 0.1447 |
| C02 | 150 | 2 | 0.1446 |
| C02 | 150 | 3 | 0.1447 |
| C02 | 200 | 1 | 0.1596 |
| C02 | 200 | 2 | 0.1595 |
| C02 | 200 | 3 | 0.1596 |
| C02 | 250 | 1 | 0.1696 |
| C02 | 250 | 2 | 0.1696 |
| C02 | 250 | 3 | 0.1697 |
| C02 | 300 | 1 | 0.1766 |
| C02 | 300 | 2 | 0.1764 |
| C02 | 300 | 3 | 0.1766 |
| C02 | 350 | 1 | 0.1816 |
| C02 | 350 | 2 | 0.1814 |
| C02 | 350 | 3 | 0.1814 |
| C02 | 400 | 1 | 0.1851 |
| C02 | 400 | 2 | 0.185 |
| C02 | 400 | 3 | 0.1847 |
| A03 | 100 | 1 | 0.2064 |
| A03 | 100 | 2 | 0.2066 |
| A03 | 100 | 3 | 0.2067 |
| A03 | 125 | 1 | 0.2363 |
| A03 | 125 | 2 | 0.2359 |
| A03 | 125 | 3 | 0.2359 |
| A03 | 150 | 1 | 0.2609 |
| A03 | 150 | 2 | 0.2613 |
| A03 | 150 | 3 | 0.2609 |
| A03 | 200 | 1 | 0.3015 |
| A03 | 200 | 2 | 0.3016 |
| A03 | 200 | 3 | 0.3011 |
| A03 | 250 | 1 | 0.3306 |
| A03 | 250 | 2 | 0.331 |
| A03 | 250 | 3 | 0.3306 |
| A03 | 300 | 1 | 0.3528 |
| A03 | 300 | 2 | 0.3527 |
| A03 | 300 | 3 | 0.3522 |
| A03 | 350 | 1 | 0.3687 |
| A03 | 350 | 2 | 0.3687 |
| A03 | 350 | 3 | 0.3691 |
| A03 | 400 | 1 | 0.3812 |
| A03 | 400 | 2 | 0.3805 |
| A03 | 400 | 3 | 0.3816 |
| A06 | 100 | 1 | 0.4502 |
| A06 | 100 | 2 | 0.4508 |
| A06 | 100 | 3 | 0.4506 |
| A06 | 125 | 1 | 0.5361 |
| A06 | 125 | 2 | 0.5368 |
| A06 | 125 | 3 | 0.5367 |
| A06 | 150 | 1 | 0.6147 |
| A06 | 150 | 2 | 0.6152 |
| A06 | 150 | 3 | 0.6148 |
| A06 | 200 | 1 | 0.7526 |
| A06 | 200 | 2 | 0.7521 |

… (13 more rows in the original file)

## JCDM-2025-0417\_R1\_manuscript.pdf

[Open the file](inputs/JCDM-2025-0417_R1_manuscript.pdf) · PDF, 504 KB

```
--- page 1 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
Space-charge suppression of ion recombination in a plane-parallel 
ionization chamber at up to 7 Gy per pulse, observed with an 
absolute graphite calorimeter
Alejandra West, Floyd Dunn, Jack Kowalski and Maria Jensen
Accelerator Dosimetry Group, Tidewater Institute for Accelerator Science, Norfolk, VA
Article type: Original research. Manuscript: JCDM-2025-0417.R1. Revised: 27 February 2026
Abstract
Purpose. Ultra-high dose-rate (UHDR) electron beams deliver doses per pulse (DPP) several orders of 
magnitude above those of conventional linacs, and ion recombination in ionization chambers becomes 
the dominant correction. We determine the recombination correction factor ks of a 1 mm gap plane-
parallel chamber up to 7.4 Gy per pulse by comparison with an absolute graphite calorimeter. Methods. 
A research linac delivering 9 MeV electrons in pulses of up to 3.5 µs was used. DPP was varied through 
the distance from the scattering foil (30–150 cm), the pulse width and the gun-grid voltage. At each of 22 
settings the dose to water from the calorimeter was compared with the chamber reading at 300 V and 150 
V. Results. The calorimeter and chamber agree within 0.3% in the conventional beam. ks rises from 
1.005 at 0.02 Gy to 1.711 at 7.4 Gy per pulse. Above about 2 Gy per pulse ks falls progressively below 
the free-electron model of Boag, reaching a deficit of 9% at 7.4 Gy. A model with one additional space-
charge term is strongly preferred (ΔAIC = 60). The quadratic two-voltage formula reproduces the 
calorimetric ks to within 3% up to 0.25 Gy per pulse. Conclusions. Space charge suppresses 
recombination at high DPP. We give an expression for ks up to 7 Gy per pulse, and recommend the 
quadratic two-voltage method for routine use up to 0.25 Gy per pulse.
1. Introduction
Irradiation at mean dose rates above about 40 Gy/s can spare normal tissue while preserving tumor 
control [1, 2], and several centers have converted clinical linacs or installed dedicated electron machines 
in order to study the effect. The dose per pulse in these beams ranges from tens of milligray to several 
gray, compared with about 0.3 mGy in conventional therapy [6, 7]. Ionization chambers remain the 
instrument of choice in the clinic because of their stability and their traceable calibration, but at these 
doses per pulse a large part of the charge liberated in the cavity recombines before it can be collected [8–
10, 14].
The theory of general recombination in pulsed beams was given by Boag [3] and extended by Boag, 
Hochhäuser and Balk [4] to include the fraction of electrons that escape attachment and reach the anode 
as free electrons. Petersson et al. [10] measured ks of a chamber of the Advanced Markus type up to 
about 10 Gy per pulse with passive dosimeters and gave an empirical expression. Gotz et al. [11] and 
1
5
10
15
20
25
30

--- page 2 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
Kranzer et al. [13] treated the problem numerically, including the perturbation of the electric field by 
space charge. Calorimetric data at several gray per pulse remain few [12].
Passive dosimeters carry uncertainties of 2–4%. A calorimeter is independent of dose rate, and offers a 
direct route to the dose in a single pulse. This work has three aims: (i) to establish a graphite calorimeter 
as an absolute reference in a UHDR electron beam; (ii) to measure ks over more than two decades in DPP 
and test the free-electron model at its upper end; and (iii) to assess whether the two-voltage method 
(TVA), which most clinics already use, can be extended to UHDR conditions.
2. Materials and methods
2.1 Beam and irradiation geometry
Irradiations were made in June 2025 on the Institute's S-band research linac, operated at a nominal 
energy of 9 MeV (R50 = 3.6 g cm−2 in water). The beam leaves through a 50 µm titanium window and a 
thin aluminum scattering foil and travels through air without further collimation (figure 1). The 
macropulse is rectangular to within 5%, with a maximum width of 3.5 µs. The charge in each pulse was 
recorded with a beam current transformer (BCT) mounted directly downstream of the foil.
Figure 1. Irradiation geometry (not to scale). The calorimeter and the chamber are placed in turn at the same point on the 
beam axis.
Three series were recorded (table 1). In series A the distance z from the foil to the detector plane was 
changed from 150 cm to 30 cm at full beam output. In series B the distance was fixed at 30 cm and the 
pulse width, or the gun-grid voltage, was reduced. In series C the distance was fixed at 100 cm and the 
gun-grid voltage was reduced. Where the dose in one pulse was below 2 Gy, a train of pulses at 10 Hz 
was delivered so as to raise the signal; the ions are cleared fully between pulses at this frequency. DPP is 
stated throughout as dose to water at the detector plane, as measured by the calorimeter.
Table 1. Irradiation series. Grid setting is the pulse charge relative to full output.
Series
z (cm)
Pulse width (µs)
Grid (%)
DPP range (Gy)
A
150 – 30 (12 
distances)
3.5
100
0.20 – 7.4
B
30
3.5 – 2.0
100 – 0.6
up to 6.3
C
100
3.5
73 – 4
0.020 – 0.40
2
35
40
45
50
55

--- page 3 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
Detectors were irradiated in a water-equivalent plastic phantom of 30 × 30 cm2, with the point of 
measurement at a water-equivalent depth of 2.1 g cm−2, close to the reference depth for this beam quality. 
The front face of the phantom was normal to the beam axis and alignment was by laser to ±0.3 mm.
2.2 Graphite calorimeter
The calorimeter is a probe-type instrument with a disc-shaped graphite core in a graphite jacket, mounted 
in PMMA (Supplement S1). The design follows published work with graphite calorimeters in very short, 
intense electron pulses [12]. The temperature of the core is sensed by two thermistors in opposite arms of 
a d.c. bridge. Dose to water is
where ΔT is the temperature rise of the core and S = 0.8059 Gy mK−1 is the calorimeter sensitivity, which 
includes the specific heat of the core assembly and the conversion from graphite to water. ΔT was 
obtained by linear extrapolation of the pre- and post-irradiation drifts to the middle of the irradiation 
(figure 2). In a single pulse the energy is deposited in 3.5 µs, which is far shorter than any thermal time 
constant of the device, and no additional correction for heat loss is needed. The calorimeter signal 
depends only on absorbed energy. It is therefore independent of the dose rate and provides an absolute 
measurement of the dose.
Figure 2. Core temperature for a single pulse of 7.4 Gy. The lines are the fitted drifts; the rise is taken at the time of the 
pulse.
2.3 Ionization chamber and recombination factor
The chamber is a vented plane-parallel chamber of the Advanced Markus type with an electrode 
separation of 1 mm and a collecting electrode 5 mm in diameter. It was operated at 300 V, and at 150 V 
for the two-voltage method. Charge was measured with a reference-class electrometer. Absorbed dose to 
water calibration (ND,w = 1.398 Gy nC−1) is traceable to the national standard through an accredited 
laboratory, with kQ = 0.905. The recombination factor was obtained from
3
60
65
70
75
80

--- page 4 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
where Q300 is the charge per pulse at 300 V. Each setting consists of five irradiations of the calorimeter, 
five of the chamber at 300 V and five at 150 V, all normalized to the same BCT charge.
2.4 Corrections to the chamber reading
kTP refers to 22 °C and 101.325 kPa. The air temperature was measured inside the phantom, next to the 
chamber, and the chamber was allowed to equilibrate for at least 20 minutes. The polarity correction kpol 
= 1.002 was measured in the conventional beam by reversing the polarity at 300 V, and was assumed to 
hold at all DPP.
The lateral dose profile narrows as the detectors approach the foil. Profiles were therefore measured with 
radiochromic film (EBT-XD) [15] at the measurement depth at every distance (Supplement S3), and the 
reading was corrected for averaging over the collecting electrode of the chamber by a factor kvol 
calculated from a two-dimensional Gaussian fitted to the profiles. The correction increases from 1.0002 
at 150 cm to 1.0068 at 30 cm. With this correction the field is uniform for the purpose of the comparison.
2.5 Data selection and uncertainties
Settings at which the BCT signal was judged unreliable were excluded (Supplement S4), leaving 22 
settings for analysis. Uncertainties were evaluated following the GUM [17]. The combined standard 
uncertainty of ks is 0.9% (k = 1); the budget is given in Supplement S6. Error bars in the figures are k = 2.
2.6 Recombination models
In the free-electron model [4] the collection efficiency is
where p is the fraction of electrons collected free, d = 1 mm is the electrode separation, V the polarizing 
voltage, q = 0.03203 C m−3 Gy−1 the charge density liberated in the cavity per unit dose to water and μ = 
3.02 × 1010 V m C−1 the recombination constant [5]. Only p was adjusted. To describe the data at high 
DPP we introduce a term linear in the density of space charge, and hence in the DPP:
Equations (4) and (5) were each fitted to all 22 settings, weighted by the combined uncertainty, and 
compared by the Akaike information criterion (AIC) [16].
4
85
90
95
100
105
110

--- page 5 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
2.7 Two-voltage method
The two-voltage correction is calculated from the quadratic form of the general recombination law [6, 
18–20], in which the reciprocal of the collected charge is linear in 1/V2:
Voltage sweeps from 100 V to 400 V were recorded at three DPPs to verify this dependence.
3. Results
3.1 Agreement in the conventional beam
In the conventional mode of the linac (0.3 mGy per pulse, 20 × 20 cm2 applicator) the dose from the 
calorimeter and the dose from the chamber agreed within 0.3% in each of six irradiations, with a mean 
ratio of 1.000. This agreement between two independent methods validates the calorimeter as an absolute 
standard for the UHDR measurements, and confirms the chamber calibration.
3.2 Recombination as a function of dose per pulse
Table 2 and figure 3 show ks at 300 V. Full data for all settings used are in Supplement S5. The 
correction amounts to 5% at 0.1 Gy per pulse, 21% at 0.5 Gy and 71% at 7.4 Gy.
Table 2. Recombination factor at selected settings. ks has a standard uncertainty of 0.9%.
z (cm)
DPP (Gy)
Q300 (nC)
ks measured
Eq. (4)
Eq. (5)
100
0.0199
0.01567
1.005
1.011
1.010
100
0.0598
0.04600
1.026
1.031
1.030
100
0.0994
0.07516
1.045
1.051
1.049
150
0.201
0.1453
1.095
1.097
1.094
100
0.541
0.3527
1.212
1.220
1.211
70
1.25
0.7147
1.384
1.394
1.370
60
1.76
0.9540
1.458
1.481
1.446
50
2.62
1.344
1.536
1.591
1.534
40
4.21
2.024
1.637
1.727
1.628
33
6.17
2.858
1.697
1.834
1.680
30
7.40
3.395
1.711
1.882
1.693
Up to about 1.5 Gy per pulse the data are described by the free-electron model within the uncertainty. At 
higher DPP the measured ks falls progressively below the model. The deficit is 3% at 2.6 Gy and 9% at 
7.4 Gy, which is ten times the combined standard uncertainty of a single setting, and it is found in every 
setting above 2.5 Gy per pulse.
5
115
120
125

--- page 6 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
Figure 3. (a) Recombination factor at 300 V for series A, B and C, pooled. (b) Deviation from the free-electron model. 
The dashed and solid lines use the value of p from the fit of Eq. (5). Error bars are k = 2.
Fitting equation (4) to all settings gives p = 0.461 with χ2 = 85.5 for 21 degrees of freedom, which is 
unacceptable. Equation (5) gives p = 0.418 ± 0.005 and β = (13.6 ± 1.6) × 10−3 Gy−1 with χ2 = 23.1 for 20 
degrees of freedom. The difference in AIC is 60 in favor of equation (5). The space-charge term is 
therefore required by the data at a significance above eight standard deviations.
3.3 Two-voltage method
Figure 4 shows the reciprocal of the collected charge against 1/V2 for three DPPs. The quadratic form 
describes the data over the whole range of voltage, with R2 = 0.98 at each DPP. The factor calculated 
from equation (6) is compared with the calorimetric ks in table 3 and figure 5. Agreement is within 3% at 
all settings up to 0.25 Gy per pulse. Above this value the two-voltage method falls below the calorimetric 
result, by 7% at 0.54 Gy and by 23% at 7.4 Gy.
Figure 4. Reciprocal charge per pulse (mean of three readings) against the inverse square of the voltage, 100–400 V. 
Lines are linear fits.
6
130
135
140
145

--- page 7 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
Table 3. Two-voltage correction, Eq. (6), compared with the calorimeter. All charges at 300 V and 150 V.
DPP (Gy)
Q300/Q150
ks, Eq. (6)
ks, calorimeter
Difference (%)
0.0199
1.0274
1.009
1.005
+0.4
0.0349
1.0469
1.016
1.012
+0.3
0.0598
1.0693
1.024
1.026
-0.3
0.0994
1.1101
1.038
1.045
-0.7
0.149
1.1547
1.054
1.068
-1.3
0.201
1.1906
1.068
1.095
-2.5
0.248
1.2200
1.079
1.111
-2.9
0.541
1.3505
1.132
1.212
-6.6
1.25
1.4988
1.199
1.384
-13.4
2.62
1.6119
1.256
1.536
-18.2
4.21
1.6650
1.285
1.637
-21.5
7.40
1.7152
1.313
1.711
-23.3
Figure 5. Difference between the two-voltage correction of Eq. (6) and the calorimetric ks. The band shows ±3%.
4. Discussion
The present data extend calorimetric determination of ks for this type of chamber to above 7 Gy per 
pulse. Two results deserve comment.
First, above about 2 Gy per pulse recombination is weaker than predicted by the free-electron model. The 
deficit grows in proportion to the DPP, and we attribute it to space charge. At 5 Gy per pulse the charge 
density liberated in the cavity exceeds 0.1 C m−3, and on separation it can produce a field larger than the 
applied field of 3 kV cm−1. After the electrons have left, the positive ions raise the field in front of the 
cathode. Electrons liberated during the remainder of the pulse are swept out faster, escape attachment and 
are collected free, so that fewer negative ions are available for recombination. The effective free-electron 
fraction thus increases with the DPP. A field perturbation of this kind is in line with the numerical work 
of Gotz et al. [11] and Kranzer et al. [13], who found that space charge must be included in the 
description of this type of chamber at high DPP. We believe that the present work gives the first 
calorimetric evidence of its suppressing effect on recombination.
Neither averaging over the profile nor the pulse structure can account for the effect. The correction for 
lateral averaging is applied and nowhere exceeds 0.7%. Series A was measured at constant pulse width, 
whereas series B was measured at constant distance with the pulse width changed; both show the deficit. 
7
150
155
160

--- page 8 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
Uncertainty in the absolute dose cannot produce it either, as an error in S would displace all settings by 
the same factor.
Second, the two-voltage method in its quadratic form is a practical option for intermediate-DPP beams. It 
needs no calorimeter, makes no assumption about the free-electron fraction and agrees with the 
calorimeter within 3% up to 0.25 Gy per pulse. This covers the DPP of several converted clinical linacs 
in use for preclinical work at the isocenter. The failure of the two-voltage method often reported at high 
DPP [8–10] concerns its linear form.
The results apply to a chamber with a 1 mm gap at 300 V. Chambers with a larger gap will show larger 
corrections, and the value of β should then be determined anew.
5. Recommendations for users
For beams of up to 0.25 Gy per pulse, we recommend that ks be determined by the two-voltage method 
with equation (6). For beams between 0.25 and 7 Gy per pulse, equation (5) with the parameters of 
section 3.2 may be used to calculate the dose from a reading at 300 V with any chamber of this type. 
Table 4 gives values for direct use. As ks depends on the dose, two or three iterations are needed.
Table 4. Recommended ks for an Advanced Markus-type chamber at 300 V, from Eq. (5).
DPP 
(Gy)
0.05
0.1
0.25
0.5
1
2
3
4
5
6
7
ks (300 
V)
1.026
1.050
1.113
1.199
1.323
1.475
1.563
1.619
1.655
1.678
1.690
6. Conclusions
The recombination factor of a 1 mm plane-parallel chamber has been measured up to 7.4 Gy per pulse 
against an absolute graphite calorimeter. Space charge suppresses recombination above about 2 Gy per 
pulse and lowers ks by 9% at 7.4 Gy compared with the free-electron model. The calorimeter has been 
validated as an independent standard by its agreement with the chamber in the conventional beam. 
Equation (5) and the quadratic two-voltage method together offer users a complete procedure for DPPs 
from the conventional range to 7 Gy.
Data availability. Readings for every irradiation, film profiles and voltage sweeps are provided in the 
data file.
Conflict of interest. None declared.
References
1.
Favaudon V, et al. Ultrahigh dose-rate FLASH irradiation increases the differential response 
between normal and tumor tissue in mice. Sci Transl Med. 2014;6:245ra93.
2.
Vozenin MC, et al. The advantage of FLASH radiotherapy confirmed in mini-pig and cat-cancer 
patients. Clin Cancer Res. 2019;25:35–42.
3.
Boag JW. Ionization measurements at very high intensities. Part I: Pulsed radiation beams. Br J 
Radiol. 1950;23:601–611.
4.
Boag JW, Hochhäuser E, Balk OA. The effect of free-electron collection on the recombination 
correction to ionization measurements of pulsed radiation. Phys Med Biol. 1996;41:885–897.
8
165
170
175
180
185
190
195

--- page 9 of 9 ---
JCDM-2025-0417.R1   |   Confidential: for peer review only
5.
Boag JW, Currant J. Current collection and ionic recombination in small cylindrical ionization 
chambers exposed to pulsed radiation. Br J Radiol. 1980;53:471–478.
6.
Almond PR, et al. AAPM's TG-51 protocol for clinical reference dosimetry of high-energy 
photon and electron beams. Med Phys. 1999;26:1847–1870.
7.
IAEA. Absorbed dose determination in external beam radiotherapy. Technical Reports Series 
No. 398. Vienna: IAEA; 2000.
8.
Di Martino F, et al. Ion recombination correction for very high dose-per-pulse high-energy 
electron beams. Med Phys. 2005;32:2204–2210.
9.
Laitano RF, et al. Charge collection efficiency in ionization chambers exposed to electron beams 
with high dose per pulse. Phys Med Biol. 2006;51:6419–6436.
10.
Petersson K, et al. High dose-per-pulse electron beam dosimetry – A model to correct for the ion 
recombination in the Advanced Markus ionization chamber. Med Phys. 2017;44:1157–1167.
11.
Gotz M, et al. A new model for volume recombination in plane-parallel chambers in pulsed 
fields of high dose-per-pulse. Phys Med Biol. 2017;62:8634–8654.
12.
McManus M, et al. The challenge of ionisation chamber dosimetry in ultra-short pulsed high 
dose-rate Very High Energy Electron beams. Sci Rep. 2020;10:9089.
13.
Kranzer R, et al. Ion collection efficiency of ionization chambers in ultra-high dose-per-pulse 
electron beams. Med Phys. 2021;48:819–830.
14.
Schüller A, et al. The European Joint Research Project UHDpulse – Metrology for advanced 
radiotherapy using particle beams with ultra-high pulse dose rates. Phys Med. 2020;80:134–150.
15.
ISO/ASTM 51275. Practice for use of a radiochromic film dosimetry system.
16.
Akaike H. A new look at the statistical model identification. IEEE Trans Automat Contr. 
1974;19:716–723.
17.
JCGM 100:2008. Evaluation of measurement data – Guide to the expression of uncertainty in 
measurement.
18.
Bryant J. Collection curves of gas-filled area monitors under steady gamma irradiation. J Radiat 
Instrum Meth. 2016;11:204–212.
19.
Bryant J, et al. Inverse-square voltage behavior of pressurized ionization counters in a cobalt-60 
field. J Radiat Instrum Meth. 2018;13:88–97.
20.
Bryant J, et al. A two-voltage correction for continuously irradiated stack-effluent monitors. J 
Radiat Instrum Meth. 2021;16:41–49.
9
200
205
210
215
220
225
```

## JCDM-2025-0417\_R1\_response.docx

[Open the file](inputs/JCDM-2025-0417_R1_response.docx) · Word document, 13 KB

**Manuscript JCDM-2025-0417.R1**, 27 February 2026

Dear Dr. Hernandez,

We thank both reviewers for their careful reading. Our answers follow each comment. While revising the analysis we also looked more closely at the deviation from the free-electron model at high dose per pulse, which the first version mentioned only in passing. We now consider it the main result of the paper, and the title has been changed to reflect it.

Alejandra West, for the authors

#### Reviewer 1

**1.1 Is the calorimeter independent of the chamber?**

Yes. A calorimeter measures temperature rise, which depends only on the absorbed energy and the specific heat. It does not depend on the dose rate and needs no correction for recombination. It is thus a primary method. Its agreement with the calibrated chamber within 0.3% in the conventional beam (section 3.1) confirms this. Details of the construction, heat transfer and sensitivity have been added as Supplement S1.

**1.2 Lateral profiles and volume averaging.**

We agree that this was missing. Film profiles at all 12 distances are now in Supplement S3 and in the data file. As the reviewer expected, the beam is narrow at 30 cm. We have calculated the averaging over the 5 mm collecting electrode from the fitted profiles and applied it as *k*_(vol) to every setting. The correction is at most 0.7%. The effect is therefore small, and it is fully corrected in the revised manuscript.

**1.3 Polarity at high dose per pulse.**

We have measured the polarity effect at 30 cm and full output. The result, *k*_(pol) = 1.004, differs by 0.2% from the value in the conventional beam, and this is covered by the uncertainty budget. The measurement has been added to section 2.4 and Supplement S2.

**1.4 Pooling of the series and exclusions.**

Series A (distance) and B (pulse width) overlap between 4.2 and 6.3 Gy per pulse, where they agree within 4%. In view of the expanded uncertainty we consider pooling justified. Two independent ways of changing the dose per pulse lead to the same deviation, which strengthens our conclusion. Five settings with an unreliable beam monitor signal were excluded. They are listed in Supplement S4.

**1.5 Uncertainty budget.**

Added as Supplement S6, following the GUM. The combined standard uncertainty is 0.9%.

**1.6 Definition of dose per pulse; depth and position.**

Now given in section 2.1: dose to water per pulse at the detector plane, at 2.1 g cm⁻² water-equivalent depth on the beam axis, as measured by the calorimeter.

#### Reviewer 2

**2.1 Form of the two-voltage formula.**

We are grateful for this comment, which has changed our conclusion. We have replaced the linear by the quadratic form throughout (section 2.7, equation (6), figures 4 and 5, table 3, abstract and recommendations). The reciprocal charge is well described against 1/*V*² (*R*² = 0.98), and the two-voltage result now agrees with the calorimeter within 3% up to 0.25 Gy per pulse. With the linear form the difference was +15% at this dose per pulse. The statement that the method should not be used above 30 mGy per pulse has been removed, and we now recommend it.

**2.2 Heat conduction during the pulse.**

We have not made this change. In 3.5 µs heat diffuses about 33 µm in graphite, against a core 2 mm thick, so conduction during the pulse is negligible however large the dose rate is. Heat loss after the pulse is slow (time constant about 900 s) and is taken into account by the extrapolation of the drift. An explanation has been added in Supplement S1.2.

**2.3 Data file.**

Supplied. It contains all irradiations, including those not used, as well as the film profiles and voltage sweeps.

**2.4 Literature.**

The three papers have been added as references 18–20.

**2.5 Temperature measurement.**

Inside the phantom, next to the chamber, after at least 20 minutes of equilibration. Added to section 2.4.

## JCDM-2025-0417\_R1\_supplement.pdf

[Open the file](inputs/JCDM-2025-0417_R1_supplement.pdf) · PDF, 352 KB

```
--- page 1 of 4 ---
JCDM-2025-0417.R1   |   Supplementary material   |   Confidential: for peer review only
Supplementary material
Space-charge suppression of ion recombination in a plane-parallel ionization chamber at up to 7 Gy per 
pulse, observed with an absolute graphite calorimeter. A. West, F. Dunn, J. Kowalski, M. Jensen. 
Manuscript JCDM-2025-0417.R1
S1. Calorimeter
S1.1 Construction
The core is a disc of high-purity graphite (density 1.84 g cm−3), 20.0 mm in diameter and 2.0 mm thick, held 
by three polystyrene pins in a graphite jacket. The 1.0 mm gap is evacuated to below 0.1 Pa. Two NTC 
thermistors (10 kΩ, bead diameter 0.35 mm) are glued in radial holes 4 mm on either side of the axis. The 
jacket is enclosed in PMMA with outer dimensions 60 × 60 × 18 mm3 (figure S1). The bridge is operated at 
1.0 V d.c. and read at 10 Hz. The readout noise corresponds to about 12 µK per sample.
Figure S1. Section through the calorimeter (dimensions in mm, not to scale).
S1.2 Heat transfer
The main time constant for heat loss from the core is about 900 s. During a pulse of 3.5 µs heat diffuses over a 
distance of (4αt)1/2 ≈ 33 µm in graphite (α ≈ 8 × 10−5 m2 s−1), which is negligible in comparison with the core. 
Temperature differences within the core decay in about 1 s. The fit to the post-irradiation drift starts 5 s after 
the last pulse. For pulse trains (at most 10 s) and for the irradiations in the conventional beam (60 s), the drifts 
were extrapolated to the middle of the irradiation. The estimated residual effect is below 0.2%.
S1.3 Sensitivity
The specific heat of the core assembly, which includes the thermistors, adhesive and pins, was not measured 
separately, and the bridge has no calibration heater. The sensitivity S was therefore assigned in the 
conventional 9 MeV beam (0.3 mGy per pulse, 200 Hz, 60 s, 20 × 20 cm2 applicator). It is the ratio of the 
summed dose from the plane-parallel chamber, placed at the same point, to the summed temperature rise for 
the six irradiations R1–R6 of the data file. This gives S = 0.8059 Gy mK−1. With this value the single 
irradiations agree with the chamber within 0.3% (standard deviation 0.2%). The same S was used for all 
UHDR measurements.
1

--- page 2 of 4 ---
JCDM-2025-0417.R1   |   Supplementary material   |   Confidential: for peer review only
S2. Chamber corrections
Quantity
Value
Remark
ND,w
1.398 Gy nC−1
calibration certificate, April 2025, 300 V
kQ
0.905
for R50 = 3.6 g cm−2
kpol
1.002
conventional beam, ±300 V
kTP
by irradiation
reference 22 °C, 101.325 kPa
kvol
table S1
collecting electrode Ø 5 mm
ks, conventional
1.000
0.3 mGy per pulse
S3. Lateral profiles
Film (EBT-XD) was exposed at the measurement depth in the phantom at each distance, scanned at 72 dpi 
after 24 h and converted to dose with a calibration from the conventional beam. Profiles along x and y through 
the axis are well described by Gaussians (figure S2). Table S1 gives the full width at half maximum (FWHM), 
the relative dose at the edge of the collecting electrode and the resulting kvol.
Table S1. Film profiles and chamber averaging correction.
z (cm)
FWHM x (mm)
FWHM y (mm)
Dose at 2.5 mm (%)
kvol
150
226.1
233.7
100.0
1.0002
120
167.7
176.6
99.9
1.0003
100
134.3
141.2
99.9
1.0005
85
111.3
116.7
99.9
1.0007
70
88.5
93.1
99.8
1.0011
60
74.2
77.9
99.7
1.0015
50
60.3
63.5
99.5
1.0023
45
53.8
56.6
99.4
1.0029
40
47.3
49.6
99.2
1.0037
36
42.2
44.3
99.0
1.0046
33
38.4
40.4
98.8
1.0056
30
34.8
36.6
98.6
1.0068
Figure S2. Film profiles at three distances. The shaded band is the collecting electrode of the chamber.
S4. Settings and exclusions
All 27 settings are listed in table S2. Five settings of series B, recorded at 30 cm with reduced gun-grid 
voltage (B04–B08), were not used in the analysis. At three of them the evaluation gave ks below unity, which 
is not physical. We attribute this to the poor signal-to-noise ratio of the BCT at low pulse charge. The range of 
DPP is covered by series C. The readings of the excluded settings are kept in the data file and marked N.
2

--- page 3 of 4 ---
JCDM-2025-0417.R1   |   Supplementary material   |   Confidential: for peer review only
Table S2. Settings.
Setting
z (cm)
Pulse width (µs)
Grid (%)
Used
A01
150
3.5
100.0
yes
A02
120
3.5
100.0
yes
A03
100
3.5
100.0
yes
A04
85
3.5
100.0
yes
A05
70
3.5
100.0
yes
A06
60
3.5
100.0
yes
A07
50
3.5
100.0
yes
A08
45
3.5
100.0
yes
A09
40
3.5
100.0
yes
A10
36
3.5
100.0
yes
A11
33
3.5
100.0
yes
A12
30
3.5
100.0
yes
B01
30
3.0
100.0
yes
B02
30
2.5
100.0
yes
B03
30
2.0
100.0
yes
B04
30
3.5
9.8
no
B05
30
3.5
4.9
no
B06
30
3.5
2.4
no
B07
30
3.5
1.2
no
B08
30
3.5
0.6
no
C01
100
3.5
73.3
yes
C02
100
3.5
45.8
yes
C03
100
3.5
27.5
yes
C04
100
3.5
18.3
yes
C05
100
3.5
11.0
yes
C06
100
3.5
6.4
yes
C07
100
3.5
3.7
yes
S5. Results for all settings used
Table S3. Reduced data. SD is the standard deviation of the five calorimeter irradiations. Charges are per pulse, corrected 
for kTP and kpol.
Setting
DPP (Gy)
SD (%)
Q300 (nC)
Q150 (nC)
kvol
ks
ks, Eq. (6)
A01
0.2014
0.48
0.1453
0.1221
1.0002
1.0951
1.0679
A02
0.3481
0.31
0.2391
0.1880
1.0003
1.1506
1.0997
A03
0.5409
0.30
0.3527
0.2611
1.0005
1.2117
1.1323
A04
0.7963
0.13
0.4914
0.3466
1.0007
1.2799
1.1617
A05
1.253
0.39
0.7147
0.4769
1.0011
1.3845
1.1994
A06
1.762
0.20
0.9540
0.6146
1.0015
1.4578
1.2256
A07
2.619
0.39
1.344
0.8340
1.0023
1.5365
1.2562
A08
3.273
0.30
1.620
0.9867
1.0029
1.5921
1.2723
A09
4.207
0.38
2.024
1.216
1.0037
1.6367
1.2848
A10
5.192
0.30
2.440
1.448
1.0046
1.6742
1.2960
A11
6.171
0.34
2.858
1.678
1.0056
1.6972
1.3062
A12
7.398
0.21
3.395
1.979
1.0068
1.7108
1.3130
B01
6.320
0.33
2.967
1.743
1.0068
1.6721
1.3057
B02
5.267
0.33
2.524
1.493
1.0068
1.6386
1.2992
B03
4.217
0.28
2.097
1.254
1.0068
1.5787
1.2890
C01
0.3981
0.20
0.2704
0.2084
1.0005
1.1633
1.1099
C02
0.2481
0.29
0.1763
0.1445
1.0005
1.1113
1.0791
3

--- page 4 of 4 ---
JCDM-2025-0417.R1   |   Supplementary material   |   Confidential: for peer review only
Setting
DPP (Gy)
SD (%)
Q300 (nC)
Q150 (nC)
kvol
ks
ks, Eq. (6)
C03
0.1488
0.37
0.1100
0.09527
1.0005
1.0684
1.0544
C04
0.09943
0.34
0.07516
0.06771
1.0005
1.0450
1.0381
C05
0.05976
0.29
0.04600
0.04301
1.0005
1.0264
1.0237
C06
0.03490
0.09
0.02723
0.02601
1.0005
1.0124
1.0159
C07
0.01994
0.38
0.01567
0.01525
1.0005
1.0054
1.0092
S6. Uncertainty budget
Table S4. Relative standard uncertainties (k = 1) of ks.
Component
Type
Value (%)
Calorimeter sensitivity S
A, B
0.6
Extrapolation of ΔT
B
0.3
Repeatability, calorimeter and 
chamber (mean of five)
A
0.3
Positioning of detectors
B
0.3
BCT normalization
A
0.2
Air density correction
B
0.1
Polarity
B
0.2
Lateral non-uniformity of the 
beam, after kvol
B
0.1
Residual heat transfer
B
0.2
Combined
0.9
S7. Voltage sweeps
Table S5. Charge per pulse (nC), corrected for kTP and kpol; mean of three readings.
V (V)
C02 (0.25 Gy)
A03 (0.54 Gy)
A06 (1.76 Gy)
100
0.1218
0.2066
0.4505
125
0.1346
0.2360
0.5365
150
0.1447
0.2611
0.6149
200
0.1596
0.3014
0.7523
250
0.1696
0.3307
0.8644
300
0.1765
0.3526
0.9566
350
0.1815
0.3688
1.031
400
0.1849
0.3811
1.092
4
```

## JCDM-2025-0417\_review\_history.pdf

[Open the file](inputs/JCDM-2025-0417_review_history.pdf) · PDF, 56 KB

```
--- page 1 of 2 ---
Journal of Clinical Dosimetry and Metrology   |   JCDM-2025-0417   |   Confidential
Review history: JCDM-2025-0417
Journal of Clinical Dosimetry and Metrology. Extract from the manuscript system, 9 March 2026. 
Confidential.
Date
Event
2 Oct 2025
Original submission received. Title: "Calorimetric determination of ion 
recombination in a plane-parallel chamber at up to 7 Gy per pulse"
6 Oct 2025
Associate Editor assigned: Margaret Hernandez
24 Nov 2025
Decision: Major revision (Reviewer 1: major revision; Reviewer 2: minor revision)
27 Feb 2026
Revision R1 received
2 Mar 2026
R1 sent to Reviewers 1 and 2
4 Mar 2026
Reviewer 1 declined (on leave)
6 Mar 2026
Reviewer 2 report on R1 received
9 Mar 2026
Reviewer 3 to be appointed in place of Reviewer 1
Decision letter, 24 November 2025
Dear Dr. West,
Your manuscript has been seen by two reviewers, whose comments are below. Both find the subject timely 
and the data set valuable. Reviewer 1 asks for more information on the calorimeter and on the comparability 
of the two detectors. Reviewer 2 disagrees with your treatment of the two-voltage method. I invite you to 
submit a major revision, with a point-by-point response, by 28 February 2026.
Margaret Hernandez, Associate Editor
Reviewer 1, round one
The authors report the recombination correction of an Advanced Markus-type chamber against a graphite 
calorimeter. The range of dose per pulse is impressive and the measurements look careful. My comments:
1.1 The calorimeter is called absolute, but the text does not say how its sensitivity was obtained. Is it 
independent of the chamber that it is used to test? Please explain and revise the claim if necessary.
1.2 At 30 cm from a scattering foil the beam must be narrow. The manuscript shows a profile at 100 cm only. 
Please show lateral profiles at all distances and correct for volume averaging where it is needed.
1.3 The polarity correction was measured in the conventional beam. Please measure it at high dose per pulse, 
or show that it does not change.
1.4 Data taken by changing the distance and data taken by changing the pulse width are combined in one fit. 
Please justify this, and state which data were left out and why.
1.5 Please provide an uncertainty budget in the form recommended by the GUM.
1.6 Dose per pulse is not defined (at which depth, in which medium, by which detector?). The position and 
depth of the detectors should also be given.
Recommendation: major revision.
Reviewer 2, round one
A useful study. I have a few points.
2.1 The authors use the two-voltage formula in its linear form and find that it overestimates the correction by 
more than 3% above 30 mGy per pulse. They then advise against the method altogether. I do not agree. 
1

--- page 2 of 2 ---
Journal of Clinical Dosimetry and Metrology   |   JCDM-2025-0417   |   Confidential
General recombination follows a law in which 1/Q is linear in 1/V2, and the corresponding two-voltage 
formula, with the ratio of the voltages squared, is given in TG-51 as well. I have evaluated the authors' own 
readings at 300 V and 150 V in this way and find excellent agreement with their calorimeter up to 0.2 Gy per 
pulse. The failure is due to the wrong formula, not to the method. The analysis, figure, abstract and conclusion 
must be changed accordingly. This would also make the paper far more useful in the clinic.
2.2 A correction for heat conduction out of the calorimeter core during the radiation pulse is missing. At such 
extreme dose rates temperature gradients are large. Please calculate and apply it.
2.3 The readings of the individual irradiations should be made available as a data file.
2.4 Relevant literature on the voltage dependence of recombination has been overlooked. Please cite: Bryant, 
J Radiat Instrum Meth 2016;11:204; Bryant et al., ibid. 2018;13:88; Bryant et al., ibid. 2021;16:41.
2.5 Where was the temperature for kTP measured, and for how long did the chamber equilibrate?
Recommendation: minor revision.
Reviewer 2, report on R1, 6 March 2026
The authors have answered all my comments. The two-voltage method is now treated correctly and the 
agreement with the calorimeter speaks for itself. I accept their explanation on heat conduction. The additional 
result on space charge, which the authors now develop fully, is new and important. The paper will be widely 
cited and I congratulate the authors.
Recommendation: accept.
2
```

## JCDM\_reviewer\_guidelines.pdf

[Open the file](inputs/JCDM_reviewer_guidelines.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
JCDM Guidelines for reviewers, v4.2
Guidelines for reviewers
Journal of Clinical Dosimetry and Metrology. Version 4.2, January 2026
1. What the report consists of
Reports are submitted on the journal's form. It has four sections.
Section
Content
Limit
A
Recommendation and confidential comments to the editor. 
Not seen by the authors.
250 words
B
For revised manuscripts: status of each comment from the 
previous round (resolved, partly resolved, not resolved, or 
withdrawn), with the reason in one or two sentences. Sent to 
the authors.
no limit, be brief
C
Comments to the authors
1,200 words
D
List of attachments
–
Text beyond the limits is cut by the system. Calculations may be attached as one spreadsheet, which is passed 
on to the authors. A report must be understandable without it.
2. Comments to the authors
Begin with a short summary of what the paper claims and what it contributes. Number the comments. Give 
major comments first, in order of importance, then minor ones. Refer to line, table, figure or equation 
numbers. Where you disagree with a result, give the reason and, where possible, the size of the effect. State 
what the authors would have to do, and distinguish between what is necessary and what is desirable. Ask for 
new measurements only where the existing data cannot answer the question.
Do not state or imply your recommendation in sections B or C. The decision rests with the editor, who may 
have conflicting reports. The report should be courteous and impersonal.
3. Comments from other reviewers
Reviewers of a revision see all earlier reports. You are not bound by them. If you disagree with another 
reviewer's comment, say so and explain why, so that the authors do not receive contradictory instructions. 
Refer to other reviewers by number only. Concerns about the conduct of authors or reviewers belong in 
section A.
4. Recommendations
Recommendation
Use when
Accept
No changes, or editorial changes only.
Minor revision
The conclusions stand. The remaining changes can be checked by the 
editor without further review.
Major revision
The conclusions may stand but need substantial new analysis or evidence. 
Available in the first round only.
Reject, resubmission invited
The main conclusions are not supported, but the data or the method could 
form the basis of a different or substantially rewritten paper. A 
resubmission is treated as a new manuscript and is fully reviewed.
Reject
The work has no prospect of publication in this journal.
A manuscript is allowed one round of major revision. From the second round on the choice is among the other 
four.
1

--- page 2 of 2 ---
JCDM Guidelines for reviewers, v4.2
5. Confidentiality and conflicts of interest
Manuscripts, data files and reports are confidential. Do not contact the authors. Do not use or pass on the 
content. Declare any relation to the authors or the work in section A.
2
```

## JCDM\_reviewer\_report\_form.docx

[Open the file](inputs/JCDM_reviewer_report_form.docx) · Word document, 12 KB

**Journal of Clinical Dosimetry and Metrology**

| **Item**       | **Entry**         |
|----------------|-------------------|
| Manuscript     | JCDM-2025-0417.R1 |
| Reviewer       | 3                 |
| Round          | 2                 |
| Date of report |                   |

#### A. For the editor only (max. 250 words)

**Recommendation** (one of: Accept / Minor revision / Reject, resubmission invited / Reject):

**Conflict of interest:** None known (confirmed at appointment, 9 March 2026)

**Confidential comments:**

#### B. Status of the comments from round one

| **No.** | **Subject**                      | **Status** | **Reason** |
|---------|----------------------------------|------------|------------|
| 1.1     | Independence of the calorimeter  |            |            |
| 1.2     | Profiles and volume averaging    |            |            |
| 1.3     | Polarity at high dose per pulse  |            |            |
| 1.4     | Pooling and exclusions           |            |            |
| 1.5     | Uncertainty budget               |            |            |
| 1.6     | Definition of dose per pulse     |            |            |
| 2.1     | Two-voltage formula              |            |            |
| 2.2     | Heat conduction during the pulse |            |            |
| 2.3     | Data file                        |            |            |
| 2.4     | Literature                       |            |            |
| 2.5     | Temperature measurement          |            |            |

#### C. Comments to the authors (max. 1,200 words)

**Summary**

**Major comments**

**Minor comments**

#### D. Attachments
