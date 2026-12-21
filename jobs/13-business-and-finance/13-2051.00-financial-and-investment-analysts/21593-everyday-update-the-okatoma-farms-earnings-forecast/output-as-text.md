# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OKFI\_model\_Feb2026.xlsx

[Open the file](output/OKFI_model_Feb2026.xlsx) · Excel workbook, 57 KB

**Sheet: Notes**

| OKFI model - conventions |   |
|---|---|
| Company | Okatoma Farms, Inc. (Nasdaq: OKFI), Collins, Mississippi. Big-bird deboning and retail tray pack. Calendar fiscal year. |
| Layout | Cases drives the price levels, Deck turns them into a basket and a feed cost, Model runs to EPS and net debt. When a year is added, add its block to Deck, Model and Cases in the same row order. |
| Actuals | From the company's release. Pounds, sales by line, cost of sales, feed cost per processed pound, delivered corn and meal, profit sharing and cash items are all disclosed each quarter. Figures in \$ millions. |
| Quotes | Tidewater Protein Report. Quarter = simple average of the three monthly averages. Current quarter = what has printed so far plus a view on the rest; later quarters = annual level on Cases x seasonal index. |
| Annual levels | Analyst's call. Start from the latest quarter with the season taken out, then lean on chick placements, the hatching flock and cold storage. Rule of thumb: 1% more industry pounds takes 3% to 4% off the breast quote, other things equal. |
| Seasonal index | Average of normal years. 2020, 2021 and 2022 are left out. Refresh once a year when the fourth quarter is complete. |
| Realization | Company price less our basket. Estimate = average of the last eight quarters, rounded to a tenth. |
| Grain | Board settlements: 1Q = March, 2Q = average of May and July, 3Q = September, 4Q = December. Add delivered basis. Corn or meal the company says it has priced goes in at its delivered cost, the rest at the board plus basis. |
| Feed lag | Feed in cost of sales = 40% of this quarter's delivered grain and 60% of last quarter's. Usage per processed pound: 0.027 bu corn, 0.00026 ton (0.52 lb) meal. |
| One-offs | Inventory write-downs to net realizable value and plant start-up costs go on row 23 of Model so they stay out of the per-pound run rate. They are NOT added back to adjusted EPS, same as the company. Legal, insurance and similar items go on row 28 and are added back. |
| Profit sharing | 5% of operating profit before profit sharing and unusual items. Nothing in a loss quarter. |
| Full-year EPS | Sum of the quarters. Can differ by a few cents from the company's annual figure, which uses the annual share count. |
| Interest | \$0.4 million of fees a quarter plus 6.5% a year on opening net debt. |
| Estimate changes | Keep the old numbers when rolling, so the note can show old and new. Add a line to Est log each time. |
| February 2026 roll | Columns W to AA added on Deck and Model for 2027; 2027 rows added on Cases. 2025 added to the seasonal index. Rows 59 to 64 added under Model for the leverage test and share count. No existing row on Deck or Model moved. |
| New tabs | Price build: where the breast, tender, wing and leg levels come from, and the current-quarter build. Roll Feb-26: old against new against Street, sources for the inputs, and tie-outs. |

**Sheet: Cases**

| OKFI - price cases (annual level of the quote, c/lb) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Case running (1 = base, 2 = low, 3 = high) |   | 1 |   |   |   |   |
| Quote | Year | Base | Low | High | Running | Year avg in Deck |
| Jumbo boneless breast | 2026 | 162 | 140 | 184 | 162 | 163.395 |
| Tenders, jumbo | 2026 | 183 | 163 | 203 | 183 | 184.803 |
| Wings, jumbo | 2026 | 106 | 96 | 118 | 106 | 105.615 |
| Leg quarters, bulk | 2026 | 44.5 | 42 | 47 | 44.5 | 44.3673 |
| Jumbo boneless breast | 2027 | 167 | 140 | 200 | 167 | 167 |
| Tenders, jumbo | 2027 | 187 | 163 | 216 | 187 | 187 |
| Wings, jumbo | 2027 | 109 | 96 | 122 | 109 | 109 |
| Leg quarters, bulk | 2027 | 45 | 42 | 48 | 45 | 45 |
| 2026 levels drive 2Q26 to 4Q26. 1Q26 is half printed and comes from Price build, by case. Where each level comes from is on Price build. |   |   |   |   |   |   |
| Output by case (values pasted from Model, 19-Feb-26) |   |   |   |   |   |   |
|   | Year | Base | Low | High | Running now | Ties to paste? |
| Net sales, \$mm | 2026 | 1792.07 | 1693.54 | 1892.43 | 1792.07 | OK |
| Adjusted EBITDA, \$mm | 2026 | 133.485 | 37.8994 | 230.298 | 133.485 | OK |
| Adjusted EPS, \$ | 2026 | 0.5394 | -2.225 | 3.3356 | 0.5394 | OK |
| Net debt, year end, \$mm | 2026 | 209.58 | 283.531 | 134.505 | 209.58 | OK |
| Net sales, \$mm | 2027 | 1872.59 | 1708.53 | 2064.2 | 1872.59 | OK |
| Adjusted EBITDA, \$mm | 2027 | 137.138 | -23.0545 | 321.322 | 137.138 | OK |
| Adjusted EPS, \$ | 2027 | 0.3979 | -4.404 | 5.8856 | 0.3979 | OK |
| Net debt, year end, \$mm | 2027 | 259.266 | 461.67 | 36.9856 | 259.266 | OK |
| Adjusted EPS by quarter (values pasted from Model, 19-Feb-26) |   |   |   |   |   |   |
|   |   | Base | Low | High | Running now |   |
| 1Q26E |   | 0.0608 | -0.0653 | 0.1791 | 0.0608 |   |
| 2Q26E |   | 1.0271 | 0.1837 | 1.8867 | 1.0271 |   |
| 3Q26E |   | 0.5431 | -0.4099 | 1.4978 | 0.5431 |   |
| 4Q26E |   | -1.0916 | -1.9336 | -0.2279 | -1.0916 |   |
| 1Q27E |   | -0.4736 | -1.5734 | 0.7524 | -0.4736 |   |
| 2Q27E |   | 1.1576 | -0.1571 | 2.6926 | 1.1576 |   |
| 3Q27E |   | 0.6997 | -0.6007 | 2.186 | 0.6997 |   |
| 4Q27E |   | -0.9858 | -2.0728 | 0.2546 | -0.9858 |   |
| Old numbers: output by case as of 12-Nov-25 |   |   |   |   |   |   |
|   | Year | Base | Low | High |   |   |
| Net sales, \$mm | 2026 | 1953 | 1817 | 2082 |   |   |
| Adjusted EBITDA, \$mm | 2026 | 281 | 151 | 403 |   |   |
| Adjusted EPS, \$ | 2026 | 4.88 | 1.1 | 8.41 |   |   |
| Net debt, year end, \$mm | 2026 | 65 | 166 | -30 |   |   |
| Breast level, c/lb | 2026 | 188 | 163 | 212 |   |   |

