# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CT-30\_charger\_calculations.xlsx

[Open the file](output/CT-30_charger_calculations.xlsx) · Excel workbook, 280 KB

**Sheet: Summary**

| CT-30 charger screening: calculation workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Goes with the report "CT-30 Charger Screening Report", 17 April 2026. Method: ES-014 rev C. All figures per cart of 30 bays. |   |   |   |   |   |   |
|   | Option A | Option B | Option C | Option D | Option E | Comes from |
|   | Current 45 W adapter | Value 65 W adapter | GaN 65 W adapter | 6-port GaN charger | 48 V bus |   |
| Meets ES-014 Required? | pass | FAIL | pass | pass | no limit | Limits, rows 23-27 |
| Meets ES-014 Target? | FAIL | FAIL | pass | pass | FAIL | Limits, rows 23-27 |
| Average active efficiency | 0.8837 | 0.8728 | 0.9156 | 0.9225 | 0.8961 | Limits, column E |
| Hottest surface, C | 68.5 | 73 | 66 | 70.5 | 64 | Limits, rows 23-27 |
| Cart current, all bays on, A | 18.531 | 19.0456 | 18.4232 | 10.3636 | 10.5665 | Outlet current, row 12 |
| Whole cart at once on a 15 A outlet? | no | no | no | yes | yes | Outlet current, row 14 |
| Energy at the wall, kWh per year | 384.974 | 406.27 | 370.241 | 351.373 | 418.262 | Year energy, row 19 |
| Losses, kWh per year | 78.0424 | 99.3382 | 63.3088 | 44.4412 | 111.33 | Year energy, row 24 |
| Saved against today's cart, kWh per year | 0 | -21.2958 | 14.7335 | 33.6012 | -33.2876 | Year energy, row 27 |
| Saved against today's cart, % | 0 | -0.0553 | 0.0383 | 0.0873 | -0.0865 | Year energy, row 28 |
| Saved on the electric bill, \$ per year | 0 | -2.2999 | 1.5912 | 3.6289 | -3.5951 | Year energy, row 33 |
| Our cost per cart, \$ | 467.5 | 397 | 593.5 | 545 | 640 | Cost, row 7 |
| Cost change from today's cart, \$ | 0 | -70.5 | 126 | 77.5 | 172.5 | Cost, row 8 |
| Simple payback, years | baseline | n/a | 79.1844 | 21.3562 | never | Cost, row 10. Service life is 8 years |
| Recommended: option D, Harwick HM6-300, five per cart, no CC-2 sequencer. |   |   |   |   |   |   |
| All checks OK? | yes |   |   |   |   |   |
| Follow a report number back to a reading |   |   |   |   |   |   |
| Example: option D uses 351.4 kWh a year. Year energy E19 adds the four parts of the year and the sequencer, if any. The school-night part comes from Year energy E7, the sum of Dock log column N. |   |   |   |   |   |   |
| Each Dock log row takes the logged watts (column E), finds the stretch of the sweep it falls in (column S) and reads the wall watts off the curve in Sweep means. |   |   |   |   |   |   |
| Each Sweep means row averages Edward's good runs in Bench data, which has the same row and column numbers as the Sweeps tab in his file. |   |   |   |   |   |   |
| Colours: blue numbers are typed in from source files. Black numbers are formulas. Yellow cells are results quoted in the report. |   |   |   |   |   |   |
| Tabs |   |   |   |   |   |   |
| Inputs | Peggy's usage figures, Henry's quotes, ES-014 limits, Edward's cabinet temperatures |   |   |   |   |   |
| Bench data | Edward's sweeps plus output watts and efficiency |   |   |   |   |   |
| Sweep means | Average curve for each option |   |   |   |   |   |
| 48V chain | Option E bulk supply and modules combined, with efficiency chart |   |   |   |   |   |
| Limits | Pass or fail against ES-014 sections 4 and 5.2 |   |   |   |   |   |
| Dock log | CB07 log with wall power for every option, minute by minute |   |   |   |   |   |
| Outlet current | 12 A check, and how much laptop power option D can take |   |   |   |   |   |
| Year energy | Yearly kWh, losses, savings |   |   |   |   |   |
| Cost | Cost per cart, payback, price targets |   |   |   |   |   |
| What-if | How far the saving moves with use and measurement |   |   |   |   |   |
| Checks | Cross-checks on the workbook |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Blue = typed in from the source files, unchanged. Everything else in this workbook is a formula. |   |   |   |   |   |   |   |
| Typical year (CT30\_usage\_and\_costs.xlsx, Usage tab) |   |   |   |   |   |   |   |
| Day type | Days per year | Hours docked | Hours empty |   |   |   |   |
| School day | 178 | 16 | 8 |   |   |   | Usage!B5:D5 |
| Weekend or break, laptops in cart | 97 | 24 | 0 |   |   |   | Usage!B6:D6 |
| Summer, cart empty | 90 | 0 | 24 |   |   |   | Usage!B7:D7 |
| Total days | 365 |   |   |   |   |   |   |
| Other figures |   |   |   |   |   |   |   |
| Laptops (bays) per cart | 30 |   |   |   |   |   | Usage!B11 |
| Electric rate, \$ per kWh | 0.108 |   |   |   |   |   | Usage!B12 |
| Service life quoted, years | 8 |   |   |   |   |   | Usage!B13 |
| CT-30 shipments in 2025, carts | 1140 |   |   |   |   |   | Usage!B14 |
| CC-2 sequencer draw, W, whenever plugged in | 1.8 |   |   |   |   |   | Bench notes, note 8 |
| Quoted cost per piece at 5,000 bays/yr (Costs tab, H. Castillo, 8 Apr 2026) |   |   |   |   |   |   |   |
| Item | Option | Qty per cart | Unit cost | Lead time, wk | Bays per unit | Quote ref |   |
| TA45-20C adapter | A | 30 | 14.2 | 6 | 1 | PO 48817 | Costs row 4 |
| K65V adapter | B | 30 | 11.85 | 9 | 1 | KQ-2291 | Costs row 5 |
| GX65 GaN adapter | C | 30 | 18.4 | 8 | 1 | VT26-0417 | Costs row 6 |
| HM6-300 6-port charger | D | 5 | 109 | 10 | 6 | H-70356 | Costs row 7 |
| PB1500-48 bulk supply | E | 1 | 298 | 14 | 30 | SP-10982 | Costs row 8 |
| DP45 bay module | E | 30 | 11.4 | 12 | 1 | L-5530 | Costs row 9 |
| CC-2 two-bank sequencer | any | 1 | 41.5 | - | - | std cost 2026 | Costs row 10, only if the cart needs two banks |
| Nameplate output, W (Units tab) |   |   |   |   |   |   |   |
| Option A | 45 |   |   |   |   |   |   |
| Option B | 65 |   |   |   |   |   |   |
| Option C | 65 |   |   |   |   |   |   |
| Option D | 300 |   |   |   |   |   |   |
| Option E (bay module) | 45 |   |   |   |   |   |   |
| ES-014 rev C limits |   |   |   |   |   |   |   |
| Limit | Required | Target |   |   |   |   |   |
| 4.1 Average active efficiency, over 49 W to 250 W | 0.88 | 0.89 |   |   |   |   |   |
| 4.1 10% efficiency, over 49 W | none | 0.79 |   |   |   |   |   |
| 4.1 No-load power, over 49 W, W | 0.21 | 0.15 |   |   |   |   |   |
| 4.2 Average active efficiency, multi-port | 0.86 | 0.89 |   |   |   |   |   |
| 4.2 10% efficiency, multi-port | none | 0.79 |   |   |   |   |   |
| 4.2 No-load power per charger, W | 0.3 | 0.3 |   |   |   |   |   |
| 4.3 Average active efficiency, whole chain | none | 0.89 |   |   |   |   |   |
| 4.3 10% efficiency, whole chain | none | 0.79 |   |   |   |   |   |
| 4.3 No-load power per bay, whole cart, W | none | 0.15 |   |   |   |   |   |
| 4.1 No-load power, up to 49 W, W | 0.1 | 0.075 |   |   |   |   |   |
| 4.1 up to 49 W: efficiency limits are formulas of nameplate watts and are worked out on the Limits tab. |   |   |   |   |   |   |   |
| 5.1 Outlet limit, A continuous at 115 V | 12 |   |   |   |   |   |   |
| 5.2 Surface temperature limit, C | 75 |   |   |   |   |   |   |
| Cabinet temperature check, 9 Apr 2026 (Cabinet temps tab) |   |   |   |   |   |   |   |
| Option | Hottest surface, C | Where, and remarks |   |   |   |   |   |
| Option A | 68.5 | Adapter top, mid shelf |   |   |   |   |   |
| Option B | 73 | Adapter top, mid shelf. Warm smell first hour, gone after |   |   |   |   |   |
| Option C | 66 | Adapter face by AC pins |   |   |   |   |   |
| Option D | 70.5 | Case top, over PFC stage. Needs the 1/2 in. standoff shown in maker instructions; tested with it |   |   |   |   |   |
| Option E | 64 | Bulk supply case near fan outlet. Fan audible; bay modules 58 max |   |   |   |   |   |

**Sheet: Bench data**

