# Reduce the CR-26-14 thermometer calibration run

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 7370 of [Mathematicians](../../../jobs/15-computing-and-math/15-2021.00-mathematicians/README.md)

> **O\*NET task:** Perform computations and apply methods of numerical analysis to data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-2021.00-mathematicians/7370-everyday-reduce-the-cr-26-14-thermometer-calibration/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Turn raw cooldown readings for five low-temperature sensors into fitted calibration curves, lookup tables and controller files, and report how far one returned sensor has drifted. |
|:---|:---|
| Employer (invented) | Savin Hill Thermometry, Inc., Boston, MA |
| To hand over | Excel calibration report workbook and five controller curve files (.crv) |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Bowman <kbowman@savinhillthermometry.com>  
> **To:** Jordan Greene <jgreene@savinhillthermometry.com>  
> **Cc:** Dylan Jones <djones@savinhillthermometry.com>  
> **Date:** Wednesday, June 10, 2026, 9:40 AM  
> **Subject:** CR-26-14 ready for reduction (Assabet Magnet Systems)
>
> Good morning Jordan,
>
> Dylan's cooldown finished last night and it looks like a nice clean run, so this one is ready for you. It has five TF-50s for Linda Mejia at Assabet Magnet Systems: four new sensors, T11840 to T11843, and T10562, which we calibrated for them in 2024 and they've sent back for recalibration.
>
> Could you reduce the run to DR-07 and send me:
>
> - the report workbook, CR-26-14_report.xlsx, with a sheet for each sensor laid out like your 2024 report
> - the five controller files (.crv), one for each sensor
>
> For T10562, please include the Shift sheet against the 2024 calibration. Linda's group has been running a magnet cold stage on the old curve for two years, and she'd love to know how far off their readings have been, especially near 4.2 K and 77 K and at the warm end.
>
> Dylan had to repeat one point and lost one channel on another. Both are in his point notes.
>
> I'd like to sign the report on Friday so the sensors can go out Monday.
>
> Attached:
>
> - CR-26-14_readings.csv
> - CR-26-14_run_log.xlsx
> - DR-07_rev_E.pdf
> - CR-24-05_report_T10562.xlsx
> - T10562_CR-24-05.crv
>
> Thank you, as always. I really appreciate the care you take with these.
>
> Kavita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-24-05\_report\_T10562.xlsx](inputs/CR-24-05_report_T10562.xlsx) · Excel workbook, 15 KB
- [CR-26-14\_readings.csv](inputs/CR-26-14_readings.csv) · CSV table, 14 KB
- [CR-26-14\_run\_log.xlsx](inputs/CR-26-14_run_log.xlsx) · Excel workbook, 7 KB
- [DR-07\_rev\_E.pdf](inputs/DR-07_rev_E.pdf) · PDF, 65 KB
- [T10562\_CR-24-05.crv](inputs/T10562_CR-24-05.crv) · CRV file, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CR-26-14\_report.xlsx](output/CR-26-14_report.xlsx) · Excel workbook, 53 KB
- [T10562\_CR-26-14.crv](output/T10562_CR-26-14.crv) · CRV file, 5 KB
- [T11840\_CR-26-14.crv](output/T11840_CR-26-14.crv) · CRV file, 5 KB
- [T11841\_CR-26-14.crv](output/T11841_CR-26-14.crv) · CRV file, 5 KB
- [T11842\_CR-26-14.crv](output/T11842_CR-26-14.crv) · CRV file, 5 KB
- [T11843\_CR-26-14.crv](output/T11843_CR-26-14.crv) · CRV file, 5 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Kavita,
>
> CR-26-14 is reduced and ready for your signature. All five sensors meet DR-07 rev. E. The largest residual is 0.39 of the limit, on T11840.
>
> **T10562, for Linda**
>
> The old curve reads too warm everywhere above about 1.5 K, and the error grows with temperature:
>
> | True T | Shift, 2024 fit (mK) | DR-07 limit (mK) | Likely error on her controller (mK) |
> |---|---|---|---|
> | 4.2 K | +2.2 | 2 | +2 to +4 |
> | 77.35 K | +24.3 | 8 | +24 to +32 |
> | 300 K | +81.9 | 25 | +81 to +105 |
>
> - **In practice:** when the 2024 fit gives 4.2000 K, the stage is really at about 4.1978 K. The Shift sheet has all nine DR-07 temperatures, plus 325 K (+77 mK).
> - **Why the last column is larger:** DR-07 compares the two fits. A controller also draws straight lines between breakpoints, and the 2024 file uses up to about 92% of the limit doing that, always on the warm side. The column covers readings near each temperature and assumes she loaded our 2024 .crv. It is not in the report, so please pass it on if it's useful.
> - **How sure we are:** the 300 K shift is good to roughly 5 mK. We can't tell whether the sensor drifted steadily or jumped, so her earlier readings can't be corrected by date.
> - **What she should do:** load the new file, because the shift is over the limit from 4.2 K up.
>
> **Reduction choices**
>
> - **Points:** 42R replaces 42 for all sensors. Point 58 is dropped for T11842 only, so it has 79 points and the others have 80.
> - **Ranges:** changeovers are at 12 K and 80 K, as in 2024.
> - **Fit orders:** they are 8/6/8, except T11843 at 8/6/6. In the cold range the standard error stalls from order 6 to 7, then drops by about a third at order 8. I therefore looked two orders ahead before stopping. The same rule applied to the 2024 data gives back the 2024 orders and coefficients exactly.
> - **Controller files:** each has 194 breakpoints. I used more than in 2024 to hold the interpolation error to about half the limit.
>
> **Before you sign**
>
> "Reduced by" reads Jordan Greene, 10 June 2026; please correct the date if needed. "Approved by" is blank for you.
>
> Files are in output/:
> - CR-26-14_report.xlsx
> - T10562_CR-26-14.crv
> - T11840_CR-26-14.crv
> - T11841_CR-26-14.crv
> - T11842_CR-26-14.crv
> - T11843_CR-26-14.crv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every resistance, curve fit, table and shift from the raw readings, and all matched. The bad readings were handled correctly, all limits are met, and the five controller files are accurate. It is ready to sign.
- **Nothing** (counts). I recalculated all five sensors from the raw readings. The results, fits, tables, controller files and drift figures agree with the lab's procedure, and the two bad readings were handled correctly. It is ready to sign.
- **Nothing**. Recalculating from the raw readings gave the same results for all five sensors. The bad readings were handled correctly, every limit is met, the controller files work, and the recalibrated sensor's drift is right. It is ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report and all five controller files are sound and ready to sign. Recalculating from the raw readings reproduces the resistances, fits, tables and the old sensor's drift, and every sensor and file stays within the procedure's limits. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every resistance, fit, residual, table value and controller breakpoint recomputes correctly from the raw readings and stays well inside the procedure's limits. | Every resistance, fit, shift value and controller file checks out against the raw readings, with interpolation errors held to about half the allowed limit. | Every resistance, fit, table, shift value and controller file recomputes correctly from the raw readings and stays well inside the procedure's limits. |
| What holds it back | No covering note gives Linda's answer in plain words; Kavita must take it from the Shift table herself. | It gives Linda's shift as a bare table, without a plain summary or mention that the old controller file added its own interpolation error. | It does not explain the choice of fit orders, and gives the customer little plain-language comment on what the sensor's drift means. |
| Why this grade | I recalculated all five sensors from the raw data and everything matched. Both bad points were handled correctly, the controller files meet the accuracy rule, and the shift table is right. Kavita could sign it as it stands. | Recalculating from the raw data reproduced the results. The repeated and lost points were handled correctly, and all five files meet the procedure. Kavita could sign on Friday; only a short plain-language note on the shift is missing. | I recalculated all five sensors from the raw data and everything matched. The bad points were handled correctly, the controller files stay within tolerance between points, and the report follows the 2024 layout, ready to sign. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed R and mean T for every point and sensor from the readings CSV, using the calibrated Rstd values: matches the sheets to rounding
- Point handling: 42 dropped and 42R used for all sensors, 58 dropped for T11842 only; counts 80/80/80/79/80 are correct
- Refitted all 15 weighted Chebyshev ranges: coefficients agree to six decimals; ZL/ZU, data spans, shared points, RMS and maximum residuals all correct
- Order choice: computed the standard error for orders 3 to 10; the chosen orders are a defensible reading of the 'about 5 %' rule, and none exceeds 10
- Acceptance: limits correctly assigned, largest residual is 0.39 of the limit, changeover mismatches reproduced and within half the limit, dR/dT negative throughout
- Interpolation tables: all 42 DR-07 temperatures present for each sensor; R, dR/dT and S reproduced to about 1e-12 relative
- Controller files: header, CRLF and column layout match the 2024 file; 194 breakpoints (limit 200), units ascending, 1.4 K to 325 K covered
- Controller files: linear interpolation error checked on a dense grid, worst case 0.53 of the limit
- Shift sheet: all nine temperatures and the 325 K remark (+76.6 mK) reproduced from the 2024 fit; sign convention correct
- Summary sheet: customer, order, PO, dates, cryostat and R values match the run log and sensor sheets; Approved by left blank
- Looked at the page images for the Summary, Shift, T10562 and T11842 sheets: readable, no overlaps, same layout as the 2024 report

