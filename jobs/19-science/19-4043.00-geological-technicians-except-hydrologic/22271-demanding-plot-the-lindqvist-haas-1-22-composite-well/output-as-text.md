# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LH1-22\_composite\_data.xlsx

[Open the file](output/LH1-22_composite_data.xlsx) · Excel workbook, 247 KB

**Sheet: Read me**

- Lindqvist-Haas 1-22: data as plotted on the composite log
- Operator Driftwood Creek Petroleum LLC. API 26-145-23187. 1,770 ft FSL, 1,980 ft FWL, Sec 22-T2N-R30W, Red Willow County, Nebraska.
- Every "depth plotted" column is on one depth: the density-neutron gamma ray of 11/29/26, measured from KB 2592.3 ft. Yellow = depth as received. Green = depth plotted. Feet throughout.
- Subsea = 2592.3 minus depth plotted. KB = ground 2581.3 (survey of the well as drilled, 11/16/26) plus 11.0 ft. The LAS headers and DST tickets carry 2599 from the old stake; subseas from those are 6.7 ft too high.
- Blank cells are no data. Each data tab has one header row and starts at A1, so it loads as it stands.
- Tabs
- Depth shifts: the rule used for each source, and the evidence for it.
- Log curves: both logging runs at 0.5 ft. The DIL moved by five whole samples, so no value was interpolated. Both files hold the last good value constant from first reading to TD; those repeats are left blank here and on the sheet.
- Drilling time &amp; gas: every row of the gas unit file. Drilling time moves with the bit. Below 3643.55 gas moves separately, by the lag. "Total gas plotted" is blank where the reading is trip gas, carbide or old mud; "Gas use" says which. Depth plotted is the base of the foot drilled.
- Core gamma, Core plugs, Core description: lab depth beside depth plotted.
- Samples: Ortiz bags at the footage they were marked with and the footage the rock came from. Lithology: the column as drawn.
- Tops: depth called on location, that call moved to log depth, and the log pick that was plotted.
- DSTs, Crossover: tests, and the reading put on every density-neutron crossover larger than 1 porosity unit.
- Limits
- Lag depths are good to about 1 ft. They rest on one carbide check (3,096 strokes round trip at 3684), less 716 strokes calculated for the drill pipe and collars, scaled for depth. The trip gas peaks at 3644, 3886 and 3916 come up within one reading of the same figure.
- Sample depths are good to a few feet; bags are 10 ft of returns. Below 3644 they cover unequal footage because drilling rate changed while the rock was on its way up.
- The 7 ft lost from core 2 is placed by gamma ray match at the broken sand (lab 3896.7-3897.2). Rock that was lost could have come from anywhere inside plotted 3897.7-3905.2.

**Sheet: Depth shifts**

| Source | Depth in, range (ft) | Depth it came in on | Shift at top (ft) | Shift at base (ft) | Evidence |
|---|---|---|---|---|---|
| Density-neutron run (GR, caliper, density, neutron, PE) | 3200 - 3985 | Own log depth | 0 | 0 | House reference depth. |
| DIL run (SP, deep, medium, shallow) | 3197.5 - 3983 | Own log depth | 2.5 | 2.5 | Gamma ray of the DIL against gamma ray of the density-neutron, 50 ft windows from 3150 to 3950: best match +2.25 to +2.75 in every window, correlation 0.99. |
| Drilling time, gas, samples | 3200 - 3275.47 | Driller's board | 1 | 1 | Drill pipe against wireline. Drilling time against gamma ray gives +0.9. |
| Drilling time, gas, samples | 3275.47 - 3303.52 | Driller's board | 1 | 4.55 | Joint 87 is on the board at 28.05 ft and on the strap at 31.60 ft. The 3.55 ft is spread evenly over the joint; the drilling breaks inside it fit that. |
| Drilling time, gas, samples, core 1 | 3303.52 - 3640 | Driller's board | 4.55 | 4.55 | 3.55 ft pipe error + 1.0. Core 1 gamma ray matches the log best at +4.5 (correlation 0.93). All other joints agree with the strap within 0.02 ft. |
| Drilling time | 3643.55 - 3986 | Board after strap correction | 1 | 1 | Board was set to 3643.55 before drilling ahead. Drilling time against gamma ray gives +0.8 to +1.1. |
| Gas and samples | 3643.55 - 3986 | Unit depth, lag at zero | -2.5 to -26 | varies | Unit restarted 11/26/26 with lag = 0, so returns were logged at the bit. Each reading moved back 2,351 strokes (3644) to 2,591 strokes (3986), then +1.0. |
| Core 2, lab 3886 - 3897.2 | 3886 - 3897.2 | Lab layout on driller's depth | 1 | 1 | Core gamma ray matches at +1.0 (correlation 0.98). |
| Core 2, lab 3897.2 - 3909 | 3897.2 - 3909 | Lab layout on driller's depth | 8 | 8 | Core gamma ray matches at +8.0 (correlation 0.98). Lab carries the 7 ft of loss at the base of the core; the match puts it at the broken sand, 3898.2-3905.2. |
| DST 1 | 3613 - 3643.55 | Strapped pipe, KB | 1 | 1 | Pipe against wireline. |
| DST 2 | 3888 - 3916 | Driller, KB, after strap | 1 | 1 | Pipe against wireline. |
| DST 3 | 3574 - 3602 | Density-neutron log | 0 | 0 | Tool was set on the log. |

**Sheet: Log curves**

