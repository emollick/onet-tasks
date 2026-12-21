# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Valle\_Alto\_HH-25-0417\_statistical\_review.docx

[Open the file](output/Valle_Alto_HH-25-0417_statistical_review.docx) · Word document, 46 KB

Valle Alto Home Health, Inc., Trinity Basin Integrity Partners case HH-25-0417

**To:** Dwight Goldberg, Castner Health Law PLLC

**From:** Judith Howard, Principal, Rio Norte Statistical Consulting

**Date:** January 21, 2026

#### 1. Summary

Trinity Basin Integrity Partners (TBIP) drew a proper random sample, and we reproduced its selection exactly. Its calculation of the \$1,278,308 demand contains one counting error and one departure from the Medicare Program Integrity Manual. **Correcting both gives \$1,202,369, which is \$75,940 (5.9 percent) below the demand.** We found nothing that would justify setting the extrapolation aside.

**Question 1. Was it a proper probability sample, and can it be reproduced?** Yes to both. The universe, the sampling frame, the strata and all 92 random selections check out.

**Question 2. Is \$1,278,308 calculated correctly?** No. The arithmetic is right, but two of the inputs are not:

Table 1. From the demand to the corrected figure

| **Step**                                                       | **Change**    | **Lower limit** |
|----------------------------------------------------------------|---------------|-----------------|
| Demand, as calculated by TBIP                                  |               | \$1,278,308     |
| 1\. Use the 2,787 claims in the sampling frame, not 2,890      | -\$44,531     | \$1,233,778     |
| 2\. Count three underpaid claims as negative amounts, not zero | -\$31,409     | \$1,202,369     |
| **Corrected figure**                                           | **-\$75,940** | **\$1,202,369** |

**Question 3. Is there anything else the reviewer should know?** One point has real money in it, but the file does not settle it. TBIP replaced two sampled claims that Valle Alto had cancelled and refunded. Depending on why they were cancelled, the corrected figure could be as low as \$1,138,889 or as high as \$1,274,415. We kept TBIP's treatment, which falls between the two. The remaining points, on precision and documentation, are small (section 5).

#### 2. What we reviewed

We worked from TBIP's production: the methodology dated November 14, 2025, the universe, the sampling frame, the sample findings and the program listing of November 6, 2025. You told us that TBIP's cover letter describes this as the complete statistical file. We have not seen the demand letter itself and take its amount and date from you.

As you asked, we took TBIP's allowed amount on each claim as given. We express no view on the clinical findings or on any legal question. The workbook that accompanies this report, Valle_Alto_HH-25-0417_workbook.xlsx, holds the calculations as live formulas. The one exception is a simulation, whose result is entered as a fixed value.

#### 3. The sample was properly drawn (Question 1)

In a probability sample, every claim in the frame has a known chance of being chosen and chance alone decides which ones are. TBIP's sample meets that test. The "universe" is every claim in the period, and the "frame" is the list actually sampled from. We checked each step against the data.

##### Universe and frame

The counts and dollars in TBIP's methodology agree with the claim data to the cent. TBIP removed claims with no payment, then paid claims the MAC had already reviewed under Targeted Probe and Educate (TPE). We applied the same two rules to the universe and got the same 2,787 claims in the same order, with no duplicates and no dates outside the period.

Table 2. Universe to sampling frame, recomputed from the claim data

|                                         | **Claims** | **Paid**           | **Agrees with TBIP?** |
|-----------------------------------------|------------|--------------------|-----------------------|
| Universe                                | 2,960      | \$4,475,898.10     | Yes                   |
| Less: zero payment                      | 70         | \$0.00             | Yes                   |
| Less: paid claims with prior TPE review | 103        | \$164,889.74       | Yes                   |
| **Sampling frame**                      | **2,787**  | **\$4,311,008.36** | **Yes**               |

##### Strata

TBIP divided the frame into three groups by paid amount, with boundaries at \$1,300 and \$2,000. We rebuilt the boundaries using the rule TBIP cites (Dalenius and Hodges) and got the same two values. Every claim is in the right stratum.

##### Random selection

TBIP gave its random number generator (SAS RANUNI) and its starting seed (81425). From those we regenerated all 2,787 random numbers. Each one matches the frame file to the nine decimals shown. Taking the lowest 30 numbers in each stratum gives the 90 claims TBIP first selected, and the next two in stratum 2 are the two alternates it used. The selection is fully reproducible.

#### 4. The calculation (Question 2)

TBIP multiplied the average overpayment in each stratum by a number of claims, added the three results to get a point estimate, and then subtracted an allowance for sampling error. The demand is the resulting "lower limit". This is a standard method, and using the lower limit of a one-sided 90 percent interval follows the Manual and favors the provider.

Using TBIP's own inputs we reproduced its point estimate (\$1,580,696.67), standard error (its measure of sampling error, \$235,945.90) and lower limit (\$1,278,308.41) to the cent. The problems are in two of the inputs.

##### Correction 1. The estimate covers 103 claims that were not in the sampling frame

TBIP sampled from 2,787 claims but multiplied by 2,890. The difference is exactly the 103 paid claims it had removed because the MAC had already reviewed them. The match holds in every stratum:

Table 3. Claims in the frame and claims used in the estimate

| **Stratum**                  | **In frame (methodology, Table 2)** | **Used in estimate (program listing)** | **Excess** | **Paid TPE claims removed** |
|------------------------------|-------------------------------------|----------------------------------------|------------|-----------------------------|
| 1\. Under \$1,300            | 859                                 | 893                                    | 34         | 34                          |
| 2\. \$1,300.00 to \$1,999.99 | 1,373                               | 1,423                                  | 50         | 50                          |
| 3\. \$2,000 and over         | 555                                 | 574                                    | 19         | 19                          |
| **Total**                    | **2,787**                           | **2,890**                              | **103**    | **103**                     |

TBIP's formula defines the multiplier as the number of claims in the stratum, and its own Table 2 gives the right numbers. The likeliest explanation is that the program read stratum counts prepared before the TPE claims were taken out. The 103 claims had no chance of being selected, so the sample cannot speak for them, and TBIP had already decided they did not belong.

**Effect:** the point estimate falls by \$55,249 and the lower limit by **\$44,531**. This is a factual error, visible by comparing TBIP's Table 2 with its program listing.

##### Correction 2. Underpayments were counted as zero

On three sampled claims TBIP's reviewers found that Valle Alto had been paid too little. TBIP entered these as zero instead of as negative amounts. It did so openly, in section 7 of its methodology.

Table 4. Sampled claims with an underpayment

| **Claim** | **Paid**       | **Allowed by TBIP** | **Entered by TBIP** | **Correct amount** |
|-----------|----------------|---------------------|---------------------|--------------------|
| 2-06      | \$1,321.76     | \$1,520.02          | \$0.00              | -\$198.26          |
| 2-21      | \$1,435.71     | \$1,511.27          | \$0.00              | -\$75.56           |
| 3-24      | \$2,395.51     | \$3,195.69          | \$0.00              | -\$800.18          |
| **Total** | **\$5,152.98** | **\$6,226.98**      | **\$0.00**          | **-\$1,074.00**    |

TBIP states that its estimate follows chapter 8, section 8.4 of the Manual (Pub. 100-08). That section calls for underpaid sampling units to be recorded as negative overpayments and included in the estimate (section 8.4.5). It is also the sound statistical rule: an average that keeps every error in one direction and discards those in the other is too high.

**Effect:** after Correction 1, the point estimate falls by a further \$27,335 and the lower limit by **\$31,409**. The lower limit falls by more because the negative amounts widen the spread of results, which increases the allowance for sampling error. Made alone, without Correction 1, this change would lower the demand by \$32,516.

##### Corrected estimate

Table 5. Corrected estimate by stratum

| **Stratum** | **Claims in frame** | **Claims in sample** | **Mean net overpayment** | **Standard deviation** | **Estimated overpayment** | **Standard error** |
|-------------|---------------------|----------------------|--------------------------|------------------------|---------------------------|--------------------|
| 1           | 859                 | 30                   | \$254.75                 | \$442.70               | \$218,827                 | \$68,207           |
| 2           | 1,373               | 30                   | \$610.46                 | \$759.72               | \$838,165                 | \$188,351          |
| 3           | 555                 | 30                   | \$794.81                 | \$1,162.36             | \$441,120                 | \$114,553          |
| **Total**   | **2,787**           | **90**               |                          |                        | **\$1,498,112**           | **\$230,761**      |

The corrected lower limit is \$1,498,112 less 1.2816 times \$230,761, or **\$1,202,369**. The worked calculation is in the appendix.

#### 5. Other points for the reviewer (Question 3)

##### The two cancelled claims

Two claims in the original stratum 2 sample, 2-09 (\$1,672.02) and 2-22 (\$1,419.15), were cancelled by Valle Alto in May 2025, after records had been requested on April 8, and the payments were returned. TBIP replaced them with the next two claims in random order. One of these, 2-31, was denied in full (\$1,435.71). The other, 2-32, had no finding.

TBIP disclosed the step, and taking the next claims in random order kept chance in charge of the selection. It does not undermine the sample. The difficulty is in the multiplication. The 30 reviewed claims are all claims that were not cancelled, but their average is applied to all 1,373 claims in the stratum, including any that were cancelled and refunded. Whether that overstates the debt depends on why the two claims were cancelled:

- **If cancellation was routine billing correction**, other claims in the frame were probably refunded at a similar rate and nothing more is owed on them. The two claims should then stay in the sample at \$0, and the figure is \$1,138,889.