| Run | Date | Option | Sample | Load % of nameplate | Vin (V) | Iin (A) | Pin (W) | PF | THD-I (%) | Vout (V) | Iout (A) | Status | Pout (W) | Efficiency | Used? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-03-30 | A | A-1 | 100 | 115.03 | 0.7468 | 50.313 | 0.586 | 135.1 | 19.871 | 2.2476 | OK | 44.6621 | 0.8877 | yes |
| 1 | 2026-03-30 | A | A-1 | 75 | 115.04 | 0.5793 | 37.842 | 0.568 | 141.7 | 19.937 | 1.6874 | OK | 33.6417 | 0.889 | yes |
| 1 | 2026-03-30 | A | A-1 | 50 | 115.03 | 0.4012 | 25.445 | 0.551 | 148.2 | 19.996 | 1.1262 | OK | 22.5195 | 0.885 | yes |
| 1 | 2026-03-30 | A | A-1 | 25 | 115.01 | 0.219 | 12.912 | 0.513 | 163.9 | 20.055 | 0.5625 | OK | 11.2809 | 0.8737 | yes |
| 1 | 2026-03-30 | A | A-1 | 10 | 114.89 | 0.1006 | 5.314 | 0.46 | 189.3 | 20.096 | 0.2249 | OK | 4.5196 | 0.8505 | yes |
| 1 | 2026-03-30 | A | A-1 | 5 | 114.99 | 0.0545 | 2.685 | 0.428 |   | 20.103 | 0.1125 | OK | 2.2616 | 0.8423 | yes |
| 1 | 2026-03-30 | A | A-1 | 2 | 114.98 | 0.0253 | 1.131 | 0.389 |   | 20.114 | 0.045 | OK | 0.9051 | 0.8003 | yes |
| 1 | 2026-03-30 | A | A-1 | 1 | 115.03 | 0.015 | 0.6015 | 0.349 |   | 20.123 | 0.0225 | OK | 0.4528 | 0.7527 | yes |
| 1 | 2026-03-30 | A | A-1 | 0 | 115.06 | 0.0077 | 0.062 | 0.07 |   | 20.128 | 0 | OK | 0 | 0 | yes |
| 2 | 2026-03-30 | A | A-2 | 100 | 114.99 | 0.7464 | 50.389 | 0.587 | 134.8 | 19.891 | 2.2499 | OK | 44.7528 | 0.8881 | yes |
| 2 | 2026-03-30 | A | A-2 | 75 | 115.03 | 0.5784 | 37.941 | 0.57 | 140.9 | 19.952 | 1.6888 | OK | 33.6949 | 0.8881 | yes |
| 2 | 2026-03-30 | A | A-2 | 50 | 114.95 | 0.4036 | 25.518 | 0.55 | 148.6 | 20.018 | 1.127 | OK | 22.5603 | 0.8841 | yes |
| 2 | 2026-03-30 | A | A-2 | 25 | 114.97 | 0.2204 | 12.905 | 0.509 | 165.7 | 20.08 | 0.5616 | OK | 11.2769 | 0.8738 | yes |
| 2 | 2026-03-30 | A | A-2 | 10 | 114.94 | 0.1014 | 5.331 | 0.457 | 190.9 | 20.111 | 0.225 | OK | 4.525 | 0.8488 | yes |
| 2 | 2026-03-30 | A | A-2 | 5 | 115.02 | 0.0545 | 2.689 | 0.429 |   | 20.121 | 0.1126 | OK | 2.2656 | 0.8426 | yes |
| 2 | 2026-03-30 | A | A-2 | 2 | 114.94 | 0.0254 | 1.134 | 0.388 |   | 20.136 | 0.045 | OK | 0.9061 | 0.799 | yes |
| 2 | 2026-03-30 | A | A-2 | 1 | 115.03 | 0.0149 | 0.6033 | 0.352 |   | 20.135 | 0.0225 | OK | 0.453 | 0.7509 | yes |
| 2 | 2026-03-30 | A | A-2 | 0 | 114.97 | 0.0077 | 0.062 | 0.07 |   | 20.142 | 0 | OK | 0 | 0 | yes |
| 3 | 2026-03-31 | B | B-1 | 100 | 115.03 | 1.0897 | 75.409 | 0.602 | 129.5 | 19.766 | 3.2501 | VOID | 64.2415 | 0.8519 | no |
| 3 | 2026-03-31 | B | B-1 | 75 | 114.93 | 0.8315 | 55.809 | 0.584 | 135.8 | 19.858 | 2.4363 | VOID | 48.38 | 0.8669 | no |
| 3 | 2026-03-31 | B | B-1 | 50 | 114.98 | 0.587 | 37.787 | 0.56 | 144.7 | 19.942 | 1.6252 | VOID | 32.4097 | 0.8577 | no |
| 3 | 2026-03-31 | B | B-1 | 25 | 115 | 0.3174 | 18.947 | 0.519 | 161.3 | 20.029 | 0.8125 | VOID | 16.2736 | 0.8589 | no |
| 3 | 2026-03-31 | B | B-1 | 10 | 115.02 | 0.1465 | 7.964 | 0.473 | 182.7 | 20.082 | 0.3251 | VOID | 6.5287 | 0.8198 | no |
| 3 | 2026-03-31 | B | B-1 | 5 | 114.99 | 0.0825 | 4.051 | 0.427 |   | 20.107 | 0.1626 | VOID | 3.2694 | 0.8071 | no |
| 3 | 2026-03-31 | B | B-1 | 2 | 115.01 | 0.0375 | 1.693 | 0.393 |   | 20.113 | 0.065 | VOID | 1.3073 | 0.7722 | no |
| 3 | 2026-03-31 | B | B-1 | 1 | 114.98 | 0.0226 | 0.9339 | 0.359 |   | 20.12 | 0.0325 | VOID | 0.6539 | 0.7002 | no |
| 3 | 2026-03-31 | B | B-1 | 0 | 114.98 | 0.0112 | 0.1283 | 0.1 |   | 20.119 | 0 | VOID | 0 | 0 | no |
| 4 | 2026-04-01 | B | B-1 | 100 | 114.96 | 1.0743 | 73.939 | 0.599 | 130.5 | 19.757 | 3.25 | OK | 64.2103 | 0.8684 | yes |
| 4 | 2026-04-01 | B | B-1 | 75 | 114.93 | 0.8249 | 55.281 | 0.583 | 136.2 | 19.851 | 2.4381 | OK | 48.3987 | 0.8755 | yes |
| 4 | 2026-04-01 | B | B-1 | 50 | 115.02 | 0.5743 | 36.962 | 0.56 | 144.7 | 19.945 | 1.6255 | OK | 32.4206 | 0.8771 | yes |
| 4 | 2026-04-01 | B | B-1 | 25 | 114.99 | 0.3117 | 18.675 | 0.521 | 160.4 | 20.032 | 0.8119 | OK | 16.264 | 0.8709 | yes |
| 4 | 2026-04-01 | B | B-1 | 10 | 114.99 | 0.1441 | 7.8 | 0.471 | 183.7 | 20.083 | 0.325 | OK | 6.527 | 0.8368 | yes |
| 4 | 2026-04-01 | B | B-1 | 5 | 114.99 | 0.0801 | 3.944 | 0.428 |   | 20.095 | 0.1624 | OK | 3.2634 | 0.8274 | yes |
| 4 | 2026-04-01 | B | B-1 | 2 | 114.84 | 0.0372 | 1.668 | 0.39 |   | 20.11 | 0.065 | OK | 1.3072 | 0.7837 | yes |
| 4 | 2026-04-01 | B | B-1 | 1 | 115.02 | 0.0221 | 0.9138 | 0.359 |   | 20.118 | 0.0325 | OK | 0.6538 | 0.7155 | yes |
| 4 | 2026-04-01 | B | B-1 | 0 | 115.05 | 0.0111 | 0.1276 | 0.1 |   | 20.119 | 0 | OK | 0 | 0 | yes |
| 5 | 2026-04-01 | B | B-2 | 100 | 114.98 | 1.0642 | 73.933 | 0.604 | 128.8 | 19.784 | 3.2457 | OK | 64.2129 | 0.8685 | yes |
| 5 | 2026-04-01 | B | B-2 | 75 | 114.99 | 0.8246 | 55.357 | 0.584 | 135.8 | 19.872 | 2.4379 | OK | 48.4459 | 0.8752 | yes |
| 5 | 2026-04-01 | B | B-2 | 50 | 114.97 | 0.5779 | 37.059 | 0.558 | 145.5 | 19.963 | 1.6271 | OK | 32.4818 | 0.8765 | yes |
| 5 | 2026-04-01 | B | B-2 | 25 | 115.03 | 0.3156 | 18.736 | 0.516 | 162.6 | 20.052 | 0.8134 | OK | 16.3103 | 0.8705 | yes |
| 5 | 2026-04-01 | B | B-2 | 10 | 114.98 | 0.145 | 7.827 | 0.469 | 184.7 | 20.103 | 0.3255 | OK | 6.5435 | 0.836 | yes |
| 5 | 2026-04-01 | B | B-2 | 5 | 114.87 | 0.0801 | 3.946 | 0.429 |   | 20.121 | 0.1624 | OK | 3.2677 | 0.8281 | yes |
| 5 | 2026-04-01 | B | B-2 | 2 | 114.97 | 0.0372 | 1.67 | 0.39 |   | 20.131 | 0.065 | OK | 1.3085 | 0.7835 | yes |
| 5 | 2026-04-01 | B | B-2 | 1 | 115.11 | 0.0222 | 0.914 | 0.358 |   | 20.136 | 0.0325 | OK | 0.6544 | 0.716 | yes |
| 5 | 2026-04-01 | B | B-2 | 0 | 115.07 | 0.0111 | 0.1279 | 0.1 |   | 20.138 | 0 | OK | 0 | 0 | yes |
| 6 | 2026-04-02 | C | C-1 | 100 | 115.05 | 1.0331 | 70.348 | 0.592 | 133 | 19.797 | 3.2524 | OK | 64.3878 | 0.9153 | yes |
| 6 | 2026-04-02 | C | C-1 | 75 | 115.04 | 0.7949 | 52.703 | 0.576 | 138.7 | 19.876 | 2.4371 | OK | 48.4398 | 0.9191 | yes |
| 6 | 2026-04-02 | C | C-1 | 50 | 114.92 | 0.5566 | 35.304 | 0.552 | 147.8 | 19.955 | 1.6255 | OK | 32.4369 | 0.9188 | yes |
| 6 | 2026-04-02 | C | C-1 | 25 | 115.06 | 0.3091 | 17.925 | 0.504 | 167.9 | 20.042 | 0.8124 | OK | 16.2821 | 0.9083 | yes |
| 6 | 2026-04-02 | C | C-1 | 10 | 115.07 | 0.145 | 7.478 | 0.448 | 195.8 | 20.089 | 0.3249 | OK | 6.5269 | 0.8728 | yes |
| 6 | 2026-04-02 | C | C-1 | 5 | 115 | 0.079 | 3.79 | 0.417 |   | 20.102 | 0.1624 | OK | 3.2646 | 0.8614 | yes |
| 6 | 2026-04-02 | C | C-1 | 2 | 114.91 | 0.0355 | 1.55 | 0.38 |   | 20.117 | 0.065 | OK | 1.3076 | 0.8436 | yes |
| 6 | 2026-04-02 | C | C-1 | 1 | 115.03 | 0.0204 | 0.8005 | 0.341 |   | 20.117 | 0.0325 | OK | 0.6538 | 0.8167 | yes |
| 6 | 2026-04-02 | C | C-1 | 0 | 115.07 | 0.0071 | 0.0411 | 0.05 |   | 20.128 | 0 | OK | 0 | 0 | yes |
| 7 | 2026-04-02 | C | C-2 | 100 | 115.07 | 1.0305 | 70.385 | 0.594 | 132.3 | 19.813 | 3.2505 | OK | 64.4022 | 0.915 | yes |
| 7 | 2026-04-02 | C | C-2 | 75 | 114.99 | 0.7981 | 52.629 | 0.573 | 139.8 | 19.895 | 2.4334 | OK | 48.4125 | 0.9199 | yes |
| 7 | 2026-04-02 | C | C-2 | 50 | 115.05 | 0.559 | 35.342 | 0.55 | 148.6 | 19.973 | 1.6262 | OK | 32.4801 | 0.919 | yes |
| 7 | 2026-04-02 | C | C-2 | 25 | 114.98 | 0.3097 | 17.905 | 0.503 | 168.4 | 20.056 | 0.8119 | OK | 16.2835 | 0.9094 | yes |
| 7 | 2026-04-02 | C | C-2 | 10 | 114.89 | 0.1448 | 7.488 | 0.45 | 194.7 | 20.113 | 0.325 | OK | 6.5367 | 0.873 | yes |

