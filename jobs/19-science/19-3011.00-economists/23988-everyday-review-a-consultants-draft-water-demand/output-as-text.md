# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Review\_Memo\_Larkmoor\_Draft\_Elasticity\_Study.docx

[Open the file](output/Review_Memo_Larkmoor_Draft_Elasticity_Study.docx) · Word document, 50 KB

**Calusa Gulf Water Company**

Memorandum

| **To**      | Soo-ah Lewis, Project Manager, Larkmoor Resource Economics, LLC                                                                               |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **From**    | Gloria Marshall, Director, Regulatory Economics                                                                                               |
| **Copy**    | Robert Stallworth, Ph.D., Larkmoor; Patricia Friedman, Regulatory Counsel; Christian Davis, Senior Economist                                  |
| **Date**    | March 20, 2026                                                                                                                                |
| **Subject** | Company comments on the draft Residential Price Elasticity and Repression Adjustment Study of March 13, 2026 (MSA-2023-118, Task Order No. 7) |

#### Overall assessment

**The draft is not ready to file.** The underlying data agree with our records, but its main result, a price elasticity of −0.382, is probably too large. The repression adjustment calculated from it also departs from the report’s own formula and from the Task Order. We ask Larkmoor to re-estimate the model, recalculate the adjustment and revise the text. (The elasticity is the percentage change in water use for each 1 percent change in price. The repression adjustment is the resulting reduction in test-year sales.)

These points matter most:

1.  **The elasticity is probably overstated.** The report says prices are in constant 2025 dollars, but the model used billed rates with no adjustment for inflation. It also does not allow for other changes over time, such as the pandemic and more efficient fixtures, so falling use from any cause tends to be credited to price. With both points corrected, we obtain about −0.24. Other reasonable models give −0.15 to −0.22 (Comments 1 and 2).

2.  **The estimate is less certain than stated.** The standard errors were not calculated as the report describes. The correct margin of error is about two and a half times as wide (Comment 3).

3.  **There is no first-year estimate.** The Task Order requires the adjustment to use one. The draft calls its estimate long-run, then applies all of it in the first year (Comment 4).

4.  **The repression calculation contains errors.** It divides the rate change by the proposed rate instead of the current rate, which understates the volume by 22 percent. It values the volume at current instead of proposed rates, and it omits the power and chemicals expense avoided (Comments 6 and 7).

5.  **The Executive Summary does not match the report.** It gives a different elasticity, volume and revenue effect from the body (Comment 8).

6.  **The report argues for approval of our rates.** The Task Order calls for an independent study in neutral terms (Comment 10).

The errors work in opposite directions, so the net effect is not obvious. Review Table 1 sets it out.

Review Table 1. Repression adjustment: draft and corrected

| **Version**                             | **Elasticity** | **Repressed kgal** | **Percent of discretionary use** | **Revenue effect**               | **Power and chemicals avoided** |
|-----------------------------------------|----------------|--------------------|----------------------------------|----------------------------------|---------------------------------|
| Draft, Executive Summary                | −0.44          | 386,700            | Not stated                       | \$3.04 million                   | Not reported                    |
| Draft, Section 6                        | −0.382         | 335,754            | 7.6                              | \$2,642,925 (current rates)      | Not reported                    |
| Draft elasticity, calculation corrected | −0.382         | 432,719            | 9.8                              | \$4,582,982 (proposed rates)     | \$280,303                       |
| **Company check, both corrected**       | **−0.241**     | **272,998**        | **6.2**                          | **\$2,891,357 (proposed rates)** | **\$176,841**                   |

Discretionary use is 4,401,781 kgal (Blocks 2 to 4). Volumes use elasticities rounded to three decimals, as in the draft.

The last row has a revenue effect close to the draft’s only because errors offset. Our re-runs are checks on the draft. They are not values we ask Larkmoor to adopt, and they carry real uncertainty: the 95 percent interval around −0.241 corresponds to about 195,000 to 352,000 kgal. The final estimates are Larkmoor’s to determine and support.

**What we confirmed.** The panel’s Block 2 rates match our rate history in all 984 system-months. The panel’s 2025 bills and consumption reproduce the Revision 2 billing determinants. Tables 1, 5, A-1 and A-2 agree with Company records. We reproduced the coefficients and standard errors in Table 4 from the panel, and Tables 6 and 7 agree with the workpaper formulas.

