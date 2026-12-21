# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JETM-2026-0318R1\_deposited\_data.xlsx

[Open the file](inputs/JETM-2026-0318R1_deposited_data.xlsx) · Excel workbook, 32 KB

**Sheet: README**

| JETM-2026-0318R1: deposited data |   |
|---|---|
| Version | v2, deposited 2 October 2026 with the revised manuscript |
| Sheet | Contents |
| Donors | Donor details. Column "analysed" shows which donors are in the manuscript. |
| Morphometry | Thickness (laser, centre of disc) and diameter (calipers) of the four tracked constructs per donor and group, days 0 to 28. Day 28 values are from immediately before indentation. |
| Indentation | Day 28. Force at 20, 40, 60 and 80 µm on each loading ramp. Three sites per construct. Sphere radius 3.0 mm, ramp 40 µm/s. |
| Biochem | Day 28. Same constructs as Indentation. Wet weight after blotting, dry weight after lyophilisation, then whole construct digested in papain. Digest concentrations are blank-corrected. |
| Medium\_sGAG | sGAG in spent culture medium at every medium change (all medium replaced). Blank-corrected. One dish per donor and group, six constructs per dish. |
| qPCR\_Ct | Day 28. Two further constructs per donor and group, pooled for RNA. 500 ng RNA per reverse transcription. Three wells per gene. |
| Group codes | FS = free swelling; DL = dynamically loaded |
| Construct codes | donor-group-number, e.g. HC-07-DL-3 |
| Modulus | Manuscript values use F\_80um\_mN, Hertz contact, Poisson's ratio 0.5. |
| HC-11 | Deposited for completeness. Not in the manuscript analysis (non-responder: modulus did not rise with loading at day 28). |
| Actuator log | See separate file bioreactor\_log.csv. Force is the whole-dish reading (six constructs). |
| Missing values | None. |

**Sheet: Donors**

| donor | age\_y | sex | site | viability\_at\_casting\_pct | passage | cast\_date | analysed |
|---|---|---|---|---|---|---|---|
| HC-07 | 34 | F | knee, lateral femoral condyle | 94 | 2 | 2025-09-05 | Y |
| HC-09 | 41 | M | knee, medial femoral condyle | 92 | 2 | 2025-09-26 | Y |
| HC-11 | 38 | M | knee, lateral femoral condyle | 93 | 2 | 2025-10-17 | N |
| HC-12 | 29 | F | knee, medial femoral condyle | 95 | 2 | 2025-11-07 | Y |
| HC-14 | 45 | M | knee, lateral femoral condyle | 91 | 2 | 2026-01-09 | Y |

**Sheet: Morphometry**

| construct\_id | donor | group | culture\_day | thickness\_mm | diameter\_mm |
|---|---|---|---|---|---|
| HC-07-FS-1 | HC-07 | FS | 0 | 1.99 | 6 |
| HC-07-FS-1 | HC-07 | FS | 3 | 1.98 | 5.99 |
| HC-07-FS-1 | HC-07 | FS | 7 | 1.96 | 5.97 |
| HC-07-FS-1 | HC-07 | FS | 10 | 1.95 | 5.95 |
| HC-07-FS-1 | HC-07 | FS | 14 | 1.92 | 5.93 |
| HC-07-FS-1 | HC-07 | FS | 21 | 1.86 | 5.87 |
| HC-07-FS-1 | HC-07 | FS | 28 | 1.83 | 5.83 |
| HC-07-FS-2 | HC-07 | FS | 0 | 2 | 5.98 |
| HC-07-FS-2 | HC-07 | FS | 3 | 1.99 | 5.97 |
| HC-07-FS-2 | HC-07 | FS | 7 | 1.98 | 5.94 |
| HC-07-FS-2 | HC-07 | FS | 10 | 1.95 | 5.91 |
| HC-07-FS-2 | HC-07 | FS | 14 | 1.92 | 5.87 |
| HC-07-FS-2 | HC-07 | FS | 21 | 1.89 | 5.81 |
| HC-07-FS-2 | HC-07 | FS | 28 | 1.85 | 5.76 |
| HC-07-FS-3 | HC-07 | FS | 0 | 2.01 | 6.01 |
| HC-07-FS-3 | HC-07 | FS | 3 | 1.99 | 6 |
| HC-07-FS-3 | HC-07 | FS | 7 | 1.97 | 5.98 |
| HC-07-FS-3 | HC-07 | FS | 10 | 1.97 | 5.96 |
| HC-07-FS-3 | HC-07 | FS | 14 | 1.95 | 5.94 |
| HC-07-FS-3 | HC-07 | FS | 21 | 1.9 | 5.89 |
| HC-07-FS-3 | HC-07 | FS | 28 | 1.88 | 5.85 |
| HC-07-FS-4 | HC-07 | FS | 0 | 2.01 | 6.01 |
| HC-07-FS-4 | HC-07 | FS | 3 | 2.01 | 6 |
| HC-07-FS-4 | HC-07 | FS | 7 | 1.99 | 5.98 |
| HC-07-FS-4 | HC-07 | FS | 10 | 1.97 | 5.96 |
| HC-07-FS-4 | HC-07 | FS | 14 | 1.96 | 5.94 |
| HC-07-FS-4 | HC-07 | FS | 21 | 1.91 | 5.89 |
| HC-07-FS-4 | HC-07 | FS | 28 | 1.88 | 5.84 |
| HC-07-DL-1 | HC-07 | DL | 0 | 2.02 | 6 |
| HC-07-DL-1 | HC-07 | DL | 3 | 1.95 | 5.97 |
| HC-07-DL-1 | HC-07 | DL | 7 | 1.77 | 5.9 |
| HC-07-DL-1 | HC-07 | DL | 10 | 1.6 | 5.84 |
| HC-07-DL-1 | HC-07 | DL | 14 | 1.35 | 5.76 |
| HC-07-DL-1 | HC-07 | DL | 21 | 1.03 | 5.64 |
| HC-07-DL-1 | HC-07 | DL | 28 | 0.84 | 5.57 |
| HC-07-DL-2 | HC-07 | DL | 0 | 1.99 | 6.01 |
| HC-07-DL-2 | HC-07 | DL | 3 | 1.91 | 5.99 |
| HC-07-DL-2 | HC-07 | DL | 7 | 1.73 | 5.93 |
| HC-07-DL-2 | HC-07 | DL | 10 | 1.56 | 5.87 |
| HC-07-DL-2 | HC-07 | DL | 14 | 1.32 | 5.79 |
| HC-07-DL-2 | HC-07 | DL | 21 | 0.99 | 5.68 |
| HC-07-DL-2 | HC-07 | DL | 28 | 0.78 | 5.61 |
| HC-07-DL-3 | HC-07 | DL | 0 | 2 | 5.98 |
| HC-07-DL-3 | HC-07 | DL | 3 | 1.92 | 5.95 |
| HC-07-DL-3 | HC-07 | DL | 7 | 1.72 | 5.88 |
| HC-07-DL-3 | HC-07 | DL | 10 | 1.55 | 5.81 |
| HC-07-DL-3 | HC-07 | DL | 14 | 1.31 | 5.72 |
| HC-07-DL-3 | HC-07 | DL | 21 | 1 | 5.6 |
| HC-07-DL-3 | HC-07 | DL | 28 | 0.78 | 5.53 |
| HC-07-DL-4 | HC-07 | DL | 0 | 1.99 | 6.01 |
| HC-07-DL-4 | HC-07 | DL | 3 | 1.92 | 5.99 |
| HC-07-DL-4 | HC-07 | DL | 7 | 1.74 | 5.93 |
| HC-07-DL-4 | HC-07 | DL | 10 | 1.58 | 5.87 |
| HC-07-DL-4 | HC-07 | DL | 14 | 1.34 | 5.79 |
| HC-07-DL-4 | HC-07 | DL | 21 | 1.02 | 5.68 |
| HC-07-DL-4 | HC-07 | DL | 28 | 0.79 | 5.61 |
| HC-09-FS-1 | HC-09 | FS | 0 | 1.98 | 6 |
| HC-09-FS-1 | HC-09 | FS | 3 | 1.97 | 6 |
| HC-09-FS-1 | HC-09 | FS | 7 | 1.96 | 5.97 |

