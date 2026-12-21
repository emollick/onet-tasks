Kavita,

CR-26-14 is reduced. All five sensors meet DR-07 rev. E, and the report workbook and five controller files are ready for your Friday review. I re-checked the finished files against Dylan's raw readings, and they agree.

| Sensor | Points used | Largest residual / limit | Orders, ranges 1/2/3 |
|---|---|---|---|
| T10562 | 80 | 0.34 | 8/6/8 |
| T11840 | 80 | 0.39 | 8/6/8 |
| T11841 | 80 | 0.22 | 8/6/8 |
| T11842 | 79 | 0.29 | 8/6/8 |
| T11843 | 80 | 0.33 | 8/6/6 |

**For Linda: T10562 on the 2024 curve reads too warm at every temperature in the Shift table.**

| T | Shift, 2024 fit | Reading through the 2024 .crv |
|---|---|---|
| 4.2 K | +2.2 mK | +2.5 mK |
| 77.35 K | +24 mK | +26 mK |
| 300 K | +82 mK | +104 mK |

- **Which column applies:** The Shift sheet gives the first column, as DR-07 section 7 asks. If her controller runs the 2024 .crv file, the second column is closer to what she has seen, because straight-line interpolation between breakpoints also reads slightly warm. That column isn't in the workbook.
- **Confidence at 300 K:** Treat the fit shift there as good to about 5 mK. It comes out at 77 mK if range 3 is fitted at order 6 instead of 8.

**Choices to check before you sign**
- **Dylan's two points:** 42R replaces point 42 for all sensors. Point 58 is left out for T11842 only, so its ranges 2 and 3 share three points, the DR-07 minimum. Both are noted on the Summary sheet.
- **Fit orders:** I kept the 2024 changeovers at 12 K and 80 K. In range 1, going from order 6 to 7 gains nothing, but order 8 cuts the standard error by about a third, so I went on to 8. The same rule gives the 9/7/6 we used in 2024.
- **Controller files:** Each has 194 breakpoints, against 143 in 2024. That keeps interpolation within half the section 4 limit everywhere from 1.4 K to 325 K.

"Reduced by" is dated 10 June, and "Approved by" is blank for your signature.

Jordan

Files are in output/:
- CR-26-14_report.xlsx
- T10562_CR-26-14.crv
- T11840_CR-26-14.crv
- T11841_CR-26-14.crv
- T11842_CR-26-14.crv
- T11843_CR-26-14.crv