Review Table 2. Delivery against Task Order No. 7

| **Requirement**                              | **Delivered?** | **What is missing**                                                                                                                 | **Comment** |
|----------------------------------------------|----------------|-------------------------------------------------------------------------------------------------------------------------------------|-------------|
| Task 1. Literature                           | Partly         | No Florida study. One cited source is not in the references.                                                                        | 15          |
| Task 2. Data                                 | Partly         | Prices are not in constant dollars. No observation count by system.                                                                 | 1, 12       |
| Task 3(a). Robust standard errors            | No             | Standard errors are conventional, not clustered by system.                                                                          | 3           |
| Task 3(b). First-year and long-run estimates | No             | One estimate only, with no support for calling it long-run.                                                                         | 4           |
| Task 3(c). Sensitivity table                 | No             | Tests are mentioned but not reported.                                                                                               | 5           |
| Task 4. Repression adjustment                | Partly         | First-year elasticity, percentage change from current rates, revenue at proposed rates, expense avoided, table by system and block. | 4, 6, 7     |
| Task 5. Report and workpapers                | Partly         | Executive Summary does not match the body. Not every table and estimate can be reproduced.                                          | 8, 18       |
| Section 4. Standards                         | No             | Advocacy. No statement of limitations. Missing reference.                                                                           | 10, 15      |

#### Category 1: must be resolved before the report is filed

##### 1. Prices are not in constant dollars

Category 1. Page 4, lines 8–12 (Section 3); page 5, lines 3–5, Table 3 and Figure 1; page 6, equation (1); page 7, Table 4

**Problem.** The report states that prices were deflated to December 2025 dollars. In the workpapers, Panel column N (ln_p) is the log of the billed rate in column G. The deflator in column H is never used. Table 3 and Figure 1 also show billed rates under a “Dec 2025 \$” label. The bill-weighted Block 2 rate rose 40.8 percent as billed, from \$3.96 to \$5.57. In real terms it rose 11.7 percent, from \$5.03 to \$5.62.

**Requested change.** Use ln(p_blk2 ÷ deflator) as the price variable and re-estimate. Correct Table 3 (the real rate has mean 5.07, standard deviation 1.05, minimum 3.36 and maximum 8.32), Figure 1 and the 40.8 percent statement.

##### 2. The model does not control for changes over time that affect every system

Category 1. Page 6, lines 8–12 (Section 4); page 7, Table 4

**Problem.** Lines 9–12 say that system fixed effects control for the pandemic and for more efficient fixtures. They do not. System effects remove only differences between systems that stay constant. Changes over time that all systems share need time effects, and the model has none. Calendar-month effects capture only the seasonal pattern.

The omission matters because billed rates rise almost every year (the within-system correlation of log price with time is 0.94). The price coefficient therefore absorbs any general decline in use. With year effects added, use in 2025 is about 10 percent below 2019 after price, weather, restrictions and income are held constant. In the draft’s own model, use in 2020 averages 2.0 percent above the fitted values.

Review Table 3. Price coefficient under alternative specifications

| **Specification**                                      | **Price coefficient** | **Clustered std. error** | **95 percent interval** | **N**   |
|--------------------------------------------------------|-----------------------|--------------------------|-------------------------|---------|
| \(1\) Draft Table 4: billed rate, no time effects      | −0.382                | 0.031                    | −0.451 to −0.314        | 984     |
| \(2\) Real rate, no time effects                       | −0.408                | 0.105                    | −0.639 to −0.177        | 984     |
| \(3\) Real rate, linear trend                          | −0.147                | 0.049                    | −0.256 to −0.039        | 984     |
| \(4\) Real rate, year effects                          | −0.205                | 0.039                    | −0.290 to −0.120        | 984     |
| **(5) Real rate, an effect for each of the 84 months** | **−0.241**            | **0.032**                | **−0.311 to −0.172**    | **984** |
| \(6\) As (5), excluding 2020 and 2021                  | −0.220                | 0.053                    | −0.336 to −0.103        | 708     |
| \(7\) As (2), excluding 2020 and 2021                  | −0.476                | 0.073                    | −0.637 to −0.315        | 708     |
| \(8\) As (5), weighted by bills                        | −0.213                | 0.044                    | −0.310 to −0.116        | 984     |