**Sheet: Deck**

| Okatoma Farms (OKFI) - price and grain deck |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Last rolled 19-Feb-26. Blue = input, black = formula, green = link to another tab, shaded = estimate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | 1Q23 | 2Q23 | 3Q23 | 4Q23 | FY23 | 1Q24 | 2Q24 | 3Q24 | 4Q24 | FY24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 |
| Wholesale quotes (Tidewater, c/lb) - column B = share of big-bird pound |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Jumbo boneless breast | 0.26 | 121.08 | 145.92 | 141.92 | 117.92 | 131.71 | 148 | 214 | 205 | 158.08 | 181.27 | 196 | 262 | 228 | 139.58 |
| Tenders, jumbo | 0.05 | 150 | 171.92 | 168 | 147.92 | 159.46 | 165 | 218 | 228 | 188 | 199.75 | 205 | 252 | 238.08 | 168 |
| Wings, jumbo | 0.1 | 94 | 92 | 107.92 | 112 | 101.48 | 171.92 | 195.08 | 205 | 180 | 188 | 165 | 118 | 107.92 | 104 |
| Leg quarters, bulk | 0.42 | 40 | 44.92 | 42 | 37 | 40.98 | 40.08 | 45 | 46 | 42 | 43.27 | 44 | 51 | 48 | 41 |
| Other parts (rib, frame, giblets) | 0.17 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| Big-bird market basket | c/lb | 67.7308 | 77.1516 | 76.2812 | 67.3452 | 72.1272 | 83.3056 | 107.498 | 107.07 | 88.6908 | 96.6411 | 98.74 | 116.49 | 104.686 | 74.8608 |
| Corn (\$/bu) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CBOT futures, quarter average | \$/bu | 6.71 | 6.18 | 4.96 | 4.71 | 5.64 | 4.31 | 4.45 | 3.98 | 4.27 | 4.2525 | 4.79 | 4.52 | 4.03 | 4.28 |
| Delivered basis | \$/bu | 0.73 | 0.77 | 0.75 | 0.71 | 0.74 | 0.71 | 0.69 | 0.71 | 0.68 | 0.6975 | 0.68 | 0.69 | 0.67 | 0.63 |
| Share of needs already priced | % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivered cost of priced corn | \$/bu |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corn, delivered | \$/bu | 7.44 | 6.95 | 5.71 | 5.42 | 6.38 | 5.02 | 5.14 | 4.69 | 4.95 | 4.95 | 5.47 | 5.21 | 4.7 | 4.91 |
| Soybean meal (\$/ton) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CBOT futures, quarter average | \$/ton | 479 | 432 | 418 | 437 | 441.5 | 346 | 361 | 322 | 297 | 331.5 | 299 | 291 | 284 | 309 |
| Delivered basis | \$/ton | 26 | 27 | 26 | 26 | 26.25 | 26 | 25 | 26 | 25 | 25.5 | 25 | 25 | 26 | 25 |
| Share of needs already priced | % |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivered cost of priced meal | \$/ton |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Soybean meal, delivered | \$/ton | 505 | 459 | 444 | 463 | 467.75 | 372 | 386 | 348 | 322 | 357 | 324 | 316 | 310 | 334 |
| Feed cost per processed pound (c/lb) - column B = usage per processed pound |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corn (40% this quarter, 60% last) | 0.027 | 20.2176 | 19.5588 | 17.4258 | 15.1038 | 18.0693 | 14.202 | 13.6836 | 13.392 | 12.9438 | 13.5519 | 13.9266 | 14.4882 | 13.5162 | 12.9168 |
| Soybean meal (40% / 60%) | 0.0003 | 12.3968 | 12.6516 | 11.778 | 11.7416 | 12.1406 | 11.0916 | 9.8176 | 9.6408 | 8.7776 | 9.8251 | 8.3928 | 8.3408 | 8.1536 | 8.3096 |
| Other ingredients and milling | c/lb | 5.3056 | 5.2196 | 5.0762 | 5.1246 | 5.1805 | 5.0464 | 4.9388 | 5.0172 | 4.9686 | 4.9925 | 5.0806 | 5.011 | 4.9602 | 5.0436 |
| Feed cost per processed pound | c/lb | 37.92 | 37.43 | 34.28 | 31.97 | 35.3904 | 30.34 | 28.44 | 28.05 | 26.69 | 28.3694 | 27.4 | 27.84 | 26.63 | 26.27 |
| Grain strip: CBOT settlements of 13-Feb-26. Basis and priced share per company on the 4Q25 call; same basis carried through 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Model**