| Density-neutron depth in (ft) | DIL depth in (ft) | Depth plotted (ft) | GR (API) | Caliper (in) | Bulk density (g/cc) | Density correction (g/cc) | Density porosity, limestone (%) | Neutron porosity, limestone (%) | PE (b/e) | DIL GR, not plotted (API) | SP (mV) | Deep induction (ohm-m) | Medium induction (ohm-m) | Shallow focused (ohm-m) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3200 | 3197.5 | 3200 | 85.75 | 8.4958 | 2.5306 | 0.005 | 10.49 | 30.7 | 3.159 | 90.78 | -7.0687 | 4.6669 | 4.5502 | 4.3208 |
| 3200.5 | 3198 | 3200.5 | 88.288 | 8.5417 | 2.5297 | 0.0001 | 10.54 | 30.42 | 3.2083 | 90.409 | -6.9512 | 4.7537 | 4.6579 | 4.2942 |
| 3201 | 3198.5 | 3201 | 91.293 | 8.5865 | 2.5299 | -0.0012 | 10.53 | 30.14 | 3.1776 | 91.299 | -6.8395 | 4.8099 | 4.7252 | 4.2201 |
| 3201.5 | 3199 | 3201.5 | 94.089 | 8.6332 | 2.5331 | 0.0041 | 10.34 | 29.53 | 3.1132 | 93.643 | -6.7499 | 4.8097 | 4.755 | 4.2968 |
| 3202 | 3199.5 | 3202 | 97.342 | 8.6777 | 2.5358 | 0.0109 | 10.19 | 28.85 | 3.073 | 95.507 | -6.6994 | 4.716 | 4.781 | 4.6219 |
| 3202.5 | 3200 | 3202.5 | 100.322 | 8.6862 | 2.5337 | 0.0108 | 10.31 | 28.69 | 3.1046 | 96.551 | -6.709 | 4.5656 | 4.7978 | 5.0122 |
| 3203 | 3200.5 | 3203 | 101.849 | 8.6312 | 2.5324 | 0.0054 | 10.39 | 29.11 | 3.1718 | 97.169 | -6.8043 | 4.4332 | 4.7796 | 5.1826 |
| 3203.5 | 3201 | 3203.5 | 103.131 | 8.5201 | 2.5355 | 0.0044 | 10.21 | 29.68 | 3.2172 | 97.432 | -7.0174 | 4.339 | 4.705 | 5.1271 |
| 3204 | 3201.5 | 3204 | 104.644 | 8.3909 | 2.5371 | 0.0081 | 10.11 | 30.07 | 3.227 | 96.826 | -7.3881 | 4.3008 | 4.6002 | 5.0215 |
| 3204.5 | 3202 | 3204.5 | 104.32 | 8.3048 | 2.5329 | 0.008 | 10.36 | 30.18 | 3.2013 | 95.47 | -7.964 | 4.4412 | 4.5677 | 4.9685 |
| 3205 | 3202.5 | 3205 | 100.857 | 8.3113 | 2.5259 | 0.0043 | 10.77 | 30.05 | 3.1499 | 94.106 | -8.7905 | 4.9185 | 4.7067 | 4.9532 |
| 3205.5 | 3203 | 3205.5 | 94.786 | 8.4016 | 2.5236 | 0.0032 | 10.9 | 29.41 | 3.1254 | 91.41 | -9.8894 | 5.9453 | 5.2137 | 4.9385 |
| 3206 | 3203.5 | 3206 | 86.707 | 8.5061 | 2.5296 | 0.006 | 10.55 | 27.36 | 3.1717 | 84.903 | -11.233 | 7.9179 | 6.6319 | 5.1051 |
| 3206.5 | 3204 | 3206.5 | 75.184 | 8.4904 | 2.5539 | 0.011 | 9.13 | 22.98 | 3.4287 | 73.419 | -12.728 | 11.384 | 10.07 | 7.092 |
| 3207 | 3204.5 | 3207 | 60.231 | 8.251 | 2.6033 | 0.0134 | 6.24 | 16.83 | 4.1666 | 58.572 | -14.227 | 16.891 | 17.28 | 17.736 |
| 3207.5 | 3205 | 3207.5 | 46.748 | 8.0134 | 2.6448 | 0.0105 | 3.81 | 11.07 | 4.7969 | 44.38 | -15.575 | 24.808 | 29.039 | 40.23 |
| 3208 | 3205.5 | 3208 | 39.82 | 7.9382 | 2.6568 | 0.0057 | 3.11 | 7.39 | 4.9214 | 34.669 | -16.656 | 34.684 | 42 | 50.254 |
| 3208.5 | 3206 | 3208.5 | 38.071 | 7.9208 | 2.6575 | 0.0007 | 3.07 | 5.76 | 4.8988 | 30.382 | -17.441 | 44.673 | 50.892 | 49.8 |
| 3209 | 3206.5 | 3209 | 36.187 | 7.9133 | 2.6586 | -0.0012 | 3 | 5.22 | 4.885 | 30.793 | -17.977 | 52.697 | 54.832 | 48.542 |
| 3209.5 | 3207 | 3209.5 | 33.16 | 7.9284 | 2.6607 | 0.0022 | 2.88 | 5.16 | 4.8794 | 34.362 | -18.356 | 58.096 | 56.583 | 49.198 |
| 3210 | 3207.5 | 3210 | 31.628 | 7.9603 | 2.6646 | 0.0048 | 2.66 | 5.25 | 4.8425 | 37.255 | -18.666 | 61.517 | 58.077 | 51.838 |
| 3210.5 | 3208 | 3210.5 | 31.981 | 7.9691 | 2.6697 | 0.0035 | 2.36 | 5.09 | 4.7784 | 37.401 | -18.954 | 63.639 | 59.45 | 54.265 |
| 3211 | 3208.5 | 3211 | 32.501 | 7.9461 | 2.6703 | 0.0034 | 2.32 | 4.59 | 4.772 | 35.545 | -19.22 | 64.919 | 60.467 | 55.155 |
| 3211.5 | 3209 | 3211.5 | 33.791 | 7.9229 | 2.6642 | 0.0078 | 2.68 | 4.09 | 4.851 | 33.323 | -19.441 | 65.59 | 61.2 | 55.261 |
| 3212 | 3209.5 | 3212 | 36.455 | 7.9145 | 2.6581 | 0.0136 | 3.03 | 3.83 | 4.909 | 32.951 | -19.59 | 65.71 | 61.487 | 54.943 |
| 3212.5 | 3210 | 3212.5 | 37.864 | 7.9208 | 2.6595 | 0.0148 | 2.96 | 3.73 | 4.884 | 34.682 | -19.661 | 65.502 | 60.994 | 52.656 |
| 3213 | 3210.5 | 3213 | 37.237 | 7.9389 | 2.6674 | 0.0127 | 2.49 | 3.93 | 4.8179 | 36.517 | -19.671 | 65.295 | 59.524 | 48.279 |
| 3213.5 | 3211 | 3213.5 | 36.343 | 7.9506 | 2.6734 | 0.0125 | 2.14 | 4.44 | 4.7766 | 37.405 | -19.648 | 65.262 | 57.449 | 44.135 |
| 3214 | 3211.5 | 3214 | 34.289 | 7.9566 | 2.6729 | 0.0149 | 2.17 | 4.75 | 4.7897 | 38.248 | -19.619 | 65.38 | 55.966 | 42.023 |
| 3214.5 | 3212 | 3214.5 | 29.894 | 7.9652 | 2.668 | 0.0156 | 2.46 | 4.67 | 4.8095 | 38.285 | -19.589 | 65.313 | 55.62 | 42.712 |
| 3215 | 3212.5 | 3215 | 26.071 | 7.9734 | 2.6637 | 0.01 | 2.71 | 4.5 | 4.7856 | 36.352 | -19.538 | 64.847 | 55.747 | 45.037 |
| 3215.5 | 3213 | 3215.5 | 24.697 | 7.9849 | 2.6625 | 0.004 | 2.78 | 4.55 | 4.7588 | 34.295 | -19.433 | 64.121 | 55.713 | 46.409 |
| 3216 | 3213.5 | 3216 | 24.603 | 7.9925 | 2.663 | 0.0066 | 2.75 | 4.71 | 4.8011 | 33.69 | -19.243 | 62.723 | 55.297 | 46.236 |
| 3216.5 | 3214 | 3216.5 | 24.837 | 7.9843 | 2.6636 | 0.0126 | 2.71 | 4.81 | 4.8455 | 33.921 | -18.949 | 60.896 | 54.679 | 45.718 |
| 3217 | 3214.5 | 3217 | 25.27 | 7.9666 | 2.6625 | 0.0114 | 2.78 | 4.89 | 4.821 | 33.623 | -18.54 | 59.501 | 54.42 | 46.018 |
| 3217.5 | 3215 | 3217.5 | 25.684 | 7.9548 | 2.6596 | 0.0054 | 2.95 | 4.94 | 4.7865 | 32.162 | -18 | 57.743 | 54.701 | 47.271 |
| 3218 | 3215.5 | 3218 | 25.923 | 7.946 | 2.6566 | 0.0041 | 3.12 | 4.81 | 4.804 | 30.429 | -17.3 | 53.91 | 54.619 | 48.351 |
| 3218.5 | 3216 | 3218.5 | 27.979 | 7.9195 | 2.6563 | 0.0076 | 3.14 | 4.82 | 4.8727 | 29.69 | -16.41 | 46.793 | 51.39 | 48.295 |
| 3219 | 3216.5 | 3219 | 35.198 | 7.9145 | 2.655 | 0.0106 | 3.22 | 6.22 | 4.913 | 32.955 | -15.329 | 36.565 | 41.921 | 45.463 |
| 3219.5 | 3217 | 3219.5 | 48.863 | 8.0481 | 2.6339 | 0.0127 | 4.45 | 10.41 | 4.7186 | 43.94 | -14.111 | 25.778 | 28.171 | 31.914 |
| 3220 | 3217.5 | 3220 | 67.292 | 8.3955 | 2.5836 | 0.0142 | 7.39 | 16.99 | 4.039 | 61.429 | -12.861 | 17.114 | 16.399 | 12.983 |
| 3220.5 | 3218 | 3220.5 | 85.573 | 8.7325 | 2.5394 | 0.0137 | 9.98 | 23.29 | 3.461 | 79.319 | -11.705 | 11.267 | 9.5639 | 6.0653 |
| 3221 | 3218.5 | 3221 | 98.379 | 8.8938 | 2.5266 | 0.0095 | 10.72 | 27.2 | 3.3347 | 91.001 | -10.748 | 7.7109 | 6.386 | 5.0566 |
| 3221.5 | 3219 | 3221.5 | 104.362 | 8.9403 | 2.5318 | 0.0028 | 10.42 | 28.95 | 3.3445 | 95.856 | -10.04 | 5.7021 | 5.0327 | 5.043 |
| 3222 | 3219.5 | 3222 | 105.805 | 8.8963 | 2.5403 | 0.0001 | 9.93 | 29.7 | 3.4065 | 98.271 | -9.5735 | 4.6314 | 4.4622 | 4.9671 |
| 3222.5 | 3220 | 3222.5 | 105.912 | 8.7937 | 2.5409 | 0.0044 | 9.89 | 30.24 | 3.4373 | 101.426 | -9.3024 | 4.0937 | 4.2065 | 4.7666 |
| 3223 | 3220.5 | 3223 | 107.432 | 8.6774 | 2.5299 | 0.0083 | 10.53 | 30.58 | 3.3803 | 105.68 | -9.164 | 3.8411 | 4.061 | 4.4768 |
| 3223.5 | 3221 | 3223.5 | 111.853 | 8.5869 | 2.5189 | 0.0076 | 11.18 | 30.58 | 3.2908 | 109.702 | -9.0998 | 3.7461 | 3.9684 | 4.2397 |
| 3224 | 3221.5 | 3224 | 116.487 | 8.5413 | 2.5165 | 0.0052 | 11.31 | 30.44 | 3.2055 | 112.86 | -9.0618 | 3.7432 | 3.9552 | 4.2095 |
| 3224.5 | 3222 | 3224.5 | 117.137 | 8.5402 | 2.5188 | 0.0033 | 11.18 | 30.38 | 3.1574 | 115.025 | -9.0136 | 3.7858 | 4.0004 | 4.3595 |
| 3225 | 3222.5 | 3225 | 114.402 | 8.5847 | 2.5206 | 0.0012 | 11.07 | 30.46 | 3.1682 | 114.794 | -8.9293 | 3.8576 | 4.0336 | 4.5025 |
| 3225.5 | 3223 | 3225.5 | 110.566 | 8.6641 | 2.5219 | -0.0018 | 11 | 30.24 | 3.1907 | 111.738 | -8.7934 | 3.9468 | 4.0375 | 4.5141 |
| 3226 | 3223.5 | 3226 | 107.156 | 8.7595 | 2.5268 | -0.0043 | 10.72 | 29.64 | 3.1975 | 108.298 | -8.6055 | 4.0109 | 4.0226 | 4.3885 |
| 3226.5 | 3224 | 3226.5 | 106.258 | 8.8329 | 2.5342 | -0.0057 | 10.28 | 29.14 | 3.2227 | 106.568 | -8.3854 | 4.0424 | 4.0014 | 4.1709 |
| 3227 | 3224.5 | 3227 | 106.402 | 8.8351 | 2.5403 | -0.0066 | 9.93 | 28.94 | 3.2637 | 105.733 | -8.1733 | 4.0932 | 4.0164 | 3.9587 |
| 3227.5 | 3225 | 3227.5 | 104.93 | 8.7615 | 2.5453 | -0.0072 | 9.63 | 28.95 | 3.2643 | 103.419 | -8.0233 | 4.203 | 4.0599 | 3.8669 |
| 3228 | 3225.5 | 3228 | 103.332 | 8.6438 | 2.5458 | -0.005 | 9.6 | 29.3 | 3.2396 | 99.177 | -7.9976 | 4.3787 | 4.1095 | 3.9156 |
| 3228.5 | 3226 | 3228.5 | 102.504 | 8.5264 | 2.5407 | -0.0005 | 9.9 | 29.86 | 3.2447 | 95.799 | -8.1577 | 4.641 | 4.1838 | 4.0014 |
| 3229 | 3226.5 | 3229 | 101.659 | 8.4639 | 2.5356 | 0.0033 | 10.2 | 30.04 | 3.2528 | 94.473 | -8.5589 | 5.1298 | 4.3676 | 4.0804 |

… (1,513 more rows in the original file)

**Sheet: Drilling time &amp; gas**