… (221 more rows in the original file)

**Sheet: Indentation**

| construct\_id | donor | group | site | F\_20um\_mN | F\_40um\_mN | F\_60um\_mN | F\_80um\_mN |
|---|---|---|---|---|---|---|---|
| HC-07-FS-1 | HC-07 | FS | centre | 0.145 | 0.448 | 0.868 | 1.406 |
| HC-07-FS-1 | HC-07 | FS | +1 mm | 0.134 | 0.405 | 0.793 | 1.29 |
| HC-07-FS-1 | HC-07 | FS | -1 mm | 0.145 | 0.432 | 0.845 | 1.36 |
| HC-07-FS-2 | HC-07 | FS | centre | 0.139 | 0.424 | 0.828 | 1.342 |
| HC-07-FS-2 | HC-07 | FS | +1 mm | 0.143 | 0.414 | 0.802 | 1.294 |
| HC-07-FS-2 | HC-07 | FS | -1 mm | 0.152 | 0.45 | 0.875 | 1.418 |
| HC-07-FS-3 | HC-07 | FS | centre | 0.156 | 0.468 | 0.911 | 1.474 |
| HC-07-FS-3 | HC-07 | FS | +1 mm | 0.15 | 0.442 | 0.863 | 1.397 |
| HC-07-FS-3 | HC-07 | FS | -1 mm | 0.14 | 0.434 | 0.835 | 1.348 |
| HC-07-FS-4 | HC-07 | FS | centre | 0.123 | 0.378 | 0.741 | 1.195 |
| HC-07-FS-4 | HC-07 | FS | +1 mm | 0.118 | 0.355 | 0.696 | 1.128 |
| HC-07-FS-4 | HC-07 | FS | -1 mm | 0.126 | 0.391 | 0.757 | 1.226 |
| HC-07-DL-1 | HC-07 | DL | centre | 0.326 | 1.107 | 2.345 | 4.062 |
| HC-07-DL-1 | HC-07 | DL | +1 mm | 0.314 | 1.065 | 2.249 | 3.903 |
| HC-07-DL-1 | HC-07 | DL | -1 mm | 0.342 | 1.16 | 2.459 | 4.273 |
| HC-07-DL-2 | HC-07 | DL | centre | 0.371 | 1.265 | 2.716 | 4.751 |
| HC-07-DL-2 | HC-07 | DL | +1 mm | 0.39 | 1.341 | 2.874 | 5.034 |
| HC-07-DL-2 | HC-07 | DL | -1 mm | 0.359 | 1.229 | 2.632 | 4.613 |
| HC-07-DL-3 | HC-07 | DL | centre | 0.315 | 1.097 | 2.348 | 4.111 |
| HC-07-DL-3 | HC-07 | DL | +1 mm | 0.333 | 1.125 | 2.407 | 4.218 |
| HC-07-DL-3 | HC-07 | DL | -1 mm | 0.3 | 1.027 | 2.201 | 3.867 |
| HC-07-DL-4 | HC-07 | DL | centre | 0.338 | 1.152 | 2.461 | 4.303 |
| HC-07-DL-4 | HC-07 | DL | +1 mm | 0.31 | 1.069 | 2.283 | 3.986 |
| HC-07-DL-4 | HC-07 | DL | -1 mm | 0.314 | 1.06 | 2.271 | 3.968 |
| HC-09-FS-1 | HC-09 | FS | centre | 0.152 | 0.469 | 0.92 | 1.486 |
| HC-09-FS-1 | HC-09 | FS | +1 mm | 0.149 | 0.457 | 0.887 | 1.431 |
| HC-09-FS-1 | HC-09 | FS | -1 mm | 0.163 | 0.498 | 0.967 | 1.563 |
| HC-09-FS-2 | HC-09 | FS | centre | 0.168 | 0.511 | 1.001 | 1.615 |
| HC-09-FS-2 | HC-09 | FS | +1 mm | 0.169 | 0.514 | 0.993 | 1.616 |
| HC-09-FS-2 | HC-09 | FS | -1 mm | 0.156 | 0.473 | 0.924 | 1.493 |
| HC-09-FS-3 | HC-09 | FS | centre | 0.17 | 0.517 | 1.024 | 1.65 |
| HC-09-FS-3 | HC-09 | FS | +1 mm | 0.156 | 0.479 | 0.927 | 1.515 |
| HC-09-FS-3 | HC-09 | FS | -1 mm | 0.162 | 0.494 | 0.97 | 1.56 |
| HC-09-FS-4 | HC-09 | FS | centre | 0.141 | 0.426 | 0.83 | 1.345 |
| HC-09-FS-4 | HC-09 | FS | +1 mm | 0.148 | 0.44 | 0.864 | 1.399 |
| HC-09-FS-4 | HC-09 | FS | -1 mm | 0.141 | 0.402 | 0.791 | 1.278 |
| HC-09-DL-1 | HC-09 | DL | centre | 0.227 | 0.764 | 1.603 | 2.762 |
| HC-09-DL-1 | HC-09 | DL | +1 mm | 0.248 | 0.829 | 1.733 | 2.99 |
| HC-09-DL-1 | HC-09 | DL | -1 mm | 0.247 | 0.829 | 1.736 | 2.987 |
| HC-09-DL-2 | HC-09 | DL | centre | 0.266 | 0.889 | 1.869 | 3.214 |
| HC-09-DL-2 | HC-09 | DL | +1 mm | 0.295 | 0.969 | 2.033 | 3.5 |
| HC-09-DL-2 | HC-09 | DL | -1 mm | 0.285 | 0.95 | 1.99 | 3.428 |
| HC-09-DL-3 | HC-09 | DL | centre | 0.272 | 0.916 | 1.928 | 3.324 |
| HC-09-DL-3 | HC-09 | DL | +1 mm | 0.304 | 1 | 2.107 | 3.634 |
| HC-09-DL-3 | HC-09 | DL | -1 mm | 0.287 | 0.954 | 2.001 | 3.455 |
| HC-09-DL-4 | HC-09 | DL | centre | 0.291 | 0.976 | 2.068 | 3.601 |
| HC-09-DL-4 | HC-09 | DL | +1 mm | 0.264 | 0.89 | 1.896 | 3.305 |
| HC-09-DL-4 | HC-09 | DL | -1 mm | 0.276 | 0.951 | 2.018 | 3.51 |
| HC-11-FS-1 | HC-11 | FS | centre | 0.167 | 0.502 | 0.976 | 1.569 |
| HC-11-FS-1 | HC-11 | FS | +1 mm | 0.158 | 0.49 | 0.952 | 1.536 |
| HC-11-FS-1 | HC-11 | FS | -1 mm | 0.15 | 0.462 | 0.894 | 1.438 |
| HC-11-FS-2 | HC-11 | FS | centre | 0.163 | 0.504 | 0.977 | 1.571 |
| HC-11-FS-2 | HC-11 | FS | +1 mm | 0.153 | 0.462 | 0.903 | 1.454 |
| HC-11-FS-2 | HC-11 | FS | -1 mm | 0.147 | 0.462 | 0.903 | 1.455 |
| HC-11-FS-3 | HC-11 | FS | centre | 0.143 | 0.418 | 0.827 | 1.329 |
| HC-11-FS-3 | HC-11 | FS | +1 mm | 0.145 | 0.433 | 0.843 | 1.355 |
| HC-11-FS-3 | HC-11 | FS | -1 mm | 0.154 | 0.462 | 0.894 | 1.449 |
| HC-11-FS-4 | HC-11 | FS | centre | 0.131 | 0.403 | 0.785 | 1.267 |
| HC-11-FS-4 | HC-11 | FS | +1 mm | 0.142 | 0.434 | 0.846 | 1.372 |

… (61 more rows in the original file)

**Sheet: Biochem**

