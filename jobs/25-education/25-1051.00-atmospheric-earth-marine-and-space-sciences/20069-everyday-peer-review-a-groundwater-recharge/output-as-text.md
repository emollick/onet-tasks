# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPEWS-2026-0083\_comments\_to\_authors.docx

[Open the file](output/CPEWS-2026-0083_comments_to_authors.docx) · Word document, 44 KB

**CPEWS-2026-0083.** Increasing groundwater recharge to the Smoky Hill River alluvial aquifer near Salina, Kansas, 2012–2025, from water-table fluctuations and chloride

#### Summary

This paper uses fourteen years of daily water levels from twelve wells to estimate recharge to the Smoky Hill alluvium by the water-table fluctuation (WTF) method, and compares the result with a chloride mass balance (CMB). It reports mean recharge of 160 mm yr⁻¹, an increase over time that it attributes to cover crops and no-till, and a surplus over authorized use. The lasting contribution is the record itself. Few alluvial aquifers in the region have one this long or complete, with cores at every well and a full event list that others can check.

I recalculated the main results from the supplementary workbook. The event list, annual totals and Tables 2–4 agree with one another, which made this review much easier. The difficulties are in how the numbers are interpreted. As written, the data do not support the recharge rate, the upward trend, its cause, the pre-settlement comparison or the statement about new appropriations. All of these can be addressed with data you already have or that should be readily available, and I do not think new field or laboratory work is needed.

#### Major comments

##### 1. Specific yield is too high by a factor of about 2.4 (lines 81–93, Eq. 1, Table S2)

Equation 1 uses S_(y) = θ_(s) − θ₁₅₀₀. Water held between −33 and −1,500 kPa is available to plant roots but does not drain by gravity, so this difference is close to porosity minus wilting point, not specific yield. By your own definition (line 85), the lower limit should be near field capacity, θ₃₃, which you measured. From Table S2, θ_(s) − θ₃₃ averages **0.126** over the 36 cores, against 0.306 for Eq. 1.

Two other results point the same way. First, 0.31 for silt loam and loam is nearly twice the 0.16 from your 72-hour test in basal sand and gravel, although the finer sediment should yield less. Johnson (1967), which you cite, gives average values near 0.08 for silt. Slow drainage may lower the test value somewhat, but cannot reverse that order. Second, the statement that S_(y) does not differ among textures (lines 88–89) holds only for Eq. 1. With θ₃₃, the texture means are 0.07 (silty clay loam), 0.10 (silt loam), 0.13 (loam), 0.17 (fine sandy loam) and 0.20 (loamy fine sand), a threefold range, so one value should not be applied to every well.

Recharge scales directly with S_(y), so every rate and volume in the paper changes. My recalculation from Table S3 is below. The volume matching the 18,600 acre-ft authorized is 109 mm yr⁻¹, which would need S_(y) = 0.21 with your event list. No single core has θ_(s) − θ₃₃ that high (maximum 0.202).

| **Basis (210 km², mean of wells, 2012–2025)**                                          | **Recharge (mm/yr)** | **acre-ft/yr** |
|----------------------------------------------------------------------------------------|----------------------|----------------|
| Manuscript: S_(y) = 0.31, all 294 events, 12 wells                                     | 160                  | 27,200         |
| S_(y) = 0.16 (your aquifer test), all events                                           | 83                   | 14,100         |
| S_(y) = 0.126 (mean θ_(s) − θ₃₃), all events                                           | 65                   | 11,100         |
| S_(y) = θ_(s) − θ₃₃ for each well, all events                                          | 68                   | 11,600         |
| As above, omitting 79 river and 28 late-summer rises (comments 2 and 3)                | 47                   | 8,100          |
| S_(y) = θ_(s) − θ₃₃ for each well, only the seven wells away from river and irrigation | 42                   | 7,200          |

*To resolve:* recalculate all results with S_(y) based on θ₃₃ (or a modeled fillable porosity) for each well or texture, use the aquifer test as a check, and carry the S_(y) uncertainty through to the rate and volume. Please note that drainage is often incomplete during short events above a shallow water table, so even θ_(s) − θ₃₃ may be somewhat high.

##### 2. Many rises near the river are the river, not recharge from rainfall (lines 127–131, 137–144, 166–169)

You attribute the coincidence of high stage and rising water levels at SHR-01, -03 and -06 to shared storms. Table S3 allows a test, and it does not support this:

- 79 of the 141 near-river events (45% of recharge at these wells) happened when none of the seven wells away from the river and irrigation wells was rising.