| Okatoma Farms (OKFI) - quarterly earnings model (\$ millions unless noted) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Last rolled 19-Feb-26. Blue = input, black = formula, green = link to another tab, shaded = estimate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Unit | 1Q23 | 2Q23 | 3Q23 | 4Q23 | FY23 | 1Q24 | 2Q24 | 3Q24 | 4Q24 | FY24 | 1Q25 | 2Q25 | 3Q25 | 4Q25 |
| Pounds processed and sold (millions) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Big-bird deboning | mm lb | 286.4 | 296.1 | 301.7 | 292.8 | 1177 | 295.2 | 304.6 | 310.9 | 302.3 | 1213 | 304.1 | 314.8 | 321.5 | 311.6 |
| Retail tray pack | mm lb | 158.9 | 162.4 | 161 | 159.7 | 642 | 160.8 | 164.9 | 163.7 | 162.2 | 651.6 | 162.6 | 166.8 | 165.9 | 164.1 |
| Total pounds | mm lb | 445.3 | 458.5 | 462.7 | 452.5 | 1819 | 456 | 469.5 | 474.6 | 464.5 | 1864.6 | 466.7 | 481.6 | 487.4 | 475.7 |
| change from a year ago | % |   |   |   |   |   | 0.024 | 0.024 | 0.0257 | 0.0265 | 0.0251 | 0.0235 | 0.0258 | 0.027 | 0.0241 |
| Price (c/lb) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Big-bird market basket (Deck) | c/lb | 67.7308 | 77.1516 | 76.2812 | 67.3452 | 72.1966 | 83.3056 | 107.498 | 107.07 | 88.6908 | 96.8137 | 98.74 | 116.49 | 104.686 | 74.8608 |
| Realization over / (under) basket | c/lb | 0.6404 | 1.8687 | 1.0393 | 0.1681 | 0.9342 | 0.8821 | 2.5936 | 1.7981 | 0.7118 | 1.5042 | 1.1738 | 2.8705 | 1.9896 | 0.7897 |
| Big-bird realized price | c/lb | 68.3712 | 79.0203 | 77.3205 | 67.5133 | 73.1308 | 84.1877 | 110.092 | 108.868 | 89.4026 | 98.3179 | 99.9138 | 119.361 | 106.676 | 75.6505 |
| Tray pack realized price | c/lb | 109.792 | 109.429 | 108.801 | 108.513 | 109.134 | 110.628 | 112.372 | 113.548 | 113.919 | 112.622 | 115.135 | 116.915 | 116.555 | 114.747 |
| Income statement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Big-bird deboning sales | \$mm | 195.815 | 233.979 | 233.276 | 197.679 | 860.749 | 248.522 | 335.339 | 338.471 | 270.264 | 1192.6 | 303.838 | 375.747 | 342.962 | 235.727 |
| Retail tray pack sales | \$mm | 174.46 | 177.713 | 175.169 | 173.296 | 700.638 | 177.89 | 185.302 | 185.878 | 184.777 | 733.847 | 187.209 | 195.014 | 193.364 | 188.3 |
| Other sales | \$mm | 2.714 | 2.852 | 2.791 | 2.688 | 11.045 | 2.411 | 2.366 | 2.403 | 2.457 | 9.637 | 2.512 | 2.498 | 2.571 | 2.463 |
| Net sales | \$mm | 372.989 | 414.544 | 411.236 | 373.663 | 1572.43 | 428.823 | 523.007 | 526.752 | 457.498 | 1936.08 | 493.559 | 573.259 | 538.897 | 426.49 |
| Feed in cost of sales | \$mm | 168.858 | 171.617 | 158.614 | 144.664 | 643.752 | 138.35 | 133.526 | 133.125 | 123.975 | 528.976 | 127.876 | 134.077 | 129.795 | 124.966 |
| Non-feed cost of sales, before one-offs | \$mm | 248.864 | 252.343 | 253.315 | 249.964 | 1004.49 | 265.098 | 268.672 | 270.515 | 267.209 | 1071.49 | 279.773 | 284.058 | 286.809 | 282.506 |
| One-offs in cost of sales (NRV, start-up) | \$mm | 0 | 0 | 0 | 5.1 | 5.1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.3 |
| Cost of sales | \$mm | 417.722 | 423.96 | 411.929 | 399.728 | 1653.34 | 403.448 | 402.198 | 403.64 | 391.184 | 1600.47 | 407.649 | 418.135 | 416.604 | 411.772 |
| Gross profit | \$mm | -44.733 | -9.416 | -0.693 | -26.065 | -80.907 | 25.375 | 120.809 | 123.112 | 66.314 | 335.61 | 85.91 | 155.124 | 122.293 | 14.718 |
| SG&amp;A before profit sharing | \$mm | 14.989 | 14.98 | 15.334 | 15.195 | 60.498 | 15.914 | 16.158 | 15.946 | 16.432 | 64.45 | 16.8 | 16.828 | 17.116 | 17.239 |
| Profit sharing | \$mm | 0 | 0 | 0 | 0 | 0 | 0.474 | 5.235 | 5.356 | 2.496 | 13.561 | 3.456 | 6.911 | 5.26 | 0 |
| Unusual items, (income) / expense | \$mm | 0 | 0 | 8.4 | 0 | 8.4 | 0 | 0 | -3.6 | 0 | -3.6 | 0 | 0 | 0 | 11.5 |
| Operating income | \$mm | -59.722 | -24.396 | -24.427 | -41.26 | -149.805 | 8.987 | 99.416 | 105.41 | 47.386 | 261.199 | 65.654 | 131.385 | 99.917 | -14.021 |
| Net interest expense | \$mm | 1.407 | 2.809 | 3.48 | 3.76 | 11.456 | 4.446 | 4.603 | 3.86 | 3.048 | 15.957 | 2.602 | 2.722 | 2.128 | 1.415 |
| Pretax income | \$mm | -61.129 | -27.205 | -27.907 | -45.02 | -161.261 | 4.541 | 94.813 | 101.55 | 44.338 | 245.242 | 63.052 | 128.663 | 97.789 | -15.436 |
| Income tax | \$mm | -14.732 | -6.475 | -6.586 | -10.94 | -38.733 | 1.085 | 22.471 | 23.864 | 10.375 | 57.795 | 15.006 | 30.364 | 22.98 | -3.535 |
| Net income | \$mm | -46.397 | -20.73 | -21.321 | -34.08 | -122.528 | 3.456 | 72.342 | 77.686 | 33.963 | 187.447 | 48.046 | 98.299 | 74.809 | -11.901 |
| Diluted shares | mm | 27.42 | 27.43 | 27.45 | 27.46 | 27.44 | 27.69 | 27.7 | 27.71 | 27.65 | 27.6875 | 27.52 | 27.29 | 27.04 | 26.71 |
| EPS, as reported | \$ | -1.6921 | -0.7557 | -0.7767 | -1.2411 | -4.4656 | 0.1248 | 2.6116 | 2.8035 | 1.2283 | 6.7683 | 1.7459 | 3.602 | 2.7666 | -0.4456 |
| EPS, adjusted (unusual items out at 24% tax) | \$ | -1.6921 | -0.7557 | -0.5442 | -1.2411 | -4.2331 | 0.1248 | 2.6116 | 2.7048 | 1.2283 | 6.6696 | 1.7459 | 3.602 | 2.7666 | -0.1183 |
| Non-feed cost of sales per pound | c/lb | 55.8869 | 55.0367 | 54.7472 | 55.2406 | 55.2219 | 58.1354 | 57.2252 | 56.9985 | 57.5261 | 57.4651 | 59.9471 | 58.9821 | 58.8448 | 59.3873 |
| Tax rate | % | 0.241 | 0.238 | 0.236 | 0.243 | 0.2402 | 0.2389 | 0.237 | 0.235 | 0.234 | 0.2357 | 0.238 | 0.236 | 0.235 | 0.229 |
| EBITDA |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Depreciation and amortization | \$mm | 21.355 | 21.639 | 21.859 | 22.216 | 87.069 | 22.418 | 22.628 | 22.849 | 23.137 | 91.032 | 23.486 | 23.787 | 24.086 | 24.385 |
| Adjusted EBITDA | \$mm | -38.367 | -2.757 | 5.832 | -19.044 | -54.336 | 31.405 | 122.044 | 124.659 | 70.523 | 348.631 | 89.14 | 155.172 | 124.003 | 21.864 |
| margin on net sales | % | -0.1029 | -0.0067 | 0.0142 | -0.051 | -0.0346 | 0.0732 | 0.2334 | 0.2367 | 0.1541 | 0.1801 | 0.1806 | 0.2707 | 0.2301 | 0.0513 |
| per pound | c/lb | -8.616 | -0.6013 | 1.2604 | -4.2086 | -2.9871 | 6.8871 | 25.9945 | 26.2661 | 15.1826 | 18.6974 | 19.1001 | 32.2201 | 25.4417 | 4.5962 |
| Cash and net debt |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Adjusted EBITDA | \$mm | -38.367 | -2.757 | 5.832 | -19.044 | -54.336 | 31.405 | 122.044 | 124.659 | 70.523 | 348.631 | 89.14 | 155.172 | 124.003 | 21.864 |
| Interest and tax expense | \$mm | 13.325 | 3.666 | 3.106 | 7.18 | 27.277 | -5.531 | -27.074 | -27.724 | -13.423 | -73.752 | -17.608 | -33.086 | -25.108 | 2.12 |
| Unusual items, working capital and other | \$mm | -19 | 9.4 | 9.1 | 5.6 | 5.1 | -8.9 | -15.9 | 0.3 | 16.1 | -8.4 | -18.4 | -13.3 | 9.3 | 3.7 |
| Cash from operations | \$mm | -44.042 | 10.309 | 18.038 | -6.264 | -21.959 | 16.974 | 79.07 | 97.235 | 73.2 | 266.479 | 53.132 | 108.786 | 108.195 | 27.684 |
| Capital spending | \$mm | -31.4 | -38.7 | -27.9 | -22.3 | -120.3 | -18.8 | -21.4 | -26 | -29.7 | -95.9 | -33.1 | -36.5 | -38.4 | -42.2 |
| Free cash flow | \$mm | -75.442 | -28.391 | -9.862 | -28.564 | -142.259 | -1.826 | 57.67 | 71.235 | 43.5 | 170.579 | 20.032 | 72.286 | 69.795 | -14.516 |
| Dividends | \$mm | -10.968 | -10.972 | -10.98 | -10.984 | -43.904 | -10.992 | -10.996 | -11 | -10.976 | -43.964 | -12.016 | -11.915 | -11.805 | -11.752 |
| Share repurchases | \$mm | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.2 | -9.8 | -16 | -14.5 | -21.3 | -18.9 | 0 |
| Dividend per share | \$ | 0.4 | 0.4 | 0.4 | 0.4 | 1.6 | 0.4 | 0.4 | 0.4 | 0.4 | 1.6 | 0.44 | 0.44 | 0.44 | 0.44 |
| Net debt / (cash), end of period | \$mm | 147.81 | 187.173 | 208.015 | 247.563 | 247.563 | 260.381 | 213.707 | 159.672 | 136.948 | 136.948 | 143.432 | 104.361 | 65.271 | 91.539 |
| Memo (added Feb-26) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Net debt / that year's adjusted EBITDA | x |   |   |   |   | n.m. |   |   |   |   | 0.3928 |   |   |   |   |
| Net debt / trailing four quarters | x |   |   |   | n.m. |   | 16.8684 | 1.5239 | 0.6163 | 0.3928 |   | 0.353 | 0.2375 | 0.1487 | 0.2346 |
| Adjusted EPS, trailing four quarters | \$ |   |   |   | -4.2331 |   | -2.4162 | 0.9512 | 4.2002 | 6.6696 |   | 8.2906 | 9.281 | 9.3428 | 7.9961 |
| Basic shares, estimate quarters | mm | 26.71 | Company: 26.71 in 4Q25; "in a profitable quarter add about 200,000". A loss quarter uses basic. |   |   |   |   |   |   |   |   |   |   |   |   |
| Dilution in a profitable quarter | mm | 0.2 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Price build**