| Date | Time | Depth in (ft) | Drilling time depth plotted (ft) | Drilling time (min/ft) | Gas depth plotted (ft) | Total gas in (units) | Total gas plotted (units) | Gas use | Stroke counter | Lag applied (strokes) | Pump (spm) | C1 (ppm) | C2 (ppm) | C3 (ppm) | Unit remark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/23/26 | 17:44 | 3201 | 3202 | 2.1 | 3202 | 7 | 7 | formation gas, plotted | 188543 | unit auto | 59 | 384 | 38 | 22 |   |
| 11/23/26 | 17:45 | 3202 | 3203 | 1.9 | 3203 | 6 | 6 | formation gas, plotted | 188655 | unit auto | 60 | 381 | 37 | 20 |   |
| 11/23/26 | 17:47 | 3203 | 3204 | 1.8 | 3204 | 6 | 6 | formation gas, plotted | 188763 | unit auto | 60 | 382 | 42 | 22 |   |
| 11/23/26 | 17:49 | 3204 | 3205 | 1.9 | 3205 | 5 | 5 | formation gas, plotted | 188876 | unit auto | 60 | 376 | 38 | 20 |   |
| 11/23/26 | 17:51 | 3205 | 3206 | 1.8 | 3206 | 6 | 6 | formation gas, plotted | 188987 | unit auto | 60 | 370 | 40 | 22 |   |
| 11/23/26 | 17:53 | 3206 | 3207 | 2 | 3207 | 6 | 6 | formation gas, plotted | 189105 | unit auto | 60 | 357 | 41 | 21 |   |
| 11/23/26 | 17:57 | 3207 | 3208 | 3.7 | 3208 | 3 | 3 | formation gas, plotted | 189330 | unit auto | 61 | 257 | 29 | 15 |   |
| 11/23/26 | 18:01 | 3208 | 3209 | 4.7 | 3209 | 5 | 5 | formation gas, plotted | 189610 | unit auto | 60 | 244 | 26 | 16 |   |
| 11/23/26 | 18:06 | 3209 | 3210 | 5 | 3210 | 4 | 4 | formation gas, plotted | 189914 | unit auto | 61 | 235 | 27 | 13 |   |
| 11/23/26 | 18:10 | 3210 | 3211 | 4.2 | 3211 | 5 | 5 | formation gas, plotted | 190166 | unit auto | 60 | 258 | 24 | 12 |   |
| 11/23/26 | 18:14 | 3211 | 3212 | 3.7 | 3212 | 4 | 4 | formation gas, plotted | 190390 | unit auto | 60 | 241 | 26 | 15 |   |
| 11/23/26 | 18:18 | 3212 | 3213 | 4.1 | 3213 | 4 | 4 | formation gas, plotted | 190634 | unit auto | 60 | 254 | 27 | 13 |   |
| 11/23/26 | 18:29 | 3213 | 3214 | 4.7 | 3214 | 4 | 4 | formation gas, plotted | 190909 | unit auto | 59 | 245 | 26 | 15 |   |
| 11/23/26 | 18:34 | 3214 | 3215 | 4.6 | 3215 | 4 | 4 | formation gas, plotted | 191182 | unit auto | 59 | 253 | 26 | 14 |   |
| 11/23/26 | 18:38 | 3215 | 3216 | 4.4 | 3216 | 4 | 4 | formation gas, plotted | 191450 | unit auto | 61 | 245 | 23 | 13 |   |
| 11/23/26 | 18:43 | 3216 | 3217 | 4.2 | 3217 | 3 | 3 | formation gas, plotted | 191701 | unit auto | 60 | 268 | 26 | 13 |   |
| 11/23/26 | 18:47 | 3217 | 3218 | 4.1 | 3218 | 4 | 4 | formation gas, plotted | 191948 | unit auto | 60 | 253 | 25 | 14 |   |
| 11/23/26 | 18:51 | 3218 | 3219 | 4 | 3219 | 5 | 5 | formation gas, plotted | 192188 | unit auto | 60 | 244 | 25 | 14 |   |
| 11/23/26 | 18:54 | 3219 | 3220 | 3.6 | 3220 | 5 | 5 | formation gas, plotted | 192405 | unit auto | 60 | 265 | 26 | 15 |   |
| 11/23/26 | 18:56 | 3220 | 3221 | 2 | 3221 | 6 | 6 | formation gas, plotted | 192527 | unit auto | 60 | 371 | 39 | 22 |   |
| 11/23/26 | 18:58 | 3221 | 3222 | 2 | 3222 | 4 | 4 | formation gas, plotted | 192644 | unit auto | 60 | 371 | 37 | 21 |   |
| 11/23/26 | 19:00 | 3222 | 3223 | 2 | 3223 | 6 | 6 | formation gas, plotted | 192767 | unit auto | 60 | 385 | 40 | 22 |   |
| 11/23/26 | 19:02 | 3223 | 3224 | 1.9 | 3224 | 6 | 6 | formation gas, plotted | 192885 | unit auto | 61 | 391 | 37 | 22 |   |
| 11/23/26 | 19:04 | 3224 | 3225 | 1.9 | 3225 | 5 | 5 | formation gas, plotted | 192998 | unit auto | 59 | 390 | 37 | 23 |   |
| 11/23/26 | 19:06 | 3225 | 3226 | 2.1 | 3226 | 5 | 5 | formation gas, plotted | 193122 | unit auto | 60 | 383 | 35 | 21 |   |
| 11/23/26 | 19:08 | 3226 | 3227 | 2.2 | 3227 | 6 | 6 | formation gas, plotted | 193254 | unit auto | 60 | 370 | 37 | 19 |   |
| 11/23/26 | 19:11 | 3227 | 3228 | 2.1 | 3228 | 6 | 6 | formation gas, plotted | 193378 | unit auto | 60 | 363 | 41 | 20 |   |
| 11/23/26 | 19:12 | 3228 | 3229 | 2 | 3229 | 6 | 6 | formation gas, plotted | 193499 | unit auto | 61 | 362 | 37 | 21 |   |
| 11/23/26 | 19:15 | 3229 | 3230 | 2.1 | 3230 | 7 | 7 | formation gas, plotted | 193625 | unit auto | 60 | 367 | 36 | 20 |   |
| 11/23/26 | 19:17 | 3230 | 3231 | 2.1 | 3231 | 5 | 5 | formation gas, plotted | 193755 | unit auto | 61 | 372 | 40 | 18 |   |
| 11/23/26 | 19:20 | 3231 | 3232 | 3.2 | 3232 | 4 | 4 | formation gas, plotted | 193947 | unit auto | 60 | 241 | 25 | 14 |   |
| 11/23/26 | 19:23 | 3232 | 3233 | 3.4 | 3233 | 5 | 5 | formation gas, plotted | 194148 | unit auto | 60 | 255 | 24 | 14 |   |
| 11/23/26 | 19:27 | 3233 | 3234 | 4 | 3234 | 3 | 3 | formation gas, plotted | 194382 | unit auto | 59 | 254 | 26 | 14 |   |
| 11/23/26 | 19:32 | 3234 | 3235 | 4.5 | 3235 | 4 | 4 | formation gas, plotted | 194647 | unit auto | 59 | 249 | 25 | 14 |   |
| 11/23/26 | 19:37 | 3235 | 3236 | 4.8 | 3236 | 5 | 5 | formation gas, plotted | 194933 | unit auto | 59 | 251 | 25 | 14 |   |
| 11/23/26 | 19:42 | 3236 | 3237 | 4.9 | 3237 | 4 | 4 | formation gas, plotted | 195234 | unit auto | 61 | 244 | 25 | 14 |   |
| 11/23/26 | 19:46 | 3237 | 3238 | 4.9 | 3238 | 4 | 4 | formation gas, plotted | 195521 | unit auto | 59 | 265 | 25 | 12 |   |
| 11/23/26 | 19:51 | 3238 | 3239 | 4.6 | 3239 | 4 | 4 | formation gas, plotted | 195794 | unit auto | 59 | 262 | 28 | 15 |   |
| 11/23/26 | 19:54 | 3239 | 3240 | 2.5 | 3240 | 5 | 5 | formation gas, plotted | 195946 | unit auto | 60 | 377 | 37 | 22 |   |
| 11/23/26 | 19:56 | 3240 | 3241 | 2.3 | 3241 | 6 | 6 | formation gas, plotted | 196083 | unit auto | 60 | 350 | 36 | 21 |   |
| 11/23/26 | 19:58 | 3241 | 3242 | 2.4 | 3242 | 6 | 6 | formation gas, plotted | 196224 | unit auto | 60 | 364 | 38 | 21 |   |
| 11/23/26 | 20:01 | 3242 | 3243 | 2.4 | 3243 | 6 | 6 | formation gas, plotted | 196365 | unit auto | 60 | 385 | 37 | 21 |   |
| 11/23/26 | 20:03 | 3243 | 3244 | 2.2 | 3244 | 6 | 6 | formation gas, plotted | 196499 | unit auto | 60 | 375 | 36 | 19 |   |
| 11/23/26 | 20:05 | 3244 | 3245 | 2.3 | 3245 | 6 | 6 | formation gas, plotted | 196636 | unit auto | 60 | 359 | 39 | 22 |   |
| 11/23/26 | 20:12 | 3245 | 3246 | 2.3 | 3246 | 5 | 5 | formation gas, plotted | 196771 | unit auto | 60 | 375 | 39 | 23 |   |
| 11/23/26 | 20:14 | 3246 | 3247 | 2.1 | 3247 | 7 | 7 | formation gas, plotted | 196893 | unit auto | 59 | 353 | 41 | 23 |   |
| 11/23/26 | 20:16 | 3247 | 3248 | 2.2 | 3248 | 6 | 6 | formation gas, plotted | 197023 | unit auto | 60 | 393 | 37 | 21 |   |
| 11/23/26 | 20:18 | 3248 | 3249 | 2.3 | 3249 | 5 | 5 | formation gas, plotted | 197161 | unit auto | 60 | 392 | 41 | 22 |   |
| 11/23/26 | 20:20 | 3249 | 3250 | 2.3 | 3250 | 6 | 6 | formation gas, plotted | 197298 | unit auto | 60 | 372 | 40 | 21 |   |
| 11/23/26 | 20:23 | 3250 | 3251 | 2.2 | 3251 | 6 | 6 | formation gas, plotted | 197426 | unit auto | 59 | 381 | 38 | 22 |   |
| 11/23/26 | 20:25 | 3251 | 3252 | 2.1 | 3252 | 6 | 6 | formation gas, plotted | 197554 | unit auto | 61 | 359 | 43 | 21 |   |
| 11/23/26 | 20:27 | 3252 | 3253 | 2.2 | 3253 | 6 | 6 | formation gas, plotted | 197684 | unit auto | 60 | 368 | 37 | 20 |   |
| 11/23/26 | 20:29 | 3253 | 3254 | 2.1 | 3254 | 7 | 7 | formation gas, plotted | 197811 | unit auto | 60 | 381 | 39 | 23 |   |
| 11/23/26 | 20:31 | 3254 | 3255 | 2 | 3255 | 6 | 6 | formation gas, plotted | 197929 | unit auto | 59 | 372 | 40 | 22 |   |
| 11/23/26 | 20:33 | 3255 | 3256 | 1.9 | 3256 | 6 | 6 | formation gas, plotted | 198046 | unit auto | 61 | 364 | 40 | 24 |   |
| 11/23/26 | 20:35 | 3256 | 3257 | 1.9 | 3257 | 6 | 6 | formation gas, plotted | 198159 | unit auto | 60 | 359 | 40 | 21 |   |
| 11/23/26 | 20:37 | 3257 | 3258 | 2 | 3258 | 6 | 6 | formation gas, plotted | 198282 | unit auto | 60 | 352 | 42 | 22 |   |
| 11/23/26 | 20:39 | 3258 | 3259 | 2 | 3259 | 5 | 5 | formation gas, plotted | 198399 | unit auto | 59 | 348 | 41 | 20 |   |
| 11/23/26 | 20:41 | 3259 | 3260 | 2 | 3260 | 5 | 5 | formation gas, plotted | 198518 | unit auto | 60 | 355 | 37 | 21 |   |

… (743 more rows in the original file)

**Sheet: Core gamma**