- **If the claims were cancelled because they had been sampled**, they may represent similar problems in claims that were not sampled and not refunded. The Manual also treats a sampled claim without records as an overpayment. The two claims would then count as overpaid in full, and the figure is \$1,274,415 before credit for the \$3,091.17 refunded. With Corrections 1 and 2 made, that is still below the demand.

Table 6. Corrected figure under each treatment of the two cancelled claims

| **Treatment**                                                      | **Point estimate** | **Lower limit** | **Change from corrected figure** |
|--------------------------------------------------------------------|--------------------|-----------------|----------------------------------|
| **Replaced by the alternates, as TBIP did (our corrected figure)** | **\$1,498,112**    | **\$1,202,369** | **–**                            |
| Kept in the sample at \$0                                          | \$1,432,405        | \$1,138,889     | -\$63,480                        |
| Kept in the sample as overpaid in full                             | \$1,573,877        | \$1,274,415     | +\$72,046                        |

The file gives the fact of cancellation but not the reason, so we have not changed TBIP's treatment. Valle Alto's billing records should settle the matter. What is needed is a list of every claim in the frame cancelled since March 3, 2025, when the universe was extracted, with dates and reasons. If cancellations ran at something like the sample rate (2 of 30 in stratum 2), the \$0 treatment is well supported. With a complete list, the refunded claims can also simply be taken out of the count, and the workbook has a place to enter them. If few claims outside the sample were cancelled, the \$0 treatment is not supported.

##### Precision