| OKFI - where the price levels come from (c/lb) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blue = input, black = formula, green = link. Quotes: Tidewater, pulled 13-Feb-26. 1Q26 here feeds column R of Deck; the levels are typed on Cases. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Current quarter: printed so far plus a view on the rest |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote | Jan actual | Wk 6-Feb | Wk 13-Feb | Feb base | Feb low | Feb high | Mar base | Mar low | Mar high | 1Q26 base | 1Q26 low | 1Q26 high | Running |
| Jumbo boneless breast | 146.5 | 150 | 153.5 | 153 | 152 | 154 | 161 | 150 | 170 | 153.5 | 149.5 | 156.833 | 153.5 |
| Tenders, jumbo | 171 | 173 | 174 | 174 | 173 | 175 | 179 | 172 | 185 | 174.667 | 172 | 177 | 174.667 |
| Wings, jumbo | 109 | 112 | 108 | 109 | 108 | 110 | 108 | 104 | 114 | 108.667 | 107 | 111 | 108.667 |
| Leg quarters, bulk | 40.75 | 41.5 | 42 | 41.8 | 41.5 | 42 | 42.3 | 41.5 | 43.5 | 41.6167 | 41.25 | 42.0833 | 41.6167 |
| Breast: March has run 8% to 18% over February in 2019, 2023, 2024 and 2025. Base takes 5%, because there is a lot of breast in the freezer. Low has March slipping back; high has the normal rise. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Season taken out, and the level used |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quote | 4Q25 actual | 4Q index | 4Q25 level | 1Q26 base | 1Q index | 1Q26 level | Average | 2026 base | vs average | 2027 base |   |   |   |
| Jumbo boneless breast | 139.58 | 0.8235 | 169.502 | 153.5 | 0.9131 | 168.111 | 168.806 | 162 | -0.0403 | 167 |   |   |   |
| Tenders, jumbo | 168 | 0.8902 | 188.718 | 174.667 | 0.9151 | 190.881 | 189.799 | 183 | -0.0358 | 187 |   |   |   |
| Wings, jumbo | 104 | 0.9933 | 104.699 | 108.667 | 1.0397 | 104.519 | 104.609 | 106 | 0.0133 | 109 |   |   |   |
| Leg quarters, bulk | 41 | 0.9159 | 44.7659 | 41.6167 | 0.9471 | 43.9395 | 44.3527 | 44.5 | 0.0033 | 45 |   |   |   |
| Tenders are marked down with breast. Wings and leg quarters stay about where they are with the season out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Breast, step by step |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Value | Why |   |   |   |   |   |   |   |   |   |   |   |
| Start: average of the two season-adjusted quarters | 168.806 | Two separate reads, both near 169c. October on its own was about 180c on the November index. |   |   |   |   |   |   |   |   |   |   |   |
| 4Q25 production, mm lb | 11851 | Tidewater, October to December. |   |   |   |   |   |   |   |   |   |   |   |
| 4Q share of a normal year | 0.2437 | 2023 and 2024. |   |   |   |   |   |   |   |   |   |   |   |
| Tidewater 2026 production forecast, mm lb | 48990 | +1.7% on 2025. Issued 10-Feb-26. |   |   |   |   |   |   |   |   |   |   |   |
| 2026 forecast over the 4Q25 pace | 0.0074 | Most of the growth is already in the fourth quarter price, so we charge only for this much. |   |   |   |   |   |   |   |   |   |   |   |
| Price move per 1% more supply | -3.5 | House rule is 3% to 4% off the quote. |   |   |   |   |   |   |   |   |   |   |   |
| More chicken, c/lb | -4.386 |   |   |   |   |   |   |   |   |   |   |   |   |
| Breast in the freezer over a year ago, mm lb | 53 | End January: 261 against 208, up 25%. |   |   |   |   |   |   |   |   |   |   |   |
| Breast share of industry pounds | 0.25 | Our assumption, from the breast share of a big bird on column B of Deck. |   |   |   |   |   |   |   |   |   |   |   |
| Freezer, c/lb | -2.5567 | That meat has to be sold this year, on top of production. |   |   |   |   |   |   |   |   |   |   |   |
| 2026 level, worked | 161.864 | Typed on Cases as 162. |   |   |   |   |   |   |   |   |   |   |   |
| Freezer overhang gone by 2027, c/lb | 2.5567 | Extra stocks sold through 2026. |   |   |   |   |   |   |   |   |   |   |   |
| 2027 supply below Tidewater | -0.005 | Tidewater has +0.8%, about what the population adds (per capita 104.3 to 104.4 lb), so no charge for that. The hatching flock is 1.1% smaller than a year ago and few in the industry would make money this fall on these prices, so we take half a point off. |   |   |   |   |   |   |   |   |   |   |   |
| Less chicken, c/lb | 2.8326 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2027 level, worked | 167.253 | Typed on Cases as 167. This is the softest number in the file: the house rule on Tidewater's growth, with nothing for the flock or the population, gives about 160c. |   |   |   |   |   |   |   |   |   |   |   |
| 4. Low and high |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Low: 140c both years. The spring rise stalls and the fall looks like 2023, when breast averaged 132c. No recovery in 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| High: 184c then 200c. 2026 looks like 2024 (181c) and 2027 gets back near 2025 (206c). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. What the refreshed season does |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breast index | 1Q | 2Q | 3Q | 4Q |   |   |   |   |   |   |   |   |   |
| With 2025 (used) | 0.9131 | 1.1842 | 1.0793 | 0.8235 |   |   |   |   |   |   |   |   |   |
| Without 2025 (November file) | 0.9009 | 1.1557 | 1.0708 | 0.8725 |   |   |   |   |   |   |   |   |   |
| 2026 level and 4Q26 breast, with 2025 | 162 |   |   | 133.402 |   |   |   |   |   |   |   |   |   |
| Same method and mark-down, without 2025 | 158.517 |   |   | 138.312 |   |   |   |   |   |   |   |   |   |
| 2025 fell harder in the fall than a normal year, so adding it deepens the fourth quarter. Left out, the 2026 level would start lower but the fall would be milder: 4Q26 EPS about (0.83) instead of (1.09), 1Q27 about (0.74) instead of (0.47), FY26 about the same. 4Q26 is the low either way. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. If breast is different (all other inputs as base; values pasted 19-Feb-26) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breast level in both 2026 and 2027, c/lb | FY26 EPS | FY26 EBITDA | 4Q26 EPS | FY26 ND/EBITDA | FY27 EPS | FY27 EBITDA | 4Q27 EPS | FY27 ND/EBITDA |   |   |   |   |   |
| 140 | -1.1723 | 74.1975 | -1.6164 | 3.4426 | -2.7075 | 33.3321 | -1.6633 | 11.6493 |   |   |   |   |   |
| 150 | -0.394 | 101.147 | -1.3779 | 2.3198 | -1.5495 | 71.7788 | -1.4106 | 4.6888 |   |   |   |   |   |
| 155 | -0.0051 | 114.621 | -1.2586 | 1.956 | -0.9709 | 91.0022 | -1.2842 | 3.4131 |   |   |   |   |   |
| 160 | 0.3838 | 128.095 | -1.1393 | 1.6687 | -0.3924 | 110.225 | -1.1578 | 2.5823 |   |   |   |   |   |
| 162 | 0.5394 | 133.485 | -1.0916 | 1.5701 | -0.1609 | 117.915 | -1.1072 | 2.3259 |   |   |   |   |   |
| 165 | 0.7727 | 141.57 | -1.0201 | 1.4361 | 0.1862 | 129.449 | -1.0313 | 1.9983 |   |   |   |   |   |
| 170 | 1.1616 | 155.044 | -0.9008 | 1.244 | 0.7648 | 148.672 | -0.9049 | 1.5653 |   |   |   |   |   |
| 175 | 1.5505 | 168.519 | -0.7815 | 1.0826 | 1.3434 | 167.896 | -0.7785 | 1.2315 |   |   |   |   |   |
| 180 | 1.9394 | 181.993 | -0.6622 | 0.945 | 1.9219 | 187.119 | -0.6521 | 0.9662 |   |   |   |   |   |
| 190 | 2.7172 | 208.942 | -0.4237 | 0.7232 | 3.067 | 225.192 | -0.3995 | 0.574 |   |   |   |   |   |
| 4Q26 breast needed for 4Q26 EPS to match 1Q26 | 173.425 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4Q26 breast needed for the Street's 4Q26 EBITDA of \$33mm | 175.793 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026 level (2Q to 4Q) needed for the Street's FY26 EBITDA of \$214mm | 191.877 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026 level at which net debt reaches 2.0x FY26 EBITDA | 154.326 |   |   |   |   |   |   |   |   |   |   |   |   |
| May breast at that level (May runs 4.5% over the 2Q average) | 190.984 |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Seasonals**