| construct\_id | donor | group | wet\_weight\_mg | dry\_weight\_mg | digest\_volume\_mL | GAG\_in\_digest\_ug\_per\_mL | DNA\_in\_digest\_ug\_per\_mL |
|---|---|---|---|---|---|---|---|
| HC-07-FS-1 | HC-07 | FS | 50.8 | 5.58 | 1 | 229.8 | 6.75 |
| HC-07-FS-2 | HC-07 | FS | 49.8 | 5.84 | 1 | 203.7 | 6.26 |
| HC-07-FS-3 | HC-07 | FS | 51.8 | 5.55 | 1 | 203.5 | 6.42 |
| HC-07-FS-4 | HC-07 | FS | 51.3 | 5.91 | 1 | 204.2 | 6.99 |
| HC-07-DL-1 | HC-07 | DL | 21.7 | 5.35 | 1 | 214.6 | 6.33 |
| HC-07-DL-2 | HC-07 | DL | 19.8 | 5.38 | 1 | 220 | 6.88 |
| HC-07-DL-3 | HC-07 | DL | 19.8 | 5.62 | 1 | 197 | 6.46 |
| HC-07-DL-4 | HC-07 | DL | 20.7 | 5.5 | 1 | 226.4 | 7.03 |
| HC-09-FS-1 | HC-09 | FS | 49.6 | 5.27 | 1 | 203.2 | 5.7 |
| HC-09-FS-2 | HC-09 | FS | 52.2 | 5.59 | 1 | 189.4 | 6.43 |
| HC-09-FS-3 | HC-09 | FS | 48.4 | 5.71 | 1 | 184.4 | 6.11 |
| HC-09-FS-4 | HC-09 | FS | 51.4 | 5.8 | 1 | 176 | 6.18 |
| HC-09-DL-1 | HC-09 | DL | 22.5 | 5.58 | 1 | 163.5 | 6.12 |
| HC-09-DL-2 | HC-09 | DL | 22.9 | 5.42 | 1 | 181.4 | 6.28 |
| HC-09-DL-3 | HC-09 | DL | 22.7 | 5.49 | 1 | 186.9 | 5.94 |
| HC-09-DL-4 | HC-09 | DL | 21.1 | 5.4 | 1 | 183.5 | 5.59 |
| HC-11-FS-1 | HC-11 | FS | 52.9 | 5.73 | 1 | 232.4 | 6.73 |
| HC-11-FS-2 | HC-11 | FS | 51.1 | 5.7 | 1 | 208.3 | 6.53 |
| HC-11-FS-3 | HC-11 | FS | 50.6 | 5.57 | 1 | 233 | 7.3 |
| HC-11-FS-4 | HC-11 | FS | 53.1 | 5.79 | 1 | 211.4 | 7.06 |
| HC-11-DL-1 | HC-11 | DL | 39.5 | 5.62 | 1 | 205.1 | 7.1 |
| HC-11-DL-2 | HC-11 | DL | 39.1 | 5.11 | 1 | 204.4 | 6.57 |
| HC-11-DL-3 | HC-11 | DL | 37.4 | 5.33 | 1 | 232.3 | 7.29 |
| HC-11-DL-4 | HC-11 | DL | 36 | 5.42 | 1 | 216.8 | 6.66 |
| HC-12-FS-1 | HC-12 | FS | 49.4 | 5.69 | 1 | 183.1 | 6.38 |
| HC-12-FS-2 | HC-12 | FS | 48.4 | 5.6 | 1 | 190.2 | 6.71 |
| HC-12-FS-3 | HC-12 | FS | 50.9 | 5.27 | 1 | 209.2 | 6.18 |
| HC-12-FS-4 | HC-12 | FS | 48.9 | 5.46 | 1 | 202.5 | 5.96 |
| HC-12-DL-1 | HC-12 | DL | 18.5 | 5.46 | 1 | 208.1 | 6.16 |
| HC-12-DL-2 | HC-12 | DL | 19.8 | 5.47 | 1 | 210 | 6.15 |
| HC-12-DL-3 | HC-12 | DL | 19.6 | 5.53 | 1 | 205.8 | 6.74 |
| HC-12-DL-4 | HC-12 | DL | 18.7 | 5.43 | 1 | 184.7 | 6.68 |
| HC-14-FS-1 | HC-14 | FS | 53.7 | 5.26 | 1 | 229.1 | 6.93 |
| HC-14-FS-2 | HC-14 | FS | 54.2 | 5.61 | 1 | 236.4 | 7.31 |
| HC-14-FS-3 | HC-14 | FS | 50.7 | 5.56 | 1 | 212 | 7.23 |
| HC-14-FS-4 | HC-14 | FS | 48.6 | 5.52 | 1 | 243.8 | 6.55 |
| HC-14-DL-1 | HC-14 | DL | 19.9 | 5.38 | 1 | 239 | 6.95 |
| HC-14-DL-2 | HC-14 | DL | 21.6 | 5.41 | 1 | 211.3 | 7.17 |
| HC-14-DL-3 | HC-14 | DL | 21.7 | 5.69 | 1 | 223.9 | 6.39 |
| HC-14-DL-4 | HC-14 | DL | 21.8 | 5.25 | 1 | 210.3 | 6.67 |

**Sheet: Medium\_sGAG**

| donor | group | collection\_day | volume\_recovered\_mL | sGAG\_ug\_per\_mL |
|---|---|---|---|---|
| HC-07 | FS | 3 | 17.3 | 1.93 |
| HC-07 | FS | 7 | 17.8 | 2.61 |
| HC-07 | FS | 10 | 17.1 | 2.31 |
| HC-07 | FS | 14 | 17.3 | 2.79 |
| HC-07 | FS | 17 | 17.8 | 2.57 |
| HC-07 | FS | 21 | 17.2 | 2.56 |
| HC-07 | FS | 24 | 17.7 | 2.41 |
| HC-07 | FS | 28 | 17.5 | 2.74 |
| HC-07 | DL | 3 | 17.8 | 2.67 |
| HC-07 | DL | 7 | 17.7 | 3.87 |
| HC-07 | DL | 10 | 17.6 | 4.75 |
| HC-07 | DL | 14 | 17.5 | 6.19 |
| HC-07 | DL | 17 | 17.4 | 6.99 |
| HC-07 | DL | 21 | 17.2 | 7.49 |
| HC-07 | DL | 24 | 17.3 | 7.12 |
| HC-07 | DL | 28 | 17.8 | 7.21 |
| HC-09 | FS | 3 | 17.3 | 2.38 |
| HC-09 | FS | 7 | 17.7 | 2.75 |
| HC-09 | FS | 10 | 17.9 | 2.43 |
| HC-09 | FS | 14 | 17.8 | 3.05 |
| HC-09 | FS | 17 | 17.3 | 2.84 |
| HC-09 | FS | 21 | 17.7 | 3.5 |
| HC-09 | FS | 24 | 17.7 | 2.61 |
| HC-09 | FS | 28 | 17.4 | 2.93 |
| HC-09 | DL | 3 | 17.4 | 2.47 |
| HC-09 | DL | 7 | 17.5 | 3.99 |
| HC-09 | DL | 10 | 17.6 | 4.25 |
| HC-09 | DL | 14 | 17.2 | 5.9 |
| HC-09 | DL | 17 | 17.2 | 6.65 |
| HC-09 | DL | 21 | 17.7 | 6.82 |
| HC-09 | DL | 24 | 17.3 | 6.14 |
| HC-09 | DL | 28 | 17.3 | 7.95 |
| HC-11 | FS | 3 | 17.3 | 2.17 |
| HC-11 | FS | 7 | 17.7 | 2.71 |
| HC-11 | FS | 10 | 17.5 | 2.2 |
| HC-11 | FS | 14 | 17.3 | 2.86 |
| HC-11 | FS | 17 | 17.5 | 2.38 |
| HC-11 | FS | 21 | 17.5 | 2.96 |
| HC-11 | FS | 24 | 17.5 | 2.35 |
| HC-11 | FS | 28 | 17.4 | 3.32 |
| HC-11 | DL | 3 | 17.4 | 2.17 |
| HC-11 | DL | 7 | 17.8 | 3.15 |
| HC-11 | DL | 10 | 17.8 | 3.54 |
| HC-11 | DL | 14 | 17.5 | 4.91 |
| HC-11 | DL | 17 | 17.3 | 5.13 |
| HC-11 | DL | 21 | 17.2 | 5.61 |
| HC-11 | DL | 24 | 17.5 | 5.43 |
| HC-11 | DL | 28 | 17.7 | 5.7 |
| HC-12 | FS | 3 | 17.5 | 1.88 |
| HC-12 | FS | 7 | 17.7 | 2.47 |
| HC-12 | FS | 10 | 17.2 | 2 |
| HC-12 | FS | 14 | 17.7 | 2.61 |
| HC-12 | FS | 17 | 17.1 | 2.2 |
| HC-12 | FS | 21 | 17.5 | 2.6 |
| HC-12 | FS | 24 | 17.8 | 2.25 |
| HC-12 | FS | 28 | 17.7 | 2.47 |
| HC-12 | DL | 3 | 17.4 | 2.55 |
| HC-12 | DL | 7 | 17.6 | 4.52 |
| HC-12 | DL | 10 | 17.6 | 4.59 |