… (50 more rows in the original file)

**Sheet: Sweep means**

| Sweep means |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Mean of the runs marked OK at each load point. These are the curves every later tab reads. Smallest load first so the lookups work. |   |   |   |   |   |   |   |   |
| Option A |   |   |   |   |   |   |   |   |
| Option | Load % | Good runs | Pout, W | Pin, W | Iin, A | Efficiency | PF | Pin spread between samples, % |
| A | 0 | 2 | 0 | 0.062 | 0.0077 | 0 | 0.07 | 0 |
| A | 1 | 2 | 0.4529 | 0.6024 | 0.0149 | 0.7518 | 0.3505 | 0.2993 |
| A | 2 | 2 | 0.9056 | 1.1325 | 0.0254 | 0.7997 | 0.3885 | 0.2653 |
| A | 5 | 2 | 2.2636 | 2.687 | 0.0545 | 0.8424 | 0.4285 | 0.149 |
| A | 10 | 2 | 4.5223 | 5.3225 | 0.101 | 0.8497 | 0.4585 | 0.3199 |
| A | 25 | 2 | 11.2789 | 12.9085 | 0.2197 | 0.8738 | 0.511 | 0.0542 |
| A | 50 | 2 | 22.5399 | 25.4815 | 0.4024 | 0.8846 | 0.5505 | 0.2869 |
| A | 75 | 2 | 33.6683 | 37.8915 | 0.5788 | 0.8885 | 0.569 | 0.2616 |
| A | 100 | 2 | 44.7074 | 50.351 | 0.7466 | 0.8879 | 0.5865 | 0.1511 |
| Option B (run 3 void, not used) |   |   |   |   |   |   |   |   |
| Option | Load % | Good runs | Pout, W | Pin, W | Iin, A | Efficiency | PF | Pin spread between samples, % |
| B | 0 | 2 | 0 | 0.1278 | 0.0111 | 0 | 0.1 | 0.2351 |
| B | 1 | 2 | 0.6541 | 0.9139 | 0.0221 | 0.7158 | 0.3585 | 0.0219 |
| B | 2 | 2 | 1.3078 | 1.669 | 0.0372 | 0.7836 | 0.39 | 0.1199 |
| B | 5 | 2 | 3.2655 | 3.945 | 0.0801 | 0.8278 | 0.4285 | 0.0507 |
| B | 10 | 2 | 6.5353 | 7.8135 | 0.1446 | 0.8364 | 0.47 | 0.3462 |
| B | 25 | 2 | 16.2871 | 18.7055 | 0.3136 | 0.8707 | 0.5185 | 0.3266 |
| B | 50 | 2 | 32.4512 | 37.0105 | 0.5761 | 0.8768 | 0.559 | 0.2624 |
| B | 75 | 2 | 48.4223 | 55.319 | 0.8247 | 0.8753 | 0.5835 | 0.1375 |
| B | 100 | 2 | 64.2116 | 73.936 | 1.0693 | 0.8685 | 0.6015 | 0.0081 |
| Option C |   |   |   |   |   |   |   |   |
| Option | Load % | Good runs | Pout, W | Pin, W | Iin, A | Efficiency | PF | Pin spread between samples, % |
| C | 0 | 2 | 0 | 0.041 | 0.0071 | 0 | 0.05 | 0.489 |
| C | 1 | 2 | 0.6541 | 0.8001 | 0.0204 | 0.8176 | 0.34 | 0.1 |
| C | 2 | 2 | 1.309 | 1.551 | 0.0355 | 0.844 | 0.3805 | 0.129 |
| C | 5 | 2 | 3.2674 | 3.792 | 0.0789 | 0.8616 | 0.418 | 0.1055 |
| C | 10 | 2 | 6.5318 | 7.483 | 0.1449 | 0.8729 | 0.449 | 0.1337 |
| C | 25 | 2 | 16.2828 | 17.915 | 0.3094 | 0.9089 | 0.5035 | 0.1117 |
| C | 50 | 2 | 32.4585 | 35.323 | 0.5578 | 0.9189 | 0.551 | 0.1076 |
| C | 75 | 2 | 48.4261 | 52.666 | 0.7965 | 0.9195 | 0.5745 | 0.1406 |
| C | 100 | 2 | 64.395 | 70.3665 | 1.0318 | 0.9151 | 0.593 | 0.0526 |
| Option D, whole 6-port charger |   |   |   |   |   |   |   |   |
| Option | Load % | Good runs | Pout, W | Pin, W | Iin, A | Efficiency | PF | Pin spread between samples, % |
| D | 0 | 2 | 0 | 0.2545 | 0.0369 | 0 | 0.06 | 0.908 |
| D | 1 | 2 | 3.018 | 3.7995 | 0.0787 | 0.7943 | 0.42 | 0.6602 |
| D | 2 | 2 | 6.041 | 7.1395 | 0.1127 | 0.8461 | 0.551 | 0.3789 |
| D | 5 | 2 | 15.0787 | 17.181 | 0.2023 | 0.8776 | 0.739 | 0.1165 |
| D | 10 | 2 | 30.1565 | 33.771 | 0.3422 | 0.893 | 0.858 | 0.0592 |
| D | 25 | 2 | 75.2998 | 81.907 | 0.7552 | 0.9193 | 0.9435 | 0.2641 |
| D | 50 | 2 | 150.15 | 162.11 | 1.4381 | 0.9262 | 0.9805 | 0.037 |
| D | 75 | 2 | 224.326 | 242.505 | 2.1386 | 0.925 | 0.9855 | 0.0371 |
| D | 100 | 2 | 298.506 | 324.645 | 2.8357 | 0.9195 | 0.996 | 0.0832 |
| Option E, bulk supply (AC in, 48 V out) |   |   |   |   |   |   |   |   |
| Option | Load % | Good runs | Pout, W | Pin, W | Iin, A | Efficiency | PF | Pin spread between samples, % |
| E-bulk | 0 | 1 | 0 | 5.411 | 0.168 | 0 | 0.28 | one sample |
| E-bulk | 1 | 1 | 15.0649 | 21.665 | 0.3456 | 0.6954 | 0.545 | one sample |
| E-bulk | 2 | 1 | 30.1926 | 37.996 | 0.5002 | 0.7946 | 0.661 | one sample |
| E-bulk | 5 | 1 | 75.4227 | 86.876 | 0.9106 | 0.8682 | 0.83 | one sample |
| E-bulk | 10 | 1 | 150.821 | 168.34 | 1.5961 | 0.8959 | 0.917 | one sample |
| E-bulk | 25 | 1 | 376.961 | 404.35 | 3.6322 | 0.9323 | 0.967 | one sample |
| E-bulk | 50 | 1 | 753.395 | 798.7 | 7.0067 | 0.9433 | 0.99 | one sample |
| E-bulk | 75 | 1 | 1129.66 | 1197.84 | 10.4919 | 0.9431 | 0.993 | one sample |
| E-bulk | 100 | 1 | 1505.53 | 1603.38 | 13.9752 | 0.939 | 0.998 | one sample |
| Option E, bay module (48 V in, 20 V out) |   |   |   |   |   |   |   |   |
| Option | Load % | Good runs | Pout, W | Pin, W | Iin, A | Efficiency | PF | Pin spread between samples, % |
| E-mod | 0 | 2 | 0 | 0.0848 | 0.0018 | 0 | n/a | 0.1179 |

… (8 more rows in the original file)

**Sheet: 48V chain**