| Core | Lab depth in (ft) | Depth plotted (ft) | Core GR (API approx.) | Log GR at that depth (API) |
|---|---|---|---|---|
| 1 | 3570 | 3574.55 | 21 | 25.9 |
| 1 | 3570.5 | 3575.05 | 26.5 | 24.9 |
| 1 | 3571 | 3575.55 | 24.8 | 24.1 |
| 1 | 3571.5 | 3576.05 | 24.7 | 22.6 |
| 1 | 3572 | 3576.55 | 19.8 | 20.3 |
| 1 | 3572.5 | 3577.05 | 8.2 | 17.7 |
| 1 | 3573 | 3577.55 | 9.6 | 15.1 |
| 1 | 3573.5 | 3578.05 | 14.9 | 11.8 |
| 1 | 3574 | 3578.55 | 6.5 | 8.5 |
| 1 | 3574.5 | 3579.05 | 4.5 | 6.3 |
| 1 | 3575 | 3579.55 | 9 | 5.7 |
| 1 | 3575.5 | 3580.05 | 9 | 7.4 |
| 1 | 3576 | 3580.55 | 8 | 10.7 |
| 1 | 3576.5 | 3581.05 | 4.8 | 13.3 |
| 1 | 3577 | 3581.55 | 6.5 | 14.5 |
| 1 | 3577.5 | 3582.05 | 10.9 | 15.3 |
| 1 | 3578 | 3582.55 | 10.3 | 15.4 |
| 1 | 3578.5 | 3583.05 | 11.2 | 13.7 |
| 1 | 3579 | 3583.55 | 16.2 | 11.7 |
| 1 | 3579.5 | 3584.05 | 15.1 | 12.2 |
| 1 | 3580 | 3584.55 | 12.5 | 14.2 |
| 1 | 3580.5 | 3585.05 | 6.6 | 15.6 |
| 1 | 3581 | 3585.55 | 6.1 | 16.8 |
| 1 | 3581.5 | 3586.05 | 6.6 | 18.8 |
| 1 | 3582 | 3586.55 | 12.8 | 21.2 |
| 1 | 3582.5 | 3587.05 | 19.1 | 24 |
| 1 | 3583 | 3587.55 | 21.9 | 28.7 |
| 1 | 3583.5 | 3588.05 | 20.2 | 37.7 |
| 1 | 3584 | 3588.55 | 45.7 | 50.9 |
| 1 | 3584.5 | 3589.05 | 58.2 | 63.4 |
| 1 | 3585 | 3589.55 | 69.2 | 69.3 |
| 1 | 3585.5 | 3590.05 | 65.4 | 66.4 |
| 1 | 3586 | 3590.55 | 40 | 56.5 |
| 1 | 3586.5 | 3591.05 | 24.3 | 43.6 |
| 1 | 3587 | 3591.55 | 22.2 | 32.9 |
| 1 | 3587.5 | 3592.05 | 23.3 | 26.9 |
| 1 | 3588 | 3592.55 | 23.4 | 23.9 |
| 1 | 3588.5 | 3593.05 | 19.8 | 22 |
| 1 | 3589 | 3593.55 | 23.3 | 21.9 |
| 1 | 3589.5 | 3594.05 | 27.1 | 23.9 |
| 1 | 3590 | 3594.55 | 22.6 | 25.3 |
| 1 | 3590.5 | 3595.05 | 20.2 | 24.3 |
| 1 | 3591 | 3595.55 | 16.2 | 22.3 |
| 1 | 3591.5 | 3596.05 | 14.7 | 20.8 |
| 1 | 3592 | 3596.55 | 17.6 | 18.7 |
| 1 | 3592.5 | 3597.05 | 11.5 | 16.5 |
| 1 | 3593 | 3597.55 | 14.9 | 16.1 |
| 1 | 3593.5 | 3598.05 | 13.7 | 17.5 |
| 1 | 3594 | 3598.55 | 20 | 18.5 |
| 1 | 3594.5 | 3599.05 | 14 | 18 |
| 1 | 3595 | 3599.55 | 15 | 18 |
| 1 | 3595.5 | 3600.05 | 14.1 | 19.7 |
| 1 | 3596 | 3600.55 | 14.8 | 22.5 |
| 1 | 3596.5 | 3601.05 | 16.2 | 24.7 |
| 1 | 3597 | 3601.55 | 24.7 | 25.5 |
| 1 | 3597.5 | 3602.05 | 21.4 | 25.7 |
| 1 | 3598 | 3602.55 | 18.7 | 26.6 |
| 1 | 3598.5 | 3603.05 | 18.5 | 31.2 |
| 1 | 3599 | 3603.55 | 26.1 | 42.7 |

… (48 more rows in the original file)

**Sheet: Core plugs**

| Sample | Core | Lab depth in (ft) | Depth plotted (ft) | Porosity (%) | Kair (md) | Grain density (g/cc) | So (% PV) | Sw (% PV) | Lab remark |
|---|---|---|---|---|---|---|---|---|---|
| 1-1 | 1 | 3570.4 | 3574.95 | 2.2 | 0.0472 | 2.7 | 8.4 | 49.3 |   |
| 1-2 | 1 | 3571.4 | 3575.95 | 1.8 | 0.0301 | 2.71 | 6 | 67.5 |   |
| 1-3 | 1 | 3572.4 | 3576.95 | 7.8 | 1.06 | 2.72 | 20 | 29 | tr stn |
| 1-4 | 1 | 3573.4 | 3577.95 | 14.8 | 79.5 | 2.7 | 22.2 | 29.2 | vug |
| 1-5 | 1 | 3574.4 | 3578.95 | 15.9 | 94.6 | 2.71 | 24.9 | 27.6 | vug |
| 1-6 | 1 | 3575.4 | 3579.95 | 16.3 | 98.5 | 2.71 | 23.7 | 23.8 | vug |
| 1-7 | 1 | 3576.4 | 3580.95 | 13.3 | 14.2 | 2.7 | 19.3 | 22.3 |   |
| 1-8 | 1 | 3577.4 | 3581.95 | 11.6 | 13.8 | 2.72 | 19.6 | 22.5 |   |
| 1-9 | 1 | 3578.4 | 3582.95 | 12.8 | 21.6 | 2.71 | 21.9 | 30.2 |   |
| 1-10 | 1 | 3579.4 | 3583.95 | 10.9 | 5.63 | 2.71 | 25.1 | 28 |   |
| 1-11 | 1 | 3580.4 | 3584.95 | 13 | 24.7 | 2.7 | 25.9 | 26.1 |   |
| 1-12 | 1 | 3581.4 | 3585.95 | 12.1 | 11.1 | 2.71 | 20.4 | 23.3 |   |
| 1-13 | 1 | 3582.4 | 3586.95 | 2.8 | 0.0577 | 2.72 | 3 | 56.5 |   |
| 1-14 | 1 | 3583.4 | 3587.95 | 3.1 | 0.0571 | 2.69 | 1.7 | 54.5 |   |
| 1-15 | 1 | 3586.4 | 3590.95 | 1.9 | 0.0453 | 2.71 | 7.6 | 57.9 |   |
| 1-16 | 1 | 3587.4 | 3591.95 | 2.7 | 0.104 | 2.71 | 1.2 | 52.5 |   |
| 1-17 | 1 | 3588.4 | 3592.95 | 2 | 0.0389 | 2.71 | 5 | 63.3 |   |
| 1-18 | 1 | 3589.4 | 3593.95 | 1.4 | 0.0857 | 2.71 | 4.1 | 54.9 |   |
| 1-19 | 1 | 3590.4 | 3594.95 | 1.7 | 0.0227 | 2.7 | 0.5 | 63.2 |   |
| 1-20 | 1 | 3591.4 | 3595.95 | 2.1 | 0.0372 | 2.71 | 0.1 | 65.8 |   |
| 1-21 | 1 | 3592.4 | 3596.95 | 5.2 | 0.179 | 2.71 | 8.1 | 67 |   |
| 1-22 | 1 | 3593.4 | 3597.95 | 7.2 | 0.471 | 2.71 | 26.4 | 26.9 | tr stn |
| 1-23 | 1 | 3594.4 | 3598.95 | 8.6 | 2 | 2.72 | 19.8 | 22.6 | tr stn |
| 1-24 | 1 | 3595.4 | 3599.95 | 10.1 | 4.88 | 2.71 | 26.2 | 22.8 |   |
| 1-25 | 1 | 3596.4 | 3600.95 | 7.6 | 0.9 | 2.71 | 21.9 | 24.5 | tr stn |
| 1-26 | 1 | 3597.4 | 3601.95 | 1.8 | 0.0194 | 2.71 | 5.2 | 65 |   |
| 1-27 | 1 | 3598.4 | 3602.95 | 2.8 | 0.0267 | 2.7 | 5.9 | 61.7 |   |
| 2-1 | 2 | 3891.5 | 3892.5 | 15 | 108 | 2.65 | 2.5 | 90.3 |   |
| 2-2 | 2 | 3892.5 | 3893.5 | 13.9 | 79.2 | 2.65 | 2.1 | 83 |   |
| 2-3 | 2 | 3893.5 | 3894.5 | 14.3 | 36.6 | 2.64 | 0 | 79.5 |   |
| 2-4 | 2 | 3895.5 | 3896.5 | 18.3 | 879 | 2.65 | 0 | 84.7 | friable |
| 2-5 | 2 | 3896.5 | 3897.5 | 20.5 | 1280 | 2.65 | 0 | 78.1 | friable |
| 2-6 | 2 | 3897.5 | 3905.5 | 18.3 | 285 | 2.65 | 0 | 85.8 | friable |
| 2-7 | 2 | 3898.5 | 3906.5 | 16.1 | 89.5 | 2.65 | 0 | 80 |   |
| 2-8 | 2 | 3899.5 | 3907.5 | 16.3 | 270 | 2.65 | 0 | 83.4 |   |
| 2-9 | 2 | 3902.5 | 3910.5 | 15.3 | 101 | 2.66 | 0 | 88.7 |   |
| 2-10 | 2 | 3903.5 | 3911.5 | 14.8 | 55.9 | 2.64 | 0 | 83.6 |   |
| 2-11 | 2 | 3904.5 | 3912.5 | 13.3 | 39.3 | 2.65 | 0 | 82.5 |   |
| 2-12 | 2 | 3905.5 | 3913.5 | 13.8 | 41.1 | 2.65 | 0 | 88.8 |   |
| 2-13 | 2 | 3906.5 | 3914.5 | 11.9 | 18.4 | 2.64 | 0 | 87.6 | feldspathic |
| 2-14 | 2 | 3907.5 | 3915.5 | 13.4 | 26.8 | 2.63 | 0 | 87 | feldspathic |
| 2-15 | 2 | 3908.5 | 3916.5 | 16.1 | 94.8 | 2.65 | 0 | 88.6 |   |

**Sheet: Core description**