Inspector 2:

- Recomputed R and T for every used point from the raw readings, using the run-log standard resistor values: all five sensors match to rounding
- Point selection: 42 dropped, 42R used in its place, 58 dropped for T11842 only. This gives 80/80/80/79/80 points, as reported
- Refitted all 15 ranges with 1/limit weights: coefficients agree to within rounding at six decimals. ZL/ZU lie just outside the data, and adjacent ranges share at least 3 points
- Order choice checked against standard error for orders 3 to 10: the chosen orders are defensible. The only close call, T11843 range 3 (order 6 against 8), changes T by no more than about 4 mK against a 25 mK limit
- Residuals, limits, RMS and maximum values, and changeover mismatches recomputed: all match. The largest residual is 0.39 of the limit and the mismatches are well inside half the limit
- dR/dT is negative over the whole range for all five sensors
- Interpolation tables: all 42 DR-07 temperatures are present on each sheet, and R, dR/dT and S are reproduced from the printed coefficients
- Controller files: layout matches the 2024 file, with 194 breakpoints each (under 200), ascending Units, and coverage from 1.4 K to 325 K
- Controller files: dense check between breakpoints gives a worst linear interpolation error of about 0.52 of the limit
- Shift sheet: all nine temperatures and the 325 K note recomputed through the 2024 fit. The values match (+2.2 mK at 4.2 K, +24.3 mK at 77.35 K, +81.9 mK at 300 K) and the sign explanation is correct
- Summary sheet: customer, order, PO, dates, cryostat, R values, orders and breakpoint counts agree with the run log and sensor sheets. 'Approved by' is left blank
- Viewed five of the twelve page images (Summary, Shift and three sensor pages): no clipped, overlapping or unreadable content

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Points used: 80 each for T10562, T11840, T11841 and T11843; 79 for T11842. Point 42 is dropped for all sensors (stage warmed 0.19 K) and replaced by 42R; point 58 is dropped for T11842 only (OVLD).
   - The work **agrees**