| 48 V chain: bulk supply and bay modules combined |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| ES-014 4.3: 30 bays loaded equally, load % is that of the bay module nameplate. Wall power is read off the bulk supply curve at the total bus load. |   |   |   |   |   |   |
| Load % of module | Module out, W (per bay) | Module in, W (per bay) | Bus load, W (30 bays) | Wall power, W | Wall current, A | Chain efficiency |
| 0 | 0 | 0.0848 | 2.5455 | 8.1574 | 0.198 | 0 |
| 1 | 0.4528 | 0.5829 | 17.487 | 24.2797 | 0.3704 | 0.5595 |
| 2 | 0.9047 | 1.0645 | 31.935 | 39.879 | 0.516 | 0.6806 |
| 5 | 2.2626 | 2.483 | 74.49 | 85.868 | 0.9021 | 0.7905 |
| 10 | 4.5217 | 4.8515 | 145.545 | 162.64 | 1.5481 | 0.8341 |
| 25 | 11.2872 | 11.8675 | 356.025 | 382.5 | 3.4437 | 0.8853 |
| 50 | 22.5408 | 23.546 | 706.38 | 749.447 | 6.5852 | 0.9023 |
| 75 | 33.7115 | 35.251 | 1057.53 | 1121.32 | 9.8238 | 0.9019 |
| 100 | 44.7779 | 47.0185 | 1410.56 | 1500.91 | 13.0951 | 0.895 |
| The cart wiring between the bulk supply and the modules was not measured and is not included, so the real chain would be slightly worse. |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Limits**

| Results against ES-014 sections 4 and 5.2 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Efficiency is measured at the far end of a 1 m USB-C cable (ES-014 section 2). |   |   |   |   |   |   |   |   |
| Option | Measure | Clause | Nameplate, W | Result | Required | Meets Required? | Target | Meets Target? |
| A | Average active efficiency | 4.1 | 45 | 0.8837 | 0.8773 | pass | 0.8885 | FAIL |
| A | 10% efficiency | 4.1 | 45 | 0.8497 | none | no limit | 0.7885 | pass |
| A | No-load power, W | 4.1 | 45 | 0.062 | 0.1 | pass | 0.075 | pass |
| B | Average active efficiency | 4.1 | 65 | 0.8728 | 0.88 | FAIL | 0.89 | FAIL |
| B | 10% efficiency | 4.1 | 65 | 0.8364 | none | no limit | 0.79 | pass |
| B | No-load power, W | 4.1 | 65 | 0.1278 | 0.21 | pass | 0.15 | pass |
| C | Average active efficiency | 4.1 | 65 | 0.9156 | 0.88 | pass | 0.89 | pass |
| C | 10% efficiency | 4.1 | 65 | 0.8729 | none | no limit | 0.79 | pass |
| C | No-load power, W | 4.1 | 65 | 0.041 | 0.21 | pass | 0.15 | pass |
| D | Average active efficiency | 4.2 | 300 | 0.9225 | 0.86 | pass | 0.89 | pass |
| D | 10% efficiency | 4.2 | 300 | 0.893 | none | no limit | 0.79 | pass |
| D | No-load power, W per charger | 4.2 | 300 | 0.2545 | 0.3 | pass | 0.3 | pass |
| E | Average active efficiency | 4.3 | 45 | 0.8961 | none | no limit | 0.89 | pass |
| E | 10% efficiency | 4.3 | 45 | 0.8341 | none | no limit | 0.79 | pass |
| E | No-load power, W per bay | 4.3 | 45 | 0.2719 | none | no limit | 0.15 | FAIL |
| Verdict |   |   |   |   |   |   |   |   |
| Option | Role | Meets Required? | Meets Target? | Surface temp, C | Limit, C | Temp OK? | Margin, C |   |
| A | existing part, Required is enough | pass | FAIL | 68.5 | 75 | pass | 6.5 |   |
| B | new design, should also meet Target | FAIL | FAIL | 73 | 75 | pass | 2 |   |
| C | new design, should also meet Target | pass | pass | 66 | 75 | pass | 9 |   |
| D | new design, should also meet Target | pass | pass | 70.5 | 75 | pass | 4.5 |   |
| E | new design, should also meet Target | no limit | FAIL | 64 | 75 | pass | 11 |   |
| Why option B carries a VI mark but misses Required here |   |   |   |   |   |   |   |   |
| Option | Average active, most it could be without cable loss | Clause | Nameplate, W | Result | Required |   |   |   |
| B | No-load volts x amps / Pin, 100-25% | 4.1 | 65 | 0.8826 | 0.88 |   |   |   |
| Counts the whole voltage drop from no load to load as cable loss, so it is the most the cable could explain. B could pass at its own connector; it does not pass at ours. |   |   |   |   |   |   |   |   |

**Sheet: Dock log**