The sample is modest, and the estimate is correspondingly wide: plus or minus 25.3 percent at two-sided 90 percent confidence after our corrections (TBIP's listing shows 24.55 percent before them). TBIP set the sample at 90 with regard to review hours and a rule of thumb, not a precision target, and gave each stratum 30 claims although stratum 2 holds half the frame and accounts for two thirds of the sampling variance. Judging by the sample results, the best possible division of the same 90 claims would have cut the standard error by about 7 percent.

This is a question of efficiency, not validity. Demanding the lower limit instead of the point estimate already allows for it: the corrected figure is \$295,744 below the corrected point estimate.

Overpayments are also lopsided, with many zeros and some full denials, so we tested whether the normal-curve formula treats Valle Alto unfairly. In 200,000 simulated samples built from the corrected findings, the lower limit fell at or below the true total 90.7 percent of the time, against a target of 90. Using the Student t distribution would lower the figure by only \$3,481.

##### Documentation

The file is good enough to reproduce every number, which is the main purpose of documentation. There are gaps:

- The listing names a program (STRATEST.SAS) and an input file of stratum counts (NSTRATA). Neither was supplied. NSTRATA is the more important, because it should show how the wrong counts entered the estimate.

- The only methodology document is dated November 14, 2025, after the reviews and after the estimate was run. The file has no dated sampling plan from before the draw.

- There is no written rule for replacing sampled claims, and no note of how the seed was chosen. We saw no sign that either was used to steer the result.

##### How much weight each point deserves

Table 7. Points reviewed and our assessment

| **Point**                                                     | **Effect on the lower limit**              | **Weight**                                                    |
|---------------------------------------------------------------|--------------------------------------------|---------------------------------------------------------------|
| Wrong claim counts                                            | -\$44,531                                  | Strong. A factual error, shown by TBIP's own documents.       |
| Underpayments set to zero                                     | -\$31,409 (after the counts are corrected) | Strong. Contrary to the Manual TBIP says it followed.         |
| Two cancelled claims replaced                                 | -\$63,480 to +\$72,046                     | Open. Turns on cancellation records that are not in the file. |
| Missing program and count file; no plan dated before the draw | None shown                                 | Low. Every result could be reproduced without them.           |
| Sample size, equal allocation, precision                      | None; the lower limit allows for it        | Low. Not a ground for rejecting the estimate.                 |
| Normal curve instead of Student t                             | -\$3,481                                   | Very low. Immaterial.                                         |
| Universe, frame, strata, seed, random numbers                 | None                                       | No issue. TBIP did these properly.                            |

#### 6. If claim determinations change

If an allowed amount is changed on appeal, enter the new amount in the yellow column of the Claims sheet and the corrected figure updates. No other step is needed. The Claims sheet also shows what the figure would lose if each claim alone were fully reversed.

Individual claims matter a great deal here. Each sampled claim in stratum 2 stands for about 46 claims in the frame, against 29 in stratum 1 and 19 in stratum 3. Fully reversing one full denial in stratum 2 lowers the corrected figure by \$59,000 to \$77,000, which is comparable to our two corrections combined. In stratum 3 the range is \$36,000 to \$53,000, and in stratum 1 it is \$28,000 to \$34,000, apart from one small claim (1-25) worth about \$8,000. These amounts are for one reversal at a time and do not add exactly, so the workbook should be rerun with all changes entered together.

One caution: if the reviewer keeps the two cancelled claims in the sample at \$0, the alternates drop out, and reversing the denial of 2-31 would then change nothing.

#### 7. Conclusion

TBIP's sample is valid and its selection can be reproduced. Its estimate uses the wrong number of claims and leaves out underpayments. On TBIP's own claim findings, the amount supported by its method, correctly applied, is **\$1,202,369**, not \$1,278,308.

Respectfully submitted,

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Judith Howard

Principal, Rio Norte Statistical Consulting

El Paso, Texas

#### Appendix. Formulas and worked calculation

For stratum h, let N be the number of claims in the frame, n the number reviewed, y the mean net overpayment (paid less allowed, negative where underpaid) and s the sample standard deviation with divisor n - 1. These are the formulas in section 8 of TBIP's methodology.

> Point estimate: T = Σ N y
>
> Standard error: SE = √ \[ Σ N² (1 - n/N) s² / n \]
>
> Lower limit: L = T - 1.2816 × SE

With the corrected inputs from Table 5:

> T = 859 × 254.7463 + 1,373 × 610.4627 + 555 × 794.8110 = \$1,498,112.45
>
> SE = √ ( 4,652,132,817 + 35,476,249,634 + 13,122,370,903 ) = \$230,761.25
>
> L = 1,498,112.45 - 1.2816 × 230,761.25 = \$1,202,368.83

**Random numbers.** RANUNI is the recursion x(i) = 397204094 × x(i-1) mod (2³¹ - 1), starting from the seed, with each random number equal to x(i) / (2³¹ - 1). One number was assigned to each frame claim in DCN order. The Draw sheet repeats this with live formulas.

**Student t check.** Satterthwaite's approximation gives 56.6 degrees of freedom and a multiplier of 1.2967 in place of 1.2816.

**Simulation.** Each stratum of the frame was filled with repeats of its 30 net sample amounts. We drew 200,000 stratified samples of 30, 30 and 30 without replacement and compared each lower limit with the known total.

## Valle\_Alto\_HH-25-0417\_workbook.xlsx

[Open the file](output/Valle_Alto_HH-25-0417_workbook.xlsx) · Excel workbook, 653 KB

**Sheet: Summary**

| Valle Alto Home Health / TBIP HH-25-0417: supporting workbook |   |   |   |
|---|---|---|---|
| Supports the Rio Norte Statistical Consulting report to Castner Health Law PLLC. Column B holds the findings as issued; column C follows the Claims sheet. |   |   |   |
| Result | As TBIP issued the findings | On the current allowed amounts | Change |
| CORRECTED FIGURE | 1,202,368.83 | 1,202,368.83 | 0 |
| Point estimate behind it | 1,498,112.45 | 1,498,112.45 | 0 |
| If cancelled claims count as \$0 (alternative A) | 1,138,888.87 | 1,138,888.87 | 0 |
| If cancelled claims count as overpaid in full (alternative B) | 1,274,414.89 | 1,274,414.89 | 0 |
| TBIP's method (2,890 claims, underpayments ignored) | 1,278,308.41 | 1,278,308.41 | 0 |
| Claims whose allowed amount has been changed |   | 0 |   |
| Cancelled claims taken out of the count (Estimate sheet, column J) |   | 0 |   |
| How the demand becomes the corrected figure (findings as issued) |   |   |   |
| Step | Change | Lower limit |   |
| Demand: TBIP lower limit |   | 1,278,308.41 |   |
| Claim counts corrected from 2,890 to 2,787 | -44530.8 | 1,233,777.62 |   |
| Three underpaid claims counted as negative amounts | -31408.8 | 1,202,368.83 |   |
| Checks |   |   |   |
| TBIP's \$1,278,308.41 reproduced to the cent | Yes |   |   |
| Universe, frame and strata agree with the methodology | Yes |   |   |
| Random draw reproduced from the seed | Yes |   |   |
| Claim counts in TBIP's estimate agree with its frame | No: 103 too many |   |   |
| To rerun after a claim is reversed |   |   |   |
| 1. On the Claims sheet, find the sample ID and type the new allowed amount in the yellow column (K). For a full reversal, enter the paid amount. |   |   |   |
| 2. Read the new figure in cell C5 above. The detail is on the Estimate sheet. |   |   |   |
| 3. If the reviewer adopts \$0 for the two cancelled claims, use row 7 instead of row 5. Claims 2-31 and 2-32 then drop out, so reversing 2-31 has no effect on that row. |   |   |   |
| Sheets |   |   |   |
| Claims | Sample claims; enter changed allowed amounts here |   |   |
| Estimate | Live estimate on the current allowed amounts, with alternatives |   |   |
| Reconciliation | Demand to corrected figure, step by step, findings as issued |   |   |
| Sensitivity | What the judgment calls and side points are worth |   |   |
| Frame check | Universe, frame, strata and draw against the methodology |   |   |
| Strata check | Stratum boundaries rebuilt |   |   |
| Draw | Frame with random numbers rebuilt from the seed |   |   |
| Universe | Universe as extracted |   |   |
| Basis | Overpayment amounts by treatment, feeding the estimates |   |   |
| Yellow cells with blue type are inputs. Green cells are the corrected figure. TBIP's clinical findings are taken as given. |   |   |   |

**Sheet: Claims**

| Sample claims: enter changed allowed amounts here |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change only the yellow column. The Summary and Estimate sheets then update. Reconciliation and Sensitivity stay on the findings as TBIP issued them. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To rerun the figure: type the new allowed amount in column K. A full reversal means entering the paid amount from column I. An allowed amount above the paid amount is an underpayment and counts as a negative. Read the result on the Summary or Estimate sheet. To go back, copy column J into column K. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Corrected figure now: |   |   | 1,202,368.83 |   |   |   |
| Sample ID | Stratum | Frame seq | DCN | From | Through | TBIP reason | Role in sample | Paid | Allowed by TBIP | CURRENT ALLOWED (enter here) | Changed? | Net overpayment now | Change in corrected figure if this claim alone is fully reversed |
| 1-01 | 1 | 2592 | 22433856563107TXR | 2024-10-21 | 2024-11-19 | NF | Reviewed | 350.37 | 350.37 | 350.37 |   | 0 |   |
| 1-02 | 1 | 2063 | 22422056087207TXR | 2024-07-03 | 2024-08-01 | NF | Reviewed | 204.96 | 204.96 | 204.96 |   | 0 |   |
| 1-03 | 1 | 254 | 22313055090307TXR | 2023-03-13 | 2023-04-06 | NF | Reviewed | 1085.37 | 1085.37 | 1085.37 |   | 0 |   |
| 1-04 | 1 | 1948 | 22419459615607TXR | 2024-06-06 | 2024-07-05 | NF | Reviewed | 1221.23 | 1221.23 | 1221.23 |   | 0 |   |
| 1-05 | 1 | 188 | 22310757551307TXR | 2023-03-04 | 2023-04-02 | NF | Reviewed | 1298.49 | 1298.49 | 1298.49 |   | 0 |   |
| 1-06 | 1 | 844 | 22328859951207TXR | 2023-09-07 | 2023-10-06 | F2F | Reviewed | 1142.56 | 0 | 0 |   | 1142.56 | -30967.2 |
| 1-07 | 1 | 1037 | 22333857442807TXR | 2023-10-22 | 2023-11-20 | NF | Reviewed | 1118.34 | 1118.34 | 1118.34 |   | 0 |   |
| 1-08 | 1 | 2231 | 22426156058907TXR | 2024-07-16 | 2024-08-14 | NF | Reviewed | 1243.49 | 1243.49 | 1243.49 |   | 0 |   |
| 1-09 | 1 | 2032 | 22421450267307TXR | 2024-06-15 | 2024-07-14 | NF | Reviewed | 1295.32 | 1295.32 | 1295.32 |   | 0 |   |
| 1-10 | 1 | 11 | 22302758375607TXR | 2022-12-28 | 2023-01-06 | HMB | Reviewed | 1085.37 | 0 | 0 |   | 1085.37 | -29564 |
| 1-11 | 1 | 532 | 22321555016107TXR | 2023-06-12 | 2023-07-11 | SKN | Reviewed | 1041.58 | 0 | 0 |   | 1041.58 | -28479 |
| 1-12 | 1 | 412 | 22317954964207TXR | 2023-05-30 | 2023-06-22 | VIS | Reviewed | 1074.38 | 427.42 | 427.42 |   | 646.96 | -18290.7 |
| 1-13 | 1 | 2078 | 22422552164807TXR | 2024-06-23 | 2024-07-22 | NF | Reviewed | 288.42 | 288.42 | 288.42 |   | 0 |   |
| 1-14 | 1 | 1055 | 22334250423607TXR | 2023-10-27 | 2023-11-25 | NF | Reviewed | 1269.47 | 1269.47 | 1269.47 |   | 0 |   |
| 1-15 | 1 | 2548 | 22433054249707TXR | 2024-10-15 | 2024-11-13 | HMB | Reviewed | 1285.58 | 0 | 0 |   | 1285.58 | -34407.7 |
| 1-16 | 1 | 2780 | 22502458080707TXR | 2024-11-25 | 2024-12-24 | HMB | Reviewed | 1121.41 | 0 | 0 |   | 1121.41 | -30450.1 |
| 1-17 | 1 | 1632 | 22412157973307TXR | 2024-03-14 | 2024-04-12 | VIS | Reviewed | 1221.23 | 438.6 | 438.6 |   | 782.63 | -21876.5 |
| 1-18 | 1 | 2373 | 22429450939007TXR | 2024-09-04 | 2024-10-03 | NF | Reviewed | 1255.67 | 1255.67 | 1255.67 |   | 0 |   |
| 1-19 | 1 | 230 | 22312258617507TXR | 2023-03-16 | 2023-04-14 | NF | Reviewed | 1211.77 | 1211.77 | 1211.77 |   | 0 |   |
| 1-20 | 1 | 1738 | 22414954264307TXR | 2024-03-30 | 2024-04-25 | NF | Reviewed | 355.15 | 355.15 | 355.15 |   | 0 |   |
| 1-21 | 1 | 559 | 22322257596207TXR | 2023-07-28 | 2023-08-06 | NF | Reviewed | 427.42 | 427.42 | 427.42 |   | 0 |   |
| 1-22 | 1 | 265 | 22313555221207TXR | 2023-04-23 | 2023-05-10 | NF | Reviewed | 64.91 | 64.91 | 64.91 |   | 0 |   |
| 1-23 | 1 | 2459 | 22431250663607TXR | 2024-09-14 | 2024-10-13 | NF | Reviewed | 1243.49 | 1243.49 | 1243.49 |   | 0 |   |
| 1-24 | 1 | 217 | 22311758686607TXR | 2023-03-26 | 2023-04-24 | NF | Reviewed | 479.83 | 479.83 | 479.83 |   | 0 |   |
| 1-25 | 1 | 2153 | 22424254617307TXR | 2024-07-21 | 2024-08-02 | SKN | Reviewed | 276.47 | 0 | 0 |   | 276.47 | -8056.86 |
| 1-26 | 1 | 382 | 22316959027807TXR | 2023-04-29 | 2023-05-28 | NF | Reviewed | 1107.35 | 1107.35 | 1107.35 |   | 0 |   |
| 1-27 | 1 | 1170 | 22400659695807TXR | 2023-11-29 | 2023-12-28 | NF | Reviewed | 1227.91 | 1227.91 | 1227.91 |   | 0 |   |
| 1-28 | 1 | 856 | 22329251388207TXR | 2023-08-20 | 2023-09-15 | FUN | Reviewed | 1266.03 | 1063.39 | 1063.39 |   | 202.64 | -5940.45 |
| 1-29 | 1 | 538 | 22321754055707TXR | 2023-06-15 | 2023-07-14 | COM | Reviewed | 1142.56 | 1085.37 | 1085.37 |   | 57.19 | -1696.08 |
| 1-30 | 1 | 2212 | 22425753059807TXR | 2024-08-07 | 2024-09-05 | NF | Reviewed | 438.6 | 438.6 | 438.6 |   | 0 |   |
| 2-01 | 2 | 2356 | 22429052491207TXR | 2024-09-05 | 2024-10-04 | SKN | Reviewed | 1800.37 | 0 | 0 |   | 1800.37 | -75541.7 |
| 2-02 | 2 | 2110 | 22423251696507TXR | 2024-07-18 | 2024-08-07 | VIS | Reviewed | 1760.02 | 426.65 | 426.65 |   | 1333.37 | -59790.1 |
| 2-03 | 2 | 819 | 22328359396207TXR | 2023-08-22 | 2023-09-20 | NF | Reviewed | 1892.53 | 1892.53 | 1892.53 |   | 0 |   |
| 2-04 | 2 | 2340 | 22428657583207TXR | 2024-09-04 | 2024-10-03 | POC | Reviewed | 1480.37 | 0 | 0 |   | 1480.37 | -65048.8 |
| 2-05 | 2 | 2084 | 22422558766507TXR | 2024-07-05 | 2024-08-03 | VIS | Reviewed | 1597.76 | 438.6 | 438.6 |   | 1159.16 | -53208.6 |
| 2-06 | 2 | 1466 | 22408154638007TXR | 2024-01-25 | 2024-02-23 | UPC | Reviewed | 1321.76 | 1520.02 | 1520.02 |   | -198.26 |   |
| 2-07 | 2 | 1315 | 22404658886107TXR | 2024-01-05 | 2024-01-24 | NF | Reviewed | 1558.28 | 1558.28 | 1558.28 |   | 0 |   |
| 2-08 | 2 | 1730 | 22414756788807TXR | 2024-04-11 | 2024-05-04 | SKN | Reviewed | 1530.45 | 0 | 0 |   | 1530.45 | -66778 |
| 2-09 | 2 | 2288 | 22427550641007TXR | 2024-07-30 | 2024-08-28 |   | Cancelled, not reviewed | 1672.02 |   |   |   |   |   |
| 2-10 | 2 | 1763 | 22415356231607TXR | 2024-04-24 | 2024-05-23 | NF | Reviewed | 1530.45 | 1530.45 | 1530.45 |   | 0 |   |
| 2-11 | 2 | 148 | 22309156310607TXR | 2023-02-06 | 2023-02-28 | POC | Reviewed | 1651.07 | 0 | 0 |   | 1651.07 | -70811.1 |
| 2-12 | 2 | 875 | 22329756756007TXR | 2023-09-19 | 2023-10-18 | NF | Reviewed | 1625.65 | 1625.65 | 1625.65 |   | 0 |   |
| 2-13 | 2 | 1068 | 22334651532607TXR | 2023-11-16 | 2023-11-26 | F2F | Reviewed | 1455.97 | 0 | 0 |   | 1455.97 | -64194.8 |
| 2-14 | 2 | 1497 | 22408958485007TXR | 2024-02-05 | 2024-03-05 | NF | Reviewed | 1878.29 | 1878.29 | 1878.29 |   | 0 |   |
| 2-15 | 2 | 575 | 22322759108207TXR | 2023-07-20 | 2023-08-06 | SKN | Reviewed | 1851.14 | 0 | 0 |   | 1851.14 | -77083.5 |
| 2-16 | 2 | 1825 | 22416857200707TXR | 2024-04-14 | 2024-05-13 | HMB | Reviewed | 1321.76 | 0 | 0 |   | 1321.76 | -59363.2 |
| 2-17 | 2 | 1758 | 22415252414907TXR | 2024-04-28 | 2024-05-27 | NF | Reviewed | 1460.89 | 1460.89 | 1460.89 |   | 0 |   |
| 2-18 | 2 | 140 | 22308756175207TXR | 2023-02-23 | 2023-03-05 | NF | Reviewed | 1318.93 | 1318.93 | 1318.93 |   | 0 |   |
| 2-19 | 2 | 877 | 22329852679207TXR | 2023-09-10 | 2023-10-09 | NF | Reviewed | 1344.35 | 1344.35 | 1344.35 |   | 0 |   |
| 2-20 | 2 | 2380 | 22429652310607TXR | 2024-09-11 | 2024-10-10 | COM | Reviewed | 1314.97 | 1076.88 | 1076.88 |   | 238.09 | -12259.6 |
| 2-21 | 2 | 182 | 22310655212207TXR | 2023-02-15 | 2023-03-16 | UPC | Reviewed | 1435.71 | 1511.27 | 1511.27 |   | -75.56 |   |
| 2-22 | 2 | 2235 | 22426357061907TXR | 2024-07-22 | 2024-08-20 |   | Cancelled, not reviewed | 1419.15 |   |   |   |   |   |
| 2-23 | 2 | 2549 | 22433055707207TXR | 2024-10-18 | 2024-11-16 | NF | Reviewed | 1948.89 | 1948.89 | 1948.89 |   | 0 |   |
| 2-24 | 2 | 2573 | 22433557530507TXR | 2024-09-29 | 2024-10-28 | VIS | Reviewed | 1916.55 | 288.42 | 288.42 |   | 1628.13 | -70058.5 |
| 2-25 | 2 | 1431 | 22407454175607TXR | 2024-02-09 | 2024-03-09 | NF | Reviewed | 1596.02 | 1596.02 | 1596.02 |   | 0 |   |

… (38 more rows in the original file)

**Sheet: Estimate**

| Estimate on the current allowed amounts |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Driven by the yellow column on the Claims sheet. Formula: T = sum of N x mean; SE = sqrt( sum of N^2 (1 - n/N) s^2 / n ); lower limit = T - z x SE. |   |   |   |   |   |   |   |   |   |
| CORRECTED FIGURE: frame count of 2,787, net of underpayments, TBIP's two alternates retained |   |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error | Cancelled claims to take out of N (optional entry) |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 | 0 |
| Stratum 2 | 1373 | 30 | 14 | 610.463 | 759.725 | 838165 | 35,476,249,633.89 | 188351 | 0 |
| Stratum 3 | 555 | 30 | 15 | 794.811 | 1162.36 | 441120 | 13,122,370,902.77 | 114553 | 0 |
| Total | 2787 | 90 | 39 |   |   | 1,498,112.45 | 53,250,753,353.78 | 230761 |   |
| Point estimate | 1,498,112.45 |   | Optional entry in column J: leave at 0 unless Valle Alto produces a full list of frame claims cancelled and refunded since March 3, 2025. Then enter the number in each stratum. The reviewed claims, including the two alternates, then stand for the claims that remain. Include 2-09 and 2-22 in the … |   |   |   |   |   |   |
| z (one-sided 90 percent) | 1.2816 |   |   |   |   |   |   |   |   |
| CORRECTED FIGURE (lower limit) | 1,202,368.83 |   |   |   |   |   |   |   |   |
| To the cent | 1,202,368.83 |   |   |   |   |   |   |   |   |
| Precision, two-sided 90 percent | 0.2534 |   |   |   |   |   |   |   |   |
| ALTERNATIVE A: cancelled claims 2-09 and 2-22 kept in the sample at \$0; alternates 2-31 and 2-32 dropped |   |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |   |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 |   |
| Stratum 2 | 1373 | 30 | 13 | 562.606 | 751.118 | 772458 | 34,677,045,634.93 | 186218 |   |
| Stratum 3 | 555 | 30 | 15 | 794.811 | 1162.36 | 441120 | 13,122,370,902.77 | 114553 |   |
| Total | 2787 | 90 | 38 |   |   | 1,432,404.79 | 52,451,549,354.82 | 229023 |   |
| Lower limit | 1,138,888.87 |   | Applies if the cancellations were routine billing corrections. See report section 5. |   |   |   |   |   |   |
| ALTERNATIVE B: cancelled claims kept in the sample as overpaid in full |   |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |   |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 |   |
| Stratum 2 | 1373 | 30 | 15 | 665.645 | 774.02 | 913930 | 36,823,871,793.06 | 191895 |   |
| Stratum 3 | 555 | 30 | 15 | 794.811 | 1162.36 | 441120 | 13,122,370,902.77 | 114553 |   |
| Total | 2787 | 90 | 40 |   |   | 1,573,877.33 | 54,598,375,512.94 | 233663 |   |
| Lower limit | 1,274,414.89 |   | Applies if the claims were cancelled because they were sampled. Before credit for the \$3,091.17 already refunded on the two claims. See report section 5. |   |   |   |   |   |   |
| FOR COMPARISON: TBIP's own method on the current allowed amounts |   |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |   |
| Stratum 1 | 893 | 30 | 10 | 254.746 | 442.703 | 227488 | 5,034,619,637.54 | 70955.1 |   |
| Stratum 2 | 1423 | 30 | 14 | 619.59 | 751.009 | 881677 | 37,267,082,751.94 | 193047 |   |
| Stratum 3 | 574 | 30 | 15 | 821.484 | 1133.32 | 471532 | 13,368,764,869.13 | 115623 |   |
| Total | 2890 | 90 | 39 |   |   | 1,580,696.67 | 55,670,467,258.61 | 235946 |   |
| Lower limit | 1,278,308.41 |   | 2,890 claims, underpaid claims set to zero. Equals \$1,278,308 until an allowed amount is changed. |   |   |   |   |   |   |

**Sheet: Reconciliation**

| From the \$1,278,308 demand to the corrected figure |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Uses the allowed amounts as TBIP issued them, so this page does not move when claims are reversed. |   |   |   |   |   |   |   |   |
| z used by TBIP (one-sided 90 percent) | 1.2816 |   |   |   |   |   |   |   |
| Bridge | Point estimate |   |   | Standard error | Lower limit | Change in lower limit | Printed by TBIP (listing) | Difference |
| 0. As issued by TBIP | 1,580,696.67 |   |   | 235946 | 1,278,308.41 |   | 1,278,308.41 | 0 |
| 1. Claim counts corrected to the frame | 1,525,447.61 |   |   | 227583 | 1,233,777.62 | -44530.8 |   |   |
| 2. Underpaid claims counted (corrected figure) | 1,498,112.45 |   |   | 230761 | 1,202,368.83 | -31408.8 |   |   |
| Total change |   |   |   |   |   | -75939.6 |   |   |
| Total change as share of the demand |   |   |   |   |   | -0.0594 |   |   |
| Each correction on its own |   |   |   |   |   |   |   |   |
| Claim counts alone | 1,525,447.61 |   |   | 227583 | 1,233,777.62 | -44530.8 |   |   |
| Underpayments alone | 1,552,398.36 |   |   | 239237 | 1,245,791.95 | -32516.5 |   |   |
| The two corrections overlap slightly, so the amounts on their own do not add exactly to the total. The order in the bridge follows the order in which TBIP's procedure would apply them. |   |   |   |   |   |   |   |   |
| STEP 0. TBIP's calculation, as issued |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |
| Stratum 1 | 893 | 30 | 10 | 254.746 | 442.703 | 227488 | 5,034,619,637.54 | 70955.1 |
| Stratum 2 | 1423 | 30 | 14 | 619.59 | 751.009 | 881677 | 37,267,082,751.94 | 193047 |
| Stratum 3 | 574 | 30 | 15 | 821.484 | 1133.32 | 471532 | 13,368,764,869.13 | 115623 |
| Total | 2890 | 90 | 39 |   |   | 1,580,696.67 | 55,670,467,258.61 | 235946 |
| STEP 1. Claim counts corrected to the sampling frame |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 |
| Stratum 2 | 1373 | 30 | 14 | 619.59 | 751.009 | 850697 | 34,666,973,711.30 | 186191 |
| Stratum 3 | 555 | 30 | 15 | 821.484 | 1133.32 | 455923 | 12,474,776,669.60 | 111691 |
| Total | 2787 | 90 | 39 |   |   | 1,525,447.61 | 51,793,883,198.02 | 227583 |
| STEP 2. Underpaid claims counted as negative amounts (corrected figure) |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 |
| Stratum 2 | 1373 | 30 | 14 | 610.463 | 759.725 | 838165 | 35,476,249,633.89 | 188351 |
| Stratum 3 | 555 | 30 | 15 | 794.811 | 1162.36 | 441120 | 13,122,370,902.77 | 114553 |
| Total | 2787 | 90 | 39 |   |   | 1,498,112.45 | 53,250,753,353.78 | 230761 |
| SIDE CALCULATION. Underpayments counted, but TBIP's claim counts left as they were |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |
| Stratum 1 | 893 | 30 | 10 | 254.746 | 442.703 | 227488 | 5,034,619,637.54 | 70955.1 |
| Stratum 2 | 1423 | 30 | 14 | 610.463 | 759.725 | 868688 | 38,137,056,376.61 | 195287 |
| Stratum 3 | 574 | 30 | 15 | 794.811 | 1162.36 | 456222 | 14,062,768,077.62 | 118587 |
| Total | 2890 | 90 | 39 |   |   | 1,552,398.36 | 57,234,444,091.77 | 239237 |
| Step 0 against TBIP's program listing |   |   |   |   |   |   |   |   |
| Item | Recomputed |   |   | Printed by TBIP | Difference |   |   |   |
| Stratum 1 mean | 254.746 |   |   | 254.746 | 0 |   |   |   |
| Stratum 2 mean | 619.59 |   |   | 619.59 | 0 |   |   |   |
| Stratum 3 mean | 821.484 |   |   | 821.484 | 0 |   |   |   |
| Stratum 1 standard deviation | 442.703 |   |   | 442.703 | 0 |   |   |   |
| Stratum 2 standard deviation | 751.009 |   |   | 751.009 | 0 |   |   |   |
| Stratum 3 standard deviation | 1133.32 |   |   | 1133.32 | 0 |   |   |   |
| Point estimate | 1,580,696.67 |   |   | 1,580,696.67 | 0 |   |   |   |
| Standard error | 235946 |   |   | 235946 | 0 |   |   |   |
| Sample overpayment | 50874.6 |   |   | 50874.6 | 0 |   |   |   |
| Sample paid | 146636 |   |   | 146636 | 0 |   |   |   |
| Claims with an overpayment | 39 |   |   | 39 | 0 |   |   |   |

**Sheet: Sensitivity**

| Sensitivity of the corrected figure |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Uses the allowed amounts as TBIP issued them. Shows how much each judgment or side point is worth. |   |   |   |   |   |   |   |   |
| Treatment | Point estimate |   |   | Standard error | Lower limit | Change from corrected figure | Comment |   |
| Corrected figure | 1,498,112.45 |   |   | 230761 | 1,202,368.83 | 0 | TBIP's two alternates retained. |   |
| A. Cancelled claims at \$0 | 1,432,404.79 |   |   | 229023 | 1,138,888.87 | -63480 | Right if the cancellations were routine, so that other claims in the frame were refunded at a similar rate. |   |
| B. Cancelled claims as overpaid in full | 1,573,877.33 |   |   | 233663 | 1,274,414.89 | 72046.1 | Right if the claims were cancelled because they were sampled. Before credit for \$3,091.17 refunded. |   |
| C. All 32 claims, cancelled at \$0 | 1,445,727.12 |   |   | 223916 | 1,158,756.55 | -43612.3 | Keeps every claim reviewed. Close to A. |   |
| Student t in place of normal | 1,498,112.45 |   |   | 230761 | 1,198,887.91 | -3480.93 | Small. |   |
| Unrounded z (1.28155) | 1,498,112.45 |   |   | 230761 | 1,202,380.01 | 11.1768 | Rounding only. |   |
| Check of the lower limit by simulation (fixed result, not a formula). Each stratum of the frame was filled with repeats of its 30 net sample amounts, and 200,000 stratified samples of 30-30-30 were drawn without replacement. The one-sided 90 percent lower limit fell at or below the true total in … |   |   |   |   |   |   |   |   |
| Degrees of freedom for the t check (Satterthwaite) | 56.619 |   |   |   |   |   |   |   |
| t multiplier, one-sided 90 percent | 1.2967 |   |   |   |   |   |   |   |
| Share of variance from stratum 2 | 0.6662 |   |   |   |   |   |   |   |
| Precision of corrected figure, two-sided 90 percent | 0.2534 |   |   |   |   |   |   |   |
| Standard error if the 90 claims had been allocated optimally | 214080 | -0.0723 |   |   |   |   |   |   |
| A. Cancelled claims at \$0, alternates dropped |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 |
| Stratum 2 | 1373 | 30 | 13 | 562.606 | 751.118 | 772458 | 34,677,045,634.93 | 186218 |
| Stratum 3 | 555 | 30 | 15 | 794.811 | 1162.36 | 441120 | 13,122,370,902.77 | 114553 |
| Total | 2787 | 90 | 38 |   |   | 1,432,404.79 | 52,451,549,354.82 | 229023 |
| B. Cancelled claims as overpaid in full, alternates dropped |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 |
| Stratum 2 | 1373 | 30 | 15 | 665.645 | 774.02 | 913930 | 36,823,871,793.06 | 191895 |
| Stratum 3 | 555 | 30 | 15 | 794.811 | 1162.36 | 441120 | 13,122,370,902.77 | 114553 |
| Total | 2787 | 90 | 40 |   |   | 1,573,877.33 | 54,598,375,512.94 | 233663 |
| C. All 32 claims, cancelled claims at \$0 |   |   |   |   |   |   |   |   |
| Stratum | Claims counted (N) | Claims in sample (n) | Claims with an over-payment | Mean per claim | Standard deviation | Estimated total (N x mean) | Variance: N^2 (1-n/N) s^2/n | Standard error |
| Stratum 1 | 859 | 30 | 10 | 254.746 | 442.703 | 218827 | 4,652,132,817.12 | 68206.5 |
| Stratum 2 | 1373 | 32 | 14 | 572.309 | 749.99 | 785780 | 32,363,811,105.06 | 179899 |
| Stratum 3 | 555 | 30 | 15 | 794.811 | 1162.36 | 441120 | 13,122,370,902.77 | 114553 |
| Total | 2787 | 92 | 39 |   |   | 1,445,727.12 | 50,138,314,824.95 | 223916 |

**Sheet: Frame check**

| Universe, frame and strata checks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts and totals are computed from the Universe and Draw sheets and compared with the methodology document. |   |   |   |   |   |   |
| From universe to frame | Claims, recomputed | Paid, recomputed | Claims, TBIP | Paid, TBIP | Claims agree? | Paid agrees? |
| Universe | 2960 | 4,475,898.10 | 2960 | 4,475,898.10 | Yes | Yes |
| Less: zero payment | 70 | 0 | 70 | 0 | Yes | Yes |
| Less: paid claims with prior TPE review | 103 | 164890 | 103 | 164890 | Yes | Yes |
| Sampling frame | 2787 | 4,311,008.36 | 2787 | 4,311,008.36 | Yes | Yes |
| Frame file as supplied (Draw sheet) | 2787 | 4,311,008.36 | 2787 | 4,311,008.36 | Yes | Yes |
| Universe claims wrongly in or out of the frame | 0 |   | 0 |   | Yes |   |
| Duplicate DCNs in the frame | 0 |   | 0 |   | Yes |   |
| Frame claims in the wrong stratum | 0 |   | 0 |   | Yes |   |
| Through dates outside 2023-2024 | 0 |   | 0 |   | Yes |   |
| Stratum counts: the frame against the counts used in TBIP's estimate |   |   |   |   |   |   |
| Stratum | Claims in frame (correct N) | Paid in frame | N used by TBIP (listing) | Paid claims before TPE removed | Overcount | N used = count before TPE removed? |
| Stratum 1: under \$1,300.00 | 859 | 799492 | 893 | 893 | 34 | Yes |
| Stratum 2: \$1,300.00 to \$1,999.99 | 1373 | 2,159,902.97 | 1423 | 1423 | 50 | Yes |
| Stratum 3: \$2,000.00 and over | 555 | 1,351,612.93 | 574 | 574 | 19 | Yes |
| Total | 2787 | 4,311,008.36 | 2890 | 2890 | 103 | Yes |
| The overcount of 103 equals the 103 paid claims TBIP removed from the frame because the MAC had already reviewed them under TPE. |   |   |   |   |   |   |
| Reproduction of the draw |   |   |   |   |   |   |
| Check | Result |   | Expected |   | Agree? |   |
| Largest gap between recomputed and supplied random numbers (nine decimals supplied) | 0 |   | 0 |   | Yes |   |
| Frame claims where sample status differs from random number order | 0 |   | 0 |   | Yes |   |
| Claims selected, including two alternates | 92 |   | 92 |   | Yes |   |
| Stratum 2 alternates are ranks 31 and 32 | 2 |   | 2 |   | Yes |   |

**Sheet: Strata check**

| Stratum boundaries: cumulative square root of frequency rule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| \$100 classes of paid amount, computed from the frame (Dalenius and Hodges). |   |   |   |   |   |   |   |
| Class from | To under | Claims | Square root | Cumulative | Distance from one third | Distance from two thirds | Closest class ends at |
| 0 | 100 | 13 | 3.6056 | 3.6056 | 82.6743 | 168.954 |   |
| 100 | 200 | 41 | 6.4031 | 10.0087 | 76.2712 | 162.551 |   |
| 200 | 300 | 73 | 8.544 | 18.5527 | 67.7272 | 154.007 |   |
| 300 | 400 | 51 | 7.1414 | 25.6941 | 60.5857 | 146.866 |   |
| 400 | 500 | 51 | 7.1414 | 32.8355 | 53.4443 | 139.724 |   |
| 500 | 600 | 13 | 3.6056 | 36.4411 | 49.8388 | 136.119 |   |
| 600 | 700 | 0 | 0 | 36.4411 | 49.8388 | 136.119 |   |
| 700 | 800 | 0 | 0 | 36.4411 | 49.8388 | 136.119 |   |
| 800 | 900 | 0 | 0 | 36.4411 | 49.8388 | 136.119 |   |
| 900 | 1000 | 0 | 0 | 36.4411 | 49.8388 | 136.119 |   |
| 1000 | 1100 | 114 | 10.6771 | 47.1182 | 39.1617 | 125.442 |   |
| 1100 | 1200 | 241 | 15.5242 | 62.6423 | 23.6375 | 109.917 |   |
| 1200 | 1300 | 262 | 16.1864 | 78.8288 | 7.4511 | 93.731 | Boundary \$1,300 |
| 1300 | 1400 | 308 | 17.5499 | 96.3787 | 10.0988 | 76.181 |   |
| 1400 | 1500 | 228 | 15.0997 | 111.478 | 25.1985 | 61.0814 |   |
| 1500 | 1600 | 312 | 17.6635 | 129.142 | 42.862 | 43.4178 |   |
| 1600 | 1700 | 173 | 13.1529 | 142.295 | 56.015 | 30.2649 |   |
| 1700 | 1800 | 141 | 11.8743 | 154.169 | 67.8893 | 18.3905 |   |
| 1800 | 1900 | 104 | 10.198 | 164.367 | 78.0873 | 8.1925 |   |
| 1900 | 2000 | 107 | 10.3441 | 174.711 | 88.4314 | 2.1516 | Boundary \$2,000 |
| 2000 | 2100 | 92 | 9.5917 | 184.303 | 98.0231 | 11.7432 |   |
| 2100 | 2200 | 57 | 7.5498 | 191.853 | 105.573 | 19.2931 |   |
| 2200 | 2300 | 95 | 9.7468 | 201.6 | 115.32 | 29.0399 |   |
| 2300 | 2400 | 62 | 7.874 | 209.474 | 123.194 | 36.9139 |   |
| 2400 | 2500 | 51 | 7.1414 | 216.615 | 130.335 | 44.0553 |   |
| 2500 | 2600 | 45 | 6.7082 | 223.323 | 137.043 | 50.7635 |   |
| 2600 | 2700 | 35 | 5.9161 | 229.239 | 142.959 | 56.6796 |   |
| 2700 | 2800 | 41 | 6.4031 | 235.642 | 149.363 | 63.0827 |   |
| 2800 | 2900 | 22 | 4.6904 | 240.333 | 154.053 | 67.7731 |   |
| 2900 | 3000 | 13 | 3.6056 | 243.938 | 157.659 | 71.3787 |   |
| 3000 | 3100 | 8 | 2.8284 | 246.767 | 160.487 | 74.2071 |   |
| 3100 | 3200 | 22 | 4.6904 | 251.457 | 165.177 | 78.8975 |   |
| 3200 | 3300 | 5 | 2.2361 | 253.693 | 167.413 | 81.1336 |   |
| 3300 | 3400 | 3 | 1.7321 | 255.425 | 169.145 | 82.8656 |   |
| 3400 | 3500 | 1 | 1 | 256.425 | 170.145 | 83.8656 |   |
| 3500 | 3600 | 1 | 1 | 257.425 | 171.145 | 84.8656 |   |
| 3600 | 3700 | 2 | 1.4142 | 258.84 | 172.56 | 86.2799 |   |
| One third of total |   | 86.2799 |   |   |   |   |   |
| Two thirds of total |   | 172.56 |   |   |   |   |   |

**Sheet: Draw**

| Sampling frame and reproduction of the random draw |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RANUNI recomputed: x(i) = 397204094 x x(i-1) mod (2^31 - 1), random number = x / (2^31 - 1), starting from the seed. |   |   |   |   |   |   |   |   |   |   |   |   |
| Seed | 81425 | Multiplier, split so that Excel keeps every digit: 397204094 = 6060 x 65536 + 55934 |   |   |   |   |   |   |   |   |   |   |
| Modulus | 2147483647 |   |   |   |   |   |   |   |   |   |   |   |
| Frame seq | DCN | Paid | TBIP stratum | Stratum recomputed | TBIP random no. | x(i) recomputed | Random no. recomputed | Difference | Rank in stratum | TBIP sample ID | ID expected from rank | Agree? |
| 1 | 22300552278107TXR | 1932.37 | 2 | 2 | 0.5772 | 1239630130 | 0.5772 | 0 | 829 |   |   | 1 |
| 2 | 22300852248107TXR | 1797.9 | 2 | 2 | 0.4737 | 1017202642 | 0.4737 | -0 | 676 |   |   | 1 |
| 3 | 22301252210407TXR | 2423.7 | 3 | 3 | 0.6941 | 1490618490 | 0.6941 | 0 | 376 |   |   | 1 |
| 4 | 22301555996607TXR | 2304.86 | 3 | 3 | 0.5347 | 1148259038 | 0.5347 | 0 | 279 |   |   | 1 |
| 5 | 22301855778707TXR | 2548.38 | 3 | 3 | 0.4899 | 1052058098 | 0.4899 | 0 | 257 |   |   | 1 |
| 6 | 22301954157707TXR | 1907.12 | 2 | 2 | 0.4082 | 876610469 | 0.4082 | -0 | 586 |   |   | 1 |
| 7 | 22302058060207TXR | 1387.62 | 2 | 2 | 0.0792 | 170024211 | 0.0792 | 0 | 120 |   |   | 1 |
| 8 | 22302456228207TXR | 1911.42 | 2 | 2 | 0.9985 | 2144328076 | 0.9985 | -0 | 1371 |   |   | 1 |
| 9 | 22302556337107TXR | 1892.53 | 2 | 2 | 0.4786 | 1027751287 | 0.4786 | -0 | 682 |   |   | 1 |
| 10 | 22302756029507TXR | 2222.26 | 3 | 3 | 0.1815 | 389691185 | 0.1815 | -0 | 105 |   |   | 1 |
| 11 | 22302758375607TXR | 1085.37 | 1 | 1 | 0.0146 | 31373289 | 0.0146 | 0 | 10 | 1-10 | 1-10 | 1 |
| 12 | 22302859917107TXR | 1972.21 | 2 | 2 | 0.1572 | 337607218 | 0.1572 | -0 | 229 |   |   | 1 |
| 13 | 22302959290207TXR | 2253.34 | 3 | 3 | 0.6318 | 1356696886 | 0.6318 | -0 | 341 |   |   | 1 |
| 14 | 22302959916607TXR | 1573.78 | 2 | 2 | 0.5042 | 1082687410 | 0.5042 | 0 | 725 |   |   | 1 |
| 15 | 22303154103807TXR | 2438.64 | 3 | 3 | 0.6676 | 1433672225 | 0.6676 | 0 | 362 |   |   | 1 |
| 16 | 22303158949107TXR | 2135.19 | 3 | 3 | 0.0185 | 39794897 | 0.0185 | -0 | 11 | 3-11 | 3-11 | 1 |
| 17 | 22303254722207TXR | 2594.75 | 3 | 3 | 0.4149 | 891044116 | 0.4149 | 0 | 221 |   |   | 1 |
| 18 | 22303255834107TXR | 2091.74 | 3 | 3 | 0.5202 | 1117117481 | 0.5202 | -0 | 271 |   |   | 1 |
| 19 | 22303257342707TXR | 1952.29 | 2 | 2 | 0.0789 | 169483974 | 0.0789 | -0 | 119 |   |   | 1 |
| 20 | 22303452453107TXR | 1252.98 | 1 | 1 | 0.3747 | 804656979 | 0.3747 | -0 | 312 |   |   | 1 |
| 21 | 22303453787407TXR | 1269.47 | 1 | 1 | 0.6611 | 1419715992 | 0.6611 | -0 | 554 |   |   | 1 |
| 22 | 22303550195807TXR | 2790.36 | 3 | 3 | 0.2978 | 639553502 | 0.2978 | 0 | 167 |   |   | 1 |
| 23 | 22303652356407TXR | 1952.29 | 2 | 2 | 0.2686 | 576872215 | 0.2686 | 0 | 394 |   |   | 1 |
| 24 | 22303658163807TXR | 2682.51 | 3 | 3 | 0.3454 | 741637961 | 0.3454 | -0 | 187 |   |   | 1 |
| 25 | 22303758803107TXR | 345.69 | 1 | 1 | 0.1442 | 309588173 | 0.1442 | 0 | 114 |   |   | 1 |
| 26 | 22303853548007TXR | 1887.72 | 2 | 2 | 0.0646 | 138729334 | 0.0646 | 0 | 95 |   |   | 1 |
| 27 | 22304050567807TXR | 1932.37 | 2 | 2 | 0.1263 | 271323498 | 0.1263 | 0 | 192 |   |   | 1 |
| 28 | 22304156748507TXR | 2231.19 | 3 | 3 | 0.4432 | 951752735 | 0.4432 | -0 | 236 |   |   | 1 |
| 29 | 22304252863007TXR | 1637.5 | 2 | 2 | 0.7008 | 1504929833 | 0.7008 | -0 | 993 |   |   | 1 |
| 30 | 22304358806907TXR | 1331.29 | 2 | 2 | 0.3136 | 673418519 | 0.3136 | -0 | 454 |   |   | 1 |
| 31 | 22304454363207TXR | 1318.24 | 2 | 2 | 0.84 | 1803919093 | 0.84 | 0 | 1181 |   |   | 1 |
| 32 | 22304454657307TXR | 2241.66 | 3 | 3 | 0.1924 | 413144125 | 0.1924 | 0 | 111 |   |   | 1 |
| 33 | 22304551295007TXR | 2520.05 | 3 | 3 | 0.0669 | 143649997 | 0.0669 | -0 | 38 |   |   | 1 |
| 34 | 22304553024507TXR | 1298.49 | 1 | 1 | 0.6001 | 1288604534 | 0.6001 | 0 | 512 |   |   | 1 |
| 35 | 22304554500507TXR | 2520.05 | 3 | 3 | 0.093 | 199751114 | 0.093 | -0 | 56 |   |   | 1 |
| 36 | 22304555936007TXR | 1946.11 | 2 | 2 | 0.3703 | 795131803 | 0.3703 | 0 | 528 |   |   | 1 |
| 37 | 22304559542907TXR | 1992.13 | 2 | 2 | 0.6301 | 1353213695 | 0.6301 | -0 | 889 |   |   | 1 |
| 38 | 22304658156207TXR | 1331.29 | 2 | 2 | 0.5456 | 1171719676 | 0.5456 | -0 | 781 |   |   | 1 |
| 39 | 22304754707207TXR | 1074.38 | 1 | 1 | 0.384 | 824737090 | 0.384 | 0 | 323 |   |   | 1 |
| 40 | 22304757560807TXR | 1984.92 | 2 | 2 | 0.594 | 1275560783 | 0.594 | -0 | 848 |   |   | 1 |
| 41 | 22304758257507TXR | 1930.31 | 2 | 2 | 0.3879 | 833088602 | 0.3879 | 0 | 559 |   |   | 1 |
| 42 | 22304758564107TXR | 1318.93 | 2 | 2 | 0.7154 | 1536308012 | 0.7154 | -0 | 1015 |   |   | 1 |
| 43 | 22304759449307TXR | 2560.58 | 3 | 3 | 0.9378 | 2013828509 | 0.9378 | 0 | 535 |   |   | 1 |
| 44 | 22304854145807TXR | 1085.37 | 1 | 1 | 0.2056 | 441514134 | 0.2056 | 0 | 173 |   |   | 1 |
| 45 | 22304953191907TXR | 2983.9 | 3 | 3 | 0.8374 | 1798319160 | 0.8374 | 0 | 471 |   |   | 1 |
| 46 | 22304953282007TXR | 345.69 | 1 | 1 | 0.1939 | 416340789 | 0.1939 | -0 | 162 |   |   | 1 |
| 47 | 22305056281707TXR | 1119.37 | 1 | 1 | 0.2552 | 548016252 | 0.2552 | 0 | 217 |   |   | 1 |
| 48 | 22305056834407TXR | 134.14 | 1 | 1 | 0.2742 | 588800070 | 0.2742 | -0 | 232 |   |   | 1 |
| 49 | 22305151355407TXR | 2393.99 | 3 | 3 | 0.0586 | 125879402 | 0.0586 | 0 | 33 |   |   | 1 |
| 50 | 22305154329607TXR | 2336.81 | 3 | 3 | 0.6816 | 1463694669 | 0.6816 | 0 | 368 |   |   | 1 |
| 51 | 22305154555007TXR | 1924.47 | 2 | 2 | 0.4131 | 887147517 | 0.4131 | -0 | 595 |   |   | 1 |
| 52 | 22305250215607TXR | 1435.71 | 2 | 2 | 0.5556 | 1193125250 | 0.5556 | 0 | 792 |   |   | 1 |
| 53 | 22305350504107TXR | 1651.07 | 2 | 2 | 0.3596 | 772245236 | 0.3596 | -0 | 514 |   |   | 1 |
| 54 | 22305353124307TXR | 2690.92 | 3 | 3 | 0.3834 | 823375623 | 0.3834 | -0 | 206 |   |   | 1 |
| 55 | 22305353491107TXR | 1723.54 | 2 | 2 | 0.1589 | 341302425 | 0.1589 | -0 | 235 |   |   | 1 |

… (2,732 more rows in the original file)

**Sheet: Universe**

| Universe as extracted by TBIP (2,960 claims), sorted by DCN |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Masked beneficiary numbers and billing codes are left out because no calculation uses them. |   |   |   |   |   |   |   |   |   |
| DCN | TOB | From | Through | Paid | Status | Prior review | Belongs in frame? | In TBIP frame? | Agree? |
| 22300552278107TXR | 329 | 2022-12-03 | 2023-01-01 | 1932.37 | P |   | 1 | 1 | 1 |
| 22300852248107TXR | 329 | 2022-12-05 | 2023-01-03 | 1797.9 | P |   | 1 | 1 | 1 |
| 22301252210407TXR | 329 | 2022-12-09 | 2023-01-05 | 2423.7 | P |   | 1 | 1 | 1 |
| 22301555996607TXR | 329 | 2022-12-04 | 2023-01-02 | 2304.86 | P |   | 1 | 1 | 1 |
| 22301855778707TXR | 329 | 2022-12-17 | 2023-01-15 | 2548.38 | P |   | 1 | 1 | 1 |
| 22301954157707TXR | 329 | 2022-12-07 | 2023-01-05 | 1907.12 | P |   | 1 | 1 | 1 |
| 22302058060207TXR | 329 | 2022-12-18 | 2023-01-06 | 1387.62 | P |   | 1 | 1 | 1 |
| 22302254406307TXR | 329 | 2022-12-19 | 2023-01-17 | 0 | R |   | 0 | 0 | 1 |
| 22302456228207TXR | 329 | 2023-01-03 | 2023-01-17 | 1911.42 | P |   | 1 | 1 | 1 |
| 22302556337107TXR | 329 | 2022-12-24 | 2023-01-22 | 1892.53 | P |   | 1 | 1 | 1 |
| 22302756029507TXR | 329 | 2022-12-25 | 2023-01-23 | 2222.26 | P |   | 1 | 1 | 1 |
| 22302758375607TXR | 329 | 2022-12-28 | 2023-01-06 | 1085.37 | P |   | 1 | 1 | 1 |
| 22302859917107TXR | 329 | 2022-12-08 | 2023-01-06 | 1972.21 | P |   | 1 | 1 | 1 |
| 22302959290207TXR | 329 | 2022-12-10 | 2023-01-08 | 2253.34 | P |   | 1 | 1 | 1 |
| 22302959916607TXR | 329 | 2022-12-18 | 2023-01-16 | 1573.78 | P |   | 1 | 1 | 1 |
| 22303154103807TXR | 329 | 2022-12-28 | 2023-01-26 | 2438.64 | P |   | 1 | 1 | 1 |
| 22303158949107TXR | 329 | 2022-12-26 | 2023-01-13 | 2135.19 | P |   | 1 | 1 | 1 |
| 22303254722207TXR | 329 | 2022-12-22 | 2023-01-20 | 2594.75 | P |   | 1 | 1 | 1 |
| 22303255834107TXR | 329 | 2022-12-14 | 2023-01-12 | 2091.74 | P |   | 1 | 1 | 1 |
| 22303257342707TXR | 329 | 2022-12-11 | 2023-01-09 | 1952.29 | P |   | 1 | 1 | 1 |
| 22303452453107TXR | 329 | 2022-12-20 | 2023-01-18 | 1252.98 | P |   | 1 | 1 | 1 |
| 22303453787407TXR | 329 | 2022-12-29 | 2023-01-25 | 1269.47 | P |   | 1 | 1 | 1 |
| 22303550195807TXR | 329 | 2022-12-21 | 2023-01-19 | 2790.36 | P |   | 1 | 1 | 1 |
| 22303652356407TXR | 329 | 2023-01-06 | 2023-01-28 | 1952.29 | P |   | 1 | 1 | 1 |
| 22303658163807TXR | 329 | 2022-12-30 | 2023-01-28 | 2682.51 | P |   | 1 | 1 | 1 |
| 22303758803107TXR | 329 | 2023-01-02 | 2023-01-31 | 345.69 | P |   | 1 | 1 | 1 |
| 22303853548007TXR | 329 | 2022-12-25 | 2023-01-23 | 1887.72 | P |   | 1 | 1 | 1 |
| 22304050567807TXR | 329 | 2023-01-05 | 2023-02-03 | 1932.37 | P |   | 1 | 1 | 1 |
| 22304156748507TXR | 329 | 2023-01-02 | 2023-01-31 | 2231.19 | P |   | 1 | 1 | 1 |
| 22304252863007TXR | 329 | 2023-01-15 | 2023-01-28 | 1637.5 | P |   | 1 | 1 | 1 |
| 22304358806907TXR | 329 | 2022-12-17 | 2023-01-15 | 1331.29 | P |   | 1 | 1 | 1 |
| 22304454363207TXR | 329 | 2022-12-24 | 2023-01-22 | 1318.24 | P |   | 1 | 1 | 1 |
| 22304454657307TXR | 329 | 2023-01-05 | 2023-02-03 | 2241.66 | P |   | 1 | 1 | 1 |
| 22304551295007TXR | 329 | 2022-12-20 | 2023-01-18 | 2520.05 | P |   | 1 | 1 | 1 |
| 22304552956107TXR | 329 | 2023-01-02 | 2023-01-31 | 0 | D |   | 0 | 0 | 1 |
| 22304553024507TXR | 329 | 2023-01-03 | 2023-02-01 | 1298.49 | P |   | 1 | 1 | 1 |
| 22304554500507TXR | 329 | 2022-12-21 | 2023-01-19 | 2520.05 | P |   | 1 | 1 | 1 |
| 22304555936007TXR | 329 | 2022-12-29 | 2023-01-27 | 1946.11 | P |   | 1 | 1 | 1 |
| 22304559542907TXR | 329 | 2022-12-23 | 2023-01-21 | 1992.13 | P |   | 1 | 1 | 1 |
| 22304658156207TXR | 329 | 2023-01-16 | 2023-01-28 | 1331.29 | P |   | 1 | 1 | 1 |
| 22304754707207TXR | 329 | 2023-01-06 | 2023-02-04 | 1074.38 | P |   | 1 | 1 | 1 |
| 22304757560807TXR | 329 | 2023-01-07 | 2023-02-05 | 1984.92 | P |   | 1 | 1 | 1 |
| 22304758257507TXR | 329 | 2022-12-24 | 2023-01-22 | 1930.31 | P |   | 1 | 1 | 1 |
| 22304758564107TXR | 329 | 2022-12-25 | 2023-01-23 | 1318.93 | P |   | 1 | 1 | 1 |
| 22304759449307TXR | 329 | 2022-12-16 | 2023-01-14 | 2560.58 | P |   | 1 | 1 | 1 |
| 22304854145807TXR | 329 | 2023-01-17 | 2023-02-15 | 1085.37 | P |   | 1 | 1 | 1 |
| 22304953191907TXR | 329 | 2022-12-27 | 2023-01-25 | 2983.9 | P |   | 1 | 1 | 1 |
| 22304953282007TXR | 329 | 2023-01-16 | 2023-02-14 | 345.69 | P |   | 1 | 1 | 1 |
| 22305056281707TXR | 329 | 2023-01-27 | 2023-02-08 | 1119.37 | P |   | 1 | 1 | 1 |
| 22305056834407TXR | 329 | 2023-01-10 | 2023-02-08 | 134.14 | P |   | 1 | 1 | 1 |
| 22305151355407TXR | 329 | 2023-01-07 | 2023-02-05 | 2393.99 | P |   | 1 | 1 | 1 |
| 22305154329607TXR | 329 | 2023-01-02 | 2023-01-31 | 2336.81 | P |   | 1 | 1 | 1 |
| 22305154555007TXR | 329 | 2023-01-20 | 2023-02-18 | 1924.47 | P |   | 1 | 1 | 1 |
| 22305250215607TXR | 329 | 2023-01-16 | 2023-02-14 | 1435.71 | P |   | 1 | 1 | 1 |
| 22305350504107TXR | 329 | 2023-02-01 | 2023-02-18 | 1651.07 | P |   | 1 | 1 | 1 |
| 22305353124307TXR | 329 | 2023-01-20 | 2023-02-18 | 2690.92 | P |   | 1 | 1 | 1 |
| 22305353491107TXR | 329 | 2023-01-11 | 2023-02-09 | 1723.54 | P |   | 1 | 1 | 1 |

… (2,903 more rows in the original file)

**Sheet: Basis**

| Overpayment amounts fed into each calculation |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One column per treatment. A blank means the claim is not in that calculation. Rows line up with the Claims sheet. |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | AS ISSUED BY TBIP (used by Reconciliation and Sensitivity) |   |   |   |   | CURRENT (used by Estimate) |   |   |   |
| Sample ID | Stratum | Paid | TBIP method: underpaid set to zero | Net of under-payment | Net; cancelled claims kept at \$0 | Net; cancelled claims kept as overpaid in full | Net; all 32, cancelled at \$0 | TBIP method: underpaid set to zero | Net (corrected figure) | Net; cancelled claims kept at \$0 | Net; cancelled claims kept as overpaid in full |
| 1-01 | 1 | 350.37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-02 | 1 | 204.96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-03 | 1 | 1085.37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-04 | 1 | 1221.23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-05 | 1 | 1298.49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-06 | 1 | 1142.56 | 1142.56 | 1142.56 | 1142.56 | 1142.56 | 1142.56 | 1142.56 | 1142.56 | 1142.56 | 1142.56 |
| 1-07 | 1 | 1118.34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-08 | 1 | 1243.49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-09 | 1 | 1295.32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-10 | 1 | 1085.37 | 1085.37 | 1085.37 | 1085.37 | 1085.37 | 1085.37 | 1085.37 | 1085.37 | 1085.37 | 1085.37 |
| 1-11 | 1 | 1041.58 | 1041.58 | 1041.58 | 1041.58 | 1041.58 | 1041.58 | 1041.58 | 1041.58 | 1041.58 | 1041.58 |
| 1-12 | 1 | 1074.38 | 646.96 | 646.96 | 646.96 | 646.96 | 646.96 | 646.96 | 646.96 | 646.96 | 646.96 |
| 1-13 | 1 | 288.42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-14 | 1 | 1269.47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-15 | 1 | 1285.58 | 1285.58 | 1285.58 | 1285.58 | 1285.58 | 1285.58 | 1285.58 | 1285.58 | 1285.58 | 1285.58 |
| 1-16 | 1 | 1121.41 | 1121.41 | 1121.41 | 1121.41 | 1121.41 | 1121.41 | 1121.41 | 1121.41 | 1121.41 | 1121.41 |
| 1-17 | 1 | 1221.23 | 782.63 | 782.63 | 782.63 | 782.63 | 782.63 | 782.63 | 782.63 | 782.63 | 782.63 |
| 1-18 | 1 | 1255.67 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-19 | 1 | 1211.77 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-20 | 1 | 355.15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-21 | 1 | 427.42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-22 | 1 | 64.91 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-23 | 1 | 1243.49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-24 | 1 | 479.83 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-25 | 1 | 276.47 | 276.47 | 276.47 | 276.47 | 276.47 | 276.47 | 276.47 | 276.47 | 276.47 | 276.47 |
| 1-26 | 1 | 1107.35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-27 | 1 | 1227.91 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1-28 | 1 | 1266.03 | 202.64 | 202.64 | 202.64 | 202.64 | 202.64 | 202.64 | 202.64 | 202.64 | 202.64 |
| 1-29 | 1 | 1142.56 | 57.19 | 57.19 | 57.19 | 57.19 | 57.19 | 57.19 | 57.19 | 57.19 | 57.19 |
| 1-30 | 1 | 438.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-01 | 2 | 1800.37 | 1800.37 | 1800.37 | 1800.37 | 1800.37 | 1800.37 | 1800.37 | 1800.37 | 1800.37 | 1800.37 |
| 2-02 | 2 | 1760.02 | 1333.37 | 1333.37 | 1333.37 | 1333.37 | 1333.37 | 1333.37 | 1333.37 | 1333.37 | 1333.37 |
| 2-03 | 2 | 1892.53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-04 | 2 | 1480.37 | 1480.37 | 1480.37 | 1480.37 | 1480.37 | 1480.37 | 1480.37 | 1480.37 | 1480.37 | 1480.37 |
| 2-05 | 2 | 1597.76 | 1159.16 | 1159.16 | 1159.16 | 1159.16 | 1159.16 | 1159.16 | 1159.16 | 1159.16 | 1159.16 |
| 2-06 | 2 | 1321.76 | 0 | -198.26 | -198.26 | -198.26 | -198.26 | 0 | -198.26 | -198.26 | -198.26 |
| 2-07 | 2 | 1558.28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-08 | 2 | 1530.45 | 1530.45 | 1530.45 | 1530.45 | 1530.45 | 1530.45 | 1530.45 | 1530.45 | 1530.45 | 1530.45 |
| 2-09 | 2 | 1672.02 |   |   | 0 | 1672.02 | 0 |   |   | 0 | 1672.02 |
| 2-10 | 2 | 1530.45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-11 | 2 | 1651.07 | 1651.07 | 1651.07 | 1651.07 | 1651.07 | 1651.07 | 1651.07 | 1651.07 | 1651.07 | 1651.07 |
| 2-12 | 2 | 1625.65 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-13 | 2 | 1455.97 | 1455.97 | 1455.97 | 1455.97 | 1455.97 | 1455.97 | 1455.97 | 1455.97 | 1455.97 | 1455.97 |
| 2-14 | 2 | 1878.29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-15 | 2 | 1851.14 | 1851.14 | 1851.14 | 1851.14 | 1851.14 | 1851.14 | 1851.14 | 1851.14 | 1851.14 | 1851.14 |
| 2-16 | 2 | 1321.76 | 1321.76 | 1321.76 | 1321.76 | 1321.76 | 1321.76 | 1321.76 | 1321.76 | 1321.76 | 1321.76 |
| 2-17 | 2 | 1460.89 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-18 | 2 | 1318.93 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-19 | 2 | 1344.35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-20 | 2 | 1314.97 | 238.09 | 238.09 | 238.09 | 238.09 | 238.09 | 238.09 | 238.09 | 238.09 | 238.09 |
| 2-21 | 2 | 1435.71 | 0 | -75.56 | -75.56 | -75.56 | -75.56 | 0 | -75.56 | -75.56 | -75.56 |
| 2-22 | 2 | 1419.15 |   |   | 0 | 1419.15 | 0 |   |   | 0 | 1419.15 |
| 2-23 | 2 | 1948.89 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-24 | 2 | 1916.55 | 1628.13 | 1628.13 | 1628.13 | 1628.13 | 1628.13 | 1628.13 | 1628.13 | 1628.13 | 1628.13 |
| 2-25 | 2 | 1596.02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2-26 | 2 | 1461.81 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (36 more rows in the original file)