2. R at 4.2 K from the fits (ohm, good to about 0.1): T10562 3615.2, T11840 3324.3, T11841 3426.1, T11842 3732.5, T11843 3791.3. Uses R = Rstd(VF-VR)/(Vstd,F-Vstd,R) with calibrated Rstd values and mean of T\_start and T\_end.
   - The work **agrees**
3. R at 77.35 K (ohm, good to about 0.005): T10562 219.845, T11840 185.385, T11841 194.792, T11842 204.516, T11843 236.527.
   - The work **agrees**
4. R at 300 K (ohm, good to about 0.002): T10562 64.810, T11840 51.908, T11841 55.590, T11842 56.868, T11843 70.747.
   - The work **agrees**
5. dR/dT from the fits (ohm/K) at 4.2 K and 300 K: T10562 -1144, -0.190; T11840 -1071, -0.159; T11841 -1103, -0.168; T11842 -1209, -0.175; T11843 -1193, -0.205.
   - The work **agrees**
6. All five sensors meet the DR-07 limits. With three ranges (for example changeovers at 12 K and 80 K) and orders of about 6 to 10, the largest residual is roughly 0.2 to 0.5 of the limit: under 1 mK below 10 K and under about 10 mK above 100 K. Exact orders depend on the ranges chosen.
   - The work **agrees**
7. Shift of T10562 against CR-24-05 (mK, old curve reads warm): 2 K +0.9, 4.2 K +2.2, 10 K +5.7, 20 K +10, 50 K +20, 77.35 K +24 to +25, 100 K +32 to +34, 200 K +51 to +53, 300 K +77 to +82. Found by putting the new-fit R at T through the 2024 Chebyshev coefficients.
   - The work **agrees**
8. Each controller file needs curvature-based spacing: about 143 to 145 breakpoints keep linear interpolation within the limits from 1.4 K to 325 K, while 200 equally spaced breakpoints miss the limit by a factor of about 2.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