All include system effects, weather, restrictions and income. (1) to (4) and (7) include calendar-month effects. Intervals use 11 degrees of freedom (12 systems less one). The Attachment gives the commands.

Correcting Comment 1 alone is not enough. Specification (2) gives −0.408, close to the draft, but its income elasticity turns negative (−1.05), a sign that the model is still misspecified. We give most weight to (5). It removes shared shocks month by month and relies on systems having changed rates at different times. Real and billed rates give the same coefficient in (5), because the monthly effects absorb the common deflator. The result stays between −0.225 and −0.259 when any one system is dropped.

**Requested change.** Add time effects to the preferred model and explain the choice. If Larkmoor prefers a specification other than (4) or (5), justify it. Delete or correct lines 9–12.

##### 3. Standard errors are not clustered by system

Category 1. Page 3, line 12; page 6, lines 13–14 and 17–18; page 7, Table 4 and lines 3–5

**Problem.** The text and the note to Table 4 say standard errors are clustered by system. The command in Reg_Log has no clustering option, and we reproduce its 0.012 only with conventional standard errors. Clustered, the same model gives 0.031 and an interval of −0.451 to −0.314, not −0.407 to −0.358. The price effect remains significant. The income elasticity does not: its standard error rises from 0.092 to 0.347 (t = 1.5, p = 0.17), so the statement on page 7, lines 4–5 is wrong for this model.

**Requested change.** Report clustered standard errors for every estimate. With only 12 systems, use critical values with 11 degrees of freedom and confirm the main result with a wild cluster bootstrap. Revise the statements on precision and on income.

##### 4. No first-year estimate, and no support for the long-run label

Category 1. Page 7, lines 6–9 (Section 5.2) and 17–18; page 9, lines 1–3 (Section 6.4)

**Problem.** Section 5.2 calls the estimate long-run because the panel covers seven years. The length of a panel does not determine this. The model relates use in each month to the rate in force that month and has no lagged terms, so it mainly measures the near-term response. The draft’s own Table 2 points the same way: −0.38 is the short-run median, and the long-run median is −0.64.

Section 6.4 then applies the estimate in full in the first year because customers will see the new rates immediately. Seeing a rate is not the same as completing the adjustment to it, and page 3, lines 37–38 says households need time. Task 4 requires the first-year elasticity.

We made two checks on specification (5). Adding the price 12 months earlier gives −0.276 (standard error 0.039) on the current price and 0.033 (0.053) on the lagged price. Adding last month’s use instead gives −0.141 on price and 0.472 on lagged use. That implies an average of −0.247 over the first 12 months and −0.267 in the long run. A first-year value near −0.24 is therefore consistent with the panel, which shows little further response after the first year.

**Requested change.** Provide a first-year and a long-run estimate and explain the basis for each. If the panel cannot identify a separate long-run value, say so and state what other evidence is used. Apply the first-year estimate in Section 6. Rewrite Sections 5.2 and 6.4 to agree.

##### 5. Sensitivity tests are not reported

Category 1. Page 7, lines 10–12 (Section 5.3)

**Problem.** The draft says alternative specifications gave similar results and are not reported. Task 3(c) requires a table, including the 2020–2021 period. Our results are not similar. They range from −0.147 to −0.476 in Review Table 3. Without time effects, a 2019–2022 sample gives only −0.133 (standard error 0.102).

**Requested change.** Add a table covering, at a minimum, the treatment of time effects, the exclusion of 2020–2021, the exclusion of Osprey Lakes, weighting by bills, and alternative sample periods. Discuss the differences.

##### 6. The rate change is divided by the proposed rate

Category 1. Page 7, lines 15–16, equation (2); page 8, lines 2–5 and 7–8, Tables 6 and 7; page 9, Figure 3 and line 8

**Problem.** Equation (2) and Task 4 both measure the change from the current rate. Workpaper Repression, cells G6:G53, divides by the proposed rate instead: (F−E)/F. For Marion Vista Block 4, (12.02 − 8.12) ÷ 8.12 is 48.0 percent, but the workpaper shows 32.4 percent. The correct average increases are 17.6, 30.8 and 42.4 percent for Blocks 2, 3 and 4, not 14.9, 23.5 and 29.7. At the draft elasticity, repressed volume is 432,719 kgal, not 335,754.