… (21 more rows in the original file)

**Sheet: qPCR\_Ct**

| donor | group | gene | well | Ct |
|---|---|---|---|---|
| HC-07 | FS | COL2A1 | 1 | 22.49 |
| HC-07 | FS | COL2A1 | 2 | 22.61 |
| HC-07 | FS | COL2A1 | 3 | 22.51 |
| HC-07 | DL | COL2A1 | 1 | 22.41 |
| HC-07 | DL | COL2A1 | 2 | 22.49 |
| HC-07 | DL | COL2A1 | 3 | 22.53 |
| HC-07 | FS | ACAN | 1 | 23.17 |
| HC-07 | FS | ACAN | 2 | 23.14 |
| HC-07 | FS | ACAN | 3 | 23.26 |
| HC-07 | DL | ACAN | 1 | 23 |
| HC-07 | DL | ACAN | 2 | 23.12 |
| HC-07 | DL | ACAN | 3 | 23.08 |
| HC-07 | FS | SOX9 | 1 | 25.15 |
| HC-07 | FS | SOX9 | 2 | 25.27 |
| HC-07 | FS | SOX9 | 3 | 25.25 |
| HC-07 | DL | SOX9 | 1 | 25.2 |
| HC-07 | DL | SOX9 | 2 | 25.31 |
| HC-07 | DL | SOX9 | 3 | 25.3 |
| HC-07 | FS | COL1A1 | 1 | 21.51 |
| HC-07 | FS | COL1A1 | 2 | 21.6 |
| HC-07 | FS | COL1A1 | 3 | 21.62 |
| HC-07 | DL | COL1A1 | 1 | 20.36 |
| HC-07 | DL | COL1A1 | 2 | 20.44 |
| HC-07 | DL | COL1A1 | 3 | 20.48 |
| HC-07 | FS | ACTA2 | 1 | 26.57 |
| HC-07 | FS | ACTA2 | 2 | 26.65 |
| HC-07 | FS | ACTA2 | 3 | 26.69 |
| HC-07 | DL | ACTA2 | 1 | 25.09 |
| HC-07 | DL | ACTA2 | 2 | 25.02 |
| HC-07 | DL | ACTA2 | 3 | 25.14 |
| HC-07 | FS | GAPDH | 1 | 17.19 |
| HC-07 | FS | GAPDH | 2 | 17.15 |
| HC-07 | FS | GAPDH | 3 | 17.27 |
| HC-07 | DL | GAPDH | 1 | 18.44 |
| HC-07 | DL | GAPDH | 2 | 18.44 |
| HC-07 | DL | GAPDH | 3 | 18.33 |
| HC-07 | FS | RPL13A | 1 | 19.72 |
| HC-07 | FS | RPL13A | 2 | 19.8 |
| HC-07 | FS | RPL13A | 3 | 19.68 |
| HC-07 | DL | RPL13A | 1 | 19.76 |
| HC-07 | DL | RPL13A | 2 | 19.72 |
| HC-07 | DL | RPL13A | 3 | 19.64 |
| HC-07 | FS | RNA18S | 1 | 9.53 |
| HC-07 | FS | RNA18S | 2 | 9.6 |
| HC-07 | FS | RNA18S | 3 | 9.48 |
| HC-07 | DL | RNA18S | 1 | 9.5 |
| HC-07 | DL | RNA18S | 2 | 9.58 |
| HC-07 | DL | RNA18S | 3 | 9.61 |
| HC-09 | FS | COL2A1 | 1 | 22.28 |
| HC-09 | FS | COL2A1 | 2 | 22.32 |
| HC-09 | FS | COL2A1 | 3 | 22.2 |
| HC-09 | DL | COL2A1 | 1 | 22.33 |
| HC-09 | DL | COL2A1 | 2 | 22.41 |
| HC-09 | DL | COL2A1 | 3 | 22.29 |
| HC-09 | FS | ACAN | 1 | 23.46 |
| HC-09 | FS | ACAN | 2 | 23.4 |
| HC-09 | FS | ACAN | 3 | 23.52 |
| HC-09 | DL | ACAN | 1 | 23.49 |
| HC-09 | DL | ACAN | 2 | 23.37 |

… (181 more rows in the original file)

## JETM-2026-0318R1\_manuscript.pdf

[Open the file](inputs/JETM-2026-0318R1_manuscript.pdf) · PDF, 275 KB