| Quarterly average quotes and seasonal index (quarter / annual average) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: Tidewater Protein Report monthly averages. Index averages 2019, 2023, 2024, 2025; 2020-22 left out (Covid demand, 2022 spike). 2025 added 19-Feb-26. |   |   |   |   |   |   |   |   |   |
| Jumbo boneless breast |   |   |   |   |   |   |   |   |   |
| Year | 1Q | 2Q | 3Q | 4Q | Avg | 1Q idx | 2Q idx | 3Q idx | 4Q idx |
| 2019 | 100.08 | 122 | 103.92 | 88 | 103.5 | 0.967 | 1.1787 | 1.0041 | 0.8502 |
| 2020 | 100.92 | 92 | 94 | 98.08 | 96.25 | 1.0485 | 0.9558 | 0.9766 | 1.019 |
| 2021 | 125 | 178 | 192 | 158 | 163.25 | 0.7657 | 1.0904 | 1.1761 | 0.9678 |
| 2022 | 225.08 | 318 | 222 | 121.92 | 221.75 | 1.015 | 1.434 | 1.0011 | 0.5498 |
| 2023 | 121.08 | 145.92 | 141.92 | 117.92 | 131.71 | 0.9193 | 1.1079 | 1.0775 | 0.8953 |
| 2024 | 148 | 214 | 205 | 158.08 | 181.27 | 0.8165 | 1.1806 | 1.1309 | 0.8721 |
| 2025 | 196 | 262 | 228 | 139.58 | 206.395 | 0.9496 | 1.2694 | 1.1047 | 0.6763 |
| Index used |   |   |   |   |   | 0.9131 | 1.1842 | 1.0793 | 0.8235 |
| Tenders, jumbo |   |   |   |   |   |   |   |   |   |
| Year | 1Q | 2Q | 3Q | 4Q | Avg | 1Q idx | 2Q idx | 3Q idx | 4Q idx |
| 2019 | 154.92 | 182 | 169.92 | 150 | 164.21 | 0.9434 | 1.1083 | 1.0348 | 0.9135 |
| 2020 | 150.08 | 158 | 152 | 148 | 152.02 | 0.9872 | 1.0393 | 0.9999 | 0.9736 |
| 2021 | 190 | 248 | 262 | 224 | 231 | 0.8225 | 1.0736 | 1.1342 | 0.9697 |
| 2022 | 285 | 345 | 248 | 164.92 | 260.73 | 1.0931 | 1.3232 | 0.9512 | 0.6325 |
| 2023 | 150 | 171.92 | 168 | 147.92 | 159.46 | 0.9407 | 1.0781 | 1.0536 | 0.9276 |
| 2024 | 165 | 218 | 228 | 188 | 199.75 | 0.826 | 1.0914 | 1.1414 | 0.9412 |
| 2025 | 205 | 252 | 238.08 | 168 | 215.77 | 0.9501 | 1.1679 | 1.1034 | 0.7786 |
| Index used |   |   |   |   |   | 0.9151 | 1.1114 | 1.0833 | 0.8902 |
| Wings, jumbo |   |   |   |   |   |   |   |   |   |
| Year | 1Q | 2Q | 3Q | 4Q | Avg | 1Q idx | 2Q idx | 3Q idx | 4Q idx |
| 2019 | 158 | 152 | 160 | 172 | 160.5 | 0.9844 | 0.947 | 0.9969 | 1.0717 |
| 2020 | 150 | 138 | 158 | 177.92 | 155.98 | 0.9617 | 0.8847 | 1.013 | 1.1407 |
| 2021 | 245 | 278 | 280 | 238 | 260.25 | 0.9414 | 1.0682 | 1.0759 | 0.9145 |
| 2022 | 245.08 | 170 | 118 | 98 | 157.77 | 1.5534 | 1.0775 | 0.7479 | 0.6212 |
| 2023 | 94 | 92 | 107.92 | 112 | 101.48 | 0.9263 | 0.9066 | 1.0635 | 1.1037 |
| 2024 | 171.92 | 195.08 | 205 | 180 | 188 | 0.9145 | 1.0377 | 1.0904 | 0.9574 |
| 2025 | 165 | 118 | 107.92 | 104 | 123.73 | 1.3335 | 0.9537 | 0.8722 | 0.8405 |
| Index used |   |   |   |   |   | 1.0397 | 0.9612 | 1.0057 | 0.9933 |
| Leg quarters, bulk |   |   |   |   |   |   |   |   |   |
| Year | 1Q | 2Q | 3Q | 4Q | Avg | 1Q idx | 2Q idx | 3Q idx | 4Q idx |
| 2019 | 30 | 36.08 | 34 | 29 | 32.27 | 0.9297 | 1.1181 | 1.0536 | 0.8987 |
| 2020 | 31 | 22 | 24 | 27 | 26 | 1.1923 | 0.8462 | 0.9231 | 1.0385 |
| 2021 | 32 | 40.92 | 42 | 37 | 37.98 | 0.8425 | 1.0774 | 1.1058 | 0.9742 |
| 2022 | 43 | 53 | 49 | 41 | 46.5 | 0.9247 | 1.1398 | 1.0538 | 0.8817 |
| 2023 | 40 | 44.92 | 42 | 37 | 40.98 | 0.9761 | 1.0961 | 1.0249 | 0.9029 |
| 2024 | 40.08 | 45 | 46 | 42 | 43.27 | 0.9263 | 1.04 | 1.0631 | 0.9706 |
| 2025 | 44 | 51 | 48 | 41 | 46 | 0.9565 | 1.1087 | 1.0435 | 0.8913 |
| Index used |   |   |   |   |   | 0.9471 | 1.0907 | 1.0463 | 0.9159 |