**Requested change.** Change G6:G53 to (F−E)/E. Update Tables 6 and 7, Figure 3 and the text. The Attachment gives our results by block and system for comparison.

##### 7. Revenue is valued at current rates, and avoided expense is omitted

Category 1. Page 8, line 5, Tables 6 and 7; page 3, line 15

**Problem.** Task 4 requires the revenue effect at proposed rates, with the purchased power and chemicals expense avoided shown separately. Workpaper cells I6:I53 multiply by the current rate, and the report does not mention avoided expense. At the draft elasticity, after Comment 6, the revenue effect is \$3,469,357 at current rates and \$4,582,982 at proposed rates. Avoided expense is \$193,398 for power and \$86,905 for chemicals, using the cost per kgal for each system on the Variable Expense tab of our billing determinants. Page 3, line 15 says the revenue effect should be reflected in rates without noting this offset.

**Requested change.** Change I6:I53 to H×F. Add purchased power and chemicals by system. Report repressed kgal for each system and block together, as Task 4 requires. The draft gives only block totals and system totals.

##### 8. The Executive Summary does not match the body

Category 1. Page 3, lines 10–15

**Problem.** The Summary reports an elasticity of −0.44, 386,700 kgal (4.3 percent of sales) and \$3.04 million. Sections 5 to 7 report −0.382, 335,754 kgal (3.7 percent) and \$2,642,925. Entering −0.44 in the Repression workpaper gives 386,732 kgal and \$3,044,207, so the Summary appears to come from an earlier run.

**Requested change.** Update the Summary from the final results. Explain in your response what produced −0.44 and why it was replaced, because the question may arise in discovery. State the limitations and the expense avoided, so that the Summary can be read on its own.

##### 9. The fall in average use is attributed entirely to price

Category 1. Page 3, lines 16–17; page 5, lines 4–5

**Problem.** The report says that the 9.9 percent fall in use from 2019 to 2025 shows a strong response to price and demonstrates that price signals are effective. A simple before-and-after comparison cannot show this. With a real rate increase of 11.7 percent, the draft’s own elasticity explains a fall of about 4.1 percent, and −0.241 explains about 2.6 percent. Part of the fall also reflects the addition of Osprey Lakes, a lower-use system, in 2021. Without it the decline is 9.5 percent.

**Requested change.** Delete both statements, or replace them with an estimate of how much of the decline the model attributes to price and how much to other factors.

##### 10. The report advocates a regulatory outcome and states no limitations

Category 1. Page 9, lines 10–12 (Section 7)

**Problem.** The report concludes that the proposed rates are “reasonable and in the public interest” and that the Commission “should approve” them. Section 4 of the Task Order does not allow this, and the study did not examine either question. Such statements would weaken the report as independent evidence. Section 4 also requires limitations to be stated, and the draft states none.

**Requested change.** Delete lines 10–12. Confine Section 7 to findings. Add a short limitations section that covers the number of systems, the range of estimates and the matters in Comments 4, 11 and 17.

#### Category 2: recommended improvements, clarifications and corrections

Comments 12 to 14 are factual corrections. We expect them in the final report.

##### 11. Applying one elasticity to large upper-block increases

Category 2. Page 7, lines 17–18; page 8, lines 6–7

**Problem.** Past rate changes moved all four blocks by the same percentage, so the panel contains no evidence on how customers respond when upper blocks rise faster. The largest past change was 22.4 percent (Deer Lake Estates, January 2020). The proposed increases are 27 to 36 percent in Block 3 and 38 to 48 percent in Block 4. The elasticity also describes total use per bill but is applied only to use above 4 kgal. The Task Order directs that method, but readers should know it assumes no response in Block 1.

Finally, equation (2) applies the elasticity in a straight line, while equation (1) implies kgal × \[1 − (proposed ÷ current)^β\]. At −0.241 the second form gives 232,402 kgal instead of 272,998.

**Requested change.** Keep the Task Order method, disclose these points, and show the second form as a sensitivity.