| Core | Lab depth in, from (ft) | Lab depth in, to (ft) | Depth plotted, from (ft) | Depth plotted, to (ft) | Shift (ft) | Description (lab) |
|---|---|---|---|---|---|---|
| 1 | 3570 | 3572.4 | 3574.55 | 3576.95 | 4.55 | Limestone, buff, fine xln, fossil frags, tight |
| 1 | 3572.4 | 3581.9 | 3576.95 | 3586.45 | 4.55 | Limestone, buff to lt brn, oolitic w/ leached ooids, open vugs to 1/8 in, even lt brn oil stain, good odor, bright yel fluor |
| 1 | 3581.9 | 3583.9 | 3586.45 | 3588.45 | 4.55 | Limestone, tan, fine xln, oil stain on hairline fractures only |
| 1 | 3583.9 | 3585.9 | 3588.45 | 3590.45 | 4.55 | Shale, gray, calcareous, soft |
| 1 | 3585.9 | 3592.4 | 3590.45 | 3596.95 | 4.55 | Limestone, cream, dense, brachs &amp; crinoid frags. Vert frac (box 7) |
| 1 | 3592.4 | 3596.4 | 3596.95 | 3600.95 | 4.55 | Limestone, cream, oolitic, pinpoint &amp; few small vugs, spotty lt stain, faint odor |
| 1 | 3596.4 | 3599.4 | 3600.95 | 3603.95 | 4.55 | Limestone, tan-gray, dense, argillaceous |
| 1 | 3599.4 | 3599.5 | 3603.95 | 3604.05 | 4.55 | Shale, gray-green, blocky |
| 2 | 3886 | 3891 | 3887 | 3892 | 1 | Shale, gray-green &amp; maroon mottled, sandy toward base |
| 2 | 3891 | 3894.5 | 3892 | 3895.5 | 1 | Sandstone, lt gray, fine-med gr, subrounded, partly cemented, specks of dead oil top 6 in, no fluor |
| 2 | 3894.5 | 3895.5 | 3895.5 | 3896.5 | 1 | Shale, green, waxy, floating sand grains |
| 2 | 3895.5 | 3897.2 | 3896.5 | 3898.2 | 1 | Sandstone, clear-white, med-coarse gr, very friable, clean, no stain, no fluor. Broken 3896.7-3897.2, loose sand in liner, pieces do not fit |
| 2 | 3897.2 | 3900.5 | 3905.2 | 3908.5 | 8 | Sandstone, clear-white, med-coarse gr, very friable, clean, no stain, no fluor |
| 2 | 3900.5 | 3902.2 | 3908.5 | 3910.2 | 8 | Shale, green-maroon, sandy, pyritic |
| 2 | 3902.2 | 3906 | 3910.2 | 3914 | 8 | Sandstone, pale pink, fine-coarse, poorly sorted, friable, no stain |
| 2 | 3906 | 3908.2 | 3914 | 3916.2 | 8 | Sandstone, pink, coarse-pebbly, feldspathic, clay matrix, no stain |
| 2 | 3908.2 | 3909 | 3916.2 | 3917 | 8 | Sandstone, pale pink, med-coarse, subangular, friable, no stain |

**Sheet: Samples**

| Bag marked, from (ft) | Bag marked, to (ft) | Depth plotted, from (ft) | Depth plotted, to (ft) | How it was moved | % | Description (Ortiz) | Shows / remarks |
|---|---|---|---|---|---|---|---|
| 3200 | 3210 | 3201 | 3211 | board footage + pipe correction | 65/35 | SH: gy, slty, calc  LS: wh-tan, fxln, foss, scat wh cht |   |
| 3210 | 3220 | 3211 | 3221 | board footage + pipe correction | 80/20 | LS: a/a  SH: gy-gn, blky, sft |   |
| 3220 | 3230 | 3221 | 3231 | board footage + pipe correction | 100 | SH: a/a |   |
| 3230 | 3240 | 3231 | 3241 | board footage + pipe correction | 70/30 | LS: tan-gy, dns, arg  SH: dk gy, fiss, carb i.p. |   |
| 3240 | 3250 | 3241 | 3251 | board footage + pipe correction | 100 | SH: a/a |   |
| 3250 | 3260 | 3251 | 3261 | board footage + pipe correction | 100 | SH: a/a |   |
| 3260 | 3270 | 3261 | 3271 | board footage + pipe correction | 75/25 | LS: crm-wh, fxln, foss, fusl, tite; crm, mxln, foss, sctd pp vug  SH: a/a | NS |
| 3270 | 3280 | 3271 | 3281.6 | board footage + pipe correction | 90/10 | LS: tan, fxln-dns; crm, mxln, foss, sctd pp vug  SH: cvgs | NS |
| 3280 | 3290 | 3281.6 | 3292.8 | board footage + pipe correction | 55/45 | SH: gy, smth, calc  LS: a/a |   |
| 3290 | 3300 | 3292.8 | 3304.1 | board footage + pipe correction | 75/25 | LS: crm-tan, fxln, sl chky  SH: a/a |   |
| 3300 | 3310 | 3304.1 | 3314.6 | board footage + pipe correction | 85/15 | SH: gy-dk gy, fiss  LS: a/a |   |
| 3310 | 3320 | 3314.6 | 3324.6 | board footage + pipe correction | 80/20 | LS: tan, f-mxln, foss  SH: a/a |   |
| 3320 | 3330 | 3324.6 | 3334.6 | board footage + pipe correction | 95/5 | SH: gn-gy, sft, slty  LS: a/a |   |
| 3330 | 3340 | 3334.6 | 3344.6 | board footage + pipe correction | 60/40 | LS: wh-crm, fxln, foss, wh cht  SH: a/a |   |
| 3340 | 3350 | 3344.6 | 3354.6 | board footage + pipe correction | 85/15 | LS: crm, oomoldic i.p., pp-vug por; wh-crm, fxln, foss, wh cht; tan-brn, dns, arg  SH: cvgs | NS |
| 3350 | 3360 | 3354.6 | 3364.6 | board footage + pipe correction | 85/15 | LS: a/a  SH: cvgs |   |
| 3360 | 3370 | 3364.6 | 3374.6 | board footage + pipe correction | 80/20 | SH: gy, blky, calc  LS: tan-brn, dns, arg; tan, fxln, foss |   |
| 3370 | 3380 | 3374.6 | 3384.6 | board footage + pipe correction | 90/10 | LS: a/a  SH: cvgs |   |
| 3380 | 3390 | 3384.6 | 3394.6 | board footage + pipe correction | 95/5 | SH: gy-gn, waxy  LS: a/a |   |
| 3390 | 3400 | 3394.6 | 3404.6 | board footage + pipe correction | 100 | SH: a/a |   |
| 3400 | 3410 | 3404.6 | 3414.6 | board footage + pipe correction | 70/30 | LS: crm-tan, fxln, foss, tite  SH: a/a |   |
| 3410 | 3420 | 3414.6 | 3424.6 | board footage + pipe correction | 95/5 | LS: crm, f-mxln, foss, tr pp por; crm-tan, fxln, foss, tite; tan-gy, dns, v arg at base  SH: cvgs | NS |
| 3420 | 3430 | 3424.6 | 3434.6 | board footage + pipe correction | 90/10 | LS: a/a  SH: cvgs |   |
| 3430 | 3440 | 3434.6 | 3444.6 | board footage + pipe correction | 80/20 | LS: a/a  SH: gy, calc, sft |   |
| 3440 | 3450 | 3444.6 | 3454.6 | board footage + pipe correction | 100 | SH: gy, calc, sft; blk, fiss, carb, gas blbs |   |
| 3450 | 3460 | 3454.6 | 3464.6 | board footage + pipe correction | 95/5 | SH: gy, blky; blk, fiss, carb, gas blbs  LS: wh-crm, fxln, chky i.p. |   |
| 3460 | 3470 | 3464.6 | 3474.6 | board footage + pipe correction | 95/5 | LS: a/a  SH: cvgs |   |
| 3470 | 3480 | 3474.6 | 3484.6 | board footage + pipe correction | 70/30 | SH: gy-gn &amp; red-brn, sft, slty  LS: a/a |   |
| 3480 | 3490 | 3484.6 | 3494.6 | board footage + pipe correction | 100 | SH: a/a |   |
| 3490 | 3500 | 3494.6 | 3504.6 | board footage + pipe correction | 60/40 | LS: crm-wh, fxln, foss, tite  SH: a/a |   |
| 3500 | 3510 | 3504.6 | 3514.6 | board footage + pipe correction | 85/15 | LS: crm, ool, pp por; tan, dns, scat cht; crm-wh, fxln, foss, tite  SH: cvgs | NS |
| 3510 | 3520 | 3514.6 | 3524.6 | board footage + pipe correction | 95/5 | LS: a/a  SH: cvgs |   |
| 3520 | 3530 | 3524.6 | 3534.6 | board footage + pipe correction | 80/20 | SH: gy-gn, waxy, blky  LS: a/a |   |
| 3530 | 3540 | 3534.6 | 3544.6 | board footage + pipe correction | 70/30 | SH: a/a  LS: crm-tan, fxln, foss |   |
| 3540 | 3550 | 3544.6 | 3554.6 | board footage + pipe correction | 95/5 | LS: crm-tan, fxln, foss; crm, f-mxln, ool i.p., p por; tan, dns, arg  SH: cvgs | NS |
| 3550 | 3560 | 3554.6 | 3564.6 | board footage + pipe correction | 60/40 | LS: a/a  SH: gy, fiss, sl carb |   |
| 3560 | 3570 | 3564.6 | 3574.6 | board footage + pipe correction | 75/25 | SH: a/a  LS: crm, fxln, foss, tite |   |
| 3570 | 3580 | 3574.6 | 3584.6 | board footage + pipe correction | 85/15 | LS: crm-tan, oolc, gd vug &amp; oomoldic por; crm, fxln, foss, tite  SH: cvgs | lt brn stn, gd odor, SFO, flsh yel cut; core 1 3570-3600 |
| 3580 | 3590 | 3584.6 | 3594.6 | board footage + pipe correction | 70/30 | LS: crm, dns, foss; tan, fxln; crm-tan, oolc, gd vug &amp; oomoldic por  SH: gy, calc, sft | tr stn in frac; lt brn stn, gd odor, SFO, flsh yel cut |
| 3590 | 3600 | 3594.6 | 3604.6 | board footage + pipe correction | 85/15 | LS: crm, ool, f pp-vug por; tan, dns, arg; crm, dns, foss  SH: gy-gn, blky | sptd lt stn, f odor, NSFO |
| 3600 | 3610 | 3604.6 | 3614.6 | board footage + pipe correction | 85/15 | SH: a/a  LS: crm-tan, fxln, tite |   |
| 3610 | 3620 | 3614.6 | 3624.6 | board footage + pipe correction | 90/10 | LS: crm-tan, fxln, tite; crm, ool, p-f pp por  SH: cvgs | tr dead stn, NSFO |
| 3620 | 3630 | 3624.6 | 3634.6 | board footage + pipe correction | 90/10 | LS: tan-gy, dns, cht; crm, ool, p-f pp por  SH: cvgs | tr dead stn, NSFO |
| 3630 | 3640 | 3634.6 | 3644.6 | board footage + pipe correction | 50/50 | LS: a/a  SH: gy, blky, calc i.p. |   |
| 3644 | 3650 |   |   | trip cavings, no new hole in returns, not plotted | cvgs | SH: vari-col, lg cvgs, trip gunk. Poor spl | PS after trip |
| 3650 | 3660 |   |   | trip cavings, no new hole in returns, not plotted | cvgs | SH: vari-col, lg cvgs, trip gunk. Poor spl | PS after trip |
| 3660 | 3670 | 3644.6 | 3657.4 | lag applied (unit was at zero lag) | 100 | SH: gy, blky, calc i.p. |   |
| 3670 | 3680 | 3657.4 | 3670.9 | lag applied (unit was at zero lag) | 55/45 | DOL: tan-brn, fxln, suc i.p., tite; brn, f-mxln suc, pp por  SH: a/a | NS |
| 3680 | 3690 | 3670.9 | 3679.4 | lag applied (unit was at zero lag) | 90/10 | DOL: brn, f-mxln suc, pp por; tan, dns, anhy incl  SH: cvgs | NS |
| 3690 | 3700 | 3679.4 | 3684 | lag applied (unit was at zero lag) | 90/10 | DOL: a/a  SH: cvgs | carbide in 3684 |
| 3700 | 3710 | 3684 | 3692.9 | lag applied (unit was at zero lag) | 60/40 | SH: gy, sft; blk, fiss, carb  DOL: a/a |   |
| 3710 | 3720 | 3692.9 | 3710 | lag applied (unit was at zero lag) | 55/45 | LS: crm-wh, ool-oolc, gd vug por; crm, fxln, foss  SH: blk, fiss, carb; gy-gn, waxy | v lt stn, strg odor, gas blbs on brk, bri yel flor, strmg cut |
| 3720 | 3730 | 3710 | 3721.5 | lag applied (unit was at zero lag) | 90/10 | LS: tan, dns, foss, cht; crm-wh, ool-oolc, gd vug por  SH: cvgs | v lt stn, strg odor, gas blbs on brk, bri yel flor, strmg cut |
| 3730 | 3740 | 3721.5 | 3728.6 | lag applied (unit was at zero lag) | 90/10 | LS: tan-gy, dns, arg  SH: cvgs |   |
| 3740 | 3750 | 3728.6 | 3738.4 | lag applied (unit was at zero lag) | 65/35 | SH: gy, calc, blky  LS: tan-gy, dns, arg; gy-tan, arg, dns |   |
| 3750 | 3760 | 3738.4 | 3743.1 | lag applied (unit was at zero lag) | 85/15 | LS: a/a  SH: cvgs |   |
| 3760 | 3770 | 3743.1 | 3761.8 | lag applied (unit was at zero lag) | 90/10 | SH: gy-gn &amp; red-brn, slty  LS: a/a |   |
| 3770 | 3780 | 3761.8 | 3770.3 | lag applied (unit was at zero lag) | 75/25 | LS: tan, fxln, foss, sl chky  SH: a/a |   |
| 3780 | 3790 | 3770.3 | 3779.5 | lag applied (unit was at zero lag) | 85/15 | LS: crm, f-mxln, p intxln por; tan-brn, dns; tan, fxln, foss, sl chky  SH: cvgs | NS |