**Sheet: Est log**

| Date | Trigger | FY23 | FY24 | FY25E | FY26E | FY27E | Comment |
|---|---|---|---|---|---|---|---|
| 2024-02-20 | 4Q23 results | -4.23 | 1.85 | 2.6 |   |   | Opened FY25. Grain relief only. |
| 2024-05-14 | 1Q24 results | -4.23 | 3.9 | 3.75 |   |   | Breast running 20c over our number. |
| 2024-08-13 | 2Q24 results | -4.23 | 6.35 | 4.8 |   |   |   |
| 2024-11-12 | 3Q24 results | -4.23 | 6.9 | 5.35 |   |   | Insurance money on Bay Springs roof excluded. |
| 2025-02-18 | 4Q24 results | -4.23 | 6.66 | 5.6 | 4.4 |   | Opened FY26. FY24 actual. |
| 2025-05-13 | 1Q25 results | -4.23 | 6.66 | 7.05 | 4.7 |   |   |
| 2025-08-12 | 2Q25 results | -4.23 | 6.66 | 9.2 | 5.65 |   | Spring breast market 262c. Took half of it forward. |
| 2025-11-12 | 3Q25 results | -4.23 | 6.66 | 8.77 | 4.88 |   | Breast broke in October. Waynesboro conversion in. |
| 2026-02-19 | 4Q25 results | -4.23 | 6.67 | 8 | 0.5394 | 0.3979 | Opened FY27. FY25 actual. Breast 162c then 167c; fourth quarter is the low. |

**Sheet: Roll Feb-26**