```
--- page 1 of 10 ---
Manuscript JETM-2026-0318R1 (revision 1, received 2 October 2026)
Article type: Original Research
Authors and affiliations withheld for review
Twenty-eight days of dynamic compression nearly triples the stiffness and 
doubles the matrix content of chondrocyte-laden gelatin methacryloyl 
constructs
Abstract
Engineered cartilage is usually too soft and too poor in matrix at the time of implantation. We asked 
whether four weeks of dynamic compression could correct both deficits in gelatin methacryloyl (GelMA) 
constructs seeded with human articular chondrocytes. Constructs (6 mm diameter, 2 mm thick, 15 million 
cells/mL) were cultured either free-swelling (FS) or under unconfined dynamic compression (DL; 10% 
strain, 1 Hz, 1 h/day, 5 days/week) for 28 days. Dynamic loading raised the elastic modulus 2.7-fold, from 
19.4 ± 2.0 to 53.0 ± 6.8 kPa (n = 48 per group, p < 0.0001), and raised sulphated glycosaminoglycan 
(sGAG) content 2.4-fold, from 4.1 ± 0.4 to 9.9 ± 1.3 µg/mg wet weight (n = 16 per group, p < 0.0001). 
DNA content did not change. Expression of COL2A1, ACAN and SOX9 rose more than twofold. Modulus 
correlated strongly with sGAG content (R2 = 0.91), identifying loading-induced proteoglycan deposition 
as the source of mechanical gain. Sustained dynamic compression is therefore a simple and effective route 
to stiff, matrix-rich, load-bearing cartilage constructs.
Keywords: cartilage tissue engineering; dynamic compression; gelatin methacryloyl; bioreactor; 
indentation; glycosaminoglycan
1. Introduction
Articular cartilage has little capacity for repair, and focal defects that reach the subchondral bone tend to 
progress [1]. Cell-based repair has been in clinical use for decades, but the tissue that forms is often 
fibrous and mechanically inferior to the cartilage it replaces. Tissue engineering offers the prospect of 
implanting a construct that already carries some of the function of the native tissue. Two properties are 
usually taken as the measure of progress towards that goal: the stiffness of the construct in compression, 
JETM-2026-0318R1   Double-anonymous review copy    Page 1
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26

--- page 2 of 10 ---
and the amount of sulphated glycosaminoglycan (sGAG) it contains, because the fixed charge carried by 
sGAG is what allows cartilage to bear load through fluid pressurisation [2,3].
Chondrocytes are mechanosensitive. In explants, static compression depresses matrix synthesis while 
dynamic compression at walking frequencies stimulates it [3]. The same pattern holds in three-
dimensional culture. Buschmann and colleagues showed that dynamic compression raised proteoglycan 
and protein synthesis in chondrocyte-seeded agarose once a pericellular matrix had formed [4], and Mauck 
and colleagues found that dynamic loading over several weeks increased both the modulus and the matrix 
content of agarose constructs compared with free-swelling controls [5]. These studies established dynamic 
compression as one of the most reliable physical stimuli available to the field.
Most of this work used agarose, which is inert, does not present adhesion sites and cannot be remodelled 
by cells. Gelatin methacryloyl (GelMA) is attractive as a clinical material because it is photocrosslinkable, 
is derived from collagen, retains cell-binding and protease-sensitive sequences, and can be printed or cast 
to shape [6–8]. Chondrocytes in GelMA deposit cartilage-like matrix in free-swelling culture [6]. Whether 
long-term dynamic compression gives the same benefit in GelMA as in agarose is not settled, and reports 
that combine mechanical, biochemical and transcriptional measurements on human cells are few. Human 
adult chondrocytes are also the cells most likely to be used in the clinic, yet they are less productive than 
the juvenile bovine cells used in much of the earlier work.
Here we applied dynamic compression to human chondrocyte-laden GelMA for four weeks and measured 
construct stiffness by spherical indentation, sGAG and DNA content, and chondrogenic gene expression. 
We hypothesised that loading would increase matrix deposition and that this deposition would in turn raise 
construct stiffness.
2. Materials and methods
2.1 Study design
Constructs from each donor were assigned at random to free-swelling culture (FS) or dynamic loading 
(DL). Six constructs were cast per donor and group. Four were followed for thickness and diameter 
throughout culture and were used on day 28 for indentation and then biochemistry. Two were pooled for 
RNA on day 28. The design is summarised in Fig. 1A.
JETM-2026-0318R1   Double-anonymous review copy    Page 2
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
52
53

--- page 3 of 10 ---
2.2 Cells
Human articular chondrocytes were isolated from macroscopically normal cartilage of five adult tissue 
donors with ethics approval (reference withheld for review). Cells were expanded to passage 2 in high-
glucose DMEM with 10% fetal bovine serum and 5 ng/mL FGF-2. Donor details are given in Table S1. 
Four donors were carried into the analysis.
2.3 Construct fabrication
GelMA (degree of functionalisation 72%) was dissolved at 10% w/v in phosphate-buffered saline (PBS) 
with 0.05% w/v lithium phenyl-2,4,6-trimethylbenzoylphosphinate. Cells were suspended at 15 
million/mL and the suspension was cast in silicone moulds (6 mm diameter, 2.0 mm deep) and exposed to 
405 nm light at 10 mW/cm2 for 60 s. Constructs were cultured for three days before loading began. Day 0 
is the first day of loading. Culture medium was serum-free high-glucose DMEM with ITS+ premix, 50 
µg/mL ascorbate-2-phosphate, 40 µg/mL proline, 100 nM dexamethasone and 10 ng/mL TGF-β3, and was 
fully replaced twice a week.
2.4 Dynamic loading
DL constructs underwent unconfined dynamic compression in a custom displacement-controlled 
bioreactor housed in the incubator (Fig. 1B; Supplementary Section S1). The waveform was sinusoidal, 0 
to 10% compressive strain, 1 Hz, for 1 h per day on 5 days per week for four weeks, giving 20 sessions 
and 72,000 cycles per construct. All sessions ran to completion. FS constructs were kept in identical 
dishes in the same incubator without a platen.
2.5 Construct dimensions
Thickness was measured at the centre of each disc with a laser displacement sensor and diameter with 
digital calipers on days 0, 3, 7, 10, 14, 21 and 28, before that day's loading.
2.6 Mechanical testing
On day 28 each construct was bonded to the base of a glass-bottomed dish with a thin film of 
cyanoacrylate, covered with PBS at 37 °C and indented with a stainless steel sphere of radius R = 3.0 mm 
mounted on a 250 mN load cell (resolution 1 µN). Three sites were tested on each construct, at the centre 
JETM-2026-0318R1   Double-anonymous review copy    Page 3
54
55
56
57
58
59
60
61
62
63
64
65
66
67
68
69
70
71
72
73
74
75
76
77
78
79

--- page 4 of 10 ---
and 1 mm to either side. The sphere was advanced at 40 µm/s to a depth δ of 80 µm. The elastic modulus 
E was calculated from the force F at 80 µm with the Hertz solution for a rigid sphere on an elastic half-
space [9]:
F = (4/3) · [E / (1 − ν2)] · R1/2 · δ3/2          (1)
Poisson's ratio ν was taken as 0.5, because the 2 s ramp is too short for fluid to leave the contact region 
and the gel deforms at constant volume. The indentation depth was about one-tenth of construct thickness 
in the thinnest constructs and less in all others, so that no correction for the underlying glass was needed.
2.7 Biochemistry
After indentation, constructs were blotted and weighed, lyophilised, weighed again and digested whole in 
1.0 mL papain solution at 60 °C for 18 h. sGAG was measured with the dimethylmethylene blue assay 
against a chondroitin-6-sulphate standard [10]. DNA was measured with Hoechst 33258 against calf 
thymus DNA [11]. sGAG content is expressed per mg wet weight. sGAG in spent medium was measured 
with the same assay at each medium change; those values are in the data deposit.
2.8 Gene expression
RNA was extracted from the two pooled constructs per donor and group, and 500 ng was reverse 
transcribed. Quantitative PCR was run in triplicate wells with the assays listed in Table S2. Expression 
was normalised to GAPDH and calculated by the 2−ΔΔCt method relative to the FS group of the same donor 
[12].
2.9 Statistics
Data are mean ± standard deviation. FS and DL groups were compared with unpaired two-tailed t-tests, 
and fold changes in gene expression were tested against no change on the log scale. The number of 
observations in each group was 48 for modulus (four donors, four constructs, three sites), 16 for 
biochemistry (four donors, four constructs) and 12 for gene expression (four donors, three wells). The 
association between modulus and sGAG was tested by linear regression on construct means (n = 32). 
Significance was set at p < 0.05. Analyses were run in R 4.4.
JETM-2026-0318R1   Double-anonymous review copy    Page 4
80
81
82
83
84
85
86
87
88
89
90
91
92
93
94
95
96
97
98
99
100
101
102
103
104

--- page 5 of 10 ---
Figure 1. Study design. (A) Culture timeline. Day 0 is the first day of loading. (B) Loading bioreactor, 
side view (schematic, not to scale).
3. Results
3.1 Dynamic loading nearly triples construct stiffness
Constructs in both groups stayed intact for the whole culture period. DL constructs were visibly more 
compact than FS constructs by the end of culture (final dimensions in Table S3). On day 28 the elastic 
modulus was 19.4 ± 2.0 kPa in FS constructs and 53.0 ± 6.8 kPa in DL constructs, a 2.7-fold increase (p < 
0.0001; Fig. 2, Table 1). The increase was seen in every one of the four donors. Force rose smoothly with 
depth in all tests (Fig. S1).
Figure 2. Elastic modulus on day 28. Bars are mean ± SD; points are individual indentations (n = 48 per 
group). **** p < 0.0001.
JETM-2026-0318R1   Double-anonymous review copy    Page 5
105
106
107
108
109
110
111
112
113
114
115
116
117

--- page 6 of 10 ---
3.2 Dynamic loading more than doubles sGAG content
sGAG content was 4.1 ± 0.4 µg/mg wet weight in FS constructs and 9.9 ± 1.3 µg/mg in DL constructs, a 
2.4-fold increase (p < 0.0001; Fig. 3A). DNA content was the same in the two groups (6.5 ± 0.5 and 6.5 ± 
0.4 µg per construct, p = 0.83; Fig. 3B), so the gain in sGAG cannot be explained by a difference in cell 
number. We conclude that loading stimulated each cell to deposit more proteoglycan.
Figure 3. Biochemical composition on day 28. (A) sGAG per wet weight. (B) DNA per construct. Bars 
are mean ± SD; points are constructs (n = 16 per group). **** p < 0.0001; n.s., not significant.
Table 1. Construct properties on day 28 (mean ± SD).
Property
FS
DL
DL/FS
n per group
p
Elastic modulus 
(kPa)
19.4 ± 2.0
53.0 ± 6.8
2.7
48
< 0.0001
sGAG (µg/mg wet 
weight)
4.1 ± 0.4
9.9 ± 1.3
2.4
16
< 0.0001
DNA 
(µg/construct)
6.5 ± 0.5
6.5 ± 0.4
1.0
16
0.83
3.3 Dynamic loading upregulates chondrogenic genes
Expression of all three chondrogenic markers rose with loading: COL2A1 2.2 ± 0.2-fold, ACAN 2.3 ± 0.2-
fold and SOX9 2.2 ± 0.1-fold relative to FS (all p < 0.0001; Fig. 4). The coordinated rise in the master 
regulator SOX9 and in its two main matrix targets indicates that dynamic compression reinforced the 
chondrogenic phenotype at the level of transcription.
JETM-2026-0318R1   Double-anonymous review copy    Page 6
118
119
120
121
122
123
124
125
126
127
128
129
130
131
132

--- page 7 of 10 ---
Figure 4. Gene expression on day 28 in DL constructs relative to FS constructs of the same donor, 
normalised to GAPDH. Bars are mean ± SD; points are wells (n = 12). Dashed line, no change. All p < 
0.0001.
3.4 Matrix deposition explains the gain in stiffness
Across all 32 constructs, elastic modulus rose in proportion to sGAG content (R2 = 0.91, p < 0.0001; Fig. 
5). More than 90% of the variance in stiffness is therefore explained by proteoglycan deposition.
Figure 5. Elastic modulus (construct mean of three sites) against sGAG content for all constructs (n = 32). 
Line, least-squares fit.
4. Discussion
We show that 28 days of dynamic compression nearly triples the stiffness and more than doubles the 
sGAG content of human chondrocyte-laden GelMA. The response was seen in mechanical, biochemical 
and transcriptional measurements, which point to a single mechanism: cyclic deformation activates the 
JETM-2026-0318R1   Double-anonymous review copy    Page 7
133
134
135
136
137
138
139
140
141
142
143
144
145
146

--- page 8 of 10 ---
chondrogenic programme, the cells deposit more proteoglycan, and the proteoglycan stiffens the construct. 
The correlation in Fig. 5 supports this sequence.
Our results agree in direction with the classic agarose studies. Dynamic compression raised biosynthesis in 
chondrocyte-seeded agarose [4], and constructs loaded for weeks were stiffer and richer in matrix than 
free-swelling controls [5]. The present work extends that conclusion to a cell-adhesive, degradable and 
clinically relevant hydrogel and to adult human cells. The protocol, one hour a day at a frequency close to 
that of walking, is simple enough to be added to existing manufacturing workflows.
The rise in SOX9, COL2A1 and ACAN on day 28 shows that the cells were still responding to the stimulus 
at the end of the culture period and had not adapted to it. This is encouraging for longer cultures, in which 
further gains may be expected. Passage 2 chondrocytes lose part of their phenotype in monolayer and 
recover it in three-dimensional culture [13]. Loading appears to assist that recovery.
DL constructs were more compact than FS constructs at harvest. We interpret this as consolidation of 
newly deposited matrix under load, which is a desirable feature of maturing cartilage. Loading did not 
change DNA content, which argues against cell loss or proliferation as a cause of any of the differences 
reported.
At 53 kPa the loaded constructs have begun to approach the stiffness of native articular cartilage [2]. 
Together with their high sGAG content this makes them candidates for implantation into load-bearing 
defects without a protected period of rehabilitation, and we propose that dynamic pre-conditioning should 
be adopted as a routine release step for GelMA cartilage grafts.
The study has limitations. We tested a single strain amplitude and frequency. Collagen protein content was 
not measured. Constructs were not implanted, and the durability of the effect once loading stops is not 
known. Future work will address the dose-response to strain amplitude and will test the constructs in a 
large-animal defect model.
5. Conclusion
Twenty-eight days of dynamic compression gives human chondrocyte-laden GelMA constructs that are 
nearly three times as stiff and contain more than twice as much sGAG as free-swelling controls. Increased 
JETM-2026-0318R1   Double-anonymous review copy    Page 8
147
148
149
150
151
152
153
154
155
156
157
158
159
160
161
162
163
164
165
166
167
168
169
170
171
172

--- page 9 of 10 ---
proteoglycan deposition accounts for the gain in stiffness. Dynamic compression is an effective and 
practical means of producing load-bearing engineered cartilage.
Data availability
Construct-level data and the bioreactor actuator log are deposited and have been made available to 
reviewers.
Competing interests
None declared.
References
1. Hunziker EB. Articular cartilage repair: basic science and clinical progress. A review of the current 
status and prospects. Osteoarthritis Cartilage 2002;10:432–463.
2. Mow VC, Kuei SC, Lai WM, Armstrong CG. Biphasic creep and stress relaxation of articular cartilage 
in compression: theory and experiments. J Biomech Eng 1980;102:73–84.
3. Grodzinsky AJ, Levenston ME, Jin M, Frank EH. Cartilage tissue remodeling in response to 
mechanical forces. Annu Rev Biomed Eng 2000;2:691–713.
4. Buschmann MD, Gluzband YA, Grodzinsky AJ, Hunziker EB. Mechanical compression modulates 
matrix biosynthesis in chondrocyte/agarose culture. J Cell Sci 1995;108:1497–1508.
5. Mauck RL, Soltz MA, Wang CCB, et al. Functional tissue engineering of articular cartilage through 
dynamic loading of chondrocyte-seeded agarose gels. J Biomech Eng 2000;122:252–260.
6. Schuurman W, Levett PA, Pot MW, et al. Gelatin-methacrylamide hydrogels as potential biomaterials 
for fabrication of tissue-engineered cartilage constructs. Macromol Biosci 2013;13:551–561.
7. Nichol JW, Koshy ST, Bae H, et al. Cell-laden microengineered gelatin methacrylate hydrogels. 
Biomaterials 2010;31:5536–5544.
8. Loessner D, Meinert C, Kaemmerer E, et al. Functionalization, preparation and use of cell-laden gelatin 
methacryloyl-based hydrogels as modular tissue culture platforms. Nat Protoc 2016;11:727–746.
9. Johnson KL. Contact Mechanics. Cambridge: Cambridge University Press; 1985.
10. Farndale RW, Buttle DJ, Barrett AJ. Improved quantitation and discrimination of sulphated 
glycosaminoglycans by use of dimethylmethylene blue. Biochim Biophys Acta 1986;883:173–177.
11. Kim YJ, Sah RLY, Doong JYH, Grodzinsky AJ. Fluorometric assay of DNA in cartilage explants 
using Hoechst 33258. Anal Biochem 1988;174:168–176.
12. Livak KJ, Schmittgen TD. Analysis of relative gene expression data using real-time quantitative PCR 
and the 2−ΔΔCT method. Methods 2001;25:402–408.
JETM-2026-0318R1   Double-anonymous review copy    Page 9
173
174
175
176
177
178
179
180
181
182
183
184
185
186
187
188
189
190
191
192
193
194
195
196
197
198
199
200
201
202
203

--- page 10 of 10 ---
13. Benya PD, Shaffer JD. Dedifferentiated chondrocytes reexpress the differentiated collagen phenotype 
when cultured in agarose gels. Cell 1982;30:215–224.
JETM-2026-0318R1   Double-anonymous review copy    Page 10
204
205
```

