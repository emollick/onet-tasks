# Reduce the CR-26-14 thermometer calibration run

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › everyday assignment for O\*NET task 7370

> **O\*NET task:** Perform computations and apply methods of numerical analysis to data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw cooldown readings for five low-temperature sensors into fitted calibration curves, lookup tables and controller files, and report how far one returned sensor has drifted. |
|:---|:---|
| Employer (invented) | Savin Hill Thermometry, Inc., Boston, MA |
| To hand over | Excel calibration report workbook and five controller curve files (.crv) |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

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

Covering note. The graders had it too.

> Kavita,
>
> CR-26-14 is reduced. All five sensors meet DR-07 rev. E, and the report workbook and five controller files are ready for your Friday review. I re-checked the finished files against Dylan's raw readings, and they agree.
>
> | Sensor | Points used | Largest residual / limit | Orders, ranges 1/2/3 |
> |---|---|---|---|
> | T10562 | 80 | 0.34 | 8/6/8 |
> | T11840 | 80 | 0.39 | 8/6/8 |
> | T11841 | 80 | 0.22 | 8/6/8 |
> | T11842 | 79 | 0.29 | 8/6/8 |
> | T11843 | 80 | 0.33 | 8/6/6 |
>
> **For Linda: T10562 on the 2024 curve reads too warm at every temperature in the Shift table.**
>
> | T | Shift, 2024 fit | Reading through the 2024 .crv |
> |---|---|---|
> | 4.2 K | +2.2 mK | +2.5 mK |
> | 77.35 K | +24 mK | +26 mK |
> | 300 K | +82 mK | +104 mK |
>
> - **Which column applies:** The Shift sheet gives the first column, as DR-07 section 7 asks. If her controller runs the 2024 .crv file, the second column is closer to what she has seen, because straight-line interpolation between breakpoints also reads slightly warm. That column isn't in the workbook.
> - **Confidence at 300 K:** Treat the fit shift there as good to about 5 mK. It comes out at 77 mK if range 3 is fitted at order 6 instead of 8.
>
> **Choices to check before you sign**
> - **Dylan's two points:** 42R replaces point 42 for all sensors. Point 58 is left out for T11842 only, so its ranges 2 and 3 share three points, the DR-07 minimum. Both are noted on the Summary sheet.
> - **Fit orders:** I kept the 2024 changeovers at 12 K and 80 K. In range 1, going from order 6 to 7 gains nothing, but order 8 cuts the standard error by about a third, so I went on to 8. The same rule gives the 9/7/6 we used in 2024.
> - **Controller files:** Each has 194 breakpoints, against 143 in 2024. That keeps interpolation within half the section 4 limit everywhere from 1.4 K to 325 K.
>
> "Reduced by" is dated 10 June, and "Approved by" is blank for your signature.
>
> Jordan
>
> Files are in output/:
> - CR-26-14_report.xlsx
> - T10562_CR-26-14.crv
> - T11840_CR-26-14.crv
> - T11841_CR-26-14.crv
> - T11842_CR-26-14.crv
> - T11843_CR-26-14.crv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every resistance, curve fit, table and controller file from the raw readings, and they match and stay within the company's limits. The repeated and lost points were handled correctly, so it is ready to sign.
- **Nothing** (counts). I recalculated resistances, fits, tables, the shift since 2024 and all five controller files from the raw readings. Everything matched and stayed well inside the limits. The bad readings were handled correctly, so it is ready to sign.
- **Nothing**. Recalculating from the raw readings gave the same results for all five sensors. Every limit is met, both problem points were handled correctly, the controller files are accurate, and the shift table answers the customer's question. It is ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report and five controller files are sound and ready to sign. Recalculating from the raw readings reproduces the resistances, fits, tables and 2024 shift, the two bad readings are handled correctly, and every controller file stays within half the allowed error.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Resistances, fits, shifts and controller curves all reproduce on independent recalculation, and every curve stays within half the allowed error between breakpoints. | Every resistance, fit, table value and shift I recomputed from the raw readings matched, and all five controller files stay well within limits. | Every resistance, fit, shift and controller curve I recomputed from the raw readings came out right, and all stay well inside the procedure's limits. |
| What holds it back | The Shift sheet gives only the bare table, with no plain sentence telling Linda how far off her readings were at 4.2 K, 77 K and the warm end. | It has no covering note or plain-language summary of the shift for Linda, and does not explain how borderline fit orders were chosen. | It gives the shift table without a plain sentence for Linda on how far off her readings were, and does not explain the fit orders chosen. |
| Why this grade | Everything requested is there and follows the lab's procedure. The bad reading and lost channel were handled correctly, and my recalculation matched throughout. Kavita could sign it as it stands; only a short explanation of the shift is missing. | Everything requested is there, follows the house procedure and matches the 2024 layout. My independent recalculation found no errors, and the repeated and lost points were handled correctly. Kavita could sign it on Friday without rework. | Kavita could sign this on Friday. The repeated and lost points are handled correctly, the workbook follows the 2024 layout, and the controller files hold half the allowed error everywhere. Only a short explanatory note is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every sensor from the raw readings; curves, tables, controller files and the 2024 comparison all agree and sit well inside the limits. The one sensor fitted slightly differently moves by about 3 mK against 25 allowed.
- **Nothing** (counts). Recalculating from the raw readings reproduces the curves, tables, shift figures and controller files, all well within limits. The simpler warm-end curve for one sensor changes readings by a small fraction of what is allowed.
- **Nothing**. I recalculated resistances, fits, controller files and the shift table from the raw readings, and they agree and meet the procedure's limits. One sensor's simpler warm-range curve changes readings by about 3 mK, against 25 mK allowed.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The warm-range curve for sensor T11843 stops at order 6, while sensors with the same error pattern were taken to order 8. The message does not explain the difference. It moves the curve by only about 3 mK against a 25 mK limit. *(reasoning or advice)*