- 33 of the 141 had less than 40 mm of precipitation, counted from ten days before the rise. Stage rose by at least 0.8 m in every one. By contrast, no event at those seven wells had less than 127 mm.

- On the ten low-rain occasions seen at all three wells, the rise always shrank with distance from the channel, averaging 0.26, 0.19 and 0.16 m at 38, 72 and 110 m. A pressure or bank-storage wave from the river does this.

- In April 2017 (Table S7), stage rose 1.5 m and SHR-03 rose 0.25 m after 20 mm of rain, while SHR-08 and SHR-12 kept falling. The upstream reservoir releases water “at intervals through the year” (lines 59–61), which is a likely cause.

The WTF method assumes that rises come from water arriving through the unsaturated zone. River stage and pumping are among the other causes of water-level change that must first be ruled out (Healy and Cook, 2002). River water entering and leaving the banks is not a net gain to the aquifer, and the claims that the riparian zone is a “preferred location” for recharge and suits managed recharge do not follow. Nor does the dry-year result: the near-river rises of 2012 and 2022, for example, accompanied stage rises of 0.4 to 1.7 m.

*To resolve:* use the stage record to separate or remove river-driven rises, state the rule, and report near-river wells separately. Give the gauge datum in NAVD 88 so that readers can compare river and groundwater levels. Remove or re-support lines 166–169.

##### 3. Late-summer rises at SHR-08 and SHR-10 look like recovery from pumping (lines 130–133, 137–144, 167–168)

Each of these wells, 210 and 165 m from an active irrigation well, has one rise every year starting between August 18 and September 1, just as the irrigation season ends (line 63). These 28 events supply 52% of the recharge calculated at the two wells, and all of it in 2012, 2020 and 2022. In 2017, SHR-08 began to rise on September 1 and gained about 0.2 m by September 14. No rain had fallen since August 9, stage was falling, and SHR-03 and SHR-12 were falling (Table S7). This is what recovery of a drawdown cone looks like. Return flow may contribute, but nothing in the data separates it, and it would be pumped groundwater coming back, not new water.

Without these rises, the irrigated wells average 95 mm yr⁻¹ with your S_(y), below the 125 mm yr⁻¹ of the seven other wells, so the “60% more recharge” disappears. I would not read 95 as their true recharge either, because pumping can also hide real rises in June to August.

*To resolve:* compare these rises with pumping dates for the nearby wells. Unless you can show otherwise, exclude them, or omit both wells from the mean, and remove the statements on irrigated-field recharge.

##### 4. The upward trend is not significant (lines 116–120, 146–151, Fig. 4)

The twelve wells respond to the same weather each year. The average correlation between wells is 0.96, so 168 well-years are not 168 independent observations. The number of independent years is 14. I repeated your tests on the annual means in Table 3:

- Recharge: slope 8.4 ± 8.6 mm yr⁻¹ per year (standard error), **p = 0.34**; Mann–Kendall τ = 0.27, p = 0.19. No single well is significant (p = 0.29 to 0.41).

- Precipitation: slope 8.2 mm yr⁻¹ per year, p = 0.40. The two trends are equally weak. The paper calls one significant and the other not because recharge was tested with n = 168 and precipitation with n = 14. Entering each year’s precipitation twelve times makes that trend “significant” too (p = 0.002).

- With precipitation in the regression, the remaining trend in recharge is 2.4 ± 5.3 mm yr⁻¹ per year (p = 0.66).

- The series starts in the driest year and ends in a wet one. Without 2012 and 2025 the slope is −1.2 (p = 0.91).

“Doubled in 14 years” therefore cannot stand. The same problem affects “160 ± 11”: with years as the sampling unit, the standard error is about 34 mm yr⁻¹ for your S_(y), before any uncertainty in S_(y) itself.

*To resolve:* test the trend on annual means, or with a mixed model that has year as a random effect, and include precipitation. Report the result as no detectable trend if that is what you find. Revise the title, abstract, Section 4.3, Fig. 4 and conclusions, and restate the uncertainty of the mean.

##### 5. Nothing in the data links recharge to cover crops or no-till (lines 64–66, 171–176, 200–202)

Even a significant trend would need evidence of cause. The only evidence offered is a statewide census from two years; there is no information for the valley or for fields near the wells. Your own wells argue against the explanation. The slope under native grass (SHR-05 and -09, 9.1 mm yr⁻¹ per year) and park turf (SHR-11, 7.9) is similar to that at the four dryland crop wells away from the river (9.3). Precipitation alone explains 69% of the year-to-year variance (line 141). Basche and DeLonge (2019) measured infiltration, not drainage below roots, and cover crops also use water: Meyer et al. (2019), a meta-analysis, found that they reduce drainage on average.