## JETM-2026-0318R1\_response\_to\_reviewers.docx

[Open the file](inputs/JETM-2026-0318R1_response_to_reviewers.docx) · Word document, 38 KB

#### Response to reviewers

Manuscript JETM-2026-0318. Decision after first review: major revision (21 August 2026). Response dated 2 October 2026.  
  
We thank both reviewers for their careful reading. Comments are in italics and our replies follow. Changes are in the revised manuscript.

##### Reviewer 1

**1.1**

*The modulus data are put through a thickness correction (old Eq. 2) that differs between the two groups and will be unfamiliar to most of our readers. It is also not needed. By the well-known 10% rule, an indentation shallower than about one-tenth of the sample thickness does not feel the substrate, and the authors are within that limit. Please remove the correction and report plain Hertz moduli, which can be compared with the literature.*

**Reply.** We agree. Old Eq. 2 has been removed and all moduli are now from the standard Hertz solution. Section 2.6 states that the depth is about one-tenth of thickness or less. Fig. 2, Fig. 5, Table 1, the title and the abstract have been updated with the new values. The conclusion is unchanged and the effect is clearer.

**1.2**

*The discussion undersells the clinical relevance. What does the gain in stiffness mean for a patient?*

**Reply.** We have added a paragraph to the Discussion on implantation into load-bearing defects and on the use of dynamic pre-conditioning as a release step.