| OKFI - February 2026 roll: what changed |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| New columns are live and follow the case switch on Cases. Old and Street are values. Old = 12-Nov-25 file. |   |   |   |   |   |   |
| Case running: base |   |   |   |   |   |   |
| 1. Fourth quarter against our estimate |   |   |   |   |   |   |
|   | Actual | Nov estimate | Difference | Why |   |   |
| Big-bird pounds, mm | 311.6 | 314 | -2.4 | Slightly light |   |   |
| Tray pack pounds, mm | 164.1 | 165 | -0.9 |   |   |   |
| Breast quote, c/lb | 139.58 | 156 | -16.42 | October 157, November 136, December 126 |   |   |
| Big-bird realized price, c/lb | 75.6505 | 82.37 | -6.7195 | Breast and tenders. Realization was +0.8c against 1.6c modelled |   |   |
| Tray pack price, c/lb | 114.747 | 116 | -1.2529 |   |   |   |
| Feed cost, c/lb | 26.27 | 26.226 | 0.044 | In line |   |   |
| Non-feed cost, c/lb | 59.3873 | 59.3 | 0.0873 | In line, before the inventory charge |   |   |
| One-offs in cost of sales, \$mm | 4.3 | 0 | 4.3 | Inventory write-down. Not added back |   |   |
| Net sales, \$mm | 426.49 | 452.542 | -26.0518 |   |   |   |
| Adjusted EBITDA, \$mm | 21.864 | 48.7886 | -26.9246 | Big-bird price about -21, write-down -4, tray pack price -2, profit sharing +1 |   |   |
| Adjusted EPS, \$ | -0.1183 | 0.652 | -0.7704 | Litigation charge of \$11.5mm added back, as the company does |   |   |
| EPS as reported, \$ | -0.4456 | 0.652 | -1.0976 |   |   |   |
| Net debt, \$mm | 91.539 | 72.1671 | 19.3719 | No buyback, but less cash from operations |   |   |
| 2. New, old and Street |   |   |   |   |   |   |
|   | 1Q26E | 2Q26E | 3Q26E | 4Q26E | FY26E | FY27E |
| Net sales, \$mm - new | 437.809 | 468.433 | 465.938 | 419.887 | 1792.07 | 1872.59 |
| Net sales, \$mm - old (12-Nov-25) | 460.668 | 519.189 | 509.412 | 463.938 | 1953.21 | none |
| Net sales, \$mm - Street (13-Feb-26, six estimates) | 441 | 490 | 488 | 460 | 1879 | 1985 |
| Net sales, \$mm - new less Street | -3.1913 | -21.5668 | -22.0616 | -40.113 | -86.9328 | -112.413 |
| Adjusted EBITDA, \$mm - new | 29.0279 | 63.939 | 48.8374 | -8.3191 | 133.485 | 137.138 |
| Adjusted EBITDA, \$mm - old (12-Nov-25) | 50.4677 | 100.005 | 89.8261 | 40.9632 | 281.262 | none |
| Adjusted EBITDA, \$mm - Street (13-Feb-26, six estimates) | 31 | 79 | 71 | 33 | 214 | 252 |
| Adjusted EBITDA, \$mm - new less Street | -1.9721 | -15.061 | -22.1626 | -41.3191 | -80.5148 | -114.862 |
| Adjusted EPS, \$ - new | 0.0608 | 1.0271 | 0.5431 | -1.0916 | 0.5394 | 0.3979 |
| Adjusted EPS, \$ - old (12-Nov-25) | 0.6881 | 2.0694 | 1.7547 | 0.3651 | 4.8773 | none |
| Adjusted EPS, \$ - Street (13-Feb-26, six estimates) | 0.12 | 1.42 | 1.12 | 0.18 | 2.84 | 3.65 |
| Adjusted EPS, \$ - new less Street | -0.0592 | -0.3929 | -0.5769 | -1.2716 | -2.3006 | -3.2521 |
| Street EPS range: FY26 1.05 to 4.40, FY27 1.20 to 6.10. Before the print: FY26 4.15, FY27 4.90. |   |   |   |   |   |   |
| 3. Estimate inputs and where they came from |   |   |   |   |   |   |
| Input | Used | Source and reason |   |   |   |   |
| Pounds, 2026 | 1919 | Call. 1Q 473, 2Q 463, 3Q 485, 4Q 498. Guidance is 1,905 to 1,940. |   |   |   |   |
| Pounds, 2027 | 2000 | Call: "right around 2 billion", a little over three quarters big bird. Split by quarter is ours. |   |   |   |   |
| Non-feed cost, 2026, c/lb | 60.2924 | Call: up about a cent from 59.3, 1Q near 61. 2Q to 4Q split is ours, in the usual seasonal shape. |   |   |   |   |
| Non-feed cost, 2027, c/lb | 59.794 | Call: about half a cent below 2026 with the line at rate. |   |   |   |   |
| Start-up cost, \$mm | 6 | Call: 4.5 in 2Q, 1.5 in 3Q. Not added back, same as the company. |   |   |   |   |
| Feed cost, 2026, c/lb | 27.3649 | Settles of 13-Feb, priced cover and basis from the call. She said a little over 27. |   |   |   |   |
| Feed cost, 2027, c/lb | 28.4834 | Same settles and basis. Nothing is priced for 2027. |   |   |   |   |
| Tray pack price, 2026, c/lb | 112.855 | Call: two cents under 4Q25, flat, half a cent lift in summer. |   |   |   |   |
| Tray pack price, 2027, c/lb | 113.125 | Ours. About flat after the January 2027 reset. The same in all three cases; a lower reset would hurt the low case further. |   |   |   |   |
| SG&amp;A before profit sharing, \$mm | 70 | Call for 2026 (17.5 a quarter). 2027 at 18.0 is ours, about 3%. |   |   |   |   |
| Capital spending, 2026, \$mm | -165 | Call: 165, of which 100 in the first half. |   |   |   |   |
| Capital spending, 2027, \$mm | -107.5 | Call: 105 to 110. Midpoint. |   |   |   |   |
| D&amp;A, 2026 / 2027 | 103 | Call for 2026. 2027 held at 26.5 a quarter. |   |   |   |   |
| Working capital and other, 1Q26, \$mm | -26.5 | Normal 1Q use of 15, plus the \$11.5mm litigation settlement paid in March. The tax benefit was booked in 4Q25. |   |   |   |   |
| Realization, c/lb | 1.6 | Average of eight quarters, house rule. It has run about 0.8c in weak quarters (1Q24, 4Q24, 4Q25), so 4Q26 and 1Q27 may be about \$3mm too kind each. |   |   |   |   |
| Not in the numbers |   | A year-end inventory write-down in 4Q26. One the size of last quarter's \$4.3mm would cost \$0.12. Also no outbreak, no further litigation, no buyback. |   |   |   |   |
| 4. Checks |   |   |   |   |   |   |
|   | Model | Company | OK? |   |   |   |
| FY25 net sales | 2032.2 | 2032.2 | OK |   |   |   |
| FY25 cost of sales | 1654.16 | 1654.16 | OK |   |   |   |
| FY25 SG&amp;A including profit sharing | 83.61 | 83.61 | OK |   |   |   |
| FY25 operating income | 282.935 | 282.935 | OK |   |   |   |
| FY25 net income | 209.253 | 209.253 | OK |   |   |   |
| FY25 adjusted EBITDA | 390.179 | 390.179 | OK |   |   |   |
| FY25 D&amp;A | 95.744 | 95.744 | OK |   |   |   |