| Rows match the CSV line for line (data in rows 4 to 963). Columns A to G: the meter's readings. H to O: what each option would be doing that minute. P to U: which stretch of the sweep the lookup uses. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Straight-line interpolation of input power against output power between sweep points, ES-014 6.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| timestamp | elapsed min | vbus, V | ibus, A | power, W | energy, Wh | battery % | D: output per 6-port charger, W | E: module in, W | E: bus load 30 bays, W | A: wall W per adapter | B: wall W per adapter | C: wall W per adapter | D: wall W per charger | E: wall W whole cart | seg A |
| 2026-03-24 15:30 | 0 | 5.08 | 0.41 | 2.083 | 0.035 | 36 | 12.498 | 2.2954 | 68.8628 | 2.4803 | 2.5702 | 2.4367 | 14.3137 | 79.7868 | 3 |
| 2026-03-24 15:31 | 1 | 19.913 | 1.7989 | 35.821 | 0.632 | 37 | 214.926 | 37.4942 | 1124.83 | 40.3212 | 40.8735 | 38.9751 | 232.317 | 1192.71 | 8 |
| 2026-03-24 15:32 | 2 | 19.911 | 1.796 | 35.76 | 1.228 | 38 | 214.56 | 37.4293 | 1122.88 | 40.2523 | 40.8035 | 38.9089 | 231.92 | 1190.64 | 8 |
| 2026-03-24 15:33 | 3 | 19.905 | 1.7897 | 35.624 | 1.821 | 39 | 213.744 | 37.2847 | 1118.54 | 40.0988 | 40.6476 | 38.7612 | 231.036 | 1186.04 | 8 |
| 2026-03-24 15:34 | 4 | 19.905 | 1.7964 | 35.757 | 2.417 | 40 | 214.542 | 37.4261 | 1122.78 | 40.2489 | 40.8001 | 38.9056 | 231.9 | 1190.54 | 8 |
| 2026-03-24 15:35 | 5 | 19.915 | 1.7942 | 35.731 | 3.013 | 41 | 214.386 | 37.3985 | 1121.95 | 40.2196 | 40.7703 | 38.8774 | 231.731 | 1189.66 | 8 |
| 2026-03-24 15:36 | 6 | 19.907 | 1.8089 | 36.01 | 3.613 | 42 | 216.06 | 37.6952 | 1130.85 | 40.5345 | 41.0901 | 39.1804 | 233.546 | 1199.13 | 8 |
| 2026-03-24 15:37 | 7 | 19.907 | 1.8038 | 35.908 | 4.212 | 43 | 215.448 | 37.5867 | 1127.6 | 40.4194 | 40.9732 | 39.0696 | 232.882 | 1195.65 | 8 |
| 2026-03-24 15:38 | 8 | 19.917 | 1.8093 | 36.036 | 4.812 | 44 | 216.216 | 37.7228 | 1131.68 | 40.5638 | 41.1199 | 39.2087 | 233.715 | 1200.02 | 8 |
| 2026-03-24 15:39 | 9 | 19.913 | 1.802 | 35.883 | 5.41 | 46 | 215.298 | 37.5601 | 1126.8 | 40.3911 | 40.9445 | 39.0425 | 232.72 | 1194.81 | 8 |
| 2026-03-24 15:40 | 10 | 19.912 | 1.8135 | 36.11 | 6.012 | 47 | 216.66 | 37.8015 | 1134.04 | 40.6474 | 41.2048 | 39.289 | 234.196 | 1202.57 | 8 |
| 2026-03-24 15:41 | 11 | 19.907 | 1.7997 | 35.827 | 6.609 | 48 | 214.962 | 37.5006 | 1125.02 | 40.3279 | 40.8803 | 38.9817 | 232.356 | 1192.91 | 8 |
| 2026-03-24 15:42 | 12 | 19.905 | 1.8047 | 35.923 | 7.208 | 49 | 215.538 | 37.6026 | 1128.08 | 40.4363 | 40.9904 | 39.0859 | 232.98 | 1196.16 | 8 |
| 2026-03-24 15:43 | 13 | 19.912 | 1.8103 | 36.047 | 7.809 | 50 | 216.282 | 37.7345 | 1132.03 | 40.5763 | 41.1325 | 39.2206 | 233.786 | 1200.4 | 8 |
| 2026-03-24 15:44 | 14 | 19.91 | 1.8106 | 36.049 | 8.409 | 51 | 216.294 | 37.7366 | 1132.1 | 40.5785 | 41.1348 | 39.2228 | 233.799 | 1200.47 | 8 |
| 2026-03-24 15:45 | 15 | 19.912 | 1.7991 | 35.824 | 9.007 | 52 | 214.944 | 37.4974 | 1124.92 | 40.3246 | 40.8769 | 38.9784 | 232.336 | 1192.81 | 8 |
| 2026-03-24 15:46 | 16 | 19.904 | 1.82 | 36.225 | 9.61 | 53 | 217.35 | 37.9238 | 1137.71 | 40.7772 | 41.3366 | 39.4139 | 234.944 | 1206.53 | 8 |
| 2026-03-24 15:47 | 17 | 19.913 | 1.8126 | 36.094 | 10.212 | 55 | 216.564 | 37.7845 | 1133.53 | 40.6293 | 41.1864 | 39.2717 | 234.092 | 1202.02 | 8 |
| 2026-03-24 15:48 | 18 | 19.914 | 1.8017 | 35.879 | 10.81 | 56 | 215.274 | 37.5559 | 1126.68 | 40.3866 | 40.94 | 39.0381 | 232.694 | 1194.67 | 8 |
| 2026-03-24 15:49 | 19 | 19.915 | 1.8088 | 36.022 | 11.41 | 57 | 216.132 | 37.7079 | 1131.24 | 40.548 | 41.1039 | 39.1935 | 233.624 | 1199.54 | 8 |
| 2026-03-24 15:50 | 20 | 19.902 | 1.8198 | 36.218 | 12.014 | 58 | 217.308 | 37.9163 | 1137.49 | 40.7693 | 41.3286 | 39.4063 | 234.898 | 1206.29 | 8 |
| 2026-03-24 15:51 | 21 | 19.908 | 1.8073 | 35.98 | 12.614 | 59 | 215.88 | 37.6633 | 1129.9 | 40.5006 | 41.0557 | 39.1478 | 233.351 | 1198.09 | 8 |
| 2026-03-24 15:52 | 22 | 19.91 | 1.8092 | 36.021 | 13.214 | 60 | 216.126 | 37.7068 | 1131.21 | 40.5469 | 41.1027 | 39.1924 | 233.617 | 1199.5 | 8 |
| 2026-03-24 15:53 | 23 | 19.916 | 1.805 | 35.948 | 13.813 | 61 | 215.688 | 37.6292 | 1128.88 | 40.4645 | 41.0191 | 39.1131 | 233.143 | 1197.01 | 8 |
| 2026-03-24 15:54 | 24 | 19.905 | 1.8087 | 36.002 | 14.413 | 62 | 216.012 | 37.6866 | 1130.6 | 40.5255 | 41.081 | 39.1717 | 233.494 | 1198.85 | 8 |
| 2026-03-24 15:55 | 25 | 19.907 | 1.8106 | 36.044 | 15.014 | 64 | 216.264 | 37.7313 | 1131.94 | 40.5729 | 41.1291 | 39.2174 | 233.767 | 1200.3 | 8 |
| 2026-03-24 15:56 | 26 | 19.912 | 1.7966 | 35.774 | 15.61 | 65 | 214.644 | 37.4442 | 1123.33 | 40.2681 | 40.8196 | 38.9241 | 232.011 | 1191.12 | 8 |
| 2026-03-24 15:57 | 27 | 19.907 | 1.8152 | 36.135 | 16.212 | 66 | 216.81 | 37.8281 | 1134.84 | 40.6756 | 41.2334 | 39.3162 | 234.359 | 1203.43 | 8 |
| 2026-03-24 15:58 | 28 | 19.906 | 1.8191 | 36.211 | 16.816 | 67 | 217.266 | 37.9089 | 1137.27 | 40.7614 | 41.3205 | 39.3987 | 234.853 | 1206.04 | 8 |
| 2026-03-24 15:59 | 29 | 19.905 | 1.8014 | 35.857 | 17.413 | 68 | 215.142 | 37.5325 | 1125.97 | 40.3618 | 40.9147 | 39.0142 | 232.551 | 1193.93 | 8 |
| 2026-03-24 16:00 | 30 | 19.908 | 1.8119 | 36.071 | 18.015 | 69 | 216.426 | 37.76 | 1132.8 | 40.6033 | 41.1601 | 39.2467 | 233.942 | 1201.23 | 8 |
| 2026-03-24 16:01 | 31 | 19.907 | 1.8097 | 36.026 | 18.615 | 70 | 216.156 | 37.7122 | 1131.37 | 40.5525 | 41.1085 | 39.1978 | 233.65 | 1199.68 | 8 |
| 2026-03-24 16:02 | 32 | 19.904 | 1.8164 | 36.154 | 19.218 | 71 | 216.924 | 37.8483 | 1135.45 | 40.697 | 41.2552 | 39.3368 | 234.482 | 1204.08 | 8 |
| 2026-03-24 16:03 | 33 | 19.909 | 1.8121 | 36.077 | 19.819 | 73 | 216.462 | 37.7664 | 1132.99 | 40.6101 | 41.1669 | 39.2532 | 233.981 | 1201.43 | 8 |
| 2026-03-24 16:04 | 34 | 19.908 | 1.8152 | 36.137 | 20.421 | 74 | 216.822 | 37.8302 | 1134.91 | 40.6778 | 41.2357 | 39.3184 | 234.372 | 1203.5 | 8 |
| 2026-03-24 16:05 | 35 | 19.916 | 1.7975 | 35.799 | 21.018 | 75 | 214.794 | 37.4708 | 1124.12 | 40.2963 | 40.8483 | 38.9513 | 232.174 | 1191.96 | 8 |
| 2026-03-24 16:06 | 36 | 19.911 | 1.8049 | 35.937 | 21.617 | 76 | 215.622 | 37.6175 | 1128.53 | 40.4521 | 41.0064 | 39.1011 | 233.071 | 1196.63 | 8 |
| 2026-03-24 16:07 | 37 | 19.919 | 1.797 | 35.794 | 22.213 | 77 | 214.764 | 37.4655 | 1123.96 | 40.2907 | 40.8425 | 38.9458 | 232.141 | 1191.8 | 8 |
| 2026-03-24 16:08 | 38 | 19.912 | 1.8064 | 35.969 | 22.813 | 78 | 215.814 | 37.6516 | 1129.55 | 40.4882 | 41.0431 | 39.1359 | 233.279 | 1197.72 | 8 |
| 2026-03-24 16:09 | 39 | 19.912 | 1.7943 | 35.728 | 23.408 | 79 | 214.368 | 37.3953 | 1121.86 | 40.2162 | 40.7669 | 38.8741 | 231.712 | 1189.56 | 8 |
| 2026-03-24 16:10 | 40 | 19.907 | 1.8037 | 35.906 | 24.007 | 80 | 215.436 | 37.5846 | 1127.54 | 40.4171 | 40.9709 | 39.0675 | 232.869 | 1195.59 | 8 |
| 2026-03-24 16:11 | 41 | 19.931 | 1.6135 | 32.159 | 24.543 | 81 | 192.954 | 33.6243 | 1008.73 | 36.2084 | 36.6796 | 35.0007 | 208.502 | 1069.55 | 7 |
| 2026-03-24 16:12 | 42 | 19.947 | 1.4226 | 28.377 | 25.016 | 82 | 170.262 | 29.6614 | 889.841 | 31.9908 | 32.3967 | 30.9306 | 183.908 | 943.44 | 7 |
| 2026-03-24 16:13 | 43 | 19.964 | 1.2625 | 25.205 | 25.436 | 83 | 151.23 | 26.3376 | 790.129 | 28.4535 | 28.8045 | 27.5169 | 163.28 | 837.667 | 7 |
| 2026-03-24 16:14 | 44 | 19.976 | 1.1473 | 22.918 | 25.818 | 84 | 137.508 | 23.9412 | 718.237 | 25.9032 | 26.2146 | 25.0557 | 148.564 | 761.868 | 7 |
| 2026-03-24 16:15 | 45 | 19.977 | 1.056 | 21.096 | 26.169 | 84 | 126.576 | 22.0466 | 661.399 | 23.8694 | 24.1513 | 23.0949 | 136.85 | 702.326 | 6 |
| 2026-03-24 16:16 | 46 | 19.996 | 0.9732 | 19.46 | 26.494 | 85 | 116.76 | 20.3489 | 610.466 | 22.0428 | 22.2986 | 21.3343 | 126.332 | 648.969 | 6 |
| 2026-03-24 16:17 | 47 | 20.003 | 0.9068 | 18.139 | 26.796 | 85 | 108.834 | 18.978 | 569.34 | 20.5679 | 20.8026 | 19.9126 | 117.839 | 605.885 | 6 |
| 2026-03-24 16:18 | 48 | 19.997 | 0.8483 | 16.963 | 27.079 | 86 | 101.778 | 17.7576 | 532.728 | 19.2548 | 19.4709 | 18.647 | 110.279 | 567.531 | 6 |
| 2026-03-24 16:19 | 49 | 20.014 | 0.7959 | 15.929 | 27.344 | 86 | 95.574 | 16.6846 | 500.537 | 18.1004 | 18.3055 | 17.5365 | 103.631 | 533.808 | 6 |
| 2026-03-24 16:20 | 50 | 20.011 | 0.7478 | 14.964 | 27.594 | 87 | 89.784 | 15.6831 | 470.494 | 17.0229 | 17.2277 | 16.5041 | 97.4269 | 502.335 | 6 |
| 2026-03-24 16:21 | 51 | 20.022 | 0.7138 | 14.292 | 27.832 | 87 | 85.752 | 14.9858 | 449.573 | 16.2726 | 16.4771 | 15.7852 | 93.1066 | 480.418 | 6 |
| 2026-03-24 16:22 | 52 | 20.023 | 0.6823 | 13.662 | 28.059 | 88 | 81.972 | 14.332 | 429.96 | 15.5692 | 15.7735 | 15.1112 | 89.0563 | 459.871 | 6 |
| 2026-03-24 16:23 | 53 | 20.033 | 0.6513 | 13.047 | 28.277 | 88 | 78.282 | 13.6938 | 410.813 | 14.8826 | 15.0866 | 14.4532 | 85.1025 | 439.814 | 6 |
| 2026-03-24 16:24 | 54 | 20.023 | 0.6257 | 12.528 | 28.486 | 88 | 75.168 | 13.1552 | 394.655 | 14.3031 | 14.5069 | 13.898 | 81.7665 | 422.887 | 6 |
| 2026-03-24 16:25 | 55 | 20.033 | 0.602 | 12.06 | 28.687 | 89 | 72.36 | 12.6695 | 380.085 | 13.7806 | 13.9842 | 13.3973 | 78.7723 | 407.623 | 6 |
| 2026-03-24 16:26 | 56 | 20.029 | 0.5666 | 11.348 | 28.876 | 89 | 68.088 | 11.9306 | 357.919 | 12.9856 | 13.1889 | 12.6356 | 74.2171 | 384.477 | 6 |