**1.3**

*Figures 2 and 3 should show individual data points.*

**Reply.** Done. All bar charts now show every observation.

##### Reviewer 2

**2.1**

*It is not clear what n refers to. Indentations, constructs and donors seem to be mixed. The statistics should respect this.*

**Reply.** We apologise for the lack of clarity. Section 2.9 has been rewritten and now states n for every measurement and how it is made up. The value of n is also given in each figure legend and in Table 1.

**2.2**

*Can the authors confirm that the intended loading was delivered for the whole four weeks?*

**Reply.** Yes. All 20 sessions on every plate ran to completion with no actuator faults. The actuator log is now deposited.

**2.3**

*An increase in sGAG could simply reflect more cells.*

**Reply.** We have added DNA content (Fig. 3B). It is the same in the two groups, so the increase in sGAG is not due to cell number.

**2.4**

*Please deposit the raw data.*

**Reply.** Construct-level data for all donors, including medium sGAG and Ct values for all assays, are now deposited.

**2.5**

*The choice of Poisson's ratio should be justified.*

**Reply.** A sentence has been added to Section 2.6. The ramp lasts 2 s, which is too short for fluid flow over the contact region, so the gel behaves as incompressible.

## JETM-2026-0318R1\_review\_status.eml

[Open the file](inputs/JETM-2026-0318R1_review_status.eml) · email, 2 KB

```
From: Wanda Shaw <wanda.shaw@trinitybasinhsc.edu>
To: Peggy Valdez <peggy.valdez@trinitybasinhsc.edu>
Cc: Paul Mills <paul.mills@trinitybasinhsc.edu>
Date: Mon, 09 Nov 2026 16:42:10 -0600
Subject: JETM-2026-0318R1: review status

Peggy,

Where this one stands.

JETM-2026-0318   submitted 15 June 2026, major revision 21 August 2026
JETM-2026-0318R1 received 2 October 2026, out to the original reviewers 6 October 2026

Reviewer 1: report received 19 October. Recommendation: Accept. Full text:

  "The authors have answered all of my comments. The modulus analysis is much
  cleaner without the correction and the result is now easy to compare with
  other work. The added clinical paragraph is helpful. The combination of
  mechanics, biochemistry and gene expression is convincing and all three
  point the same way. I have no further comments and recommend acceptance."

Reviewer 2: accepted the invitation 8 October, report was due 20 October.
Three reminders, no reply. I closed the assignment today. In the first round
Reviewer 2 recommended major revision.

A replacement would be entered as Reviewer 3. Our one-major-revision rule is
in section 4 of the reviewer guidelines if you need it.

Page budget for January closes Monday 16 November.

Wanda

Wanda Shaw
Editorial Coordinator, Journal of Engineered Tissue Mechanics
Department of Biomedical Engineering
Trinity Basin University Health Science Center, Dallas, TX
```

## JETM-2026-0318R1\_supplement.pdf

[Open the file](inputs/JETM-2026-0318R1_supplement.pdf) · PDF, 105 KB

```
--- page 1 of 2 ---
Supplementary material
JETM-2026-0318R1. Twenty-eight days of dynamic compression nearly triples the stiffness and doubles 
the matrix content of chondrocyte-laden gelatin methacryloyl constructs
S1. Loading bioreactor
S1.1 Layout. One dish was used per donor and group. Each dish held six constructs in 18 mL of medium. 
In DL dishes the six constructs stood free on the dish floor under a single flat, porous polysulphone platen 
driven by a linear voice-coil actuator with an optical encoder (resolution 1 µm). FS dishes had no platen. 
The bioreactor has three independent stations, so cultures from successive donors could overlap. Plates 
DL-01 to DL-05 correspond to the five donors in order of culture.
S1.2 Platen travel. The actuator was run in displacement control. The platen moved between an upper 
position of 2.00 mm and a lower position of 1.80 mm above the dish floor, which is 10% of the as-cast 
thickness. The lower stop was set with machined spacers on day 0. The spacers stayed in place until day 
28 so that every plate received identical platen motion in every session. Between sessions the platen was 
parked 5 mm above the dish floor.
S1.3 Force record. A load cell beneath each DL dish recorded the total force on the six constructs. Peak 
and trough force were logged for each 15 min block of 900 cycles. A dish with medium and no constructs 
gives a peak reading of 1 to 5 mN from fluid drag. Trough readings lie within ±3 mN of zero. The log for 
all five plates is deposited as bioreactor_log.csv.
S1.4 Schedule. Loading days were culture days 0–4, 7–11, 14–18 and 21–25. Constructs were harvested 
on day 28, three days after the last session.
S2. Donors
Table S1. Donors. All were passage 2 at casting.
Donor
Age (y)
Sex
Site
Viability at casting 
(%)
HC-07
34
F
lateral femoral 
condyle
94
HC-09
41
M
medial femoral 
condyle
92
HC-11
38
M
lateral femoral 
condyle
93
HC-12
29
F
medial femoral 
condyle
95
HC-14
45
M
lateral femoral 
condyle
91
HC-11 was cultured but is not included in the analysis in the main text. Its data are in the deposit.
S3. Gene expression assays
Table S2. TaqMan assays. All were run on the same plates from the same cDNA.
Gene
Assay ID
Role
COL2A1
Hs00264051_m1
target
ACAN
Hs00153936_m1
target
JETM-2026-0318R1   Supplementary material    Page 1

--- page 2 of 2 ---
SOX9
Hs00165814_m1
target
COL1A1
Hs00164004_m1
target (data in deposit)
ACTA2
Hs00426835_g1
target (data in deposit)
GAPDH
Hs02758991_g1
reference
RPL13A
Hs04194366_g1
candidate reference (data in deposit)
RNA18S
Hs99999901_s1
candidate reference (data in deposit)
S4. Construct dimensions
Table S3. Dimensions on day 28, four analysed donors (mean ± SD, n = 16 constructs per group). As-cast 
dimensions were 2.00 mm × 6.0 mm.
Group
Thickness (mm)
Diameter (mm)
FS
1.85 ± 0.03
5.81 ± 0.04
DL
0.82 ± 0.05
5.60 ± 0.06
S5. Indentation
Figure S1. Force against depth on day 28 (mean ± SD, n = 48 per group). Lines are the Hertz solution 
(Eq. 1) with the modulus obtained at 80 µm.
JETM-2026-0318R1   Supplementary material    Page 2
```

## JETM\_guidelines\_for\_reviewers.pdf

[Open the file](inputs/JETM_guidelines_for_reviewers.pdf) · PDF, 45 KB