*To resolve:* remove this conclusion from the abstract, discussion and conclusions. It could be raised as a question for future work.

##### 6. The chloride result is not a pre-settlement recharge rate (lines 111–114, 152–156, 177–185)

The twelvefold increase rests on chloride recording recharge before cultivation. Several lines of your data contradict this:

- **Age.** Depth to water times θ₃₃ at the six retained wells outside the irrigated fields gives about 2 m of water in the unsaturated zone. At 160 mm yr⁻¹ that is replaced in about 13 years. If your WTF rate is right, prairie-era water left the water table long ago. Screens are at or just below the water table, so they sample the youngest groundwater.

- **Nitrate.** NO₃-N is 5.9–12.7 mg L⁻¹ at the retained cropland wells and 0.9–1.3 at the native-grass wells (Table S5). The cropland water is clearly post-cultivation.

- **Land use.** Equation 3 for each well gives 20–23 mm yr⁻¹ under native grass, 12–16 under dryland crops and 8–9 at irrigated wells, the reverse of the order expected if cultivation raised recharge. WTF recharge is the same under native grass (127) and dryland crops (130) with your S_(y).

- **Other chloride sources.** Cl/Br mass ratios in the retained wells run from about 240 to 600, above the 50–150 usual for precipitation, and reach 870–1,390 in the excluded wells. Fertilizer, evaporated irrigation water and halite-derived salt (line 55) are all possible. Any chloride not from the atmosphere makes Eq. 3 too low. Davis et al. (1998) is useful here because it sets out Cl/Br ranges by source. The 60 mg L⁻¹ cutoff is not justified and does not remove this problem.

*To resolve:* withdraw the pre-settlement interpretation and the “twelvefold” claim. Present CMB as a probable lower bound on recent recharge, well by well, with source screening by Cl/Br and the irrigated wells left out. With S_(y) corrected, the two methods differ by a factor of about three to five, not twelve, which is a more useful comparison.

##### 7. The data do not support additional appropriations (lines 18–20, 186–192, 202–203)

The surplus of 8,600 acre-ft depends on the 160 mm yr⁻¹ figure. Every corrected estimate in the table above is below the 18,600 acre-ft authorized. But the argument would fail even if 160 were right, because recharge is not the amount that can be pumped without effect. Line 56 says the river gains water through most of the reach, so recharge already leaves as streamflow and evapotranspiration. New pumping must be balanced by less of these or by falling storage. Bredehoeft (2002) and Sophocleous (1997) explain why “pumping less than recharge” is not a test of sustainability; the second was written with Kansas management in mind. In addition, the WTF sum is gross recharge and here includes river water and recovery of pumped water. The same reasoning means that my lower figures do not show that the aquifer is over-appropriated.

Scaling adds a further problem. Three of twelve wells are within 110 m of the river and two are beside irrigation wells, so a simple mean gives 5/12 of the weight to settings that cover little of the 210 km².

*To resolve:* remove the statements on new appropriations, sustainability and future growth in supply from the abstract, Section 5.4 and conclusions. If you keep a volume, weight it by area and give its range. A management conclusion would need a water budget with reported pumping, stream gains, evapotranspiration and storage change, and would be a separate study. Please also give the source and date of the 18,600 acre-ft, and say that it is authorized quantity, not use.

#### Minor comments

1\. Line 113: the text says nine wells were retained for CMB, but Table 4 and Table S5 show eight. The mean of 33.6 mg L⁻¹ is for eight.

2\. Lines 98–100: Δh is measured from the lowest level, not from the extrapolated recession curve, which biases recharge low. At SHR-12 in 2017 the prior decline was about 1.1 mm per day, which would add roughly 0.05 m (10%) to a 0.49 m rise. This is much smaller than the S_(y) effect and opposite in sign, but should be corrected or stated.

3\. Lines 76–78: the sensors changed type in March 2018, mid-record. I found no step in precipitation-adjusted recharge (−9 ± 44 mm), but please show any overlap or manual checks before and after, and say how the 0.05 m event threshold compares with barometric noise.

4\. Lines 48–50 and Fig. 1: by its scale bar, the map covers about 18 km of valley. At 4–7 km wide that is roughly 70–125 km², not 210. Please explain how the area was measured and whether the wells represent all of it. The volume depends directly on it.

5\. Lines 158–165: the explanation for exceeding published rates (daily data and measured S_(y)) should be revisited once S_(y) is corrected.