… (20 more rows in the original file)

**Sheet: Tops**

| Formation | Depth called in (ft) | Called from | Call moved to log depth (ft) | Log pick, depth plotted (ft) | Subsea, KB 2592.3 (ft) | Pick minus moved call (ft) |
|---|---|---|---|---|---|---|
| Topeka | 3261 | drlg time | 3262 | 3262 | -669.7 | 0 |
| Deer Creek | 3334 | drlg time &amp; spls | 3338.6 | 3337.5 | -745.2 | -1.1 |
| Oread | 3401 | drlg time | 3405.6 | 3406.5 | -814.2 | 0.9 |
| Heebner Shale | 3448 | spls, blk sh | 3452.6 | 3451.5 | -859.2 | -1.1 |
| Toronto | 3459 | drlg time &amp; spls | 3463.6 | 3463.5 | -871.2 | -0.1 |
| Lansing (A zone) | 3493 | drlg time | 3497.6 | 3498 | -905.7 | 0.4 |
| B zone | 3537 | drlg time &amp; spls | 3541.6 | 3541 | -948.7 | -0.6 |
| C zone | 3566 | drlg time | 3570.6 | 3572 | -979.7 | 1.4 |
| D zone | 3608 | drlg time | 3612.6 | 3613 | -1020.7 | 0.4 |
| E zone | 3673 | spls | 3662.2 | 3662 | -1069.7 | -0.2 |
| F zone | 3715 | spls | 3701.8 | 3700 | -1107.7 | -1.8 |
| Base Kansas City | 3763 | spls | 3746 | 3745 | -1152.7 | -1 |
| Marmaton | 3772 | spls | 3764 | 3763 | -1170.7 | -1 |
| Cherokee | 3834 | spls, blk sh | 3816.8 | 3816 | -1223.7 | -0.8 |
| Basal Sand | 3891 | core 2 | 3892 | 3892 | -1299.7 | 0 |
| Granite Wash | 3933 | spls | 3924.3 | 3924 | -1331.7 | -0.3 |
| Precambrian | 3943 | spls | 3940.1 | 3940 | -1347.7 | -0.1 |

**Sheet: Lithology**

| Top, depth plotted (ft) | Base, depth plotted (ft) | Rock | Symbol modifier | Description as plotted | Show symbol | Rock type from |
|---|---|---|---|---|---|---|
| 3200 | 3206.5 | Shale |   | gy, slty, calc |   | samples |
| 3206.5 | 3220 | Limestone | cherty | wh-tan, fxln, foss, scat wh cht |   | samples |
| 3220 | 3230.5 | Shale |   | gy-gn, blky, sft |   | samples |
| 3230.5 | 3239 | Limestone | argillaceous | tan-gy, dns, arg |   | samples |
| 3239 | 3262 | Shale |   | dk gy, fiss, carb i.p. |   | samples |
| 3262 | 3269.5 | Limestone |   | crm-wh, fxln, foss, fusl, tite |   | samples |
| 3269.5 | 3275 | Limestone | porous | crm, mxln, foss, sctd pp vug. NS |   | samples |
| 3275 | 3287 | Limestone |   | tan, fxln-dns |   | samples |
| 3287 | 3294 | Shale |   | gy, smth, calc |   | samples |
| 3294 | 3306 | Limestone |   | crm-tan, fxln, sl chky |   | samples |
| 3306 | 3314.5 | Shale |   | gy-dk gy, fiss |   | samples |
| 3314.5 | 3325 | Limestone |   | tan, f-mxln, foss |   | samples |
| 3325 | 3337.5 | Shale |   | gn-gy, sft, slty |   | samples |
| 3337.5 | 3347 | Limestone | cherty | wh-crm, fxln, foss, wh cht |   | samples |
| 3347 | 3353 | Limestone | oolitic / oomoldic | crm, oomoldic i.p., pp-vug por. NS |   | samples |
| 3353 | 3366 | Limestone | argillaceous | tan-brn, dns, arg |   | samples |
| 3366 | 3374 | Shale |   | gy, blky, calc |   | samples |
| 3374 | 3385 | Limestone |   | tan, fxln, foss |   | samples |
| 3385 | 3406.5 | Shale |   | gy-gn, waxy |   | samples |
| 3406.5 | 3418 | Limestone |   | crm-tan, fxln, foss, tite |   | samples |
| 3418 | 3424 | Limestone | porous | crm, f-mxln, foss, tr pp por. NS |   | samples |
| 3424 | 3444 | Limestone | argillaceous | tan-gy, dns, v arg at base |   | samples |
| 3444 | 3451.5 | Shale |   | gy, calc, sft |   | samples |
| 3451.5 | 3458.5 | Black shale |   | blk, fiss, carb, gas blbs |   | samples |
| 3458.5 | 3463.5 | Shale |   | gy, blky |   | samples |
| 3463.5 | 3478 | Limestone |   | wh-crm, fxln, chky i.p. |   | samples |
| 3478 | 3498 | Shale |   | gy-gn &amp; red-brn, sft, slty |   | samples |
| 3498 | 3505 | Limestone |   | crm-wh, fxln, foss, tite |   | samples |
| 3505 | 3512 | Limestone | oolitic / oomoldic | crm, ool, pp por. NS |   | samples |
| 3512 | 3527 | Limestone | cherty | tan, dns, scat cht |   | samples |
| 3527 | 3541 | Shale |   | gy-gn, waxy, blky |   | samples |
| 3541 | 3549 | Limestone |   | crm-tan, fxln, foss |   | samples |
| 3549 | 3554 | Limestone | oolitic / oomoldic | crm, f-mxln, ool i.p., p por. NS |   | samples |
| 3554 | 3561 | Limestone | argillaceous | tan, dns, arg |   | samples |
| 3561 | 3572 | Shale |   | gy, fiss, sl carb |   | samples |
| 3572 | 3577 | Limestone |   | buff, fxln, foss, tite |   | core |
| 3577 | 3586.5 | Limestone | oolitic / oomoldic | buff-lt brn, ool w/ leached ooids, open vugs to 1/8 in, even lt brn stn, gd odor, bri yel fluor, SFO, flsh yel cut. Core (9 plugs): por 10.9-16.3%, k 5.6-98.5 md | oil | core |
| 3586.5 | 3588.5 | Limestone |   | tan, fxln, stn on hairline fracs only | spotted or trace stain | core |
| 3588.5 | 3590.5 | Shale |   | gy, calc, sft |   | core |
| 3590.5 | 3597 | Limestone |   | crm, dns, brachs &amp; crin; vert frac |   | core |
| 3597 | 3601 | Limestone | oolitic / oomoldic | crm, ool, pp &amp; few sm vugs, sptd lt stn, f odor, NSFO. Core (5 plugs): por 5.2-10.1%, k 0.18-4.9 md | spotted or trace stain | core |
| 3601 | 3604 | Limestone | argillaceous | tan-gy, dns, arg |   | core |
| 3604 | 3613 | Shale |   | gy-gn, blky |   | samples |
| 3613 | 3622 | Limestone |   | crm-tan, fxln, tite |   | samples |
| 3622 | 3628 | Limestone | oolitic / oomoldic | crm, ool, p-f pp por, tr dead stn, NSFO | spotted or trace stain | samples |
| 3628 | 3640 | Limestone | cherty | tan-gy, dns, cht |   | samples |
| 3640 | 3662 | Shale |   | gy, blky, calc i.p. (first returns after DST 1 were trip cavings) |   | samples |
| 3662 | 3666.5 | Dolomite |   | tan-brn, fxln, suc i.p., tite |   | samples |
| 3666.5 | 3676 | Dolomite | porous | brn, f-mxln suc, pp por. NS |   | samples |
| 3676 | 3688 | Dolomite | anhydrite inclusions | tan, dns, anhy incl |   | samples |
| 3688 | 3692 | Shale |   | gy, sft |   | samples |
| 3692 | 3697 | Black shale |   | blk, fiss, carb. Hole washed to 13.6 in |   | samples |
| 3697 | 3700 | Shale |   | gy-gn, waxy |   | samples |
| 3700 | 3702.5 | Limestone |   | crm, fxln, foss |   | samples |
| 3702.5 | 3712.5 | Limestone | oolitic / oomoldic | crm-wh, ool-oolc, gd vug por, v lt stn, strg odor, gas blbs on brk, bri yel flor, strmg cut. Gas 105 u. NOT TESTED | gas; spotted or trace stain | samples |
| 3712.5 | 3721 | Limestone | cherty | tan, dns, foss, cht |   | samples |
| 3721 | 3731 | Limestone | argillaceous | tan-gy, dns, arg |   | samples |
| 3731 | 3737 | Shale |   | gy, calc, blky |   | samples |
| 3737 | 3745 | Limestone | argillaceous | gy-tan, arg, dns |   | samples |

… (22 more rows in the original file)

**Sheet: DSTs**

