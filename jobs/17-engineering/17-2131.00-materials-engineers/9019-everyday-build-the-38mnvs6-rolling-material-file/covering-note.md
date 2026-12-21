Susan,

The 38MnVS6 material file and its fit workbook are done. Both carry Logan's name as preparer and Monday's date. The status is DRAFT and CHECKED is left as a dash for Anthony.

**The file reads high at the finishing stands.** The table shows how far the load averaged over a pass is likely to be above the true value:

| Rate | Pass strain 0.20 | 0.30 | 0.45 | Basis |
|---|---|---|---|---|
| 50 /s | +8 to +11 % | +6 to +8 % | +3 to +5 % | tests |
| 130 /s | +12 to +17 % | +9 to +14 % | +6 to +9 % | extrapolated |

- **Why it is high:** the MP-04 equation keeps raising stress with rate, while the tests show the rise easing between 10 and 50 /s.
- **Where this does not apply:** the table assumes the bar softens fully between stands. If strain carries over, which is likely at these speeds, the file is about level with the tests. It is 3 to 6 % low by strain 0.6 to 0.7, so count on no margin at those stands.
- **Motors:** don't use the table to clear a stand that shows over its limit. If one comes out that close, a compression test at 100 /s or more, at 950 to 1000 °C, would settle it.
- **Check test C1:** the file reads 4.4 % low there, but C1 ran at 5 /s. Don't carry that over to the finishing stands.

**The fit meets all the MP-04 limits:**

| Measure | Result | Limit |
|---|---|---|
| Mean error | 4.1 % | 6 % |
| Worst single test (T05) | 6.8 % | 10 % |
| Check test C1 | 4.4 % | 8 % |
| Check test C2 | 1.9 % | 8 % |

**My assumptions:**
- I took the finishing stands as 960 to 1040 °C, since only the 960 °C exit was given. Please correct that if you have the stand temperatures.
- MP-04 doesn't name a smoothing method, so I used one fixed window for every test. Fitting the unsmoothed curves moves the acceptance figures by no more than 0.2 points.

**Before you run:** the stresses are isothermal, so run the solver with deformation heating on. Bar surface that chills below 900 °C is outside the tested range.

**For Anthony:** the workbook uses live formulas from the lab's load channel through to the constants, with the smoothing weights listed on their own sheet. The order to follow is at the foot of the front sheet.

Files are in output/:
- 38MnVS6_6K4417_r0.rmf
- 38MnVS6_6K4417_r0.xlsx