##### 12. Number of observations

Category 2. Page 4, lines 6–7; page 7, Table 4

**Problem.** The text says twelve systems for 84 months, or 1,008 observations. The panel and Table 4 have 984: eleven systems for 84 months and Osprey Lakes for 60, from January 2021.

**Requested change.** Correct the text. Add the count for each system to Table 1 and explain the late start for Osprey Lakes, as Task 2 requires.

##### 13. Unit label in Table 6

Category 2. Page 8, Table 6

**Problem.** The repressed volume column is labeled “gallons”. The values are thousands of gallons, so the label understates the result by a factor of 1,000.

**Requested change.** Change the label to “kgal”.

##### 14. Wrong table reference

Category 2. Page 8, line 7

**Problem.** The text cites Table 5 for the adjustment by system. Those results are in Table 7.

**Requested change.** Change “Table 5” to “Table 7”.

##### 15. Literature and references

Category 2. Page 3, lines 33–34; page 4, Table 2; page 9, References

**Problem.** Nataraj and Hanemann (2011) is in Table 2 but not in the references. None of the studies is identified as covering Florida, although Task 1 asks for estimates relevant to Florida customers. The statement that irrigation can exceed half of summer use has no source, and Figure 2 shows use peaking in April and May, not in summer.

**Requested change.** Add the missing reference. Add Florida evidence. Whitcomb (2005), a study of single-family rates prepared for Florida water management districts, is one candidate. Support or delete the irrigation statement.

##### 16. Interpretation of R-squared

Category 2. Page 7, lines 1–2

**Problem.** An R-squared of 0.90 does not confirm that the price effect is reliable. Constant differences between systems alone account for 59 percent of the variation.

**Requested change.** Delete the claim. Report the within-system R-squared (0.76 for the draft model) if a measure of fit is wanted.

##### 17. Choice of price measure and the setting of rates

Category 2. Page 4, lines 1–3 and 8–11

**Problem.** The draft cites evidence that customers respond to average price, then uses the Block 2 rate without testing the alternative. It also does not discuss whether rates respond to use. Rates are set partly from past sales, so falling use can itself lead to higher rates and make the price effect look larger.

**Requested change.** Discuss both points. If the data allow, test an average price that includes the base facility charge.

##### 18. Workpapers

Category 2. Workpaper tabs Index, Reg_Log and Repression; page 6, Figure 2

**Problem.** Task 5 requires workpapers that reproduce every table. Reg_Log is pasted output for one model, with no code. The elasticity in Repression cell D2 is typed in. Figure 2 has no tab. The CPI-U index values and the inputs to the irrigation requirement are missing. The deflator interpolates between January index values, which the report does not say.

**Requested change.** Supply the code and output for every reported model, link D2 to the estimate, and add the missing inputs. Use the published monthly CPI-U, or disclose the interpolation.

#### Next steps

Please respond in writing to every comment, as Section 6 of the Task Order provides, stating the change made or the reason for making none. Please send us the revised estimates and Tables 4, 6 and 7 as soon as they are available in the week of March 23, so that we can confirm they agree with our records before the final report is issued on April 3. Mr. Davis can answer questions about our calculations.

#### Attachment: working for the Company’s checks

**Estimates (Comments 1 to 5).** We used the Panel tab without exclusions. In Stata, our specifications are equivalent to the commands below. Standard errors follow the areg small-sample adjustment.

> gen ln_rp = ln(p_blk2/deflator)
>
> egen ymid = group(ym)
>
> egen sid = group(sysid)
>
> gen t = (year-2019)\*12 + month
>
> gen trend = t/12
>
> xtset sid t
>
> \* (1) and (2): use ln_p for (1), ln_rp for (2)
>
> areg ln_q ln_rp net_irr restrict ln_inc i.month, absorb(sid) vce(cluster sid)
>
> \* (3): add trend to (2). (4): add i.year to (2)
>
> \* (5)
>
> areg ln_q ln_rp net_irr restrict ln_inc i.ymid, absorb(sid) vce(cluster sid)
>
> \* (6) and (7): add if !inlist(year,2020,2021). (8): add \[aw=bills\]
>
> \* Comment 4: add L12.ln_rp to (5) (N = 840), or add L.ln_q to (5) (N = 972)
>
> \* First-year average: mean of b(1-r^j)/(1-r), j = 1 to 12, b = -0.141, r = 0.472