| DST | Formation (tester) | Depth in, from (ft) | Depth in, to (ft) | Depth plotted, from (ft) | Depth plotted, to (ft) | Shift (ft) | Depth reference on ticket | Date | Flow / shut-in times (min) | Initial hydro (psig) | Initial flow (psig) | Initial shut-in (psig) | Final flow (psig) | Final shut-in (psig) | Final hydro (psig) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Lansing-KC "D" | 3613 | 3643.55 | 3614 | 3644.55 | 1 | KB, strapped (SLM 11/25/26) | 11/25-26/26 | 30-45-45-90 | 1741 | 14-18 | 472 | 18-23 | 431 | 1736 |
| 2 | Basal Sand | 3888 | 3916 | 3889 | 3917 | 1 | KB, driller | 11/27-28/26 | 30-60-60-120 | 1868 | 96-318 | 1171 | 324-602 | 1166 | 1859 |
| 3 | Lansing-KC "C" | 3574 | 3602 | 3574 | 3602 | 0 | KB, set on density-neutron log | 11/29-30/26 | 30-60-60-120 | 1722 | 38-97 | 904 | 101-176 | 887 | 1715 |

… (more columns in the original file)

**Sheet: Crossover**

| Top, depth plotted (ft) | Base, depth plotted (ft) | Reading | Shading on sheet | Density por, limestone, avg (%) | Neutron por, limestone, avg (%) | Largest separation (p.u.) | Density por, sandstone 2.65, avg (%) | PE avg | Caliper max (in) | Density correction max (g/cc) | Deep resistivity avg (ohm-m) | Why |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3692.5 | 3696 | BAD HOLE | gray diagonal | 33.3 | 27.9 | 6.9 |   | 2.18 | 13.6 | 0.198 | 7.3 | Black shale washed out to 13.6 in, density correction to 0.20 g/cc. Density is reading mud. |
| 3702.5 | 3712.5 | GAS EFFECT | red | 16.5 | 7.8 | 11.6 |   | 4.76 | 7.9 | 0.013 | 86.3 | Limestone by photoelectric curve and samples, hole in gauge, so limestone scale is right and the crossover is real. Lagged total gas 105 u and the F zone sample show fall in the same footage. |
| 3841 | 3856.5 | BAD HOLE | gray diagonal | 38 | 32 | 8 |   | 2.04 | 15.2 | 0.272 | 4.2 | Shale washed out to 15.2 in, density correction to 0.27 g/cc. Density is reading mud. |
| 3892.5 | 3895 | SAND ON LIMESTONE SCALE | dots | 17.5 | 13 | 6.4 | 14.5 | 1.96 | 7.8 | 0.008 | 2.2 | Basal Sand. Quartz sand plotted on limestone scale crosses over with water in it. On sandstone scale density reads 14-19% and neutron (plus about 4 units) about the same, close to core porosity. DST 2 made 1,310 ft of salt water, no oil or gas. |
| 3897 | 3908 | SAND ON LIMESTONE SCALE | dots | 22.2 | 15.8 | 8.5 | 19.4 | 1.87 | 7.9 | 0.017 | 1.4 | Basal Sand, as above. Deep resistivity 1.4 ohm-m, core water saturation 78-89%. |
| 3910.5 | 3923.5 | SAND ON LIMESTONE SCALE | dots | 18.6 | 11.9 | 7.7 | 15.6 | 1.94 | 7.8 | 0.013 | 1.8 | Basal Sand, as above. Deep resistivity 1.8 ohm-m. |
| 3924 | 3969 | GRANITIC ROCK ON LIMESTONE SCALE | dots | 5.8 | 3.2 | 3.9 |   | 2.79 | 8.1 | 0.02 | 390.2 | Granite wash and granite. Quartz-feldspar rock, not limestone. Neutron first reading at 3969. |

## LH1-22\_composite\_log.pdf

[Open the file](output/LH1-22_composite_log.pdf) · PDF, 528 KB