… (903 more rows and more columns in the original file)

**Sheet: Outlet current**

| Outlet current, ES-014 5.1 |   |   |   |   |   |
|---|---|---|---|---|---|
| Input amps read off the measured current curve at the highest charging load in the dock log, then added directly. |   |   |   |   |   |
| Highest 1-minute load in the log, W per bay | 36.225 |   |   |   |   |
| Average of the flat charging stretch (minutes 1 to 40), W | 35.9579 |   |   |   |   |
|   | Option A | Option B | Option C | Option D | Option E |
| Units per cart | 30 | 30 | 30 | 5 | 1 |
| Bays per unit | 1 | 1 | 1 | 6 | 30 |
| Output per unit, W | 36.225 | 36.225 | 36.225 | 217.35 | 1137.71 |
| Input current per unit, A | 0.6177 | 0.6349 | 0.6141 | 2.0727 | 10.5665 |
| Cart current, all bays on, A | 18.531 | 19.0456 | 18.4232 | 10.3636 | 10.5665 |
| Limit, A | 12 | 12 | 12 | 12 | 12 |
| All bays on one outlet? | no | no | no | yes | yes |
| CC-2 sequencer needed? | yes | yes | yes | no | no |
| Bays charging at once | 15 | 15 | 15 | 30 | 30 |
| Cart current as it would be built, A | 9.2655 | 9.5228 | 9.2116 | 10.3636 | 10.5665 |
| Margin to limit as built, A | 2.7345 | 2.4772 | 2.7884 | 1.6364 | 1.4335 |
| What if a laptop pulls more than CB07 did? |   |   |   |   |   |
| Steady load per bay, W | Option D, A | Within 12 A? | Option E, A | Within 12 A? |   |
| 36.225 | 10.3636 | yes | 10.5665 | yes |   |
| 40 | 11.4295 | yes | 11.6825 | yes |   |
| 45 | 12.8392 | no | 13.0951 | no |   |
| 49 | 13.967 | no | over nameplate | - |   |
| Load per bay that brings the cart to 12 A, W | 42.0234 |   | 41.0739 |   |   |
| Option E at 45 W is the module full-load sweep point (44.8 W at the connector). |   |   |   |   |   |

**Sheet: Year energy**

| Yearly energy per cart, ES-014 section 6 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| kWh at the wall cord for a typical year, 30 laptops. All figures are per cart. |   |   |   |   |   |   |
|   | Option A | Option B | Option C | Option D | Option E | How it is worked out |
| One charging night (16 h docked) |   |   |   |   |   |   |
| Delivered to laptops, kWh per night | 1.4091 | 1.4091 | 1.4091 | 1.4091 | 1.4091 | Log power summed over 960 minutes x 30 bays |
| Drawn at the wall by the chargers, kWh per night | 1.6393 | 1.6904 | 1.5856 | 1.5697 | 1.7097 | Minute-by-minute wall power summed x units per cart |
| Standing loads |   |   |   |   |   |   |
| Average power per full laptop, W | 0.8034 | 0.8034 | 0.8034 | 0.8034 | 0.8034 | Log average after the battery reaches 100% (6.2), wake-ups included |
| Wall power, all laptops full, W per cart | 30.3853 | 32.591 | 29.139 | 28.9559 | 36.3813 | Sweep applied to that average power |
| Wall power, cart empty, W per cart | 1.86 | 3.8325 | 1.23 | 1.2723 | 8.1574 | No-load power x units (E: modules on the bulk curve) |
| Chargers over the year, kWh |   |   |   |   |   |   |
| School days, docked | 291.803 | 300.895 | 282.229 | 279.404 | 304.33 | Days x kWh per night |
| School days, empty | 2.6486 | 5.4575 | 1.7515 | 1.8117 | 11.6162 | Days x 8 h x no-load |
| Weekends and breaks, laptops full | 70.7371 | 75.8719 | 67.8357 | 67.4093 | 84.6958 | Days x 24 h x full-laptop power |
| Summer, empty | 4.0176 | 8.2782 | 2.6568 | 2.7481 | 17.62 | Days x 24 h x no-load |
| Chargers, total | 369.207 | 390.502 | 354.473 | 351.373 | 418.262 |   |
| CC-2 sequencer | 15.768 | 15.768 | 15.768 | 0 | 0 | 1.80 W x 8,760 h where the cart needs one (6.3) |
| TOTAL AT THE WALL, kWh per year | 384.974 | 406.27 | 370.241 | 351.373 | 418.262 |   |
| Where it goes |   |   |   |   |   |   |
| Delivered to the laptops, kWh | 306.932 | 306.932 | 306.932 | 306.932 | 306.932 | Same for every option |
| Lost in the chargers, kWh | 62.2744 | 83.5702 | 47.5408 | 44.4412 | 111.33 |   |
| Used by the sequencer, kWh | 15.768 | 15.768 | 15.768 | 0 | 0 |   |
| Total losses, kWh | 78.0424 | 99.3382 | 63.3088 | 44.4412 | 111.33 |   |
| Losses as a share of the total | 0.2027 | 0.2445 | 0.171 | 0.1265 | 0.2662 |   |
| Against today's cart (option A with its sequencer) |   |   |   |   |   |   |
| Saved at the wall, kWh per year | 0 | -21.2958 | 14.7335 | 33.6012 | -33.2876 | Negative = uses more |
| Saved at the wall, % | 0 | -0.0553 | 0.0383 | 0.0873 | -0.0865 |   |
| of which chargers, kWh | 0 | -21.2958 | 14.7335 | 17.8332 | -49.0556 |   |
| of which dropping the sequencer, kWh | 0 | 0 | 0 | 15.768 | 15.768 |   |
| Cut in losses only, % | 0 | -0.2729 | 0.1888 | 0.4306 | -0.4265 | Wasted energy only. Not the same thing as "less energy". |
| Electric cost, \$ per year | 41.5772 | 43.8772 | 39.986 | 37.9483 | 45.1723 |   |
| Saved on the electric bill, \$ per year | 0 | -2.2999 | 1.5912 | 3.6289 | -3.5951 |   |
| Ceiling on any charger saving |   |   |   |   |   |   |
| Share of today's total that goes into the laptops | 0.7973 |   |   |   |   |   |
| Most any charger could save, even with zero loss | 0.2027 |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Cost**

| Cost per cart and payback |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Henry's quotes at 5,000 bays/yr. Our cost, not selling price. Strips, cords and cables left out as even. |   |   |   |   |   |   |
|   | Option A | Option B | Option C | Option D | Option E | How it is worked out |
| Charger hardware, \$ | 426 | 355.5 | 552 | 545 | 640 | Qty x unit cost |
| CC-2 sequencer, \$ | 41.5 | 41.5 | 41.5 | 0 | 0 | Only where the cart needs two banks |
| COST PER CART, \$ | 467.5 | 397 | 593.5 | 545 | 640 |   |
| Change from today's cart, \$ | 0 | -70.5 | 126 | 77.5 | 172.5 | Positive = costs us more |
| Saved on the electric bill, \$ per year | 0 | -2.2999 | 1.5912 | 3.6289 | -3.5951 | Negative = bill goes up |
| Simple payback, years | baseline | n/a | 79.1844 | 21.3562 | never | Extra cost / yearly saving, no markup. n/a: cheaper to buy but raises the bill |
| Saved over 8-year life, \$ | 0 | -18.3996 | 12.7298 | 29.0314 | -28.7605 |   |
| Net over 8 years, \$ | 0 | 52.1004 | -113.27 | -48.4686 | -201.261 | Electric saving less extra cost. Negative = never earns it back |
| Option D, for the price talk with Harwick |   |   |   |   |   |   |
| Quoted price per charger, \$ | 109 |   |   |   |   |   |
| Price that makes the cart cost the same as today, \$ | 93.5 |   |   |   |   |   |
| Price that pays back in exactly 8 years, \$ | 99.3063 |   |   |   |   |   |
| Electric rate that pays back in 8 years at the quoted price, \$ per kWh | 0.2883 |   |   |   |   |   |
| Bays in the 2025 CT-30 volume (quotes assume 5,000) | 34200 |   |   |   |   |   |
| Extra cost a year if every 2025 cart had been option D, \$ | 88350 |   |   |   |   |   |

**Sheet: What-if**