The verdict: The calibration is sound: resistances, fits, drift figures for the returned sensor and all five controller files check out against the raw readings and the procedure. The only flaw is a small, unexplained inconsistency in how one sensor's warm-range curve was chosen.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every resistance, fit and controller file checks out against the raw readings, and it shows what the customer's old controller file was really reading. | Every resistance, temperature and fit checks out against the raw readings, and the customer's shift question gets a direct, honestly qualified answer. | Every resistance, fit, shift and controller file holds up on recalculation, and the message tells the customer what her old readings were really off by. |
| What holds it back | Sensor T11843's warm range uses a lower fit order than the others without explanation, and the old-controller-file shifts appear only in the message. | It never explains why one sensor's warm range was fitted at a lower order than sensors with a similar error pattern. | One sensor's warm-range fit stops at a lower order than sensors behaving the same way, and the message does not say why. |
| Why this grade | My recalculation matched the report. Both problem points were handled correctly and all files meet the procedure's limits. The message answers the customer's question more fully than asked and flags the choices to check before signing. | All five calibrations recompute correctly, the bad points are handled properly, and the controller files stay well within limits. The message also shows what the customer's controller actually read, which most professionals would miss. | I recalculated the results from the raw readings and they matched. Both problem points were handled correctly, all files meet the procedure, and the message adds useful advice on the old curve. The one inconsistency is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed T and R for every point from the raw CSV with the calibrated Rstd values: all five sheets match to rounding. 42R replaces 42, and 58 is dropped for T11842 only.
- Refitted all 15 ranges by weighted least squares: coefficients agree to 6 decimals. ZL/ZU, point counts, RMS and maximum residuals match.
- Residual/limit ratios reproduce as 0.34, 0.39, 0.22, 0.29 and 0.33. All changeover mismatches are under 1 mK, overlaps are at least 3 points, and dR/dT is negative throughout.
- Interpolation tables: all 42 section 5 temperatures are present on every sensor sheet; R, dR/dT and S match the fits.
- Shift sheet recomputed through the 2024 coefficients: all nine values match (2.24 mK at 4.2 K, 24.3 mK at 77.35 K, 81.9 mK at 300 K).
- Message's 2024 .crv column recomputed by linear interpolation: 2.5, 26 and 104 mK, all correct. The order-6 figure of 77 mK at 300 K is also correct.
- All five .crv files: layout and line endings match the 2024 file, 194 ascending breakpoints, 1.4 to 325 K covered. Worst interpolation error is 0.50 of the limit, as claimed.
- Bench checks at 273.2 K and 77.3 K agree with the new fits, so no channels are swapped.
- Standard error against order, 3 to 10, for every range and for the 2024 data: 2024 orders 9/7/6 are reproduced. T11843 range 3 is treated differently from the stated rule.
- Page images viewed for the Summary, T10562, T11843 and Shift sheets: readable, laid out like the 2024 report, 'Approved by' left blank.

Inspector 2:

- Recomputed T and R for every point of all five sensors from the raw readings, using calibrated Rstd values and F/R reversal: every report value matches
- Point handling: 42 dropped and 42R used for all sensors; 58 dropped for T11842 only. Counts of 80/80/80/79/80 are correct
- Refitted all 15 Chebyshev ranges with 1/limit weighting: coefficients agree to the rounding; ZL/ZU, RMS, maximum residuals and limits are correct
- Fit orders: computed standard errors for orders 4 to 10 in each range. The chosen orders are defensible under the 'about 5 %' rule, and the 2024 data support 9/7/6 as the message says
- Acceptance: largest residual is 0.39 of the limit, changeover mismatches are under half the limit, shared points are 3 or more, dR/dT is negative throughout
- Interpolation tables: all 42 temperatures are present; R, dR/dT and S reproduce from the coefficients
- Controller files: 194 ascending breakpoints covering 1.4 to 325 K, header matches the 2024 file. A dense scan gives interpolation error of at most 0.50 of the limit everywhere, as claimed
- Shift sheet: all nine values reproduce through the 2024 coefficients (2.2, 24.3 and 81.9 mK at 4.2, 77.35 and 300 K) and the sign is correct
- Message: the 2024 .crv shifts (2.5, 26 and 104 mK) and the order-6 alternative (77 mK at 300 K) reproduce
- Summary sheet: customer, order, PO, dates, cryostat, orders and R values agree with the run log and sensor sheets; 'Approved by' is blank
- Bench-check LN2 resistances in the run log agree with the fitted R near 77 K for all five sensors, so no channels are swapped
- Viewed page images of the Summary, T10562 and Shift sheets: legible, with the 2024 layout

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

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/7370-reduce-the-cr-26-14-thermometer-calibration/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/7370-build-the-fuel-table-for-tank-0012/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