**Repression (Comments 6 and 7).** In the Repression tab, G = (F−E)/E, H = D×G×\$D\$2 for Blocks 2 to 4, and I = H×F. Avoided expense is H times the system’s power and chemicals cost per kgal (Variable Expense tab, columns C and D). Reductions are shown as positive amounts. The −0.382 columns isolate the effect of the calculation corrections.

Review Table 4. Corrected repression adjustment by block and by system

|                   |                          | **Draft elasticity, −0.382** |                         |                        |                            | **Company check, −0.241** |                         |                        |                            |
|-------------------|--------------------------|------------------------------|-------------------------|------------------------|----------------------------|---------------------------|-------------------------|------------------------|----------------------------|
|                   | **Average increase (%)** | **Repressed kgal**           | **Revenue effect (\$)** | **Avoided power (\$)** | **Avoided chemicals (\$)** | **Repressed kgal**        | **Revenue effect (\$)** | **Avoided power (\$)** | **Avoided chemicals (\$)** |
| Block 2           | 17.6                     | 163,002                      | 1,049,627               | 73,073                 | 32,882                     | 102,836                   | 662,199                 | 46,101                 | 20,745                     |
| Block 3           | 30.8                     | 131,848                      | 1,413,583               | 59,033                 | 26,564                     | 83,182                    | 891,815                 | 37,244                 | 16,759                     |
| Block 4           | 42.4                     | 137,869                      | 2,119,772               | 61,292                 | 27,460                     | 86,980                    | 1,337,343               | 38,669                 | 17,324                     |
| Anclote Pointe    | 25.2                     | 54,608                       | 681,707                 | 25,120                 | 11,468                     | 34,451                    | 430,082                 | 15,848                 | 7,235                      |
| Bracken Ridge     | 27.0                     | 33,140                       | 330,246                 | 14,250                 | 5,965                      | 20,908                    | 208,349                 | 8,990                  | 3,763                      |
| Cypress Run       | 23.8                     | 55,836                       | 558,508                 | 24,568                 | 10,609                     | 35,227                    | 352,357                 | 15,500                 | 6,693                      |
| Deer Lake Estates | 30.3                     | 28,253                       | 250,909                 | 10,736                 | 4,238                      | 17,824                    | 158,296                 | 6,773                  | 2,674                      |
| Highland Groves   | 29.5                     | 56,369                       | 488,909                 | 21,984                 | 9,019                      | 35,563                    | 308,448                 | 13,869                 | 5,690                      |
| Kings Hammock     | 25.3                     | 26,428                       | 247,909                 | 10,836                 | 4,493                      | 16,673                    | 156,404                 | 6,836                  | 2,834                      |
| Little Manatee    | 22.8                     | 40,816                       | 516,180                 | 20,816                 | 11,020                     | 25,751                    | 325,653                 | 13,133                 | 6,953                      |
| Marion Vista      | 30.6                     | 23,799                       | 192,501                 | 8,806                  | 3,332                      | 15,014                    | 121,447                 | 5,555                  | 2,102                      |
| Osprey Lakes      | 22.1                     | 10,162                       | 107,800                 | 4,878                  | 2,236                      | 6,411                     | 68,010                  | 3,077                  | 1,410                      |
| Palma Vista       | 21.9                     | 41,710                       | 635,501                 | 26,277                 | 14,181                     | 26,314                    | 400,931                 | 16,578                 | 8,947                      |
| Seminole Woods    | 28.4                     | 37,152                       | 320,095                 | 14,861                 | 5,944                      | 23,439                    | 201,945                 | 9,376                  | 3,750                      |
| Timber Branch     | 26.0                     | 24,445                       | 252,716                 | 10,267                 | 4,400                      | 15,422                    | 159,436                 | 6,477                  | 2,776                      |
| **Total**         | **25.7**                 | **432,719**                  | **4,582,982**           | **193,398**            | **86,905**                 | **272,998**               | **2,891,357**           | **122,013**            | **54,828**                 |

Percentage increases are weighted by kgal. Discretionary blocks only. Items may not add to totals because of rounding.