… (10 more rows in the original file)

## OKFI\_note\_Feb2026.docx

[Open the file](output/OKFI_note_Feb2026.docx) · Word document, 39 KB

**TARRANT MILL INVESTMENTS, LLC \| Holding note**

**Okatoma Farms (OKFI): the low is the fourth quarter, not the first**

To: Floyd Bennett and the Investment Committee From: Lucas Ortega February 19, 2026 Price: \$43.85 (Feb. 13)

We cut 2026 to \$0.54 from \$4.88 and start 2027 at \$0.40. The Street calls the first quarter the low. We do not. Our low is the fourth quarter of 2026, a loss of \$1.09 a share. The first quarter of 2027 loses \$0.47, and the second makes money. We recommend holding the 412,000 shares, not adding, and doing the debt-rule review on Friday.

**Estimates**

|                       | **FY25 actual** | **FY26E new** | **FY26E old** | **Street** | **FY27E new** | **Street** |
|-----------------------|-----------------|---------------|---------------|------------|---------------|------------|
| Net sales, \$mm       | 2,032           | 1,792         | 1,953         | 1,879      | 1,873         | 1,985      |
| Adjusted EBITDA, \$mm | 390             | 133           | 281           | 214        | 137           | 252        |
| Adjusted EPS          | \$8.00          | \$0.54        | \$4.88        | \$2.84     | \$0.40        | \$3.65     |

**When earnings hit bottom**

|                       | **1Q26** | **2Q26** | **3Q26** | **4Q26** | **1Q27** | **2Q27** | **3Q27** | **4Q27** |
|-----------------------|----------|----------|----------|----------|----------|----------|----------|----------|
| Breast, c/lb          | 154      | 192      | 175      | 133      | 152      | 198      | 180      | 138      |
| Adjusted EBITDA, \$mm | 29       | 64       | 49       | \(8\)    | 14       | 72       | 55       | \(4\)    |
| Adjusted EPS          | \$0.06   | \$1.03   | \$0.54   | (\$1.09) | (\$0.47) | \$1.16   | \$0.70   | (\$0.99) |
| Street adjusted EPS   | \$0.12   | \$1.42   | \$1.12   | \$0.18   |          |          |          |          |

We are near the Street on the first quarter and \$1.27 below it on the fourth. Breast falls every autumn, and by then Waynesboro has swapped 44 million pounds of tray pack at \$1.13 for 66 million more of big bird at 75c. The fourth quarter is below the first in all three cases. For the first to be the low, breast must average about \$1.73 in October to December. It is \$1.54 now and was \$1.40 last fall. We lose money again in the fourth quarter of 2027, so the turn is seasonal, not yet a recovery.

**Fourth quarter against our estimate**

|                       | **Actual** | **Our estimate** | **Why**                                   |
|-----------------------|------------|------------------|-------------------------------------------|
| Big-bird price, c/lb  | 75.7       | 82.4             | Breast averaged 140c; we had 156c         |
| Feed cost, c/lb       | 26.3       | 26.2             | In line                                   |
| Adjusted EBITDA, \$mm | 22         | 49               | Price, and a \$4.3mm inventory charge     |
| Adjusted EPS          | (\$0.12)   | \$0.65           | Before the \$11.5mm litigation settlement |

**What we assume for 2026 and 2027**

With the season taken out, breast was about 169c in the fourth quarter and is about 168c now. We start at 169c, take off 4c for more chicken and 3c for breast in the freezer (up 25% on a year ago), and use 162c for the rest of 2026. We use 167c for 2027: the freezer clears and the hatching flock is 1.1% smaller. That 5c is judgment. At 162c again, 2027 loses \$0.16. Costs, pounds and capital spending follow Pamela Morrison: non-feed cost up a cent, then down half a cent, on 1.92 and then 2.0 billion pounds. Feed is 27.4c, then 28.5c, at the board.

**Cases for 2026 and 2027**

|                          | **2026 base** | **Low**  | **High** | **2027 base** | **Low**  | **High** |
|--------------------------|---------------|----------|----------|---------------|----------|----------|
| Breast, average, c/lb    | 163           | 145      | 181      | 167           | 140      | 200      |
| Adjusted EBITDA, \$mm    | 133           | 38       | 230      | 137           | \(23\)   | 321      |
| Adjusted EPS             | \$0.54        | (\$2.23) | \$3.34   | \$0.40        | (\$4.40) | \$5.89   |
| Fourth quarter EPS       | (\$1.09)      | (\$1.93) | (\$0.23) | (\$0.99)      | (\$2.07) | \$0.25   |
| Net debt, year end, \$mm | 210           | 284      | 135      | 259           | 462      | 37       |
| Net debt / adj. EBITDA   | 1.6x          | 7.5x     | 0.6x     | 1.9x          | n.m.     | 0.1x     |

**What would change our mind**

One of November’s two warnings tripped: breast averaged \$1.26 in December, and our base is now about where November’s low case was. The other did not: January placements were up 1.5%, not 3%. From here, breast under about \$1.90 in May would put debt on course for 2.0 times by year end, and we would come back recommending a cut. Placements below a year ago by summer would point to a faster turn.

**Position**

412,000 shares, 1.5% of the company and just under 10% of the liquid book, at an average cost of \$31.40. The committee’s rule is a review if base-case net debt passes 2.0 times that year’s adjusted EBITDA. We have 1.6 times at the end of 2026 and 1.9 at the end of 2027, and 2c off 2027 breast takes it over, so we would do the review now. We would hold because the company can carry the bottom: net debt stays near \$260 million or less, against \$185 million of debt in place and \$250 million undrawn. But free cash flow does not cover the \$1.76 dividend (\$725,000 a year to us) in either year, and in the low case net debt outgrows that borrowing room by the end of 2027. If we are right, Street estimates still have a long way to fall.