| What-if: how far does the option D saving move? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change the blue cells to try a case. Base case is ES-014 as written. Option A includes its sequencer unless the case says otherwise. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Option A | Option D |   |   |   |   |   |   |   |   |   |   |   |
| Wall power on the flat charging stretch, W per cart | 1214.27 | 1166.04 |   |   |   |   |   |   |   |   |   |   |   |
| Wall power, all laptops full, W per cart | 30.3853 | 28.9559 |   |   |   |   |   |   |   |   |   |   |   |
| Case | Extra minutes of full-rate charging | Weekend / break days docked | Weekend / break days empty | Hours a day plugged in, summer | Sequencer on today's cart (1/0) | Option A input reads off by, % | Option D input reads off by, % | Electric rate, \$/kWh | Today, kWh | Option D, kWh | Saved, kWh | Saved, % | Saved, \$ per year |
| Base case | 0 | 97 | 0 | 24 | 1 | 0 | 0 | 0.108 | 384.974 | 351.373 | 33.6012 | 0.0873 | 3.6289 |
| Laptops dock nearly flat, about 15% | 20 | 97 | 0 | 24 | 1 | 0 | 0 | 0.108 | 455.218 | 418.84 | 36.3784 | 0.0799 | 3.9289 |
| Laptops dock at about 60% | -22 | 97 | 0 | 24 | 1 | 0 | 0 | 0.108 | 307.706 | 277.16 | 30.5463 | 0.0993 | 3.299 |
| Laptops taken out on weekends and breaks | 0 | 0 | 97 | 24 | 1 | 0 | 0 | 0.108 | 318.567 | 286.926 | 31.6417 | 0.0993 | 3.4173 |
| Cart unplugged all summer | 0 | 97 | 0 | 0 | 1 | 0 | 0 | 0.108 | 377.069 | 348.625 | 28.4437 | 0.0754 | 3.0719 |
| Samples, worst way: A reads 0.3% high, D 0.3% low | 0 | 97 | 0 | 24 | 1 | -0.3 | 0.3 | 0.108 | 383.867 | 352.427 | 31.4395 | 0.0819 | 3.3955 |
| Samples, best way: the reverse | 0 | 97 | 0 | 24 | 1 | 0.3 | -0.3 | 0.108 | 386.082 | 350.319 | 35.7629 | 0.0926 | 3.8624 |
| Chargers only, as if today's cart had no sequencer | 0 | 97 | 0 | 24 | 0 | 0 | 0 | 0.108 | 369.207 | 351.373 | 17.8332 | 0.0483 | 1.926 |
| High electric rate, \$0.20 | 0 | 97 | 0 | 24 | 1 | 0 | 0 | 0.2 | 384.974 | 351.373 | 33.6012 | 0.0873 | 6.7202 |
| Extra minutes: each minute of full-rate charging replaces a minute of sitting full. 20 minutes is about 20 points of battery on the CB07 log. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lowest saving, cases 1 to 7 | 0.0754 |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest saving, cases 1 to 7 | 0.0993 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Check | This workbook | Should be | OK? | Note |
| Days in the typical year | 365 | 365 | OK |   |
| Minutes in the dock log | 960 | 960 | OK | 16 h at 1 minute |
| Log energy: sum of minutes against the meter total, Wh | 46.9701 | 46.97 | OK | The meter's own running total |
| Good runs behind each option A to D curve (smallest count) | 2 | 2 | OK | Run 3 is not counted |
| Rows left out as void | 9 | 9 | OK | Run 3, nine load points |
| Largest gap between PF logged and Pin / (Vin x Iin), AC runs | 0.0005 | 0 | OK | Voltage, current and power readings agree with each other |
| What-if base case matches Year energy, option A, kWh | 384.974 | 384.974 | OK |   |
| What-if base case matches Year energy, option D, kWh | 351.373 | 351.373 | OK |   |
| Delivered + charger losses + sequencer = total, option D, kWh | 351.373 | 351.373 | OK |   |
| Full-laptop power, option A: sweep at the average against average of the sweep, W | 30.3853 | 30.325 | OK | ES-014 6.2 uses the average power. Doing it minute by minute instead changes almost nothing |
| Full-laptop power, option D: same comparison, W | 28.9559 | 28.9574 | OK |   |

## CT-30\_Charger\_Screening\_Report.docx

[Open the file](output/CT-30_Charger_Screening_Report.docx) · Word document, 378 KB

To: Sandra Kaplan, for product review on 23 April 2026. From: James Scott. 17 April 2026

**Put option D in the cart: the Harwick HM6-300, a 6-port GaN charger, five per cart.** It lets all 30 laptops charge at once from one regular 15 amp outlet, which ends the two-bank wait. The cart would draw about 10.4 amps, and 12 is the limit. (GaN is a newer, more efficient type of power electronics.) It passes every limit in our standard, and it uses the least electricity of the five options.

**The electric saving is small:** about 34 kWh, or \$3.63, per cart per year. Option D adds \$77.50 to our cost per cart, and at that rate the electric bill would take about 21 years to pay it back. We quote an 8-year life, so it never does. Choose it because the whole cart charges at once, with lower energy use as a bonus.

| **Option**                  | **All 30 at once?** | **kWh a year** | **Against today** | **Our cost per cart** | **Cost change** | **Verdict**                                 |
|-----------------------------|---------------------|----------------|-------------------|-----------------------|-----------------|---------------------------------------------|
| **A.** Today’s 45 W adapter | No                  | 385            | \-                | \$467.50              | \-              | Fine to keep, but two banks                 |
| **B.** Value 65 W adapter   | No                  | 406            | uses 6% more      | \$397.00              | -\$70.50        | Out: misses our efficiency limit            |
| **C.** GaN 65 W adapter     | No                  | 370            | saves 4%          | \$593.50              | +\$126.00       | Passes, but two banks and costs more than D |
| **D. 6-port GaN charger**   | **Yes**             | **351**        | **saves 9%**      | **\$545.00**          | **+\$77.50**    | **Recommended**                             |
| **E.** 48 V bus             | Yes                 | 418            | uses 9% more      | \$640.00              | +\$172.50       | Out: uses more power than today             |

**Table 1**. Units under test

(picture: Bar chart: today’s cart uses 385 kWh a year, 307 into the laptops and 78 lost; option D uses 351, 307 into the laptops and 44 lost.)

**Figure 1**. Electricity per cart per year. The laptops take about 80% of it, and no charger can change that part.

**For the brochure.** We cannot say “uses up to 40% less energy.” Even a perfect charger could save only 20%. We can stand behind “**uses about 8% less electricity than our current CT-30 over a typical school year.**” The calculated figure is 8.7%, and I rounded down.

**The one condition.** The single-outlet result is calculated from bench readings with the survey’s most common laptop, which charges at 36 W. Laptops that pull more than about 42 W each would put the cart over the limit. I would order samples now, and print “charges all at once” only after a full cart has been tested (section 8).

#### 1. What was compared

Edward Rivera ran all the bench work between 30 March and 9 April 2026. Each option was swept from full load down to no load at 115 V, 60 Hz, measured at the far end of a 1 m USB-C cable.

| **Option** | **Make and model**                                    | **Type**                                | **Rated output**            | **Per cart** | **Samples**       |
|------------|-------------------------------------------------------|-----------------------------------------|-----------------------------|--------------|-------------------|
| A          | Tarrant TA45-20C (610-0452)                           | Silicon adapter, no PFC, in production  | 45 W                        | 30           | 2                 |
| B          | Kelso K65V                                            | Silicon adapter, no PFC                 | 65 W                        | 30           | 2                 |
| C          | Voltreen GX65                                         | GaN adapter, no PFC                     | 65 W                        | 30           | 2                 |
| D          | Harwick HM6-300                                       | 6-port GaN charger, active PFC          | 300 W, 50 W a port          | 5            | 2                 |
| E          | Stratum PB1500-48 bulk supply, Lumis DP45 bay modules | 48 V bus, active PFC in the bulk supply | 1,500 W bulk, 45 W a module | 1 + 30       | 1 bulk, 2 modules |

**Table 2**. Results against ES-014 section 4

PFC (power factor correction) makes a charger draw current smoothly. A charger without it takes current in short bursts, so it pulls far more amps for the same watts. That difference decides the outlet question in section 4.

Run 3, the first sweep of sample B-1, is marked void because the power channel was on the wrong range. It is not used anywhere here. Run 4 replaced it.

#### 2. How laptops load the chargers

The CB07 dock log stands in for every bay, as agreed. The laptop went in at 36% battery and charged at about 36 W for 40 minutes. It then tapered and was full after two hours. For the other 14 hours it averaged 0.8 W.

(picture: Line chart of laptop power: 36 W for 40 minutes, tapering to full at about 2 hours, then under 1 W with short wake-ups until morning.)

**Figure 2**. Power into the CB07 laptop over one docked night, 24 to 25 March 2026

So a charger for this cart has two jobs: run well at 36 W, and waste very little at around 1 W. The second job covers most of the year.

#### 3. Efficiency against ES-014

(picture: Line chart of efficiency against output per bay. Option D is highest over most of the range. Option E falls to about 66 percent at 0.8 watts.)

**Figure 3**. Efficiency from wall to USB-C connector, mean of good samples. Option E is the whole chain, worked out per ES-014 4.3.

| **Option** | **Average active** | **Required / Target** | **At 10% load** | **Target** | **No load\*** | **Required / Target, W** | **Meets Required?** | **Meets Target?** |
|------------|--------------------|-----------------------|-----------------|------------|---------------|--------------------------|---------------------|-------------------|
| A          | **88.4%**          | 87.7% / 88.9%         | **85.0%**       | 78.9%      | **0.062 W**   | 0.100 / 0.075            | meets               | misses            |
| B          | **87.3%**          | 88.0% / 89.0%         | **83.6%**       | 79.0%      | **0.128 W**   | 0.210 / 0.150            | misses              | misses            |
| C          | **91.6%**          | 88.0% / 89.0%         | **87.3%**       | 79.0%      | **0.041 W**   | 0.210 / 0.150            | meets               | meets             |
| D          | **92.3%**          | 86.0% / 89.0%         | **89.3%**       | 79.0%      | **0.254 W**   | 0.300 / 0.300            | meets               | meets             |
| E          | **89.6%**          | none / 89.0%          | **83.4%**       | 79.0%      | **0.272 W**   | none / 0.150             | no limit            | misses            |

**Table 3**. Hottest outside surface, cabinet at 40 C, 36 W a port for 3 hours. Limit 75 C.

\* Per adapter for A to C, per charger for D, per bay for E.

- **A** misses the Target on average efficiency only. As an existing part it needs only Required, so it may stay in production.

- **B** misses Required by 0.7 points, and both samples agree. Its label carries the Level VI mark. Up to about a point of the loss is in the 1 m cable, so it may well pass at its own connector, but ES-014 judges it at the laptop end. That rules it out.

- **C and D** meet every Required and Target limit.

- **E** meets both efficiency targets but draws 8.2 W with the cart empty, 0.27 W a bay against a Target of 0.15 W. No Required limit applies to it.

#### 4. One outlet, and heat

ES-014 allows 12 A continuous on a 15 A plug. I used the highest one-minute reading in the log, 36.2 W a bay, and added the input currents directly.

(picture: Bar chart: A 18.5 A, B 19.0 A, C 18.4 A, D 10.4 A, E 10.6 A, against a 12 A limit.)

**Figure 4**. Cart current with every bay charging. A, B and C are over 12 A, so they need the CC-2 two-bank sequencer.