6\. Line 165: Nimmo et al. (2015) is cited but missing from the reference list.

7\. Fig. 3: please add river stage (already in Table S7), a panel that would show the April 2017 event clearly. Mark pumping periods if known.

8\. Fig. 4: the caption says annual mean recharge, but the points are individual wells. Plot the 14 annual means with the trend.

9\. Data availability (lines 206–209): daily levels are supplied for three wells in one year. I recovered the same five events from them, but the other 289 cannot be checked. Please supply daily levels for all wells, daily stage and the event-picking code so that the full analysis can be checked.

#### References suggested

Bredehoeft, J.D., 2002. The water budget myth revisited: why hydrogeologists model. Ground Water, 40, 340–345.

Davis, S.N., Whittemore, D.O., and Fabryka-Martin, J., 1998. Uses of chloride/bromide ratios in studies of potable water. Ground Water, 36, 338–350.

Meyer, N., Bergez, J.-E., Constantin, J., and Justes, E., 2019. Cover crops reduce water drainage in temperate climates: a meta-analysis. Agronomy for Sustainable Development, 39, 3.

Sophocleous, M., 1997. Managing water resources systems: why “safe yield” is not sustainable. Ground Water, 35, 561.

## CPEWS-2026-0083\_reviewer\_form.docx

[Open the file](output/CPEWS-2026-0083_reviewer_form.docx) · Word document, 38 KB

**Central Plains Earth and Water Science**

**Reviewer Report Form (editors only)**

| **Manuscript no.**  | CPEWS-2026-0083                                                                                                                                     | **Article type**  | Research Article |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|------------------|
| **Title**           | Increasing groundwater recharge to the Smoky Hill River alluvial aquifer near Salina, Kansas, 2012–2025, from water-table fluctuations and chloride | **Reviewer no.**  | 2                |
| **Reviewer**        | Kelly Jensen                                                                                                                                        | **Review due**    | 20 November 2026 |
| **Handling editor** | Nancy Vasquez                                                                                                                                       | **Date returned** |                  |

**1. Ratings**

1 = poor, 2 = fair, 3 = good, 4 = very good, 5 = excellent

| **Criterion**                       | **Rating (1–5)** | **Brief reason**                                                                                                                             |
|-------------------------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Importance to journal readers       | 4                | Long, continuous record for a little-studied aquifer; the topic matters to state and district readers.                                       |
| Originality                         | 3                | Standard methods, but the 14-year data set with on-site cores is new for this valley.                                                        |
| Soundness of methods                | 2                | Field work is good. Specific yield is defined wrongly; river and pumping effects are counted as recharge; chloride sources are not screened. |
| Support of conclusions by the data  | 1                | Rate, trend, cause, pre-settlement comparison and appropriation advice are not supported as written.                                         |
| Statistical treatment               | 1                | 168 well-years treated as independent (n is 14). Standard error of the mean is too small for the same reason.                                |
| Organization and clarity            | 4                | Clear, well ordered and easy to follow.                                                                                                      |
| Figures and tables                  | 3                | Tables are good. Fig. 3 needs river stage; Fig. 4 does not match its caption.                                                                |
| Data availability and documentation | 4                | Good workbook; Tables 2–4 can be reproduced. Full daily levels and event code still needed.                                                  |

**2. Questions**

| **Question**                                                        | **Yes / No** | **If no, see comment no.**                  |
|---------------------------------------------------------------------|--------------|---------------------------------------------|
| Does the title reflect what the paper shows?                        | No           | Major 4 (“Increasing”)                      |
| Does the abstract report the results accurately?                    | No           | Major 1–7                                   |
| Are the methods described well enough to be repeated?               | Yes          | But see minor 9 (event code)                |
| Do the supplementary data match the results in the text and tables? | Yes          | One exception: number of CMB wells, minor 1 |
| Are uncertainties stated and appropriate?                           | No           | Major 1 and 4                               |
| Are the references adequate and complete?                           | No           | Minor 6; major 5, 6 and 7                   |

**3. Recommendation**

Mark one.

| ☐ Accept                          |
|-----------------------------------|
| ☐ Minor revision                  |
| **☒ Major revision**              |
| ☐ Reject, resubmission encouraged |
| ☐ Reject                          |

| **Willing to review a revised version? Yes / No**               | Yes |
|-----------------------------------------------------------------|-----|
| **Conflict of interest to declare? Yes / No (if yes, explain)** | No  |

**4. Confidential comments to the editor**

200 words or less. Not sent to the authors.

[TABLE]