```
Journal of Engineered Tissue Mechanics
Guidelines for reviewers (January 2026)
1. What we ask for
Reviewers advise and the Associate Editor decides. We want to know whether the conclusions follow from 
the evidence, whether the methods are sound, and what would have to change for the paper to be 
publishable. Novelty matters less to this journal than reliability.
2. The report
Use the report form. Comments to the authors open with a short summary of what the paper claims and 
your overall view, then numbered major comments, then numbered minor comments. For each major 
comment give the location in the manuscript, the evidence, and what the authors need to do. Put the most 
important first. Keep this part to 1,500 words, not counting any table. Confidential comments to the editor 
are not sent to the authors. Use them for your recommendation and the reasons for it, for anything about the 
earlier round the editor should know, and for any limits to your own expertise.
3. Recommendation
Do not state your recommendation in the comments to the authors. The categories are:
Category
When to use it
Accept
No further changes of substance.
Minor revision
Conclusions stand. Changes can be checked by the 
editor.
Major revision
Conclusions may stand but need further analysis or 
rewriting. The paper returns to reviewers.
Reject, resubmission invited
The study has value but the central conclusions are not 
supported and need new experiments or a different 
paper. Treated as a new submission.
Reject
The work is unsound beyond repair, or outside scope.
4. Second and later rounds
Papers normally have one major revision. A second is offered only if every outstanding major point can be 
settled with data the authors already hold. If the central claim depends on experiments not yet done, the 
category is "Reject, resubmission invited". Reviewers who join at the revision stage may raise new points, 
but should make clear which are new and which were raised before.
5. Data
Original research papers deposit construct-, specimen- or subject-level data before the revised version is 
reviewed. Reviewers may re-analyse it for the purpose of the review. Attach your calculations if you rely on 
them. Deposited data may not be used for any other purpose before publication.
6. Confidentiality and conduct
The journal runs double-anonymous review. Do not try to identify the authors and do not identify yourself in 
the comments to them. Criticise the work, not the people. If another reviewer's view differs from yours, 
address the scientific point in the comments to the authors and leave any remark about the review itself for 
the editor.
7. Turnaround
Two weeks for new submissions. One week for revisions unless agreed otherwise with the Associate Editor.
JETM Guidelines for Reviewers, January 2026    Page 1
```

## JETM\_reviewer\_report\_form.docx

[Open the file](inputs/JETM_reviewer_report_form.docx) · Word document, 37 KB

#### Journal of Engineered Tissue Mechanics: reviewer report

| **Manuscript number** |     |
|-----------------------|-----|
| Title                 |     |
| Round                 |     |
| Reviewer number       |     |
| Date                  |     |

##### Part A. Comments to the authors

Sent to the authors as written.

###### Summary and overall view

###### Major comments

###### Minor comments

##### Part B. Confidential to the editor

Not sent to the authors.

###### Recommendation (mark one)

☐ Accept

☐ Minor revision

☐ Major revision

☐ Reject, resubmission invited

☐ Reject

###### Ratings (1 poor to 5 excellent)

| **Criterion**                 | **Rating** | **Note** |
|-------------------------------|------------|----------|
| Soundness of methods          |            |          |
| Support for conclusions       |            |          |
| Statistics and data reporting |            |          |
| Importance to the field       |            |          |
| Clarity                       |            |          |

###### Comments to the editor

###### Competing interests (state "none" or give details)

## bioreactor\_log.csv

[Open the file](inputs/bioreactor_log.csv) · CSV table, 32 KB

| plate | donor | block\_start | culture\_day | session | block | cycles | freq\_Hz | cmd\_strain\_pct | platen\_top\_mm | platen\_bottom\_mm | force\_peak\_mN | force\_trough\_mN | incubator\_C | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DL-01 | HC-07 | 2025-09-08 09:42 | 0 | 1 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 359.4 | 0.4 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-08 09:57 | 0 | 1 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 320.2 | 1.1 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-08 10:12 | 0 | 1 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 320.3 | 0.5 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-08 10:27 | 0 | 1 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 327.4 | -0.0 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-09 09:14 | 1 | 2 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 301.0 | -0.1 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-09 09:29 | 1 | 2 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 296.5 | -0.3 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-09 09:44 | 1 | 2 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 289.2 | 0.5 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-09 09:59 | 1 | 2 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 292.3 | 0.5 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-10 09:05 | 2 | 3 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 274.2 | 0.2 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-10 09:20 | 2 | 3 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 258.4 | -1.0 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-10 09:35 | 2 | 3 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 243.0 | 0.4 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-10 09:50 | 2 | 3 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 243.0 | -0.1 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-11 09:33 | 3 | 4 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 222.6 | -1.2 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-11 09:48 | 3 | 4 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 214.1 | 0.4 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-11 10:03 | 3 | 4 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 207.7 | -0.4 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-11 10:18 | 3 | 4 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 215.8 | -0.5 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-12 09:12 | 4 | 5 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 144.8 | 0.2 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-12 09:27 | 4 | 5 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 139.9 | -0.1 | 36.8 | COMPLETE |
| DL-01 | HC-07 | 2025-09-12 09:42 | 4 | 5 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 141.7 | 0.7 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-12 09:57 | 4 | 5 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 128.5 | 0.1 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-15 09:48 | 7 | 6 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 3.2 | 0.6 | 36.8 | COMPLETE |
| DL-01 | HC-07 | 2025-09-15 10:03 | 7 | 6 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.3 | 1.5 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-15 10:18 | 7 | 6 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.8 | 1.5 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-15 10:33 | 7 | 6 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.0 | 1.2 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-16 09:40 | 8 | 7 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.6 | 1.3 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-16 09:55 | 8 | 7 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.3 | 0.2 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-16 10:10 | 8 | 7 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 5.0 | 1.8 | 36.8 | COMPLETE |
| DL-01 | HC-07 | 2025-09-16 10:25 | 8 | 7 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.2 | 0.7 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-17 09:43 | 9 | 8 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.4 | -0.5 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-17 09:58 | 9 | 8 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 3.4 | 1.3 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-17 10:13 | 9 | 8 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.2 | 0.5 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-17 10:28 | 9 | 8 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 3.3 | 1.5 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-18 09:10 | 10 | 9 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.0 | 1.4 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-18 09:25 | 10 | 9 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.4 | 0.6 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-18 09:40 | 10 | 9 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 0.9 | 0.5 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-18 09:55 | 10 | 9 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 0.8 | 1.3 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-19 09:47 | 11 | 10 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.1 | -0.8 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-19 10:02 | 11 | 10 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 3.5 | 0.6 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-19 10:17 | 11 | 10 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.2 | -0.2 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-19 10:32 | 11 | 10 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.0 | -0.0 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-22 09:38 | 14 | 11 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.1 | 0.0 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-22 09:53 | 14 | 11 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.2 | -1.7 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-22 10:08 | 14 | 11 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 3.9 | 0.2 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-22 10:23 | 14 | 11 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.8 | 0.7 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-23 09:12 | 15 | 12 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 0.9 | -0.3 | 36.8 | COMPLETE |
| DL-01 | HC-07 | 2025-09-23 09:27 | 15 | 12 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.9 | 0.9 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-23 09:42 | 15 | 12 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.4 | 0.6 | 37.2 | COMPLETE |
| DL-01 | HC-07 | 2025-09-23 09:57 | 15 | 12 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 3.0 | 0.1 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-24 09:47 | 16 | 13 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.2 | 0.5 | 36.9 | COMPLETE |
| DL-01 | HC-07 | 2025-09-24 10:02 | 16 | 13 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.9 | -0.2 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-24 10:17 | 16 | 13 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.8 | 1.4 | 36.8 | COMPLETE |
| DL-01 | HC-07 | 2025-09-24 10:32 | 16 | 13 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.6 | -0.8 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-25 09:42 | 17 | 14 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.2 | 0.6 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-25 09:57 | 17 | 14 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 0.2 | 1.5 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-25 10:12 | 17 | 14 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.8 | 1.0 | 37.1 | COMPLETE |
| DL-01 | HC-07 | 2025-09-25 10:27 | 17 | 14 | 4 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.4 | 0.1 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-26 09:34 | 18 | 15 | 1 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 3.5 | 0.1 | 37.0 | COMPLETE |
| DL-01 | HC-07 | 2025-09-26 09:49 | 18 | 15 | 2 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 1.9 | 0.7 | 36.8 | COMPLETE |
| DL-01 | HC-07 | 2025-09-26 10:04 | 18 | 15 | 3 | 900 | 1.0 | 10.0 | 2.00 | 1.80 | 2.3 | 1.0 | 36.8 | COMPLETE |

… (341 more rows in the original file)