Option D draws 10.4 A with all 30 bays on, so it does not need the sequencer. **No adapter without PFC can do this.** C is nearly as efficient as D and still draws 18.4 A. With the sequencer, A, B and C run at 9.2 to 9.5 A per bank.

**What it does for the wait.** In the log a laptop needs about two hours to fill. If bank 2 waits for bank 1 to finish, the last laptops today are full about four hours after docking. With option D all 30 would be full in about two. I did not have the CC-2 switching settings, so check the four hours before quoting it.

**How much room option D has.** At 40 W a bay the cart draws 11.4 A, and it reaches 12 A at 42 W. At 45 W it draws 12.8 A, over the limit. Each port can supply 50 W, and five fully loaded chargers draw 14.2 A. With the sequencer gone, nothing in the cart prevents that. A school with higher-power laptops would need a power cap in the charger or a two-bank version.

| **Option** | **Hottest, C** | **Margin, C** | **Where**                        | **Note**                                     |
|------------|----------------|---------------|----------------------------------|----------------------------------------------|
| A          | 68.5           | 6.5           | Adapter top, mid shelf           |                                              |
| B          | 73.0           | 2.0           | Adapter top, mid shelf           | Warm smell in the first hour                 |
| C          | 66.0           | 9.0           | Adapter face by the AC pins      |                                              |
| **D**      | **70.5**       | **4.5**       | **Case top, over the PFC stage** | **Tested with the maker’s 1/2 in. standoff** |
| E          | 64.0           | 11.0          | Bulk supply case, near the fan   | Fan can be heard; modules 58 C at most       |

**Table 4**. Yearly energy per cart, kWh

All five pass. Option D passed with the 1/2 in. standoff in place, so the standoff must go on the cart drawing.

#### 5. Yearly energy

The log was run through each option’s measured curve minute by minute, then scaled to Peggy’s typical year: 178 school days, 97 weekend and break days with laptops docked, and 90 summer days empty. The sequencer is counted where one is fitted. It draws 1.80 W all year, whether or not it is switching.

(picture: Stacked columns of yearly kWh: A 385, B 406, C 370, D 351, E 418. The 307 kWh into the laptops is the same for all.)

**Figure 5**. Yearly energy per cart at the wall cord

|                            | **A** | **B** | **C** | **D** | **E** |
|----------------------------|-------|-------|-------|-------|-------|
| Delivered to the laptops   | 306.9 | 306.9 | 306.9 | 306.9 | 306.9 |
| Lost in the chargers       | 62.3  | 83.6  | 47.5  | 44.4  | 111.3 |
| Used by the CC-2 sequencer | 15.8  | 15.8  | 15.8  | 0.0   | 0.0   |
| All losses                 | 78.0  | 99.3  | 63.3  | 44.4  | 111.3 |
| **Total at the wall**      | 385.0 | 406.3 | 370.2 | 351.4 | 418.3 |
| Saved against today’s cart | 0.0   | -21.3 | 14.7  | 33.6  | -33.3 |
| Saved, %                   | 0.0%  | -5.5% | 3.8%  | 8.7%  | -8.6% |

**Table 5**. Our cost per cart and payback, from Henry’s quotes of 8 April 2026 and \$0.108 per kWh

Option D saves 33.6 kWh a year, 8.7% of today’s total. Nearly half of that, 15.8 kWh, comes from dropping the sequencer. The better charger gives the other 17.8 kWh.

Option E uses more than today’s cart despite good efficiency at full load. Its bulk supply is sized for 1,500 W and spends most of the year carrying under 30 W, where the chain is only about 66% efficient.

#### 6. Cost and payback

|                        | **A**        | **B**        | **C**        | **D**        | **E**        |
|------------------------|--------------|--------------|--------------|--------------|--------------|
| Chargers               | \$426.00     | \$355.50     | \$552.00     | \$545.00     | \$640.00     |
| CC-2 sequencer         | \$41.50      | \$41.50      | \$41.50      | not needed   | not needed   |
| **Cost per cart**      | **\$467.50** | **\$397.00** | **\$593.50** | **\$545.00** | **\$640.00** |
| Change from today      | \-           | -\$70.50     | +\$126.00    | +\$77.50     | +\$172.50    |
| Electric bill per year | \$41.58      | \$43.88      | \$39.99      | \$37.95      | \$45.17      |
| Saved per year         | \-           | -\$2.30      | \$1.59       | \$3.63       | -\$3.60      |
| Payback                | \-           | n/a          | 79 years     | 21 years     | never        |

**Table 6**. Brochure wording

B has no payback to work out: it is cheaper to buy, but adds \$2.30 a year to the bill. C never pays back within its life, and E never pays back at all.

Over 8 years option D saves a school \$29.03 in electricity, against \$77.50 of extra cost to us. Any markup makes the payback longer. Electricity would have to cost about \$0.29 per kWh, nearly three times the survey average, for it to pay back in 8 years.

**For Henry.** The quotes assume 5,000 bays a year. Our 2025 shipments were 1,140 carts, or 34,200 bays, so there is a case for a better price if option D goes across the line. At \$99.31 a charger the cart pays back in 8 years. At \$93.50 it costs the same as today’s. At the quoted \$109, converting every 2025 cart would have cost us about \$88,350 more a year.

#### 7. What the brochure can say

| **Wording**                                                                        | **Use it?**         | **Why**                                                                                                                           |
|------------------------------------------------------------------------------------|---------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| “Uses up to 40% less energy”                                                       | No                  | The calculated figure is 8.7%. The laptops take 80% of the electricity whatever the charger.                                      |
| “Uses about 8% less electricity than our current CT-30 over a typical school year” | **Yes**             | Rounded down from 8.7%. It ranges from 7.5% to 9.9% as battery level, weekends and summer storage change.                         |
| “Wastes about 40% less electricity”                                                | Better not          | True of losses alone (78 down to 44 kWh, 43%), and maybe where the draft came from. Most buyers will read it as 40% off the bill. |
| “Charges all 30 laptops at once from one standard 15 amp outlet”                   | After the cart test | This is the stronger selling point. Add “with laptops that charge at up to 40 W.”                                                 |

**Table 7**. Tests I would want before production of option D

The 8% claim holds only against the current CT-30 with its sequencer fitted, and an option D cart without one. If a two-bank version of option D is ever sold, it needs its own number. Avoid any wording that suggests we certified the charger. ES-014 is a screening standard.

#### 8. Recommendation and what to test first

**Choose option D and place the sample order.** I suggest ten chargers, enough for two carts. Harwick’s quoted lead time is 10 weeks, so Henry should ask whether samples ship sooner.

**Why not the others**

- **A, today’s adapter:** cheaper and allowed to stay, but it keeps the two-bank wait. If single-outlet charging is not worth \$77.50 a cart to us, keep A. The electric saving alone does not justify a change.

- **B, value 65 W:** the cheapest, but it misses Required, uses more electricity than today, and ran within 2 C of the heat limit.

- **C, GaN 65 W:** a good adapter, but it costs \$48.50 more per cart than D, saves less than half as much, and still needs two banks.

- **E, 48 V bus:** the most expensive, and it would raise a school’s bill. It is worth another look only if a bulk supply with much lower idle draw turns up.

**Not tested**

No complete cart has been run on an outlet. Cart current, the yearly figures and option E’s chain are all calculated from single-unit sweeps. One laptop model stands in for all 30 bays, and only one bulk supply was available for E. All tests were at 115 V with the six ports of option D loaded equally.

| **Test**                                                                                  | **Why**                                                               | **Looking for**                               |
|-------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------|
| Full cart, 30 laptops from about 35%, one outlet, logged overnight beside a current CT-30 | Confirms both brochure claims on a real cart                          | 12 A or less; a saving near 8%                |
| The same cart at 108 V                                                                    | Low school wiring voltage raises the current; expect about 11 A       | 12 A or less                                  |
| Laptops that charge above 40 W; ask Harwick about a port power cap                        | The cart passes 12 A at about 42 W a bay                              | A cap that holds, or a published laptop limit |
| Some ports full, some charging, some empty                                                | The sweeps loaded all six ports equally                               | Efficiency close to the curves used here      |
| Heat with ports at 50 W, and standoff left out                                            | Margin is 4.5 C at 36 W; a missed standoff is a likely build error    | 75 C or less, or a design that cannot omit it |
| Switch-on surge and leakage current, five chargers on one GFCI outlet                     | Five PFC inputs switch on together; a trip leaves the whole cart dead | No nuisance trips                             |
| Safety and EMC review of the cart without CC-2                                            | Input rating and emissions change; the five labels add up to 18 A     | Cart rating label agreed with the test lab    |

Also note that one failed charger takes out six bays, where one failed adapter takes out one. Ask Harwick for reliability data and warranty terms with the samples.

#### 9. Method notes and assumptions

- **Today’s cart has the CC-2 sequencer.** Peggy’s note describes a two-bank wait, and option A needs it at 18.5 A. Without it the saving would be 4.8%, not 8.7%.

- **Full-laptop days** use the average power after the battery reaches 100%, wake-ups included (ES-014 6.2). Summer and empty hours use no-load power.

- **Sequencer timing** is ignored in the energy figures, per the note in Peggy’s spreadsheet.

- **Option E** leaves out loss in the 48 V cart wiring, which was not measured. The real figure would be slightly worse.

- **Costs** are ours, at quoted volume. Outlet strips, cords and cables are left out because Henry says they come out about even.

- **Sample spread** is small: for A and D, the two samples agree within 0.3% at charging loads and 0.7% at standby loads. An error of 0.3% on each, in opposite directions, puts the saving between 8.2% and 9.3%.

The calculation workbook, CT-30_charger_calculations.xlsx, goes with this report. Its Summary tab lists each headline figure and the cell it comes from. The Bench data tab keeps the same rows and columns as Edward’s file, so any number can be followed back to a reading.