```
GR 150-300
GAS
BAD HOLE
BAD HOLE
SAND, WET
NOT GAS
MATRIX, NOT GAS
dens off scale, to 40%
first rdg GR 3957
first rdg SP 3980.5, cal 3979.5
first rdg 3974.5
SFL 3980.5
first rdg neut 3969
first rdg dens, PE 3979.5
10-20 min/ft
TG 64
TG 78
TG 145
CARBIDE 175
TG 86
TG 71
105 u
core head
core head
A
A
A
3200
−607.7
3210
3220
3230
3240
3250
−657.7
3260
3270
3280
3290
3300
−707.7
3310
3320
3330
3340
3350
−757.7
3360
3370
3380
3390
3400
−807.7
3410
3420
3430
3440
3450
−857.7
3460
3470
3480
3490
3500
−907.7
3510
3520
3530
3540
3550
−957.7
3560
3570
3580
3590
3600
−1,007.7
3610
3620
3630
3640
3650
−1,057.7
3660
3670
3680
3690
3700
−1,107.7
3710
3720
3730
3740
3750
−1,157.7
3760
3770
3780
3790
3800
−1,207.7
3810
3820
3830
3840
3850
−1,257.7
3860
3870
3880
3890
3900
−1,307.7
3910
3920
3930
3940
3950
−1,357.7
3960
3970
3980
C1
C2
1
DST
2
DST
3
DST
3200-3206.5 SH: gy, slty, calc
3206.5-3220 LS: wh-tan, fxln, foss, scat wh cht
3220-3230.5 SH: gy-gn, blky, sft
3230.5-3239 LS: tan-gy, dns, arg
3239-3262 SH: dk gy, fiss, carb i.p.
TOPEKA 3262  (−669.7)
called 3261
3262-3269.5 LS: crm-wh, fxln, foss, fusl, tite
3269.5-3275 LS: crm, mxln, foss, sctd pp vug. NS
3275-3287 LS: tan, fxln-dns
3287-3294 SH: gy, smth, calc
3294-3306 LS: crm-tan, fxln, sl chky
3306-3314.5 SH: gy-dk gy, fiss
3314.5-3325 LS: tan, f-mxln, foss
3325-3337.5 SH: gn-gy, sft, slty
DEER CREEK 3337.5  (−745.2)
called 3334
3337.5-3347 LS: wh-crm, fxln, foss, wh cht
3347-3353 LS: crm, oomoldic i.p., pp-vug por. NS
3353-3366 LS: tan-brn, dns, arg
3366-3374 SH: gy, blky, calc
3374-3385 LS: tan, fxln, foss
3385-3406.5 SH: gy-gn, waxy
OREAD 3406.5  (−814.2)
called 3401
3406.5-3418 LS: crm-tan, fxln, foss, tite
3418-3424 LS: crm, f-mxln, foss, tr pp por. NS
3424-3444 LS: tan-gy, dns, v arg at base
3444-3451.5 SH: gy, calc, sft
HEEBNER SHALE 3451.5  (−859.2)
called 3448
3451.5-3458.5 SH: blk, fiss, carb, gas blbs
3458.5-3463.5 SH: gy, blky
TORONTO 3463.5  (−871.2)
called 3459
3463.5-3478 LS: wh-crm, fxln, chky i.p.
3478-3498 SH: gy-gn & red-brn, sft, slty
LANSING (A ZONE) 3498  (−905.7)
called 3493
3498-3505 LS: crm-wh, fxln, foss, tite
3505-3512 LS: crm, ool, pp por. NS
3512-3527 LS: tan, dns, scat cht
3527-3541 SH: gy-gn, waxy, blky
B ZONE 3541  (−948.7)
called 3537
3541-3549 LS: crm-tan, fxln, foss
3549-3554 LS: crm, f-mxln, ool i.p., p por. NS
3554-3561 LS: tan, dns, arg
3561-3572 SH: gy, fiss, sl carb
C ZONE 3572  (−979.7)
called 3566
3572-3577 LS: buff, fxln, foss, tite
CORE 1 cut 3574.5-3604.5 (driller 3570-3600), rec 29.5 ft
3577-3586.5 LS: buff-lt brn, ool w/ leached ooids, open vugs to
1/8 in, even lt brn stn, gd odor, bri yel fluor, SFO, flsh yel cut.
Core (9 plugs): por 10.9-16.3%, k 5.6-98.5 md
3586.5-3588.5 LS: tan, fxln, stn on hairline fracs only
3588.5-3590.5 SH: gy, calc, sft
3590.5-3597 LS: crm, dns, brachs & crin; vert frac
3597-3601 LS: crm, ool, pp & few sm vugs, sptd lt stn, f odor,
NSFO. Core (5 plugs): por 5.2-10.1%, k 0.18-4.9 md
3601-3604 LS: tan-gy, dns, arg
DST 3 3574-3602 (C zone) 30-60-60-120
60 ft gas in pipe, 395 ft gassy oil 37 API, 62 ft oil-cut mud (30%
oil). No water
FP 38-97, 101-176; SIP 904/887 psig
3604-3613 SH: gy-gn, blky
D ZONE 3613  (−1,020.7)
called 3608
3613-3622 LS: crm-tan, fxln, tite
3622-3628 LS: crm, ool, p-f pp por, tr dead stn, NSFO
3628-3640 LS: tan-gy, dns, cht
DST 1 3614-3644.5 (D zone) 30-45-45-90
15 ft mud, no show of oil. Weak blow died in 11 min
FP 14-18, 18-23; SIP 472/431 psig
3640-3662 SH: gy, blky, calc i.p. (first returns after DST 1 were
trip cavings)
E ZONE 3662  (−1,069.7)
called 3673
3662-3666.5 DOL: tan-brn, fxln, suc i.p., tite
3666.5-3676 DOL: brn, f-mxln suc, pp por. NS
3676-3688 DOL: tan, dns, anhy incl
3688-3692 SH: gy, sft
3692-3697 SH: blk, fiss, carb. Hole washed to 13.6 in
3697-3700 SH: gy-gn, waxy
F ZONE 3700  (−1,107.7)
called 3715
3700-3702.5 LS: crm, fxln, foss
3702.5-3712.5 LS: crm-wh, ool-oolc, gd vug por, v lt stn, strg
odor, gas blbs on brk, bri yel flor, strmg cut. Gas 105 u. NOT
TESTED
3712.5-3721 LS: tan, dns, foss, cht
Crossover 3702.5-3712.5 is gas effect: limestone, hole in
gauge. Show was bagged at 3710-3730 and charted at
3716-3720 (no lag)
3721-3731 LS: tan-gy, dns, arg
3731-3737 SH: gy, calc, blky
3737-3745 LS: gy-tan, arg, dns
BASE KANSAS CITY 3745  (−1,152.7)
called 3763
3745-3763 SH: gy-gn & red-brn, slty
MARMATON 3763  (−1,170.7)
called 3772
3763-3770.5 LS: tan, fxln, foss, sl chky
3770.5-3776 LS: crm, f-mxln, p intxln por. NS
3776-3788 LS: tan-brn, dns
3788-3795.5 SH: gy-gn, smth
3795.5-3804 LS: brn, dns, foss
3804-3816 SH: gy, slty, calc
CHEROKEE 3816  (−1,223.7)
called 3834
3816-3822 SH: blk, fiss, carb, pyr
3822-3832 SH: dk gy, fiss, carb i.p.
3832-3841 LS: brn, dns, arg
3841-3870 SH: gy-dk gy, sft, sloughing; vari-col, gn, mar at base.
Hole washed to 15.2 in at 3841-3857, porosity curves no good
there
3870-3877 LS: tan-gy, sdy, dns
3877-3892 SH: gn-gy & mar, mott, sdy toward base
CORE 2 cut 3887-3917 (driller 3886-3916), rec 23 ft
BASAL SAND 3892  (−1,299.7)
called 3891
3892-3895.5 SS: lt gy, f-mgr, sbrd, partly cmt, specks dead oil
top 6 in, no odor, no cut
3895.5-3896.5 SH: gn, waxy, sd grains
3896.5-3908.5 SS: clr-wh, m-cgr, v fri, clean, no stn. 7 ft lost
3898.2-3905.2
3908.5-3910.2 SH: gn-mar, sdy, pyr
3910.2-3914 SS: pale pnk, f-cgr, p srtd, fri, no stn
3914-3916.2 SS: pnk, cgr-pbly, feld, cly mtx, no stn
3916.2-3924 SS: clr-pnk, m-cgr, sbang, fri. NS
DST 2 3889-3917 (Basal Sand) 30-60-60-120
1,310 ft SALT WATER, no oil or gas. Rw 0.061 @ 121 F
FP 96-318, 324-602; SIP 1171/1166 psig
GRANITE WASH 3924  (−1,331.7)
called 3933
3924-3940 GRW: ark, pnk feld, qtz, bio, cly mtx. NS
Basal Sand crossover is sand on limestone scale, not gas. Core
por 11.9-20.5%, core Sw 78-90%, deep res 1-2 ohm-m
PRECAMBRIAN 3940  (−1,347.7)
called 3943
3940-3986 GRAN: pnk-red, cxln, qtz, feld, bio, fresh. NS
RTD 3986 driller. LTD 3985. 5-1/2 in. casing set at 3983
1 CORRELATION
2 DEPTH
3 DRILLING
4 LITHOLOGY
5 RESISTIVITY
6 POROSITY
7 REMARKS
Gamma ray, API (over 150 wraps)
0
150
Spontaneous potential, mV (10/div)
−80
20
Caliper, in.
6
16
Bit size 7-7/8 in.
6
16
Drilling time, min/ft
0
10
Total gas, units
0
100
Time over 10 wraps, dashed
(10-20). TG = trip gas,
not formation gas
Deep induction, ohm-m
0.2
2000
Medium induction, ohm-m
0.2
2000
Shallow focused, ohm-m
0.2
2000
Decades at 2, 20, 200
Density porosity, % limestone
30
−10
Neutron porosity, % limestone
30
−10
Photoelectric, b/e
0
10
Core plug porosity, %
30
−10
MD from KB 2592.3
subsea below it
every 50 ft
Core | DST
Beds from
logs, rock
from samples
and core
Tops with log depth and (subsea). "called" = depth as called on location.
Descriptions carry the log depth range they belong to, in case
the text has slid to make room. Abbreviations as Ortiz uses them.
Tops, descriptions: K. Ortiz. Core: G. Welch.
DST pressures in psig, times in minutes.
1 CORRELATION
2 DEPTH
3 DRILLING
4 LITHOLOGY
5 RESISTIVITY
6 POROSITY
7 REMARKS
Gamma ray, API (over 150 wraps)
0
150
Spontaneous potential, mV (10/div)
−80
20
Caliper, in.
6
16
Bit size 7-7/8 in.
6
16
Drilling time, min/ft
0
10
Total gas, units
0
100
Time over 10 wraps, dashed
(10-20). TG = trip gas,
not formation gas
Deep induction, ohm-m
0.2
2000
Medium induction, ohm-m
0.2
2000
Shallow focused, ohm-m
0.2
2000
Decades at 2, 20, 200
Density porosity, % limestone
30
−10
Neutron porosity, % limestone
30
−10
Photoelectric, b/e
0
10
Core plug porosity, %
30
−10
MD from KB 2592.3
subsea below it
every 50 ft
Core | DST
Beds from
logs, rock
from samples
and core
Tops with log depth and (subsea). "called" = depth as called on location.
Descriptions carry the log depth range they belong to, in case
the text has slid to make room. Abbreviations as Ortiz uses them.
Tops, descriptions: K. Ortiz. Core: G. Welch.
DST pressures in psig, times in minutes.
Driftwood Creek Petroleum LLC   Lindqvist-Haas 1-22   API 26-145-23187   Composite log 3200 ft to TD   5 in. = 100 ft
All depths are density-neutron gamma ray depths from KB 2592.3 ft. Perforating depths should be tied to that gamma ray.
DRIFTWOOD CREEK PETROLEUM LLC
COMPOSITE LOG
Lindqvist-Haas 1-22
3200 ft to TD      5 in. = 100 ft
Red Willow County, Nebraska      API 26-145-23187
Location
1,770 ft FSL, 1,980 ft FWL, Sec 22-T2N-R30W, 6th P.M. (as drilled)
Mud
Chemical gel, 9.2 lb/gal, vis 51, fluid loss 8.8 cc
Elevations
GL 2581.3 ft, KB 2592.3 ft (NAVD 88). Survey of 11/16/26, KB 11 ft above ground
Resistivity
Rm 0.92, Rmf 0.69, Rmc 1.24 ohm-m, all @ 58 F
Log headers and DST tickets show GL 2588 / KB 2599, the old stake. Not used here
Max temp
121 F
Depths from
KB, density-neutron gamma ray. Subsea = 2592.3 minus depth
Contractor
Republican Valley Drilling Co., Rig 4 (E. Thibodeaux)
Dates
Spud 11/18/26. RTD 11/28/26. Logged 11/29/26. Rig released 12/1/26
Logged by
Loup Valley Wireline & Core, D. Rivera. Gas unit 7
Total depths
Driller 3986. Logger 3985 (density-neutron), 3983 (DIL as recorded)
Sat the well
K. Ortiz, McCook
Casing
8-5/8 in. 24# at 352 w/ 225 sx. 5-1/2 in. 15.5# at 3983 w/ 175 sx
Core lab
Loup Valley, Grand Island, file LVC-26-0418 (G. Welch)
Hole
12-1/4 in. to 352, 7-7/8 in. to TD
Drill stem tests
Sandhills Formation Testing, A. Thompson
HOW EACH PIECE WAS PUT ON DEPTH
Source
Came in on
Moved
Why
Density-neutron run
Its own depth
0
House reference.
DIL run (R, SP)
Its own depth
+2.5 ft
Gamma rays match at +2.5 from top to bottom.
Drilling time, gas, samples, core 1: 3200 to 3275
Driller’s board
+1.0 ft
Pipe against wireline. Drilling time matches gamma ray.
   same, 3275 to 3304
Driller’s board
+1.0 to +4.55 ft
Joint 87 was booked 28.05 ft and strapped 31.60. Error of 3.55 ft spread over that joint.
   same, 3304 to 3640, with core 1
Driller’s board
+4.55 ft
3.55 ft pipe error plus 1.0. Core 1 gamma ray matches at +4.5.
Drilling time and core 2, below 3644
Board, strap corrected
+1.0 ft
Board was corrected to the strap before drilling ahead.
Core 2 below the break (lab 3897.2)
Lab layout
+8.0 ft
Gamma ray puts the 7 ft of lost core at the broken sand, log 3898.2-3905.2, not at the base.
Gas and samples below 3644
Unit depth, zero lag
3 to 26 ft up
Unit was restarted with lag at 0. Moved back 2,351 to 2,591 strokes (carbide check), then +1.0.
DST 1 and DST 2
Strapped / driller’s KB
+1.0 ft
Run after the strap.
DST 3
Density-neutron log
0
Tool was set on the log.
READING THE SHEET
Red is used once, on the F zone (3702.5-3712.5).
It is the only density-neutron crossover that means gas: limestone, hole in gauge, 105
units of lagged gas and a good sample show in the same 10 ft. It has not been tested.
The Basal Sand crossover is dotted, not red.
The logs are scaled for limestone, and a quartz sand crosses over on that scale when it is
full of water. DST 2 recovered 1,310 ft of salt water there, with no oil or gas. Granite wash
and granite cross over for the same reason.
Washed-out shale is hatched gray (3692.5-3696, 3841-3856.5).
The density tool was reading mud.
Trip gas and carbide are flagged, not drawn in the gas curve.
Chart readings of 145, 175, 86 and 71 units are trip gas or the carbide check. The 105-unit
reading is formation gas from the F zone.
LEGEND
Shale
Black shale
Limestone
Limestone, oolitic / oomoldic
Limestone (or dolomite),
pinpoint or vuggy porosity
Limestone, argillaceous
Limestone, cherty
Limestone, sandy
Dolomite
A
Dolomite, anhydrite
Sandstone
Sandstone, feldspathic,
pebbly
Granite wash
Granite
Oil show
Spotted or trace stain (text says if dead)
Gas show
Cored: recovered / lost
1
Drill stem test interval and number
Crossover, gas effect (red, black hatch)
Crossover, sand or granite on limestone scale
Crossover, washed-out hole
Core plug porosity (permeability in remarks)
Cut with core head, not comparable with bit time
Crossovers of 1 porosity unit or less are left unshaded.
Tool readings stop at first reading above TD.
```

## LH1-22\_cover\_note\_Bradley.docx

[Open the file](output/LH1-22_cover_note_Bradley.docx) · Word document, 38 KB

December 11, 2026

**To:** Miguel Bradley

**From:** Mei Matthews, Loup Valley Wireline & Core, for Driftwood Creek Petroleum

**Re:** Lindqvist-Haas 1-22, Red Willow County, Nebraska: composite log

Miguel,

Here is the composite log for the December 17 meeting in McCook, where the perforations get picked. It puts everything measured on the well from 3,200 ft to total depth on one strip. Pipe is set to bottom, so every zone below can be reached. The sheet leaves two to talk about, the C and the F, and takes the Basal Sand off the list.

[TABLE]

The other porous limestones and the E zone dolomite had no show in the samples.

**The red shading.** Where the density and neutron curves cross over in limestone, it usually means gas. Only the F zone earns that, so it is the only red on the sheet. The Basal Sand crosses over too, and more eye-catchingly because it is thicker, but the logs are scaled for limestone and a sandstone crosses over on that scale even when it is full of water. Test 2 settled it. It is dotted instead.

**Where the F zone show went.** After Test 1 our gas unit was restarted without its lag, the allowance for the time cuttings take to reach surface. From there down, gas and samples were logged too deep. The F zone show was charted at 3716-3720, in tight rock below the zone. With the lag put back it lands on the porosity. The larger gas readings on the old chart, 145 and 175 units, were trip gas and the carbide check used to measure lag.

**How the depths were set.** Everything is moved to the gamma ray on the density-neutron log. The largest fix was pipe: one joint was recorded 3.55 ft short, so from about 3,300 to 3,640 ft the driller’s depths, and the first core with them, read about 4.5 ft shallow. Shooting the upper C bench from those would put about half the shots above the pay. Perforating depths should come from this sheet and be tied to that gamma ray. In the second core, the 7 ft of lost sand is shown where the core broke, not at the bottom.

**Elevation.** The well was moved 210 ft south of its first stake. The subsea depths use the surveyed elevation, kelly bushing 2,592.3 ft, so they are 6.7 ft lower than any worked from the log headings or test tickets, which still show 2,599.

The Excel file is for your engineer. It has every plotted value with the depth it came in on beside the depth it was plotted at.

Mei Matthews
