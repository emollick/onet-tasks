Kavita,

CR-26-14 is reduced and ready for your signature. All five sensors meet DR-07 rev. E. The largest residual is 0.39 of the limit, on T11840.

**T10562, for Linda**

The old curve reads too warm everywhere above about 1.5 K, and the error grows with temperature:

| True T | Shift, 2024 fit (mK) | DR-07 limit (mK) | Likely error on her controller (mK) |
|---|---|---|---|
| 4.2 K | +2.2 | 2 | +2 to +4 |
| 77.35 K | +24.3 | 8 | +24 to +32 |
| 300 K | +81.9 | 25 | +81 to +105 |

- **In practice:** when the 2024 fit gives 4.2000 K, the stage is really at about 4.1978 K. The Shift sheet has all nine DR-07 temperatures, plus 325 K (+77 mK).
- **Why the last column is larger:** DR-07 compares the two fits. A controller also draws straight lines between breakpoints, and the 2024 file uses up to about 92% of the limit doing that, always on the warm side. The column covers readings near each temperature and assumes she loaded our 2024 .crv. It is not in the report, so please pass it on if it's useful.
- **How sure we are:** the 300 K shift is good to roughly 5 mK. We can't tell whether the sensor drifted steadily or jumped, so her earlier readings can't be corrected by date.
- **What she should do:** load the new file, because the shift is over the limit from 4.2 K up.

**Reduction choices**

- **Points:** 42R replaces 42 for all sensors. Point 58 is dropped for T11842 only, so it has 79 points and the others have 80.
- **Ranges:** changeovers are at 12 K and 80 K, as in 2024.
- **Fit orders:** they are 8/6/8, except T11843 at 8/6/6. In the cold range the standard error stalls from order 6 to 7, then drops by about a third at order 8. I therefore looked two orders ahead before stopping. The same rule applied to the 2024 data gives back the 2024 orders and coefficients exactly.
- **Controller files:** each has 194 breakpoints. I used more than in 2024 to hold the interpolation error to about half the limit.

**Before you sign**

"Reduced by" reads Jordan Greene, 10 June 2026; please correct the date if needed. "Approved by" is blank for you.

Files are in output/:
- CR-26-14_report.xlsx
- T10562_CR-26-14.crv
- T11840_CR-26-14.crv
- T11841_CR-26-14.crv
- T11842_CR-26-14.crv
- T11843_CR-26-14.crv
